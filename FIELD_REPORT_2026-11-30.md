# Field report (kit 0.43.1, Phase 03 of the fourth adopter): 8 findings — checks anchored to creation, not to change

**Source:** [sdlc-kit#26](https://github.com/ghostpencil/sdlc-kit/issues/26), filed
2026-12-02 — the **fifteenth** field report, from the fourth adopter: their Phase 03,
produced by `/sdlc-retro` on 2026-11-30 and filed late, after the Phase 04 report (#25,
the sixteenth), which cites it as "the 2026-11-30 retro". Phase 02 had no retro; its
findings went in as #24, which stays an issue only. Written against **0.43.1**, which is
what the arc ran on. **Generalized here**, as the earlier adopters' reports are: the
findings, evidence, quoted kit text and numbers are as measured, but the project name,
its paths and module names, its commit SHAs, its PR number, its third-party product
names, and its backlog and decision identifiers are removed. The issue body itself is
un-anonymized; where the two disagree the issue is right. `#N` below always means a kit
issue. The triage lives in `FEATURE_PLAN.md` §103, together with #23, #24 and #25; the
fixes shipped in **0.44.0** (§105).

**Read the triage before acting on the priority table.** Finding 4's first half is the
report's own discovery: the half-way lint remedy already shipped in 0.35.0, and what
stood was the missing *Records* line, plus a mypy block and a false sentence (§103.1 G).
Finding 2 is half held: the feasibility and harness checks stand, but the
decision-against-decision re-read at `/next-slice` is the same kind of prose question
that just failed at plan time, and waits for a mechanical shape (§103.1 I). Finding 1's
fix is bound by the standing "five halts and no sixth" decision: the re-verdict or
waiver is taken *inside* the merge halt, not as a re-opened halt 4 (§103.1 F). Finding
8's two halves went different ways: verdict-only `lenses:` stands; quoting
`docs-check` only when it fires was on a running clock and was decided by that clock's
reading (§104.4 ruling 7), with the docs commit kept separate. The path corruption
finding 8 says `backlog:` missed was checked and is not a checker defect (§103.7).
Finding 6's harness-launched setup answer is held (§103.4).

---

**Adopter profile.** The fourth adopter: a Python 3.11 CLI — a lab controller for an
experiment that runs a Claude Code owner/coder pair against the kit on toy and
third-party benchmark tasks — on Claude Code under Windows 11 with Git Bash. Adopted
2026-11-28 in New Project mode on kit **0.43.1**. The previous retro covered Phase 01
(the fourteenth report). Phase 02 had no retro, so the friction it logged is carried
here by age.

**Window.** Phase 03 built the orchestrator: a subprocess runner, a real owner adapter,
a coder turn adapter, a per-task workspace with a pre-adopted toy template, a sequencer
that drives the kit's commands through `claude -p`, and an orchestration command with
fake scenarios and a paid real mode.

**Headline numbers, all measured in the retro session:**
- **Slices:** 10 were planned (S1–S9, S9 split a/b). **15** were built: S10–S12 were
  added during halt 4, and S13–S14 by the whole-arc review. There were also 2 fix
  commits at phase end.
- **Halt 4:** four passes, each a paid real trial. The fourth completed at $6.92 of
  the $20 budget.
- **Gate on `main`:** ruff clean, mypy clean (win32 and `--platform linux`), pytest
  **838 passed, 1 skipped**. This equals the recorded baseline at the last code commit,
  and it was green with no change throughout the window.
- **Coverage:** 98.40% in CI. The floor holds at 98 (unchanged for 2 arcs).
- **Backlog:** 34 open, highest id 59. The arc opened 34 entries, and every one carries
  a provenance tag.
- **Close-out records:** the checker reads COMPLETE on 16/16 slice-record commits (the
  15 slices plus a CI mypy fix) and INCOMPLETE on both phase-end fix commits (see *Step
  evidence*).
- **SDLC state log:** 0 `pause` and 0 `off` lines from any caller (the owner's clone).
- **PRs merged:** 1.

**Kit side.** The kit's repository is checked out beside the project. Its last commit
was older than the window, so it held no Phase 03 material. #24, carrying the Phase 02
findings, was open with no comments. 0.43.1 was still the newest release, so every
carried entry below was re-checked against 0.43.1 itself.

---

## 1. Owner-visible behavior changed after halt-4 acceptance, and nothing re-opened the acceptance

**Severity: medium-high.** Two slices and one fix commit landed between the owner's
acceptance and the merge. They changed replay rules and failure reasons, and the owner
never exercised them.

**What happened.** Halt 4 closed after the fourth real trial. `/end-phase` step 5 then
reviewed the arc and found three spec conflicts. The owner ruled to fix them as two new
slices:
- **S13** gave new task-failure reasons, new exit-2 refusals, and a new timed-out field
  on an observed-evidence record.
- **S14** made replay accept a resent owner call after a finished call, which replaces a
  refusal ratified in S4, and added rerun recovery for two crash windows.

A second review then produced one more fix (a post-merge coder call that cannot start).
The spec records S13's exit as *"No real trial: these paths are reached by fakes."* The
PR's test plan reads *"Owner acceptance review (halt 4), four passes … Preserved
Behaviors all met"*. That line was written about the accepted tree, not the tree that
merged.

The state log shows how far the arc re-opened inside `/end-phase`:
- `phase-end -> phase` three times on 2026-11-30.
- One direct `phase-end -> slice`.
- `/end-phase` was entered **five** times.

The owner, asked at the retro: *"Yes, a gap."*

**Kit text implicated** (read off the installed `.claude/commands/end-phase.md`):
- **§3:** *"Findings become fix commits (through the gate again). Large findings mean a
  new slice — stop and say so. Proceed only on explicit owner OK."* This governs
  findings from the acceptance pass. It does not cover findings that arrive after it.
- **§5:** *"Owner-facing design questions found by review HALT — they go to the owner,
  not into the fix batch."* This is a halt 3 for the design question. It says nothing
  about acceptance of the resulting behavior.
- **§6:** *"a whole-arc review that added a file after the owner accepted is precisely
  the case worth naming here, and nothing else in this step would surface it. No halt
  is added and nothing gates on it."* The kit names the case and then declines to
  act on it.

**Every home of the wording:** the same ordering (acceptance at step 2, whole-arc review
at step 4, merge at step 5) is in `spec/SDLC.md` *Phase end* (from
`templates/SDLC.template.md`; the quote is from the instantiated copy) and in
`commands/end-phase.md` §3, §5 and §6.

**Fix.** When step 5's review adds a slice or changes behavior on the acceptance
surface, `/end-phase` re-opens halt 4 for that delta before halt 5. The re-opened halt
records a per-item verdict for the checklist items the delta touches, or the owner
waives it in a recorded line (`acceptance delta waived — <reason>`). Then §6's "named"
case becomes an exit gate instead of a remark. A lighter alternative is to run the
whole-arc review **before** halt 4, so acceptance always sees the final tree. That is
a larger reordering, and the slice review's catch history argues for keeping the
review late.

## 2. `/plan-phase` ratified decisions without checking them against the phase's own harness, the external CLI, or each other

**Severity: medium.** Three halts happened mid-build, one owner option was
unworkable, and one test could not be run as ratified.

**What happened.** The Kit friction log in `spec/PROJECT_INDEX.md` has three entries,
each written at the slice where it surfaced:
- `/plan-phase` ratified an integration test that the same phase's test-harness
  decision (an environment allowlist and home isolation) made impossible to run. It
  surfaced only mid-slice, as a halt-3 conflict at S5. (2026-11-29)
- `/plan-phase` ratified a "stdin preamble" option without checking that `claude -p`
  runs a slash command only at the prompt's start, so the owner chose an unworkable
  option at S6's scope halt and a second halt was needed to replace it. (2026-11-29)
- `/next-slice`'s re-derivation checks the slice's numbers, causes and methods, but no
  step checked ratified decisions against each other, so three rules from S4 and
  Phase 01 surfaced only mid-build: a refusable completion against S4's refusal fold, a
  mismatch with no relay point, and a key against a frozen contract allowlist.
  (2026-11-29)

**Kit text implicated** (installed `.claude/commands/plan-phase.md` §4):
- *"Verify feasibility claims against the codebase (does the seam we're assuming
  exist?) before locking decisions that depend on them — quote what is actually
  there."* The check is scoped to **the codebase**. The stdin option's premise was a
  claim about an external CLI's behavior. The integration test's conflict was with a
  harness decision **in the same draft spec**, not with anything in the codebase.
- **Testability sweep:** *"every behavior must be pinnable by a deterministic test, or
  explicitly assigned to the acceptance-review checklist."* It asks whether a pin can
  exist. It never asks whether the phase's own test-isolation decisions permit that pin
  to run.
- **Contradiction sweep:** *"check the answers against each other, against product
  direction, and against locked decisions in prior specs."* All three cross-decision
  conflicts were exactly this, and all three got through.
- Installed `.claude/commands/next-slice.md` §2 (and `spec/SDLC.md` *Slice loop* step
  2): *"The re-derivation is done when every marker has had its proportional check,
  every estimated number carries a recorded derivation, and every ratified method has
  been run or explicitly substituted."* The re-derivation covers causes, numbers and
  methods. It does not cover decisions against decisions.

**Fix.**
- **`plan-phase.md` §4.** Widen the feasibility rule to *"…against the codebase, and
  against any external tool's documented or probed behavior (quote the probe's
  output)"*. Add one line to the testability sweep: *"each ratified test is run, in
  thought, under this spec's own harness decisions; a test the harness forbids is a
  contradiction now."*
