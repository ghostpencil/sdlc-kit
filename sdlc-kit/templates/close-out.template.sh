#!/bin/sh
# SDLC close-out evidence checker.
#
# Verifies that a slice commit's body carries the close-out evidence record the
# process mandates - the RED: / lenses: / mutation: / verify: lines, each
# present or carrying its stated-skip form - and fails LOUDLY on silent absence.
# /end-slice
# runs it as its own step, right after the slice commit and before anything is
# pushed, and quotes its output either way: a pass not observed is not a pass.
#
# STRUCTURAL PRESENCE ONLY, never truth. This script cannot tell a real verify
# verdict from a characterization wearing a result's clothes; that is a semantic
# question for a different layer. Its pass output states this boundary so a
# COMPLETE is never read as "the evidence was verified".
#
# The grammar it enforces (presence-plus-non-empty; no shape policing - the
# payloads are prose, and a real field record legitimately varies its phrasing):
#   RED:      one or more lines, each with something after the colon - the observed
#             form, "not observed - <reason>", or the zero-form
#             "none - no behavior batches this slice".
#   lenses:   exactly one line, non-empty. Two lines fail: nobody knows which is
#   mutation: the record. Zero lines or an empty payload fail: that is exactly the
#   verify:   silent absence this script exists to catch. lenses: carries the
#             review's lens verdicts or the zero-form "no lens triggered" - a lens
#             that ran clean has no other durable home, and a clock that deletes a
#             lens for finding nothing needs that denominator.
#   A quality: line (the record of the change-simplify pass, retired in 0.38.0) is
#   ignored: older commits carry one and still read COMPLETE.
#
# THREE MODES, AND THEIR FAIL DIRECTIONS DIFFER - deliberately, each for the
# same reason pointed at its own seat:
#   check      the /end-slice command step. FAILS CLOSED on its own errors: a
#              command step's failure is seen and quoted by the session, and a
#              checker that silently passes on its own failure is not a checker.
#              Exit codes: 0 complete, 1 incomplete, 2 cannot check.
#   docs-check the /end-slice bookkeeping step. LOG-ONLY, always exit 0: it
#              counts lines added to spec/PROJECT_INDEX.md by a close-out docs
#              commit and reports them against a budget. It observes a rule
#              whose payload legitimately varies, so it reports a number and
#              never a verdict. Since 0.42.0 it prints a second line, the
#              BYTES every session pays for: the index, the instruction files
#              and spec/SDLC.md's Records section, each against a constant
#              below. Lines alone were the wrong unit - one adoption's log
#              read OK 336 times in 339 while its index went from 165 KB to
#              460 KB, because a "line" there ran to 6,881 characters.
#              Since 0.43.0 the backlog is spec/BACKLOG.md: the line count sums
#              both files, and a third line reads the backlog itself - open
#              entries, the highest id, and any id used twice.
#   plan-check the /plan-phase approval step (0.45.0). Reads a phase spec in the
#              working tree, not a commit, and FAILS CLOSED like check, for
#              check's reason: every Owner Decision and Behavior is named in the
#              spec's Slices section, or it lists those that are not.
#              Exit codes: 0 OK, 1 uncited, 2 cannot check.
#
# Invocation:  sh .github/hooks/sdlc-close-out.sh check [<ref>]      (default HEAD)
#              sh .github/hooks/sdlc-close-out.sh docs-check [<ref>] (default HEAD)
#              sh .github/hooks/sdlc-close-out.sh plan-check <spec>
# This file takes no per-project values - the four keys are fixed by the process,
# the index path is canonical, and the budgets are constants below - so it is
# copied verbatim.

MODE=$1

# stop-check was the stop-time backstop, retired in 0.38.0: across five field arcs it
# found no slice commit missing its record, and logged five false candidates. A Stop or
# agentStop launcher left behind by an older install still calls it, so the mode stays
# and does nothing, before reading anything - an unknown mode exits 2, and a Stop hook
# exiting 2 blocks every stop.
[ "$MODE" = "stop-check" ] && exit 0

