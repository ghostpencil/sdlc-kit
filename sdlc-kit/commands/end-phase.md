# End Phase

Close out the phase: gate → owner acceptance review → PR → whole-arc review → merge
approval → bookkeeping. Halts twice by schedule — acceptance review and merge
approval — plus any owner-facing design question the work or the review surfaces,
which halts like everywhere else. Process reference: `spec/SDLC.md`.

## How to use

`/end-phase` — after the last slice of the phase has been through `/end-slice`.

This command is review-heavy; check the model policy recorded in `spec/SDLC.md`
(*Records*; `/model` to switch — on a CLI where routing is operator-performed, the
policy names the moment to set it).

## Workflow

### 1. Preconditions

- Read `spec/PROJECT_INDEX.md`; confirm every slice of the phase is marked done. If not,
  say which is open and stop — finish it via `/next-slice` + `/end-slice` first.
- On the phase branch, working tree clean, branch pushed.
- Record that the phase is closing: `python .github/hooks/sdlc-state.py set phase-end
  --by end-phase` (`spec/SDLC.md` *Shape*; a project without that helper predates it —
  skip this and step 7's `off`, and say so). A `paused` state is named in one line and
  replaced.

### 2. Run the gate

Run the gate exactly as recorded in `spec/SDLC.md` (*Records*) — the steps recorded
there, in order.

Green means green **against the gate baseline recorded in `spec/SDLC.md`** (*Records*)
— zero for a clean adoption, the recorded counts for a project adopted with a red
baseline. Any increase is a regression. Read the baseline; never assume it is zero.
Green here is green **in this session's shell**; where local and CI disagree about a
measurement, CI is authoritative and the disagreement is itself a finding
(`spec/SDLC.md` states the rule) — step 6's merge halt reads CI's own checks.

Also run whatever phase-level verification the phase spec calls for: the
`change-verify` skill on the arc, plus any smoke test, end-to-end run, or manual script
the spec names. Fix and re-run until green.

**A verification script's license depends on where it lives, and the default is
outside.** A throwaway driver written under a session temp directory is not a
production write at all — where the TDD guards are installed they see only files
inside the repository — so it needs no refactor license and nothing about it is owed
here. Committing one under the
repo makes it production source like any other file, and it takes the ordinary
red-green path: a test first, then the script. Neither case is a special exemption,
and reaching for one is the signal that the script wanted to be outside the repo.

`change-verify` is installed at `.claude/skills/change-verify/` and
is available on both CLIs. It exercises the arc through the path a real caller takes
rather than through the harness, which is the gap the gate cannot cover — a suite
reaches the code through the test process, and the failures that survive a green suite
live in startup, wiring, and configuration. Its discipline is that **a pass not
observed is not a pass**: anything it could not exercise is reported as unverified, not
assumed. Same caveat as its slice-level twin: this runs in the agent's shell and does
not stand in for halt 4, the one step in this loop that runs in the owner's.

**Then draw the arc's architecture footprint**, where the project carries an
Understand Anything graph: run `python .github/hooks/sdlc-impact.py phase <main>` —
with the main branch **the project's own records name** (`spec/SDLC.md`, *Shape*),
never a guessed `main` — and quote the block it prints into the acceptance hand-back
beside the verification result. Quote it rather than paraphrase it; the point is that
the selection is mechanical. It is a comprehension aid and not verification
(`spec/SDLC.md`, *Architecture impact view*): it gates nothing, adds no halt, and an
`UNAVAILABLE` is one stated line rather than a blocked step. A project whose
`spec/SDLC.md` has no such section predates the adapter — say so instead of guessing an
invocation.

**If the block reports `graph-freshness: may be stale`, say so in the hand-back** — the
picture the owner is about to accept against was drawn from a tree older than this arc.
A stale line means the graph was built before this arc branched and has not been
rebuilt since, or was built on a sibling branch, or the main branch has moved since the
arc branched (a hotfix merged in) — say which. Do not refresh here: the owner is mid-review
(`spec/SDLC.md`, *Architecture impact view*). The phase-end check reports coverage and
rebuilds nothing, so a stale graph is an owner decision at every point in this
command: name `/understand` as the remedy rather than running it. A line saying the
metadata and the graph file record different commits is the same finding, named the
same way.

This is what step 3 draws on. An arc that reaches the acceptance halt with nothing
observed puts the owner in front of a system no one has run, and the halt passes
vacuously.

### 3. Owner acceptance review — HALT

**First, check what this arc has actually run.** If no slice's exit criteria required
running the application — every slice behavior-neutral by construction, e.g. new code
behind a default-off flag — then the composed system has never run outside the test
suite, and this halt would pass vacuously: a flag-gated arc has no visible behavior by
design, so the process is at its most confident exactly where it has observed least.
In that case, **run the composed system locally against real data before the PR
opens**, and put what it shows in front of the owner with the acceptance pass. On the
arc that bought this rule, the local pass found the arc's worst defect three commits
before the PR — 474 hermetic tests green throughout, the defect in the composition,
invisible to every unit.

**An arc whose output reaches production state — a deploy tool, a migration, a sync, a
job that writes where real data lives — takes this run whether or not a slice ran the
application, and a dry run is not it.** On one arc the dry run passed and the first
real run found four defects that 1,790 green tests, mutation testing and six slice
reviews had missed, each in what the tests' stand-ins assumed about the real system.
**Before any such run, answer what it writes and where** (`/plan-phase`'s consequence
sweep asks it of every acceptance step): a run against real data is also a write to
it, and a rehearsal pointed at a copy is safe only if the copy covers every store the
command touches.

Tell the owner the phase is gate-green and ready for their acceptance pass, per the
hand-back standard (`spec/SDLC.md`, *Owner halt points*): a plain-English executive
summary in bullets — what the phase delivers, what to exercise, the exact command to
run — with the checklist as detail below it. List what to
look at: the phase's user-visible behaviors from the spec's acceptance checklist, plus
any live-data notes from PROJECT_INDEX, **plus what the arc's own slices said they
never ran**:

```
git log <main>..HEAD --format='%h %s%n%b' | grep -E '^[0-9a-f]{7,} |not exercised:'
```

Every `not exercised:` clause other than `nothing`, grouped by the dependency it names
and listed under the checklist as `never run against the real <X>: slices A, B, C`. A
clause is a slice telling this halt where to look, and until this search nothing
carried it here: on one arc seventeen slices deferred the same real dependency to
acceptance, three named the very fact that then broke, and the list the owner was
handed mentioned none of it. An arc with no such clause says `not exercised: nothing,
at every slice` — a search that found nothing is stated, not skipped.

The owner exercises the product themselves (run command in CLAUDE.md) — do not perform
this review on the owner's behalf. **If the owner explicitly asks you to run an item
for them, run it and record it as what it was**: `met — agent-run at owner's request
(<date>)`, naming the shell the run used and saying the owner's shell was not
exercised. Never a plain `met`, and never offered — the delegation is the owner's to
make, and the record is what lets a later reader tell a delegated acceptance from a
performed one. **The run's
log output is part of the acceptance surface**: point the owner at it (or read the
composed run's log yourself, when this step ran one) and check it against the logging
conventions recorded in `CLAUDE.md` — a run that starts, finishes, or fails without
the log saying so is a finding. Absence never appears in a diff, so no review before
this halt can catch a promised log line that was never written.

**Give the owner one short command to type, and have it write its own transcript.**
Not a multi-line paste and not a result relayed from memory: a single line that sends
its output to a file under the repo's ignored scratch or a temp path, which you then
read — checking first that it ran under the interpreter you expected (the transcript's
first lines, or a version line the command prints). Name the shell the command is
written for. On Windows, `bash` typed into PowerShell opens WSL, a third environment
that is neither the owner's shell nor yours; write the command for the shell the owner
is actually in.

If that command fails in the owner's shell, treat it as a defect in the instructions,
not as the owner's problem: the shell an agent runs commands in and the shell the owner
types into are different environments (different `PATH`, different interpreter, a
profile the agent never loads), and only the owner's is authoritative for anything the
owner executes. Fix the command in **both its homes** — `CLAUDE.md` (*Commands*) and
`spec/SDLC.md` (halt 4) — and record the resolved interpreter or
toolchain path in PROJECT_INDEX's Environment gotchas — in the slice and phase loop this
step is the only one that exercises that environment, so what it finds has been wrong
since setup (which has its own owner-shell asks, for the same reason).

If the checklist includes failure paths, prefer breaking the connection over corrupting
the data: stopping the server (or the backing service) leaves the product up while its
writes go nowhere — the failure paths exercised are identical, and authoritative data is
never at risk.

**Record a per-item verdict as the owner goes** — in the spec's acceptance checklist
itself, item by item, covering the phase's own items and any *Preserved Behaviors*
entries the spec carries: **met**, **deferred** (becomes a backlog entry, and the
behavior does not enter the product contract), or **dropped** (the ratifying decision
is amended in the spec — an owner ruling, halt-3 shaped, taken here). An unmet item
with no recorded disposition is this halt not finished. The rule exists because a
real phase was accepted with two checklist items unmet and nothing recorded; the
absence surfaced three phases later, by external review, with every intervening
gate green — and by then the only schema remnant of the behavior had been deleted
as dead code.

Findings become fix commits (through the gate again). Large findings mean a new slice —
stop and say so. Proceed only on explicit owner OK.

### 4. Open the PR

If the arc already has a **draft** PR, opened only so CI runs on it (`gh pr view
--json number,isDraft`), this is that PR: mark it ready (`gh pr ready <PR#>`) and give
it the body below with `gh pr edit <PR#> --title … --body …`, rather than opening a
second. Otherwise:

```
gh pr create --title "<Phase NN — title>" --body "$(cat <<'EOF'
## Summary
<phase summary against its exit criteria, slice by slice>

## Test plan
<gate results, phase-level verification, owner acceptance review done>
EOF
)"
```

### 5. Whole-arc review

Reviewing at this scope has a precondition, re-asserted from §1 because this is where
it is load-bearing: **the working tree is clean and every fix so far is committed.**
The arc review reads a committed range, so an uncommitted fix is simply invisible to
it; and if a fan-out is spawned, its reviewers also run concurrently with this session
in the same tree, where an uncommitted fix is a fix a reviewer's `git checkout` can
silently revert — a real arc lost two that way, and the fix-batch commit's message
claimed both. The corollary generalizes past
the fan-out: **a fix with no test pinning it can silently leave, so a commit message
may not claim one.**

Run the `diff-review` skill on the arc range (`git diff <main>...HEAD`), checked
against the **phase's** exit criteria rather than any single slice's — at this scope
its Spec axis is asking whether the arc delivered the phase it promised, which no
slice-level review was ever positioned to see. Apply the arc-triggered lens from
`.claude/commands/REVIEW_LENSES.md` — *the unconsumed artifact*: every entity,
column, endpoint, config key, or public API the arc introduced names its production
consumer, or becomes a finding. Report it by name with its verdict
(`unconsumed artifact: <finding, file and line | clean>`), per the lens file's
contract — an
unnamed lens verdict cannot be credited to the lens.

Beside it runs the **preserved-contract check** (its subject is the contract, not
the diff): for every surface the arc touched — the sweep's own population, so the
carried set and the checked set cannot drift apart — read
`spec/PRODUCT_CONTRACT.md`'s
entries on that surface and confirm each still holds — the named pin exists in the
tree and **itself passed** in this arc's gate run (step 2's run; that is the
environment the claim is about — and passed as a test, not merely inside a gate
green against a recorded baseline: on a red-baseline adoption a pin skipped or
failing inside the baseline is a finding, not clean). A **claim-only** entry has
no pin to run and is never reported clean on the strength of a test that does not
exist — report it `claim-only — halt 4 evidence only`; its verification is the
owner's acceptance pass, not the gate. Report
`preserved contract: <finding, file and line | clean |
n/a — no entries on touched surfaces>`. Its negative case: pointed at an entry
whose pinning test was renamed or deleted, it must flag that entry — a run that
cannot fail that way is not this check. A violation that turns out deliberate is
halt 3, not a finding to fix quietly: a ratified behavior is retired by the owner
or not at all. A missing contract file means the project predates it
(`/sdlc-update`'s transition note names the window) — say so in the hand-back
rather than skipping silently.

On Claude Code a deeper specialist fan-out may be available
(`pr-review-toolkit:review-pr` — a per-machine plugin the kit never installs); it is
not required, and the paragraphs below about
concurrent reviewers bind **only if one ran**. Whether a deepening ran is stated in
the hand-back either way.

**Verify each finding against the source
before it enters a fix batch, and report the findings that did not survive verification
alongside those that did** — a review finding is a claim about the code, and a claim
with a false premise can be CRITICAL-severity and still wrong. On a real arc, two of
five reviewers produced CRITICALs whose stated trigger was factually false; followed
literally, this step would have taken both fixes into a live authorization path. The
reporting half is not optional: a discarded finding is evidence about the reviewer, and
dropping it silently teaches nobody anything.

**The review is done only when every reviewer has returned** — trivially true of the
single-reviewer default, and the trap only when a fan-out ran. With a fan-out, "done" is
whenever the last reviewer comes back, and nothing else holds the batch: assemble the
fix batch only after the last return, and take it through the gate as one unit. A
finding that arrives after the batch is committed re-opens the review rather than
starting a second batch — on a real arc the batch closed while the slowest reviewer was
still out; that reviewer returned with the arc's worst gap (nine surviving mutations at
100% line coverage), and the interim batch had shipped its own regression. Then apply
the surviving batch, re-run the gate, push, and update the PR body with what changed.
If the phase was large or high-risk, suggest `/code-review ultra <PR#>` to the owner as
an optional deeper pass (owner-triggered, paid, and Claude Code only — like
`pr-review-toolkit` above, it does not exist on Copilot CLI).

This is not a repeat of the slice reviews: each of those saw one layer, so arc-level bugs
live in the seams between slices and are invisible to every per-slice review by construction.

Owner-facing design questions found by review HALT — they go to the owner, not into the
fix batch, each per the hand-back standard: plain English, numbered and marked, options
with a recommendation.

### 6. Merge approval — HALT

**Regenerate the architecture footprint first**, where the project carries one, so the
picture the owner approves against is the arc as it now stands rather than as it stood
before step 5's fixes: `python .github/hooks/sdlc-impact.py phase <main>`, the main
branch again taken from the project's own records. Quote it, and state any change from
the footprint presented at acceptance — a whole-arc review that added a file after the
owner accepted is precisely the case worth naming here, and nothing else in this step
would surface it. No halt is added and nothing gates on it; this halt is the merge
decision, exactly as before. A `may be stale` line here is named, not acted on, for the
same reason as at step 2.

**Then the acceptance delta — what changed after the owner accepted.** Step 3 came
before step 5, so the owner accepted the arc as it stood before the whole-arc review.
List what step 5's fixes did since: `git log <the commit acceptance was given at>..HEAD
--oneline`, and for each fix whether it **added a slice, changed behavior on the
acceptance surface, or amended a ratified decision**. For every checklist item such a
fix touches, name the item and ask for a fresh verdict — the owner re-runs it, or
records `acceptance delta waived — <reason>` on that item in the spec's checklist.
This is asked **inside this halt**, as a numbered decision beside the merge, because
it is the merge decision's missing input; it is not a sixth halt and it does not
return to step 3. A review that changed nothing on the acceptance surface says
`acceptance delta: none` and asks nothing. One arc merged two slices and a fix the
owner had never exercised; the next merged three must-fix defects on the acceptance
surface and an amended decision.

**A must-fix that is deferred past this merge carries its operating restriction on a
line of its own** in the summary below — `until <backlog N> lands: do not <what>` —
never inside the deferral's rationale, where the owner approving the merge will not
read it as an instruction.

Present per the hand-back standard: a plain-English executive summary in bullets — PR
link, review outcome (N fixed / N deferred-to-backlog), final gate results, CI status
(`gh pr checks`), any restriction line — then the merge approval as an explicitly
marked decision (`Decision 1: merge?`), with the acceptance-delta verdicts as the
decisions after it where there are any. On approval:

```
gh pr merge <PR#> --merge --delete-branch   # or --squash / --rebase: use the strategy
                            # the repo's settings allow; if several do, the owner's
                            # call at this halt
git checkout <main> && git pull
git fetch --prune
```

`--delete-branch` removes the arc branch on the remote and locally, and the prune
drops the stale remote-tracking ref: a merged arc branch left behind is what the next
`/next-slice` trips over when it checks for an unmerged one. Drop the flag only when
the owner says to keep the branch.

### 7. Post-merge bookkeeping (on the main branch)

This step asks the owner several decisions inside one conversation — the deploy
question, the backlog disposition, the red-baseline call, the retro offer. Per the
hand-back standard, present them **together, each numbered and explicitly marked**
(`Decision 1: …`), after a plain-English summary of where the phase landed — never
one at a time buried in the bullet that raised it. **The reconcile pass below runs
first**, because every one of those decisions reads a recorded number, and a number
read before it is reconciled is a decision taken twice.

- **Reconcile every recorded number and carried claim — before any bullet below asks
  the owner anything.** Re-derive each from the tree and from this close's own gate
  evidence, and report it as `recorded X / measured Y`: divergences first, each named
  with the file that holds it, then the agreements collapsed to one line (`N rows
  reconciled, no divergence`). **No new gate run** — step 2's run is the measurement,
  the merge having come from a clean tree; re-running here measures a different tree
  than the one these records describe. Five subjects, in order:
  1. **The backlog, reconciled before it is counted.** Read `spec/BACKLOG.md` — this
     step and the backlog bullet below are the close's one whole read of it. Walk this
     arc's slice commits
     and the phase spec, and mark `— done (<fix commit>)` on every backlog entry they
     closed. **Only then** report the open count — and say how many entries this pass
     itself just closed. The backlog bullet below asks convert/defer/drop of that
     reconciled number: a count still carrying entries this arc delivered describes
     the future mixed together with the past, and one was measured at 101 with a
     shipped entry sitting inside it. **Assert the identifiers are unique in the same
     pass** — run the close-out checker's `docs-check` mode now and quote its
     `backlog:` line as part of this subject: it counts the open entries the file holds
     at `HEAD` and names any number used twice, there or across the history file, and
     any entry written without a number. The count this subject reports is that line's,
     less the entries just marked. A collision is silent everywhere else: every downstream step addresses
     entries by number, the retirement bullet below promises that moving entries
     verbatim keeps an old reference resolving, and a duplicated number resolves to two
     things and preserves the ambiguity into a file no session reads at start. One arc
     closed with 106 entries under 104 identifiers, minted the same day by two slice
     reviews, and the document scoping the next phase already named one of the
     duplicates. Fix a collision here by renumbering the **later-provenance** entry to
     the next integer above the maximum — taken over `spec/BACKLOG.md` and, where it exists,
     `spec/PROJECT_INDEX_HISTORY.md`, as `/end-slice`'s append rule takes it — with the
     old number kept in the entry's own text as `(was N)`, the shape `spec/BACKLOG.md`'s
     header gives, never as a line of its own.
  2. **Every row of `spec/SDLC.md` *Records*, not only the two rows that have bullets
     of their own.** Check each against this close's gate run and report it
     recorded-vs-measured — the gate baseline and the coverage floor, which keep their
     decision procedures in the bullets below, **and** every other row: the gate
     commands, the CI line, the hook and guard notes, the model policy, and any row
     this adoption authored. Adoption-authored rows are structurally unreconciled from
     birth, nothing having ever been written to reconcile them, which is why this pass
     is defined over the table rather than over a list of row names. A row this close
     produces no evidence about is reported `recorded X / not measured this close` —
     never as agreement.

     **For every row whose number is enforced somewhere, search for the value, not just
     the row.** Take the number from the *enforcing* artifact — the CI workflow or build
     file for the coverage floor, this file for the red baseline — then search the whole
     spec set for the **old** value and report every file and line that still carries
     it. Reconciling the row proves nothing about a second home three hundred lines away
     in the same file: one arc recorded a coverage floor in four places, corrected the
     two that a bullet happened to name, and closed green with the other two wrong. The
     output of this leg is a **file list**, not a verdict, and an empty list is the only
     pass. **This leg finds values superseded before this close; the bullets below
     supersede more, so the search runs once again as this step's last check** (*Search
     again*, below). **A gate baseline with no `@ <short-sha>` stamp is stamped here, green or
     red,** from step 2's run on the arc branch — including setup's
     `@ <stamped at close-out>` marker, which survives when the owner declined setup's
     commit. The red-baseline bullet below stamps the value it decides; this sentence
     covers every baseline that bullet never reaches.
  3. **Ratified decisions the contract never received.** For every ratified decision in
     prior phase specs that has **neither** a contract entry **nor** a recorded drop,
     ask the question no other check asks: is the behavior in the tree? Present each
     absent one for an explicit owner ruling — restore (a backlog entry or next-phase
     scope) or drop, a drop amending the ratifying decision in its own phase spec
     exactly as halt 4 does. Every decision then reaches a terminal state, so this walk
     shrinks toward zero close by close. It runs at **every** close, not once: the
     backfill below runs once by definition, and step 5's preserved-contract check
     reads entries on touched surfaces, so neither can ever reach a behavior that never
     became an entry. That is the gap three owner-ratified behaviors went missing
     through, with every gate, test, and review green the whole way.
  4. **The phase spec's own *Risks & Deferred*.** Walk every entry the spec opened and
     drive each to a terminal state: **discharged** (naming what discharged it),
     **carried** (into the backlog or the next phase's scope, with the identifier it
     was given there), or **withdrawn** (with the reason). An obligation the spec
     attached to this arc has no other reader — the backlog walk above sees only
     backlog entries, the *Records* walk sees only rows, and the contract walk sees only
     ratified decisions — so without this leg a risk lapses by silence while the arc
     that raised it closes green. Report the three counts, and list every entry that
     ends the pass in none of the three states: that list is the finding.
  5. **The SDLC state.** Run `python .github/hooks/sdlc-state.py status` and report
     `recorded <the index's Phase line> / measured <the state word>`. The state file is
     the artifact the hooks enforce on and the index is its record, so the two are read
     together: a state that is still `slice` or `paused` for a reason this close does
     not explain, or a Phase line that disagrees with it, is reported here — settled
     with the owner before the `off` below is written, never overwritten past.
- **Ask the deploy question, then record the verified outcome:** does this phase need
  a deploy for its changes to reach users, and has it happened? Merging is not
  shipping — a production fix sat unshipped behind exactly this missing question once.
  The kit cannot know the project's deploy procedure, but the question is mandatory:
  point at wherever the project recorded the answer (`spec/SDLC.md` is the usual home;
  if nothing is recorded, that is a gap to record now). When the project deploys, do
  not stop at "yes": **verify the deployed artifact is the merged commit against the
  platform's own record** — the deploy run's SHA, the hosting dashboard's
  deployed-commit field, wherever the deploy note in `spec/SDLC.md` says it is exposed
  — an artifact this session did not author. The check's failure is stated, never
  smoothed over: the platform's field showing a different SHA, or no such field being
  found where the deploy note says it is exposed, records as `deploy NOT verified —
  <what was seen>` — a halt-5 fact for the owner, not a silent downgrade to "probably
  fine". Record the outcome in the Phase History
  row's Notes cell: `deployed+verified <date>`, `deploy pending — <where tracked>`, or
  `n/a — no deploy`; a pending deploy also stays in START HERE until verified, so a
  merged-but-unshipped phase can never read as complete. Not a new halt — the owner
  answers it inside the bookkeeping conversation.
- **Then ask what the deploy turns ON:** which controls, limits, or behaviors become
  live that were not live before, and the lever that disables each one *by itself*.
  "Has it deployed" and "what did deploying activate" are different questions, and only
  the second one catches a control the arc believed was dormant — the spec, the PR body,
  and the index all called one dormant on a real arc while the deployment manifest
  committed the variable that made it enforce from the first request. Answer it from the
  production configuration (the same artifact `/plan-phase`'s consequence sweep quotes),
  not from the test environment or the code. Anything newly live goes in the Notes cell
  beside the deploy outcome; anything without an independent off switch goes to the
  backlog as a risk, now that it is real rather than planned.
- **Surface the backlog:** report the open deferred-entry count with a severity
  breakdown, flag the oldest untouched entries, and ask the owner once — convert (a
  cleanup slice or the next phase's scope), defer knowingly, or drop. **Record each
  verdict on the entry's own line as it is taken** — `— done (<fix commit>)` when a
  slice closed it, `— dropped (owner, <date>)` on a drop ruling; a deferral leaves
  the line unmarked. The line's marker is what the retirement bullet below reads;
  a verdict that lives only in this conversation is one no later step can act on.
  **A half-delivered entry is split, never half-marked:** close the delivered part
  with its own `— done (<fix commit>)` so it retires, and open a **new numbered
  entry** for the remainder, its provenance naming the entry it came from. The
  grammar stays three-valued — done, dropped, unmarked — and unmarked now means only
  *untouched*; an entry left unmarked because only part of it shipped counts as open
  in full, retires never, and reports neither what shipped nor what remains.
  "A big enough
  pile becomes a cleanup slice" defers indefinitely when nothing ever presents the
  pile; this is the presentation point. One class is exempt from default deferral: an
  entry that contradicts a **ratified spec decision**, or a convention recorded in
  `CLAUDE.md`'s *Runtime Conventions*, is a spec conflict (halt 3), and it takes an
  explicit owner ruling — fix now, or amend the decision or convention it contradicts
  — because a ruling the owner made does not get un-made by deferral.
- **Product-contract reconcile:** fold halt 4's verdicts into
  `spec/PRODUCT_CONTRACT.md`. Every item recorded **met** enters or updates its
  entry — decision pointer and enforcement named (`pinned: <test>` or `claim-only
  (<date>)`); **deferred** items go to the backlog, not the contract; **dropped**
  items leave it, with the amended decision recorded in the phase spec. Then
  reconcile the direction nothing else checks: every entry on a surface this arc
  touched still names a pin that exists in the tree — the preserved-contract check
  read that at review time; this is the write-side mirror, and the bullet is not
  done until entry and pin agree (an entry naming a test the tree does not hold
  fails this reconcile — that visible failure is the check's negative case).
  Re-present any **claim-only** entries on touched surfaces while here: can one
  now be pinned? An owner question, never a default — a dated claim-only line is
  a debt, and this is its only recurring presentation point.
  **One-time backfill:** if the contract is empty while Phase History shows merged
  phases — an adoption or update predating the file — offer the backfill now: walk
  the prior phase specs' ratified decisions with the owner and enter only what they
  confirm as still-current, never an inference. A decline is recorded in the
  contract file with the date, so the offer is not re-made at every close. The
  backfill's single run takes the **same absent direction** as the reconcile pass
  above: a decision the owner confirms as still-current whose behavior is not
  actually in the tree is put up for a restore/drop ruling — never entered as
  current on the owner's memory, and never quietly left out. A draft that omitted
  three such decisions, caught only because a human happened to read the phase spec
  beside it, is what bought this sentence.
- **Coverage floor — bump the enforcement, then reconcile:** if the coverage measured
  for the merged branch rose this arc, set the threshold — in whichever artifact
  carries it: the CI workflow file, or the build file's check rule where the workflow
  only invokes the check (a Maven adoption's number lives in the build file; the
  workflow never sees it) — to just under the measured number, in the
  same docs commit as the bookkeeping below. Then **assert the record and the
  enforcement agree**: the floor recorded in `spec/SDLC.md` (*Records*, its one home —
  `spec/PROJECT_INDEX.md` points there and carries no figure) and that threshold value
  must be identical — the bullet is not done until they are. **If this
  arc established the floor for the first time, prove it fires before recording it:**
  set it above the observed number, run the gate's own commands (and CI's, if they
  differ), watch the failure, then set the real value — record and threshold
  agreeing proves nothing about whether the enforcing step ever runs in the commands the
  gate executes (`spec/SDLC.md`, *Coverage floor*, states the rule). Record the catch
  on the floor's *Records* row in the same docs commit: the failing line, named, the
  command or CI job it failed in, and the reach note (constructed for the proof, until
  a run falls below the floor on its own). A row reading "catch not recorded" is
  re-proved the same way at this close. The
  recorded number is a claim; the threshold value
  is the enforcement — a mismatch means the ratchet is not actually ratcheting. Read
  the measured number off the enforced run's own output: CI's printed figure where
  the check prints one, else the coverage report artifact that same run produced —
  some check tools print only pass/fail, never a percentage, and waiting for a
  printed figure on such a stack leaves this leg inert forever (a real arc's
  `jacoco:check` recorded "no ratchet applied" for exactly that reason). Reading the
  enforced run's artifact is not computing locally; re-running coverage outside the
  enforced invocation to produce a different number is, and stays forbidden — a real
  arc recorded a raise in the index twice while CI silently kept enforcing the old
  floor.
- **Red baseline — lower it or ratify holding it:** for a project adopted with a red
  gate baseline (`spec/SDLC.md`), report this arc's count beside the recorded one. If it
  fell, lower the baseline in `spec/SDLC.md` in this same docs commit — that record *is*
  the enforcement, since the gate compares against it. If it did not fall, ask the owner
  once: lower it anyway (a stabilization slice in the next phase), or ratify holding it
  — and record which, with **how many arcs the number has now been unchanged**. Either
  way the recorded value carries **the commit it was measured at** (`N @ <short-sha>` —
  step 2's run, on the arc branch, which is the only measurement this close is allowed
  to use). The stamp is what makes the next close's reconcile able to read drift instead
  of assuming none: this close commits docs and bookkeeping *after* the measurement, so
  a number written without one is already describing a tree that no longer exists — one
  arc re-derived its baseline correctly and a close-out commit added a test underneath
  it the same day. The
  coverage floor ratchets by procedure; without this bullet the baseline ratchets by
  hope, and a real adoption held one typecheck count across four arcs and twelve
  recorded gate runs before anyone noticed the leg was inert. Never let an unchanged
  count be reported as "held" — see the rendering rule in `spec/SDLC.md`.
- `spec/PROJECT_INDEX.md`: add the Phase History row, **replace** the Phase section's
  text with the next state (next phase or STABILIZATION), and **replace** START HERE with the block a fresh session acts on
  now. Replace means the old text leaves the section — it is not kept above or below the
  new text under a "Previous" or "Superseded" label; the *Move what this close replaced*
  bullet below is where it goes. **The Phase History row holds the phase, its title, the
  PR, the merge date, and in Notes the deploy outcome in its recorded form, anything the
  deploy turned on, and at most one further clause** —
  what the arc decided and measured is the phase spec's. One adoption's "one cheap row per phase" reached 5.3 KB in a
  single row.
- `spec/BACKLOG.md`: append this close's deferred review findings, by `/end-slice`'s
  append rule (a line starting with its number; the number above the highest in the
  backlog and the history file together).
- **Archive the closed phase's detail.** If the project accumulated per-slice write-ups
  in PROJECT_INDEX during the arc, move them into that phase's own spec file where one
  exists — the historical home. A STABILIZATION cleanup arc has no phase spec; say so
  and leave its detail where the retirement bullet below can reach it. Leave the Phase
  History row behind and nothing else — until 0.42.0 this bullet also left "a short
  paragraph", which is one paragraph per closed phase in a section labelled bounded,
  and 41 closes of one adoption made that section 73 KB. The index's bounded sections (Phase, START HERE) are what
  a fresh session reads first; they stop working as an answer to
  "what do I do next" once closed history sits above them, and one real adoption reached
  2,400 lines with the answer buried under five phases of merged detail. Nothing is
  deleted — the detail is simply not this file's job past the phase close.
- **Retire closed items to `spec/PROJECT_INDEX_HISTORY.md`.** The archive bullet above
  moves this phase's detail; this one is the exit path for the two growing records
  (`spec/SDLC.md`, *Bookkeeping rules*, states the rule). Move out of
  `spec/BACKLOG.md`: entries whose line carries a closing marker — `— done
  (<fix commit>)` or `— dropped (owner, <date>)`, written by the backlog bullet
  above or by the slice that closed them — and out of the index: Kit-friction lines flipped
  `absorbed` with a **closed** disposition — `implemented in <commit>` (or `in kit
  vX.Y.Z`, as `/sdlc-update` writes it) or `ruled unpreventable` — more than one phase
  ago. **An entry marked `RULING OPEN` does not
  retire however old it is:** absorption records that a finding was transmitted, not
  that anything changed, and retiring one to a file no session reads at start is the
  burial the disposition exists to prevent. (Environment gotchas are a bounded section
  with their own rule — delete when fixed — and never retire; Phase History stays,
  one cheap row per phase.) On first retirement create the file with a one-line
  header — "History of `spec/PROJECT_INDEX.md` and `spec/SDLC.md` *Records* — retired
  entries and superseded text, and `/sdlc-update`'s answered fold markers; nothing here
  is open." (a file created before 0.42.0 says "closed items only", one before 0.43.1
  omits the fold markers; leave either) — then, this
  close and every close, append one dated section (`## Retired at Phase NN close —
  <date>`) and move the entries **verbatim** — any numbering, provenance tags, and
  markers intact, so an old reference to an entry still resolves. Then the step's
  own check, in the same pass: re-read the section just written — every entry moved
  must carry its closing marker, and one without is pulled back into the file it
  left, because an open entry in the history file is work hidden from every session
  that acts on the backlog or the index; the check fails visibly by producing a
  pulled-back entry.
  Nothing is deleted, and no session reads the history file at start — its
  spec-loading trigger belongs in `CLAUDE.md`'s table (the `CLAUDE.template.md`
  row: never at session start, only tracing a retired item or a superseded status
  line or record; `/sdlc-retro`'s closed-item sweeps, `/end-slice`'s search for
  the highest backlog number and `/sdlc-update`'s search of *Fold markers answered*
  are the other sanctioned reads, all by search). A `## Fold markers answered` section
  is `/sdlc-update`'s and stays where it is; this close appends after it. **Check that table now**: if
  this project's `CLAUDE.md` lacks the row — an adoption updated rather than
  re-instantiated — add it in this docs commit, or every retired item becomes
  unfindable by the rule that was supposed to make retirement safe.
- **Move what this close replaced to `spec/PROJECT_INDEX_HISTORY.md`.** The retirement
  bullet above is the exit path for closed *entries*; this one is the exit path for
  *replaced text*, which no marker ever closes. Three kinds, each moved **verbatim**
  under its own heading in the history file (created with the retirement bullet's
  one-line header if this is the first write to it) — `## Superseded at Phase NN close — <date>`, kept apart from the retired entries so the closing-marker re-read above
  never mistakes it for an open entry:
  - the Phase section's text and the START HERE block this close replaced, with any
    status lines still stacked there from before 0.42.0;
  - any closed-phase paragraph still sitting in a bounded section from an earlier
    close — the first close on 0.42.0 or later clears the whole stack, once;
  - **whatever this close replaced on a `spec/SDLC.md` *Records* row — and, at the
    first close on 0.42.0 or later, every older note a newer one on the same row had
    already superseded.** A row holds
    the current value, its `@ <short-sha>` stamp, and its latest proof or catch with
    the reach note — a catch that arose on its own is carried onto the new record,
    never superseded by a proof constructed later. Decline lines stay on their row,
    as their own rule says. The
    coverage-floor and red-baseline bullets above, and `/sdlc-update`'s re-derive
    steps, each write a new note; the note it supersedes — the previous close's "held"
    line, an earlier stamp, an older update's proof — moves here in the same commit
    instead of staying on the row above or below the new one. The daily commands read
    *Records* at every slice, and three adoptions on both CLIs measured it at 35, 39
    and 74 KB against a template under 20.
  **Before moving a START HERE block or a status line, read what it says is owed:**
  anything owed that no backlog entry and no phase-spec line carries becomes a numbered
  backlog entry first, because the history file is read by no session that acts.
  **The move checks itself, in the agent's shell before the commit:** each moved piece, read back from the history file, must occur byte for byte
  as one span in the last commit's copy of the file it left (`git show
  HEAD:<file>`), and must no longer occur in the working file.
  A superseded note is often a span inside a longer line — one adoption's were spans
  inside table-cell lines of up to 11 KB — so comparing removed lines with added
  lines fails on a correct move and is not the check; and this commit rewrites the
  same files for other reasons, so neither is rebuilding the old file. A piece that
  fails either half is the failure: it stays where it was, and is named in the
  hand-back.
  **A live record never moves.** The current baseline, the current floor and its
  latest catch and reach note, an owner decision still in force — if one sits in the text being moved,
  it goes to its own home first (*Records* for a number; the phase spec or START HERE
  for a decision). Text in the history file is history: the old-value searches in this
  step do not report it.
- Trim/align the phase spec if the review changed behavior described there.
- **Check the architecture graph's coverage**, where the project carries one — the
  phase-end check (`spec/SDLC.md`, *Architecture impact view*). **It reports; it runs
  no rebuild.** The tree is settled and no slice is mid-flight. Read the
  `Graph refresh:` line there first. No such line → the project predates the rule: say
  so and run nothing. A line ending `off` → one line. A line ending `on` — `phase-end
  coverage-report on`, or `phase-end full-when-code-missing on` on a process file not
  yet folded past 0.43.1, which reads the same — → run
  `python .github/hooks/sdlc-impact.py coverage` and quote its block:
  - `full-rebuild: needed` → the graph is missing code or script files. Name them and
    write `OWNER: /understand --full` in the hand-back. Run nothing: a rebuild is an
    owner-typed plugin command that spends model tokens. Until 0.44.0 this bullet said
    the step ran it; across twenty-two arcs of one adoption it never once did.
  - `full-rebuild: not needed` → the graph is complete. Say so. Files
    it lists under `missing-other` are docs or config: name them, they mark no rebuild.
    Files under `gone` are ones the graph still describes and the tree no longer holds.
    Name them as well; the next full rebuild drops them.
  - `UNAVAILABLE … cannot check` → state one line and mark `OWNER: run the coverage
    check where the plugin is installed`. It never blocks the close. On Copilot CLI,
    where the owner's rebuild meets `Skill not found` for `understand`, that is the
    known plugin defect: the action is `python .github/hooks/sdlc-impact.py
    plugin-fix`, then a new session. Offer it; never run it yourself, because it
    writes outside the repository.

  Do not skip this because the tool advertises an auto-update. That setting writes
  nothing: it tells the agent to run an incremental update unprompted, which may or
  may not happen, and incremental cannot add a file. An instruction from the plugin's
  own hooks to update the graph mid-arc is not this step and is not followed on the
  hook's say-so. The template says why. A graph missing whole files reads
  `current` while the view leaves those files out, which is what one real adoption
  measured: ten files absent at a phase close.
- **Search again for every value this close superseded — the last check before the
  commit.** The coverage-floor and red-baseline bullets above write new numbers after
  the reconcile pass has run, and a search that ran before a write cannot see the
  value that write made old. For each number this close changed — a threshold, the
  measured coverage figure, the baseline, any count in *Records* — search the whole
  spec set for the value it replaced and report every file and line still carrying it
  as a current claim. An empty list is the only pass; a history note that names the
  old value as old is not a hit. One adoption's coverage line was left stale at three
  closes and found each time by the *next* close's search, one arc late: the search
  had run on time and in the wrong order. Where a number has several homes, a gate
  test asserting they agree is the better fix, and worth a backlog entry the first
  time this search finds one. **The search leaves one clause in the commit body
  below** — `search again: N values, <files still carrying one | none>`, with `0
  values` where this close changed no number — because a search that reports only in
  a hand-back cannot later be told from one that never ran: four closes of one
  adoption left no trace of it either way.
- **State the guard's mode line**, where the TDD guards are installed and
  `.git/sdlc-tdd/deny-enabled` is absent: count the `VIOLATION` lines in
  `.git/sdlc-tdd/guard.log` dated since the arc branched, and say `guard mode: logging
  since <the date the guard note in *Records* gives>, N violations this arc — arm
  deny?`. Setup installed the guards in logging mode on the promise that the owner
  would arm deny after reading the log, and no later step gave that reading an
  occasion; this is it. The log is this clone's, so say whose. Arming is the owner's
  act, and on a yes the guard note is updated in this docs commit (*Records*: a note
  naming a mode is updated by whoever changes it). Armed already → nothing to state.
- Commit the docs change (`docs: PROJECT_INDEX — Phase NN merged; next up <next>`),
  the `search again:` clause in its body.
- **Run the close-out checker's `docs-check` mode on that commit**, quoting a line in
  full only when its verdict is not `OK` or `within` — `/end-slice` step 9's rule,
  with one difference: the first line's `OVER` is expected here and is answered in one
  clause, not quoted. The invocation is the one recorded in `spec/SDLC.md` (*Records*),
  `docs-check` in place of `check`, in the agent's shell, as `/end-slice` runs it. The
  second line, `loaded size:`, is the reading this close is for: the bytes of the index,
  the instruction files and *Records* at this commit, each against its budget. A close
  that replaced rather than stacked usually reads a negative index delta; a positive one
  is answered by saying what was added. `ABOVE` after the moves above is reported to the
  owner with the section that holds the bytes — it is log-only and blocks nothing, and it
  is the one place growth made of individually reasonable additions becomes visible. The
  first line's budget of 25 is a slice's: a phase close adds the history row and folds
  the backlog, so `OVER` here is expected and is answered in one clause. The third line,
  `backlog:`, is read again here because this commit retired entries and appended others:
  its open count is the number the next arc starts from, and `DUPLICATE`, `UNNUMBERED` or
  `MISPLACED` is fixed before this step ends, as `/end-slice` fixes it. An install older
  than 0.42.0 prints one line, one older than 0.43.0 two, and a project whose
  `spec/SDLC.md` has no checker note has no line to run — say so either way; never guess
  an invocation.
- Then end the arc's state: `python .github/hooks/sdlc-state.py set off --by end-phase`
  — the kit's hooks stand down until `/plan-phase` begins the next one.
- Suggest any durable lessons worth saving to auto-memory.
- Offer `/sdlc-retro` — it extracts lessons from the phase just closed, while the
  evidence is fresh: project facts into PROJECT_INDEX, process findings into a report.
  An offer, not a step; declining is the right answer whenever the phase has nothing to
  teach, and the command itself refuses to run on too little evidence. **The offer
  carries the record it is declined against:** count the Kit friction log's lines
  ending `— open` and quote that count with the oldest open entry's date. "Nothing to
  teach" is a claim about that log, and one adoption declined seventeen offers running
  while it grew to 154 entries, 118 of them open. An offer made without the count is
  this bullet not done; a project with no such log says so in its place.

## Notes

- Never merge with a red gate or failing CI — the rule holds whether or not branch
  protection enforces it on this repo.
- Deferred findings go to the backlog (`spec/BACKLOG.md`), not silently dropped — a big pile is
  grounds to propose a cleanup slice at the next phase-scope decision.
- If the team's process routes merge approval through a human PR reviewer instead of the
  owner-in-session, treat "reviewer approves on GitHub" as halt 5 and merge only after it.
