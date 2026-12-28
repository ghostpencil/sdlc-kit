# SDLC Update

Bring this project's kit-owned files forward to a newer kit release without destroying
anything the project has recorded. Every installed file is classified against the
manifest of the version the project is **on**: files that provably match are safe to
overwrite, files that differ are the owner's call, and project-owned files are never
touched. Process reference: the ownership split below; the kit's home repository README
(*Updating an adopted project*) states this same procedure for humans — if this command
and that section disagree, the kit has a bug; trust the manifest math and report it.

Prime directive: **never overwrite what is not provably unmodified, and never touch what
the project owns.**

| Path in this project | Owner | Update behavior |
|---|---|---|
| `.claude/commands/*.md` (from the kit's `commands/` and `reference/REVIEW_LENSES.md` — and from `skills/` too on kits ≤ 0.13.0) | kit | overwrite when provably unmodified; owner decides when drifted |
| `.claude/skills/*/SKILL.md` (+ `tdd/tdd-references/`, from the kit's `skills/`; this mapping starts at 0.14.0) | kit | same rule — the two skills setup only offers (`python-pro/`, `hypothesis-tests/`) are updated only where already installed; on a project coming from ≤ 0.13.0 these are *new* files and their `.claude/commands/` originals are *removed* |
| `.claude/agents/*.md` (from kits 0.6.0–0.9.0; the `agents/` mapping was retired in 0.10.0) | kit | classified for the transition — removed when provably unmodified; owner decides when drifted |
| `.github/skills/*/SKILL.md` (Copilot: the kit commands, packaged) | kit | same rule, but compared with the frontmatter block stripped — see step 3 |
| `.github/agents/explore.agent.md` (Copilot: the read-only sweep profile) | kit | same rule; compared against `templates/explore.agent.template.md`, which it copies verbatim |
| `.github/hooks/sdlc-close-out.sh` (both CLIs: the close-out evidence checker, from 0.20.0) | kit | same rule; compared against `templates/close-out.template.sh`, which it copies verbatim — one of the four kit-owned files in that directory (five on a project holding the retired backstop wiring); its other neighbors are project-owned |
| `.github/hooks/sdlc-impact.py` (both CLIs: the architecture-impact adapter, from 0.28.0) | kit | same rule; compared against `templates/sdlc-impact.template.py`, copied verbatim. Installed unconditionally and inert without an Understand Anything graph, so it is never offered or declined |
| `.github/hooks/sdlc-cosmetic.py` (both CLIs: the cosmetic-edit classifier, from 0.34.0) | kit | same rule; compared against `templates/sdlc-cosmetic.template.py`, copied verbatim. Installed unconditionally — it can only grant an exemption, so it is never offered or declined |
| `.github/hooks/sdlc-state.py` (both CLIs: the SDLC state helper, from 0.39.0) | kit | same rule; compared against `templates/sdlc-state.template.py`, copied verbatim. Installed unconditionally — it is a command step the hooks never run, so it is never offered or declined |
| `.github/hooks/sdlc-close-out.json` (Copilot: the stop-time backstop's wiring, 0.22.0–0.37.1, present only where accepted; retired in 0.38.0) | kit | classified for the transition — compared against `templates/close-out-hook.template.json` in the old manifest, and removed by step 5's removal clause when provably unmodified; owner decides when drifted |
| `CLAUDE.md`, `README.md` (where setup instantiated it — from 0.25.0), `spec/*.md`, `.claude/settings.json`, `.github/hooks/*.json` other than `sdlc-close-out.json`, `.github/hooks/sdlc-gate.sh`, `.github/hooks/sdlc-gate-claude.sh`, `.github/hooks/sdlc-tdd-guard.sh`, `.github/hooks/sdlc-tdd-guard.py`, `.github/hooks/sdlc-skill-ledger.sh` | project | never overwritten — they hold the gate baseline, the project's own gate commands, the TDD-guard patterns, owner decisions, backlog, gotchas |
| `.github/copilot-instructions.md`, `AGENTS.md` | project | never written, never overwritten, never removed. Setup does not create either (`reference/COPILOT.md`); if one is present, a project put it there |

**Which of those rows apply here is recorded, not guessed:** `spec/PROJECT_INDEX.md`
names the project's agent CLI (`Claude Code` / `Copilot CLI` / `both`). A project on
both holds the eight commands twice — once user-typed under `.claude/commands/`, once
packaged under `.github/skills/` — and both copies update.

## How to use

`/sdlc-update` — update to the latest release. `/sdlc-update v0.4.0` — a specific one.

Paths written `reference/…` in this command read from step 2's clone of the kit
(`/tmp/kit/sdlc-kit/reference/…`), never from the project — an adopted repo need not
hold the kit folder, and only `REVIEW_LENSES.md` is installed from that directory.

**When to run it: at a phase/arc boundary, never with an arc in flight.** An update
mid-arc changes the rules governing slices already scoped, and which kit version
governed which slice becomes unreconstructable afterward. If a mid-arc update is truly
unavoidable, record the version change against the affected slices in
`spec/PROJECT_INDEX.md` before continuing.

## Workflow

### 1. Establish both versions

- Read the project's version from `spec/SDLC.md` (*Kit version: X.Y.Z*). Do not guess
  and do not assume the newest: classification runs against the manifest of the version
  the project is *on*, which is what makes "unmodified" provable rather than hopeful.
- Read the project's agent CLI from `spec/PROJECT_INDEX.md` (*Agent CLI:*). It decides
  which directories step 3 enumerates. Absent — projects adopted before 0.14.0 have no
  such line — infer it from what the repo holds (`.claude/settings.json` vs the
  Copilot gate pair `.github/hooks/sdlc-gate.*`; the directory alone proves nothing
  from 0.20.0, when the both-CLIs `sdlc-close-out.sh` moves in), state the
  inference to the owner, and have them confirm it; the
  update writes the line as part of landing, so the next update reads rather than infers.
  When the line is present, glance at the same evidence anyway: a recorded CLI the
  repo's own artifacts contradict (a `Copilot CLI` line beside no `.github/`
  install, a `Claude Code` line beside no `.claude/`) is a finding for the owner
  before anything is copied, never a value to proceed on — every later step trusts
  this line.
- The target is the argument, or the newest release tag.
- No stamp, or a stamp reading `unknown (pre-0.2.0)` → the project predates manifests.
  Clone the kit repo (step 2) and follow the *No version stamp* section of its root
  `README.md` to establish the version once, then continue here — after this update the
  project is stamped and never needs that section again.

### 2. Get both versions of the kit

```bash
git clone https://github.com/ghostpencil/sdlc-kit /tmp/kit      # holds the target
git -C /tmp/kit worktree add /tmp/kit-old vX.Y.Z                # the version you are on
```

### 3. Classify every installed file

Compare every installed file — `.claude/commands/`, `.claude/skills/`, `.claude/agents/`,
`.github/skills/`, `.github/agents/` and the kit-owned `.github/hooks/` files (four, plus
the retired `sdlc-close-out.json` where present), as the script below enumerates them —
against the **old** version's manifest. Hash committed content (`git cat-file -p :path`),
never the working tree — an unpinned checkout on Windows holds CRLF and would report every
file as drifted, uniformly and plausibly wrong.

```bash
cd <project root>
MAN=/tmp/kit-old/sdlc-kit/MANIFEST.sha256

for f in $(git ls-files .claude/commands .claude/skills .claude/agents \
                        .github/skills .github/agents \
                        .github/hooks/sdlc-close-out.sh \
                        .github/hooks/sdlc-close-out.json \
                        .github/hooks/sdlc-impact.py \
                        .github/hooks/sdlc-cosmetic.py \
                        .github/hooks/sdlc-state.py); do
  have=""
  case "$f" in
    .github/hooks/sdlc-close-out.sh)
      base=sdlc-close-out.sh
      # one of the FOUR kit-owned files in .github/hooks/ — copied verbatim, no
      # project values. Their neighbors are project-owned and deliberately NOT in
      # the pathspec above: this loop must never classify the gate, guard, or
      # ledger scripts.
      want=$(awk '$2 == "templates/close-out.template.sh" {print $1}' "$MAN") ;;
    .github/hooks/sdlc-close-out.json)
      base=sdlc-close-out.json
      # the retired stop-time backstop's Copilot wiring (0.22.0-0.37.1), present
      # only where the offer was accepted (git ls-files skips it otherwise).
      # Classified so step 5's removal clause can delete it when unmodified.
      want=$(awk '$2 == "templates/close-out-hook.template.json" {print $1}' "$MAN") ;;
    .github/hooks/sdlc-impact.py)
      base=sdlc-impact.py
      # the second kit-owned file: the architecture-impact adapter (0.28.0), copied
      # verbatim on both CLIs. A project updating FROM a pre-0.28.0 kit has no such
      # file, so git ls-files skips it and the add happens at step 5 like any other
      # new install — this branch classifies it on every update after that.
      want=$(awk '$2 == "templates/sdlc-impact.template.py" {print $1}' "$MAN") ;;
    .github/hooks/sdlc-cosmetic.py)
      base=sdlc-cosmetic.py
      # the third: the cosmetic-edit classifier (0.34.0), verbatim on both CLIs;
      # absent before 0.34.0, so it is added at step 5 the first time, like the third.
      want=$(awk '$2 == "templates/sdlc-cosmetic.template.py" {print $1}' "$MAN") ;;
    .github/hooks/sdlc-state.py)
      base=sdlc-state.py
      # the fourth: the SDLC state helper (0.39.0), verbatim on both CLIs; absent
      # before 0.39.0, so it is added at step 5 the first time.
      want=$(awk '$2 == "templates/sdlc-state.template.py" {print $1}' "$MAN") ;;
    .claude/commands/*)
      base=${f#.claude/commands/}
      # commands/ and reference/REVIEW_LENSES.md install here. So did skills/ on kits
      # <= 0.13.0 — keep that prefix: it is what classifies a project still on one of
      # those versions, and dropping it would report every vendored skill UNKNOWN.
      want=$(awk -v b="$base" \
        '$2 == "commands/" b || $2 == "skills/" b || $2 == "reference/" b {print $1}' "$MAN") ;;
    .claude/skills/*)
      base=${f#.claude/skills/}
      # skills/ installs one directory per skill here from 0.14.0 on; base already
      # carries the directory (tdd/SKILL.md, tdd/tdd-references/tests.md).
      want=$(awk -v b="$base" '$2 == "skills/" b {print $1}' "$MAN") ;;
    .claude/agents/*)
      base=${f#.claude/agents/}
      # agents/ installed into .claude/agents/ on kits 0.6.0–0.9.0; the mapping was
      # retired in 0.10.0, so these classify here for the removal clause in step 5.
      # (Against a pre-0.6.0 manifest they classify UNKNOWN — the denominator check
      # still counts them.)
      want=$(awk -v b="$base" '$2 == "agents/" b {print $1}' "$MAN") ;;
    .github/skills/*/SKILL.md)
      # Copilot packaging: a frontmatter block, one blank line, then the kit command
      # verbatim. Strip that block and the file must hash to commands/<name>.md — which
      # is why setup specifies the shape exactly and inserts nothing else.
      base=${f#.github/skills/}; base=${base%/SKILL.md}
      want=$(awk -v b="commands/$base.md" '$2 == b {print $1}' "$MAN")
      have=$(git cat-file -p ":$f" | awk \
        'NR==1 && $0=="---" {fm=1; next} fm && $0=="---" {fm=0; blank=1; next}
         fm {next} blank && $0=="" {blank=0; next} {blank=0; print}' |
        sha256sum | cut -d' ' -f1)
      base="$base (packaged skill)" ;;
    .github/agents/explore.agent.md)
      base=explore.agent.md
      # copied verbatim from the template — it carries no placeholders to resolve.
      want=$(awk '$2 == "templates/explore.agent.template.md" {print $1}' "$MAN") ;;
    *) base=$f; want="" ;;
  esac
  [ -n "$have" ] || have=$(git cat-file -p ":$f" | sha256sum | cut -d' ' -f1)
  if   [ -z "$want" ];        then echo "UNKNOWN   $base"
  elif [ "$want" = "$have" ]; then echo "UNCHANGED $base"
  else                             echo "DRIFTED   $base"
  fi
done
```

Three checks on the check — required, because each failure mode produces a plausible
result rather than an error:

- **Denominator.** The loop must print exactly as many lines as
  `git ls-files .claude/commands .claude/skills .claude/agents .github/skills
  .github/agents .github/hooks/sdlc-close-out.sh .github/hooks/sdlc-close-out.json
  .github/hooks/sdlc-impact.py .github/hooks/sdlc-cosmetic.py
  .github/hooks/sdlc-state.py | wc -l` — the same
  pathspec list
  the loop walks, so the two cannot
  drift apart. Fewer means the matching dropped files (`tdd-references/` lives two
  directories down and is the usual casualty). On a Copilot project the count includes
  files under `.github/` that a Claude-only project does not have, and on a "both"
  project the eight commands are counted twice, once per copy; a count that looks too
  high is the recorded CLI telling the truth, not an error.
- **Never probe for a path with `git cat-file … | sha256sum`.** A pipeline reports the
  *last* command's status, so a missing path hashes empty input and silently matches
  the wrong thing. Look paths up in the manifest, as above.
- **The frontmatter strip fails safe, and that is the point.** If it breaks, it yields
  the hash of nothing, which matches no manifest entry, so the file classifies
  `DRIFTED` and reaches the owner. A strip that silently *succeeded* on the wrong bytes
  would report a modified command as untouched — so if every packaged skill classifies
  `DRIFTED` at once, suspect the strip before suspecting eight simultaneous edits.

### 4. Present the plan — the main owner halt

Before writing anything, show the owner the full classification plus the changelog
entries marked *[installable]* for every version being skipped. Open with a
plain-English executive summary in bullets — current version, target, what changes
behaviorally — and put every per-file `DRIFTED` call to the owner **numbered and
explicitly marked** (`Decision 1: <file> — keep / overwrite / merge`), each with its
diff as detail below; the classification table follows the summary, never replaces it.

Report **content-changed counts separately from touched counts**: how many files the
update will rewrite with genuinely different committed content, versus how many it
merely touches (line-ending or whitespace churn, byte-identical replacements). "5
changed, 19 touched" keeps the reader looking at the 5; a flat "24 modified" is two
dozen known-meaningless entries hiding the one that matters — which is exactly how a
486-line deletion once went unread inside an update commit. Then:

- `UNCHANGED` → provably untouched since adoption; will be overwritten with the target
  version. No per-file question.
- `DRIFTED` → someone edited it, often deliberately — `spec/SDLC.md` explicitly invites
  fixing a command that disagrees with it. Show the diff against both versions; the
  owner decides per file (keep / overwrite / merge). **Never auto-overwrite a drifted
  file.**
- `UNKNOWN` → not from the kit. Left alone, no question asked.

**Then the friction this release may close — every live entry, not a filtered few.**
List each entry in `spec/PROJECT_INDEX.md` *Kit friction log* still `open` or absorbed
as `RULING OPEN`, and beside each the changelog entry in the update range that
addresses it, quoted, or `nothing in range`. Visit them all — where the log is too
long to list entry by entry, entries about one subject may be shown as a group, each
group with its **count and one member quoted**, and **the group counts summing to the
number of live entries, stated** — a sum that falls short is an entry dropped. They
are all visited because the log has no field
naming the file an entry implicates, so a filter has nothing to match on, and an
entry's own words are the only evidence. The cost of skipping this is measured: an
adopter's update shipped the exact fix for two such entries, the guard applied it 84
times, and both stayed `RULING OPEN` for seven weeks because nothing asked. A
`RULING OPEN` entry with a match is proposed for closure at step 6, after the verify;
an `open` one is left for the next `/sdlc-retro`, whose carry-forward re-checks it
against the upstream artifact.

**A template hunk that lies wholly inside a `<!-- SETUP:` comment is not handed over.**
From 0.43.0 a comment in a template is an instruction to `/sdlc-setup`, tagged
`<!-- SETUP:` and deleted when setup resolves the placeholder under it; what a later
reader needs is body text. So such a hunk matches nothing in an adopted project and
concerns setup only: skip it, and state how many were skipped. Where one changes what a
resolved note must say — a guard rule the note lists, a record a row carries — that
release's note in step 5 says so, and that note is what is folded. A project that
still holds the comments (0.43.0's note offers their removal) is shown the hunk as
before.

**Then the process-file rules an earlier update may have missed — every marker, from
the first.** `spec/SDLC.md` is project-owned, so a rule reaches it only by the owner
folding the template diff, and each update hands over only the diff from the
installed version forward. A rule missed at an earlier hop sits below every later
diff, and the spec, which wins over the commands, goes on stating the old rule. One
adopter's spec missed two releases' rules this way, each found by chance, and a
reading of three adopters' specs found six more. So for **every** row below whose
version is no newer than the target, whatever the installed version, write the marker
to a one-line file (ten markers hold a `'`, so no shell quoting carries every one) and
run `tr '\r\n\t' '   ' < spec/SDLC.md | tr -s ' ' | grep -cF -f <that file>` — line
breaks, CRs and tabs folded into single spaces, because a spec hard-wraps and a phrase
split across two lines is not absent. Skip a row already answered: `Fold marker
answered:` lines (below) live in `spec/PROJECT_INDEX_HISTORY.md` under *Fold markers
answered*, and in *Records* until 0.43.1's note moves them; a history file that does
not exist holds no answers. List
each absent marker at this halt with its rule and the current template's text for
that rule, as a numbered decision (`Decision N: <version> <rule> — fold now / reworded
on purpose`). An absence is a question, not proof: a spec that tags the phrase
`(kit X.Y.Z)`, splits it with markup, or holds the rule in its own words hides a rule
it holds, so read the section before you call it missing. A fold the owner takes goes
into this update's spec change. A "reworded on purpose" answer is recorded once in
`spec/PROJECT_INDEX_HISTORY.md`, in its `## Fold markers answered` section (added at the
end of the file where it has none; later phase closes append after it): `Fold marker
answered: <version> "<marker>" — reworded on purpose (<date>)`. Where the file is absent it is created with the header `/end-phase` gives
it, and that header names the section. Without the record the question would come back
at every update; in *Records*, which every slice loads, ten of them were 2 KB that only
this command reads.

The markers are phrases from the current `SDLC.template.md`, one line each, and each
occurs there exactly once. **The table starts at the first release** (0.43.0 added the
rows older than 0.15.0): a rule the template had at 0.14.1 and still has is a row here,
so a project adopted early meets them all at its first update on 0.43.0 or later —
expect a long list once, and expect many to be a rule the spec holds in its own words. Where a later release rewrote a rule, the marker follows the
rewrite. Several rows are rules the template gained with **no** fold instruction in
their release's note, which is how they were missed. A note dated before 0.32.0 is in
`reference/UPDATE_NOTES.md`, not in step 5. A release that changes a rule in
`SDLC.template.md` adds or moves its row here.

| Version | Rule | Marker |
|---|---|---|
| 0.2.0 | a gap becomes a question or a decision | `never an assumption` |
| 0.2.0 | an owner decision is recorded where it was made | `Owner decisions are recorded where they were made` |
| 0.3.0 | where local and CI disagree, CI wins | `CI is authoritative` |
| 0.3.0 | a count that holds still may mean the checker stopped looking | `A count can also hold still because the checker stopped looking` |
| 0.3.0 | a new gate dependency is recorded and added to CI | `A gate dependency discovered by a contributor's red run` |
| 0.5.0 | a backlog entry's cause is re-derived before the fix | `re-derive the entry's stated cause` |
| 0.5.0 | a new guard is made to fail once | `made to disagree` |
| 0.5.0 | the review asks who consumes a changed path | `who **consumes** each changed error/return path` |
| 0.6.0 | parallel work is read-only | `Parallelism is read-only fan-out only` |
| 0.7.0 | the coverage floor raises by procedure | `The floor raises by procedure, not by rule alone` |
| 0.8.0 | the hotfix exception | `The hotfix exception` |
| 0.8.0 | the deploy outcome is verified | `verified outcome` |
| 0.9.0 | an inert-ship claim quotes the production artifact | `ships inert` |
| 0.9.0 | each consequence names the lever that disables it alone | `disables it **alone**` |
| 0.9.0 | the red baseline moves by procedure | `The baseline moves by procedure, not by ambition` |
| 0.9.0 | the close asks what the deploy turned on | `what did this deploy turn on` |
| 0.9.0 | a gotcha seen in three slices becomes a check | `A gotcha recorded in three consecutive slices` |
| 0.9.0 | a review finding is verified against the source | `Every finding is verified` |
| 0.9.0 | the retro is offered, not required | `is **offered**, not required` |
| 0.9.0 | acceptance runs in the owner's shell | `the **owner's** shell` |
| 0.11.0 | an exit criterion names what observes it | `what observes them and when` |
| 0.11.0 | the whole-arc review waits for every reviewer | `reviewer has returned` |
| 0.11.0 | no claimed fix without a test pinning it | `may not claim a fix that has no test pinning it` |
| 0.11.0 | the review is read-only in the shared tree | `read-only in the shared tree` |
| 0.11.0 | a remediation command is scoped to what the control flags | `scopes that command to the population` |
| 0.14.0 | a pass not observed is not a pass | `A pass not observed is not a pass` |
| 0.15.0 | a RED is observed and recorded as it happens | `RED is observed, not assumed` |
| 0.15.0 | the slice verification step | `exercise the changed behavior through the path` |
| 0.15.0 | the friction log's one entry shape | `<friction> — open` |
| 0.17.0 | a finding against a ratified decision takes halt 3 | `is a spec conflict and takes this halt` |
| 0.17.0 | the coverage floor is proven to fire | `prove it fires — once` |
| 0.17.0 | the run's log is part of acceptance | `log output is part of the acceptance` |
| 0.20.0 | the record is verified after the commit | `Verify the record: run the close-out checker` |
| 0.20.0 | the `RED:` zero-form | `behavior batches writing the zero-form` |
| 0.23.0 | the product contract | `is the current-truth statement of owner-ratified` |
| 0.23.0 | the *Records* section | `The per-project record the close-outs run on` |
| 0.23.0 | closed items retire at phase close | `Closed items retire at phase close` |
| 0.26.0 | the index line budget | `budget of 25` |
| 0.27.0 | a friction line closes only with an outcome | `implemented in <commit>` |
| 0.27.0 | a retro's absorption does not close a gotcha | `absorption records that the finding was transmitted` |
| 0.27.0 | a check records its negative verdict | `check records its verdict whether or not` |
| 0.27.0 | a mutation is undone by inverting the edit | `inverting the edit that made it` |
| 0.27.0 | a backlog entry starts with its number, the next integer up | `with its number, a full stop and a space, and the number` |
| 0.29.0 | a control row records its catch and reach | `flagged state arises in ordinary operation` |
| 0.29.0 | the baseline names its commit | `commit it was measured at` |
| 0.31.0 | `verify:` names what it did not exercise | `not exercised: <what could not be reached` |
| 0.32.0 | the docs-only slice | `A docs-only slice is declared here` |
| 0.33.0 | a graph built inside the change set reads current | `one built on a sibling branch` |
| 0.34.0 | a cosmetic edit keeps a slice docs-only | `docs-only only on the cosmetic` |
| 0.35.0 | the graph refresh switch line | `phase-end coverage-report` |
| 0.35.0 | the scripted mutation runner | `whole-file restore is a scripted runner's, byte-exact` |
| 0.35.0 | the approved libraries record | `### Approved libraries` |
| 0.35.0 | a draft PR for CI is not the phase PR | `PR opened only so CI runs` |
| 0.35.0 | a restored mutation is confirmed by a bare run | `restored and confirmed green by a` |
| 0.36.0 | the architecture graph record | `### Architecture graph` |
| 0.37.0 | the index carries no coverage-floor figure | `the index points here` |
| 0.37.0 | the phase close stamps an unstamped baseline | `An unstamped gate baseline is stamped here` |
| 0.37.1 | the coverage floor records its catch and reach | `The proof's catch is recorded on` |
| 0.38.0 | slice step 6 is the close-out licence, not the quality pass | `Close-out licence, where the TDD guards are installed` |
| 0.39.0 | the SDLC state | `whether the process is in force right now` |
| 0.40.0 | any caller may pause or turn the state off | `Any caller may pause or turn the state off` |
| 0.41.0 | a changed test double triggers its lens | `added or changed a test double` |
| 0.41.0 | a verification says what it writes | `acceptance-checklist step that runs a command` |
| 0.41.0 | an arc reaching production state is run for real | `reaches production state takes that run` |
| 0.41.0 | the old-value search runs again after the writes | `runs again as the close's last bookkeeping act` |
| 0.41.0 | the retro offer quotes the friction log | `oldest open entry's date` |
| 0.41.0 | `verify:` names its route | `names its route: the skill dispatched` |
| 0.41.0 | backlog numbers are checked unique at every slice close | `which counts the open entries and names any number used twice` |
| 0.41.0 | a docs-only slice states its verification skipped | `states the skip` |
| 0.42.0 | a close replaces current text instead of stacking it | `A close replaces; it does not stack` |
| 0.42.0 | a *Records* row holds the current record | `A row holds the current record, not its history` |
| 0.42.0 | an always-loaded file holds only what every session needs | `A file loaded into every session holds only what every session needs` |
| 0.42.0 | the backlog maximum spans the index and its history file | `and its history file together` |
| 0.42.0 | the observer reports bytes | `reports the bytes every session pays for` |
| 0.42.0 | one spec-loading row covers every appendix | `the one appendix row in` |
| 0.43.0 | the backlog is a file of its own | `The deferred backlog is` |
| 0.43.0 | one number, one home | `One number, one home.` |
| 0.43.0 | a declined control keeps its dated line | `A declined control keeps its line, with the date.` |
| 0.43.0 | the coverage floor only ever raises | `The floor only ever raises.` |
| 0.43.0 | the approved-libraries list is claim-only | `This is the one home for the list.` |
| 0.43.0 | the model pin statement is claim-only | `A pin statement here is claim-only between edits` |
| 0.43.1 | a closing marker goes on the entry's numbered line | `any closing marker off its entry` |
| 0.43.1 | `MISPLACED` is fixed before the push | `MISPLACED` |
| 0.43.1 | answered fold markers live in the history file | `is answered once, and the answer is` |
| 0.44.0 | a Runtime Convention is a ruling, never deferred as style | `*Runtime Conventions* is a ruling of the same` |
| 0.44.0 | a delegated acceptance is recorded as one | `agent-run at owner's request` |
| 0.44.0 | a recipe choice setup offers leaves a dated line | `A recipe choice setup` |
| 0.44.0 | the graph's build commit is read from two places | `The build commit is read from two places` |
| 0.44.0 | the phase-end graph check reports and never rebuilds | `The check reports; it never rebuilds.` |
| 0.44.0 | the plan asks whether code lands under an exempt path | `phase puts production code under a path the guards` |
| 0.44.0 | a decision about an outside tool quotes its evidence | `quotes its evidence**: the tool's own output` |
| 0.44.0 | each slice carries a size line | `a size line each` |
| 0.44.0 | orient searches the backlog for the slice's own identifier | `for this slice's own identifier` |
| 0.44.0 | a slice too big for a session is split at the scope halt | `is split here, at the halt` |
| 0.44.0 | an interrupt escaping the runner is not a red | `escaping the runner is not a red` |
| 0.44.0 | the slice close reads the guard's log | `the close first reads the guard's log` |
| 0.44.0 | the `lenses:` line holds verdict and anchor only | `each verdict and its anchor and nothing more` |
| 0.44.0 | a `docs-check` line is quoted only when it is not clean | `line is quoted in full only when its verdict` |
| 0.44.0 | CI is read after the push, three outcomes | `Then read CI for the pushed head` |
| 0.44.0 | halt 4's list carries the arc's `not exercised:` clauses | `said they never ran` |
| 0.44.0 | the owner types one command that writes its transcript | `writes its own transcript to a file` |
| 0.44.0 | the merge halt carries the acceptance delta | `The halt carries the acceptance delta.` |
| 0.44.0 | a deferred must-fix carries its operating restriction | `A must-fix deferred past the merge carries its` |
| 0.44.0 | the merge deletes the arc branch | `The merge deletes the arc branch` |
| 0.44.0 | the second old-value search leaves a clause in the commit | `search again: N values` |
| 0.44.0 | the phase close states the guard's mode line | `arm deny?` |
| 0.45.0 | each slice row cites the ids it builds, by part where split | `the decision and behavior ids it builds` |
| 0.45.0 | every decision and behavior is named in *Slices* | `Every decision and behavior is named` |
| 0.45.0 | `plan-check` runs before approval | `mode reads the spec` |
| 0.46.0 | a command reads the section it names, never the file | `never the whole file` |
| 0.46.0 | a halt that sends work back has one shape | `is not built in the session that asked` |
| 0.46.0 | each command states its tier; `/end-slice` stays on the build's model | `stays on the model the slice was built on` |
| 0.46.0 | nothing writes to the tree while the suite runs | `Nothing writes to the tree while the suite runs` |
| 0.46.0 | the phase spec is written so a slice reads its own part | `a slice can read its own part` |
| 0.46.0 | orient reads by section, and states tier and context size | `what this slice needs, by section` |
| 0.46.0 | the licence is declared through the state helper | `license close-out "<step>"` |
| 0.46.0 | the review runs inline or in a fresh context | `by one read-only reviewer in a fresh context` |
| 0.46.0 | the suite runs once per close-out, at the commit step | `every step, once, on the tree as it now stands` |
| 0.47.0 | adjacent small slice rows are merge candidates | `two small rows with no` |
| 0.47.0 | size lines are read against recorded actuals at planning | `the estimates are read against them` |
| 0.47.0 | the scope halt reads the arc's actuals | `its size line read against` |
| 0.47.0 | the whole suite is owed only when code changed since its last green run | `tree of its last green full run` |
| 0.47.0 | the close-out opens with one call for its facts | `sdlc-state.py brief` |
| 0.47.0 | a close skips the test step only on `suite: current` | `The test step is skipped only on` |
| 0.47.0 | the slice's actuals are written under its row | `reds the guard counted` |
| 0.47.0 | a recurring friction raises a count; a project-side fix closes as routed | `raises that line's count` |
| 0.47.0 | the phase close runs the suite only when owed | `its test step only where` |
| 0.47.0 | a hand-back's detail is written by exception; no narration between steps | `The detail under a summary is written by exception.` |
| 0.47.0 | a friction line routed to the backlog retires at the next close | `at the first close after that date` |

### 5. Apply

- Copy the target version's files over the `UNCHANGED` set and whatever `DRIFTED` files
  the owner released — plus any files **new in the target's install set**, which
  classification never saw because the project does not hold them yet. Sources and
  destinations follow the per-CLI table in `sdlc-setup.md` New mode step 5 — **plus
  step 6's kit-owned artifacts, `templates/close-out.template.sh` →
  `.github/hooks/sdlc-close-out.sh` (both CLIs, verbatim), and
  `templates/sdlc-impact.template.py` → `.github/hooks/sdlc-impact.py` (from 0.28.0)
  and `templates/sdlc-cosmetic.template.py` → `.github/hooks/sdlc-cosmetic.py` (from
  0.34.0) and `templates/sdlc-state.template.py` → `.github/hooks/sdlc-state.py` (from
  0.39.0), both CLIs, verbatim — all of which live outside the step-5 table because
  they install beside the hooks** — the
  *Agent CLI:* line says which column applies, and "both" gets both columns. Claude
  Code column: `sdlc-kit/commands/` into `.claude/commands/`. Copilot column: each
  command re-packaged into `.github/skills/<name>/SKILL.md` by that step's packaging
  rule — **keeping the existing frontmatter block**, since the owner may have edited
  its `description`, and replacing only the body below it — and
  `templates/explore.agent.template.md` copied over `.github/agents/explore.agent.md`.
  On either CLI: `sdlc-kit/reference/REVIEW_LENSES.md` into `.claude/commands/`, and
  the `sdlc-kit/skills/<name>/` directories into `.claude/skills/<name>/` — **the four
  setup always installs (`tdd/`, `mutation-testing/`, `diff-review/`,
  `change-verify/`) unconditionally, so a missing one is restored; the two setup only
  offers to Python projects (`python-pro/`, `hypothesis-tests/`) only where the
  project already has them.** Setup records no answer to that offer, so presence is the
  only evidence it was accepted, and copying "each directory" put both into a Java
  project as live, model-invocable instructions. Each is copied whole
  so `tdd/tdd-references/` travels with it — the `SKILL.md` files share a
  basename, so copy directories, not files. The gate hook is project-owned and is not
  copied over; a change to its template reaches it through the hook-script
  walk-through below, exactly as on the Claude side.
- The symmetric case: files **removed from the target's install set** — listed in the
  old version's manifest under an install mapping but absent from the target's. An
  `UNCHANGED` one is provably the kit's and is deleted; a `DRIFTED` one goes to the
  owner (keep it by moving it to a project-owned path outside the kit-managed
  directories, or delete it) — the owner may have invested in the drift. Step 6's
  re-classification confirms the removal: the file is gone, or it is an owner-kept
  copy living outside the kit-managed directories. First instance:
  `agents/sdlc-surveyor.md` and its whole `agents/` → `.claude/agents/` mapping,
  retired in 0.10.0. The 0.14.0 skills move was the second (`reference/UPDATE_NOTES.md`);
  0.37.0's removal of `tdd-guide/` is the third and 0.38.0's two removals are the fourth
  (their notes below).
- **Crossing a version older than 0.32.0? Read `reference/UPDATE_NOTES.md` first.** The
  notes for 0.14.0 through 0.31.3 live there; they moved at 0.37.0 (its last section,
  added in 0.47.0, is three `/end-phase` readings for files written before 0.43.1). They are part of
  this step, read for every version the update crosses (from the target clone,
  `/tmp/kit/sdlc-kit/reference/UPDATE_NOTES.md`), and they carry what no classification
  can infer. A project already on 0.32.0 or later skips the file.
- **Every update: each optional hook's record against its artifact.** Two offers are
  recorded in `spec/SDLC.md` whether taken or declined, and every update reads each record
  beside its artifact, for each CLI the *Agent CLI:* line names. The TDD guards:
  `.github/hooks/sdlc-tdd-guard.sh` + `.json` on Copilot,
  `.github/hooks/sdlc-tdd-guard.py` plus its four `.claude/settings.json` blocks on Claude
  Code. The skill ledger: `.github/hooks/sdlc-skill-ledger.json` on Copilot, the `"Skill"`
  block on Claude Code. (The close-out backstop was a third until 0.38.0 retired it; its
  record is that release's note, not this bullet.) Read both directions, because the
  branch that skips reading the record is the branch that can never notice:
  - **A recorded decline, no artifact** → settled. One sentence in the report; never
    re-open it.
  - **No record line at all** → the project never had the choice. Offer it now, as a
    first setup would: logging mode, setup's step 6 proof (non-skippable because this is
    an update), and the outcome recorded, a decline with its date.
  - **Record and artifact disagree** — installed with the artifact gone, or the artifact
    present beside a recorded decline → a contradiction to report. Only the owner knows
    which side is right; never silently fix either.
  - **They agree** → nothing to do. Where the record claims deny mode, say the flag
    file deciding it lives in the git directory, so it holds for this clone only.

  An accepted offer's `.claude/settings.json` blocks arrive by hand; the update never
  edits that file. The pre-0.32.0 notes add version readings: a guard line saying the
  guards are Copilot-only was setup's statement about the kit before 0.21.0, not a
  decline.
- **0.32.0 adds the docs-only slice, and its rule lives in `spec/SDLC.md`.** The
  updated `/next-slice` §4 lets a slice whose ratified test approach is `none` and which
  touches no source or test file skip the TDD loop, and `/end-slice` confirms that
  against the diff and runs `change-verify`'s new docs form (each command the diff adds
  is run, each path it adds is opened; 0.41.0 retired that form, so an update that also
  crosses 0.41.0 folds the slice's stated skip instead — its marker row went with it). The commands and the skill arrive with the
  update; the canonical statement is in `templates/SDLC.template.md` slice-loop steps 4
  and 9, which an update never re-instantiates. Until the owner folds that diff, the
  project's process file says every slice runs the loop and **wins** — the safe
  direction: the shortcut stays off. Hand the owner the template diff; never edit
  `spec/SDLC.md`. **The same release asks three setup-written records for their reach
  note** — the hook-environment line, the close-out checker note, and
  `spec/TESTING.md`'s harness record (*Records*: the catch named, and whether it has
  arisen on its own or only in the proof). Nothing re-proves; the owner adds what the
  proofs already saw when folding. The close-out checker is unchanged, so existing
  records stay valid.
- **0.33.0 refreshes the architecture graph at every slice end**, not only at the phase
  boundary. It matters only to a project carrying an Understand Anything graph; for any
  other project it is currency only. `/end-slice` gains the refresh as its last act, and
  the adapter (`.github/hooks/sdlc-impact.py`, kit-owned, replaced as usual) now reads a
  graph built **inside** the change set — between the base and HEAD — as current, which
  the phase-scope view needs once slices refresh it. The rule lives in
  `SDLC.template.md` *Architecture impact view*: hand the owner that diff to fold into
  `spec/SDLC.md`; until it is folded the project's process file names only the phase
  boundary and wins, so the slice-end refresh stays off. Where the graph directory is
  **tracked**, say so: each refresh then needs its own commit. **Skip this fold when
  the update also crosses 0.41.0, which retires the slice-end refresh;** its marker row
  went with it, and the inside-the-change-set freshness rule stays.
- **0.34.0 exempts comment- and layout-only source edits from the TDD guard, and lets
  them keep a slice docs-only.** One new kit-owned file, `.github/hooks/sdlc-cosmetic.py`,
  copied verbatim and installed unconditionally like the impact adapter: it can only
  grant, so every failure it has — no python, no `typescript`/JDK/.NET SDK for that
  language, a parse error, a timeout — is today's rule. Two halves of the change live in
  **project-owned** files, so the update replaces neither: the guard scripts
  (`.github/hooks/sdlc-tdd-guard.py` / `.sh`) consult the classifier only once their
  bodies are re-derived from the 0.34.0 templates with the project's three resolved
  patterns carried over — offer that at the hook-script walk-through below, and
  say a guard left as it is keeps today's rule exactly. The docs-only rule lives in
  `SDLC.template.md` step 4 of the slice loop: hand the owner that diff to fold into
  `spec/SDLC.md`; until it is folded the project's process file says a source comment
  voids a docs-only slice, and wins. Name in one line which of the project's languages
  have their toolchain on your shell's PATH (a claim — the guard log is the
  measurement); install nothing for it. A re-derived guard changes the guard note
  (`spec/SDLC.md` *Records*): it now consults the classifier, and the note says so —
  a guard left as it is says it does not. Where the shell guard is installed, run
  `sh -n .github/hooks/sdlc-tdd-guard.sh` with an `sh` that resolves (Git Bash's on
  Windows): a pattern value with a space is a syntax error that denies every Copilot
  write (the recipe now says so).
- **0.34.1 makes the classifier lint-clean**: 0.34.0's `.github/hooks/sdlc-cosmetic.py`
  failed ruff's default `E741`, which turns a gate red wherever lint covers
  `.github/hooks/`. It is kit-owned, so it is replaced like any other; take 0.34.1
  rather than 0.34.0. Behavior is unchanged.
- **0.35.0 puts the graph refreshes behind two switches** (`spec/SDLC.md`,
  *Architecture impact view*): `Graph refresh: slice-end incremental on · phase-end
  full-when-code-missing on`. Like 0.33.0's note, it matters only to a project carrying
  an Understand Anything graph; for any other project it is currency only. **When the
  update also crosses 0.41.0, the line is `Graph refresh: phase-end
  full-when-code-missing on` and only the phase-end half below applies** — 0.41.0
  retired the slice-end refresh and `refresh-check`. The adapter
  (kit-owned, replaced as usual) gains two modes. `refresh-check` lets `/end-slice` skip
  the refresh when the graph is already at HEAD, where `/understand` would stop to ask.
  `coverage` runs the plugin's own scanner at `/end-phase` and calls for
  `/understand --full` only when code or script files are missing from the graph. The
  commands now read the line, and **where it is absent they refresh nothing** — so,
  until the owner folds the `SDLC.template.md` diff, no refresh runs. Hand the owner
  that diff with the line **already filled from the project's own recorded rulings**,
  not re-asked:
  - a recorded owner ruling against the slice-end refresh → `slice-end incremental off`;
    one against regenerating at the phase end → `phase-end … off`;
  - no recorded ruling on a switch → `on`, the default every new adoption gets;
  - a recorded ruling neither value expresses (an owner-run regeneration, say) → the
    one case to ask. Name the ruling, recommend `on`, and replace that ruling's text in
    the same fold so the line and the prose cannot disagree.

  Quote each ruling you carried over beside the value it set. **A local amendment to
  the adapter's `freshness()` that reads any graph descending from the base as current
  is retired, not re-applied as a hunk.** It skips the second ancestry test, so a graph
  built on a sibling branch reads current where the kit says `may be stale`. Drop the
  hunk; a project test pinning its wording changes its expected string to the kit's
  (`current - graph at <sha>, built inside this change set after the base`), and its
  scenario still passes. A project-owned coverage script is the owner's to keep or
  retire, since the adapter's `coverage` mode now does the same comparison. Say so;
  delete nothing. **Where Copilot CLI is a runtime, offer `plugin-fix` at this halt**
  (`python .github/hooks/sdlc-impact.py plugin-fix`). Copilot refuses the plugin's
  `understand` skill until its list-form `argument-hint` is a string, so no Copilot
  session has been able to refresh the graph. That is a likely reason for a stale graph
  on a Copilot project. The mode also rewrites the plugin's auto-update hooks, which
  never ran on Copilot, so a project with `autoUpdate` on starts getting its orders to
  run the plugin's incremental update unprompted, at the agent's token cost, from the
  next session. Say that before asking. It writes outside the repository, so
  run it only on a yes.
- **0.35.0 also makes the TDD guards count the test, not the command.** A failing run
  is a RED only when the runner's own report is in its output; a command that only
  names the runner (a reader, `git`, an install, a heredoc) never counts, so a
  successful `cat vitest.config.ts` no longer records a GREEN; configs, one-off script
  directories and the graph tool's directory stop being production source; and three
  encoding defects that let a non-ASCII path slip the guard are fixed. The guard
  scripts are **project-owned**, so the update replaces neither: at the hook-script
  walk-through below, offer to re-derive `.github/hooks/sdlc-tdd-guard.py` / `.sh`
  from the 0.35.0 templates with the project's three resolved patterns carried over
  and the two new ones resolved the way setup does — `TEST_REPORT_PATTERN` from
  the recipe's runner table, `GUARD_EXEMPT_PATTERN` proposed from the tree and
  confirmed, never empty. Say a guard left as it is keeps today's rules exactly,
  including the wrapper failure that licenses a write. A re-derived guard needs the
  report-pattern proof setup now runs (one real red counted, one wrapper failure
  refused) before it is trusted, and `sh -n` where the shell dialect is installed; the
  guard note in `spec/SDLC.md` *Records* then names both values and the proof's catch
  — the refused wrapper failure's `NOT counted` line, quoted — with its reach note, as
  setup writes it, **replacing the note an earlier update left** (the walk-through below, *A
  re-derive record replaces the last one*). **If the project has its own guard tests, run them after the
  re-derive.** A fixture that fakes a failing run must carry the runner's real report
  (the pattern's marker), because one without it is now refused — that is the guard
  working, as one adopter's update found. Fix the fixture; never loosen the pattern to
  fit it. **A local amendment
  that counts a test file written through the shell as a test edit is retired, not
  carried as a hunk** (owner ruling, 0.35.0): once the edit-tools
  rule exists, a shell-written test is out of process, and licensing its red rewards
  the breach. Say so, and delete nothing without the owner's yes.
- **0.35.0 also changes the edit-time gate hook's body** (both dialects): it skips a
  file outside the project, names the check that failed and prints only that check's
  output, runs the lint value as one group so a compound `lint && format check` has both
  commands' output, and passes a typecheck block's non-blocking note (`tn`) back as
  context instead of a failure. The hook script (`.github/hooks/sdlc-gate-claude.sh` /
  `sdlc-gate.sh`) is **project-owned**, so the update replaces neither: offer, at the
  same walk-through, to re-derive it from the 0.35.0 template with the project's source
  glob, lint command and typecheck block carried over, and three recipe changes offered,
  not imposed — the format check folded into the lint value where the project's gate
  runs one (read the gate; never assume a formatter); a TypeScript block that runs a
  project-wide `tsc` or a workspace `typecheck` script offered GATE_RECIPES's
  one-tsconfig block in its place; and a Python block that assigns `m=` corrected to
  `t=`, without which mypy's errors never printed. Python projects are also offered the
  opt-in `--ignore F401,F821,F841` lint variant, with its cost said. A local patch that
  already does one of these (an out-of-repo skip, a per-tsconfig filter) is retired
  where the template now does it and carried where it is project-specific. Prove the
  re-derived hook the way setup does — a deliberate lint error in a scratch source file
  is reported — and record the catch, named, with its reach note where setup records the
  hook's proof; say a hook left as it is keeps today's behavior.
- **0.35.0 adds the edit-tools rule:** code — source and test files, less the guard's
  exempt paths — changes only through the editor tools, overriding any harness
  guidance that permits shell edits, because the edit-time hook and the guards see
  nothing written through the shell. Its exceptions are a tool's own output and
  `/end-slice` step 5's hash-verified mutation runner, whose form the installed
  `/end-slice` now carries. Its home is `CLAUDE.md` *Always-Active Rules*, which is
  project-owned: hand the owner the `CLAUDE.template.md` bullet to fold in, never edit
  it. Where the guards are installed, the guard note in `spec/SDLC.md` *Records* gains
  the same rule, that a shell-written test does not license its red, and that the
  guards see only the editor tools — fold it with the guard re-derive above. The
  slice-loop restore text in `SDLC.template.md` gains the runner carve-out; hand that
  diff over too. Until folded, the project's files win and the rule is not in force.
- **0.35.0 gives approved libraries one home:** an *Approved libraries* record in
  `spec/SDLC.md` *Records* (ratified into at `/plan-phase`, a `/next-slice` halt for an
  unlisted library) and a pointer to it in `CLAUDE.md`'s *No new libraries* bullet. Both
  files are project-owned: hand the owner the two diffs. Search the project for
  approvals already recorded elsewhere — phase-spec *Owner Decisions*, a
  `spec/PROJECT_INDEX.md` line — and offer them as the list's first entries; the owner
  moves them, never this command. The installed commands assume the record from this
  release on, so say that `/next-slice` halts on every new library until it exists.
  Hand over *Shape*'s new sentence with them — a draft PR opened only so CI runs is not
  the phase PR, and `/end-phase` marks it ready.
- **0.35.0 changes the Claude Code close-out Stop launcher's message** (Claude Code
  projects that accepted the backstop): where it said the script *is missing* it now
  says *not found from `<pwd>`* and tells the session to `cd` back to the root, because
  a shell `cd` below the root produced the same message as a real missing script. The
  block lives in `.claude/settings.json`, which is project-owned: hand the owner the
  template's new `Stop` command to paste over the old one, never edit it. Until then
  the old message stands, and a *missing* block may mean a moved cwd. Skip this when the
  update also crosses 0.38.0, which retires the block.
- **0.35.1 makes three hook scripts start far fewer processes, with no change in what
  they decide.** The Copilot TDD guard (`sdlc-tdd-guard.sh`) and both edit-time gate
  hooks (`sdlc-gate.sh`, `sdlc-gate-claude.sh`) did their string work through dozens
  of `$(printf … | sed)` and `tr` pipelines per call, and Windows `sh` pays tens of
  milliseconds for each process. Measured 2026-10-21 on the kit's Windows development
  machine: a guard call ~2 s before and ~0.85 s after, a gate-hook call ~1.5 s before
  and ~0.65 s after, plus the project's own lint. This host's saving is not measured
  here; say so. All three are project-owned, so this arrives only through the
  walk-through below. Recommend it on a Windows host, where the saving is largest;
  say that a script left as it is decides exactly as before, only slower. The new
  bodies set names of their own, which a project's lint value or typecheck block must
  not assign — in the Copilot gate hook `TK`, `SL`, `_tk`, `_sl`, `RP`, `RR`, `rp`,
  `g1`–`g3`, `h1`–`h3`, `k`, `c`, `cl`; in the Claude gate hook `TK`, `SL`, `_tk`,
  `_sl`, `c1`–`c3`, `l1`–`l3`, `k`, `c`, `cl`. Search the project's values for each:
  a hit is a conflict to show the owner, not one to resolve silently.
- **0.36.0 changes both TDD-guard dialects twice, and both arrive only through the
  walk-through below.** The stop now names code that changed outside the editor tools
  (armed, it blocks once and asks for the owner to be told), and a comment- or
  format-only test edit no longer stales a live red or revokes a refactor licence. Say
  both, and say a guard left as it is keeps today's rules: shell writes stay unseen. The
  shell dialect's report needs `git` on the hook shell's PATH; without it the report is
  silent and the guard otherwise unchanged. Where the project has its own guard tests,
  run them after the re-derive (as for 0.35.0).
- **0.36.0 adds *Records* → *Architecture graph*** (`spec/SDLC.md`, project-owned): hand
  the owner the template's subsection to fold and the line to write, resolved the way
  setup resolves the graph-tool note's placeholder, from what is true now (the plugin
  installed or not, its version, auto-update, the directory tracked or ignored). The
  markers check in step 4 asks for it too.