- **`next-slice.md` §2 and its `spec/SDLC.md` twin.** Add a fourth re-derivation
  object: *the decisions this slice implements, read against each other and against
  the prior-phase decisions they touch.*

## 3. Slice size is asserted at planning and never measured

**Severity: medium.** The owner named this as the one rule they worked around in
Phase 03.

**What happened.** S8 was ratified as one slice over three behaviors and seven
decisions. Its commit carries **33** `RED:` lines, against a median of about 12 across
the arc's 14 non-docs slices (the next largest is S6 at 23). The friction log records
*"33 red–green cycles, six scope-halt decisions and two close-out halts in one session;
nothing at planning sized a slice by its behavior count."* S8's mutation pass also had
to **sample**: *"12 of ~30 new guards sampled"*. It was the only slice in the arc whose
mutation pass sampled a large population. S11 also sampled, but it mutated 1 of 3
near-identical allowlist entries.

**Kit text implicated:**
- Installed `.claude/commands/plan-phase.md` §5: *"Slices must each be
  one-session-sized, with exit criteria a named observer can verify."*
- `spec/SDLC.md` *Shape* (from `templates/SDLC.template.md`): *"A **slice** is one
  coherent behavior within a phase — small enough for a single session."*

Both state the size. Neither gives a measure or a check, so "one-session-sized" is a
claim the planner makes about its own plan.

