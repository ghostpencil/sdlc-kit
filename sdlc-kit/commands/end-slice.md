# End Slice

Close out the current slice: gate → close-out licence → review → fix → mutation check →
verification → suite and commit → record check → record. Runs without asking except for
owner-facing design questions. Process reference: `spec/SDLC.md` — **read by section,
never whole**: find the heading a step names (`grep -n '^##' spec/SDLC.md`) and read
that range.

## How to use

`/end-slice` — after the slice's exit criteria are met, before `/clear`. **Owner-typed
only**: `/next-slice` ends at the slice-ready hand-back and never chains into this
command — close-out commits and pushes without asking, and the hand-back is the owner's
moment to inspect the work first. If this command was reached without the owner asking
for it, stop.

**Stay on the model the slice was built on, unless the model policy names this
command as a moment to set it.** The review (step 4) is the analysis-heavy part: state
the tier the policy (`spec/SDLC.md`, *Model policy*) records for it. Where that tier
is higher than the session's, step 4's fresh-context route takes the review there;
switching this session up instead carries the whole build context to the larger model
on every remaining call.

## Workflow

### 1. Sanity check

- **Read `spec/SDLC.md` *Records* once, here, in one range.** Later steps cite what
  it records and do not read it again: the gate (steps 2 and 7), the guard note, the
  close-out checker's lines (steps 8 and 9), the CI line and whether the project
  carries an impact view (step 10).
- **Then one call for the slice's facts:** `python .github/hooks/sdlc-state.py brief`,
  with `--base <sha>` where the slice already committed. `<base>` is `HEAD` when the
  slice has made no commit, else the parent of its first commit. It is a report and
  refuses nothing; `not available` on a line is a complete answer. A helper without
  the verb is an older install: say so, and read the same facts by hand (`context`,
  `status`, `git status`, `git diff --stat <base>`, the guard log's lines since the
  base).
- Read these from it. None refuses anything or reopens the slice:
  - a state of `paused` or `off` during a slice: said in one line;
  - **`unguarded while paused`**, with the pause reasons it prints. Sanctioned or
    forgotten is the retro's reading, not this step's;
  - **`guard violations`**, with the files: writes a guard in logging mode recorded
    and never spoke. They are the owner's evidence for arming deny (`/end-phase`
    asks);
  - **`collection-error reds`**: `n/a` is never `0`. A count above `0` is the owner's
    evidence for the strict RED pattern (*Records*);
  - **the `actual:` line**, which step 9 writes into the phase spec.
- If its tree is clean and nothing is committed since `<base>`, report that there is
  no slice to close and stop. A slice that already committed everything is still a
  slice to close.
- If it says the branch is the main branch, stop and say so. Where it cannot name the
  main branch, confirm that yourself.
- **A slice `/next-slice` declared docs-only** (its §4 — ratified test approach `none`,
  no source edit beyond comments and layout, no test file planned) is confirmed here
  against **everything the slice will commit**: the paths `brief` listed, untracked
  ones included (where it printed `... N more`, read `git status --short` itself), plus the files of any commit this slice already made on the arc
  branch. No test file, tracked or untracked, and no production
  source file unless the cosmetic classifier answers exit 0 for it:
  - write the file's content before the slice to a temp file outside the working tree,
    byte for byte — `git show <base>:<path> > <temp>` from a POSIX shell. PowerShell's
    `>` re-encodes, so where the shell tool resolves no `sh`, run the redirect through
    the `sh.exe` the close-out checker note in `spec/SDLC.md` records: `& '<that
    sh.exe>' -c 'git show <base>:<path> > <temp>'`;
  - run `python .github/hooks/sdlc-cosmetic.py <temp> <path> --as <path>` and quote the
    line it prints in the hand-back (step 10).

  A file absent at the base or absent now, any exit other than 0 (no python included),
  or no classifier installed voids the declaration — and so does any source file at all
  where `spec/SDLC.md` slice-loop step 4 does not carry the classifier clause: the
  project's process file wins. Voided, the slice is not docs-only and every step runs
  as written. Holding, step 3 declares no licence, step 4's review runs as ever, and steps 5
  and 6 are written as their stated skips without being walked — `mutation: none — no
  new guards` and `verify: skipped — docs-only slice` — **unless the slice's
  deliverable is itself a check**, which owes step 5's third case.

