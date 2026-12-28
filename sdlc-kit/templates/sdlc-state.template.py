#!/usr/bin/env python
"""SDLC state - the one file the kit's hooks read to learn whether the process is in force.

Owns the format of `<git-dir>/sdlc-state`, its append-only log `<git-dir>/sdlc-state.log`,
and the `status` block the daily commands and /sdlc quote. spec/SDLC.md *Shape* is the
canonical statement of the states; this file only implements it.

THIS IS A COMMAND STEP, NOT A HOOK. The hooks never run it - they read the first line of
the state file themselves (`off` or `paused` -> stand down; anything else, an absent or
unreadable file included -> guard), so a defect here can never disarm a guard. Any
caller may pause or turn the state off - the owner, the session's agent on its own
judgement, a harness script - and every change says who and why: `pause` and `off`
require a reason, `--by` names the caller (owner, agent, harness, or the command), and
the log keeps both for the retro to read.

FAIL DIRECTION: closed. A bad verb, an unknown state word or an unwritable file prints
one error line and exits 2 - never swallowed, never a silent success. (The hooks fail
the other way, toward guarding, on a state they do not recognize.)

The state is per clone and per linked worktree, never committed: the git directory is
resolved the way the guards resolve it (a `.git` FILE names a worktree's directory).
It takes no per-project values, so it is copied verbatim; it is launched
shell-neutrally (`python <path>`) from the repository root.

Usage:
  python .github/hooks/sdlc-state.py status
  python .github/hooks/sdlc-state.py set <state> [--phase NN] [--slice Sn]
                                       [--by <name>] [--reason <text>]
  python .github/hooks/sdlc-state.py pause "<reason>" [--by <who>]
  python .github/hooks/sdlc-state.py resume [--by <who>]     (after a pause)
  python .github/hooks/sdlc-state.py on [--by <who>]         (after an off; the same act)
  python .github/hooks/sdlc-state.py off "<reason>" [--force] [--by <who>]
  python .github/hooks/sdlc-state.py license refactor|close-out "<step>"
  python .github/hooks/sdlc-state.py context
  python .github/hooks/sdlc-state.py brief [--base <sha>]
  python .github/hooks/sdlc-state.py suite record "<the runner's summary line>"
  python .github/hooks/sdlc-state.py suite check
States: off phase slice close-out phase-end paused
Who (--by): owner | agent | harness | <command name>; defaults to the verb's command.

`license` declares a TDD-guard licence: it writes the one line the guard reads into
`<git-dir>/sdlc-tdd/<kind>-license` and says so in the guard's log. It is the hand-moved
file made a command, for a shell that may not write under `.git/`; the guard's rules are
untouched (a licence grants nothing without a counted green this session, and a test
edit still revokes the refactor one).

`context` reports the session's context size where the CLI exposes it (Claude Code: the
last main-thread `usage` block of the session's own transcript). It is a report and
never a gate: anything it cannot read prints `context: not available (<why>)`, exit 0.

`brief` is `/end-slice`'s opening facts in one call: the context line, the `status`
block, the branch, the tree, the diff against the slice base, three counts from the
guard's log since the base commit, and the slice's `actual:` line (code lines changed,
the reds the guard counted, the context size - each only where it can be read). Like `context` it is
a report: it refuses nothing, exits 0, and prints `not available` for a part it cannot
read. `--base` defaults to HEAD; a slice that already committed passes the parent of its
first commit.

`suite record` stores the identity of the tree a green full-suite run just ran on;
`suite check` says whether the tree still is that one outside its markdown files (a
directory name proves nothing: `spec/` is a test tree in some stacks). `check` FAILS TOWARD THE RUN: no record, a record it cannot read, a tree
it cannot hash - each prints `suite: owed`, exit 0. The record is this clone's and the
session's own statement that the run was green; CI stays the authority. Both verbs
hash the working tree through a scratch index, so uncommitted work counts and ignored
files do not; that writes loose objects and nothing else.
"""

import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.dont_write_bytecode = True
# The block is quoted by the commands, and an index line or a reason may hold a character
# the console's code page lacks: say UTF-8 rather than crash on the print.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, OSError):
    pass