**Fix.** `/plan-phase` §5 gets a sizing proxy that it reports per slice: behaviors and
decisions assigned, plus estimated TDD cycles. A slice over a stated bound, such as
more than two behavior groups or more than four decisions, is split or kept by an
owner decision at §6 approval. Phase 03's own data gives a starting bound: every slice
up to 23 REDs mutated every new guard it added, apart from S11's three near-identical
entries.

## 4. The edit-time hook: an existing remedy was never recorded as offered, and red-first type errors have none

**Severity: medium-low per event, but the most frequent friction in the arc.** This
entry had been **RULING OPEN** since the Phase 01 retro.

**What happened.** The friction log's oldest entry counts the blocks per slice in
Phase 03, and they add up to **about 161 blocks across 11 slices**:
- S3 ~10, S4 ~12, S5 ~15, S6 ~30, S7 ~15, S8 ~40, S9a ~20, S9b ~6, S10 1, S13 ~10,
  S14 2.
- Each block came from an import landing before its use, or a use before its import.

The Phase 01 retro escalated this upstream as its finding 6 (*"Don't block on
`F401`/`F821` partway through an edit"*), and #24 re-sent it with counts. **Re-checking
the upstream artifact at this retro showed the remedy already ships in the release this
project adopted:**
- `reference/GATE_RECIPES.md` (Python section): *"Opt-in variant, offered and never the
  default: lint = `python -m ruff check --ignore F401,F821,F841 "$f"` … **The cost:** a
  misspelled name and a genuinely dead import wait for the gate, which still runs all
  three."*
- `commands/sdlc-setup.md` step 6: *"For Python, offer the opt-in half-way-state lint
  variant with its cost stated; the default is the plain one."*

This project's `spec/SDLC.md` hook record has **no line** saying the variant was offered
or declined. The previous retro, the friction entry, and the upstream issue then all
escalated past a remedy that was already on the shelf. The owner has now chosen to
adopt the variant. So the kit finding is about the missing record, not the missing
remedy.

The second shape **has** no remedy. The edit-time hook runs mypy on a test file and
blocks a red-first test that calls a function not yet written. The friction log entry
dated 2026-11-29 reads: *"reports a red-first test's intended failure as a blocking
typecheck error … recurred at P03 S4 (attr-defined/import on every red-first cycle) and
P03 S5 … S6 … S7 … S8 … S9a"*. That is 7 slices, and the planned red reads as a defect
to fix before it has been run.

**Kit text implicated:**
- `commands/sdlc-setup.md` step 6, quoted above. It says *offer*, but the template has
  no slot for the answer. Contrast `spec/SDLC.md` *Records* (from
  `templates/SDLC.template.md`): *"A declined control keeps its line, with the date …
  a missing line and a declined offer are different facts."* The half-way variant is
  an offer that falls outside that rule.
- `reference/GATE_RECIPES.md`: *"Half-way states are the remaining source of blocks no
  edit caused … `/next-slice` step 4 asks for providers before consumers and one edit
  per file, which costs nothing in any language."* On Claude Code, "one edit per file"
  means one `Edit` spanning the import block and the use site, or a whole-file
  `Write`. In a 700-line module that is not free. The friction log records *"neither
  edit order avoids it"*.
- `templates/claude-gate.template.sh`, installed as `.github/hooks/sdlc-gate-claude.sh`.
  Its typecheck block makes no exception for test files.

**Fix.**
- Give the variant a *Records* line like any declined control: `Half-way lint variant:
  offered <date> — adopted | declined`. Have `/sdlc-update` re-offer it where no line
  exists.
- Soften "costs nothing in any language" to state the editor-tool cost.
- For the red-first shape, make mypy errors in files matching the guard's
  `TEST_PATH_PATTERN` advisory at edit time: report them, exit 0, and leave them to the
  gate. That is the same move `GATE_RECIPES.md` already makes for wider-than-file
  checks.

## 5. A TDD-guard `VIOLATION` in logging mode is still read by no step (a repeat of the Phase 01 retro's finding 7)

**Severity: low-medium.** It is a recurrence of a filed finding, and the guard has
stayed in logging mode for three phases.

**What happened.** `.git/sdlc-tdd/guard.log` in the owner's clone holds two `VIOLATION
production write without observed red: <the sequencer module>` lines, about a minute
apart, inside S9b's session. S9b's commit mentions neither. The previous retro filed the
same shape as its finding 7 (*"Count guard `VIOLATION` lines at slice close"*), and
0.43.1 had not changed.

**Kit text implicated:**
- Installed `.claude/commands/end-slice.md` §1 counts only one kind of guard line:
  *"count the `paused: unguarded production write` lines in `.git/sdlc-tdd/guard.log`
  … dated since the slice's base commit, and carry that count to step 10."* A
  `VIOLATION` line in logging mode is the same evidence class, an unguarded production
  write, and no step reads it.
- `commands/sdlc-setup.md`, guards: *"deny is armed by the owner after reading a few
  sessions of `.git/sdlc-tdd/guard.log`."* No later step prompts that read. This
  project has been in logging mode since 2026-11-28, across three phases, with no
  occasion that ever asked.

**Fix.** As filed before, extend `end-slice.md` §1's count to `VIOLATION` lines and
state them beside the RED evidence. Add one line to `/end-phase`'s reconcile: *"guard
mode: logging since <date>, N violations this arc — arm deny?"*, which gives the
setup promise an occasion.

## 6. Two harness edge cases with no kit text

**Severity: low.**

- **A red whose failure is an escaping `KeyboardInterrupt` cannot be counted.** pytest
  aborts the session, and the guard logs `test run NOT counted (interrupted, not
  failed)`. The friction log entry dated 2026-11-30 reads: *"counted no red until the
  test was rewritten to turn the escape into `pytest.fail` (P03 S9b Ctrl-C cycle)"*.
  The guard is right not to count it. The problem is that `spec/SDLC.md`'s guard rules
  (*What counts as a RED*, from `templates/SDLC.template.md`) give the session no way
  to know the workaround. Fix: one sentence under *What counts as a RED*: *"a test
  whose expected failure is an interrupt escaping the runner converts it (e.g.
  `pytest.fail`) so the runner reports it."*
- **`/sdlc-setup` has no answer shape for a session launched by a harness.** At S7 the
  project adopted the kit into a toy template whose sessions are always
  controller-spawned `claude -p` with an allowlisted environment. The friction log
  entry dated 2026-11-29 reads: *"the owner relayed the launch-route and model-policy
  questions into the lab session and typed lab-composed free-text answers instead of
  choosing an option."* `commands/sdlc-setup.md` step 6 says to probe *"launched the
  way this project's operator actually launches it"*. That assumes the operator is a
  person at a shell. Fix: add a harness-launched answer to the launch-route and
  model-policy asks, recording the spawning command line and its environment
  allowlist as the "route".

## 7. Two Phase 02 entries are carried by age; both were sent upstream and are unanswered

**Severity: low.** Both were already filed as #24 on 2026-11-29 and are re-checked here
against 0.43.1, which is unchanged. Each has now survived one phase.

- **Entry-point logger under `python -m`.** *"A test that imports the entry module
  cannot see `python -m` behavior, where `__name__` is `"__main__"`, so a logger
  following the convention's `getLogger(__name__)` passed every in-process test and
  logged nothing in the real CLI."* `commands/sdlc-setup.md`'s runtime-conventions ask
  (*"how the software **logs** — framework or mechanism, what each level means here"*)
  has no prompt for the entry-point case. This project's `CLAUDE.md` now carries the
  exception by hand.
- **Halt-4 commands unusable in the owner's shell.** *"`bash` from PowerShell landed in
  WSL … Git Bash mangled a pasted long scratchpad path, so the hand-back's commands
  were unusable until rewritten as one short typeable command that saves its own
  output."* Installed `.claude/commands/end-phase.md` §3 asks for *"the exact command
  to run"*. It says nothing about the command's form: its length, whether it can be
  pasted, or where it writes its own output. Phase 03's halt 4 used the short-script
  form all four times (a short script at a short path, and its siblings), so the
  project-side workaround held.

## 8. Ceremony the owner would trim

**Severity: low.** This comes from the owner's *what would you delete* answer.

- **`lenses:` lines grew to paragraphs.** Across the 16 lens lines in the window the
  median is 549 characters and the longest 1,235. The contract in `spec/SDLC.md`
  *Slice loop* step 7 is *"`<lens>: <finding, file and line | clean>`"*, and the
  consumer question (*"who consumes each changed error/return path"*) got packed into
  the same line. Fix: say in `commands/end-slice.md` §4 that the commit line carries
  the verdict and its anchor only, and that the consumer reasoning belongs in the
  hand-back.
- **Quoting all three `docs-check` lines at every close.** Re-run over every docs
  commit in the window, it gave **27 of 27** runs reading `OK` / `within` / `OK`. It
  never fired. It also missed the one real defect the backlog picked up: a commit
  wrote a Windows path with `\t` and `\r` read as escapes. That broke three entries,
  including a numbered line split onto an unindented continuation, and `backlog:` still
  read `OK`. Fix: in `spec/SDLC.md` *Slice loop* step 12 (and `commands/end-slice.md`
  §9), quote a `docs-check` line only when it is not OK/within. The script's own output
  stays in the session log either way.

---

## Not a finding (owner ruling)

None of the five phase-end fix commits across three phases (two in Phase 01, one in
Phase 02, two in Phase 03) has a `lenses:`, `mutation:` or `verify:` line. The
close-out checker reads each one INCOMPLETE. The owner ruled the skip **deliberate and
fine**: small fixes at phase end don't need the slice ceremony. It is recorded here so
that the next retro's sweep does not re-raise it.

## What worked well

Each catch is listed with its disposition.

- **Halt 4 against the real system.** Passes 1–3 each found a blocker that no fake
  could show: the coder's allowlist denied the kit's own gate commands, then the
  template's run command, and pass 1 found a budget label. The fixes were S10, S11 and
  S12, and the fourth pass completed. `end-phase.md` §3's rule *"an arc whose output
  reaches production state … takes this run … and a dry run is not it"* is the reason
  it happened. The owner reads the four passes as the process working, not as
  friction. Open damage from those runs: four backlog entries, all routed to Phase 04
  planning.
- **The whole-arc review.** It found three spec conflicts that eleven slice reviews
  could not see: a restart losing slice tips, replay refusing its own rerun, and an
  abnormal turn skipping its observations. All three were fixed as S13 and S14. The
  second pass found one more, fixed in a phase-end commit. The unconsumed-artifact lens
  found six artifacts with no consumer; that one is **still open** in the backlog.
- **The hash-verified scripted mutation runner.** It was used in most slices, and about
  184 guards were seen to fail across the 16 records. Four mutants survived on the
  first run (in S3, S5, S9b and S10), and each was then pinned and seen to fail in the
  same commit. No working tree was corrupted in the arc.
- **Inline verify lines with an honest `not exercised:` half.** S6, S11 and S12 each
  recorded *"not exercised: real Claude Code's permission matcher …"* before halt 4
  hit exactly that. The record named the gap. Nothing upstream acted on it (finding 1's
  neighbour), but the evidence was there and was true. One break was caught: S9a's
  verify found that `which git` prints a path with no `.exe`, which became an
  Environment gotcha.

## Step evidence

| Named step (`spec/SDLC.md`) | Evidence in window |
|---|---|
| Observed RED (*Slice loop* 4) | **ran**: 16/16 slice-record commits carry `RED:` lines (186 total), characterizations marked (S14); both fix commits carry RED |
| Slice review, `diff-review` (7) | **caught**: 17 ledger dispatches. Fixed: KeyError (S4), OverflowError (S5), lone surrogate (S6), model-alias order (S9a), an attach that skipped a ratified decision (S9b). The rest deferred to the backlog |
| Review lenses (7) | **caught**: a `lenses:` line on 16/16; findings as above |
| Mutation check (8) | **caught**: a line on 16/16, 4 first-run survivors, all pinned. S8 sampled 12 of ~30 (stated). The `mutation-testing` **skill** has 0 ledger dispatches: the step ran through the scripted runner, and no reason is stated for not dispatching the skill |
| Slice verification, `change-verify` (9) | **ran** on 15/16, every one recorded `ran (inline)`, with 4 skill dispatches in the ledger; **skipped** with reason on S1 (docs-only); caught S9a's `which git` |
| Close-out record check (11) | **ran**: COMPLETE on 16/16 (re-run at the retro). Phase-end fixes INCOMPLETE, by owner ruling (above) |
| `docs-check` (12) | **ran**: 27/27 docs commits, never fired; missed the path corruption |
| Phase gate (*Phase end* 1) | **ran**: 838/1 at the last code commit, equal to the retro's run |
| Phase-level verification (1) | **ran**: the PR's test plan, `change-verify` on the S13–S14 delta through the real CLI in fake mode |
| Owner acceptance, halt 4 (2) | **caught**: 4 passes; S10–S12; one checklist item deferred to the backlog. Not re-run after S13/S14 (finding 1) |
| Whole-arc review + unconsumed-artifact lens (4) | **caught**: 3 spec conflicts → S13/S14; one phase-end fix; four backlog entries, one of them from the lens |
| Preserved-contract check (4) | **ran**: *"preserved contract clean"* |
| Skill-activation ledger health | **alive**: 63 lines, 36 in window (the owner's clone) |
| SDLC state log | 0 pauses, 0 offs |

## Suggested priority

| # | Change | File(s) | Effort |
|---|---|---|---|
| 1 | Re-open halt 4 for behavior changed by the whole-arc review, or record a waiver | `commands/end-phase.md` §3, §5, §6; `templates/SDLC.template.md` *Phase end* | S |
| 2 | Feasibility against external tools and same-spec harness; decision-vs-decision re-derivation | `commands/plan-phase.md` §4; `commands/next-slice.md` §2; `templates/SDLC.template.md` *Slice loop* 2 | S |
| 5 | Count `VIOLATION` lines at slice close; ask "arm deny?" at phase close | `commands/end-slice.md` §1; `commands/end-phase.md` §7 | XS |
| 4 | A Records line for the half-way lint offer; red-first mypy advisory on test files | `commands/sdlc-setup.md` step 6; `templates/SDLC.template.md` *Records*; `templates/claude-gate.template.sh`; `reference/GATE_RECIPES.md` | M |
| 3 | A slice-size proxy reported at planning | `commands/plan-phase.md` §5 | S |
| 8 | Verdict-only `lenses:` lines; quote `docs-check` only when not OK | `commands/end-slice.md` §4, §9; `templates/SDLC.template.md` *Slice loop* 7, 12 | XS |
| 6 | Interrupt-escaping reds; a harness-launched setup answer | `templates/SDLC.template.md` guard rules; `commands/sdlc-setup.md` step 6 | XS |
| 7 | Entry-point logger prompt; owner-shell command form at halt 4 | `commands/sdlc-setup.md` runtime-conventions ask; `commands/end-phase.md` §3 | XS |

## Cross-cutting theme

**The kit's checks are anchored to the moment a thing is written, not to the moment it
stops being true.**
- Acceptance is taken before the review that changes the accepted tree (1).
- Decisions are checked against the codebase but not against each other or against the
  tool they assume (2).
- A slice's size is asserted when it is planned and never compared with what it took
  (3).
- An offered remedy leaves no line once the setup session ends (4).
- A logging-mode violation is written and never read (5).

Each check runs once, at creation. If only one thing is taken from this report, take
this: **a check that guards a claim should re-run when the thing the claim is about
changes.** Finding 1 is the costliest instance.