- **0.36.0 changes the impact adapter's output** (kit-owned, replaced as usual): phase
  views gain `untracked-files`, every view gains `graph-coverage:`, `coverage` gains
  `gone-files`, and `refresh-check`'s needed line names how many files the graph is
  behind (0.41.0 retired that mode). `freshness()`'s wording is unchanged. A project with its own tests on these
  lines is told before the replace.
- **0.36.0 anchors every launcher in `.claude/settings.json` at the repository root**
  (Claude Code projects): each kit launcher gains the prefix
  `cd "$(git rev-parse --show-toplevel)"; `, so a shell `cd` below the root no longer
  leaves test runs unrecorded, the gate skipped in silence, or every edit denied by the
  guard's launcher until the session `cd`s back. The file is project-owned: hand the
  owner the prefix to put at the front of each kit launcher that is installed — the
  guard's four, the gate's, the ledger's, and the close-out `Stop` block unless the
  update also crosses 0.38.0, which retires it — never edit the
  file, and never prefix a hook the project added itself. It must be copied exactly:
  `;`, never `|| exit 2`, because Copilot runs these launchers through PowerShell, where
  5.1 cannot parse `||`, and a PreToolUse launcher that fails to parse denies every
  edit. Until it is added, the 0.35.0 message is the only sign of a moved cwd.