### 2. Run the gate's steps that run no tests

From the gate as *Records* gives it (read at step 1), run, in order and **in one
call**, **the steps that run no tests** — lint, typecheck, a compile check. **The test
suite runs once per close-out, at step 7, on the tree as it will be committed**: steps
4–6 edit the tree, and a suite run before them is a run on a tree nobody commits.
Where the recorded gate is one command that cannot be split, nothing runs here and the
whole gate runs at step 7.

All steps green before going on; fix failures first (TDD skill rules apply if tests
change). Green means green **against the gate baseline recorded there** — zero for a
clean adoption, the recorded counts for a project adopted with a red baseline. Any
increase is a regression and is fixed in this slice. Read the baseline; never assume
it is zero. And green here is green **in this session's shell** — where local and CI
disagree about a measurement, CI is authoritative and the disagreement is itself a
finding.

### 3. Declare the close-out licence

Where the TDD guards are installed, declare the close-out licence now, before step 4's
first edit, and record the state **in the same call**:

```
python .github/hooks/sdlc-state.py license close-out "<the step, one line>"
python .github/hooks/sdlc-state.py set close-out --by end-slice
```

A helper without the verb is an older install: write the one line to a file and move
it to `.git/sdlc-tdd/close-out-license` (in a linked worktree,
`$(git rev-parse --git-dir)/sdlc-tdd/`; the guard's refusal names the path). **One
declaration covers steps 4 through 7** — their writes are review fixes, mutations,
probes and gate fixes. It is the close-out licence and never the refactor one: a test
edit revokes the refactor licence, and close-out's own order edits tests between its
production writes. The guard grants nothing on a licence without a counted green in
this session — the build's last green run is that green; a session that has none
(restarted, or resumed after `/clear`) makes one bare run of the slice's tests first,
and re-declares before its next production write. A docs-only slice (step 1) and a
project without the guards skip the declaration.

The state is recorded licence or not (it replaces a `paused` state: the close-out is
the owner's own command).

### 4. Slice code review

Run the `diff-review` skill (`.claude/skills/diff-review/`) on the slice's diff: `git
diff <base>` — the working tree against the slice base step 1 defines, which covers
uncommitted, staged and already-committed slice work alike. Never `<main>...HEAD`:
that range is the whole phase, `/end-phase`'s review. It reviews along two axes
reported side by side, never merged: **Spec** — does this implement the slice's exit
criteria, and only those — and **Standards** — does it follow the conventions recorded
in `CLAUDE.md` *Runtime Conventions*.

**Two routes, and the `lenses:` line says which ran.**

- **Inline** — this session runs the skill itself. The default.
- **In a fresh context** — one read-only sub-agent runs the skill and returns findings.
  Give it: the diff command, the slice's exit criteria and the spec items its row cites
  (quoted, not summarized), the lens names triggered below with the path of the lens
  file, and the read-only rule. It runs on the tier the model policy names for review
  where the CLI can route a sub-agent's model; where it cannot, the hand-back says
  which tier the review ran on.
  Its findings are claims like any others and meet the same triage below; what it
  returns is all this session has of the review, so ask for file and line on every
  finding. **On Copilot CLI**, use this route only where no TDD guard is installed or
  `.github/hooks/sdlc-tdd-guard.sh` contains `parentAgentId` — an older guard reads a
  sub-agent as a new session and clears the licence step 3 declared.

The built-in `/code-review` (Claude Code only) is the owner-typed, billed escalation;
it is not this step and this command cannot launch it. A deeper specialist fan-out
(`pr-review-toolkit`, Claude Code) is optional. Whatever ran — a deepening, or any
substitute for the skill — is named in the hand-back (step 10): a review whose depth
is not stated is one nobody can weigh.

**The review is read-only in the shared tree**, on either route: it reviews the
uncommitted working diff, so no `git checkout`, `git restore`, or `git stash`; fixes
come back as findings, never as edits.

One lens the diff-shaped review structurally lacks — apply it explicitly:

- **Consumers of changed behavior.** For every error/return path this slice changed
  (raises, handlers, status codes, return shapes), name each **consumer** of that path
  and state what it did with the *old* behavior. The defects that survive clean slice
  reviews live one layer away, in a consumer written against behavior that just
  changed.

Also apply the matching lens from `.claude/commands/REVIEW_LENSES.md` — otherwise skip
that file — if the slice:

- changed error propagation, or added a catch or failure path or logging around one;
- swept the codebase for a pattern, or wrote a script or check whose output will be
  trusted;
- touched an object that outlives a request or is reachable from more than one;
- took in outside data or passed it to an interpreter;
- added or changed a test double (a fake, stub, fixture, or harness method standing in
  for a real dependency);
- deleted, skipped, or gutted a test `spec/PRODUCT_CONTRACT.md` names as a pin (opening
  the contract to check that is the disposal-intent lens's sanctioned exception to its
  read-at-phase-boundaries rule; a project without the file says so rather than
  silently not firing);
- added a test the slice itself then deleted, skipped, or gutted;
- ran under armed TDD-ordering guards with a new test reaching into internals the mock
  policy fences off.

**Each applied lens reports by name with its verdict** — `<lens>: <finding, file and
line | clean>` — **the verdict and its anchor, nothing more**: the reasoning goes in
the hand-back, a deferred finding's in its backlog entry. A review that applied none
writes `no lens triggered`. The verdicts go into the slice commit body as the `lenses:`
line (step 7), opened by the route: `lenses: inline — …` or `lenses: fresh — …`; an
unmarked line reads as inline — the session's own statement, which the checker does
not verify. The line is the only record that a lens ran and found nothing.

Triage findings — **verify each one against the source before it enters any pile.** A
finding is a claim about the code; severity is asserted by the reviewer, not measured.
Findings that did not survive verification are reported in the hand-back alongside the
ones that did, never dropped silently.

- **Fix now:** correctness bugs, silent failures, trust-boundary violations, anything
  CRITICAL/HIGH.
- **Defer:** style/structure improvements, latent issues with no current trigger. Each
  gets a one-line backlog entry with rationale (step 9), its stated cause marked
  **measured** (you reproduced or observed it) or **suspected** (you inferred it).
- **Owner question:** anything that is a design decision, not a defect — HALT and ask,
  per the hand-back standard (`spec/SDLC.md`, *Owner halt points*): plain English, the
  decision numbered and marked, options with a recommendation.

One finding class overrides the buckets: a finding that contradicts a **ratified spec
decision** (`diff-review` names these as spec conflicts, CRITICAL) **or a convention
recorded in `CLAUDE.md`'s *Runtime Conventions***. It is neither fixed silently nor
deferred as style — it takes halt 3: fix the code now, or amend the decision or
convention it contradicts, and which one yields is the owner's call.

**A fix is confirmed by a bare run of the tests that pin it**, in this session's shell,
not by the gate — the suite runs once, at step 7.

**When a halt's answer asks for more than a fix** — more than one red–green cycle, or
a changed decision or behavior — it is not built here (`spec/SDLC.md`, *Owner halt
points*, *A halt that sends work back*): record the answer where the halt records it,
write the work as a slice row in the phase spec (`S4b`, with its exit criteria) and
name it next up in step 9, and close out what is already built.

The review step is done when every finding is dispatched — fixed, deferred with its
marker, discarded with its reason, or raised to the owner — and the hand-back names
the discards.

### 5. Mutation check — a new guard must be seen to fail

For every **new guard, branch, or error path** this slice added (review fixes
included): delete or invert it once, run the test that claims to pin it, and watch it
fail on exactly that test — then restore and confirm green **with a bare test run**,
never the gate: where the TDD guards are installed only a single bare test command
counts. Use the mutation-testing skill (`.claude/skills/mutation-testing/`) for
anything beyond a quick delete-and-run. A check is only trustworthy once it has been
made to disagree; a guard whose deletion leaves its test green is untested code. The
runs happen in this session's shell. The step is done when every new guard has been seen to fail on exactly its own test. The
outcome goes into the slice commit body (step 7) — `mutation: <N guards, each seen to
fail | none — no new guards>`.

**A characterization slice has no new guard and is not exempt — its trigger reads the
other way round.** When the slice's tests pin behavior that already existed (a
characterization pass, a coverage backfill), what is new is the **tests**: mutate the
production code each one claims to pin and watch that test fail. Where the count is
large, **sample**: take the tests pinning the behaviors whose silent loss would cost
most, and say how many of how many (`mutation: 6 of 129 characterization pins, each
seen to fail`).

**A slice whose deliverable is a sweep, a ratchet, or a check is the third case, and
`mutation: none` is wrong for it** — a docs-only slice included. When the exit
criterion *is* a check ("no entry cites a line number", "no module exceeds N
statements"), that check owes a made-to-disagree run of **itself**: feed it a planted
violation in a scratch copy, watch it fire on exactly that, then confirm it is clean
on the real tree. Record it in the same shape: `mutation: 1 check seen to fail — <the
check>, fed <the planted violation>, fired on exactly that`.

**An edit-time gate hook may reject a mutation before any test runs** (`spec/SDLC.md`
*Records* says whether one is installed): it lints the file just edited, and a
mutation is often code a linter flags — an unused local added to push a count over a
limit, an unreachable branch. That block is not the mutation being wrong and not the
linter being misconfigured. Write the mutation in a form the hook passes (an added
statement at module level, where unused-variable rules do not apply).

**The licence is step 3's.** If none is in force, re-declare it as step 3 says before
the first mutation — never the refactor licence, which this step's own restores of
test files would revoke.

**Restore by undoing the edit, not by restoring the file.** The slice's own
implementation is uncommitted underneath the mutation, so `git checkout -- <path>`
restores the path to **HEAD** — reverting the mutation *and the slice* — and `git
stash` parks the slice the same way.

- **Undo the mutation the way you made it — a targeted edit of the same hunk,
  inverted.** The default, safe whether or not anything is committed.
- **A VCS restore is available only when the path carries no uncommitted work** —
  checked with `git status --short <path>` before mutating, not assumed.
- **A scripted runner is the one sanctioned whole-file restore, and only in this
  form.** It reads the file as **bytes**; applies each mutation as an exact bytes
  replacement whose anchor it asserts occurs exactly once; runs the one pinning test;
  writes the original bytes back in a `finally`; and asserts the file's sha256 equals
  the pre-mutation hash before the next mutation. Keep the script outside the
  repository (a session scratch directory). It writes production source through the
  shell, so it is the one carve-out in `CLAUDE.md`'s edit-tools rule, run under the
  close-out licence. A killed process runs no `finally`, so the `git diff` check below
  stays mandatory after the run.
- **Never restore by writing the file's text back through a whole-file
  read-then-write**: it normalizes whatever it round-trips — line endings, the
  trailing newline, an encoding — and rewrites every line of a file it was meant to
  leave alone.

Either way, confirm the file is back — `git diff -- <path>` empty of the mutation —
before the next run. A mutation left in the tree is the worst outcome available here.

Mutate **one thing at a time and revert between**: stacked mutations make a red run
unattributable. Where a file offers more targets than are worth exhausting, take **a
sample of three to eight** and say in the record how many of how many.

### 6. Slice verification — optional, and never silent

Run the `change-verify` skill (`.claude/skills/change-verify/`) on a nontrivial slice:
exercise the changed behavior through the path its real caller takes — the CLI's argv,
the HTTP route, the queue message — not the test harness. The gate is evidence about
the suite; this is the only slice-level evidence about the **behavior**. The skill's
report contract applies: a transcript block per run — a pass not observed is not a
pass.

**Say which route ran.** The `verify:` line opens `ran (change-verify) —` when the
skill was dispatched and `ran (inline) —` when the session exercised the behavior
itself under the same report contract. Both count; an unmarked `ran` reads as inline.

**Skipping is legitimate; skipping silently is not.** On a small or mechanical slice —
config, a change the gate fully pins — state the skip and its reason in the hand-back.
A docs-only slice (step 1) states `verify: skipped — docs-only slice`. Either way the
one-line outcome goes into the slice commit body (step 7):

```
verify: ran (change-verify | inline) — <verdict per behavior, naming the shell it ran in>;
        not exercised: <what could not be reached, and why | nothing>
or
verify: skipped — <reason>
```

**The `not exercised:` half is required, and `nothing` is a real answer that must be
written out.** The skill's third verdict — *not exercised, and why* — is a first-class
result, never folded into the first: a run that reached everything says `nothing`, and
a run that did not names what it missed. The shell is named because this step runs in
the **agent's** shell, and a pass here does not stand in for halt 4's owner
acceptance, which is the same exercise in the owner's.

If it observed a break, the fix goes through the loop a review fix does: apply,
confirm with a bare run of its tests, and any new guard joins step 5's mutation
obligation. A harness or probe written into the repository is production source to
the guards, covered by step 3's licence.

### 7. Run the gate once, then commit

**Run the gate as recorded, every step in order, on the tree as it now stands** — the
close-out's one full-suite run, green by step 2's rule: against the recorded baseline,
in this session's shell. Nothing writes to the tree while the suite runs. A red
step is fixed and the gate re-run; a fix that adds a guard owes step 5 for it. Where
steps 4–6 changed nothing and step 2 already ran the no-test steps, the test step
alone is the gate here.

**The suite is owed when code changed since its last green full run, and only then**
(`spec/SDLC.md`, *The Gate*). A slice that changed code owes it: no check is needed.
A docs-only slice, or this command typed again after its suite ran, asks first:
`python .github/hooks/sdlc-state.py suite check`. On `suite: current` the test step is
not run, and the hand-back quotes that line in place of a test count. `owed`, a
helper without the verb, or any doubt: the suite runs.

After a green full run, record it **in the same call as the commit, before it**:
`python .github/hooks/sdlc-state.py suite record "<the runner's summary line>"`,
the line carrying the coverage total where the gate reports one: `/end-phase` reads
its numbers from this record when it skips the run.

Then commit. Write the multi-line message in the shell tool's own literal form — a
heredoc on a POSIX shell tool (Claude Code's Bash), a single-quoted here-string on a
PowerShell one (Copilot's measured shell tool). Subject line in the project's own
convention where one is recorded; the shape below is the kit's default:

```
git add <files>   # add the slice's files explicitly; never git add -A blindly
git commit -m "$(cat <<'EOF'
<type>(<area>): <slice summary>

<what and why, briefly>

RED: <test command> — <the failing line> — exit <code>   (one per behavior batch)
lenses: <inline | fresh> — <lens: finding | lens: clean, …  | no lens triggered>
mutation: <N guards, each seen to fail | none — no new guards>
verify: <ran (change-verify | inline) — verdict per behavior, naming the shell; not exercised: <what, why |
        nothing> | skipped — reason>
EOF
)"
```

The `RED:` lines are the slice's observed-red record, copied from the running record
`/next-slice` §4 keeps as each red is observed — the exact test command, the failing
test's line, the exit code. A behavior whose red was not observed is written
`RED: not observed — <reason>`, never omitted, and a slice with no behavior batches at
all (docs, config) writes the zero-form `RED: none — no behavior batches this slice`.
An observed red cannot be reconstructed at close-out: the commit only carries what the
loop already wrote down, and `/sdlc-retro` reads it off `git log`.

### 8. Verify the record — structural, and quoted

Run the close-out checker on the commit just made — in **the agent's shell tool** —
with the invocation the close-out checker note in `spec/SDLC.md` (*Records*) records
**for the CLI running this session** (read at step 1). The note's line is the record,
never a guessed form. **In the same call, run its `docs-check` mode on the same
commit**, for one thing only: the `backlog:` line it prints carries `highest id <N>`,
the number step 9 appends above. Read the record check's output — a pass not observed is not a pass. `COMPLETE` at
the first run is a clean line and is not repeated in the hand-back; anything else is
quoted there in full.
A project whose `spec/SDLC.md` carries no such note has no line to run: say so in the
hand-back and have the note resolved by `/sdlc-update`; never guess an invocation.

The checker verifies **structural presence only**: every evidence line of step 7's
record present, or carrying its stated-skip form — one line per key for
`lenses:`/`mutation:`/`verify:` (a duplicate fails), each key at the start of its
line. It never verifies truth, and it reads nothing inside a line: **a `verify: ran`
line missing `not exercised:` passes it, so read that line yourself before accepting
COMPLETE.**

- **INCOMPLETE** — `git commit --amend` the slice commit with the real outcome, or
  with the stated-skip form if the step was skipped. Never with invented evidence.
  Re-run until COMPLETE.
- **CANNOT CHECK** — fix what it names and re-run. Never proceed past it silently.

### 9. Record in PROJECT_INDEX and the backlog

Update `spec/PROJECT_INDEX.md`, and append to `spec/BACKLOG.md` — **search the backlog,
never load it**: this step needs whether a given item already has an entry, which is a
search, and the highest number, which step 8 printed. (A project whose backlog is still a section of
the index writes there, says so, and expects `backlog: n/a` below.)

- **Mark the slice done in the current phase's status/START HERE section. Status only —
  one line, and it replaces the previous slice's line.** Before replacing that line,
  read what it says is owed: anything owed that no backlog entry and no phase-spec line
  carries becomes a backlog entry in this commit — a status line is not a home for
  work. The detail of what the slice did lives in the phase spec and the commit
  message. **The budget is 25 lines added by this docs commit, to the index and
  `spec/BACKLOG.md` together** — the status line plus whatever backlog, gotcha, and
  friction entries the slice genuinely produced. That number is a copy; the enforcing
  home is the `BUDGET` constant in `.github/hooks/sdlc-close-out.sh`, and the
  observer's output below quotes the budget it used.
- **Append deferred review findings to `spec/BACKLOG.md`**, each **starting on a line
  with its number, a full stop and a space** (`37. `, no bullet — the file's header
  states the shape, and where a closing marker goes), then the rationale, provenance
  (e.g. "(slice review, <date>)"), and step 4's cause marker (**measured** /
  **suspected**). **The number is the next integer above the `highest id` step 8's
  `backlog:` line printed**, which is read over the backlog and
  `spec/PROJECT_INDEX_HISTORY.md` together; where that line is `n/a` or missing,
  search both files for it. Step 8's line is this close-out's own reading of the
  committed files; a number from before it, or one guessed from the entry count, is
  not. A retired entry keeps its number, and every
  step downstream addresses entries by number.
- If this slice added a tool, runtime, or service the gate now requires, record it
  (*The gate* in `spec/SDLC.md`; Environment gotchas in PROJECT_INDEX) and add it to
  CI in the same commit.
- **Escalate a recurring gotcha instead of re-describing it.** Before appending to
  Environment gotchas, read what is already there: if this slice is the **third
  consecutive** one to record the same hazard, it stops being a note and becomes a
  check — a gate step, a hook, or a test — or the owner ratifies it as unpreventable
  and the entry says so, with the recurrence count. Those are its only two closed
  states: a sharper note is neither, and neither is having been absorbed by a retro —
  count the recurrences past absorption, and say in the entry when it was absorbed
  with nothing built. **A control that hands the operator a remediation command scopes
  that command to the population the control actually flags** — the *verify the
  denominator* lens applies to the control's own output.
- **Kit friction gets written now or never.** Was anything in this slice friction with
  the *process* rather than with the code — a rule fought, worked around, or silent
  where a decision was needed? One line to the Kit friction log in PROJECT_INDEX, in
  the log's prescribed shape — `- <YYYY-MM-DD> — <the friction, one sentence> — open`.
  The retro reads this log and cannot reconstruct what was never recorded. Two things
  count as friction whatever each slice's own verdict was, read from the arc's own
  records (`git log <base>..HEAD`; the earlier slices' commit bodies):
  - **a stated skip, three slices running** — a step this file or `/next-slice`
    prescribes, skipped for the same reason in this slice and the two before it: one
    line naming the step, the reason, and the three slices;
  - **one dependency named in `not exercised:` three slices running** — one line
    naming the dependency and the slices.

  Each is written **once**, and so is any friction: where the log already holds an
  open line for the same friction, **add nothing to its text** — raise its count
  (`(×3, last S7)`, placed before ` — open`) and say in the hand-back that it stands,
  recorded <date>, with the owner action it waits on if there is one. A changed
  reason is a new line. **A friction the project fixed on its own side** is closed
  here, not left open for a retro: ` — routed to backlog #<N> (<date>)` in place of ` — open`,
  naming the backlog entry that records the fix, which must exist.
- **Write the slice's actuals into the phase spec**: step 1's `actual:` line, copied as
  printed, on its own line under the slice row's `size:` line. `/plan-phase` and
  `/next-slice` size later rows from these lines. It is a claim: read at step 1, in this
  clone, and reconciled by nothing. A `brief` that printed `actual: not available`, no
  `brief`, or an arc with no phase spec writes no line.
- Note the next slice up, so `/next-slice` in a fresh session can orient without help.

Make these edits together, then **in one call** commit the docs change separately
(`docs: PROJECT_INDEX — <slice> done; next up <next>`) and run the close-out checker's
**`docs-check`** mode on that commit, the invocation step 8 used.
**Quote a line in full only when its verdict is not `OK` or `within`**; otherwise the
three verdicts are clean and the hand-back does not repeat them. It is **log-only**: it never fails this step and exits
0 even on its own errors.

- **`docs budget:`** counts the lines the commit added to the index and the backlog
  against the budget. `OVER` is a question for the hand-back — a genuine many-entry
  close, or a write-up? — and "more entries than usual, here is why" is a complete
  answer.
- **`loaded size:`** reports the bytes every session pays for at that commit: the
  index, the instruction files together, and `spec/SDLC.md`'s *Records* section, each
  against a constant in the script. `ABOVE` is answered in the hand-back by saying
  what grew; the exit paths are `/end-phase`'s.
- **`backlog:`** reads `spec/BACKLOG.md` at that commit: the open entries, the highest
  number over the backlog and the history file, and any number used twice. Each of
  these is fixed here, before the push, by amending the docs commit and re-running:
  **`DUPLICATE`** — renumber the later-provenance entry to the next integer above the
  highest id the line reports, the old number kept in its own text as `(was N)`, never
  on a line of its own; **`UNNUMBERED`** — an entry written as a bullet: give it its
  number the same way; **`MISPLACED`** — a closing marker on a continuation line: move
  it to the end of that entry's numbered line. `n/a` is a project whose backlog is
  still in its index.

An older install prints fewer than three lines, and a project whose `spec/SDLC.md`
records no `docs-check` invocation has no line to run — say so in the hand-back rather
than guessing one.

### 10. Hand back

**One call does the push and everything that only reads after it**, each command on
its own line so one failing does not hide the next one's output:

```
git push                      # the slice commit and its docs commit together
python .github/hooks/sdlc-state.py set phase --by end-slice
gh run list --commit <the pushed head's full sha> --limit 1 --json databaseId,status,conclusion
python .github/hooks/sdlc-impact.py slice
python .github/hooks/sdlc-impact.py clear-base
```

Never a PR here; that is `/end-phase` (Notes). The `gh` line is for a project whose CI
line (*Records*, read at step 1) says CI runs on the arc branch or on a draft PR for
it; where it runs only on the main branch, leave the line out and say so. Another
provider: its own equivalent, named in the hand-back. The two impact lines are for a
project that carries the view (`spec/SDLC.md`, *Architecture impact view*); a project
with no such section leaves them out and says so, never guessing an invocation.

**Then watch the run, only when its status is not yet completed:**
`gh run watch <databaseId> --exit-status`.

Filter by `--commit` alone, never with `--branch` added. State exactly one of three
outcomes in the hand-back:

- **`CI: green`** — the run for this head completed with success.
- **`CI: red — <the failing job>`** — the slice stays closed, and the failure is **the
  next slice's first work**. Say so in the summary, not the detail; `/next-slice`
  reads CI itself at orient.
- **`CI not observed — <no run for this head | run still in progress>`** — never
  rendered as green, and never as the slice being incomplete. `/next-slice` reads it
  again at orient.

**The architecture impact view**: read the block `slice` printed and, where **the
footprint changed from the preview** `/next-slice` handed back, quote it and say so
— a close-out review that added a file the owner never saw
in the preview is the case worth naming. It is a comprehension aid and gates nothing:
its summary never enters the commit body's evidence keys, and an `UNAVAILABLE` is one
stated line. No graph refresh runs here, whatever a `Graph refresh:` line in
`spec/SDLC.md` says of slice end.

Report per the hand-back standard (`spec/SDLC.md`, *Owner halt points*), **by
exception**. Three parts, in this order:

1. **The summary**, in plain-English bullets: what the slice now does; the gate with
   its test count, or the `suite: current` line it rests on; the CI outcome; what is
   next; and any decision the owner still owes, **numbered and explicitly marked**.
2. **`Not clean:` — only the lines that are not clean.** A clean line is not written:
   the evidence is in the slice commit body, and step 8 confirmed it is there. What
   is written, each on one line:
   - a review finding fixed, deferred (with its backlog number and cause marker) or
     discarded as unverified, named; a review route other than inline, or anything
     that deepened or stood in for the skill;
   - a mutation that survived its first pass; a RED written `not observed`;
   - a `verify:` that was skipped, with its reason, or whose `not exercised:` is
     anything but `nothing`;
   - a record check that was not `COMPLETE` at its first run, and how it was
     remediated;
   - a docs word other than `OK` or `within`, answered, not merely reported;
   - a guard count above zero — unguarded while paused, violations (the files and
     the guard's mode), collection-error reds (one sentence saying the strict RED
     pattern exists and where the choice is recorded) — and a state of `paused` or
     `off`;
   - a docs-only declaration, with the classifier's lines; a friction line that
     stands from an earlier slice;
   - a footprint that changed from the preview; a tool substituted for one this file
     names; a step this file prescribes that did not run.

   A close with nothing to list writes `Not clean: nothing`.
3. **One closing line**: the two commit hashes and `evidence in the slice commit body`.

End with: **safe to `/clear`**.

## Notes

- Never mark the slice done if the gate is red or the review left unfixed CRITICAL items.
- Do not start the next slice in this session — fresh context per slice is the rule.
- Never open a PR here. A **draft** PR opened only so CI runs on the arc is not one
  (`spec/SDLC.md` *Shape*); `/end-phase` marks it ready. **Slices accumulate on one arc
  branch until `/end-phase`**, in BUILD and STABILIZATION alike, and follow-on work
  arising from this slice's own review belongs on this same branch.