WORDS = ("off", "phase", "slice", "close-out", "phase-end", "paused")
STATE_FILE = "sdlc-state"
LOG_FILE = "sdlc-state.log"
SUITE_FILE = "sdlc-suite"
SDLC_MD = os.path.join("spec", "SDLC.md")
RED_CLAUSE = "collection-error red signal:"
PAUSED_LINE = "paused: unguarded production write: "
VIOLATION_LINE = "VIOLATION production write without observed red: "
RED_LINE = "RED observed (exit "
INDEX = os.path.join("spec", "PROJECT_INDEX.md")


class Fail(Exception):
    pass


def repo_root():
    r = os.environ.get("SDLC_REPO_ROOT")
    if r:
        return r
    r = os.environ.get("CLAUDE_PROJECT_DIR")
    if r and os.path.exists(os.path.join(r, ".git")):
        return r
    if os.path.exists(".git"):
        return os.getcwd()
    raise Fail("not at a repository root (no .git here); run from the project root")


def git_dir(root):
    p = os.path.join(root, ".git")
    if os.path.isdir(p):
        return p
    try:
        with open(p, encoding="utf-8") as f:
            line = f.read().strip()
    except OSError:
        raise Fail("cannot read %s" % p)
    if not line.startswith("gitdir:"):
        raise Fail("%s is neither a directory nor a gitdir pointer" % p)
    g = line[len("gitdir:"):].strip().replace("\\", "/")
    if not os.path.isabs(g):
        g = os.path.join(root, g)
    if not os.path.isdir(g):
        raise Fail("worktree git directory %s does not exist" % g)
    return g


def now():
    return time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime())


def read_state(gd):
    """-> (word, keys) ; word is 'absent' for a missing or empty file."""
    try:
        with open(os.path.join(gd, STATE_FILE), encoding="utf-8") as f:
            lines = f.read().splitlines()
    except OSError:
        return "absent", {}
    if not lines or not lines[0].strip():
        return "absent", {}
    keys = {}
    for ln in lines[1:]:
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", ln)
        if m:
            keys[m.group(1).lower()] = m.group(2).strip()
    return lines[0].strip().lower(), keys


def write_state(gd, word, keys, by, reason):
    old, _ = read_state(gd)
    since = now()
    body = [word]
    for k in ("stage", "phase", "slice"):
        if keys.get(k):
            body.append("%s: %s" % (k, keys[k]))
    body.append("since: %s" % since)
    body.append("by: %s" % by)
    if reason:
        body.append("reason: %s" % reason)
    try:
        with open(os.path.join(gd, STATE_FILE), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(body) + "\n")
        with open(os.path.join(gd, LOG_FILE), "a", encoding="utf-8", newline="\n") as f:
            f.write("%s %s -> %s %s — %s\n" % (since, old, word, by, reason or "-"))
    except OSError as e:
        raise Fail("cannot write the state under %s: %s" % (gd, e))