- **0.37.0 removes the optional `tdd-guide/` skill**, the third instance of the removal
  clause above. Every known adopter accepted the offer, and no skill ledger ever
  recorded an activation; its model of TDD (test generation, coverage analysis) is not
  the one-failing-test-first order the `tdd` skill and the guards enforce. An
  `UNCHANGED` `.claude/skills/tdd-guide/` is deleted. A `DRIFTED` one goes to the owner,
  who keeps it by moving it to a project-owned path outside `.claude/skills/` or deletes
  it. Say this as one decision, not a column of deletions.
- **0.37.0 makes the index's coverage-floor line a pointer** (`spec/PROJECT_INDEX.md`,
  project-owned). The floor's one home is `spec/SDLC.md` *Records*; `/end-phase` now
  asserts that value against the enforced threshold and no longer reads the index. Hand
  the owner the fold: replace the figure in the phase block with `Coverage floor:
  recorded in spec/SDLC.md.` **Compare first:** a figure in the index that differs from
  *Records* is a finding for the owner, not a value to drop silently. The canonical rule
  moved in `templates/SDLC.template.md` (*Coverage floor*); step 4's marker table
  carries it.
- **0.37.0 adds two rules to `spec/SDLC.md`'s template**, so this update puts each to the
  owner as a fold. The quality pass may trim the gate between moves but runs it in full
  once after the last, and the `quality:` line says which form ran (the 0.37.0
  template's slice loop step 6, the quality step, since retired).
  Skip that fold when the update also crosses 0.38.0, which retires the pass; its marker
  row went with it. The phase close stamps any baseline that carries no `@ <short-sha>`,
  green or red (*Phase end*, the *Records* reconcile), which also covers a green baseline
  recorded before 0.29.0. The guard note's comment now asks for the proof's catch by name
  and a reach note; a project whose guard note lacks them adds them when folding. Setup's
  baseline stamp, the guard note's one list and `python-pro`'s caveat reach only a fresh
  adoption, and the 0.14.0–0.31.3 notes now live in `reference/UPDATE_NOTES.md`.
- **0.37.1 makes the coverage floor a recorded control.** Its *Records* row in
  `spec/SDLC.md` now carries the prove-it-fires catch, named (the failing line and the
  command or CI job it failed in), and a reach note, like every other control row. The
  rule is in `templates/SDLC.template.md` (*Coverage floor* and the row's comment), and
  step 4's marker table puts it to the owner as a fold. **Nothing is re-proved during
  the update.** A project whose floor exists but whose proof was never recorded writes
  `catch not recorded (floor set before 0.37.1)` on the row when folding, and the next
  `/end-phase` re-proves it and records the catch. A floor still `TBD` needs nothing
  until one is established. The index template's mid-feature status variant also gains
  the two pointer lines; a project adopted mid-feature folds them only if its index
  restates either value.
- **0.38.0 retires three controls whose clocks failed.** Put each to the owner as one
  decision, not as a column of deletions.
  - **The quality pass.** `.claude/skills/change-simplify/` is the fourth instance of the
    removal clause above: `UNCHANGED` is deleted, `DRIFTED` goes to the owner. The record
    loses its `quality:` line, and the checker now ignores one, so older commits still
    read COMPLETE. `/end-slice` step 3 is now the close-out licence alone. Fold
    `spec/SDLC.md` **in this update**, from `templates/SDLC.template.md`: slice-loop step
    6 becomes the close-out-licence step, slice-loop step 4's docs-only skip drops its
    `quality:` form, and steps 10 and 11 drop `quality:` from the record (this command's
    step 4 marker table carries the row). Unfolded, step 6 names a pass whose skill this
    update just removed.
  - **The close-out backstop** (`stop-check`). On Copilot,
    `.github/hooks/sdlc-close-out.json` goes by the same removal clause. On Claude Code,
    hand the owner the removal of the `Stop` block that runs `sdlc-close-out.sh
    stop-check` from `.claude/settings.json`; this command never edits that file. Until it
    goes, the mode exits 0 before reading anything, so the leftover costs a few processes
    per stop and blocks nothing. Hand the owner the fold for the close-out checker note in
    `spec/SDLC.md` *Records*: its backstop state becomes `backstop: retired in 0.38.0`.
    `.git/sdlc-close-out/deny-enabled` and `seen` may be deleted. Keep the `log`:
    `docs-check` still writes it.
  - **The `secrets and exposure` lens.** `REVIEW_LENSES.md` arrives with the update.
    `CLAUDE.md`'s *Runtime Conventions* enforcement line names the lens: hand the owner
    the re-pointed sentence from `templates/CLAUDE.template.md`. The secret-scanning
    linter rules stay. The sentence as 0.38.0 first shipped it ("the secret-scanning
    rules below") asserted rules a project may not name; 0.38.1 corrected it to say
    secrets are unreviewed where none is named. Check which is true here before folding.
- **0.39.0 adds the SDLC state: one file the hooks read to learn whether the process is
  in force.** `.git/sdlc-state` (per clone, never committed) says `off`, `phase`,
  `slice`, `close-out`, `phase-end` or `paused`; both TDD guards and both edit-time gate
  hooks stand down on `off` and `paused` and guard on anything else, an absent file
  included. Three things arrive by copy, and one only by walk-through:
  - **Arrives by copy:** `.github/hooks/sdlc-state.py` (kit-owned, verbatim, both CLIs;
    step 5 adds it as a new install) and the eighth command, `/sdlc` (`sdlc.md`, packaged
    as `.github/skills/sdlc/SKILL.md` on Copilot). The five daily commands now write the
    state at the steps `spec/SDLC.md` *Shape* names.
  - **The initial state is written here, from the index, with the owner's
    confirmation:** `python .github/hooks/sdlc-state.py set off --by sdlc-update` when the
    index's Phase line says between phases, `phase` when it says BUILD with a phase in
    flight, `slice` only if the owner says a slice is open. Without a file every hook
    guards, as today, and speaks once that none exists.
  - **Fold into the project-owned documents, as the marker table's 0.39.0 row puts it to
    the owner:** `spec/SDLC.md` gains *Shape* → *The SDLC state* and *Phase end*'s fifth
    reconcile subject, and `CLAUDE.md` *Always-Active Rules* gains the bullet that
    `/sdlc pause` and `/sdlc off` are the owner's, never a session's.
  - **The four hook bodies are project-owned, so the stand-down arrives only through the
    walk-through below** — the 0.36.0 shape: `sdlc-tdd-guard.py`, `sdlc-tdd-guard.sh`,
    `sdlc-gate-claude.sh` and `sdlc-gate.sh` each change, by about ten to forty lines read
    at the top of the call. Say what an adopter who declines keeps: guards and gates that
    fire exactly as today, beside a state file nothing reads, so `/sdlc pause` would
    change nothing. Where the project has its own guard tests, run them after the
    re-derive (as for 0.35.0), and run one `paused` write to see the stand-down.
- **0.40.0 rewrites the Copilot TDD guard's hot paths for speed, and that arrives only
  through the walk-through below.** `sdlc-tdd-guard.sh` (project-owned, from
  `tdd-guard.template.sh`) does what it did with a fraction of the processes: the string
  work every call paid a `printf | tr` or `| sed` pipeline for — the timestamp, the
  quote-blanked probe and its leading words, the lowercased roots and paths — is done by
  the JSON parser it runs anyway; the parser reads the payload from stdin itself;
  markers are written by redirection; the deny, block and context messages reach the
  parser through the environment. Measured on the kit's bench: a pre-write 0.75 s →
  0.21 s, a shell command that is not a test run ~0.2 s. Behavior is unchanged (the
  kit's suite, both dialects: 148 + 138 cases, 62 mutations caught), with three things
  an adopter may notice: `.git/sdlc-tdd/.payload` exists during a pre-write (the
  parser's copy for the cosmetic classifier, emptied at exit); log timestamps come from
  the parser, so a line written before it has run — a session's first, a parser failure
  — is dated by `date` as before; and on Git Bash the three root candidates are excluded
  from MSYS's environment path rewriting (`MSYS2_ENV_CONV_EXCL=SDLC_C`), which the proof
  found rewriting them behind the shell's back. Nothing to fold into project documents.
  Re-derive with the helper, run `sh -n` on the result, and where the project has its
  own guard tests, run them. The Claude guard (`sdlc-tdd-guard.py`) is untouched.
  **The same release reverses 0.39.0's "owner act" rule for the SDLC state:**
  any caller — the session's agent, a harness, the owner — may pause or turn the state
  off with a reason, logged with who asked, and `/sdlc-retro` reads that log. The helper
  arrives by copy (`off` now requires a reason, like `pause`; `--by owner|agent|harness`
  names the caller; `on` brings the hooks back after an `off`, to the stage the file
  kept), as do `/sdlc` and the retro. **Fold 0.40.0's wording, not
  0.39.0's,** into the project-owned documents: `CLAUDE.md` *Always-Active Rules*' bullet
  (the session may pause with a reason; a denied write of slice work still takes the TDD
  path or a licence), the `/sdlc` line in its session-command list ("any caller", not
  "the owner's"), and `spec/SDLC.md` *Shape*'s sentence on who may change the state.
  A project that folded 0.39.0's bullet replaces it.
- **0.40.1 makes the two gate hooks honor a CRLF-ended state word.**
  `sdlc-gate.sh` (from `copilot-hook.template.sh`) and `sdlc-gate-claude.sh`
  (`claude-gate.template.sh`) read the state file's first line raw, so a hand edit in a
  Windows editor (`paused\r`) did not stand them down while the TDD guards did. Each
  gains one line after the read, `st=${st%[[:cntrl:]]}`. Nothing to fold into project
  documents; the walk-through below carries it. A project that declines keeps hooks
  that ignore a CRLF-ended state word, harmless as long as the state is set through
  `sdlc-state.py`, which writes LF.
- **0.41.0 retires two controls whose clocks failed, moves the test-double question
  into a lens, and fixes the shell-write detector's blind route.**
  - **Arrives by copy:** the commands, `REVIEW_LENSES.md` (it gains *test-double
    fidelity*), the `diff-review` and `change-verify` skills, and
    `.github/hooks/sdlc-impact.py`, which loses its `refresh-check` mode.
  - **Two retirements, each put to the owner as one decision.** *The slice-end graph
    refresh:* no adopter ever saw its reading. Hand the owner the fold for
    `spec/SDLC.md` *Architecture impact view* — the `Graph refresh:` line keeps only
    `phase-end full-when-code-missing on|off`, with the project's own value, and the
    paragraph under it is the template's. Until folded, the leftover `slice-end
    incremental` half is inert: no command reads it. *The docs-only verification
    form:* seven runs on two adopters found nothing broken. A docs-only slice now
    records `verify: skipped — docs-only slice`; fold slice-loop steps 4 and 9.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's marker table
    carries a row for each: the test-double trigger (and the untriggered doubles
    question it replaces), the consequence sweep's third rule, the real-data run for an
    arc reaching production state, the second old-value search, the retro offer's
    count, the `verify:` route word, and unique backlog numbers at every slice close.
    An older `verify: ran —` line with no route word still reads COMPLETE.
  - **`spec/TESTING.md` is project-owned:** hand the owner the new paragraph under
    *When a double stands in* (a double's answers come from the real system, and one
    test goes past the next width boundary).
  - **Both TDD guards change** (`templates/tdd-guard-claude.template.py`,
    `templates/tdd-guard.template.sh`); the walk-through below carries it. At a
    file's first editor write of a session the guard asks whether the file had
    already changed outside the editor, and names it in the stop report. Before
    this, a test written through the shell and then touched once through the editor
    was never reported. What the owner may notice: a stop block naming such a file,
    and one new state file, `outside-early`, beside the guard's others.
  - **Nothing to fold for the pytest recipe:** the report pattern is unchanged.
    Tell a pytest project that `--tb=no` prints no report header, so a red run under
    it is refused, and `--tb=line` is the quiet form that counts.
- **0.42.0 gives the files every session loads an exit path and an observer that
  counts bytes.** Nothing here forks by CLI: `CLAUDE.md`, `spec/` and the checker are
  the same files on Claude Code and Copilot CLI.
  - **Arrives by copy:** the commands, and `.github/hooks/sdlc-close-out.sh`, whose
    `docs-check` mode prints a second line, `loaded size:`. Run it once after the copy,
    in the agent's shell (the recorded invocation, `docs-check` in place of `check`; it
    reads the last commit, not the update's uncommitted edits) and show the owner the
    line: it is this project's starting reading, and `ABOVE` names what the one-time
    moves below are for.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's marker table
    carries a row for each: a close replaces instead of stacking, a *Records* row
    holds the current record, an always-loaded file holds only what every session
    needs, the backlog maximum spans both files, the observer's second line, and the
    one appendix row. Phase-end step 6 has no row of its own: fold its sentence that
    `docs-check` runs on the bookkeeping commit with the first row.
  - **`CLAUDE.md` is project-owned: hand the owner four changes.** (0) The
    `spec/PROJECT_INDEX_HISTORY.md` row's trigger widens: superseded status lines and
    records are traced there, and `/end-slice` searches it for the highest backlog
    number. (1) The
    spec-loading table gains the row for `spec/PHASE_NN_*_NOTES.md`, and the
    `spec/PHASE_NN_*.md` row says it means the phase spec, not its appendix — copy
    both from `templates/CLAUDE.template.md`. (2) **Collapse the per-phase rows:** every
    existing row for one phase's `_NOTES.md` whose trigger is the pattern row's is
    deleted; one with a trigger of its own stays. (3) The bullet under the table that
    says what this file holds. Where the file already carries runbooks, procedures or
    a file tree, name them to the owner with their sizes and offer the move — verbatim
    into a file of the project's choosing, leaving the outline, the standing rules and
    a when-to-open line. Never move one unasked: which rules must hold in every
    session is the owner's call.
  - **One-time moves, offered as one decision, in a docs commit of their own.** Each
    is verbatim, into `spec/PROJECT_INDEX_HISTORY.md` under `## Superseded at the
    0.42.0 update — <date>`: status lines and Phase or START HERE paragraphs stacked
    under the current one; closed-phase paragraphs the old archive bullet left
    behind; and, in `spec/SDLC.md` *Records*, every note a newer note on the same row
    superseded. Before moving a status line, give anything it says is owed a backlog
    number. Before moving anything, check it holds no live record — a current floor,
    baseline or decision goes to its home first, and a project whose own tests read a
    value out of the index is told so before the text moves. Check the move in the
    agent's shell, before the commit: each moved piece, read back from the history file, must occur byte for byte
    as one span in the last commit's copy of the file it left (`git show
    HEAD:<file>`), and must no longer occur in the working file
    (`/end-phase` states the same check, and why a line-for-line comparison is not
    it — a superseded note is often a span inside a longer line). A piece that fails
    either half stays where it was and is listed for the owner. Decline lines
    (`Hook re-derive declined:`) are exempt and stay, as their own rule says.
    **What a moved note alone stated is carried first, each carry shown to the owner
    as its own hunk:** a catch that arose on its own goes onto the row's current
    record with its reach note; a ratification or decision still in force goes to its
    home (the row's current record for a recorded value, the phase spec or START HERE
    otherwise). These moves and carries are one of the
    writes step 6 names — made on the owner's yes, never as part of the copy. A project that declines keeps its files as they are, and the next
    phase close makes the same moves.
  - **Nothing to prove or record for the observer:** it is log-only, and its three
    budgets are constants in the kit-owned script.
- **0.42.1 corrects what the first 0.42.0 updates ran into.** The command arrives by
  copy; the marker rows are a fold and the guard message rides the walk-through.
  - **In the command:** the skills copy (above) installs the two offered skills only
    where the project has them;
    the move check reads each piece back from the history file instead of comparing
    lines; the 0.42.0 note names what is carried before a note moves; and a long
    friction log may be shown in groups whose counts sum to the total. A project
    that took 0.42.0 has nothing to redo, with one exception: **a project that is
    not Python and finds `python-pro/` or `hypothesis-tests/` under `.claude/skills/`
    without having accepted setup's offer got them from a 0.42.0-or-earlier update's
    copy** — name them to the owner and offer the removal.
  - **Two marker rows** join step 4's table, both rules from 0.9.0 that the table
    had never covered (an inert-ship claim, the lever that disables a consequence
    alone); a spec lacking either folds it now.
  - **The guards' compound-command message gains one clause** — a `;`, `&` or `|`
    inside quotes counts too, by design. The walk-through below carries it; a
    project that declines keeps the older wording and the same behavior. Where the
    friction log holds a `RULING OPEN` entry about a quoted separator refused as
    compound, tell the owner the kit has ruled the behavior by design; closing the
    entry as `ruled unpreventable` is the owner's flip, in the log's own grammar,
    not a write this command makes.
- **0.43.0 gives the backlog its own file, sorts the template comments, and starts the
  marker table at the first release.** Nothing here differs by CLI.
  - **Arrives by copy:** the commands, and `.github/hooks/sdlc-close-out.sh`, whose
    `docs-check` mode sums the lines added to the index and `spec/BACKLOG.md` and prints
    a third line, `backlog:`. It reads the last commit, so it says `n/a` until the move
    below is committed.
  - **The backlog moves to `spec/BACKLOG.md` — one decision, in a docs commit of its
    own.** Copy `templates/BACKLOG.template.md` to `spec/BACKLOG.md` (placeholder-free,
    as-is), then move every entry of the index's *Deferred backlog* section under its
    `## Entries` heading, **verbatim**, and delete the section from the index — heading,
    comment and all; the index's opening sentence takes the template's. Check the move
    as the 0.42.0 moves are checked: each entry, read back from the new file, is one
    byte-for-byte span of `git show HEAD:spec/PROJECT_INDEX.md` and is gone from the
    working index. A line in the section that belongs to no entry — a note, a pointer
    to retired numbers, a stated next number — is not an entry and is not moved as
    one: a stated next number or count is a second home for the maximum and goes, and
    any other note is shown to the owner with where it will live (left under the
    `## Entries` heading as a loose `- ` line, it reads `UNNUMBERED`). An entry's own
    continuation lines move with it, wrapped as they are. **Then the prefix, which is a
    rewrite the move does not cover and is shown to the owner as its own hunk:** an
    entry starts with its number, a full stop
    and a space. An entry written `- 9. ` loses the bullet and nothing else; an entry
    with no number is given the next integer above the highest in the backlog and the
    history file together, and each number minted is listed. Entries already in
    `spec/PROJECT_INDEX_HISTORY.md` are never rewritten; the observer reads their
    numbers with or without the bullet. Commit, run `docs-check`, and show the owner
    the `backlog:` line: `OK` with the count just moved is the pass, and `UNNUMBERED`
    or `DUPLICATE` is fixed before this update ends. The same commit's `docs budget:`
    line reads `OVER` — every moved line and the header count as added — and that
    one-time reading is the move, not a slice write-up; say so beside it.
  - **A project that already keeps its backlog in a file of its own** keeps the file: at
    another path it is moved to `spec/BACKLOG.md` with `git mv`, on the owner's yes. The
    redirect it wrote for itself goes — the paragraph in `spec/SDLC.md` saying the
    commands' "backlog" means that file, the stub section in the index, and any line
    stating the count or the highest number, which is a second home for both. Its
    entry prefix is checked the same way. Files the project split out that the kit does
    not define (gotchas, retro summaries) are the project's and are not touched.
  - **`CLAUDE.md` is project-owned: hand the owner two changes** from
    `templates/CLAUDE.template.md` — the `spec/BACKLOG.md` row of the spec-loading
    table, and the sentence under the table that a new spec file gets one row.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's table carries six
    new rows (the backlog's file, one number one home, a declined control keeps its
    line, the floor only ever raises, the two claim-only records) and **three rows whose
    marker moved because the rule was reworded** (0.23.0, 0.27.0, 0.41.0): a spec
    holding the old wording reads as absent, and the fold is the new wording. Slice
    step 12's and phase-end step 6's backlog sentences have no row; fold them with the
    first.
  - **Standing rules that were template comments are now body text — show each as a
    hunk.** A project whose setup deleted the comments has never held them: in
    `spec/PROJECT_INDEX.md`, the *Agent CLI* line's clause, the paragraph under it, and
    the sentences heading START HERE, Phase History, the friction log (with its two
    shapes), Environment gotchas and Notes; in `spec/PRODUCT_CONTRACT.md`, the entry
    grammar and the trust-boundaries paragraph; in `spec/TESTING.md`, the paragraph
    heading the harness; in `CLAUDE.md`, the sentence heading the runtime conventions.
    The *Records* paragraphs are the marker rows above. Copy each from its template.
  - **A project that kept the template's comments is offered their removal, as one
    decision.** Count them first (`grep -c '<!--'` per instantiated file) and say what
    they cost in bytes. Remove a comment only where its text is a kit template's at that
    place — the installed version's, an older release's an earlier update never folded,
    or either with setup's own wording where it resolved a placeholder inside the
    comment; read the release's template with `git show v<X.Y.Z>:` in the kit clone.
    One the project edited is shown, not removed. Do this after the body text above is in, so no rule is deleted before it
    has its new home. The cost of saying yes, stated: a later template change inside a
    setup comment no longer folds by exact match — it is skipped (step 4) and its
    release's note carries anything a resolved note must gain. The cost of saying no:
    the comments stay in files every slice loads, and they are no longer the kit's
    statement of any rule.
  - **Nothing to prove or record for the observer:** the third line is log-only.
- **0.43.1 corrects what the three 0.43.0 updates ran into.** Nothing here differs by
  CLI.
  - **Arrives by copy:** the commands, and `.github/hooks/sdlc-close-out.sh`, whose
    `backlog:` line now reads `MISPLACED` for a closing marker on an entry's
    continuation line — only the numbered line is read for it, so such an entry counted
    open and never retired. Run `docs-check` after the copy and quote the line; a
    `MISPLACED` is fixed in this update by moving the marker to the end of its entry's
    numbered line.
  - **An entry may wrap.** `spec/BACKLOG.md` is project-owned: hand the owner its
    header's two changed paragraphs from `templates/BACKLOG.template.md` — an entry
    *starts* on a line with its number and may run on below it, and it closes on that
    numbered line. No entry is rewritten: every adopter's entries wrap, and the
    template's "one line" was the defect.
  - **`Fold marker answered:` lines leave *Records* — one decision, on the owner's yes,
    in the update's spec commit:** each such line in `spec/SDLC.md`, verbatim, to a
    `## Fold markers answered` section at the end of `spec/PROJECT_INDEX_HISTORY.md`
    (the file created with `/end-phase`'s header where absent), checked as the 0.42.0
    moves are — read back from the history file, each is one byte-for-byte span of
    `git show HEAD:spec/SDLC.md`, and it is gone from the working file. Step 4 searches
    there from now on. Quote `docs-check`'s `loaded size:` line before and after:
    *Records* shrinks by what moved. On no, the lines stay and step 4 still finds them.
  - **`CLAUDE.md` is project-owned: hand the owner one change** — the history file's
    spec-loading row gains `/sdlc-update`'s search of *Fold markers answered*.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's table carries three
    new 0.43.1 rows: the *Bookkeeping rules* backlog bullet (an entry starts on its
    numbered line), slice step 12's quote line (`MISPLACED` joins the statuses fixed
    before the push), and the *Records* preamble's sentence naming the answered lines'
    new home.
- **0.44.0 gives the guard's log, CI and halt 4's blind spots a reader, makes the graph
  view honest, and records three recipe choices.** Nothing here differs by CLI except
  where a bullet says so.
  - **Arrives by copy:** the commands, the `change-verify` skill, and
    `.github/hooks/sdlc-impact.py`. The adapter now reads the build commit the graph
    file itself records beside the metadata's; where they differ the freshness line
    names both and reads `may be stale`, never `current`. A project with a graph: run
    `python .github/hooks/sdlc-impact.py phase <main>` after the copy and quote its
    `graph-freshness` line — a graph whose metadata an update advanced alone reads
    stale from now on, and the remedy is the owner's rebuild.
  - **The graph switch line is reworded — hand the owner the hunk.** In `spec/SDLC.md`
    *Architecture impact view*, `Graph refresh: phase-end full-when-code-missing
    on|off` becomes `Graph refresh: phase-end coverage-report on|off`, the project's own
    value kept, with the two paragraphs under it from the template: the phase-end step
    now reports coverage and marks a needed rebuild as `OWNER: /understand --full`, and
    runs nothing. `/end-phase` reads either wording, so a project that leaves the old
    line loses nothing but the accurate description. Step 4's 0.35.0 row follows the
    new wording. An update that also crosses 0.35.0 or 0.41.0 writes the new line once,
    in place of what those notes give.
  - **Three recipe choices, each asked only where *Records* has no line for it**, and
    each answer written as that line (step 6), after the edit-time hook's record:
    - *Python, edit-time hook installed, no `Half-way lint variant:` line* — the
      `--ignore F401,F821,F841` lint value 0.35.0 added. Read the installed hook first:
      a hook already carrying the flags is `adopted`, recorded with today's date and no
      question asked.
    - *Python, the hook runs mypy, no `Half-way typecheck variant:` line* — the new
      opt-in typecheck block (`reference/GATE_RECIPES.md`, *Python*), its cost stated.
      On a yes it is applied at the hook walk-through below as that script's one
      decision, and proved the way setup proves the hook, in a session of the CLI the
      hook runs under: a type error in a production file blocks, the same error in a
      test file passes with a note. The catch — both lines, quoted — joins the hook's
      record with its reach note.
    - *pytest, TDD guards installed, no `RED pattern:` line* — the default against the
      strict pattern, with what each admits (*A RED needs the runner's own report* in
      `GATE_RECIPES.md`). **The installed guard's pattern is never rewritten without
      this answer.** Strict → change the pattern in each installed guard script at the
      walk-through, then prove the third case setup proves (a failed import reads `NOT
      counted`). Default → the line alone. Either way, on pytest the guard note gains
      one clause, `collection-error red signal: RED observed (exit 2)`, which
      `/end-slice` step 1 reads; without it that count reads `n/a`. Under the strict
      pattern the count reads `0` by construction, as setup also writes it: the clause
      stays because a count above `0` there means the pattern stopped refusing those
      runs.
  - **The guard note gains the date its mode began**, where the guards are installed
    and the note has none: read it from the adoption or arming commit, or ask.
    `/end-phase` quotes it in `guard mode: logging since <date>, …`.
  - **`CLAUDE.md` is project-owned: hand the owner one change** from
    `templates/CLAUDE.template.md` — the `spec/BACKLOG.md` row of the spec-loading
    table, which gains `/next-slice`'s search for its own slice identifier.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's table carries
    twenty-three new 0.44.0 rows and one moved marker (0.35.0, above). Four changes
    have no row and fold with their neighbours: the *Records* guard-note comment is
    setup's (the two bullets above are what a resolved note gains); slice step 12's
    friction clause for one dependency named in `not exercised:` three slices running;
    slice step 1's CI read, with step 12's; and the *It never blocks* bullet of the
    graph section, with the switch line.
  - **Nothing to prove for the three counts** `/end-slice` now states
    (`guard violations`, `collection-error reds`, the CI outcome): each reads a log or
    a run that already exists, and none can fail a step.
- **0.45.0 makes "no behavior left unassigned" a check that runs.** Nothing here differs
  by CLI.
  - **Arrives by copy:** the commands, the `diff-review` skill, and
    `.github/hooks/sdlc-close-out.sh`, which gains a `plan-check <spec>` mode.
    `/plan-phase` step 6 runs it before approval, using the recorded close-out
    invocation with `plan-check <spec>` in place of `check`. Nothing new is proven or
    recorded: it is the interpreter the note already proved. Run it once after the copy
    against the project's latest phase spec and show the owner the line. On a spec
    written before 0.45.0 it reads `UNCITED`: that spec was not written under the rule.
    It is the measure of the gap, not a defect to fix in a merged phase. `CANNOT
    CHECK - … bold id` means the project's specs open items without `**D1**` /
    `**B1**`: tell the owner the next plan will write them that way.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's table carries three
    new 0.45.0 rows (each slice row cites its ids, by part where split; every decision
    and behavior is named in *Slices*; `plan-check` before approval), and the 0.44.0
    *quotes its evidence* row has a longer marker. The old one matched rules that only
    mention evidence.
- **0.46.0 cuts what every call of a slice session carries, and fixes the Copilot
  guard's session key.**
  - **Arrives by copy:** the four daily commands, each shorter (their incident, version
    and retirement sentences are gone; the rules are unchanged unless listed below),
    and `.github/hooks/sdlc-state.py`, which gains two verbs. `license
    refactor|close-out "<step>"` declares a TDD-guard licence — the hand-moved file
    keeps working. `context` prints the session's context size on Claude Code and
    `not available` elsewhere. Run `context` once after the copy and show the owner its line. Prove
    `license` by its refusal, which writes nothing: `license close-out ""` must exit 2.
    Nothing is recorded.
  - **Copilot CLI, TDD guards installed — the guard cleared its state at every
    sub-agent.** A sub-agent's hook payloads carry their own `sessionId` and a
    `parentAgentId`; the guard read each as a new session and removed the parent's
    observed red, counted green and licences. The template now keys the session on
    `parentAgentId` where present, and its stop check stands down for such a payload.
    It reaches `.github/hooks/sdlc-tdd-guard.sh` through the walk-through below — say
    at that script's decision that this is a defect fix, not a preference. Until the
    installed script contains `parentAgentId`, `/end-slice`'s fresh-context review
    route is not used on Copilot there (the command checks).
  - **The guards' refusal text names the `license` verb** (both dialects) — the same
    walk-through. A resolved guard note in *Records* that tells the session to move a
    file gains the verb beside it: hand the owner that one clause.
  - **Copilot CLI — one choice for *Model policy*.** `/end-slice` now stays on the
    slice's model unless the policy names it as a moment to set the model. Put the
    choice to the owner and record it in the policy text: the operator sets the model
    before `/end-slice`, carrying the build's context at that tier, or the review runs
    on the slice's tier, ratified with what that forfeits. A policy that already names
    `/end-slice`'s review as operator-set keeps working as written.
  - **`CLAUDE.md` and `spec/PROJECT_INDEX.md` are project-owned: hand the owner three
    changes** from the templates — `CLAUDE.md`'s *Minimize Context* list (the index by
    its bounded sections) and its `spec/PHASE_NN_*.md` row (a slice reads its own row
    and cited items), and the index header's sentence that said the file is read whole.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's table carries nine
    new 0.46.0 rows. The largest is slice-loop steps 5 and 10: the close-out runs the
    gate's no-test steps first and **the suite once, at the commit step**; steps 7 and
    9 confirm a fix with a bare run of its tests, step 8 watches the pinning test fail
    and not the suite, step 6's licence now covers steps 7 through 10, and step 11's
    scope reads 5–10. Folding steps 5–11 together is one decision.
  - **One rule is removed**: *a ratified test is checked against the phase's own
    harness* (0.44.0) found nothing in seven arcs and left the template; its row left
    step 4's table. A spec that folded the clause (`harness decisions cannot`) may drop
    it — tell the owner, and leave it where they want it kept.
  - **A project that declines the fold is told what that means, at step 4's halt.**
    The commands name sections its file already has, except *A halt that sends work
    back*, whose shape each command also states inline. But `/end-slice` now reads
    `spec/SDLC.md` by section and its steps state the new order themselves, so a
    session will run the suite once whatever an unfolded slice loop says: the file and
    the command then disagree, the file is supposed to win, and nothing makes it.
    Fold steps 5–11, or record the reworded-on-purpose answer knowing that.
- **0.47.0 takes calls out of the close-out, runs the whole suite only when code
  changed, records what a slice took, and fixes the Claude guard's background green.**
  - **Arrives by copy:** the commands, `.github/hooks/sdlc-state.py` and
    `.github/hooks/sdlc-close-out.sh`. The helper gains two verbs. `brief [--base
    <sha>]` prints `/end-slice`'s opening facts in one call, the guard log's three
    counts and the slice's `actual:` line among them. `suite record "<line>"` and
    `suite check` keep and read the tree the whole suite last ran green on. Run `brief`
    and `suite check` once after the copy and show the owner both: `suite: owed - no
    record` is the right first answer. The checker's `plan-check` mode prints one more
    line, `parts`, for a spec that cites an item by part. Nothing is recorded.
  - **Claude Code, TDD guards installed — a test run launched in the background was
    counted GREEN at launch**, before it had an outcome (sdlc-kit#31). The template now
    refuses to count it and says so. It reaches `.github/hooks/sdlc-tdd-guard.py`
    through the walk-through below — say at that script's decision that this is a
    defect fix, not a preference. A resolved guard note in *Records* that says a test
    run registers "only as a single bare command" gains "in the foreground": hand the
    owner that clause. The Copilot guard needs nothing: it already refused such a run.
  - **Both gate hooks gain a block log and a pass note** — the same walk-through.
    What the hook refused is appended to `<git-dir>/sdlc-gate.log`, and a lint value
    may hand one `gate-note: ` line back with a pass. Neither changes what blocks.
  - **One recipe choice, asked only where *Records* has no line for it**: *Python,
    edit-time hook installed, the gate runs a format check, no `Format-in-place
    variant:` line* — the hook formats the file and then lints, in place of refusing
    an edit the formatter would have fixed (`reference/GATE_RECIPES.md`, *What the
    hook checks* and *Python*), its cost stated. On a yes the lint value changes at
    the walk-through as that script's one decision, and is proved in a session of the
    CLI the hook runs under: an unformatted edit passes with the hook's note and the
    file reads formatted; a lint error still blocks. The catch — the note's line and
    the block, quoted — joins the hook's record with its reach note. The answer is written as that
    line (step 6), after the edit-time hook's record.
  - **`spec/PROJECT_INDEX.md` is project-owned: hand the owner two lines** for the
    *Kit friction log*'s shape block, from the template — a recurrence count, `(×3,
    last S7)` before ` — open`, and the closed form ` — routed to backlog #<N> (<date>)` — with
    the sentence under the block that says what each means.
  - **Rules to fold from `templates/SDLC.template.md`** — step 4's table carries eleven
    new 0.47.0 rows. Two belong together: *The Gate*'s paragraph on when the whole
    suite is owed, and slice-loop step 10's skip on `suite: current`. A project that
    declines them keeps running the suite at every close, which is safe; `/end-phase`
    then reads its unfolded step 1 and the command disagrees with it, as the 0.46.0
    note says of its own fold.
  - **Three template sentences no row carries, each safe unfolded** — hand the owner
    them as one hunk: `spec/BACKLOG.md`'s header (the next number is the `highest id`
    the checker prints for the slice commit), slice-loop step 11 (`docs-check` runs on
    that commit in the record check's call), and the *Records* sentence naming
    `<git-dir>/sdlc-gate.log`. The by-hand search the old text describes still works.
  - **Three transition readings left `/end-phase`** — the pre-0.42.0 history header,
    the stacked status lines the first close on 0.42.0 clears, and the pre-0.43.1 graph
    switch wording. They are in `reference/UPDATE_NOTES.md`, *Carried by `/end-phase`
    until 0.47.0*. A project that crosses 0.42.0 or 0.43.1 in this update and has not
    closed a phase since reads that section before its next `/end-phase`.
- **Project-owned hook scripts: walk the owner through every template change, and
  offer to apply it — with review.** Five scripts are instantiated from templates and
  then owned by the project: `.github/hooks/sdlc-gate.sh` (from
  `templates/copilot-hook.template.sh`), `sdlc-gate-claude.sh`
  (`claude-gate.template.sh`), `sdlc-tdd-guard.sh` (`tdd-guard.template.sh`),
  `sdlc-tdd-guard.py` (`tdd-guard-claude.template.py`) and `sdlc-skill-ledger.sh`
  (`skill-ledger.template.sh`). A kit fix to one of them reaches the project only
  through this walk-through, so it runs for **every installed script of the five**,
  whether or not a version note above names it — a note says what a change means;
  the helper below says whether there is one. A hand-apply that depends on someone
  reading the changelog is the kind of step this kit exists to remove. The version
  notes' re-derive offers are made here, as this one decision per script — never as
  a second, separate offer.

  For each installed script, in order:

  1. **Read its values, never retype them.** Write a `values.json` under the git
     directory (`$(git rev-parse --git-dir)/sdlc-update/`, so nothing lands in the
     working tree), mapping each placeholder marker in the template — the key spelled
     exactly as the template spells it, braces included — to the exact text the
     committed file holds in its place (`git show HEAD:<path>`; a multi-line
     typecheck block is copied whole). The helper checks you: a value read wrong
     shows up as a local amendment on that line. Where a local patch has replaced a
     placeholder's text outright — a rewritten typecheck tail, say — the original
     value is no longer in the file: take it from the gate record in `spec/SDLC.md`
     or the patch's own comment, say which, and expect the patch to surface as an
     amendment. A value a version note offers to **change** (a format check folded
     into the lint value, a corrected typecheck block) goes in a second file holding
     only the keys that change, confirmed with the owner first: it fills the target
     template alone, so the merge applies it the way it applies a template change.
  2. **Run the helper** (below). It refuses a script with uncommitted changes, since
     a failed proof restores from `HEAD`, and a target that is not a release tag. It
     finds the release the script was derived from — the one, no newer than the
     target, whose template, filled with those values, is closest to the committed
     file — because the version the project is on is not always it: an earlier
     update may have offered a change and been declined. Then it prints either
     `CURRENT` (nothing to offer; say so in one line) or a proposal: the **local
     amendments** (the derived-from template, filled, against the committed file),
     the **proposed file** (a three-way merge of the target template into the
     committed one, so amendments carry), and **`diff -u` from committed to
     proposed**. A placeholder the target template adds stops it with `UNRESOLVED`:
     resolve that value the way `sdlc-setup.md` does and the version note says,
     confirm it with the owner, add it to `values.json`, and run it again. Every
     other stop names its cause (`NO TARGET`, `UNCOMMITTED`, `NOT COMMITTED`,
     `NO BASE`, `MERGE FAILED`, and `NO SUCH AMENDMENT` for a `--drop`
     number it did not print); none of them is a proposal.
  3. **Walk the owner through it — a numbered, explicitly marked decision per
     script** (`Decision N: <script> — apply the proposal / keep as it is`). In
     plain words: what changes behaviorally, from the changelog entries in range
     that touch its template, and from any version note above; each local amendment,
     by the number the helper printed, and whether it is carried. An amendment is
     carried by default. It is retired only where a version note retires it, or where
     the target template now does what it did (subsumed). Name the reason, and get the
     owner's yes. A retirement must then **run**: re-run the helper with `--drop N[,N…]`
     and present that proposal, never a hand-built file, which no check of the
     helper's would cover. For each drop it prints whether the target template changes
     that region too (read the proposal to confirm it does what the amendment did), or
     `BEHAVIOR CHANGE`, which means the template's old text comes back; say that one to
     the owner in plain words. A merge carries every amendment by construction, so
     without `--drop` a retired amendment ships silently. Then every merge conflict,
     shown with both sides and a recommended resolution; and what keeping the script
     costs, as concretely as the notes allow ("a guard left as it is keeps today's
     rules exactly"). Then the
     full diff from committed to proposed, so the owner reviews the file that will be
     written, not a description of it. Offer to apply it for them; never apply it on
     a summary alone.
  4. **On yes:** write the proposed file — with every conflict resolved the way the
     owner chose, and no `<<<<<<<` marker left in it — then check its syntax (`sh -n`
     with an `sh` that resolves, Git Bash's on Windows; for the `.py`,
     `python -c "import ast, sys; ast.parse(open(sys.argv[1], encoding='utf-8').read())" <file>`,
     which parses without writing — `py_compile` leaves a `__pycache__` beside the hook
     that a broad `git add` commits), then run the proof `sdlc-setup.md` runs when it installs that file.
     **The hooks stand down while the SDLC state reads `off` or `paused`**, and an
     update run between arcs finds `off`, which `/end-phase` writes: a proof run there
     proves nothing. The state is per clone and per worktree, so read it, and write it,
     in the checkout the proof session runs in. Read
     `python .github/hooks/sdlc-state.py status` first; on `off` or
     `paused`, run `python .github/hooks/sdlc-state.py set phase --by sdlc-update
     --reason "hook proof"` for the proof, then write the word you read back, pass or
     fail — `set off --by sdlc-update --reason "hook proof done"` after an `off`; after
     a `paused`, `set` the stage it kept (with its `--phase` and `--slice`), then
     `pause` with the reason it held. Not `on` and not `off --force`: `on` refuses where
     no stage was saved, and `off` over the proof's `phase` needs `--force` and keeps a
     stage the project was never in. An absent state file needs none of this.
     Record the proof's catch, named, and its reach note, where setup records them.
     **A re-derive record replaces the last one.** The row keeps one current record —
     the kit version the script was last derived at, the date, the catch and its reach
     note — and the record an earlier update wrote there moves verbatim to
     `spec/PROJECT_INDEX_HISTORY.md` under `## Superseded at the <version> update —
     <date>` in this update's commit (where the project has no history file yet,
     create it with the one-line header `/end-phase`'s retirement bullet gives). *Records* is loaded at every slice, and a proof transcript
     kept per update is the largest single item in it on all three adoptions measured —
     6 to 14 KB each. The transcript itself belongs in the update's commit message or
     PR body; the row keeps the line that names the catch.
     A proof that fails puts the committed script back — from a POSIX shell, since
     PowerShell's `>` re-encodes the bytes: `git show HEAD:<path> > <path>` — and
     goes to the owner with its output. Never report a re-derived script as working
     on its syntax check alone. Where the script carries a decline line (step 5),
     append `— superseded by re-derive at kit <target> (<date>)` to it; never delete
     it.
  5. **On no:** say in one line what the project keeps, and record the decline in
     `spec/SDLC.md` *Records*, after the edit-time hook's record, where the template
     says it goes — `Hook re-derive declined: <script> at kit <target offered>
     (<date>)` — so a later update does not re-ask it. Before offering a script, read
     those lines: for the newest one naming it, unsuperseded,
     `git -C /tmp/kit diff --quiet <that version> "$T" -- sdlc-kit/templates/<template>`
     succeeding means the template has not changed since the decline — say so in one
     line and move on; failing means offer it again and name the earlier decline. A
     second decline is a second line: the newest governs.

  ```bash
  # Run once per installed script. T is the target tag; the kit clone is an argument,
  # not a constant, because Git Bash translates a /tmp path only on a command line -
  # native Windows git cannot open one written inside the script.
  T=v$(cat /tmp/kit/sdlc-kit/VERSION)   # the target tag, read from the clone, never typed
  GD=$(git rev-parse --git-dir); mkdir -p "$GD/sdlc-update"
  cat > /tmp/kit-rederive.py <<'PY'
  import difflib, json, os, re, subprocess, sys
  # <script> <template> <values.json> <target tag> <kit clone> [<target-only values>]
  #   [--drop N[,N...]]   local amendments to retire, numbered as an earlier run printed
  args, drop = sys.argv[1:], set()
  if "--drop" in args:
      i = args.index("--drop")
      drop = {int(n) for n in (args[i + 1:i + 2] or [""])[0].split(",") if n.strip()}
      del args[i:i + 2]
  path, tpl, vals_file, target, kit = args[:5]
  tgt_file = args[5] if len(args) > 5 else None
  OLD_NAMES = {"skill-ledger.template.sh": ["skill-ledger-claude.template.sh"]}
  run = lambda *a: subprocess.run(a, capture_output=True)
  def show(tag):                                # a renamed template, by every name
      for name in [tpl] + OLD_NAMES.get(tpl, []):
          p = run("git", "-C", kit, "show", "%s:sdlc-kit/templates/%s" % (tag, name))
          if p.returncode == 0 and p.stdout:
              return p.stdout.decode("utf-8")
      return ""
  tags = [t for t in run("git", "-C", kit, "tag", "--sort=-v:refname")
          .stdout.decode().split() if re.fullmatch(r"v\d+\.\d+\.\d+", t)]
  if target not in tags:
      sys.exit("NO TARGET: %r is not a release tag in %s - set T" % (target, kit))
  target_body = show(target)
  if not target_body:
      sys.exit("NO TARGET: %s holds no %s - check the template name" % (target, tpl))
  if run("git", "status", "--porcelain", "--", path).stdout.strip():
      sys.exit("UNCOMMITTED: %s has uncommitted changes - commit or stash them; a "
               "failed proof restores the script from HEAD" % path)
  head = run("git", "show", "HEAD:" + path)
  if head.returncode != 0:
      sys.exit("NOT COMMITTED: %s is not in HEAD - commit it first" % path)
  installed = head.stdout.decode("utf-8")
  vals = json.load(open(vals_file, encoding="utf-8"))
  tvals = dict(vals, **json.load(open(tgt_file, encoding="utf-8"))) if tgt_file else vals
  def fill(body, v):
      for k, x in v.items():
          body = body.replace(k, x)
      return body, sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", body)))
  def diff(a, b, la, lb):
      return list(difflib.unified_diff(a.splitlines(), b.splitlines(), la, lb,
                                       lineterm=""))
  best = None                       # no newer than the target; the newest wins a tie
  for tag in tags[tags.index(target):]:
      body = show(tag)
      filled, left = fill(body, vals) if body else (None, ["(absent)"])
      if left:
          continue
      n = len(diff(filled, installed, "", ""))
      if best is None or n < best[1]:
          best = (tag, n, filled)
  if best is None:
      sys.exit("NO BASE: no release's %s, filled with these values, resembles %s - "
               "re-read the values from the committed file" % (tpl, path))
  base_tag, _, base = best
  new, left = fill(target_body, tvals)
  if left:
      sys.exit("UNRESOLVED in %s's template: %s - resolve each as setup does, add it "
               "to %s, run again" % (target, ", ".join(left), vals_file))
  b_lines, i_lines = base.splitlines(True), installed.splitlines(True)
  ops = difflib.SequenceMatcher(None, b_lines, i_lines, autojunk=False).get_opcodes()
  amends = [o for o in ops if o[0] != "equal"]
  if drop - set(range(1, len(amends) + 1)):
      sys.exit("NO SUCH AMENDMENT: %s - %s has %d; run without --drop to list them"
               % (sorted(drop - set(range(1, len(amends) + 1))), path, len(amends)))
  if base == new and not drop:
      print("CURRENT: %s already matches the %s template - nothing to offer"
            % (path, target))
      sys.exit(0)
  print("%s: derived from %s" % (path, base_tag))
  # A retired amendment is merged as if it had never been made: its lines go back to
  # the derived-from template's before the merge, so the target's text wins there.
  dropped = [o for n, o in enumerate(amends, 1) if n in drop]
  committed = "".join("".join(b_lines[o[1]:o[2]] if o in dropped else i_lines[o[3]:o[4]])
                      for o in ops)
  t_ops = [o for o in difflib.SequenceMatcher(None, b_lines, new.splitlines(True),
                                              autojunk=False).get_opcodes()
           if o[0] != "equal"]
  out = os.path.join(run("git", "rev-parse", "--git-dir").stdout.decode().strip(),
                     "sdlc-update")
  os.makedirs(out, exist_ok=True)
  name = os.path.basename(path)
  files = {}
  for label, text in (("installed", committed), ("base", base), ("target", new)):
      files[label] = os.path.join(out, "%s.%s" % (name, label))
      open(files[label], "w", encoding="utf-8", newline="").write(text)
  m = run("git", "merge-file", "-p", "--diff3", "-L", "committed",
          "-L", "derived-from " + base_tag, "-L", "target " + target,
          files["installed"], files["base"], files["target"])
  if not 0 <= m.returncode <= 127:              # a conflict count, or git failed
      sys.exit("MERGE FAILED: %s" % m.stderr.decode("utf-8", "replace"))
  proposed = os.path.join(out, name + ".proposed")
  open(proposed, "wb").write(m.stdout)
  print("LOCAL AMENDMENTS (%s, against the %s template, filled):"
        % (len(amends) or "none", base_tag))
  for n, (_, i1, i2, j1, j2) in enumerate(amends, 1):
      print("AMENDMENT %d%s - template lines %d-%d, committed lines %d-%d:"
            % (n, " (DROPPED)" if n in drop else "", i1 + 1, i2, j1 + 1, j2))
      hunk = ("".join("-" + l for l in b_lines[i1:i2]) +
              "".join("+" + l for l in i_lines[j1:j2]))
      print(hunk if hunk.endswith("\n") else hunk + "\n", end="")
  for n, (_, i1, i2, _, _) in [(n, o) for n, o in enumerate(amends, 1) if n in drop]:
      if any(t1 <= i2 and i1 <= t2 for _, t1, t2, _, _ in t_ops):
          print("DROP %d: the %s template changes this region too - check in the "
                "proposal that it does what the amendment did" % (n, target))
      else:
          print("DROP %d: BEHAVIOR CHANGE - the %s template leaves this region as the "
                "amendment found it, so dropping it reverts to the template's text"
                % (n, target))
  print("MERGE CONFLICTS: %d" % m.returncode)
  print("PROPOSED FILE: %s\n" % proposed)
  print("\n".join(diff(installed, m.stdout.decode("utf-8"), path, path + " (proposed)")))
  PY
  python /tmp/kit-rederive.py .github/hooks/sdlc-gate.sh copilot-hook.template.sh \
    "$GD/sdlc-update/values-gate.json" "$T" /tmp/kit
  ```

- **Touch nothing project-owned** (the table above). The kit cannot regenerate those
  files and must not try — the walk-through above writes one only on the owner's word,
  after they have read its diff.
- **Three further owner decisions can arise inside this step**, and all are real halts
  even though step 4 carries the main one: an un-manifested file in a kept `sdlc-kit/`
  folder (below), an optional-hook offer (the record-against-artifact bullet above),
  and the hook-script walk-through above (which carries the version notes' re-derive
  offers). None is decided on the owner's
  behalf.
- If the project kept a `sdlc-kit/` folder from adoption, replace it with the target
  version's bundle — but **enumerate the actual directory contents first** and compare
  them against the old version's manifest. Anything present that the manifest does not
  list is not the kit's to delete: a project put it there (the kit's own field-report
  convention invites exactly that). Report the comparison **with its counts** — N files
  on disk, M in the manifest — so a sweep that enumerated nothing is visibly wrong
  rather than silently clean; then, for every un-manifested file, HALT — a numbered,
  explicitly marked decision per file: the owner
  moves it to a project-owned path (`spec/` is the usual home) or explicitly
  releases it. "It is a verbatim copy of the kit" is the *intended* state of that
  folder, not a fact the procedure may assume; a wholesale replace that never looked
  inside once destroyed a project's only local copy of two commits of authored work.

  Then replace **by copy-over-in-place — never by removing the directory**: delete only
  the *files* the old version's manifest lists (provably the kit's), then copy the
  target bundle over the directory.

  ```bash
  # $K = the target version's sdlc-kit/ folder (inside /tmp/kit)
  cut -d' ' -f3- /tmp/kit-old/sdlc-kit/MANIFEST.sha256 |
    while read -r f; do rm -f "sdlc-kit/$f"; done
  cp -r "$K"/. sdlc-kit/
  ```

  `rm -rf sdlc-kit && cp …` is the wrong shape twice over: on Windows the directory
  removal can fail `Device or resource busy` *after* unlinking every file — a real
  update was left with an empty, still-git-tracked tree exactly this way — and on
  every platform it opens a window in which the project holds no bundle at all if the
  copy then fails. Copy-over-in-place has neither failure mode.

### 6. Verify, re-stamp, land

- Re-run step 3 against the **target** version's manifest: every file just copied must
  now classify `UNCHANGED`, and the only `DRIFTED` entries are the files the owner chose
  to keep. The two runs disagreeing about the copied files (old manifest: changed;
  new: matching) is what proves the classifier discriminates — an all-clear it could
  not fail to produce proves nothing.
- Re-stamp `spec/SDLC.md` (*Kit version: X.Y.Z (updated <date>)*). On a project adopted
  before 0.14.0, also write the *Agent CLI:* line into `spec/PROJECT_INDEX.md` with the
  value the owner confirmed at step 1. On a project whose `spec/SDLC.md` has no *Kit
  home repository:* line (adopted before the placeholder existed), write it with the
  URL this update cloned the target kit from at step 2 — the same fact, observed in
  this session. When the line **is** present, compare it against step 2's clone URL:
  this is the one moment the record and its artifact are held at the same instant, and
  a mismatch goes to the owner as a finding — never a silent rewrite — because the
  recorded URL is where `/sdlc-retro` will submit.
  **These lines are the only project-owned content an update may write** —
  and the latter two only when absent, never to overwrite an answer already recorded —
  **with these stated exceptions**: the artifacts an accepted re-offer installs (the
  TDD-guard pair; the ledger's Copilot JSON, or its `"Skill"` block merged into the
  existing `.claude/settings.json` the way setup's Existing mode merges hooks; a hook
  script the step-5 walk-through re-derived, with its proof's record — which replaces
  the record an earlier update left, that one moving verbatim to
  `spec/PROJECT_INDEX_HISTORY.md`), each
  written only on the owner's word at that halt, following setup's own step; the
  0.42.0 note's one-time moves of superseded text into
  `spec/PROJECT_INDEX_HISTORY.md` — the moved text verbatim, with the carries and
  the backlog entries that note names and nothing else, and only on the
  owner's yes to that note's one decision; the 0.43.0 note's
  backlog move into `spec/BACKLOG.md` (a verbatim template copy plus the entries moved
  verbatim, the entry-prefix rewrite and the project's own redirect text removed, each
  shown as its own hunk) and its removal of unedited template comments, each on the
  owner's yes to its decision; the 0.43.1 note's move of `Fold marker answered:` lines,
  verbatim, from *Records* into `spec/PROJECT_INDEX_HISTORY.md`; and the
  empty `spec/PRODUCT_CONTRACT.md` the 0.23.0 note (`reference/UPDATE_NOTES.md`) creates
  — a verbatim template copy, only when absent, never content.
  **A further exception is the friction closure step 4 proposed:** once the verify above
  passes, for each `RULING OPEN` entry the owner confirms the release fixed — checked
  against the installed file, not the changelog's word — flip its disposition in place
  to `implemented in kit vX.Y.Z` — the release tag names the commit, and this update's
  own commit does not exist yet — the shape `/sdlc-retro` step 6 writes and closes on.
  An entry the owner does not confirm keeps `RULING OPEN`; nothing is flipped without
  that word.
  Do them last, so an aborted update never claims a version it does not hold.
  **More lines join them only when this update actually put an offer to the owner** —
  the TDD-guard and skill-ledger offers (step 5's record-against-artifact
  bullet), each declined hook-script re-derive (`Hook re-derive declined:`, step
  5's walk-through), and the 0.44.0 note's three recipe choices (`Half-way lint
  variant:`, `Half-way typecheck variant:`, `RED pattern:`, with the guard note's
  collection-error clause and mode date) and the 0.47.0 note's one (`Format-in-place
  variant:`) — then their answer is recorded in
  `spec/SDLC.md` the way setup records it — a declined re-derive in the form the
  walk-through gives, since setup writes none — decline included. Each is written only
  when its offer was made and answered in this session, never inferred and never
  rewritten: an update that did not ask does not get to record an answer. Without it a
  decline leaves no trace and every later update re-asks a settled question, which is the
  whole reason the lines exist.
- Land as a normal PR (`chore/update-sdlc-kit-X.Y.Z`).
  Report to the owner what changed *behaviorally* (from the changelog), not just which
  files moved.
- Claim only what was checked. "Nothing project-owned touched" may be said when the
  final diff was read against the ownership table — not asserted from the manifest,
  which structurally cannot see files it never listed. An unverified reassurance is
  worse than silence, because it stops the reader looking.

## Notes

- Changelog entries marked *[adoption-only]* changed templates or the non-installed
  reference docs, read only at `/sdlc-setup` time; they affect new adoptions, not this
  project (`reference/REVIEW_LENSES.md` is installed and its changes are
  *[installable]*; on a Copilot project so is `templates/explore.agent.template.md`,
  copied verbatim to `.github/agents/`; from 0.20.0 so is
  `templates/close-out.template.sh`, copied verbatim to
  `.github/hooks/sdlc-close-out.sh` on both CLIs; from 0.22.0 to 0.37.1, on a Copilot
  project that accepted the backstop, so was `templates/close-out-hook.template.json`,
  copied verbatim to `.github/hooks/sdlc-close-out.json`; from 0.28.0
  `templates/sdlc-impact.template.py` → `.github/hooks/sdlc-impact.py`, and from 0.34.0
  `templates/sdlc-cosmetic.template.py` → `.github/hooks/sdlc-cosmetic.py`, and from
  0.39.0 `templates/sdlc-state.template.py` → `.github/hooks/sdlc-state.py`, both CLIs,
  verbatim). If one fixes
  something the project cares about, raise it with the owner as a manual follow-up —
  never apply it automatically.
- Skipping several versions is fine: classify against the version the project is on,
  copy from the target, read the changelog for everything in between.