# The prefix names the mode's own line, so a CANNOT CHECK reads as what it is.
CPFX='close-out record'
cannot() { printf '%s: CANNOT CHECK - %s\n' "$CPFX" "$1"; exit 2; }

# The git directory (0.31.1) - every .git/ path this script names means
# it. .git is a directory in an ordinary checkout and a one-line "gitdir: <path>"
# FILE in a linked worktree, whose path the creating git wrote in ITS flavour: a
# worktree made by Windows git names D:/..., which does not exist as written under
# WSL bash. Read here rather than by git, with the drive-letter translation the gate
# hook uses; the TDD guard carries the same function. In an ordinary checkout it is
# ./.git, so every state path is exactly what it always was.
sdlc_git_dir() {
  if [ -d "$1/.git" ]; then printf '%s' "$1/.git"; return 0; fi
  [ -f "$1/.git" ] || return 1
  g=$(sed -n 's/^gitdir:[[:space:]]*//p' "$1/.git" | tr -d '\r' | tr '\\' '/')
  [ -n "$g" ] || return 1
  case $g in /*|[A-Za-z]:/*) ;; *) g="$1/$g" ;; esac
  if [ -d "$g" ]; then printf '%s' "$g"; return 0; fi
  dl=$(printf '%s' "$g" | sed -n 's|^\([A-Za-z]\):/.*|\1|p' | tr 'A-Z' 'a-z')
  rest=$(printf '%s' "$g" | sed -n 's|^[A-Za-z]:/\(.*\)|\1|p')
  if [ -n "$dl" ]; then
    for c in "/mnt/$dl/$rest" "/$dl/$rest"; do
      if [ -d "$c" ]; then printf '%s' "$c"; return 0; fi
    done
  fi
  return 1
}
GD=""
if [ -e .git ]; then
  GD=$(sdlc_git_dir "$(pwd)") || GD=""
  # WSL's own git cannot follow a Windows-written gitdir either - "not a git
  # repository" on every call - but works when pointed at the translated one
  # (both measured 2026-09-27). Only a worktree git cannot resolve pays the spawn.
  if [ -n "$GD" ] && [ -f .git ] && ! git rev-parse --git-dir >/dev/null 2>&1; then
    GIT_DIR=$GD; GIT_WORK_TREE=$(pwd); export GIT_DIR GIT_WORK_TREE
  fi
fi

# count_record <ref> - all eight counters in ONE awk pass. Not style: a
# per-pattern grep costs a process pair per counter, and process forks are
# expensive on Windows sh - the grep-per-counter draft of this script cost ~1.7 s
# per invocation there (measured 2026-08-10, Git Bash), against the design intent
# that a close-out check be effectively free. The CR strip is defensive: a body
# written through a Windows shell can carry CRLF, and a stray CR turns the
# end-anchored empty-payload match false.
count_record() {
  COUNTS=$(git log -1 --format='%B' "$1" 2>/dev/null | awk '
  { sub(/\r$/, "") }
  /^RED:/      { rn++; if ($0 ~ /^RED:[[:space:]]*$/) re++ }
  /^lenses:/   { ln++; if ($0 ~ /^lenses:[[:space:]]*$/) le++ }
  /^mutation:/ { mn++; if ($0 ~ /^mutation:[[:space:]]*$/) me++ }
  /^verify:/   { vn++; if ($0 ~ /^verify:[[:space:]]*$/) ve++ }
  END { printf "%d %d %d %d %d %d %d %d", rn+0, re+0, ln+0, le+0, mn+0, me+0, vn+0, ve+0 }')
  set -- $COUNTS
  red_n=$1; red_e=$2; len_n=$3; len_e=$4; mut_n=$5; mut_e=$6; ver_n=$7; ver_e=$8
}

if [ "$MODE" = "docs-check" ]; then
  # ---- the docs-commit observer: LOG-ONLY on every install, fail-open on its
  # own errors. It is log-only rather than a check like the mode below,
  # because the rule it watches has a legitimately variable payload: a close-out
  # docs commit carries one status line PLUS however many backlog and friction
  # entries the slice really produced. What it catches is the other shape - a
  # slice writing its whole per-slice write-up into the index, measured at 44 to
  # 87 added lines across five closes of one real adoption, each one paid for
  # again by an archiving step at phase close. The prose rule said "one line"
  # the whole time; prose cannot count, and this is the smallest thing that can.
  # It reports a number and never a verdict: over budget is an observation for
  # the hand-back, and "more entries than usual" is a fine answer to it.
  REF=${2:-HEAD}
  BUDGET=25                # added index lines per close-out docs commit
  IDX=spec/PROJECT_INDEX.md
  BKL=spec/BACKLOG.md      # the backlog's own file (0.43.0); absent on an older layout
  HIS=spec/PROJECT_INDEX_HISTORY.md

  if ! command -v git >/dev/null 2>&1; then
    printf 'docs budget: CANNOT CHECK - git is not on this shell PATH (log-only; nothing is blocked)
'
    exit 0
  fi
  if ! git rev-parse --verify --quiet "$REF^{commit}" >/dev/null 2>&1; then
    printf 'docs budget: CANNOT CHECK - %s does not resolve to a commit (log-only)
' "$REF"
    exit 0
  fi

  # --numstat with an emptied --format prints one "added deleted path" row per
  # changed path, and nothing at all when the commit touched neither file. The two
  # are SUMMED (0.43.0): the budget was measured counting backlog entries, and they
  # left the index for a file of their own - counting the index alone would read
  # every close as lighter than the closes the 25 was set from.
  ADDED=$(git show --numstat --format= "$REF" -- "$IDX" "$BKL" 2>/dev/null | awk '
    { if ($1 == "-") bin = 1; else n += $1; rows++ }
    END { if (!rows) print ""; else if (bin) print "-"; else print n + 0 }')

  if [ -z "$ADDED" ]; then
    MSG="docs budget: n/a - $REF does not touch $IDX or $BKL"
  elif [ "$ADDED" = "-" ]; then
    MSG="docs budget: n/a - $IDX or $BKL counted as binary in $REF"
  elif [ "$ADDED" -gt "$BUDGET" ]; then
    MSG="docs budget: OVER - $ADDED lines added to $IDX and $BKL against a budget of $BUDGET. The close-out writes one status line plus the backlog and friction entries this slice really produced; a per-slice write-up belongs in the phase spec, and the commit message is already the better record. Log-only - nothing is blocked. State in the hand-back which shape it was."
  else
    MSG="docs budget: OK - $ADDED lines added to $IDX and $BKL against a budget of $BUDGET"
  fi

  # ---- the loaded-size line (0.42.0). Read at REF, never from the working
  # tree, so it describes the commit the first line describes. Three sizes:
  #   the index            /next-slice reads its bounded sections at every slice;
  #   instruction files    CLAUDE.md, AGENTS.md and .github/copilot-instructions.md
  #                        summed - Copilot CLI combines all three and Claude Code
  #                        reads the first, so one number serves a repo on either
  #                        CLI or both. Path-scoped instruction files are not
  #                        counted: they load by path, not in every session;
  #   Records              the one section of spec/SDLC.md the daily commands read.
  # One batch-check call sizes five objects and one awk pass sizes the section:
  # forks are the cost on Windows sh, and this mode runs at every slice close.
  # An absent file is 0 bytes, and so is anything this block fails to read - it
  # is as log-only as the line above it.
  IDX_MAX=64000            # bytes, spec/PROJECT_INDEX.md
  INS_MAX=40000            # bytes, the instruction files together
  REC_MAX=40000            # bytes, spec/SDLC.md's Records section
  SIZES=$(printf '%s\n' "$REF:$IDX" "$REF^:$IDX" "$REF:CLAUDE.md" "$REF:AGENTS.md" \
    "$REF:.github/copilot-instructions.md" "$REF:$BKL" "$REF^:$BKL" \
    | git cat-file --batch-check='%(objectsize)' 2>/dev/null)
  i=0; IDX_NOW=0; IDX_WAS=0; INS_NOW=0; BKL_NOW=""; BKL_WAS=0
  while IFS= read -r v; do
    i=$((i + 1))
    # The backlog's size stays EMPTY when the file is absent at the ref: 0 bytes
    # and "no such file" are different layouts, and the third line says which.
    [ "$i" = 6 ] && case $v in ''|*[!0-9]*) ;; *) BKL_NOW=$v ;; esac
    case $v in ''|*[!0-9]*) v=0 ;; esac
    case $i in
      1) IDX_NOW=$v ;;
      2) IDX_WAS=$v ;;
      6) ;;
      7) BKL_WAS=$v ;;
      *) INS_NOW=$((INS_NOW + v)) ;;
    esac
  done <<SIZES_END
$SIZES
SIZES_END
  REC_NOW=$(git cat-file -p "$REF:spec/SDLC.md" 2>/dev/null | LC_ALL=C awk '
    /^## / { on = ($0 ~ /^## Records/) }
    on     { n += length($0) + 1 }
    END    { print n + 0 }')
  case $REC_NOW in ''|*[!0-9]*) REC_NOW=0 ;; esac
  DELTA=$((IDX_NOW - IDX_WAS))
  [ "$DELTA" -ge 0 ] && DELTA="+$DELTA"
  PAST=""
  [ "$IDX_NOW" -gt "$IDX_MAX" ] && PAST="$PAST $IDX"
  [ "$INS_NOW" -gt "$INS_MAX" ] && PAST="$PAST instruction-files"
  [ "$REC_NOW" -gt "$REC_MAX" ] && PAST="$PAST Records"
  BODY="$IDX $IDX_NOW bytes ($DELTA in $REF) of $IDX_MAX; instruction files $INS_NOW of $INS_MAX; spec/SDLC.md Records $REC_NOW of $REC_MAX"
  if [ -n "$PAST" ]; then
    SIZE="loaded size: ABOVE -$PAST. $BODY. Every session pays for these bytes. A close replaces a status line or a record instead of adding one, and the replaced text moves to spec/PROJECT_INDEX_HISTORY.md; detail needed only for one task belongs in a file opened for that task. Log-only - nothing is blocked. State in the hand-back what grew."
  else
    SIZE="loaded size: within - $BODY"
  fi

  # ---- the backlog line (0.43.0). The backlog is spec/BACKLOG.md, and an entry
  # starts on a line with its number, a full stop and a space; its detail may run on
  # below it, to the next entry or heading (0.43.1). Read at REF:
  #   open / entries   entries without a closing marker, of all entries in the file;
  #   highest id       over the backlog AND the history file - a retired highest
  #                    entry would otherwise hand its number to the next append;
  #   used twice       a number on two entries in the backlog, or on one here and
  #                    one retired. Every step addresses entries by number, and
  #                    until this line the uniqueness check was a sentence;
  #   unnumbered       lines starting "- ": an entry written as a bullet has no
  #                    number this script can read, so it is reported, not counted;
  #   misplaced        a closing marker on an entry's continuation line (0.43.1):
  #                    only the numbered line is read for it, so that entry counts
  #                    open and never retires. Every adopter's entries wrap.
  # A history file written before 0.43.0 holds entries as "- 9. ...", moved there
  # verbatim, so its numbers are read with or without the bullet. One awk pass over
  # both files, split by a unit-separator line no markdown file contains. The em
  # dash of the closing marker is matched by its bytes: this file stays ASCII.
  if [ -z "$BKL_NOW" ]; then
    BLOG="backlog: n/a - no $BKL in $REF (a layout older than 0.43.0 keeps its entries in the index)"
  else
    BSTAT=$({ git cat-file -p "$REF:$BKL" 2>/dev/null; printf '\n\037\n'
              git cat-file -p "$REF:$HIS" 2>/dev/null; } | LC_ALL=C awk '
      { sub(/\r$/, "") }
      $0 == "\037" { his = 1; next }
      !his && /^[0-9]+\. / {
        # cur names an OPEN entry only: a closed one may quote a marker in its detail.
        n = $1 + 0; total++; cur = ""
        if ($0 !~ /\342\200\224 (done|dropped) \(/) { open++; cur = n }
        if (seen[n]++) dup[n] = 1
        if (n > max) max = n
        next
      }
      !his && /^- / { loose++; cur = ""; next }
      !his && /^#/ { cur = ""; next }
      !his && cur != "" && /\342\200\224 (done|dropped) \(/ { mis = mis " " cur; cur = "" }
      his && /^(- )?[0-9]+\. / {
        s = $0; sub(/^- /, "", s); n = s + 0
        if (n > max) max = n
        if (n in seen) dup[n] = 1
      }
      END { d = ""; for (k in dup) d = d " " k
            printf "%d %d %d %d|%s|%s", total + 0, open + 0, max + 0, loose + 0, d, mis }')
    BMIS=${BSTAT##*|}
    BSTAT=${BSTAT%|*}
    BDUP=${BSTAT#*|}
    set -- ${BSTAT%%|*}
    B_ALL=${1:-0}; B_OPEN=${2:-0}; B_MAX=${3:-0}; B_LOOSE=${4:-0}
    BDELTA=$((BKL_NOW - BKL_WAS))
    [ "$BDELTA" -ge 0 ] && BDELTA="+$BDELTA"
    BBODY="$B_OPEN open of $B_ALL entries, highest id $B_MAX; $BKL $BKL_NOW bytes ($BDELTA in $REF)"
    if [ -n "$BDUP" ]; then
      BLOG="backlog: DUPLICATE - id$BDUP used twice across $BKL and $HIS. $BBODY. Every step addresses an entry by its number, so two entries under one number are one ambiguous reference. Renumber the later entry to the next integer above the highest id, with the old number in its own text as (was N) - never a line of its own, which would be an entry again. Log-only - nothing is blocked."
    elif [ "$B_LOOSE" -gt 0 ]; then
      BLOG="backlog: UNNUMBERED - $B_LOOSE lines in $BKL start with a bullet and are not counted. $BBODY. An entry starts on a line with its number, a full stop and a space; give each its number. Log-only - nothing is blocked."
    elif [ -n "$BMIS" ]; then
      BLOG="backlog: MISPLACED - a closing marker sits on a continuation line of entry$BMIS, where only the numbered line is read, so it counts open and never retires. $BBODY. Move the marker to the end of the entry's numbered line. A marker quoted from another entry is not a closing one: reword the quote. Log-only - nothing is blocked."
    else
      BLOG="backlog: OK - $BBODY, no id used twice"
    fi
  fi

  printf '%s\n%s\n%s\n' "$MSG" "$SIZE" "$BLOG"
  if [ -n "$GD" ]; then
    mkdir -p "$GD/sdlc-close-out" 2>/dev/null
    NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
    printf '%s %s\n%s %s\n%s %s\n' "$NOW" "$MSG" "$NOW" "$SIZE" "$NOW" "$BLOG" >> "$GD/sdlc-close-out/log" 2>/dev/null
  fi
  exit 0
fi

if [ "$MODE" = "plan-check" ]; then
  # ---- the plan-time citation check (0.45.0), /plan-phase step 6, before the
  # approval hand-back. Reads a phase spec in the WORKING TREE - it is written
  # before it is committed - and asks one question: is every Owner Decision and
  # every Behavior named somewhere in the spec's Slices section, by a slice row or
  # on the "Not built by a slice:" line there? "Behaviors map onto slices - no
  # behavior left unassigned" was a sentence for twenty releases, and read against
  # 49 adopter specs it was unmet in 26: 129 behaviors no slice row named, many
  # mapped only through their decisions, which is how a behavior's clauses went
  # unbuilt with every slice review clean. ITEMS ONLY: whether a slice builds every
  # clause of what it cites is the planner's split (D15 (shown)) and the owner's
  # read at approval - nothing here can see a clause. Fails closed like check: a
  # command step whose output is quoted. Exit codes: 0 OK, 1 UNCITED, 2 cannot.
  # An item is a line in ## Owner Decisions or ## Behaviors that opens - after an
  # optional bullet or number - with its bold id, **D7** or **B3**, a letter suffix
  # allowed (D5a). A range in Slices (D29-D39, or with an en dash) names every id
  # in it. The en dash is matched by its bytes: this file stays ASCII.
  SPEC=$2
  CPFX=plan-check
  [ -n "$SPEC" ] || cannot "plan-check needs the phase spec's path (usage: sdlc-close-out.sh plan-check spec/PHASE_NN_<SLUG>.md)"
  [ -f "$SPEC" ] || cannot "no file at '$SPEC'"
  PSTAT=$(LC_ALL=C awk '
    function cite(id) { cited[id] = 1 }
    # No CR strip: a trailing CR is not alphanumeric, so every match below already
    # ends at it (a CRLF spec is pinned by the proof suite).
    /^## / {
      sec = ""
      if ($0 ~ /^## Owner Decisions/) sec = "items"
      else if ($0 ~ /^## Behaviors/) sec = "items"
      else if ($0 ~ /^## Slices/) { sec = "slices"; slices = 1 }
      next
    }
    sec == "items" && /^([-*+][ \t]+|[0-9]+\.[ \t]+)?\*\*[DB][0-9]+[a-z]?([^0-9a-zA-Z]|$)/ {
      s = $0; sub(/^([-*+][ \t]+|[0-9]+\.[ \t]+)?\*\*/, "", s)
      match(s, /^[DB][0-9]+[a-z]?/); id = substr(s, 1, RLENGTH)
      if (!(id in defd)) { defd[id] = 1; order[++n] = id; if (id ~ /^D/) nd++; else nb++ }
      # Bold sub-labels inside the item, its own id apart: the count the parts line
      # sets beside the parts that cite it.
      cur = id; t = $0; nsub[cur] += gsub(/\*\*[^*]+\*\*/, "", t) - 1
      next
    }
    sec == "items" && cur != "" { t = $0; nsub[cur] += gsub(/\*\*[^*]+\*\*/, "", t) }
    sec == "slices" {
      s = $0
      while (match(s, /[DB][0-9]+(-|\342\200\223)[DB]?[0-9]+/)) {
        r = substr(s, RSTART, RLENGTH); pre = (RSTART > 1) ? substr(s, RSTART - 1, 1) : ""
        s2 = substr(s, RSTART + RLENGTH)
        if (pre !~ /[0-9A-Za-z]/ && s2 !~ /^[0-9A-Za-z]/) {
          L = substr(r, 1, 1); a = r; sub(/^[DB]/, "", a); a = a + 0
          b = r; sub(/^[DB][0-9]+(-|\342\200\223)/, "", b)
          M = L; if (b ~ /^[DB]/) { M = substr(b, 1, 1); sub(/^[DB]/, "", b) }
          b = b + 0
          if (M == L && b >= a && b - a <= 500) for (k = a; k <= b; k++) cite(L k)
        }
        s = s2
      }
      s = $0
      while (match(s, /[DB][0-9]+[a-z]?/)) {
        pre = (RSTART > 1) ? substr(s, RSTART - 1, 1) : ""
        id = substr(s, RSTART, RLENGTH); s = substr(s, RSTART + RLENGTH)
        if (pre !~ /[0-9A-Za-z]/ && s !~ /^[0-9A-Za-z]/) {
          cite(id)
          # D15 (shown): a part. The reasons on the "Not built" line are not parts.
          if ($0 !~ /^[ \t]*Not built by a slice:/ && match(s, /^[ \t]*\([^()]*\)/)) {
            p = substr(s, 1, RLENGTH)
            if (!((id, p) in seenp)) { seenp[id, p] = 1; np[id]++ }
          }
        }
      }
    }
    END {
      u = ""; for (i = 1; i <= n; i++) if (!(order[i] in cited)) u = u " " order[i]
      pl = ""
      for (i = 1; i <= n; i++) if (np[order[i]] > 0)
        pl = pl (pl == "" ? "" : "; ") order[i] ": " nsub[order[i]] + 0 " sub-labels, " np[order[i]] " parts"
      printf "%d %d %d|%s|%s", slices + 0, nd + 0, nb + 0, u, pl
    }' "$SPEC" 2>/dev/null) || cannot "the spec could not be read"
  PREST=${PSTAT#*|}
  PUNC=${PREST%%|*}
  PPART=${PREST#*|}
  # 0.47.0: for an item cited by part, its bold sub-labels beside the parts that
  # cite it. A count the owner reads at approval, never a verdict: run as a check
  # on one adopter's approved spec it fired on 26 labels for one real defect.
  parts_line() {
    [ -z "$PPART" ] || printf 'plan-check: parts - %s. A count for the owner at approval, not a verdict: more sub-labels than parts can be a clause no slice builds.\n' "$PPART"
  }
  set -- ${PSTAT%%|*}
  P_SL=${1:-0}; P_ND=${2:-0}; P_NB=${3:-0}
  [ "$P_SL" -gt 0 ] || cannot "'$SPEC' has no '## Slices' section"
  [ $((P_ND + P_NB)) -gt 0 ] || cannot "no item in '$SPEC' opens with its bold id (**D1**, **B1**) under '## Owner Decisions' or '## Behaviors', so there is nothing to count"
  if [ -n "$PUNC" ]; then
    printf 'plan-check: UNCITED -%s in %s: named by no slice row and not on the "Not built by a slice:" line. Cite each on the slice that builds it - a behavior by its own id, not through its decisions - and by part where its clauses land on different slices (D15 (parse) on one, D15 (shown) on another); or list it on that line with its reason (scope, process, acceptance only, deferred, internal).\n' "$PUNC" "$SPEC"
    parts_line
    exit 1
  fi
  printf 'plan-check: OK - %s decisions and %s behaviors in %s, each named in its Slices section - items only; whether a slice builds every clause of what it cites is the planner'"'"'s split and the owner'"'"'s read.\n' "$P_ND" "$P_NB" "$SPEC"
  parts_line
  exit 0
fi

REF=${2:-HEAD}

[ "$MODE" = "check" ] || cannot "unknown mode '$MODE' (usage: sdlc-close-out.sh check|docs-check [<ref>] | plan-check <spec>)"
command -v git >/dev/null 2>&1 || cannot "git is not on this shell's PATH"
git rev-parse --verify --quiet "$REF^{commit}" >/dev/null 2>&1 \
  || cannot "'$REF' does not resolve to a commit in this repository"

count_record "$REF"

# Remediation text, kept anti-fabrication on purpose: steer to the true record -
# including its stated-skip form - never to manufacturing evidence.
AMEND="if the step ran, amend with its real outcome; if it was skipped or had
            nothing to check, amend with its stated form. Never invent
            evidence the session did not produce."

bad=""      # space-separated problem keys, in record order
detail=""   # the per-key report block, built by plain concatenation - command
            # substitution costs a fork each, the same budget the awk note guards
nl='
'

# status <padded-label> <key> <n> <n_empty> <singleton?> - appends the detail
# line, records problems.
status() {
  label=$1; k=$2; n=$3; e=$4; single=$5
  if [ "$n" -eq 0 ]; then
    line="MISSING - $AMEND"; bad="$bad $k"
  elif [ "$e" -gt 0 ]; then
    line="EMPTY - the key is there with nothing after the colon; state the outcome
            or the stated-skip form."; bad="$bad $k"
  elif [ -n "$single" ] && [ "$n" -gt 1 ]; then
    line="DUPLICATED ($n lines) - one line is the record; merge them."; bad="$bad $k"
  elif [ -n "$single" ]; then
    line="present"
  else
    line="present ($n lines)"
  fi
  detail="$detail  $label $line$nl"
}

status 'RED:     ' RED      "$red_n" "$red_e" ""
status 'lenses:  ' lenses   "$len_n" "$len_e" s
status 'mutation:' mutation "$mut_n" "$mut_e" s
status 'verify:  ' verify   "$ver_n" "$ver_e" s

if [ -z "$bad" ]; then
  printf 'close-out record: COMPLETE - RED(%s) lenses mutation verify - structural presence only; this does not verify the evidence is true.\n' "$red_n"
  exit 0
fi

printf 'close-out record: INCOMPLETE - problems:%s\n' "$bad"
printf '%s' "$detail"
printf 'fix: git commit --amend on the slice commit (the branch is unpushed at this step)\n'
exit 1
