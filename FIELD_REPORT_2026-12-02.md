# Field report (kit 0.43.1, Phase 04 of the fourth adopter): 9 findings — records written with no reader

**Source:** [sdlc-kit#25](https://github.com/ghostpencil/sdlc-kit/issues/25), filed
2026-12-02 — the **sixteenth** field report, from the fourth adopter: their Phase 04,
produced by `/sdlc-retro`. Filed the same day as the Phase 03 retro (#26, the
fifteenth), which it cites as "the 2026-11-30 retro". Written against **0.43.1**, which
is what the arc ran on and was still the latest release. **Generalized here**, as the
earlier adopters' reports are: the findings, evidence, quoted kit text and numbers are
as measured, but the project name, its paths and module names, its commit SHAs, its PR
number, its third-party product names, and its backlog and decision identifiers are
removed. The issue body itself is un-anonymized; where the two disagree the issue is
right. `#N` below always means a kit issue. The triage lives in `FEATURE_PLAN.md` §103,
together with #23, #24 and #26; the fixes shipped in **0.44.0** (§105).

**Read the triage before acting on the priority table.** Finding 5 does not survive as
filed. Narrowing the pytest pattern refuses every new module's first red, because a
missing-module red is counted on purpose. pytest's exit code does not separate the
cases either: a fixture or setup error also exits 1. The pattern is a per-project value,
so this owner's ruling is one line in their own *Records* (§103.2). The adopter's log
then showed the admission matters more than the triage first assumed: 59 of 579
red-to-green episodes wrote production code and reached green with no assertion ever
seen to fail (§103.7). The
ruling kept the default. Setup now offers the strict pattern where the runner is
pytest, `/sdlc-update` re-offers it, and `/end-slice` counts the reds that were
collection errors (§103.8). Finding 3's re-verdict or waiver is taken *inside* the merge
halt, because the kit's "five halts and no sixth" decision stands (§103.1 F). Finding 7
shipped as an opt-in typecheck block that routes on mypy's exit code (§105.2 item 7).
Finding 9's first half, folding the index commit into the slice commit, was ruled
against: the record check and `docs-check` read different commits (§103.2, §104.4
ruling 7). Finding 2's CI read has a third outcome, *not observed*, and does not wait at
slice close (§103.1 C, §105.2 items 1–2). The rest stand and shipped in 0.44.0.

---

**Adopter profile.** The fourth adopter: a Python 3.11 CLI — a lab controller for an
experiment that runs a Claude Code owner/coder pair, with and without the kit, on a
third-party benchmark's tasks — on Claude Code under Windows 11 with Git Bash. Adopted
2026-11-28 in New Project mode on kit **0.43.1**. The previous retro covered Phase 03
(the fifteenth report).

**Window.** Phase 04 bridged the controller to the benchmark. It adds:
- a container-runtime adapter, a benchmark prep shim, and a kit overlay for task repos;
- a container lifecycle with rerun reattach, a host-side verifier, an egress proxy, and
  an in-container coder;
- draft binding, a slice gate run in the container, patch export, and grading by the
  benchmark's own evaluator;
- the benchmark wiring for the orchestration command, with a container rehearsal
  wrapper.

**Headline numbers, all measured in the retro session:**
- **Slices:** 17 were planned. **26** slice records were built:
  - Five planned slices were split at their `/next-slice` scope halt into 12 (S7a/b,
    S8a/b/c, S14a/b, S16a/b/c, S17a/b).
  - One CI-fix slice was added (S15-ci).
  - One slice was added at halt 4 (S18).
  - There is one halt-4 fix commit.
- **REDs:** 280 `RED:` lines in total. The largest slice had 23 (S5), against Phase 03's
  largest of 33.
- **Halt 4:** two paid real runs. The first was blocked at $1.85. The second was
  graded `resolved` by the benchmark's evaluator at $4.43 of the $50 budget. All eight
  checklist items were met.
- **Gate on `main`:** ruff clean, mypy clean (win32 and `--platform linux`), pytest
  **1523 passed, 1 skipped**, exit 0. This equals the recorded baseline, and the window
  added no code after it. Tests grew from 838 to 1523.
- **Coverage:** 98.69% in CI, against a floor of 98 (unchanged for 3 arcs).
- **Backlog:** 74 open, highest number 117. Eighteen closed entries retired at the
  phase close.
- **Close-out records:** the checker reads COMPLETE on **26/26** slice-record commits
  (re-run at the retro). It reads INCOMPLETE on the halt-4 fix, by the owner's standing
  ruling from the Phase 03 retro.
- **SDLC state log:** 0 `pause` and 0 `off` lines from any caller (the owner's clone).
- **PRs merged:** 1.

**Kit side.** The kit's repository is checked out beside the project. Its last commit
predated the window, so it held no Phase 04 material. 0.43.1 was still the newest
release, and every installed command (`end-slice`, `next-slice`, `end-phase`,
`plan-phase`) was byte-identical to upstream. The project's two earlier filings, #23
(the Phase 01 retro) and #24 (the Phase 02 findings), were both open with no comments.
Every finding carried from those reports was re-checked against 0.43.1.

---

## 1. `not exercised:` clauses are written at every slice and read by nothing, so the deferred real-dependency gap reached halt 4 intact

**Severity: high.** It cost a halt-4 fix commit, an added slice and a blocked paid run.
The gap had been named in advance three times.

**What happened.**
- 17 of the arc's 23 code slices recorded a `not exercised:` half that deferred **the
  real container runtime, or the real container, to acceptance checklist item 2**.
  Three of them named the exact fact that later broke:
  - S7b: *"not exercised: the Linux container (python under docker exec …) … until
    checklist 2 and S13"*
  - S13: *"not exercised: the gate in a real verifier container from the pinned image
    (no real caller until S16; checklist 2)"*
  - S17a: *"not exercised: real Docker, [the benchmark CLI] and the container's python
    (owner's checklist 2 at halt 4)"*
- S17a's and S17b's `change-verify` ran over a container stand-in. The first run
  against a real container was therefore `/end-phase`'s. That run found the slice gate
  running on the image's base Python without pytest, so every gate was red. The fix
  commit's own words: *"S2 had measured that the gate must activate"* the image's
  prepared environment.
- The fix commit's record then names the next gap: *"Open: the Coder-side Python
  (overlay [gate script]) is unmeasured."* The first real run blocked on exactly that,
  at $1.85 (*"the real Coder cannot run a test in the task container"*). S18 was added
  to fix it.
- The friction log recorded it on 2026-12-02: *"nothing in `/end-slice` marks a
  real-dependency check as still unobserved, so the first real-Docker run was
  `/end-phase`'s, where it found S13's gate on the wrong Python (S2 had recorded the
  right one)."*
- Owner ruling at the retro: **a process gap**, not a planned trade-off.

The Phase 03 retro had listed the same pattern as working well: *"S6, S11 and S12 each
recorded 'not exercised: real Claude Code's permission matcher …' before halt 4 hit
exactly that. The record named the gap. Nothing upstream acted on it."* It was
harmless then. In Phase 04 it caused damage.

**Kit text implicated** (read off the installed files):
- `commands/end-slice.md` §6 makes the half mandatory and stops there: *"**The `not
  exercised:` half is required, and `nothing` is a real answer that must be written
  out.**"* No later step reads what the half says.
- `commands/end-phase.md` §3 builds halt 4's list from two sources only: *"List what to
  look at: the phase's user-visible behaviors from the spec's acceptance checklist,
  plus any live-data notes from PROJECT_INDEX."* The arc's `not exercised:` clauses
  are not one of them.
- Every home of the wording: `spec/SDLC.md` *Slice loop* step 9 (*"**The `not
  exercised:` half is required and `nothing` is a real answer**"*, from
  `templates/SDLC.template.md`; quote from the instantiated copy) and *Phase end* step 2
  (*"verifies the phase's visible behavior against the spec's checklist"*).

**Fix.**
- In `end-phase.md` §3, before handing back, collect every `not exercised:` clause on
  the arc's slice commits (`git log <main>..HEAD --format=%B | grep 'not exercised:'`).
  Group them by the dependency they name, and add one line per group to halt 4's list:
  *"never run against the real X: slices A, B, C"*.
- Mirror that sentence in `templates/SDLC.template.md` *Phase end* step 2.
- Optionally, have `end-slice.md` §9 count a dependency named in `not exercised:` by
  three slices running as friction ("a step skipped for the same reason three slices
  running is friction too" already exists in *Slice loop* step 12). That would surface
  the gap mid-arc, when a real container was still cheap to run.

## 2. The close-out commands never read CI, so three slices closed "green" while CI was red

**Severity: medium-high.** The arc was red on Linux for three slices, and the owner had
to write a standing rule the kit does not have.

**What happened.**
- S14a, S14b and S15 each closed with the Windows gate green and were pushed. CI on
  Linux was red from S14a on.
- The break was found only when the owner looked. The fix became a slice (S15-ci,
  *"run a configured exe as given, not resolved through a link (CI fix)"*).
- The owner then added a rule to `CLAUDE.md`: *"A slice is not complete until CI is
  green on its pushed head … **This overrides the kit commands' silence on CI.**"*
- The CI check that rule recorded first read a green head as unobserved three times
  (S16c, S17a, S17b): `gh run list --branch … --commit …` printed an empty run ID. It
  was corrected project-side.
- Owner ruling: this is the rule they most overrode the kit on.

**Kit text implicated:**
- `commands/end-slice.md` §2: *"green here is green **in this session's shell** — where
  local and CI disagree about a measurement, CI is authoritative and the disagreement
  is itself a finding."* Saying CI is authoritative is a promise to read CI.
- `commands/end-slice.md` §10 never reads it: *"Push the branch first (`git push`) — the
  slice commit and its docs commit together, so the work is not stranded locally."*
- `commands/next-slice.md` §1 (*Orient*) reads the index and the phase spec. It has no
  step that checks the arc head's CI.
- Every home of the wording: `spec/SDLC.md` *Records* CI line (*"Merges to `main`
  require the CI check green — via branch protection where it is configured, and as a
  process rule regardless"*). That covers the merge, not the slice.

**Fix.**
- Add a CI read to `end-slice.md` §10 after the push. Use a command shape that does not
  filter on `--branch`, because a push can be recorded under a different branch filter:
  `gh run list --commit <head> --limit 1`, then `gh run watch --exit-status`. The
  hand-back says `CI not observed` when it cannot read CI, and never says complete.
- Add the same read to `next-slice.md` §1 on the arc head, and make a red head the next
  slice's work.
- Recipe-ize the command in `reference/GATE_RECIPES.md`, with its measured failure mode
  noted.

## 3. Acceptance still precedes the whole-arc review: three must-fix defects were found after halt 4 and merged as known (a repeat of the Phase 03 retro's finding 1)

**Severity: medium.** The merged tree carries two known ways to leave a ledger
unloadable. They are recorded and ruled on, but they were found after the owner had
accepted.

**What happened.**
- Halt 4 closed with *"all eight checklist items met"*.
- `/end-phase` §5's whole-arc review followed: *"two ledger-corruption paths … and the
  [decision] gap … are must-fix in Phase 05"*. It also **amended a ratified decision**
  after acceptance.
- The owner ruled to merge and fix in Phase 05. The index now carries a live operating
  restriction: *"Until [the backlog entry] lands, no Ctrl-C during the merge turn of a
  run that will be exported."*
- Unlike Phase 03, no behavior changed after acceptance. But the review again judged a
  tree the owner had already accepted, and the defects it found sit on halt 4's own
  surface (export and the ledger).
- Owner ruling at the retro: **the same finding, recurring**.

**Kit text implicated** (installed `commands/end-phase.md`; unchanged since the last
report):
- The step order is §3 *Owner acceptance review — HALT*, then §4 *Open the PR*, then
  §5 *Whole-arc review*.
- §6 names the case and declines to act on it: *"a whole-arc review that added a file
  after the owner accepted is precisely the case worth naming here … No halt is added
  and nothing gates on it."*
- Every home of the wording: `spec/SDLC.md` *Phase end* steps 2 and 4 (from
  `templates/SDLC.template.md`).

**Fix.** As filed in the Phase 03 retro's finding 1, with one addition from this arc:
- When §5's review finds a must-fix defect on the acceptance surface, or amends a
  ratified decision, §6 records a per-item re-verdict or a waiver line
  (`acceptance delta waived — <reason>`) before the merge halt.
- New this arc: a must-fix that is deferred past the merge carries any **operating
  restriction** it implies into the merge hand-back as its own line, so that the
  restriction is not left to the index alone.

## 4. Slice size is still asserted at planning: 5 of 17 slices were split at their scope halt (a repeat of the Phase 03 retro's finding 3)

**Severity: medium.** The splits worked, and the owner names them as a practice to
keep. The owner also rules that **the plan was oversized** and the halt rescued it.

**What happened.**
- The phase spec's own *Risks & Deferred* foresaw it: *"**Size:** 17 slices, larger
  than P03. S8 and S14 are the widest; `/next-slice` may split either at its scope
  halt."*
- Five slices were split, each at a halt with recorded owner decisions: S7 into a/b,
  S8 into a/b/c, S14 into a/b, S16 into a/b/c, S17 into a/b.
- The largest built record was 23 REDs, against 33 in Phase 03. Splitting kept the work
  session-sized.
- Mutation **sampling**, the symptom Phase 03 tied to size, recurred on the widest
  pieces even after the splits: S8b *"9 of ~25 new guards sampled"*, S14a *"20 of ~35"*,
  S14b *"8 of 11"*.

**Kit text implicated:**
- `commands/plan-phase.md` §5: *"Slices must each be one-session-sized, with exit
  criteria a named observer can verify … (step 4's testability sweep is the check)."*
  The sentence names a check, but the testability sweep checks pinnability, not size.
- `spec/SDLC.md` *Shape* (from `templates/SDLC.template.md`): *"small enough for a
  single session"*.
- `commands/next-slice.md` §2 does not mention splitting at all. The split is an
  improvisation at a halt that exists for scope confirmation.

**Fix.** The Phase 03 retro's sizing proxy, with this arc's second data point:
- `/plan-phase` §5 reports behaviors, decisions and estimated TDD cycles per slice. A
  slice the planner already flags as "widest" is split at planning, or kept by a
  recorded owner decision.
- `next-slice.md` §2 names splitting as a sanctioned outcome of the scope halt, with the
  rule that the halves are recorded in the phase spec (this project did that by hand).

## 5. The kit's pytest RED pattern counts a collection error as a RED

**Severity: medium-low per event, but it weakens the guard's central claim.** Over six
slices, a run that never reached a test was counted as the RED that licenses a
production write.

**What happened.** The friction log (2026-12-01) records it at S10, S13, S14a (twice),
S14b, S15 (*"five of 19 reds were ImportError collections, exit 2"*) and S16b:
- At S10, `-p no:logging` removed the `caplog` fixture, causing five setup errors, and
  the guard logged them as a RED.
- At S13, an ImportError at collection (exit 4) was counted as a RED before the
  behavioral red was observed.

The owner ruling at the retro: **only a behavioral failure is a RED**. An
ImportError-first or setup-fault run is not.

**Kit text implicated:**
- `reference/GATE_RECIPES.md`, the pytest row: *"`=+ (FAILURES\|ERRORS) =+`"*. pytest
  prints `==== ERRORS ====` for collection and setup errors too, so the recommended
  pattern accepts them. This project's resolved value is that recipe verbatim
  (`spec/SDLC.md` *Records*: *"TEST_REPORT_PATTERN `=+ (FAILURES|ERRORS) =+`"*).
- `templates/tdd-guard-claude.template.py`, the comment above the report check: *"A
  failing exit is the COMMAND's verdict; a RED is the test's. A wrapper that fails
  before the runner starts … was counted as the red that licenses a production write
  (#16 …)."* The fix for #16 closed the wrapper case and left the runner's own pre-test
  failures open.
- The install proof constructs only the no-report case. `spec/SDLC.md` *Records*:
  *"test run NOT counted (exit 4, but no test-runner report in the output …):
  python -m pytest -q tests/unit/does_not_exist.py"*. A collection error *with* a
  report was never tried.

**Fix.**
- For pytest, narrow the recipe to `=+ FAILURES =+`, or also require exit code 1:
  pytest uses 1 for "tests failed", 2 for interrupted or collection errors, and 4 for
  usage errors.
- Add a second proof case to the guard's install proof: a test file that fails to
  import must read `NOT counted`.
- Add one sentence under *What counts as a RED* in `templates/SDLC.template.md`.

## 6. A logging-mode `VIOLATION` is still read by no step: 12 more this arc (a repeat of the Phase 01 retro's finding 7 and the Phase 03 retro's finding 5)

**Severity: low-medium.** This is a third filing.

**What happened.** `.git/sdlc-tdd/guard.log` in the owner's clone holds **12**
`VIOLATION production write without observed red` lines in the window, across six
sessions: two each in S5, S11, S14a and S14b, one in S15, and three in the halt-4 fix.
Each session's lines name a single production module.

**No commit in the window mentions any of them.** Almost all follow a `GREEN observed`
line within seconds. They look like refactor writes made without the refactor licence,
which is the case the guard exists to make visible. The owner's ruling at the retro is
to count them at close project-side while waiting for the kit.

**Kit text implicated:** installed `commands/end-slice.md` §1 still counts only
*"`paused: unguarded production write` lines in `.git/sdlc-tdd/guard.log` … dated since
the slice's base commit"*. A logging-mode `VIOLATION` is the same evidence class.

**Fix.** Unchanged from the two earlier filings: extend §1's count to `VIOLATION`
lines, and give `/end-phase` the line *"guard mode: logging since <date>, N violations
this arc — arm deny?"*.

## 7. The edit-time hook: the half-way remedy covers ruff but not mypy (a narrowing of the Phase 03 retro's finding 4)

**Severity: low per event, and the most frequent friction in the arc.**

**What happened.**
- The project adopted the kit's opt-in half-way lint variant. Ruff's F401/F821 blocks
  stopped.
- The friction log's 2026-12-01 entry then counts mypy `name-defined` blocks on a use
  written before its import at 20 slices. They add up to **about 255 blocks** (S3 ~5 …
  S8b ~25, S16b ~25, S17b ~6).
- Owner ruling: one of the rules they most worked around.

**Kit text implicated:**
- `reference/GATE_RECIPES.md` (Python section) offers only `python -m ruff check
  --ignore F401,F821,F841 "$f"`.
- `templates/claude-gate.template.sh` runs mypy on the edited file with no half-way
  allowance.

**Fix.** Extend the opt-in variant to mypy: pass `--disable-error-code name-defined`
(and, for test files, `attr-defined`, which is the red-first case from the Phase 03
retro's finding 4) at edit time only. The gate still runs full mypy. State the cost the
same way the ruff variant does.

## 8. Two quieter silences

**Severity: low.**

- **A guard-exempt directory became production code, and nothing re-asked the
  exemption.**
  - The TDD guard's `GUARD_EXEMPT_PATTERN` includes `scripts/*`.
  - `spec/SDLC.md`'s scope line still calls `scripts/` *"one-off Git Bash bootstrap
    scripts; guard-exempt"*.
  - Since S6 and S10, `scripts/` has held three Python modules: two benchmark shims and
    the egress proxy. The proxy is under mypy and CI coverage, so its red–green order
    went unguarded.
  - `commands/sdlc-setup.md` sets the pattern once. No step in `plan-phase.md` §4 or
    `end-slice.md` §4 checks a new production file against it.
  - Fix: add one question to `/plan-phase` §4's consequence sweep: *"does this phase put
    production code under a path the guard exempts or the scope excludes?"*
- **A measurement's summary was trusted over its raw capture.**
  - S2 recorded a ratified decision's `setsid` wrapper as measured, while its own
    capture file (the wrapped shell at PPID 1) showed `setsid` detaching. `/plan-phase`
    ratified the summary.
  - Only `/next-slice`'s ratified-method re-read caught it, at an S11 decision. That
    worked, but late.
  - `commands/plan-phase.md` §4: *"Verify feasibility claims against the codebase …
    quote what is actually there"*. A measurement slice's capture file is neither the
    codebase nor quoted.
  - Fix: extend the clause to *"and a measured claim against its raw capture, quoting
    the capture's line, not the slice's summary"*.

## 9. Ceremony the owner would trim

**Severity: low.** From the owner's *what would you delete* answer.

- **A separate PROJECT_INDEX docs commit after every slice.** There were 26 in the arc
  (`docs: PROJECT_INDEX — P04 Sn done; next up …`), each a status-line replacement.
  - `spec/SDLC.md` *Slice loop* step 12: *"… then commit the docs change. That rule
    carries a **budget of 25 added lines** for this commit"* (from
    `templates/SDLC.template.md`). `commands/end-slice.md` §9 has the same rule.
  - Fix: allow the index and backlog update to fold into the slice commit, keeping the
    docs-check on that commit.
- **`lenses:` lines are still paragraphs** (the Phase 03 retro's finding 8, not acted
  on upstream). Across 26 lines this arc, the median is 485 characters and the longest
  is 1,006.

---

## Not a finding (owner rulings)

- **S14a's build session was cleared before `/end-slice`**, and its RED record was
  rebuilt from `guard.log`. The owner ruled this an operator slip, not a kit gap.
- **The halt-4 fix has no `lenses:`/`mutation:`/`verify:` line.** This is covered by
  the Phase 03 retro's standing ruling.

## What worked well

Each catch is listed with its disposition.

- **Scope-halt splits.** Five splits kept every built slice at 23 REDs or fewer, and each
  half's scope is recorded in the phase spec. The owner protects this practice; finding
  4 asks the kit to make it a plan-time step rather than retire it.
- **Halt 4 against the real system.** Two paid real runs found what 1523 green tests,
  26 slice reviews and the stand-ins could not: the gate ran on the wrong Python (fixed
  in the halt-4 fix commit), and the coder had no task environment (fixed in S18). The
  second run was graded `resolved`. Open damage from these runs: two backlog entries
  (the coder's denied tool calls; a coder-named test file and contamination), routed
  to Phase 06.
- **The whole-arc review.** It found two ledger-unloadable paths and a decision gap
  across slice seams. **All three are still open**, as must-fix in Phase 05 (see
  finding 3). The unconsumed-artifact lens and standards pass added ten more backlog
  entries, all open.
- **The hash-verified scripted mutation runner.** All 26 records carry a `mutation:`
  line. Nine new-guard mutants survived on the first run, and all nine were resolved
  in the same commit: eight were pinned and seen to fail (S4, S7b, S10 twice, S13,
  S14a, S15, S16b), and one was redundant code and was removed (S4). S15-ci's run also
  found one pre-existing survivor, **open** in the backlog.
- **`/next-slice`'s ratified-method re-read** caught the `setsid` summary at an S11
  decision (finding 8) before it shipped.

## Step evidence

| Named step (`spec/SDLC.md`) | Evidence in window |
|---|---|
| Observed RED (*Slice loop* 4) | **ran**: 26/26 slice records carry `RED:` lines (280 in total). **Caught** a weakness of its own: collection errors were counted as REDs at 6 slices (finding 5) |
| Slice review, `diff-review` (7) | **caught**: 27 ledger dispatches. Every slice-review backlog entry in the window is tagged to a slice review or `diff-review` |
| Review lenses (7) | **caught**: a `lenses:` line on 26/26. Fixed in-slice, for example S13's JSON-escaped slice ID; the rest were deferred to the backlog |
| Mutation check (8) | **caught**: a line on 26/26, with 9 first-run survivors (8 pinned, 1 removed as redundant) and 1 pre-existing survivor open in the backlog. Sampled on S8b, S9, S14a and S14b, each stated. The `mutation-testing` **skill** has 0 ledger dispatches: the step ran through the scripted runner |
| Slice verification, `change-verify` (9) | **ran** on 22/26 (21 `ran (inline)`, 1 `ran (change-verify)`, 1 ledger dispatch). **Skipped** with a reason on 4. Its `not exercised:` halves named the halt-4 break three times, and nothing read them (finding 1) |
| Close-out record check (11) | **ran**: COMPLETE on 26/26, re-run at the retro. The halt-4 fix reads INCOMPLETE, per owner ruling |
| `docs-check` (12) | **ran** per the slice records. Not re-run over the window at the retro |
| CI on the pushed head (project rule, `CLAUDE.md`) | **caught**: S14a–S15 red, found late (finding 2). Fixed in S15-ci; the rule was added after it |
| Phase gate (*Phase end* 1) | **ran**: 1523/1, equal to the retro's run |
| Owner acceptance, halt 4 (2) | **caught**: 2 real runs; the halt-4 fix and S18; 8/8 items met |
| Whole-arc review + unconsumed-artifact lens (4) | **caught**: thirteen backlog entries. The review ran after acceptance (finding 3) |
| TDD guard, logging mode | **no step reads it**: 12 `VIOLATION` lines, 0 mentioned (finding 6) |
| Skill-activation ledger health | **alive**: 116 lines, 53 in the window (the owner's clone) |
| SDLC state log | 0 pauses, 0 offs |

## Suggested priority

| # | Change | File(s) | Effort |
|---|---|---|---|
| 1 | Gather the arc's `not exercised:` clauses into halt 4's list | `commands/end-phase.md` §3; `templates/SDLC.template.md` *Phase end* 2 | XS |
| 2 | Read CI after the push and at orient | `commands/end-slice.md` §10; `commands/next-slice.md` §1; `reference/GATE_RECIPES.md` | S |
| 5 | Narrow pytest's RED pattern; add a collection-error proof case | `reference/GATE_RECIPES.md`; `templates/tdd-guard-claude.template.py` proof; `templates/SDLC.template.md` | XS |
| 3 | Re-verdict or waive acceptance after a post-acceptance must-fix | `commands/end-phase.md` §5–§6; `templates/SDLC.template.md` *Phase end* | S |
| 6 | Count `VIOLATION` lines at slice close; "arm deny?" at phase close | `commands/end-slice.md` §1; `commands/end-phase.md` §7 | XS |
| 4 | Sizing proxy at planning; splits sanctioned at the scope halt | `commands/plan-phase.md` §5; `commands/next-slice.md` §2 | S |
| 7 | Extend the half-way variant to mypy `name-defined` | `reference/GATE_RECIPES.md`; `templates/claude-gate.template.sh` | S |
| 8 | Exempt-path and raw-capture checks at planning | `commands/plan-phase.md` §4 | XS |
| 9 | Fold the index commit into the slice commit; verdict-only `lenses:` | `commands/end-slice.md` §4, §9; `templates/SDLC.template.md` *Slice loop* 12 | XS |

## Cross-cutting theme

**The kit makes the session write down what it did not check, and then nothing reads
it.**
- `not exercised:` (1).
- "CI is authoritative" with no read of CI (2).
- The whole-arc review's findings on an accepted tree (3).
- Logging-mode `VIOLATION`s (6).

Each is a record or a promise with no consumer. The Phase 03 retro found that checks
fire only when a thing is written. This arc shows the matching gap on the output side:
**records are produced without a reader.** The unconsumed-artifact lens this kit
applies to code at the whole-arc review applies to the process's own evidence lines.
If only one thing is taken, take finding 1. It is the cheapest fix (one `git log` grep
at halt 4), and it would have moved this arc's two halt-4 breaks to the slices that
named them.