def index_phase(root):
    """First bold line of the index's Phase section, or '' when there is none."""
    try:
        with open(os.path.join(root, INDEX), encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return ""
    m = re.search(r"^## Phase\b.*?^\*\*(.+?)\*\*", text, re.S | re.M)
    return m.group(1).strip() if m else ""


def tdd_leg(gd):
    d = os.path.join(gd, "sdlc-tdd")

    def mt(n):
        try:
            return os.path.getmtime(os.path.join(d, n))
        except OSError:
            return None
    if mt("close-out-license") is not None:
        return "CLOSE-OUT"
    if mt("refactor-license") is not None:
        return "REFACTOR"
    red, green, edit = mt("red-observed"), mt("green-observed"), mt("last-test-edit")
    if red is not None and (edit is None or red > edit) and (green is None or red > green):
        return "RED"
    if green is not None:
        return "GREEN"
    return "none observed this session"


def parse_opts(args):
    opts, rest, i = {}, [], 0
    while i < len(args):
        a = args[i]
        if a == "--force":
            opts["force"] = True
        elif a in ("--phase", "--slice", "--by", "--reason", "--base"):
            if i + 1 >= len(args):
                raise Fail("%s needs a value" % a)
            opts[a[2:]] = args[i + 1]
            i += 1
        elif a.startswith("--"):
            raise Fail("unknown option %s" % a)
        else:
            rest.append(a)
        i += 1
    return opts, rest


def status_lines(root, gd):
    word, keys = read_state(gd)
    out = []
    if word == "absent":
        out.append("state: absent - guards active by default")
    else:
        out.append("state: %s%s" % (word, "" if word in WORDS else " (unrecognized - hooks guard)"))
        for k in ("stage", "phase", "slice", "since", "by", "reason"):
            if keys.get(k):
                out.append("  %s: %s" % (k, keys[k]))
    out.append("tdd: %s" % tdd_leg(gd))
    out.append("deny: %s" % ("armed" if os.path.exists(
        os.path.join(gd, "sdlc-tdd", "deny-enabled")) else "logging"))
    out.append("index: %s" % (index_phase(root) or "no Phase line found"))
    return out


def cmd_status(root, gd):
    print("\n".join(status_lines(root, gd)))


def cmd_set(gd, args):
    opts, rest = parse_opts(args)
    if len(rest) != 1 or rest[0] not in WORDS:
        raise Fail("set needs one state word: %s" % " ".join(WORDS))
    word = rest[0]
    keys = {}
    if word == "phase" and not opts.get("phase"):
        keys["stage"] = "planning"
    if opts.get("phase"):
        keys["phase"] = opts["phase"]
    if opts.get("slice"):
        keys["slice"] = opts["slice"]
    if word in ("phase", "slice", "close-out", "phase-end") and not keys.get("phase"):
        _, old = read_state(gd)
        if old.get("phase") and word != "phase":
            keys["phase"] = old["phase"]
    write_state(gd, word, keys, opts.get("by", "hand"), opts.get("reason", ""))
    print("state: %s" % word)


def cmd_pause(gd, args):
    opts, rest = parse_opts(args)
    reason = " ".join(rest).strip() or opts.get("reason", "")
    if not reason:
        raise Fail('pause needs a reason: pause "<reason>"')
    word, keys = read_state(gd)
    if word == "off":
        raise Fail("nothing is in flight (state is off); there is nothing to pause")
    if word == "paused":
        raise Fail("already paused (stage: %s)" % keys.get("stage", "?"))
    new = {k: keys[k] for k in ("phase", "slice") if keys.get(k)}
    new["stage"] = word if word in WORDS else "phase"
    write_state(gd, "paused", new, opts.get("by", "/sdlc pause"), reason)
    print("state: paused (stage: %s)" % new["stage"])


def cmd_resume(root, gd, args, verb="resume"):
    """`resume` after a pause, `on` after an off: one act. The hooks come back to the
    stage the file saved, or, with none saved, to what the index's Phase line says."""
    opts, _ = parse_opts(args)
    word, keys = read_state(gd)
    stage = keys.get("stage")
    if word in ("paused", "off") and stage in WORDS and stage not in ("paused", "off"):
        new = {k: keys[k] for k in ("phase", "slice") if keys.get(k)}
        write_state(gd, stage, new, opts.get("by", "/sdlc " + verb), "resumed")
        print("state: %s (restored from stage:)" % stage)
        return
    if word not in ("paused", "off", "absent"):
        print("state: %s (nothing to resume)" % word)
        return
    line = index_phase(root)
    low = line.lower()
    if "between phases" in low or "pre-phase" in low:
        pick = "off"
    elif low.startswith("build") or low.startswith("stabilization"):
        pick = "phase"
    else:
        raise Fail("no saved stage and the index Phase line is unreadable (%r); "
                   "use `set <state>`" % line)
    write_state(gd, pick, {}, opts.get("by", "/sdlc " + verb),
                "resumed from the index Phase line")
    print("state: %s (no saved stage; chosen from the index: %s)" % (pick, line))


def cmd_off(gd, args):
    opts, rest = parse_opts(args)
    reason = " ".join(rest).strip() or opts.get("reason", "")
    if not reason:
        raise Fail('off needs a reason: off "<reason>" (who and why are logged)')
    word, keys = read_state(gd)
    over = keys.get("stage") if word == "paused" else word
    if over not in (None, "off", "absent") and not opts.get("force"):
        raise Fail("an arc is in flight (%s, phase %s): pass --force to turn the state "
                   "off, or /sdlc pause <reason>" % (over, keys.get("phase", "?")))
    new = {}
    if over not in (None, "off", "absent"):
        # The file keeps what was abandoned, as a pause does, so `on` can restore it;
        # the log line says it too, since the file is overwritten by the next write.
        new = {k: keys[k] for k in ("phase", "slice") if keys.get(k)}
        new["stage"] = over
        reason = "%s (in flight: %s)" % (reason, over)
    write_state(gd, "off", new, opts.get("by", "/sdlc off"), reason)
    print("state: off")


LICENSES = ("refactor", "close-out")


def cmd_license(gd, args):
    opts, rest = parse_opts(args)
    if not rest or rest[0] not in LICENSES:
        raise Fail('license needs a kind: license %s "<step>"' % "|".join(LICENSES))
    kind = rest[0]
    step = " ".join(" ".join(rest[1:]).split())
    if not step:
        raise Fail('license needs the step it is declared for: license %s "<step>"' % kind)
    d = os.path.join(gd, "sdlc-tdd")
    if not os.path.isdir(d):
        raise Fail("no guard state at %s: the TDD guards are not installed, or have not "
                   "run in this clone - there is nothing to license" % d)
    stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    try:
        with open(os.path.join(d, kind + "-license"), "w", encoding="utf-8",
                  newline="\n") as f:
            f.write(step + "\n")
        with open(os.path.join(d, "guard.log"), "a", encoding="utf-8", newline="\n") as f:
            f.write("%s [sdlc-state] %s license declared: %s\n" % (stamp, kind, step))
    except OSError as e:
        raise Fail("cannot write the licence under %s: %s" % (d, e))
    print("license: %s declared - %s" % (kind, step))
    if not os.path.exists(os.path.join(d, "green-observed")):
        print("  no counted green this session yet: the guard grants nothing on a "
              "licence until one bare test run passes")


def context_line():
    """-> (the one line, the token count or None). It never raises."""
    def no(why):
        return "context: not available (%s)" % why, None
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not sid:
        return no("this shell names no CLAUDE_CODE_SESSION_ID")
    if not re.match(r"^[A-Za-z0-9_-]+$", sid):
        return no("the session id is not one this helper reads")
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(
        os.path.expanduser("~"), ".claude")
    hits = glob.glob(os.path.join(base, "projects", "*", sid + ".jsonl"))
    if len(hits) != 1:
        return no("%d transcripts found for this session" % len(hits))
    total = None
    try:
        with open(hits[0], encoding="utf-8", errors="replace") as f:
            for ln in f:
                if '"usage"' not in ln:
                    continue
                try:
                    o = json.loads(ln)
                    if o.get("type") != "assistant" or o.get("isSidechain"):
                        continue
                    u = o["message"]["usage"]
                    total = (int(u.get("input_tokens") or 0)
                             + int(u.get("cache_creation_input_tokens") or 0)
                             + int(u.get("cache_read_input_tokens") or 0))
                except (ValueError, KeyError, TypeError, AttributeError):
                    continue
    except OSError:
        return no("the session transcript could not be read")
    if not total:
        return no("the transcript holds no main-thread usage block yet")
    return ("context: {:,} tokens at the last main-thread call (session transcript)"
            .format(total)), total


def cmd_context():
    """One line, exit 0 whatever happens: a report must never fail the step it sits in."""
    print(context_line()[0])


def git(root, args, env=None):
    """-> (exit code, stdout text). A git that cannot run is exit 127, never a raise."""
    try:
        p = subprocess.run(["git"] + list(args), cwd=root, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except OSError:
        return 127, ""
    return p.returncode, p.stdout.decode("utf-8", "replace")


def worktree_tree(root, gd):
    """The working tree as a tree id - tracked and untracked, never ignored - hashed
    through a scratch index so the real one is not touched. None when it cannot be."""
    scratch = os.path.join(gd, "sdlc-scratch-index.%d" % os.getpid())
    env = dict(os.environ)
    env["GIT_INDEX_FILE"] = scratch
    try:
        try:
            # The real index carries the stat cache: only changed files are re-hashed.
            shutil.copyfile(os.path.join(gd, "index"), scratch)
        except OSError:
            if git(root, ["read-tree", "HEAD"], env)[0] != 0:
                git(root, ["read-tree", "--empty"], env)
        if git(root, ["add", "-A"], env)[0] != 0:
            return None
        rc, out = git(root, ["write-tree"], env)
        tree = out.strip()
        return tree if rc == 0 and re.match(r"^[0-9a-f]{40,64}$", tree) else None
    finally:
        for p in (scratch, scratch + ".lock"):
            try:
                os.remove(p)
            except OSError:
                pass


def is_docs(path):
    p = path.replace("\\", "/").strip('"')
    return p.lower().endswith(".md")


def red_signal(root):
    """The text of the guard note's collection-error clause, or '' when it has none."""
    try:
        with open(os.path.join(root, SDLC_MD), encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return ""
    i = text.find(RED_CLAUSE)
    if i < 0:
        return ""
    rest = text[i + len(RED_CLAUSE):].split("\n", 1)[0]
    return rest.split("`", 1)[0].strip().rstrip(".;,").strip()


def guard_counts(root, gd, since):
    """-> (three lines from the guard's log, the reds it counted), for the lines
    stamped at or after `since`, an ISO UTC stamp. No log: one line and None."""
    try:
        with open(os.path.join(gd, "sdlc-tdd", "guard.log"), encoding="utf-8",
                  errors="replace") as f:
            lines = [ln.rstrip("\n") for ln in f if ln[:20] >= since]
    except OSError:
        return ["guard log: not available (no guard log in this clone)"], None
    paused = [ln for ln in lines if PAUSED_LINE in ln]
    files = []
    for ln in lines:
        if VIOLATION_LINE in ln:
            f = ln.split(VIOLATION_LINE, 1)[1].strip()
            if f not in files:
                files.append(f)
    nviol = sum(1 for ln in lines if VIOLATION_LINE in ln)
    reasons = []
    try:
        with open(os.path.join(gd, LOG_FILE), encoding="utf-8", errors="replace") as f:
            for ln in f:
                # The state log stamps to the minute; compare at that width.
                if ln[:16] >= since[:16] and " -> paused " in ln:
                    reasons.append(ln.rstrip("\n").split(" — ", 1)[-1])
    except OSError:
        pass
    out = ["unguarded while paused: %d%s" % (
        len(paused), (" - pause reasons: " + " | ".join(reasons)) if reasons else "")]
    out.append("guard violations: %d%s" % (
        nviol, (" - " + ", ".join(files)) if files else ""))
    sig = red_signal(root)
    if sig:
        out.append("collection-error reds: %d" % sum(1 for ln in lines if sig in ln))
    else:
        out.append("collection-error reds: n/a (the guard note has no %s clause)"
                   % RED_CLAUSE.rstrip(":"))
    return out, sum(1 for ln in lines if RED_LINE in ln)


def cmd_brief(root, gd, args):
    """Every part is a report: nothing here refuses, and a part that cannot be read
    says `not available` in its own line. Exit 0."""
    opts, _ = parse_opts(args)
    base = opts.get("base", "HEAD")
    ctx, tokens = context_line()
    out = [ctx] + status_lines(root, gd)

    rc, br = git(root, ["rev-parse", "--abbrev-ref", "HEAD"])
    br = br.strip() if rc == 0 else ""
    rc, mainref = git(root, ["symbolic-ref", "--short", "refs/remotes/origin/HEAD"])
    main = mainref.strip().split("/", 1)[-1] if rc == 0 and mainref.strip() else ""
    if not br:
        out.append("branch: not available")
    elif not main:
        out.append("branch: %s (the main branch is not known to this clone: confirm "
                   "this is not it)" % br)
    elif br == main:
        out.append("branch: %s - THIS IS THE MAIN BRANCH" % br)
    else:
        out.append("branch: %s (main branch: %s)" % (br, main))

    rc, shown = git(root, ["show", "-s", "--format=%h %cd", "--date=format-local:"
                           "%Y-%m-%dT%H:%M:%SZ", base],
                    dict(os.environ, TZ="UTC"))
    since = ""
    if rc == 0 and shown.strip():
        out.append("base: %s" % shown.strip())
        since = shown.strip().split(" ", 1)[1]
    else:
        out.append("base: not available (%s is not a commit here)" % base)

    rc, st = git(root, ["status", "--short"])
    if rc != 0:
        out.append("status: not available")
    else:
        rows = [ln for ln in st.splitlines() if ln.strip()]
        out.append("status: %d path(s)%s" % (len(rows), "" if rows else " - clean"))
        out.extend(rows[:60])
        if len(rows) > 60:
            out.append("  ... %d more" % (len(rows) - 60))

    tree = worktree_tree(root, gd) if since else None
    if tree:
        rc, stat = git(root, ["diff", "--stat", base, tree])
        stat = stat.rstrip("\n")
        out.append("diff --stat %s (the tree as it stands, untracked files included):"
                   % base)
        out.append(stat if stat else "  nothing since the base")
    else:
        out.append("diff --stat: not available")

    counts, reds = guard_counts(root, gd, since) if since else (
        ["guard log: not available (no base to date it from)"], None)
    out.extend(counts)

    actual = "actual: not available"
    if tree:
        rc, num = git(root, ["diff", "--numstat", base, tree])
        if rc == 0:
            n = 0
            for ln in num.splitlines():
                parts = ln.split("\t")
                if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit() \
                        and not is_docs(parts[2]):
                    n += int(parts[0]) + int(parts[1])
            actual = "actual: %d lines changed" % n
            if reds is not None:
                actual += ", %d reds counted" % reds
            if tokens:
                actual += ", %dk context at close-out" % int(round(tokens / 1000.0))
    out.append(actual)
    print("\n".join(out))


def cmd_suite(root, gd, args):
    opts, rest = parse_opts(args)
    mode = rest[0] if rest else ""
    path = os.path.join(gd, SUITE_FILE)
    if mode == "record":
        line = " ".join(" ".join(rest[1:]).split())
        if not line:
            raise Fail('suite record needs the runner\'s summary line: '
                       'suite record "<line>"')
        tree = worktree_tree(root, gd)
        if not tree:
            raise Fail("cannot hash the working tree (git add or write-tree failed); "
                       "nothing recorded, so the next check reads owed")
        stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write("tree: %s\nwhen: %s\nline: %s\n" % (tree, stamp, line))
        except OSError as e:
            raise Fail("cannot write %s: %s" % (path, e))
        print("suite: recorded - green at %s, %s, %s" % (tree[:9], stamp, line))
        return
    if mode != "check":
        raise Fail('suite needs a mode: suite record "<summary line>" | suite check')

    def owed(why):
        print("suite: owed - %s" % why)
    keys = {}
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for ln in f:
                m = re.match(r"^(tree|when|line):\s*(.*)$", ln.rstrip("\n"))
                if m:
                    keys[m.group(1)] = m.group(2).strip()
    except OSError:
        return owed("no record")
    if not (re.match(r"^[0-9a-f]{40,64}$", keys.get("tree", ""))
            and keys.get("when") and keys.get("line")):
        return owed("the record is unreadable")
    tree = worktree_tree(root, gd)
    if not tree:
        return owed("the working tree could not be hashed")
    rc, names = git(root, ["diff", "--name-only", keys["tree"], tree])
    if rc != 0:
        return owed("the recorded tree is no longer in this clone")
    changed = [n for n in names.splitlines() if n.strip() and not is_docs(n)]
    if changed:
        return owed("%d file(s) changed since %s: %s%s" % (
            len(changed), keys["when"], ", ".join(changed[:5]),
            ", ..." if len(changed) > 5 else ""))
    print("suite: current - green at %s, %s, %s" % (keys["tree"][:9], keys["when"],
                                                    keys["line"]))


def main(argv):
    if not argv:
        raise Fail("usage: sdlc-state.py status|set|pause|resume|on|off|license|context"
                   "|brief|suite")
    verb, rest = argv[0], argv[1:]
    if verb == "context":
        cmd_context()
        return
    root = repo_root()
    gd = git_dir(root)
    if verb == "status":
        cmd_status(root, gd)
    elif verb == "set":
        cmd_set(gd, rest)
    elif verb == "pause":
        cmd_pause(gd, rest)
    elif verb in ("resume", "on"):
        cmd_resume(root, gd, rest, verb)
    elif verb == "off":
        cmd_off(gd, rest)
    elif verb == "license":
        cmd_license(gd, rest)
    elif verb == "brief":
        cmd_brief(root, gd, rest)
    elif verb == "suite":
        cmd_suite(root, gd, rest)
    else:
        raise Fail("unknown verb %r" % verb)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except Fail as e:
        print("sdlc-state: %s" % e)
        sys.exit(2)
