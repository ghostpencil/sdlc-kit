# End Slice

Close out the current slice: gate → close-out licence → review → fix → mutation check →
verification → commit → record check → record. Runs without asking except for owner-facing
design questions. Process reference: `spec/SDLC.md`.

## How to use

`/end-slice` — after the slice's exit criteria are met, before `/clear`. **Owner-typed
only**: `/next-slice` ends at the slice-ready hand-back and never chains into this
command — close-out commits and pushes without asking, and the hand-back is the owner's
moment to inspect the work first. If this command was reached without the owner asking
for it, stop.

The review (step 4) is the analysis-heavy part; check the model policy recorded in
`spec/SDLC.md` (*Records*; `/model` to switch — on a CLI where routing is
operator-performed, the policy names the moment to set it).

## Workflow

### 1. Sanity check

- **Read the SDLC state before anything writes it:** `python .github/hooks/sdlc-state.py
  status`, quoted (`spec/SDLC.md` *Shape*; a project without that helper predates it —
  skip and say so). If it reads `paused` or `off` during a slice, say so in one line —
  reported, never a reason to refuse: the close-out proceeds. Then count the
  `paused: unguarded production write` lines in `.git/sdlc-tdd/guard.log` (the
  directory `$(git rev-parse --git-dir)/sdlc-tdd/` in a linked worktree) dated since
  the slice's base commit, and carry that count to step 10. A nonzero count is
  stated beside the RED evidence with the pause's reason from `sdlc-state.log`; whether
  it was a sanctioned pause or a forgotten one is the retro's reading, not this step's.
- **Count two more things in the same pass over that log**, same window, where the TDD
  guards are installed (the guard note in `spec/SDLC.md` *Records* says; no guards, no
  log, one stated line). **`VIOLATION` lines** — `VIOLATION production write without
  observed red` — each a production write the guard would have denied if armed. In
  logging mode the guard records them and says nothing, and until this step no command
  read them: one adoption's log held 26. Carry the count and the files named to
  step 10. **And the reds that were collection errors**, where that guard note carries a
  `collection-error red signal:` clause: count the log lines containing the text the
  clause gives. Such a red is counted by the default pattern on purpose — a new
  module's first failure is its import — and it licenses a production write with no
  assertion yet seen to fail. A note with no such clause has no count; say `n/a`, never
  `0`. Neither count refuses anything or reopens the slice: the first is the owner's
  evidence for arming deny (`/end-phase` asks), the second for the strict RED pattern
  (*Records*).
- `git status` + `git diff --stat`. If the working tree is clean and the slice has
  made no commit on the branch — nothing since `<base>`, defined below — report that
  there is no slice to close and stop. A slice that already committed everything is
  still a slice to close.
- Confirm you are NOT on the main branch. If you are, stop and say so — slices live on
  a phase or cleanup branch.
- **A slice `/next-slice` declared docs-only** (its §4 — ratified test approach `none`,
  no source edit beyond comments and layout and no test file planned) is confirmed here
  against **everything the slice will commit**: `git status --short` — not `git diff
  --stat`, which does not list an untracked file, so a newly created source file would
  pass unseen — plus the files of any commit this slice already made on the arc branch.
  No test file, tracked or untracked, and no production source file unless the cosmetic
  classifier answers exit 0 for it. For each source file, in your shell tool, write its
  content before the slice to a temp file outside the working tree, byte for byte
  (`git show <base>:<path> > <temp>` from a POSIX shell — PowerShell's `>` re-encodes
  it, so where the shell tool resolves no `sh` run the redirect through the `sh.exe`
  the close-out checker note in `spec/SDLC.md` records: `& '<that sh.exe>' -c 'git show
  <base>:<path> > <temp>'`; `<base>` is `HEAD` when the slice has made no commit, else
  the parent of its first commit), run `python .github/hooks/sdlc-cosmetic.py <temp>
  <path> --as <path>`,
  and quote the line it prints in the hand-back (step 10). A file absent at the base or
  absent now, any exit other than 0 (no python included), or no classifier installed
  voids the declaration — and so does any source file at all where `spec/SDLC.md` slice-loop
  step 4 does not yet carry the classifier clause: the project predates it, and its
  process file wins. If it is voided, it is not docs-only and every step runs as
  written. If it holds, step 3 is skipped and step 5 is written as its stated skip
  without being walked — `mutation: none — no new guards` — step 4's review runs as
  ever, and step 6 is written as its stated skip, `verify: skipped — docs-only slice`.

### 2. Run the gate

Run the gate exactly as recorded in `spec/SDLC.md` (*Records*) — the steps recorded
there, in order.

All steps must be green. If not, fix the failures first (TDD skill rules apply if tests
change), then re-run. Do not proceed on red.

Green means green **against the gate baseline recorded in `spec/SDLC.md`** (*Records*)
— zero for a clean adoption, the recorded counts for a project adopted with a red
baseline. Any increase is a regression and is fixed in this slice. Read the baseline;
never assume it is zero. And green here is green **in this session's shell** — where
local and CI disagree about a measurement, CI is authoritative and the disagreement is
itself a finding (`spec/SDLC.md` states the rule).

### 3. Declare the close-out licence

Where the TDD guards are installed, declare the close-out licence now, before step 4's
first edit: write one line naming the step and move it to
`.git/sdlc-tdd/close-out-license`, behind a counted green, exactly as a refactor licence
is declared — in a linked worktree `.git` is a file, and the directory is
`$(git rev-parse --git-dir)/sdlc-tdd/` instead (the guard's refusal names it too).
**One declaration covers steps 4 through 6.** Their writes are review fixes, mutations
and probes, all made after the gate has run. Use the close-out licence, not the refactor
one, because a test edit revokes the refactor one, and close-out's own mandated order
puts test edits between its production writes — step 4's review fixes tests, step 5's
mutation restores them, and a refactor licence declared here is revoked by the method it
was declared for. On a real arc that cost seven re-declarations in a single phase, three
of them inside one slice, across three consecutive retros (field, 2026-09-01). Every
test edit the close-out licence survives is counted in the guard log, so a licence left
open past step 6 is visible in review; it ends with the session either way, so a session
restarted mid-close-out re-declares it before its first production write in steps 4–6.
A docs-only slice (step 1) and a project without the guards skip this step.
Licence or not, record the state: `python .github/hooks/sdlc-state.py set
close-out --by end-slice` (it replaces a `paused` state — the close-out is the owner's
own command).

Until 0.38.0 this step was also the quality pass (`change-simplify`). That pass was
retired when its final clock failed: on two field arcs, reuse misses it had passed over
were first caught by step 4's review or by the whole-arc review. Duplication is now step
4's to find. The number stays so that every step reference in the kit and in adopted
projects holds.

### 4. Slice code review

Run the `diff-review` skill on the slice's diff: `git diff <base>` — the working tree
against the slice base step 1 defines, which covers uncommitted, staged and
already-committed slice work alike. Never `<main>...HEAD`: every slice of the arc
accumulates on one branch, so that range is the whole phase, `/end-phase`'s review.
It reviews along two axes that fail independently and are reported side by
side, never merged: **Spec** — does this implement the slice's exit criteria, and only
those — and **Standards** — does it follow the conventions recorded in `CLAUDE.md`
*Runtime Conventions*. The skill is installed at
`.claude/skills/diff-review/` and is available on both CLIs; it names no CLI-specific
agent or model.

The built-in `/code-review` (Claude Code only — like the fan-out below, it does not
exist on Copilot CLI) is the owner-typed, billed escalation — it is not this
step, and this command cannot launch it. On Claude Code a deeper specialist fan-out
(`pr-review-toolkit`) may be available; it is **optional**, and if it ran, say so in
the hand-back (step 10). The same rule binds any substitution: a review whose depth is
not stated is one nobody can weigh, and a good substitute review is exactly the kind
nobody thinks to question.

The reviewer reviews the **uncommitted working diff by design**, so a clean-tree rule
cannot protect it; the discipline binds to the agent instead: **the review is read-only
in the shared tree.** No `git checkout`, `git restore`, or `git stash`; fixes come back
as findings, never as edits. A reviewer that "helpfully" reverts or rewrites a file is
destroying the very diff it was asked to review — a real arc lost two uncommitted fixes
to exactly that.

One lens the diff-shaped review structurally lacks — apply it explicitly:

- **Consumers of changed behavior.** For every error/return path this slice changed
  (raises, handlers, status codes, return shapes), name each **consumer** of that path
  and state what it did with the *old* behavior. The defects that survive clean slice
  reviews live one layer away, in a consumer written against behavior that just
  changed — nothing in the diff itself looks wrong.

If the slice changed error propagation, added a catch or failure path or logging
around one, swept the codebase for a pattern or wrote a script or check whose output
will be trusted, touched an object that outlives a request or is reachable
from more than one, took in outside data or passed it to an interpreter, added or
changed a test double (a fake, stub, fixture, or harness method standing in for a real
dependency — the question that was asked untriggered here until 0.41.0), deleted,
skipped, or gutted a test `spec/PRODUCT_CONTRACT.md` names as a
pin (opening the contract to check that is the disposal-intent lens's sanctioned
exception to its read-at-phase-boundaries rule; a project without the file
predates it — say so rather than silently not firing), or added a test the slice
itself then deleted, skipped, or gutted (or ran
under armed TDD-ordering guards and a new test reaches into internals the mock
policy fences off), also apply the matching lens from
`.claude/commands/REVIEW_LENSES.md`; otherwise skip that file. **Each applied lens
reports by name with its verdict** — `<lens>: <finding, file and line | clean>` —
**the verdict and its anchor, nothing more**: the reasoning goes in the hand-back and a
deferred finding's goes in its backlog entry, and a `lenses:` line that carries either
is a paragraph the retro's sweep has to parse (two arcs' medians were 549 and 485
characters). A review that
applied none writes `no lens triggered`; an unnamed lens verdict cannot be credited
to the lens (the file's own preamble states the contract). **That verdict goes into
the slice commit body as the `lenses:` line (step 7), where the other per-slice
evidence lines already outlive the session.** The review hand-back is not retained,
and only a lens *finding* travels onward under its own name — so before this line
existed, a lens that ran and found nothing left no trace anywhere, and two field arcs
of lens evidence could not distinguish *ran and clean* from *never triggered*. A clock
that deletes a lens for having no catch needs the second number, not the first.

Triage findings — **verify each one against the source before it enters any pile.** A
finding is a claim about the code; severity is asserted by the reviewer, not measured,
and a false premise survives review at CRITICAL just as easily as at LOW. Findings that
did not survive verification are reported in the hand-back (step 10) alongside the ones
that did, never dropped silently.

- **Fix now:** correctness bugs, silent failures, trust-boundary violations, anything
  CRITICAL/HIGH.
- **Defer:** style/structure improvements, latent issues with no current trigger. Each
  deferred item gets a one-line entry with rationale (step 9), its stated cause marked
  **measured** (you reproduced or observed it) or **suspected** (you inferred it) — the
  reader of that entry needs to know what still needs checking, because a backlog entry
  is a hypothesis with a timestamp, not a finding.
- **Owner question:** anything that is a design decision, not a defect — HALT and ask,
  per the hand-back standard (`spec/SDLC.md`, *Owner halt points*): plain English, the
  decision numbered and marked, options with a recommendation.

One finding class overrides the buckets: a finding that contradicts a **ratified spec
decision** (`diff-review` names these as spec conflicts, CRITICAL) **or a convention
recorded in `CLAUDE.md`'s *Runtime Conventions*** — the owner's ruling at setup on how
the software logs and fails, which the Standards axis reads first. It is neither
fixed silently under Fix-now nor deferred — it takes halt 3 (`spec/SDLC.md`): fix the
code now, or amend the decision or convention it contradicts, and which one yields is
the owner's call, not the review's. A convention violation filed as a style deferral
is how one arc reached acceptance with the logging the owner had specified absent.

If fixes were applied, re-run the gate.

The review step is done when every finding is dispatched — fixed, deferred with its
marker, discarded with its reason, or raised to the owner — and the hand-back names
the discards. A finding still sitting in none of those states is the step not finished,
however far the conversation has moved on.

### 5. Mutation check — a new guard must be seen to fail

For every **new guard, branch, or error path** this slice added (review fixes
included): delete or invert it once, run the suite, and watch it fail on exactly the
test that claims to pin it — then restore and confirm green **with a bare test run**,
not the gate: where the TDD guards are installed a run counts only as a single bare
test command, which a gate run — compound, or behind a wrapper script — usually is not,
so a green confirmed through the gate can leave the stop guard with none (one arc's
stop blocked twice that way). Use the
mutation-testing skill (`mutation-testing`, installed at
`.claude/skills/mutation-testing/`) for anything beyond a quick
delete-and-run. A check is only trustworthy once it has been made to disagree; a guard
whose deletion leaves the suite green is untested code wearing a test's name, and this
practice caught exactly that on a real project — twice — in guards whose tests could
not have failed. The runs happen in this session's shell — the same scope, and the
same local-vs-CI caveat, as the gate (step 2). The step is done when every new guard
has been seen to fail on exactly its own test; a guard not yet seen to fail is not yet
closed. The one-line outcome goes into the slice commit body (step 7) —
`mutation: <N guards, each seen to fail | none — no new guards>`.

**A characterization slice has no new guard, and is not exempt — its trigger reads the
other way round.** When this slice's tests pin behavior that already existed — a
characterization pass, a coverage backfill, a regression net thrown around code nobody
wrote this week — what is new is the **tests**, so mutate the production code each one
claims to pin and watch that test fail. Read the trigger this way whenever the slice
added tests but no guard: nothing else in the close-out carries any signal about such
a slice, and the exemption runs exactly opposite to the risk — on a real arc the
highest-stakes slice of the phase, 129 tests pinning the module that guards a
non-regenerable database, recorded the evidence a README edit would have recorded.
Where the count is large, **sample instead of exhausting**: take the tests pinning the
behaviors whose silent loss would cost most, and say in the record how many were
checked out of how many (`mutation: 6 of 129 characterization pins, each seen to
fail`) — a stated sample is evidence; an unstated one is the same blank the exemption
left.

**A slice whose deliverable is a sweep, a ratchet, or a check is the third case, and
`mutation: none` is wrong for it.** When the slice ships no guard and adds no test but
its exit criterion *is* a check — "no entry cites a line number", "no module exceeds N
statements", "every declared floor agrees" — then that check is the artifact this step
exists to distrust, and it owes a made-to-disagree run of **itself**. Feed it a planted
violation in a scratch copy and watch it fire on exactly that, then confirm it is clean
on the real tree. This is not pedantry: on a real arc such a sweep needed **five passes
to enumerate its own population** (13 → 15 → 16 → 17 → 18) and one of its patterns
reported a **false clean**, and the slice only caught it by injecting an anchor —
*despite* this step's zero-form rather than because of it (field, 2026-09-01). Record it
in the same shape: `mutation: 1 check seen to fail — <the check>, fed <the planted
violation>, fired on exactly that`.

**One collision to know about before you write the mutation, because it will block you
otherwise.** A counting or sweeping check can only be made to disagree by making the
counted thing **bigger** — you must *add* statements, not delete a guard — and a
throwaway local added inside a function is exactly what a linter's unused-variable rule
exists to flag (`F841` in ruff, `no-unused-vars` in ESLint, and their equivalents).
**Where this project runs an edit-time gate hook** — check `spec/SDLC.md` (*Records*) for
whether one is installed — that hook lints the file just edited and rejects the write
**before the test suite ever runs**, which reads as the mutation being wrong when it is
the only mutation available. On a real arc this cost two blocked attempts in one
slice, 53 findings on the first (field, 2026-09-01). **Write the mutation at module
level**, where an unused-variable rule does not apply, or use a form the project's linter
already tolerates. The two controls have no knowledge of each other by design — the lint
hook has no notion of a mutation in progress — so the workaround is stated here rather
than left to be rediscovered by being blocked. Note that this project may well have
enabled those rules **on the kit's own recommendation** — they are the mechanical half
of the *unconsumed artifact* lens. Both rules are right; they simply had no knowledge of
each other until an arc ran into it, so do not read the block as a sign the linter
config is wrong.

**The close-out licence declared at step 3 covers this step — and this is the step that
most needs it.** If none is in force here, re-declare it as step 3 says before the first
mutation.
Do not fall back to the refactor licence: this step's own prescribed *restore* touches
test files between its production writes, so a refactor licence declared here is revoked
by the method it was declared for — which is what cost one arc three re-declarations
inside a single slice.

**Restore by undoing the edit, not by restoring the file.** This step runs *before*
step 7 commits, so the slice's own implementation is sitting uncommitted in the
working tree underneath the mutation — which makes the obvious mechanism the
destructive one. `git checkout -- <path>` restores the path to **HEAD**, not to its
pre-mutation state: on a file whose slice work is not yet committed it reverts the
mutation *and the slice*, and one arc lost a slice's uncommitted implementation
exactly that way, recoverable only because the code was still in the session's
context. `git stash` parks the slice for the same reason. So:

- **Undo the mutation the way you made it — a targeted edit of the same hunk,
  inverted.** The mutating edit changed specific characters; change exactly those
  back. This is the default, and it is safe whether or not anything is committed.
- **A VCS restore is available only when the path carries no uncommitted work
  behind it** — and that is a thing to *check*, with `git status --short <path>`
  before mutating, not to assume. Clean before the mutation means
  `git checkout -- <path>` is a true inverse; dirty means it is not.
- **A scripted runner is the one sanctioned whole-file restore, and only in this
  form.** A pass of a dozen or more mutations is run by a script, and a script
  cannot make a targeted edit. It may: read the file as **bytes**; apply each
  mutation as an exact bytes replacement whose anchor it asserts occurs exactly
  once; run the one pinning test; write the original bytes back in a `finally`; and
  assert the file's sha256 equals the pre-mutation hash before the next mutation.
  No text decode means nothing is normalized, and the hash proves it. Keep the
  script outside the repository (a session scratch directory), so writing it is no
  production write. It writes production source through the shell, so it is the one
  carve-out in `CLAUDE.md`'s edit-tools rule, run under the close-out licence above.
  **The `git diff` check below stays mandatory after the run:** a `finally` and the
  hash assert do not run when the process is killed — a timeout, a reaped background
  job — and a killed runner leaves its mutation in the tree.
- **Never restore by writing the file's text back through a whole-file
  read-then-write.** One arc corrupted its working tree four times doing exactly
  that, because a read-modify-write normalizes whatever it round-trips (line
  endings, the trailing newline, an encoding a BOM implied) and a restore that
  should have been a no-op silently rewrote every line of the file. A targeted hunk
  edit is not a whole-file rewrite and normalizes nothing.

Either way, confirm the file is back — `git diff -- <path>` empty of the mutation —
before re-running the suite. A mutation left in the tree is the worst outcome
available here, and it is what a failed restore looks like.

**Two more rules that only bite when the loop is hand-rolled or scripted, which is how
it is actually run:** mutate **one thing at a time and revert between** — stacked
mutations make a red suite unattributable, and the second mutation's evidence is
worthless; a scripted runner restores and hash-checks after each mutation, never once
at the end. And where a file offers more targets than are worth exhausting, take **a
sample of three to eight** rather than every branch, and say in the record how many of
how many — a runner's list is a sample like any other, and is recorded the same way.
All of this is stated here rather than left to the skill: `mutation-testing` carries the
same rules at more length and is worth reading when a mutation pass gets difficult, but
two arcs of ledger measured **zero** activations against roughly a hundred mutations
actually run, and a rule that arrives only when a skill happens to be dispatched is a
rule that arrives never.

### 6. Slice verification — optional, and never silent

Run the `change-verify` skill on a nontrivial slice: exercise the changed behavior
through the path its real caller takes — the CLI's argv, the HTTP route, the queue
message — not the test harness. The gate (step 2) is evidence about the suite; this is
the only slice-level evidence about the **behavior**, and without it the first time
anything runs the change outside the harness is phase end — a real adoption's ingestion
break survived its slice's close-out exactly that way and surfaced at phase end, four
fix commits later. The skill is installed at
`.claude/skills/change-verify/` and is available on both CLIs; its own report contract
applies (a transcript block per run — a pass not observed is not a pass).

**Say which route ran.** The `verify:` line opens `ran (change-verify) —` when the skill
was dispatched and `ran (inline) —` when the session exercised the behavior itself under
the same report contract. Both count; an unmarked `ran` reads as inline. The skill
ledger records dispatches only, so without the word a retro cannot tell an inline
verification from one that never happened — one arc's ledger showed 3 runs against 16
`verify:` lines.

**Skipping is legitimate; skipping silently is not.** On a
small or mechanical slice — config, a change the gate fully pins — state the skip and
its reason in the hand-back (step 10).

**A docs-only slice (step 1) states the skip:** `verify: skipped — docs-only slice`.
From 0.32.0 to 0.40.1 it ran a narrower docs form instead — every added command run,
every added path opened. Seven runs on two adopters found nothing broken, and the form
was retired on its clock in 0.41.0. Either way the one-line
outcome goes into the slice commit body (step 7), so the record outlives the session:

```
verify: ran (change-verify | inline) — <verdict per behavior, naming the shell it ran in>;
        not exercised: <what could not be reached, and why | nothing>
or
verify: skipped — <reason>
```

**The `not exercised:` half is required, and `nothing` is a real answer that must be
written out.** The skill's contract has three verdicts — observed working, observed
broken, and *not exercised, and why* — and says the third *"is a first-class result and
must never be folded into the first."* Only the first two survived into the record on a
real arc: four slices recorded `verify: ran` with credible detail, **all four naming the
shell this line asked for and none containing a single "not exercised"**, including one
whose unreachable path had been deferred behind a seam by a ratified decision in that
same arc (field, 2026-09-01). The ledger showed the skill was not dispatched in any of
those five sessions — so a run that skipped the skill could still produce a
contract-satisfying line from memory of this command alone. It no longer can: a run that
reached everything has to say `nothing`, and a run that did not has to name what it
missed. The
shell matters because this step runs in the **agent's** shell: a pass here does not
stand in for halt 4's owner acceptance, which is the same exercise in the owner's —
and a documented run command once died at import for the owner while passing cleanly
for every agent.

If it observed a break, fixes go through the loop the review's fixes do: apply, re-run
the gate, and any new guard joins step 5's mutation obligation.

Where this step writes a harness or a probe into the repository, it is production source
to the guards and is covered by the close-out licence step 3 declares — which is what the
one declaration spanning steps 4 through 6 is scoped for.

### 7. Commit the slice

Write the multi-line message in the shell tool's own literal form — a heredoc on a
POSIX shell tool (Claude Code's Bash), a single-quoted here-string on a PowerShell
one (Copilot's measured shell tool) — never a form the executing shell does not parse.
Subject line in the project's own convention where one is recorded; the shape below
is the kit's default (`spec/SDLC.md` states the rule):

```
git add <files>   # add the slice's files explicitly; never git add -A blindly
git commit -m "$(cat <<'EOF'
<type>(<area>): <slice summary>

<what and why, briefly>

RED: <test command> — <the failing line> — exit <code>   (one per behavior batch)
lenses: <lens: finding | lens: clean, …  | no lens triggered>
mutation: <N guards, each seen to fail | none — no new guards>
verify: <ran (change-verify | inline) — verdict per behavior, naming the shell; not exercised: <what, why |
        nothing> | skipped — reason>
EOF
)"
```

The `RED:` lines are the slice's observed-red record, copied from the running record
`/next-slice` §4 keeps as each red is observed — the exact test command, the failing
test's line, the exit code. A behavior whose red was not observed is written
`RED: not observed — <reason>`, never omitted — and a slice with no behavior batches
at all (docs, config) writes the zero-form `RED: none — no behavior batches this
slice`, so the record line exists either way. The commit body is where this record
lives durably: `/sdlc-retro`'s step-evidence sweep reads it off `git log`, and an
observed red cannot be reconstructed at close-out — the commit only carries what the
loop already wrote down.

### 8. Verify the record — structural, and quoted

Run the close-out checker on the commit just made — in **the agent's shell tool**,
the same scope as the gate — with the invocation recorded in `spec/SDLC.md`
(*Records*), taking the close-out checker note's line **for the CLI running this
session** — the note's line is the record, never a guessed form, however common
(`sh .github/hooks/sdlc-close-out.sh check` is typical but measured wrong on some
shells) — and quote its output in full in the
hand-back — a pass not observed is not a pass. If `spec/SDLC.md` carries **no**
such note, this project's process file predates the checker (`/sdlc-update`'s
transition note names exactly this window): say so in the hand-back and have the
note resolved per that procedure — never guess an invocation, because on a shell
without `sh` the guess dies as a shell error, not as the checker's own CANNOT
CHECK.

The checker verifies **structural presence only**: every evidence line of step 7's
record present, or carrying its stated-skip form — one line per key for
`lenses:`/`mutation:`/`verify:` (a duplicate fails: nobody knows which
line is the record), each key at the start of its line — with silent absence failing
loudly. It never verifies truth — its own output says so — and COMPLETE is not
evidence the work behind a line happened; the steps that produced the lines remain
the record of that.

**COMPLETE therefore does not mean the sub-key is there.** The checker asserts
presence of the four keys and nothing inside them, so a `verify: ran` line missing
`not exercised:` passes it. Read that line yourself before accepting COMPLETE — it is
the half a real arc lost while every key was present and the record read as complete
(field, 2026-09-01), which is precisely the class a structural check cannot see. A
`quality:` line from before 0.38.0 is ignored by the checker.

- **INCOMPLETE** — `git commit --amend` the slice commit with the real outcome, or
  with the stated-skip form if the step was skipped. Never with invented evidence:
  a fabricated line is worse than a missing one, because the checker will believe it.
  Re-run until COMPLETE.
- **CANNOT CHECK** — fix what it names and re-run. Never proceed past it silently;
  the checker fails closed on purpose, the opposite of the hook rule, because a
  command step's failure is seen and quoted rather than silently swallowed.

### 9. Record in PROJECT_INDEX and the backlog

Update `spec/PROJECT_INDEX.md`, and append to `spec/BACKLOG.md` — **search the backlog,
never load it**: this step needs the highest number and whether a given item already
has an entry, and both are searches. (A project whose backlog is still a section of
the index predates 0.43.0: say so, write there, and expect `backlog: n/a` below.)
- Mark the slice done in the current phase's status/START HERE section. **Status only —
  one line, and it replaces the previous slice's line.** There is one current status
  line, not a stack with the older ones marked "previous": the line it replaces is
  already in the last docs commit, and nothing reads it again. **Before replacing it,
  read what it says is owed.** Anything owed that no backlog entry and no phase-spec
  line carries becomes a backlog entry in this commit, by the append rule below — a
  status line is not a home for work, and one adoption found four owed items in its
  stacked lines that existed nowhere else. The close-out records that the slice is done and what is next; the detail
  goes where it will live anyway — the phase spec — and the commit message is already
  the better record. A real adoption wrote 83–163 lines of per-slice detail into the
  index five times and paid an archiving step once per arc to move it back out; the
  phase-close archival bullet stays as the safety net, not the plan. **The rule now
  carries a number: 25 lines added by this close-out's docs commit, to the index and
  `spec/BACKLOG.md` together**,
  counting the status line plus whatever backlog, gotcha, and friction entries the
  slice genuinely produced. It is a budget, not a limit — see the observer below. The
  number stated here is a copy: the enforcing home is the `BUDGET` constant in
  `.github/hooks/sdlc-close-out.sh`, and that file is kit-owned and copied verbatim,
  so the two can only diverge across kit releases and never per project — the
  observer's own output quotes the budget it actually used, which is the value to
  believe.
- Append deferred review findings to `spec/BACKLOG.md`, each **starting on a line with
  its number, a full stop and a space** (`37. `, no bullet before it — the file's
  header states the shape, and where a closing marker goes), then the rationale,
  provenance (e.g. "(slice review, <date>)"), and the cause marker from step 4's
  triage (**measured** / **suspected**). **The number is the next integer above
  the highest in the backlog and `spec/PROJECT_INDEX_HISTORY.md` together, read at the
  moment of the append** — not
  carried from earlier in the session, and not guessed from the entry count, which
  drifts the moment anything retires. Search each file for its highest
  entry number, do not load either: when the highest-numbered entry is closed and retires,
  the backlog's own maximum drops, and the next append would mint a number an older
  reference already means. Every step downstream addresses entries by
  number and none of them can detect a collision: one arc minted two pairs of
  duplicates on a single day, two slice reviews writing into different regions of the
  same unordered list, and the document that scoped the next phase then named one of
  the numbers — resolving by content to one entry and by number to two, the other a
  legitimately open finding a scoping pass could have discarded on sight.
  **The uniqueness check is the `backlog:` line `docs-check` prints below** — it
  reads the committed file, so it runs after the docs commit, and `no id used twice`
  is the pass. The read-the-maximum rule is prose, and prose minted
  two entries under one number on adjacent days: every reference to that number was
  ambiguous for thirteen slices, until the phase close renumbered one. A collision
  found here is fixed here, the same way — renumber the later-provenance entry to the
  next integer above the maximum (the append rule's, over both files), the old number
  kept in its own text as `(was N)` — the shape `spec/BACKLOG.md`'s header gives; a
  line left at the old number is an entry, and the collision would stand.
- If this slice added a tool, runtime, or service the gate now requires, record it
  (*Records* → *The gate* in `spec/SDLC.md`; Environment gotchas in PROJECT_INDEX) and
  add it to CI in the same commit — a gate dependency discovered by a contributor's red
  run is a documentation bug.
- **Escalate a recurring gotcha instead of re-describing it.** Before appending to
  Environment gotchas, read what is already there: if this slice is the **third
  consecutive** one to record the same hazard, it stops being a note and becomes a
  check — a gate step, a hook, or a test — or the owner ratifies it as unpreventable and
  the entry says so, with the recurrence count. Those are the hazard's only two closed
  states; a sharper note is neither — **and neither is having been absorbed by a
  retro.** A retro that reads the hazard, files it upstream, and even takes an owner
  ruling on it has recorded that the finding was *transmitted*; the hazard is closed
  when something changed, not when someone was told. Count the recurrences past
  absorption, and where a hazard has been absorbed with nothing built, say so in the
  entry with the date it was absorbed — one adoption's guard-ergonomics hazard reached
  **eleven** recorded recurrences with two retros and two owner rulings inside that
  span, because each absorption reset the count to zero. Prose in a status document is
  not a control: a real adoption recorded an editor silently rewriting line endings four
  times, each note sharper than the last, each one followed, and the hazard recurred
  every time. And when the check becomes a control: **a control that hands the operator a
  remediation command must scope that command to the population the control actually
  flags.** An operator acts on the failure message under time pressure — an unscoped
  fix-everything one-liner from a line-endings check, applied over the whole tracked
  tree, corrupted two PNGs whose magic bytes legitimately contain CR LF. The *verify
  the denominator* lens applies to the control's own output.
- **Kit friction gets written now or never.** Was anything in this slice friction with
  the *process* rather than with the code — a rule fought, worked around, or silent
  where a decision was needed? If so, one line to the Kit friction log in
  PROJECT_INDEX, now, in the log's prescribed shape —
  `- <YYYY-MM-DD> — <the friction, one sentence> — open` — the same shape the retro
  later flips to `absorbed by retro <date> — <disposition>`; an entry without the
  status word is one
  the sweep has to guess about. Slice close is the last moment the evidence is still
  accurate; the retro reads this log and cannot reconstruct what was never recorded —
  one adoption's retros produced 23 findings across three arcs while the log gained
  zero entries, because no step ever prompted the writing. **A stated skip counts
  too:** a step this file or `/next-slice` prescribes, skipped for the same reason in
  this slice and the two before it, is friction whatever each slice's own verdict was.
  Write one line naming the step, the reason, and the three slices — **once**. Where
  the log already holds an open line for this step and this reason from this arc, write
  nothing more: say in the hand-back that the skip stands, recorded <date>, and name
  the owner action it waits on if there is one. A line repeated at every close records
  nothing new and buries the entries that do — one adoption wrote the same line at
  fifteen closes of one arc, each with that slice's real friction behind it. A changed
  reason is a new line. Count from the
  arc's own records (`git log <base>..HEAD`; the earlier slices' commit bodies). One
  adoption skipped one step at all eleven slice closes, each with a stated cost
  reason, and never wrote a line, because a stated skip does not read as friction from
  inside one slice. **The same count covers `not exercised:`**: one dependency named
  there in this slice's `verify:` line and the two before it is one friction line,
  written once, naming the dependency and the slices — three slices that could not
  reach the real thing is a harness gap, whatever each slice's own verdict was.
- Note the next slice up, so `/next-slice` in a fresh session can orient without help.

Commit the docs change separately (`docs: PROJECT_INDEX — <slice> done; next up <next>`).

Then run the close-out checker's **`docs-check`** mode on that commit — in **the
agent's shell tool**, the same scope as step 8 and the gate, using the invocation
recorded in `spec/SDLC.md` (*Records*) with `docs-check` where step 8's line says
`check`. **Quote a line in full only when its verdict is not `OK` or `within`**;
otherwise the hand-back states the three verdict words (`docs budget: OK · loaded size:
within · backlog: OK`) and nothing more — one adoption quoted all three lines at 84
closes running, and none ever read anything else. The first counts the lines the
commit added to `spec/PROJECT_INDEX.md` and `spec/BACKLOG.md` together and reports them
against the budget. The
second, `loaded size:`, reports the bytes every session pays for at that commit: the
index (with what this commit added or removed), the instruction files together
(`CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md` — whichever exist, since
one CLI combines them), and `spec/SDLC.md`'s *Records* section, each against a constant
in the script. Lines alone were the wrong unit: one adoption's log read OK 336 times in
339 while its index went from 165 KB to 460 KB, because one "line" there ran to 6,881
characters. `ABOVE` names what is past its budget and is answered the same way `OVER`
is — in the hand-back, by saying what grew; the exit paths are `/end-phase`'s (the
replaced status text and superseded records move to the history file). The third,
`backlog:`, reads `spec/BACKLOG.md` at that commit: how many entries are open, the
highest number over the backlog and the history file, and any number used twice.
**`DUPLICATE` is fixed here, before the push**: renumber the later-provenance entry to
the next integer above the highest id it reports, keep the old number in its text as
`(was N)` (never a line of its own), amend the docs commit and re-run. **`UNNUMBERED`** means an entry was written as a
bullet, which the line cannot count: give it its number the same way. **`MISPLACED`**
means a closing marker sits on a continuation line, where it is not read: move it to
the end of that entry's numbered line. `n/a` is a
project whose backlog is still in its index. An install
older than 0.42.0 prints the first line only, and one older than 0.43.0 the first two.
It is **log-only**: it
never fails this step, never blocks, and exits 0 even on its own errors, because the
payload it watches legitimately varies and a number cannot tell a genuine six-entry
close from a write-up. `OVER` is a question for the hand-back — which shape was it? —
and "more entries than usual, here is why" is a complete answer to it. What it exists
to catch is the other shape, and the reason it exists at all is that the prose rule
above said *one line* the whole time one adoption wrote 404 index lines across seven
close-outs: a rule with no observer is a wish. A project whose `spec/SDLC.md` predates
the mode (`/sdlc-update`'s transition note names the window) has no line to run — say
so in the hand-back rather than guessing an invocation.

### 10. Hand back

Push the branch first (`git push`) — the slice commit and its docs commit together, so
the work is not stranded locally. Never a PR here; that is `/end-phase` (Notes). Then
return the state to between-slices: `python .github/hooks/sdlc-state.py set phase --by
end-slice`.

**Then read CI for the head just pushed**, where the project's CI line (`spec/SDLC.md`
*Records*) says CI runs on the arc branch or on a draft PR for it; where it runs only
on the main branch, say so in one line and skip the read. Step 2's green is green in
this session's shell, and nothing between here and `/end-phase` otherwise looks at the
platform CI runs on — one arc closed three slices green locally with CI red. On GitHub
Actions (another provider: its own equivalent, named in the hand-back):

```
gh run list --commit <the pushed head's full sha> --limit 1 --json databaseId,status,conclusion
gh run watch <databaseId> --exit-status     # only when status is not yet completed
```

Filter by `--commit` alone: adding `--branch` to it returned nothing for a green head
three times on one adoption. State exactly one of three outcomes in the hand-back:

- **`CI: green`** — the run for this head completed with success.
- **`CI: red — <the failing job>`** — the slice stays closed, and the failure is **the
  next slice's first work**. Say so in the summary, not the detail; nothing is
  rewritten here, because `/next-slice` reads CI itself at orient and takes a red run
  before the slice's own work.
- **`CI not observed — <no run for this head | run still in progress>`** — never
  rendered as green, and never as the slice being incomplete either. `/next-slice`
  reads it again at orient.

Report per the hand-back standard (`spec/SDLC.md`, *Owner halt points*). Open with a
plain-English executive summary in bullets: what the slice now does, gate green (test
count), and what is next — with any decision the owner still owes **numbered and
explicitly marked** (usually there is none; an open design question is the exception).
Then the detail, after the summary and never mixed into it: review outcome (N fixed / N
deferred / N discarded as unverified, naming those), mutation-check outcome (N guards
checked, each seen to fail), **RED evidence per behavior batch** (the command, the failing
line, the exit code — with `not observed` stated, never omitted), **verification outcome**
(the verdicts, or skipped with the reason), **the record check's quoted output** (step 8 —
COMPLETE, or how an INCOMPLETE was remediated), **the docs budget lines** (step 9 — the
three verdict words, a line quoted in full only when it is not `OK` or `within`,
an `OVER` or `ABOVE` answered rather than merely reported, and a `DUPLICATE`,
`UNNUMBERED` or `MISPLACED` fixed), **`unguarded while paused: N`**
(step 1's count, with each pause's logged reason when it is not `0`), **`guard
violations: N`** (step 1 — the files named when it is not `0`, and the mode the guard
is in), **`collection-error reds: N`** (step 1 — or `n/a`; when it is above `0`, one
sentence saying the strict RED pattern exists and where the choice is recorded),
**the CI outcome** (this step's read, one of its three forms), **the final architecture
footprint** (below, where the project has one), any tool substituted for one this file
names, and commit hashes. End with: **safe to `/clear`**.

**Regenerate the architecture impact view before handing back**, where the project
carries one — after the record check and the docs commit, so it describes the slice as
it actually landed rather than as it looked at the preview:

```
python .github/hooks/sdlc-impact.py slice        # quote the block it prints
python .github/hooks/sdlc-impact.py clear-base   # the slice's base is spent
```

Quote the block, then say **whether the footprint changed from the preview**
`/next-slice` handed back — a close-out review that added a file the owner never saw in
the preview is exactly the case worth naming, and it is invisible unless someone
compares the two. Clearing the base in the same pass is what keeps the next slice from
computing against a spent one. None of this gates the step: it is a comprehension aid,
not verification (`spec/SDLC.md`, *Architecture impact view*), its summary never enters
the commit body's evidence keys, and an `UNAVAILABLE` is one stated line. A project
whose `spec/SDLC.md` has no such section predates the adapter — say so rather than
guessing an invocation.

**No graph refresh runs here.** From 0.33.0 to 0.40.1 this step ended with an
incremental refresh. It never produced its reading on any adopter — one ran twenty-one
arcs without it running once — and it was retired on its clock in 0.41.0. Between
phase ends the graph is the owner's to refresh; `/end-phase` step 7 checks its
coverage. A `slice-end incremental` half still on the `Graph refresh:` line in
`spec/SDLC.md` is inert.

## Notes

- Never mark the slice done if the gate is red or the review left unfixed CRITICAL items.
- Do not start the next slice in this session — fresh context per slice is the rule.
- Push the branch (`git push`) so work is not stranded locally, but never open a PR here —
  that is `/end-phase`. A **draft** PR opened only so CI runs on the arc is not one
  (`spec/SDLC.md` *Shape*); `/end-phase` marks it ready. The rule behind the
  prohibition: **slices accumulate on one arc branch until `/end-phase`**, in BUILD
  and STABILIZATION alike, so the whole-arc review
  sees everything the arc changed. Follow-on work arising from this slice's own review
  belongs on this same branch, not on a fresh one.
