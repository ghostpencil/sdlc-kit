# Changelog

Kit-scoped, semver-ish. Versions describe **the kit**, not any project that adopted it.
This file is repo documentation and is not shipped inside `sdlc-kit/`; the bundle carries
its version in `sdlc-kit/VERSION`.

An entry marked **[installable]** changes a file an adopted project holds
(`commands/**`, `skills/**`, `reference/REVIEW_LENSES.md`, and the templates copied
verbatim — `close-out.template.sh`, `sdlc-impact.template.py`,
`sdlc-cosmetic.template.py`, `sdlc-state.template.py` on both CLIs; `explore.agent.template.md` on Copilot;
`close-out-hook.template.json` where the backstop was accepted, until 0.38.0 retired it)
and therefore matters at update time. Entries marked **[adoption-only]** change the other templates or the
non-installed reference docs, which are read at `/sdlc-setup` time and never re-applied
to an already-adopted project; where one changes a project-owned file's template, the
update command's version note says what to carry over by hand.

## 0.47.0 — 2026-12-28

Calls out of the close-out, the suite only when it is owed, and what a slice took
written down (`FEATURE_PLAN.md` §115, §121–§124). After the trim the bench's record held
no cost lever above a few percent; this release takes the ones that were measured, and
fixes one guard defect the same record sized.

### Added
- **[installable]** **`sdlc-state.py brief [--base <sha>]`** prints `/end-slice`'s
  opening facts in one call: context, state, branch, tree, the diff against the slice
  base, the guard log's three counts for the slice, and the slice's `actual:` line.
  The counts were the session's own searches; they are now a script's.
- **[installable]** **`sdlc-state.py suite record|check`.** A green full-suite run is
  recorded against the working tree's identity; `check` reads `current` while the tree
  is the same outside its markdown files, and `owed` on any change or any doubt.
- **[installable]** **Slice actuals.** `/end-slice` writes `actual: <N> lines changed,
  <N> reds counted, <N>k context at close-out` under the slice's row in the phase
  spec. `/plan-phase` and `/next-slice` read those lines when they size a row.
- **[installable]** **`plan-check` prints a `parts` line**: for an item cited by part,
  its bold sub-labels beside the parts that cite it. A count for the owner at
  approval, not a verdict (sdlc-kit#28 finding 5, as triaged).
- **[installable]** **The gate hooks log what they refuse**, to
  `<git-dir>/sdlc-gate.log`, both dialects (sdlc-kit#28 finding 4). `/sdlc-retro`
  counts it by rule code (the command arrives by copy; the hooks' own change reaches
  an installed script through the update's walk-through). No exempt code was added.
- **[adoption-only]** **A format-in-place variant of the hook's lint slot**, opt-in and
  recorded like the other variants. The hook formats the file and says so on a
  `gate-note:` line, which both gate hooks now hand back with a pass. Probed first on
  both CLIs: the next edit of a rewritten file applies with no fresh read.

### Changed
- **[installable]** **The whole suite runs only when code changed since its last green
  run.** None at orient; a build runs its cycle's tests; `/end-slice` runs it once and
  records it; `/end-phase` step 2 asks `suite check` and skips the test step on
  `current`, quoting that line in place of a test count.
- **[installable]** **The close-out takes fewer calls.** `/end-slice` reads *Records*
  once; the licence and the state, the record check and `docs-check`, the docs commit
  and its check, and the push with the state, the CI list and the impact view each go
  in one call. The next backlog number is read from `docs-check`'s `highest id`.
- **[installable]** **A close-out's hand-back is written by exception.** The summary,
  then only the lines that are not clean, then one line naming the commits that hold
  the evidence. A slice hand-back ran 3,600 characters with four lines in 24 saying
  anything but clean. `/end-phase` follows the same rule and does not narrate between
  steps.
- **[installable]** **The size line costs in both directions**: adjacent small slice
  rows with no owner halt between them are merge candidates at `/plan-phase`.
- **[installable]** **The friction log counts a recurrence instead of narrating it**
  (`(×3, last S7)`), and a friction the project fixed itself closes as `routed to
  backlog #<N>` (sdlc-kit#28 finding 6).
- **[installable]** **A script handed to the owner at halt 4 is run once first**, and a
  contract entry is cited by its `(P<NN> D<M>)` tag, never a line number (sdlc-kit#28
  finding 7).
- **[adoption-only]** **The strict RED pattern's first red is named**: the import moved
  into the test body, which fails as a test and licenses the stub (sdlc-kit#28
  finding 3).

### Fixed
- **[adoption-only]** **The Claude TDD guard counted a background test launch as
  GREEN** (sdlc-kit#31). A launch reports success before the run has an outcome: one
  adopter's log held 82, and 10 of the 67 with a known end had failed. The guard now
  reads the result's `backgroundTaskId` — there whether the session asked for the
  background or the harness moved the run at the tool's timeout — counts nothing and
  says so. `/sdlc-update`'s hook walk-through carries it to an installed guard. The
  Copilot guard already refused such a run.

### Removed
- **[installable]** **Three transition readings left `/end-phase`** for
  `reference/UPDATE_NOTES.md`: the pre-0.42.0 history header, the stacked status lines
  the first close on 0.42.0 cleared, and the pre-0.43.1 graph switch wording.

## 0.46.0 — 2026-12-27

The trim (`FEATURE_PLAN.md` §109–§113). Three issues from the fourth adopter and 168
session transcripts said the same thing: the cost of a slice is the context every call
carries, not the checks. The four daily commands had grown ninefold since 0.2.0 with
nothing reading their size. A fresh-context close-out was trialled and failed its value
criterion (§111), so the saving is taken where the trial pointed: in what a close-out
call carries, and in how often it runs the suite.

### Changed
- **[installable]** **The four daily commands are shorter, and a budget keeps them so.**
  `end-slice.md` 48.5 → 33.6 KB, `next-slice.md` 18.7 → 15.3, `end-phase.md` 52.3 →
  47.4, `plan-phase.md` 20.4 → 18.4. Incident, version and retirement sentences are
  gone; they remain here, in the field reports and in `FEATURE_PLAN.md`.
  `tools/shipped-lint-check.py` holds each file to its trimmed size plus a tenth.
- **[installable]** **A command reads the section of `spec/SDLC.md` it names, never the
  file**, and `/next-slice` reads the index's bounded sections and the slice's own spec
  row with the items it cites, the rest by search.
- **[installable]** **The suite runs once per close-out.** `/end-slice` step 2 runs the
  gate's steps that run no tests; step 7 runs the whole gate once, on the tree it
  commits. Review and verification fixes are confirmed by a bare run of their tests.
- **[installable]** **The model lines.** `/next-slice` states the tier the policy
  records for slice work and says when the session is on another model. `/end-slice`
  stays on the build's model instead of asking for a switch up at the session's
  largest context.
- **[installable]** **One shape for a halt that sends work back** — at a slice's halt
  and at acceptance: the answer is recorded, the work becomes a slice row, the session
  finishes what is built, and `/end-phase` typed again asks halt 4 only for what the
  rework touched.

### Added
- **[installable]** **`sdlc-state.py license refactor|close-out "<step>"`** declares a
  TDD-guard licence. The hand-moved file keeps working; a headless session's shell
  cannot write under `.git/`, so there it could not be declared at all. Both guards'
  refusal text names the verb.
- **[installable]** **`sdlc-state.py context`** prints the session's context size on
  Claude Code, from the session's own transcript, and `not available` anywhere it
  cannot be read. `/next-slice` and `/end-slice` quote it.
- **[installable]** **The slice review in a fresh context, as a named route.** One
  read-only reviewer runs `diff-review`; the `lenses:` line opens `inline —` or
  `fresh —`.

### Fixed
- **[adoption-only]** **The Copilot TDD guard cleared its state at every sub-agent**
  (§110.2, a shipped defect nobody filed). A sub-agent's payloads
  carry their own `sessionId`; the guard read it as a new session and removed the
  parent's observed red, counted green and licences. The session is now
  `parentAgentId` where the payload has one, and the stop check stands down for such a
  payload. `/sdlc-update`'s hook walk-through carries it to an installed guard.

- **[installable]** **`change-verify` no longer says the gate has already run** — at a
  slice close the suite now runs after it.

### Removed
- **[installable]** *A ratified test is checked against the phase's own harness*
  (0.44.0): no catch in seven arcs (§112.5).

## 0.45.0 — 2026-12-03

"No behavior left unassigned" becomes a check that runs (`FEATURE_PLAN.md` §107, §108).
The rule was a sentence. Read against 49 adopter phase specs it was unmet in 26: 129
behaviors no slice row named, many mapped only through their decisions, which is how a
behavior's clauses went unbuilt behind sixteen clean slice reviews. Plus three held
items.

### Added
- **[installable]** **The close-out checker's `plan-check <spec>` mode.** `/plan-phase`
  step 6 runs it before the approval hand-back, using the recorded close-out invocation
  with `plan-check <spec>` in place of `check`. Every `**D<n>**` / `**B<n>**` item
  under *Owner Decisions* and *Behaviors* must be named in *Slices*, either on a slice row
  or on a closing `Not built by a slice:` line with its reason. Ranges name every id in
  them. Exit 0 `OK`, 1 `UNCITED` (the ids and the remedy), 2 `CANNOT CHECK`. It checks
  items, never clauses. Nothing new is proven at setup: it runs the interpreter the
  close-out note already proved.
- **[installable]** **Cite-or-say, and citation by part** (`plan-phase.md`,
  `SDLC.template.md`). A behavior is cited by its own id, since citing its decisions no
  longer counts. An item whose observable clauses land on different slices is cited by
  part, as in `D15 (parse)` on one slice and `D15 (shown)` on another, and the approval
  summary lists each split for the owner. `diff-review`'s *Cited decisions* quotes the
  cited part.

### Fixed
- **[installable]** The cosmetic classifier, given a TypeScript that resolves with no
  compiler API (7.x), now answers cannot-tell with a reason naming its version. It used
  to say "did not resolve", which was false. Its support statement names 5.x and 6.x.
- **[installable]** `/sdlc-update`'s 0.44.0 *quotes its evidence* fold marker is
  longer. The old one matched rules that only mention evidence.

## 0.44.1 — 2026-12-03

What the first 0.44.0 update ran into (`FEATURE_PLAN.md` §105.8, §106). Text only, in
one installable command; no adopter update is owed for it, and the three still owed
0.44.0 take it in the same run.

### Fixed
- **[installable]** **A hook proof run by `/sdlc-update` between arcs proved nothing.**
  The hooks stand down while the SDLC state reads `off` or `paused`, and an update
  usually runs between arcs. The walk-through's step 4 now reads the state first, sets
  `phase` for the proof, and writes the word it read back afterward, pass or fail. It
  names the two verbs that do not work here: `on` refuses where no stage was saved,
  and `off --force` over the proof's `phase` keeps a stage the project was never in.
  Both were what the fourth adopter's run found. The README's update procedure says
  the same.
- **[installable]** The 0.44.0 note now says why the `collection-error red signal:`
  clause is written under the strict RED pattern too: its count reads `0` there by
  construction (as setup and `GATE_RECIPES.md` already state), and a count above `0`
  means the pattern stopped refusing those runs.
- `tools/cosmetic-check.py`: a mutant that drops the Java cache entry crashed the
  half-written-entry case, and the crash discarded the three cases that had already
  caught it, so it read as SURVIVED. That case is now a failing case, not a crash
  (344 cases, 20 mutations).

## 0.44.0 — 2026-12-02

The fourth adopter's first four arcs (`sdlc-kit#23`–`#26`, `FEATURE_PLAN.md` §103) and
the clock reading over thirteen arcs (§104), built together (§105). Text, two recipe
blocks and one adapter change; no new hook, no new halt. An adopter update is owed: it
puts three recipe choices to the owner and rewords one switch line.

### Added
- **[installable]** **The slice close reads the guard's log.** `/end-slice` step 1
  counts the `VIOLATION` lines for the slice — production writes a guard in logging
  mode records and never speaks — and, where the guard note names a collection-error
  signal, the reds that carried it. Both are stated at step 10. One adopter's log held
  26 violations no command had ever opened; 59 of its 579 red-to-green episodes reached
  green on collection errors alone.
- **[installable]** **The phase close asks whether to arm deny.** `/end-phase` step 7
  states `guard mode: logging since <date>, N violations this arc — arm deny?` — the
  occasion setup promised for reading the log.
- **[installable]** **CI is read at slice close and at orient.** `/end-slice` step 10
  and `/next-slice` step 1, three outcomes: green, red (the next slice's first work),
  or `CI not observed`, never rendered green. The measured `gh` shape and the
  `--branch … --commit` form that read a green head as unobserved are in
  `GATE_RECIPES.md` (*Reading CI for a pushed head*).
- **[installable]** **Halt 4's list carries the arc's `not exercised:` clauses**,
  grouped by dependency (`/end-phase` step 3). Seventeen slices of one arc deferred the
  same real dependency to acceptance and nothing carried it there.
- **[installable]** **The merge halt carries the acceptance delta.** Where the
  whole-arc review's fixes touched the acceptance surface or amended a ratified
  decision, each touched checklist item takes a fresh verdict or a recorded
  `acceptance delta waived — <reason>`, inside halt 5. A must-fix deferred past the
  merge carries its operating restriction on its own line.
- **[installable]** **`/next-slice` searches the backlog for its own slice ID** and
  names a split at the scope halt, the halves recorded in the phase spec.
- **[installable]** **`/plan-phase`** reports a size line per slice (no bound), asks
  whether the phase puts production code under an exempt path, checks a ratified test
  against the phase's own harness decisions, and quotes a probe's output for any
  decision that rests on an external tool.
- **[installable]** **A delegated acceptance has a recorded form** — `met — agent-run
  at owner's request (<date>)` — and the owner's command at halt 4 is one line that
  writes its own transcript.
- **[adoption-only]** **Three recipe choices leave a dated *Records* line**: the
  half-way lint variant (shipped in 0.35.0 with no record of the offer), a new opt-in
  Python typecheck block, and pytest's RED pattern — default or strict, with what each
  admits. `/sdlc-update` asks each where the line is absent.
- **[adoption-only]** **The opt-in Python typecheck block** runs mypy with
  `name-defined` disabled and returns a test file's type errors as the hook's
  non-blocking note; a mypy that could not run still blocks. `tools/gate-hook-check.py`:
  8 new checks in each dialect body under each parser, and four deliberate breaks of
  the block each caught.

### Changed
- **[installable]** **The impact adapter reads the graph's own build commit.** Where
  `meta.json` and `knowledge-graph.json` record different commits the freshness line
  names both and reads `may be stale`; one adoption's view read `current` over a graph
  thirty commits behind. `tools/impact-check.py`: 4 new cases, 3 new mutations — 47
  cases, 57 mutations, all caught.
- **[installable]** **The phase-end graph step reports and never rebuilds.**
  `full-rebuild: needed` marks `OWNER: /understand --full`; in twenty-two arcs the step
  had never run the rebuild its text said it ran. The switch line reads
  `Graph refresh: phase-end coverage-report on`; `/end-phase` reads the old wording too.
- **[installable]** **`docs-check` lines are quoted in full only when not `OK` or
  `within`**; the three verdict words are stated otherwise (84 runs on one adopter,
  none reading anything else). The docs commit stays separate.
- **[installable]** **A Runtime Convention violation is never deferred as style** — it
  joins the ratified-decision override in `/end-slice` step 4, `/end-phase` step 7 and
  halt 3.
- **[installable]** The `lenses:` line holds each verdict and its anchor only; the
  second old-value search leaves `search again: N values, …` in the phase-close commit
  body; `gh pr merge` deletes the arc branch unless the owner says keep; a run that
  dies of an interrupt escaping the runner is named as not a red; `change-verify` names
  the console-encoding gap as a path the product takes when piped.

### Fixed
- **[installable]** `/next-slice` step 4 and `GATE_RECIPES.md` said providers-first
  ordering "costs nothing in any language". It does not reach an import and its use in
  one file; both now say so and point at the opt-in variants.

## 0.43.1 — 2026-11-28

What the three 0.43.0 updates ran into (`FEATURE_PLAN.md` §101.9). Every adopter is on
0.43.0; this release changes what their next update does and closes one hazard in the
checker.

### Fixed
- **[installable]** **A closing marker off an entry's numbered line is reported.**
  Every adopter's entries wrap (TFit's 250 take 1,229 lines), and `docs-check` reads the
  marker only on the numbered line, so an entry closed on a continuation line counted
  open and never retired. The `backlog:` line now reads `MISPLACED` naming the entry; a
  heading ends an entry. `tools/close-out-check.py`: 3 new docs cases, 3 new mutations,
  all caught; none of the three adopters' backlogs reads anything but `OK`.
- **[adoption-only]** **An entry may wrap.** `BACKLOG.template.md` and *Bookkeeping
  rules* said an entry "is one line", which no adopter's entries are and TFit's could
  not be without losing their structure. An entry now *starts* on a line with its
  number and closes on that line; `/end-slice` and `/end-phase` say the same.
- **[installable]** **`Fold marker answered:` lines leave *Records*.** Only
  `/sdlc-update` reads them, and ten of them put TFit's *Records*, which every slice
  loads, over its budget. They live in `spec/PROJECT_INDEX_HISTORY.md` under *Fold
  markers answered*; the 0.43.1 note moves existing ones under the move check.
- **[installable]** **The marker search folds line breaks.** Seven rules TFit held, and
  two at ai-news, read as absent because a hard wrap split the phrase.
- **[installable]** The 0.43.0 note now says what to do with a non-entry line in the
  old backlog section (chainmail's "New entries continue at 19" read `UNNUMBERED`),
  that the move's commit reads `docs budget: OVER` once, and that a comment matching an
  older release's template, or setup's rewording of a placeholder inside it, is still
  the kit's to remove. The hook walk-through's syntax check for a `.py` parses without
  writing a `__pycache__`.
- **From the release review:** the marker search reads the marker from a file (seven
  markers hold a `'`) and folds tabs and CRs too; three 0.43.1 marker rows; setup's
  Existing mode seeds entries in the new shape; the history file's header, `/end-phase`
  and `CLAUDE.template.md`'s row name `/sdlc-update` as a reader; the answered-marker
  move is put to the owner; and a closed entry quoting another's marker in its detail
  no longer reads `MISPLACED` (a fourth mutation, caught).

## 0.43.0 — 2026-11-28

Three held designs, built together (`FEATURE_PLAN.md` §100). An adopter update is owed
for this one: it moves the backlog and hands over rules two adopters never held.

### Changed
- **[installable]** **The deferred backlog is `spec/BACKLOG.md`, a file of its own.** A
  slice reads the index whole, and one adopter's backlog was 173 KB of what it read.
  `/plan-phase`, `/end-phase` and `/sdlc-retro` read the file; a slice working an entry
  reads that entry by number; `/end-slice` appends to it and searches it. The index
  carries no backlog section, no count and no highest number. New template
  `BACKLOG.template.md`, placeholder-free.
- **[installable]** **An entry starts with its number, and `docs-check` reads it.** The
  observer prints a third line, `backlog:` — open entries, the highest number over the
  backlog and the history file, and any number used twice or entry written without
  one. This replaces the `sort | uniq -d` sentence, which three adopters with three
  entry shapes could not run the same way. The 25-line budget now sums the index and
  the backlog. Log-only, as before. `tools/close-out-check.py`: 8 new docs cases and 15
  new mutations, all caught.
- **[adoption-only]** **A template comment is setup's instruction, and setup deletes
  it.** Each is tagged `<!-- SETUP:`; setup's close-out asserts none is left. The rules
  that had lived only in comments are body text: in the index (the *Agent CLI* line,
  the section rules, the friction log's shape), in *Records* (a declined control keeps
  its dated line, the approved-libraries and model-pin records are claim-only), in the
  product contract (the entry grammar), in `TESTING.md` and in `CLAUDE.md`. The index
  template falls from 10,100 bytes to 4,672. `/sdlc-update` hands the body text to a
  project that never held it and offers a project that kept the comments their removal.
- **[installable]** **`/sdlc-update` skips a template hunk that lies wholly inside a
  `SETUP:` comment**, and says how many it skipped.
- **[installable]** **The marker table starts at the first release.** 24 rows for rules
  the process template had at 0.14.1 and still has, six for this release, and three
  markers moved with reworded rules: 81 rows, from 51.

### Fixed in the release `/kit-check` (`FEATURE_PLAN.md` §101.7)
- **[installable]** **A renumbered backlog entry keeps its old number as `(was N)` in
  its own text**, the shape `BACKLOG.template.md` now states. "Leave a pointer at the
  old number" had no shape, and any line starting with the old number is an entry, so
  the prescribed fix could never clear `DUPLICATE`. The checker's message, `/end-slice`
  (twice) and `/end-phase` say the same; a new docs case proves the fix reads `OK`.
- **[installable]** `/end-slice`'s hand-back quotes all three `docs-check` lines, not
  "both". `/sdlc-retro` cites and commits `spec/BACKLOG.md` with the index. Setup's
  Existing mode looks for a `BACKLOG.md` at step 1 and puts the collision at step 2,
  before the feedback halt, not at generation; its comment check also counts `-->`,
  since the tag grep sees only a comment's first line. The 0.43.0 fold marker for the
  backlog no longer nests backticks.
- **[adoption-only]** *Records* says where a declined re-derive and a `Fold marker
  answered:` line go; `/sdlc-update` pointed at a placement only the deleted comment
  had stated. The root README lists `spec/BACKLOG.md` as project-owned and carries the
  SETUP-hunk exception for a project that kept its comments.

## 0.42.1 — 2026-11-28

What the first three updates to 0.42.0 ran into (`FEATURE_PLAN.md` §99). No adopter
needs an update for this release alone; it changes what the next update does.

### Fixed
- **[installable]** **`/sdlc-update` copies the two offered skills only where a project
  has them.** "Each skills directory" installed the Python-only `python-pro/` and
  `hypothesis-tests/` into a Java project. The four skills setup always installs are
  still copied unconditionally. A non-Python project holding either offered skill is
  told so and offered the removal.
- **[installable]** **The move check reads the moved text back.** A superseded note is
  often a span inside a longer line, so comparing removed lines with added ones failed
  on a correct move. `/end-phase` and `/sdlc-update` now say: each moved piece, read
  back from the history file, is one byte-for-byte span of the last commit's copy of
  the file it left, and is gone from the working file.
- **[installable]** **The 0.42.0 note names what is carried before a note moves** — a
  catch with its reach note onto the row's current record, a ratification or decision
  to its home — each shown as its own hunk. The write exception said "nothing
  rewritten" while the rule beside it required the carry.
- **[installable]** **Two marker rows from 0.9.0** join `/sdlc-update`'s table: an
  inert-ship claim quotes the production artifact, and each consequence names the
  lever that disables it alone.
- **[installable]** **A long friction log may be shown in groups**, each with its count
  and one member quoted, the counts summing to the stated total.

### Changed
- **[adoption-only]** **The TDD guards' compound-command message says a `;`, `&` or
  `|` inside quotes counts too.** The behavior is unchanged and is by design: stripping
  quotes safely needs a shell tokenizer, and a wrong strip records a false GREEN.
  `SDLC.template.md`'s guard note says "quoted or not" in its one list of rules.
- **[adoption-only]** `SDLC.template.md` states the move check beside the rule it
  guards. `CLAUDE.template.md`: a missing full stop.

Not in this release: removing template comments from instantiated files. It was built
and withdrawn by the release pass — about a dozen template comments are standing rules
with later readers, not notes to setup (`FEATURE_PLAN.md` §99.7).

## 0.42.0 — 2026-11-28

Issues #21 and #22 from the first adopter (`FEATURE_PLAN.md` §97): the files every
session loads grew at every close and no step shortened them. The index reached 469 KB
and `CLAUDE.md` 177 KB there; the triage found `spec/SDLC.md` *Records* growing the same
way on all three adopters, on both CLIs. Every change here is the same on Claude Code
and Copilot CLI.

### Changed
- **[installable]** **A close replaces current text instead of stacking it.**
  `/end-slice` rewrites the one status line; `/end-phase` rewrites the Phase section
  and START HERE and no longer leaves "a short paragraph" per closed phase. What a
  close replaces moves verbatim to `spec/PROJECT_INDEX_HISTORY.md` under a
  `## Superseded at …` heading. Before a status line is replaced, anything it says is
  owed gets a backlog number.
- **[installable]** **A *Records* row holds the current record.** The note a phase
  close or a kit update supersedes on a row moves to the history file in the same
  commit. `/sdlc-update` keeps one re-derive record per script, not one per update.
- **[installable]** **`docs-check` reports bytes.** The close-out checker's log-only
  mode prints a second line, `loaded size:`, with the size of the index, the
  instruction files together (`CLAUDE.md`, `AGENTS.md`,
  `.github/copilot-instructions.md`) and *Records*, against 64,000, 40,000 and 40,000
  bytes. `/end-phase` now runs the mode too. One adopter's log read OK 336 times in
  339 on the line budget while its index went from 165 KB to 460 KB.
  `tools/close-out-check.py` gains 9 cases and 11 mutations (44 cases, 28 mutations).
- **[installable]** **One spec-loading row covers every phase appendix.**
  `/plan-phase` no longer adds a `CLAUDE.md` row per `PHASE_NN_<SLUG>_NOTES.md`.
- **[installable]** **The backlog's next number is taken over the index and its
  history file**, so the highest entry retiring cannot hand its number to the next
  append.
- **[installable]** **`/sdlc-retro` searches the history file instead of loading
  it.** One adopter's is 544 KB.
- **[installable]** **A Phase History row is named:** phase, title, PR, merge date,
  and in Notes the deploy outcome, anything the deploy turned on, and one clause.
- **[adoption-only]** `CLAUDE.template.md` gains the appendix row and a bullet saying
  the file holds only what every session needs, with task detail in its own file
  behind a plain-path pointer. `SDLC.template.md` and `PROJECT_INDEX.template.md`
  carry the rules above. `reference/COPILOT.md` records which instruction files the
  observer sums and why. The update note says what to carry over by hand, including
  the one-time moves of text already stacked.

## 0.41.0 — 2026-11-21

The twelfth and thirteenth field reports and one issue, all from the first adopter
(`FEATURE_PLAN.md` §93), and the clock reading over that adopter's twenty-one unread arcs
(§94). Two controls are retired on their own terms, one question becomes a lens, and the
shell-write detector stops missing the route it was built for.

### Removed
- **[installable]** **The slice-end graph refresh.** `/end-slice` no longer refreshes the
  architecture graph, `sdlc-impact.py` loses its `refresh-check` mode, and the
  `Graph refresh:` line keeps only its phase-end half. No adopter ever saw the reading
  the rule was written for; one ran twenty-one arcs without the refresh running once.
  `tools/impact-check.py` drops five cases and four mutations with the mode (43 cases,
  54 mutations).
- **[installable]** **The docs-only slice's verification form.** Seven runs on two
  adopters found no broken command or path. A docs-only slice now records
  `verify: skipped — docs-only slice`.

### Added
- **[installable]** **The *test-double fidelity* lens** (`REVIEW_LENSES.md`), triggered
  when a slice adds or changes a fake, stub, fixture or harness method. It asks where a
  double's answers come from: one derived from the code under test agrees with the code's
  bug. The untriggered doubles question in `/end-slice` step 4 is deleted; it had been
  asked of both doubles behind the adopter's two worst escapes, and both passed as it was
  worded.
- **[installable]** **`/plan-phase`'s consequence sweep asks what a verification writes,
  and where**, of every named verification and every acceptance step that runs a
  command; `/end-phase` step 3 runs an arc that reaches production state for real — a dry
  run is not it — and asks the same question first.
- **[installable]** **`/end-phase` step 7 searches again for superseded values as its
  last check.** The search ran before the bullets that write new numbers, so a stale
  second home was found one arc late, three times on one adoption.
- **[installable]** **`diff-review` reads the decisions a slice cites** and quotes their
  wording beside what was built.
- **[installable]** Smaller: the stated-skip friction line is written once per reason per
  arc; the retro offer quotes the friction log's open count and oldest open date; the
  `verify:` line says `ran (change-verify)` or `ran (inline)`; `/end-slice` step 9
  asserts backlog numbers are unique; `/next-slice` step 4 says a corrected manufactured
  red is its own red–green pair.

### Fixed
- **[adoption-only]** **Both TDD guards report a shell-written file that was then touched
  through the editor.** The 0.36.0 detector skipped every path a pre-write had seen, so
  a test written by heredoc and edited once was never reported: one adoption's log shows
  one report against seven such writes. The guards now ask at a file's first editor
  write and name the file in the stop report, once. An editor write made under a pause is
  recorded as seen, so it no longer reads as a shell write after the resume. Six new
  cases in the Claude suite, five in the shell suite, two mutations in each; both exit 0
  (57 and 64 mutations caught). The guards are project-owned, so the
  fix arrives through `/sdlc-update`'s walk-through.
- **[adoption-only]** `TESTING.template.md`: a double's answers come from the real
  system, and one test goes past the next width boundary of any identifier the code
  orders or parses. `GATE_RECIPES.md`: pytest's `--tb=no` prints no report header, so
  `--tb=line` is the quiet form that counts as a red.

### Held
- A shell pre-tool check that blocks code writes (one arc behind the detector fix), the
  plan-time clause-by-clause map of behaviors to exit criteria (its own design section),
  and a plan-time prompt for data boundaries. IMPACT and the phase-end coverage check
  are kept for one more reading on condition that the adopter's graph is rebuilt first.

## 0.40.1 — 2026-11-02

One fix, found by the TFit 0.40.0 update (`FEATURE_PLAN.md` §92).

### Fixed
- **[adoption-only]** **`claude-gate.template.sh` and `copilot-hook.template.sh` honor
  a CRLF-ended state word.** Both read the first line of `<git-dir>/sdlc-state` raw, so a
  file hand-edited in a Windows editor held `paused\r` or `off\r`, which the stand-down
  `case` did not match: the gate hook kept checking while the TDD guards stood down. Each
  gains `st=${st%[[:cntrl:]]}` after the read, a parameter expansion with no fork.
  `tools/gate-hook-check.py` adds three cases per body (`off` and `paused` ended by CRLF
  stand down; `offx` still gates) and one mutation that removes the strip, caught on both
  bodies. Both gate scripts are project-owned, so the fix arrives through
  `/sdlc-update`'s walk-through; `sdlc-state.py` writes LF, so only hand edits were
  affected.

## 0.40.0 — 2026-10-24

The proof-suite speed batch (`FEATURE_PLAN.md` §90), owner-directed 2026-10-24: the
kit's slowest proof took ~29 minutes and said nothing about its progress while it ran.

### Changed
- **[adoption-only]** **`tdd-guard.template.sh` — the Copilot TDD guard's hot paths
  fork a fraction of the processes they did.** The per-call string work (timestamp,
  quote-blanked probe and its leading words, lowercased roots and paths) moves into the
  JSON parser the guard runs anyway; the parser reads stdin itself and keeps a payload
  copy for the cosmetic classifier (`.git/sdlc-tdd/.payload`, emptied at exit); markers
  are written by redirection; messages reach the parser through the environment; the
  state word forks `tr` only for a form the file is not written in; `jr`'s `tr -d '\r'`
  goes, both parsers writing LF bytes, and a mutation proves the cases see a CR.
  Pre-write 0.75 s → 0.21 s, a non-test shell command ~0.2 s, a RED 0.27 s (kit bench,
  both dialects). On Git Bash the roots are excluded from MSYS's environment path
  rewriting (`MSYS2_ENV_CONV_EXCL=SDLC_C`): the suite found that rewriting making the
  second root candidate's proof vacuous. Arrives through `/sdlc-update`'s walk-through
  (a project-owned script); its 0.40.0 note says what an adopter may notice.
- **`tools/tdd-guard-check.py` runs in under 5 minutes and tells the time.** The
  scenario is marked into 47 segments at its existing restart points; the unit passes
  trace which guard lines each segment executes; each mutation runs the covering
  segments first and the whole suite only if none fails (a `case` pattern the trace
  never names is charged to its traced neighbours), so no mutation is reported caught or
  survived on less evidence than before. Git fixtures are built only for segments that
  run; the mtime sleeps are `os.utime` backdating. Every progress line carries the wall
  clock and elapsed time, each mutation its own duration and how it was aimed, and the
  pass ends with a work/mean line. Measured 2026-10-24: 279 s end to end at
  `TDDGUARD_JOBS=8` (unit passes 74 s; 62 mutations, mean 21 s), from ~29 minutes; 407 s
  at 4, 288 s at 16. Seven mutations re-anchored to the new template text, one replaced
  (the text-mode read it mutated is gone; an 8-bit round trip of the message takes its
  place) and the CRLF one added.
- `/kit-check`'s cost paragraph states the new timings.
- **[installable]** **The SDLC state is any caller's switch** (`FEATURE_PLAN.md` §91,
  reversing 0.39.0's owner-act rule on the owner's field reading): the session's agent
  or a harness may `pause`, `resume` and `off` the state with a reason — `off` now
  requires one, like `pause` — and `--by owner|agent|harness|<command>` is logged beside
  it; an in-flight `off` keeps and logs the stage it abandoned, and `on` (or `resume`)
  brings the hooks back to it — whoever paused or turned the state off can bring it
  back. The helper, `/sdlc` and
  `/sdlc-retro` (a new reading of `sdlc-state.log`: pauses by caller, reasons,
  durations, unguarded writes under each) arrive by copy; **[adoption-only]**
  `SDLC.template.md` *Shape* and `CLAUDE.template.md`'s Always-Active bullet state the
  new rule, and the update note says to fold 0.40.0's wording. The deny message still
  names only the TDD path and the licence.
- `tools/sdlc-state-check.py` gains the reason-required `off`, the recorded caller for
  pause and resume, and the in-flight log line; two mutations added (an `off` that needs
  no reason, an `off` that forgets the stage it abandoned).
## 0.39.0 — 2026-10-24

An SDLC state the hooks read before they act (`FEATURE_PLAN.md` §89, owner-raised
2026-10-24 on the recurring complaint that the kit's hooks fire when the process is not
in force; ruled §89.14, built as §89.16). One file, `<git-dir>/sdlc-state`, says where
the process stands — `off`, `phase`, `slice`, `close-out`, `phase-end` or `paused` —
and both TDD guards and both edit-time gate hooks stand down on `off` and `paused` and
guard on anything else, an absent file included.

### Added
- **[installable]** **`.github/hooks/sdlc-state.py`**, the fifth kit-owned hook file
  (from `templates/sdlc-state.template.py`, verbatim, both CLIs): `status`, `set`,
  `pause`, `resume`, `off`. It owns the file's format, the git-directory resolution (a
  linked worktree's included), the transition log `<git-dir>/sdlc-state.log`, and the
  status block, which reads the TDD leg from the guard's own state rather than restating
  it and shows the index's Phase line beside the state, so a disagreement is seen. It
  fails closed, as a command step does.
- **[installable]** **`/sdlc`** (`commands/sdlc.md`; `.github/skills/sdlc/SKILL.md` on
  Copilot), the eighth command: `status | pause <reason> | resume | off`, a thin wrapper
  over the helper. Pausing is an owner act: a session never pauses or turns the state
  off on its own; a denied write takes the TDD path or declares a licence.
- `tools/sdlc-state-check.py`: 36 cases, 10 mutations. `tools/gate-hook-check.py` gains
  a mutation pass of its own; it, `tools/tdd-guard-check.py` and
  `tools/tdd-guard-claude-check.py` each gain the four stand-down cases (absent guards,
  `off` stands down silently, `paused` logs the unguarded write, an unknown word guards)
  and two mutations each (the stand-down removed; widened to an absent file).

### Changed
- **[adoption-only]** **The four hook bodies read the state first** —
  `tdd-guard.template.sh`, `tdd-guard-claude.template.py`, `claude-gate.template.sh`,
  `copilot-hook.template.sh` — before anything that costs a process. `off` or `paused`:
  no state write, no output, exit 0; a `paused` production write is logged (`paused:
  unguarded production write: <path>`), never charged. The guards speak the state once
  per session — `paused` with its reason and the stage `/sdlc resume` re-enters, an
  absent file as `no SDLC state file - guards active by default`; `off` is silent. An
  unreadable or unrecognized state guards, so a typo never disarms. The bodies are
  project-owned, so this reaches an adopted project only through `/sdlc-update`'s
  walk-through.
- **[installable]** The daily commands write the state at the steps `spec/SDLC.md` names:
  `/plan-phase` `phase`, `/next-slice` `slice`, `/end-slice` `close-out` then `phase`,
  `/end-phase` `phase-end` then `off`. `/end-slice` step 1 reads before it writes and
  reports the `paused: unguarded production write` lines in the slice's window;
  `/end-phase`'s reconcile pass gains the row `recorded <index Phase line> / measured
  <state>`.
- **[adoption-only]** `SDLC.template.md` carries the canonical statement under *Shape*
  (the states, the file, the hand-edit sanction, the owner-act rule) and the fifth
  reconcile subject; `CLAUDE.template.md` *Always-Active Rules* gains the owner-act
  bullet; `GATE_RECIPES.md` records the hook rule and its negative cases.
- **[installable]** `/sdlc-setup` installs the helper and writes the initial state (`off`
  in New mode; from the index in Existing mode). `/sdlc-update` carries the 0.39.0 note:
  the helper and `/sdlc` arrive by copy, the initial state is written from the index with
  the owner's confirmation, the hook bodies only through the walk-through, and what an
  adopter who declines keeps — guards that fire exactly as today beside a file nothing
  reads.
- Found by the proofs and fixed before release: the gate hooks' state read leaked a "No
  such file" line on stderr when `.git` was absent (redirection order; eleven existing
  gate cases caught it), and the helper now prints UTF-8, since a Windows console code
  page crashed `status` on an index line.

## 0.38.1 — 2026-10-23

Two defects the adopter updates to 0.38.0 found (`FEATURE_PLAN.md` §88.7).

### Fixed
- **[adoption-only]** **`CLAUDE.template.md`'s secrets sentence asserted a project fact.**
  As 0.38.0 shipped it, it said "the secret-scanning rules below", which is false
  wherever the conventions name none: two of three adopters, measured. It now says a rule
  the project adopts is named below, and that secrets are unreviewed where none is.
  `/sdlc-update`'s 0.38.0 note says to check which is true before folding.
- Prose lines that 0.38.0 added past the 90-column wrap were rewrapped in the commands,
  `diff-review` and the root README. Wording is unchanged (`git diff --word-diff` is
  empty). `SDLC.template.md` is deliberately left as shipped: the adopters folded it
  verbatim, and a whitespace hunk would churn their next update.

## 0.38.0 — 2026-10-23

Three controls retired on their own pre-registered clocks (`FEATURE_PLAN.md` §87, the
first reading of four field arcs across two adopters; rulings §87.6–§87.7, built as
§88). Each was given two field arcs to show a catch. None did, and two failed by their
stated failure condition.

### Removed
- **[installable]** **`change-simplify`, the post-green quality pass.** Its final clock's
  failure condition fired in two arcs: a duplication the pass had searched past was first
  caught by `diff-review` or the whole-arc review (TFit Phase 12 S4; chainmail Phase 01
  S6 and S3). `skills/change-simplify/` is gone. `/end-slice` step 3 keeps its number
  and is now only the close-out licence declaration. The record drops `quality:` and
  becomes four keys. The checker ignores a `quality:` line, so older commits still read
  COMPLETE.
- **[installable]** **The close-out stop-time backstop (`stop-check`).** In five field
  arcs it flagged no slice commit missing its record, logged five false candidates, and
  usually found nothing to inspect, because adopters push every slice as soon as it is
  committed. `close-out-hook.template.json` and the Claude `Stop` block are gone, and
  setup no longer offers it. The mode stays as a silent `exit 0`, so a launcher an older
  install left behind cannot block a stop.
- **[installable]** **The `secrets and exposure` review lens.** Fifteen applications
  across two clock arcs, no catch. Its linter rules stay in `GATE_RECIPES.md`'s
  lens↔rule map. `CLAUDE.template.md`'s *Runtime Conventions* enforcement line is
  re-pointed **[adoption-only]**.

### Changed
- **[installable]** `/sdlc-update` carries the 0.38.0 note. It covers the two removals
  through its removal clause (the fourth instance), the Claude `Stop` block to remove by
  hand, the `spec/SDLC.md` fold that must happen in the same update, and the `CLAUDE.md`
  re-point. Its every-update hook-record check now reads two offers, not three.
- **[adoption-only]** `SDLC.template.md` slice-loop step 6 is the close-out licence step.
  The docs-only skip, the commit record and the record check drop `quality:`. The
  close-out note no longer records a backstop.
- **[installable]** **`diff-review`'s structural-smell baseline applies always**, beneath
  the project's documented standards, which win where the two meet. It used to apply only
  where no standard existed, and every adopted project has one, so its duplication row,
  now the kit's only reuse control at slice level, read as dead.
- **[installable]** The retired lens's trigger clause is removed from `/end-slice` step 4
  and the template's step 7 lens list **[adoption-only]**.
- Proof suites: `tools/close-out-check.py` loses its stop pass. It gains cases pinning
  that a pre-0.38.0 `quality:` line is ignored (single, doubled and empty), and that the
  retired mode stays silent; 17 mutations, all caught. The behavioral root-anchor case
  for Claude launchers moves to `tools/skill-ledger-check.py`. It was seen to fail,
  exit 127, with the anchor removed.

## 0.37.1 — 2026-10-23

The coverage floor is recorded as the control it already was (`FEATURE_PLAN.md`
§86.9, ruled 2026-10-23). Its proof was mandatory, and its evidence went nowhere.

### Changed
- **[adoption-only]** **The floor's *Records* row carries its catch and a reach note**
  (`SDLC.template.md`, the row comment and *Coverage floor*). The prove-it-fires run's
  failing line is recorded by name, with the command or CI job it failed in, and the
  row says whether a run has fallen below the floor on its own. Setup's Existing-mode
  wiring check now proves by watching the floor fail, and records the same.
- **[installable]** **`/end-phase` records the catch when it first establishes a floor**,
  and re-proves a row that reads `catch not recorded`. `/sdlc-update`'s 0.37.1 note asks
  an adopted project to fold the rule without re-proving anything; the next phase close
  does that.
- **[adoption-only]** `PROJECT_INDEX.template.md`'s mid-feature (BUILD) status variant
  gains the gate-baseline and coverage-floor pointer lines the other variants carry.

## 0.37.0 — 2026-10-23

The pre-release sanity pass's remainder (`FEATURE_PLAN.md` §86, ruled 2026-10-23). One
offered skill leaves the kit, and three numbers and lists that lived in two places now
live in one. The update notes for 0.14.0–0.31.3 move out of `/sdlc-update` into a
reference file. The README stops restating any of them.

### Removed
- **[installable]** **The optional `tdd-guide/` skill** (`skills/tdd-guide/`, setup's
  offer, its `SKILLS.md` rows and its `THIRD_PARTY_NOTICES.md` attribution). Its model is
  test generation and coverage analysis, not the one-failing-test-first order the `tdd`
  skill and both guards enforce. All three adopters installed it, and none of their skill
  ledgers ever recorded an activation. `/sdlc-update` removes an unchanged copy by its
  removal clause; a drifted one goes to the owner. The kit now has seven skills, four
  vendored and three kit-written.
- **[adoption-only]** **The README's copy of every per-release update note**, about 500
  lines. Each note restated the command's, and one had gone stale (the 0.31.0 claim fixed
  in `405a3aa`). The README keeps the procedure and points at the notes' one home.

### Changed
- **[installable]** **`/sdlc-update`'s notes for 0.14.0 through 0.31.3 move to
  `reference/UPDATE_NOTES.md`** (new, about 600 lines, shipped and not installed). Every
  known adopter is past them. A project crossing a pre-0.32.0 version reads the file from
  the target clone, and step 5 says so in one bullet.
- **[adoption-only]** **The coverage floor's index line is a pointer**
  (`PROJECT_INDEX.template.md`, `SDLC.template.md` *Coverage floor*). The floor had three
  homes against the template's own one-number-one-home rule. `/end-phase` now asserts
  `spec/SDLC.md` against the enforced threshold, and the index says where the floor is
  recorded. The update's 0.37.0 note hands an adopted project the fold, comparing first.
- **[adoption-only]** **Setup stamps the gate baseline with its commit**, as the
  template has required since 0.29.0 (`sdlc-setup.md`). Both modes write a
  `@ <stamped at close-out>` marker, and close-out stamps the setup commit in a commit
  of its own: a commit cannot carry its own sha, and in Existing mode the measured tree
  already holds setup's uncommitted harness and hooks, so HEAD is not it.
- **[installable]** **The phase close stamps any unstamped baseline, green or red**
  (`end-phase.md`, `SDLC.template.md` *Phase end*). Until now only the red-baseline
  decision stamped, so a green baseline recorded before 0.29.0 never got one, and a
  declined setup commit would have left the marker forever.
- **[adoption-only]** **The guard note's contents are listed once**, in the comment under
  `{{TDD_GUARD_NOTE}}` in `SDLC.template.md`. Setup's step 6 restated that list, about
  50 lines, and now points at it, keeping only what setup alone can record. The comment
  now asks for the proof's catch by name and a reach note, as its sibling comments
  already did.
- **[installable]** **`/end-slice` §3 and the template's slice step 6 state
  `change-simplify`'s trimmed-gate rule.** The gate between moves may be trimmed and the
  final gate may not, and the `quality:` line records which form ran. Both copies of the
  skill's safety rules had dropped that one.
- **[adoption-only]** **`reference/SKILLS.md`**: `python-pro`'s row says the kit's
  rules win where its workflow disagrees. `mutation-testing`'s row says its clean-tree
  pre-flight does not apply at `/end-slice` §5, where the slice is uncommitted by design.

### Fixed
- **[adoption-only]** The README's file tree said `/end-slice` invokes
  `mutation-testing`. `SKILLS.md` records that it is reference depth, so the tree now says
  so too.

## 0.36.0 — 2026-10-23

The rest of §84's ruled work, and four items from the 0.35.1 adopter updates
(`FEATURE_PLAN.md` §85, ruled 2026-10-22). The guards now report code written past them
and stop charging a formatting fix to a test. An update now looks for every process
rule an earlier update missed, and can retire a local amendment instead of carrying it.
Setup offers the architecture-graph tool.

### Added
- **[adoption-only]** **The TDD guards report code that changed outside the editor
  tools** (`tdd-guard-claude.template.py`, `tdd-guard.template.sh`). The session's first
  hook call records where it started. At each stop, a code file whose content differs
  from that start, and that no pre-write let through, is named. Armed, the stop blocks
  once; in logging mode it logs. Content, not mtime, so the hash-verified mutation
  runner never trips it, and a write the guard denied and the shell then made is
  caught. Commits dated before the session (a pull, a merge) are not charged. One
  adoption made about 28 such writes unseen in one armed phase (sdlc-kit#16, #17).
- **[installable]** **`/sdlc-update` looks for every process rule an earlier update
  missed.** Step 4 greps `spec/SDLC.md` for a marker phrase per rule, for every release
  from 0.15.0 up to the target rather than only the hops in range, and puts each
  absence to the owner: fold now, or "reworded on purpose", recorded once. A reading
  of three adopters' specs found six missed folds, and several template rules whose
  release note never asked for a fold.
- **[installable]** **The hook re-derive helper can retire a local amendment.** It
  numbers each amendment and takes `--drop N[,N…]`; a dropped amendment's lines revert
  to the template's before the merge, and each drop is reported as covered by the
  target template or as a `BEHAVIOR CHANGE`. Before this every amendment was carried by
  construction, so one a version note retired would have shipped silently.
- **[installable]** **Setup offers Understand Anything** (sdlc-kit#12): the install
  commands for both CLIs, the auto-update question, tracked or git-ignored, and lint and
  format ignores for its directory. The answers land in a new *Records* →
  *Architecture graph* line (`{{GRAPH_TOOL_NOTE}}`).
- **[adoption-only]** A Maven (Surefire) row in GATE_RECIPES's `{{TEST_REPORT_PATTERN}}`
  table, measured, with its cost: a production compile error counts as a RED.

- **[adoption-only]** **Every Claude Code launcher starts at the repository root**
  (`settings.template.json`, sdlc-kit#13): each gains `cd "$(git rev-parse
  --show-toplevel)"; `. After a shell `cd` below the root, the launchers looked for
  their scripts there: test runs went unrecorded, the gate was skipped in silence, and
  the guard's launcher denied every edit until the session `cd`'d back. Measured live
  on both CLIs: Claude Code 2.1.309 reproduced the defect unanchored and ran every hook
  from the root anchored; Copilot 1.0.103, which runs this file through PowerShell
  7.6.8, ran every edit- and shell-path launcher. `;`, never `|| exit 2`: Windows
  PowerShell 5.1 cannot parse `||`, and there a PreToolUse launcher that fails to parse
  denies every edit. The file is project-owned; the update hands over the prefix.

### Changed
- **[adoption-only]** **A comment- or format-only edit to a test is not a new cycle.**
  The guards ask the cosmetic classifier about a test edit when a live red or a
  refactor licence is at stake; a cosmetic edit keeps both. Before, the edit-time
  hook's format fix on a test, landing after its red run, staled the red (field
  report 11, finding 4).
- **[installable]** **The impact adapter** (kit-owned): at `phase` scope untracked
  files sit outside the denominator on their own line; every view states that it does
  not check coverage (`graph-coverage:`); `coverage` names files the graph holds and
  the tree lost (`gone`), which trigger nothing; `refresh-check` says how many files
  the graph is behind. `freshness()`'s wording is unchanged.
- **[installable]** `/end-phase` re-runs `coverage` after `--full` and quotes it as the
  evidence. `/end-slice` quotes the files-behind count, and a step skipped for the same
  reason in three consecutive slices becomes friction.
- **[installable]** The plugin's auto-update is described as it is, in setup,
  `/end-phase` and the template: it writes nothing itself, and orders the agent to run
  the incremental update unprompted, at its token cost. "Reminds rather than refreshes"
  was wrong both ways.
- **[installable]** `/sdlc-update`'s 0.35.0 guard note: run your own guard tests after
  the re-derive; a fixture faking a red must carry the runner's real report.

### Fixed
- **[installable]** A pre-release reading pass over every command, skill and hook
  (`FEATURE_PLAN.md` §86 holds what it deferred). `/end-slice` §1 no longer reads a
  clean tree as "no slice to close" when the slice already committed; §4 and the
  `diff-review` and `change-verify` skills review `git diff <base>` — never
  `<main>...HEAD`, which is the whole phase — so staged and committed slice work are in
  the range; §10 pushes the branch before the close-out report. `/next-slice`: a
  changed halt-2 cause goes back to the owner like a changed number. `/sdlc-setup`:
  four "step 5" pointers now name step 6, and the new graph-offer text names the step
  it means in each mode (Existing mode's survey now looks for the graph directory it
  turns on). `/sdlc-update`'s re-derive helper reads its target tag from the clone
  instead of a hard-coded release number; step 3's lead sentence names every installed
  path the script walks, not only Claude Code's; the 0.16.0 note says the guards were
  Copilot-only until 0.21.0; the 0.36.0 note no longer carries a literal placeholder.
- **[adoption-only]** `SDLC.template.md`'s three guard-note comments no longer carry a
  literal placeholder past setup's exit grep; `COPILOT.md` names setup's install list
  as the mapping's definition and says the model pin differs per CLI; `SKILLS.md` no
  longer claims the two upstream reference files were localized; both guard templates'
  header comments describe 0.36.0's behavior (the launcher anchor, shell writes reported
  at the stop).

### Proofs
- New `tools/rederive-check.py`: the re-derive helper's text, extracted from the
  command, against a three-amendment fixture; and every fold marker present exactly
  once in the template.
- `tools/impact-check.py` 48 cases, 58 mutations; `tools/tdd-guard-claude-check.py`
  110 cases; `tools/tdd-guard-check.py` gains C11–C15 and D1–D10.
- `tools/close-out-check.py` gains `launcher_claude_moved_cwd_starts_at_root`, from a
  subdirectory with a space and a `$` in its name inside a linked worktree (removing
  the anchor fails it); `tools/gate-hook-check.py` pins the anchor on all seven
  launchers, and that none carries `||`.

## 0.35.1 — 2026-10-21

The hook scripts start far fewer processes, and `/sdlc-update` now walks an owner
through every change to a project-owned hook script and offers to apply it.

### Changed
- **[adoption-only]** **The Copilot TDD guard and both edit-time gate hooks do their
  string work with shell builtins** (`tdd-guard.template.sh`, `copilot-hook.template.sh`,
  `claude-gate.template.sh`). Each call ran dozens of `$(printf … | sed)` and `tr`
  pipelines, and Windows `sh` pays tens of milliseconds a process: a guard call took
  ~2 s and a gate-hook call ~1.5 s before the project's lint. Now ~0.85 s and ~0.65 s.
  Nothing they decide changes. All three are project-owned once instantiated, so an
  adopted project gets this through `/sdlc-update`'s walk-through (below), not by copy.
- **[installable]** **`/sdlc-update` walks the owner through every project-owned hook
  script whose template changed, and offers to apply it with review.** It runs for each
  of the five instantiated scripts a project holds, whether or not a version note names
  it. A helper reads the project's values from the installed file and finds the release
  the script was derived from — the closest filled template, since a declined offer
  leaves a script behind its version stamp. It then three-way merges the target template
  in, so local amendments carry over. The owner gets one numbered decision per script:
  the behavior change, each amendment, each conflict, the cost of keeping the script, and
  the full diff. A yes writes the file, checks its syntax and runs setup's proof for it.
  A failing proof restores the committed script. A no is recorded and not re-asked until
  the template changes again. Proven on the two adopters' real 0.34.1 scripts: both
  guards merged clean, both gate hooks surfaced their local patches as conflicts, the
  unchanged skill ledger read `CURRENT`, and a deliberately wrong values file surfaced as
  amendments and conflicts rather than a silent write. The helper's stops — `NO TARGET`,
  `UNCOMMITTED`, `NOT COMMITTED`, `NO BASE`, `UNRESOLVED`, `MERGE FAILED` — were each seen
  to fire. It also works from a linked worktree, and finds a skill ledger by its pre-0.31.1
  template name.

### Proofs
- `tools/tdd-guard-check.py` gains case 2e: a root reported in another case still
  reduces, and the mutation that drops that fallback is caught. 48 mutations.
- `tools/gate-hook-check.py` gains the Copilot twin of the relative-path case for a root
  spelled in another case: the scope case alone passed with `$r` empty. 138 cases.
- Suite runtimes: impact 35 → 8 min, tdd-guard 54 → 29 min, gate-hook 4 → 1.3 min,
  close-out's stop pass 47 → 37 s. Every caught set is unchanged. All eight suites now
  delete their temp repos, where git's read-only objects had leaked 19,211 directories.

## 0.35.0 — 2026-10-21

The graph refreshes behind two switches: cheap at every slice end, full at the phase end
only when code went missing (`FEATURE_PLAN.md` §83, ruled by the owner 2026-10-19). And
the controls observe the facts they guard rather than proxies for them
(`FEATURE_PLAN.md` §84, issues #11–#17, ruled 2026-10-20): the TDD guards count the
test, not the command; the edit-time hook blocks on the edited file, not around it;
code changes only through the editor tools the guards can see; and the Claude Code
close-out launcher says where it looked.

### Changed
- **[installable]** **`/end-slice` and `/end-phase` read a `Graph refresh:` line** in
  `spec/SDLC.md`'s *Architecture impact view* —
  `slice-end incremental on · phase-end full-when-code-missing on` — and skip a refresh
  whose switch is `off`. Where the line is absent they refresh nothing and say so: 0.33.0's
  slice-end refresh was unconditional in the command, and only the general "the process
  file wins" rule held it off in a project that had not folded it.
- **[installable]** **The slice-end refresh is skipped when the graph is already at
  HEAD**, where Understand Anything's `/understand` stops to ask a question and an
  automated close-out would stall. It is also skipped when the graph has no recorded
  build commit, where the tool would run a full analysis instead.
- **[installable]** **The phase-end refresh is a full rebuild, and only when code is
  missing.** An incremental analysis cannot be trusted to add a file (plugin 2.9.4
  batches only its saved inventory; one adoption found ten files absent behind a
  `current` stamp). The phase end now runs the coverage check and calls for
  `/understand --full` only when code or script files are missing from the graph;
  otherwise nothing runs. Docs and config never trigger it.
- **[adoption-only]** `SDLC.template.md` *Architecture impact view* carries the line,
  both switches on, and restates both refreshes. New adoptions get it from setup.

### Added
- **[installable]** **Two adapter modes** in `.github/hooks/sdlc-impact.py` (kit-owned,
  replaced as usual). `refresh-check` prints one line: refresh needed, or skipped and
  why. `coverage` runs the plugin's own deterministic scanner (no model, no tokens),
  finding it in either CLI's plugin home and naming the newest version. It compares the
  scan with the graph's file nodes and reports `COMPLETE`, or `PARTIAL` with the missing
  files named and `full-rebuild: needed`. Without node or the plugin it reports
  `UNAVAILABLE … cannot check`; it never blocks.
- **[installable]** **`plugin-fix`, a third adapter mode, for Copilot CLI.** Copilot
  1.0.100 refuses Understand Anything's `understand` skill (2.9.4 and 2.9.7): its
  `argument-hint` is a YAML list, Copilot requires a string, and a session reports
  `Skill not found`. So no Copilot session could refresh the graph. The mode rewrites
  that one field as a string in the Copilot install only. It is idempotent and
  preserves line endings, never touches a Claude Code install, and takes effect at the
  next session. Setup and `/sdlc-update` offer it; the commands name it as the owner
  action and never run it, because it writes outside the repository.
- **[installable]** **`plugin-fix` also makes the plugin's auto-update hooks work on
  Copilot CLI.** Measured on 1.0.100, both were dead there, three ways:
  - the session-start command is bash, and Copilot ran it in PowerShell;
  - Copilot runs a plugin hook in the plugin's directory, so both looked for the graph
    in the wrong place;
  - Copilot discards plain stdout and Claude's nested `hookSpecificOutput`, delivering
    only a top-level `additionalContext`.

  The mode installs `hooks/sdlc-kit-copilot-hooks.mjs` in the Copilot install and
  points both `hooks.json` commands at it by absolute path. Every other byte of
  `hooks.json` is kept, and a hooks file it does not recognize is left alone. The
  script makes the plugin's checks and prints the plugin's message unchanged in the
  delivered form; a live Copilot session confirmed delivery at session start and after
  a tool call. One check is not copied: the plugin's commit test matches `git commit`
  anywhere in the line, so a heredoc body, a quoted message, `git commit-tree` or
  `grep "a && git merge"` also fired it. The script reads the command words instead,
  after `git`'s own options, with heredoc bodies and quoted text set aside. The template and setup's `autoUpdate` offer now say what the setting
  does on each CLI.
- **[installable]** `/sdlc-update` carries each project's recorded graph rulings into
  the line instead of re-asking. It asks only about a ruling neither value expresses,
  and retires a local `freshness()` amendment that read a sibling branch's graph as
  current.
- **[installable]** **`{{TEST_REPORT_PATTERN}}`, a fifth guard placeholder, both
  dialects: a failing run is a RED only when the runner's own report is in its
  output.** A wrapper that failed before the runner started (pnpm's install check, a
  bad flag, a missing binary) exited with a failed test's code and was counted as the
  red that licenses a production write — twice in one adoption (sdlc-kit#16, #17). The
  pattern is matched with ANSI codes and CRLF removed, and is a marker the runner prints
  **first**: measured on both CLIs, neither delivers the end of a long output (Claude
  Code keeps about 10,000 characters, Copilot a 500-character preview). Values for
  pytest, vitest and jest were measured on six shapes each and are in the recipe; a
  refused run is spoken, with how to re-run a noisy red quieter.
- **[installable]** **`{{GUARD_EXEMPT_PATTERN}}`, a sixth: configs and one-off script
  directories are neither production nor tests.** The extension-only `SOURCE_GLOB`
  charged them as production, and two adopters' guards denied writes no test could
  justify. `.ua/` and `.understand-anything/` are exempt in the template itself.
  Setup proposes the value from the tree; it is never empty.
- **[adoption-only]** **Approved libraries have one home** (sdlc-kit#17): an *Approved
  libraries* record in `SDLC.template.md` *Records*, starting from the dependencies
  declared at adoption. `/plan-phase` ratifies each library a phase adds as a named
  owner decision that joins the list, and `/next-slice` halts on an unlisted one before
  it is installed. `CLAUDE.template.md`'s *No new libraries* bullet points at the
  record. Before this, *No new libraries without approval* was the kit's only mention:
  one arc recorded six approvals in two ad-hoc places and deferred a verification for
  want of a moment to ask.

### Fixed
- **[installable]** **A command that only names the runner no longer counts, either
  way.** `cat vitest.config.ts`, `grep pytest pyproject.toml`, `pip install pytest`,
  `uv add pytest` and any heredoc — the kit's own commit recipe among them — matched
  the substring pattern, and a success recorded a **GREEN that satisfied the stop guard
  with no test run at all**. Both dialects drop them silently; real runs through
  `uv run`, `npx`, `python -m` and `env` still count.
- **[installable]** **Three encoding defects that failed open on Windows.** The Claude
  guard logged in the locale's code page, so a path outside cp1252 raised before the
  deny was emitted; the Copilot parser wrote its fields the same way, so such a path
  crashed it and the write went unguarded; and the Copilot deny message read its text
  in cp1252, garbling any non-ASCII path. All three now read and write UTF-8.
- **[installable]** **The edit-time gate hook blocks on the edited file, not on
  everything around it** (both dialects; sdlc-kit#14, #15, #17 — two adopters, two
  stacks, the same three defects). It skips a file outside the project, by the TDD
  guard's root test: a scratch close-out script had to pass the project's lint before
  it could be saved. The failure line names the check that failed (`lint failed`,
  `typecheck failed`, or both) and prints only that check's output. The lint value
  runs as one group, so a compound `lint && format check` has both commands' output
  captured. A typecheck block may set `tn`, a non-blocking note the hook returns as
  context at exit 0 on Claude Code and as a "Not blocking" line on Copilot, and may
  read `$r`, the file's repo-relative path. The hook script is project-owned: the
  update offers a re-derive.
- **[adoption-only]** **The recipes follow suit.** A check wider than the file blocks
  only on errors located in the edited file or a config it could not load, or leaves
  the hook for the gate. The TypeScript recipe carries a one-tsconfig `tsc` block that
  does this (adapted from an adopter's patch: a project-wide typecheck had blocked 20
  times in ~35 edits with no defect among them and hidden the edited file's own error
  behind `pnpm -r`'s first failure). The format check folds into the lint value where
  the gate formats; Go's `gofmt -l` gets the output test it needs, since it exits 0
  either way. The Python recipe's typecheck block assigned `m=` while the hook prints
  `t`, so a mypy failure printed none of mypy's errors; it now assigns `t=`. Python
  gains an opt-in `ruff --ignore F401,F821,F841` variant, cost stated. `/next-slice`
  step 4 asks for providers before consumers and one edit per file.
- **[adoption-only]** **Code changes only through the editor tools** (sdlc-kit#15,
  #16, #17): a new `CLAUDE.template.md` *Always-Active Rules* bullet, restated in the
  guard note recipes, stated as overriding harness guidance that permits shell edits.
  One adopter's deny-armed guard saw none of three production writes and a 16-mutation
  runner made through the shell in one slice; another counted about 28. Code is
  `SOURCE_GLOB` minus the guard's exempt pattern; docs, configs and exempt scripts stay
  shell-writable. A shell-written test does not license its red. The guard note now
  also says the guards see only the editor tools — GATE_RECIPES required that
  statement, and neither note recipe carried it. A detector for such writes is held to
  0.36.0.
- **[installable]** **`/end-slice` step 5 sanctions a scripted mutation runner**:
  bytes in, an anchor asserted unique, original bytes back in a `finally`, sha256
  asserted before the next mutation, the script kept outside the repository. It is the
  edit-tools rule's one carve-out. The `git diff` check after the run stays mandatory,
  because a killed runner runs no `finally`. `SDLC.template.md`'s slice loop says the
  same.
- **[installable]** **`/next-slice` step 4 puts the hook's formatting fix before the
  red** (sdlc-kit#17): the TDD guard reads any test edit as a new cycle, so a re-wrap
  the edit-time hook demanded after an observed red made that red stale and denied the
  next production write. Extending the cosmetic classifier to test paths, which closes
  it in the guard, is held to 0.36.0. The same paragraph asks for formatting and the
  test run in separate calls: a formatter chained onto the run makes it compound, and
  one adopter's slice had seven runs refused for that shape (sdlc-kit#16).
- **[installable]** **`/end-slice` step 5 confirms the restored green with a bare test
  run, and says why** (sdlc-kit#17): where the guards are installed the gate command is
  not a counted run, so a green confirmed through it left the stop guard with none and
  blocked one arc's stop twice.
- **[installable]** **A draft PR opened only so CI runs on the arc is not the phase
  PR** (sdlc-kit#17): `spec/SDLC.md` *Shape*, `/next-slice` and `/end-slice` say so,
  and `/end-phase` step 4 marks such a draft ready instead of opening a second.
  `/sdlc-setup` step 7's CI offer triggers on arc-branch pushes, so no draft is needed.
- **[installable]** **`/sdlc-update` lists every live friction entry the release may
  close** (sdlc-kit#15): at the plan halt, each `open` or `RULING OPEN` entry beside the
  changelog entry in range that addresses it, or `nothing in range`. After the verify,
  a `RULING OPEN` entry the owner confirms fixed is flipped to `implemented in kit
  vX.Y.Z`. All entries are listed, not filtered, because entries name no implicated
  file. One adopter's update shipped the exact fix for two entries, the guard applied
  it 84 times, and both stayed `RULING OPEN` for seven weeks.
- **[adoption-only]** **The Claude Code close-out Stop launcher says where it looked**
  (sdlc-kit#13, #17): *not found from `<pwd>`*, and `cd` back to the root, where it said
  the script *is missing*. Claude Code starts hooks in the session's cwd, which a shell
  `cd` moves and keeps moved, so a moved session read as a broken install and cost an
  owner investigation. GATE_RECIPES records the hazard. Anchoring the launchers waits
  for a both-CLI bench: the adopter's prefix denies every edit when Copilot runs it.

### Proofs
- `tools/tdd-guard-claude-check.py` and `tools/tdd-guard-check.py` gain cases for the
  runner report (a wrapper failure, a collection error, a cut-off report, colour codes,
  an invalid pattern), the commands that never run, the exempt pattern, non-ASCII paths,
  and an empty exempt value failing `sh -n`; each new rule has a mutation.
- `tools/impact-check.py` runs the installed hook script over 15 commands, eight that
  move HEAD and seven that only mention it, with nine mutations, one per detector rule.
- `tools/gate-hook-check.py` gains, in both dialects and under both parsers: a dirty
  file outside the project (silent) beside its in-project twin (checked), a root
  spelled in another case on Windows, `$r`, each check's label and output alone, a
  compound lint value's stderr, and the non-blocking note; and a third pass driving
  the TypeScript block, extracted from GATE_RECIPES.md, against a stub `tsc`.

## 0.34.1 — 2026-10-19

The cosmetic classifier now passes a Python adopter's lint (found by the first adopter
canary of 0.34.0).

### Fixed
- **[installable]** **`.github/hooks/sdlc-cosmetic.py` failed ruff's default rules** —
  three `E741` (a loop variable named `l`) and a comment ruff read as a malformed
  `noqa`. A project whose lint covers `.github/hooks/` (the first adopter's does) turned
  its gate red on updating to 0.34.0. The other shipped Python hooks were already clean.
  Behavior is unchanged.
- **[adoption-only]** Two `SDLC.template.md` paragraphs 0.34.0 left over-long are
  rewrapped; the words are identical.

## 0.34.0 — 2026-10-19

Comment- and layout-only source edits are exempt from the TDD guard (`FEATURE_PLAN.md`
§82, ruled by the owner 2026-10-19).

### Added
- **[installable]** **The cosmetic classifier, `.github/hooks/sdlc-cosmetic.py`** — a
  new kit-owned file, copied verbatim and installed unconditionally on both CLIs, like
  the impact adapter. It answers one question: does this edit change comments and
  layout only? It compares syntax trees with positions and comments ignored — Python
  in-process; TypeScript and `.js`/`.jsx`/`.mjs`/`.cjs`/`.mts`/`.cts` through the
  project's own `typescript`, resolved from the edited file first (a workspace
  package's pin wins; proven on 5.9.3 and 6.0.3); Java through the JDK's compiler
  API; C# through the .NET SDK's Roslyn, with every preprocessor line and inactive
  `#if` block compared verbatim — and then requires every **directive line** (`#
  noqa`, `// @ts-expect-error`, `#pragma`, the approved per-language lists) to keep its
  text, order and neighbouring code. **It can only grant:** a missing toolchain, a parse
  error, an ambiguous match, a timeout, an unknown extension or a crash each answer
  "not cosmetic". A docstring is a string in the tree, so it stays a real edit, and so
  does a TS JSDoc `@deprecated` (it sets a flag a lint gate can read); a Javadoc
  `@deprecated` is cosmetic. Compiled comparators are cached under
  `.git/sdlc-tdd/cosmetic/`; the first call per toolchain compiles (about 1.5 s for
  Java or C#), later ones take about half a second.
- **[adoption-only]** **Both TDD-guard dialects consult it** on a production write they
  would deny: a cosmetic write is allowed, logged `OK production write (cosmetic:
  …)`, and arms nothing — the stop guard does not bind the session for it. A real edit
  is denied exactly as before, now with `not cosmetic (<why>)` in the log. Stated
  limits: `apply_patch` (Copilot's GPT-model write tool) and a Copilot project with
  node but no python get no exemption. The guard scripts are project-owned, so an
  update re-derives them from the templates with the project's patterns carried over,
  or they keep today's rule.

### Changed
- **[installable]** **A classifier-verified cosmetic source edit keeps a slice
  docs-only.** A docs-only slice may now plan comment and layout edits to source
  (`/plan-phase`'s `none`, `/next-slice` §4), and `/end-slice` step 1 shows each source
  file's pre-slice content to the classifier, byte for byte, quoting its line in the
  hand-back; anything but exit 0 voids the declaration as a source file always did,
  and so does a project whose `spec/SDLC.md` predates the clause. A docstring is still
  code (a string literal the parser keeps); a doc comment — Javadoc, JSDoc, C# `///`
  — is a comment, except a TypeScript `@deprecated` tag. Canonical in
  `SDLC.template.md` slice-loop step 4 — **[adoption-only]**, folded by hand at update.
- **`reference/COPILOT.md`'s `edit` and `create` rows** are corrected from "did not
  fire": which write tool fires depends on the model — GPT models use `apply_patch`,
  Claude and Kimi models `edit` and `create` (402 calls counted in the session logs).

### Fixed
- **[adoption-only]** **A guard pattern value with a space denied every Copilot
  write.** The shell guard pastes `{{TEST_CMD_PATTERN}}` and its siblings into a `case`
  arm unquoted, so `*node *test*` is a syntax error, and Copilot reads the hook's exit
  2 as deny — with nothing in `guard.log`. The Claude dialect's `fnmatch` tolerated
  the space, so a value that worked in one dialect proved nothing about the other.
  `GATE_RECIPES.md` and `/sdlc-setup` now require valid shell case patterns and an `sh
  -n` of the instantiated script; `tools/tdd-guard-check.py` checks every row of the
  recipe's table. Found on the bench during this release's live run.

### Proofs
- `tools/cosmetic-check.py` (new): 343 cases across both typescript majors, 20
  mutations. Both guard suites extended end to end (Claude 64 cases; Copilot 94 under
  python, 89 node-only). Live on the bench: Claude Code `Edit`, Copilot `edit` and
  `apply_patch`, each with a cosmetic write and a real-edit control.

## 0.33.0 — 2026-10-03

The architecture graph refreshes at every slice end (`FEATURE_PLAN.md` §81, ruled by the
owner 2026-10-03).

### Changed
- **[installable]** **`/end-slice` refreshes the graph as its last act**, where the
  project carries one — the graph tool's own incremental analysis, run *after* the
  slice's impact view is drawn and its base cleared, so the next slice starts exactly
  where the graph was built and its preview reads current. A tracked graph directory
  gets its own refresh commit. The phase-boundary regeneration stays: the merge moves
  the main branch. `/end-phase` and `/sdlc-setup` name both triggers. Canonical in
  `SDLC.template.md` *Architecture impact view* — **[adoption-only]**, folded by hand.
- **The impact adapter reads a graph built inside the change set as current** (kit-owned,
  replaced at update): a build commit that descends from the base and is an ancestor of
  HEAD is newer than the start of the work, never older. Without this, every refreshed
  graph would read `may be stale` at the phase close, whose base is where the arc
  branched. A graph built on a sibling branch still reads stale, and a tracked graph
  directory's own refresh commit no longer counts as staleness (it did at the phase
  boundary too, unnoticed; every slice would have hit it). `tools/impact-check.py`: 20
  cases, 16 mutations, three of each new.

## 0.32.0 — 2026-10-02

The docs-only slice (`FEATURE_PLAN.md` §80, the tenth report's finding 4), and reach
notes for three setup records (§79.4).

### Added
- **[installable]** **A docs-only slice is declared, not discovered.** When the phase
  spec ratified a slice's test approach as `none` — which `/plan-phase` now reserves for
  exactly this — and it plans to touch no production source and no test file,
  `/next-slice` §4 says so in one line and skips `TESTING.md`, the TDD skill, and the
  loop. `/end-slice` step 1 confirms it against everything the slice will commit (`git
  status --short`, so an untracked file counts, plus any commit the slice already made);
  a source or test file voids it, otherwise the quality and mutation steps are written
  as their stated skips. A docstring inside a source file is **not** docs-only — it
  stays in the loop under the refactor licence. Nothing else needs to police the
  declaration: a slice declared docs-only that writes source meets the guard and the
  gate like any other. Canonical in `SDLC.template.md` slice-loop steps 4 and 9 —
  **[adoption-only]**, folded by hand at update.
- **[installable]** **`change-verify` has a docs form**, run on every docs-only slice:
  each command the diff adds or changes is run once and each path it adds is opened,
  quoted like any run; a command reaching anything not disposable is named under `not
  exercised:`, never run. A diff adding neither records `verify: skipped — no command or
  path added`. Carries a two-arc §16 clock from this release.

### Changed
- **[adoption-only]** Three setup-written control records now carry the catch by name
  and a reach note, as `SDLC.template.md` *Records* requires of every control row: the
  hook-environment line (the hook's report on the deliberate lint error), the close-out
  checker note (the INCOMPLETE line its proof printed), and `TESTING.template.md`'s
  harness record (per check, whether a real test has tripped it). Found by 0.31.3's
  `/kit-check`.

## 0.31.3 — 2026-09-29

Copilot CLI runs the Claude-dialect hooks too (`FEATURE_PLAN.md` §79, ruled and
bench-measured 2026-09-28).

### Fixed
- **Copilot reads `.claude/settings.json` as repo config (since 1.0.12) and obeys the
  Claude-dialect hooks it finds there** — a deny stops the edit, a Stop block holds the
  session, and an erroring PreToolUse command denies the edit. On a project carrying both
  dialects, the Claude guard read Copilot's events into the state directory the Copilot
  guard owns: a new session id cleared its observations, and a failing test run arrived
  as a `PostToolUse` success — a green. Copilot hands these hooks its payload translated
  into the Claude shape plus a `timestamp` and never a `permission_mode`; every
  Claude-dialect script now stands down, silently, on exactly that signature — the
  guard, the gate body (**[adoption-only]**, hand-applied), and the shared close-out
  checker's `stop-check` (kit-owned, replaced at update). A Claude payload that ever
  gains a `timestamp` still carries `permission_mode`, so a misfire keeps guarding.
  New cases in all three suites; five new mutations, each caught, plus a hand mutation
  of the gate body caught under both parsers.
- **[installable]** `/sdlc-update`'s 0.31.3 note: the hand-apply, its re-proof from
  both CLIs, and the `python` line handed to the owner to fold into `spec/SDLC.md`.
- **[installable]** Found by the release's `/kit-check`: `/end-slice`'s commit skeleton
  now carries the `reuse:` and `not exercised:` halves its own steps require;
  `/sdlc-retro` lists `lenses:` among the evidence lines; `/sdlc-update` names step 5,
  not 6, for a new install; `/sdlc-setup`'s both-CLI guard note no longer says the
  guard covers the Copilot side only (wrong since 0.21.0). **[adoption-only]** the
  `SDLC.template.md` guard-note guidance and `PROJECT_INDEX.template.md`'s deploy forms
  (`deploy NOT verified` was missing); `GATE_RECIPES.md`'s lens map no longer claims
  every rule is drawn from the starting points.
- **[installable]** `/sdlc-setup` now tells a both-dialect project that a Copilot
  contributor needs `python` on PATH — the one consequence no script can remove, since
  the launcher must start before any script can stand down. `COPILOT.md` records the
  measurement.

## 0.31.2 — 2026-09-28

A same-day fix for a regression 0.31.1 introduced, caught by an adopter's own test
suite during its 0.31.1 update rather than by the kit's (`FEATURE_PLAN.md` §78.9).

### Fixed
- **[adoption-only]** **A harness-pinned `SDLC_REPO_ROOT` with no `.git` guarded
  nothing, silently, in both TDD-guard dialects.** The guards promise that an explicit
  `SDLC_REPO_ROOT` wins so a harness can pin it, and through 0.31.0 a pinned bare
  directory got its state created under `ROOT/.git`. 0.31.1's worktree-aware git-dir
  resolution returned nothing when `.git` did not exist at all, so the guard exited
  before doing anything — 8 of one adopter's own guard tests (which pin a bare
  `tmp_path`) went red. A pinned root with **no `.git` at all** now falls back to
  `ROOT/.git` as before; a `.git` *file* naming no git directory still guards nothing
  and says so at stop. **Real hook invocations were never affected** — the CLIs never
  pin the root, and 0.31.1's live proofs all passed — so this is a harness-contract
  fix. Every kit fixture created a `.git`, which is why the kit's own suites could not
  see it; case 25c in both suites now pins a bare directory, and a mutation dropping
  the fallback is caught by it. Adopter's full suite with the fix: 845 passed.

## 0.31.1 — 2026-09-27

A patch for a silent disarm, on the 0.28.1 precedent (`FEATURE_PLAN.md` §78, ruled
2026-09-27). Every hook launcher the kit ships tested for a `.git` **directory** from
wherever the CLI started it, and exited 0 when there was none — reading "not at the
root" as "not a repo". Two ordinary ways to be there were measured on the bench; proving
the fix found a third, and it is the worst of them. **Most of this arrives only by
hand** — the hook JSONs, the guard scripts and `.claude/settings.json` are project-owned —
and `/sdlc-update`'s 0.31.1 note carries the procedure.

### Fixed
- **[adoption-only]** **A Copilot session started below the repository root ran with
  no gate, no TDD guard, no backstop and no ledger line**, on CLI builds 1.0.64–1.0.87,
  which ran hooks in the session's cwd (1.0.63 and 1.0.88 start them at the root; the
  1.0.88 changelog says *"again"*). Measured on 1.0.63, 1.0.78, 1.0.83, 1.0.86 and
  1.0.88, both launcher routes. Every Copilot entry now carries `"cwd": "."` —
  documented as *"relative to repository root or absolute"* — which pins the root on
  every build measured and resolves to a worktree's own root in a worktree. The fix
  does not depend on the CLI version, so the 1.0.63 floor stands.
- **[adoption-only]** **A linked worktree disarmed the guards and the backstop in both
  dialects, on every build.** Its `.git` is a file (`gitdir: …`); the launchers tested
  `-d`, and the scripts kept their state under a literal `.git/` that is not a directory
  there. Every test is now `[ -e .git ]`, and the scripts resolve the git directory from
  that file themselves — because a worktree made by Windows git names a `D:/` path that
  neither WSL bash nor **WSL's own git** can follow (measured), they translate it the
  way the gate script translates touched paths, and the close-out script points git at
  the result. In an ordinary checkout every state path — licences, deny flags, logs, the
  ledger — resolves exactly where it always did: no migration. The consequence to state
  in a project's records: state is **per-worktree**, so deny armed in the main checkout
  does not arm a linked worktree.
- **[adoption-only]** **On the WSL launcher route — Copilot started from PowerShell —
  the TDD guard waved through every absolute-path write, from 0.25.0 to 0.31.0.** Under
  WSL bash the guard's root reads `/mnt/d/…`, and 0.28.1's second candidate root came
  from `pwd -W`, which exists only in Git Bash; a `D:\…` path matched neither and was
  logged *"write outside the repository - not production source"*. 0.28.1 was proven on
  Git Bash. Found by this release's own pre-registered live pass: deny armed, the Git
  Bash launch denied, the PowerShell launch of the same build **let the write through**.
  A third candidate — the mount form translated back to drive form — closes it; a
  project's `guard.log` shows the gap as that line against an in-repository path.
- **[adoption-only]** **A broken install is now loud where it can be.** A Copilot hook's
  stderr and non-zero exit reach only the session's own log
  (`~/.copilot/session-state/<id>/events.jsonl`) — measured: the agent reported seeing
  nothing — so each stop-bearing launcher, in both dialects, now blocks **once** naming a
  missing script instead of exiting 0, and stands down on `stop_hook_active`. A worktree
  whose `.git` names no git directory blocks the same way from inside the guard and
  backstop. Pre- and post-tool launchers stay silent: a deny there would block every
  write on a broken install.
- **[adoption-only]** **The guard's refusal names a licence path the agent can write.**
  In a worktree it names the real directory, not `.git/…`, and in drive form (`D:/…`)
  even when the hook resolved it under WSL (`/mnt/d/…`), because the agent declares the
  licence with its own tools.

- **[installable]** **`/sdlc-update`'s classifier denominator never counted
  `.github/hooks/sdlc-impact.py`** (since 0.28.0, found by this release's `/kit-check`):
  the loop walks the adapter but the check's pathspec stopped at `sdlc-close-out.json`,
  so on any project with the adapter the loop printed one line more than the check
  expected — the check's own "the two cannot drift apart" claim, drifted. The root
  README's copy had the same gap and had lost a line continuation; the bundle README's
  kit-owned list and verbatim-copy count also omitted the adapter.

### Changed
- **[adoption-only]** **The skill ledger's body is one script for both CLIs** —
  `templates/skill-ledger.template.sh` (renamed from `skill-ledger-claude.template.sh`)
  → `.github/hooks/sdlc-skill-ledger.sh`. The Copilot JSON is now a bare launcher for it:
  an inline body could not follow a worktree's `.git` file without a `$` the WSL launcher
  boundary eats. With `CLAUDE_PROJECT_DIR` unset the script falls back to its working
  directory — the Copilot path — and is loud only where that is not a repository root.
- **[adoption-only]** **Launcher bodies may carry quotes.** They were banned as a
  precaution; the measured corruptions on the WSL route are backslashes, `$(cat)`, and a
  `$var` defined in the body (expanded to empty — new, 2026-09-27). The loud branch prints
  JSON, and a quoted branch was measured surviving both routes.
- **`reference/COPILOT.md`** re-verified against 1.0.88 (changelog 1.0.79–1.0.88 read in
  full): where hooks start, worktrees, exit-code loudness, the WSL `$var` expansion,
  `exec` hooks not firing on a PowerShell launch, `/skills reload` and `/skills info`
  confirmed working in a real interactive session, `/rubber-duck` on every model family,
  `/plugins` removed, and — filed as `FEATURE_PLAN.md` §79, not yet designed around —
  **Copilot reads `.claude/settings.json` as repo config and runs the Claude-dialect
  hooks too**, through PowerShell on Windows.

### Repo (not shipped in the bundle)
- **Real worktrees in every hook suite** (`FEATURE_PLAN.md` §78). Every fixture the
  suites built was an ordinary checkout whose `.git` is a directory — the one
  configuration that cannot see this defect. `tdd-guard-check.py`,
  `tdd-guard-claude-check.py`, `close-out-check.py` (a new worktree + launcher pass,
  also in its mutation fallback chain), `gate-hook-check.py` and
  `skill-ledger-check.py` now build a real `git worktree add` and assert state lands
  in the worktree's own git directory, plus relative and backslashed gitdir forms, the
  WSL mount root (via a harness knob, `SDLC_WSL_MOUNT`, since the host has no `/mnt`),
  and the loud stop branches. Each new case failed against the committed 0.31.0
  templates before the fix. Windows git marks a worktree's `.git` file hidden, which a
  truncating write cannot open — the fixtures remove and recreate it. The pre-tag full
  run caught four mutations these cases could not see (§78.8) — each repaired with a
  case that can: a stop outside any repository must stay silent (25b, 24b), a relative
  gitdir resolves against the root (36f), and a mutation re-aimed at the log write.
  `KIT_INVARIANTS.md` invariant 13's denominator names the three new checks.
- **`tools/close-out-check.py`'s stop budget reads the MEDIAN, not the slowest**
  (`FEATURE_PLAN.md` §77, ruled 2026-09-04). It read the slowest for five releases and
  failed every run at a suspiciously stable ~6.3 s, blamed first on load (§71) and then
  on nothing (§77) — and 0.30.0 and 0.31.0 both shipped over the breach by informal
  judgement. Bisected across v0.26.0…v0.31.0 in one throwaway worktree per tag, running
  each tag's own stop pass alone: **the median does not move — 1129 ms at v0.26.0,
  1132 ms at v0.31.0** — and both leads named in §77.3 (0.27.0's fifth record key,
  0.29.0's bookkeeping filter) cost nothing measurable. What the number really was:
  `max()` over ~19 samples of a ~1.1 s distribution, on a machine that adds about **one
  +5 s stall per suite run, landing on a random case** — the same case run 40 times in
  one process gave median 1132 / p90 1263 with exactly one sample at 6203 ms. That is
  why it looked stable across releases and identical on a loaded and an idle machine:
  both runs were measuring the stall. The slowest invocation is still printed beside the
  median as an observation, since a real regression would move both; the cap-20 walk
  keeps its max, because with one sample there is no median to take — it is exposed to
  the same stall (measured at 9367 ms once, and 4840 ms against its 5000 ms budget on the
  verifying run), so it is the last spurious-red path left and best-of-2 is the fix if it
  ever fires. The suite's "unreliable under load" footer is replaced with what a breach
  now means. **Verified green end to end** on the first run after the change: 26 unit +
  7 docs + 20 stop cases, 28 mutations caught, 0 survivors, 0 stale, 0 crashes, exit 0 —
  the first clean exit in five releases.

## 0.31.0 — 2026-09-01

The tenth field report's batch, and the first one where nothing in the report had already
been fixed. Its theme is that **a rule living in only one artifact erodes silently**, and
three of the four changes here are that defect in different clothes: a licence whose
revocation rule was correct for a TDD cycle and wrong for the close-out that has to run
under it; two record lines that asked for the half their skill's contract restates and
never for the half only the skill carries; and an architecture view whose freshness
depended on a vendor setting that reminds rather than refreshes.

The measurement behind the second one is the sharpest thing in the report. Across five
slice sessions of a real arc the skill ledger shows `change-verify` dispatched **once**
and `change-simplify` dispatched **five times** — and *both* lost the same half of their
contract to the record. So dispatching a skill is not what preserves it. The durable
record line is, and only the command specifies that.

### Added
- **[adoption-only]** **A close-out licence for the TDD guards** —
  `.git/sdlc-tdd/close-out-license`, in both dialects
  (`templates/tdd-guard-claude.template.py`, `templates/tdd-guard.template.sh`; reaches
  adopted projects through `/sdlc-update`'s hook comparison). It is the refactor licence
  scoped to `/end-slice` and differs in exactly one way: **a test edit does not revoke
  it.** Close-out's own mandated order edits tests between its production writes — step 4
  fixes tests, step 5 writes production and restores tests, step 6 writes a harness — so
  a licence a test edit revokes cannot survive the step it exists for. One real arc paid
  the re-declaration **seven times in a single phase, three of them inside one slice**,
  across three consecutive retros and two absorptions (field, 2026-09-01). Every other
  bound the refactor licence has is kept: a counted green behind it, session scope, the
  declaration line logged on every write. One bound is added, because a licence that
  survives every test edit would otherwise be a silent session-long bypass — **every test
  edit it survives is counted and logged**
  (`close-out license SURVIVED a test edit (N this session)`), so a licence held open past
  close-out is visible in review. No cap: a cap that denies mid-close-out re-creates the
  defect, and no evidence exists for a number.
- **[installable]** **`/end-slice` §5 gains its third case — a slice whose deliverable is
  a sweep, a ratchet, or a check.** The step had two branches (a new guard; a
  characterization slice) and a slice that ships no code but whose *exit criterion is a
  check* fell to `mutation: none — no new guards`, which is wrong for it: that check is
  exactly the artifact this step exists to distrust. On a real arc such a sweep needed
  **five passes to enumerate its own population** (13 → 15 → 16 → 17 → 18) and one
  pattern reported a **false clean**; the slice caught it by planting a violation, but
  *despite* the zero-form rather than because of it.
- **[installable]** **The lint-hook collision, named where it bites.** A counting or
  sweeping check can only be made to disagree by making the counted thing bigger — you
  must *add* statements — and a throwaway local inside a function is precisely what an
  unused-variable rule flags (`F841`, `no-unused-vars`). The edit-time gate hook rejects
  the write **before the suite runs**, which reads as the mutation being wrong when it is
  the only mutation available: two blocked attempts in one slice, 53 findings on the
  first. §5 now names the collision and the module-level form that avoids it, rather than
  leaving it to be rediscovered by being blocked.

### Changed
- **[installable]** **`/end-slice` §6's record line carries the third verdict** —
  `verify: ran — <verdicts>; not exercised: <what, or "nothing">`. The skill's contract
  has three verdicts and says the third *"must never be folded into the first"*; only the
  first two survived into a real arc's records. Four slices recorded `verify: ran` with
  credible detail, **all four naming the shell the old line asked for and none containing
  a single "not exercised"** — including one whose unreachable path had been deferred
  behind a seam by a ratified decision in that same arc. `nothing` is a real answer that
  must be written out, so a run that reached everything has to say so and a run that
  skipped the skill can no longer produce a contract-satisfying line from memory of the
  command alone.
- **[installable]** **`/end-slice` §3's record line carries the Reuse search** —
  `quality: <…>; reuse: <what was searched, and against what | not searched — reason>`.
  Same defect, one step earlier, and worse: the skill was dispatched in **every one** of
  those five sessions and the record still carried **zero** named searches, because the
  line asked only for a move count. The skill's own rule is that *"an unsearched 'no
  duplication' is not a verdict, it is a guess with the same spelling"* — and that rule
  had no home in the durable record until now.
- **[installable]** **`/end-phase` names a regeneration trigger for the architecture
  graph** — step 7's post-merge bookkeeping, the one moment in the loop where the branch
  is merged, the tree is settled and no slice is mid-flight. Steps 2 and 6 now state a
  `may be stale` line in the hand-back and defer to step 7 rather than acting mid-arc.
  Nothing in the process had ever said when to regenerate, and one adoption ran a
  seven-slice phase against a graph built before the *previous* phase merged, so the view
  reported `PARTIAL` at every site that draws it for the whole arc.
- **[installable]** **`/sdlc-setup` offers the graph tool's auto-update, and says what it
  does not do.** Where a `.ua/` or `.understand-anything/` directory is present, setup
  offers to set `autoUpdate: true` — never silently, it is the project's file. Measured
  against the Understand Anything plugin at this release: the flag **defaults to off**,
  and turning it on enables two hooks whose entire output is a message asking the *agent*
  to merge the graph by hand — **neither writes it**. One of them matches the **Bash**
  tool only, so on a PowerShell-primary project a commit fires nothing at all, and the
  plugin's own prompt describes itself as triggered by a post-commit hook it does not
  ship. Worth turning on and worth not trusting: it is a supplement to the phase-boundary
  regeneration, never a substitute. The vendor defect belongs to that plugin's repository
  and is not fixed here; what the kit owes is not depending on it.
- **[adoption-only]** `templates/SDLC.template.md` — the *Records* TDD-guards paragraph
  qualifies the revocation rule for close-out instead of stating it as flat truth, and
  *Architecture impact view* gains the regeneration trigger and the auto-update caveat.
  `reference/GATE_RECIPES.md` and `commands/sdlc-setup.md`'s guard note carry the third
  licence, so no site states the old rule unqualified.

### Repo (not shipped in the bundle)
- `tools/tdd-guard-claude-check.py`: **cases 13a–13g** and
  `tools/tdd-guard-check.py`: **cases 30c–30h** — the close-out licence in both dialects
  (licensed write logged as close-out; a test edit does not revoke it; the survival count
  increments; it still licenses after the test edits; no green still licenses nothing; a
  new session clears both the licence and the count; the deny message names it).
- **Four new mutations per dialect** covering the new behavior: revoke the close-out
  licence on a test edit; stop counting the survivals; let it write without a green; and
  (shell) log a close-out write as a refactor one.
- **Two mutation anchors per suite were re-pointed**, not silently lost: the licence
  condition changed in both dialects and both *"drop the green requirement"* anchors went
  stale, as did the shell suite's session-clear anchor. Both suites **report** a stale
  anchor rather than passing over it (0.30.0's §75.7 change), which is how these surfaced
  in the same run — the third time that reporting has paid for itself.
- **A pinned property was re-pointed rather than dropped.** Case 4b pins that the deny
  message names the behavior-preserving route **by case**, never narrowed by a phase word
  — the 0.20.0 fix for operators who read "close-out" and concluded the licence was
  close-out-only. The new deny sentence necessarily contains "close-out", so 4b now pins
  the property that actually protects that defect: the unqualified case sentence must be
  present **and precede** any occurrence of "close-out". A matching `32b` was added to the
  shell suite, which had no equivalent.
- **Known limit, recorded rather than discovered later** (`FEATURE_PLAN.md` §76.9): the
  two new record-line halves have **no observer**. `tools/close-out-check.py` is
  structural-presence-only by design and says so in its own output, so `not exercised:`
  and `reuse:` are, today, rules a checker does not enforce — the same shape this release
  criticises. Making the checker require them would fail every existing adopter record
  and every fixture in the suite, which is a migration question this batch did not open.
  The next arc's records are read against the corrected lines anyway, for the
  `change-simplify` clock, so the measurement of whether restating in the command was
  sufficient comes free.

## 0.30.0 — 2026-08-29

One adopter-visible addition and one pointer fix. The addition answers a question the
kit had never put to itself: **which half of each review lens does a linter already
decide?** For three of the eight the answer is most of it — the rules were already
recommended two sections earlier and enforced by the gate, and nobody had said so. For
two of them the answer is *nothing, in any language*, which is worth writing down
precisely because a reader who does not find a rule assumes one exists and goes looking.
The residue that survives the map is the part a human review adds, and it is now the
question a lens's retirement reading can actually answer.

### Added
- **[adoption-only]** **A lens↔rule map** (`reference/GATE_RECIPES.md`), stating for
  each of `REVIEW_LENSES.md`'s eight lenses which half a linter rule can decide — with
  rule IDs for all six languages carrying a gate recipe — and which half no rule can
  express. Three lenses turn out to be substantially covered by rules the section
  already recommended; three have residue that is entirely about the deployment or the
  reviewer's search; and two (*verify the denominator*, *the disposal-intent test*)
  have **no** mechanical counterpart in any language, which the map records rather than
  leaving to be rediscovered. Adopting from it needs no new proof step: for a lint rule
  the deliberate violation is the fire-proof and the catch-proof at once. `sdlc-setup`
  points at it from the runtime-conventions ask in both modes; no new placeholder, no
  new file, and `REVIEW_LENSES.md` is untouched. (`FEATURE_PLAN.md` §74, ruled
  2026-08-29.)

### Changed
- **[installable]** / **[adoption-only]** **The shipped bundle no longer cites
  kit-development documents.** Eight `FIELD_REPORT_*.md` citations in
  `commands/sdlc-update.md`, `reference/GATE_RECIPES.md` and both TDD-guard templates
  named files that exist only in the kit's own repository, so in an adopted project they
  pointed at nothing (invariant 5 — pointers in installed files resolve in the installed
  world). The measurements they introduced are the useful part and all of them stay; only
  the unresolvable pointer goes. Two `FEATURE_PLAN.md` citations were removed the same
  way in 0.29.0, one of which had shipped in 0.28.1.

## 0.29.0 — 2026-08-28

The ninth field report's medium batch (`FEATURE_PLAN.md` §73, ruled 2026-08-27) — the
last ruled work from that report. Its one item without a fix shape was **measured before
it was designed**, and the measurement reversed the fix: the report proposed widening the
stop-time backstop's window, and the control's own log says the window is right and its
*candidates* are wrong. The theme, one turn past the report's own: **a control's proof
constructs the state it catches, and nothing asks whether the workflow ever produces that
state on its own.**

### Fixed
- **[installable]** **The stop-time backstop flagged only commits that could never carry
  a record** (`templates/close-out.template.sh`, `stop-check`). Measured over the whole
  installed life of one adoption's hook — 126 log lines, not the arc the report sampled:
  **96 of 125 stops (77%) had an empty window**, all 29 non-empty ones held **zero**
  commits carrying a record, and **all 19 flag lines were two `docs(...)` commits** that
  touched only `spec/` and `CLAUDE.md`. Real catches over the control's life: **zero**.
  A candidate whose changed paths lie entirely inside `spec/` or are the root kit
  documents is now **skipped before classification** — bookkeeping, never a slice. The
  filter is deliberately one-sided: one non-kit path, or no paths at all (a merge, an
  empty commit), and the commit stays a candidate. The window and the amend remedy are
  untouched, because the remedy is legal *only* while unpushed — which is why widening
  the window, as filed, would have broken it while multiplying the false firings.
- **[installable]** **A repeat stop re-logged the same flag.** One session logged the
  same commit **fifteen times**, inflating the event count roughly 10:1 for anyone
  reading the log to count firings. A flag is now logged once per commit per session
  and repeats log `stop: repeat`. De-dup governs **logging only**: armed, a
  still-defective commit blocks at every stop, because being mentioned once must never
  buy a pass.
- **[installable]** **An empty window and a clean inspection printed the same word.**
  A stop with nothing to inspect now logs `stop: n/a (nothing to inspect: …)`, and an
  inspection logs `stop: clean (inspected N, K bookkeeping skipped; …)`. That
  difference is the finding's opening sentence — *a control that cannot catch logs the
  same word as a control that found nothing* — and it is what makes the pass's reach
  countable at all.
- **[installable]** **The phase-close reconcile named number homes by document, and a
  document can hold the number twice** (`commands/end-phase.md`). For every row whose
  number is enforced somewhere, the pass now **searches for the value**: take the
  number from the enforcing artifact, then search the whole spec set for the **old**
  one and report every file and line still carrying it. Output is a file list; an empty
  list is the only pass. One arc recorded a coverage floor in four places, corrected
  the two a bullet happened to name, and closed green with the other two wrong.
- **[adoption-only]** **The one-home rule was a comment with no observer**
  (`templates/PROJECT_INDEX.template.md`). It covered one number in one file, addressed
  to setup, and nothing ever re-read it. It is now a standing rule over every enforced
  number, paired with the search above that finds a second home rather than trusting
  there is none.
- **[installable]** **A ratified *method* reached no terminal state**
  (`commands/next-slice.md` §2). Cause and `estimated` number were re-derived; the
  method the slice implements *through* was not. A substituted route **answers a
  different question** — one arc went straight to a bisect, passed the halt cleanly, and
  only the prescribed byte-diff later proved the region byte-identical and named a
  difference the bisect had eliminated by inference.
- **[installable]** **A *Risks & Deferred* entry lapsed by silence**
  (`commands/end-phase.md`). The reconcile pass gains a **fourth subject**: every risk
  the phase spec opened is driven to discharged / carried / withdrawn, and anything
  ending in none of the three is the finding. No other walk reads that section.

### Changed
- **[adoption-only]** **The gate baseline now describes a commit, not a tree**
  (`templates/SDLC.template.md`, `commands/end-phase.md`). The recorded value carries
  the commit it was measured at — `N @ <short-sha>` — because the measurement (the arc
  branch's step-2 run) and the record are never simultaneous: one arc re-derived its
  baseline correctly and a close-out commit added a test underneath it the same day.
  The stamp does not make the number current; it makes the drift **readable** by the
  next close. Re-running the gate at close to refresh it stays forbidden.
- **[adoption-only]** ***Records* asks a third thing of every control: the reach note**
  (`templates/SDLC.template.md`, `commands/sdlc-setup.md`). The kit's install proofs
  were already catch-proofs — *"prove it by making it fail"* — and the template still
  called the result a *fire-proof*, which is how one adoption recorded a backstop as
  installed and proven on a line saying only that it executed. Two changes: the
  recorded catch must **name what was flagged**, and each control row states whether
  the flagged state **arises in ordinary operation or was constructed for the proof**.
  A catch-proof establishes that a control *can* fire; it says nothing about reach, and
  reach is what the backstop above turned out to lack for four releases.

### Changed (continued)
- **[installable]** **The candidate pass reads a commit's body and its paths in one
  `git show`.** The filter's first cut took a second git process per candidate, and this
  script already carries a 2026-08-10 warning about exactly that cost on Windows. Over a
  20-candidate walk, five runs each: **4188 ms** with no filter, **6868 ms** with it as
  first written, **4186 ms** once folded into the existing counter pass — so the filter
  now costs nothing measurable, and the walk is no slower than 0.28.1's. The stop path
  runs inside a 30 s hook timeout. Caught by measurement: the suite was green either way.

### Repo (not shipped in the bundle)
- `tools/close-out-check.py` gains five stop cases and five mutations. The corpus gap
  was the mirror image of the one expected: it already proved the mode **fires** four
  different ways, and contained **no case pinning what it must stay silent about** —
  the exact configuration that produced 19 of 19 field firings. It also could not build
  such a case, because every stop bench commit was `--allow-empty` and therefore had no
  paths at all; `commit_files` is new for that reason. One mutation anchor was
  **re-pointed** where the fix restructured the line it targeted, per 0.28.1's lesson.

## 0.28.1 — 2026-08-26

**A patch release, and it re-arms a control that four releases had silently disarmed.**
Found while updating an adopter to 0.28.0 by running the fix against *that project's
own recorded payloads* before trusting it (`FEATURE_PLAN.md` §72). Their guard was held
at 0.24.0 and the divergence recorded in their spec until this shipped.

### Fixed
- **[adoption-only]** **The TDD guard's shell dialect skipped every write reported by
  absolute path** (`templates/tdd-guard.template.sh`, shipped 0.25.0–0.28.0). The
  relativization added by CLASSIFY compares the incoming path against a root taken from
  `SDLC_REPO_ROOT`, which falls back to `$(pwd)` — and **the hook shell's path flavour
  and the CLI's need not agree**. On Windows an MSYS shell answers `/d/foo` while the
  CLI reports `D:oo`; those never prefix-match, so every absolute path fell to the
  *outside the repository* arm and the write was **skipped instead of guarded**. The
  log line reads like correct behavior, which is the worst shape a control change can
  take. Measured on an adopter's own recorded production path: the **0.24.0 body denies
  it, the 0.25.0–0.28.0 body allows it.** The fix tries the root in **both** flavours
  (`pwd` and `pwd -W`), costs one subshell, and cannot regress a POSIX host where the
  two answers are identical. Verified 5/5 across backslash-absolute, slash-absolute,
  repo-relative, in-repo test, and out-of-repo paths, against the broken body's 3/5.
  **The Claude/Python dialect was checked and is correct** — it normalizes both sides
  and its root is already Windows-flavoured — so it is untouched.

### Repo (not shipped in the bundle)
- `tools/tdd-guard-check.py` gains **24b** and **24c**: an absolute in-repo path with
  `SDLC_REPO_ROOT` **unset**, in both of the shell's path flavours. That unset state is
  the configuration every real adopter runs, and it is why the existing case 2c
  (*absolute path INSIDE the repo is still production source*) passed on the broken
  body: `Bench.run` **pins** `SDLC_REPO_ROOT` to the bench's own root, so both sides of
  the comparison agree by construction and can never diverge. A case existed, a fixture
  defeated it. A mutation dropping the second candidate root joins the list, so the
  regression cannot return unnoticed.
- `FEATURE_PLAN.md` §72 records the defect and is **corrected twice** against what
  building the fix revealed: it claimed two causes where there is one (the incoming
  path *is* backslash-normalized), and the failure is broader than backslash paths —
  a forward-slash absolute path fails too, whenever the flavours differ.

## 0.28.0 — 2026-08-26

**IMPACT** (`FEATURE_PLAN.md` §66, opened 2026-08-18 and ruled the same day; built
2026-08-26). The §56.3 (d) hold resolved: the owner's visualization spec arrives at
the root as `FEATURE_SPEC_IMPACT.md`, and eight triage deltas win over it wherever
they disagree. A project carrying an **Understand Anything** knowledge graph now gets
a mechanical picture of what each slice and each arc touched — the git change set
mapped onto the graph's nodes, one hop out through its edges, written back as UA's own
`diff-overlay.json` and summarized in a few lines the daily commands quote.

**It is a comprehension aid and explicitly not verification.** Nothing it prints
enters gate truth, no step passes or fails on it, and it adds no owner halt — the five
stay five. Its summary is deliberately **not** one of the close-out record's keys, so
the checker's five-key denominator is unchanged: a picture is not evidence. A project
without a graph loses nothing and pays no footprint at all.

### Added
- **[adoption-only]** `templates/sdlc-impact.template.py` →
  `.github/hooks/sdlc-impact.py`, copied verbatim, both CLIs, **installed
  unconditionally and never offered**. Stdlib only, zero placeholders, launched
  shell-neutrally (`python <path>`) — command-invoked rather than hooked, so the PIN
  class never applies and there is no dialect fork. Modes `record-base`, `slice`,
  `phase <base-ref>`, `clear-base`. Four states, and the distinction that carries the
  weight is **UNAVAILABLE vs ERROR**: an absent graph is an optional capability that
  is not installed, while a graph that exists and will not parse is ERROR — never a
  silent COMPLETE, and never UNAVAILABLE, which would read as *you do not have this
  feature* to someone who has a broken one. PARTIAL prints its denominators
  (`changed-files` beside `mapped-files`, unmatched files **named** rather than
  counted), so incompleteness is loud rather than inferred.
- **[repo]** `tools/impact-check.py` — 17 cases and 13 mutations, all green. Every
  negative case spec §23 requires, plus the two the deltas add. Its bench repos are
  built from `tools/impact-fixtures/`, a seed **minimized from an observed UA pair**
  (331 nodes → 44) rather than invented, because cases 5, 6 and 7 are precisely the
  ones an invented graph gets wrong unnoticed: the seed carries a real file with five
  nodes, a real file→class pair joined by **both** `contains` and `exports`, and that
  same pair both-changed and adjacent. `SEED.md` records provenance and forbids
  hand-editing it to match a future schema.

### Changed
- **[adoption-only]** `SDLC.template.md` gains *Architecture impact view — optional*
  as the canonical statement (invariant 2): the four states, the not-verification
  rule, what a project without a graph experiences, and where the view fits in the
  loop.
- **[installable]** Three command mirrors, each running the adapter and **quoting** it
  rather than restating its behavior. `/next-slice` step 3 records the slice base once
  the branch is settled and before any implementation — every slice accumulates on one
  arc branch, so `<main>...HEAD` would describe the whole phase — and step 5 quotes the
  preview into the slice-ready hand-back. `/end-slice` step 10 regenerates after the
  record check, states **whether the footprint changed from the preview**, and clears
  the spent base in the same pass. `/end-phase` runs the arc footprint after step 2 for
  the acceptance hand-back and regenerates before the merge halt. **The two changed-from
  statements are what earn the view its place**: a close-out review that adds a file the
  owner never saw, or a whole-arc review that adds one after acceptance, is invisible to
  every other step.
- **[installable]** `sdlc-setup.md` installs the adapter in New-mode step 5 and the
  Existing-mode column. Nothing is proven or offered for it and no graph is looked for
  at setup time — discovery happens at run time, so a graph added six months later
  works with no re-run. The exit check's verbatim-file enumeration goes from six to
  seven.
- **[installable]** `sdlc-update.md` and the root README carry the mirrored 0.28.0
  transition note; `reference/COPILOT.md` gains the mapping row — same file, same
  invocation, no dialect fork, because Python sidesteps the `sh`-resolution problem
  the close-out checker's row records.

### Fixed (found by writing the proof, before any release)
- **Freshness was measured against the wrong thing.** Delta (g) specifies the graph
  commit diffed against the **base**; it diffed against the working tree. A change
  set's own edits are unseen by the graph *by definition* — that is what the overlay
  draws — so every slice would have reported `may be stale` and COMPLETE would have
  been unreachable. The signal would have been noise from the first arc.
- **The adapter crashed with a traceback and exit 1.** Its own module docstring
  promised it "must never take down the step that quotes it", and that promise existed
  only as prose. Any unexpected exception is now `SDLC IMPACT: ERROR` with the
  exception named.
- **The checks were ordered wrong.** A project with no graph was told *no slice base
  recorded — run /next-slice first*, which is misleading: `record-base` is conditional
  on a graph, so `/next-slice` would not record one either.
- **The overlay path printed with a platform-dependent separator**, so two runs of the
  same tree differed on Windows alone.

### Repo (not shipped in the bundle)
- The mutation pass found two gaps in the proof's own corpus and both were closed: a
  case for "UA's generated files are not project changes" had built its bench with the
  UA directory git-ignored, so git never reported those files and the adapter's path
  rule was never exercised — it passed because `.gitignore` was doing the work; and a
  mutation anchor written with a single backslash inside a Python string literal
  silently matched nothing, reported as *anchor not found — the mutation is stale*
  rather than counted as caught.
- Invariant 13's denominator gains the adapter's four-state taxonomy in both homes;
  root `CLAUDE.md`, the README tree and ownership table, and
  `sdlc-kit-process-flow.md` all record the third kit-owned file in
  `.github/hooks/` — the derived-statement sweep §65 requires, run over the files that
  *describe* the behavior and not only the ones that implement it.

## 0.27.0 — 2026-08-26

The ninth field report's small batch (`FEATURE_PLAN.md` §70, ruled 2026-08-26). The
report was written against 0.24.0 and filed five days after 0.26.0 shipped, so the
triage is mostly about collisions with shipped work: six of its nine findings stand,
three do not survive as filed, and **one of the three is a hazard 0.26.0 itself
introduced**. That one leads the release. Its theme, one step past the eighth
report's: *the kit verifies that a step ran; it does not verify that a step could
have caught anything, or that a decision it recorded reached a terminal state.*

### Fixed
- **[installable]** **The mutation-restore recipe destroyed uncommitted work, and
  0.26.0 had made it canonical.** `end-slice.md` §5 said *the mutation is a tracked
  edit, so the tracked original is the byte-exact copy: undo it with
  `git checkout -- <path>`*. But §5 runs before **§7 commits the slice**, so the
  implementation is uncommitted by construction and that command restores the path to
  **HEAD** — reverting the mutation *and* the slice. A real arc lost a slice's
  implementation exactly that way, recoverable only because the code was still in the
  session's context; the `git stash` alternative the same sentence offered parks the
  slice for the same reason. **The step now inverts the mutating edit** — a targeted
  edit of the same hunk, safe whether or not anything is committed — and keeps a VCS
  restore only where `git status --short <path>` was **checked clean before** the
  mutation. 0.26.0's own specimen (four working-tree corruptions from whole-file
  read-then-write restores) is unaffected: a targeted hunk edit is not a whole-file
  rewrite and normalizes nothing. Both field specimens now hold at once.

### Added
- **[installable]** **`lenses:` is a fifth close-out key, fail-closed.** The slice
  commit body carries the review's lens verdicts, or the zero-form `no lens
  triggered`. Until now a lens that ran and found nothing left **no durable trace at
  all**: the review hand-back is not retained, and `REVIEW_LENSES.md` carries only a
  lens *finding* onward under its own name. So two field arcs of lens evidence could
  not distinguish *ran and clean* from *never triggered* — and a standing decision to
  delete three lenses for finding nothing could not be read at all (§70.7 (i); the
  clock is re-started rather than spent). A check with no durable negative record
  cannot be told apart from one that never ran. `close-out.template.sh` enforces it
  in `check` and classifies on it in `stop-check`; `end-slice.md` §4 and step 7, and
  the template's slice-loop steps 7 and 11, prescribe it.
- **[installable]** **A backlog entry's identifier is allocated, not assumed**
  (`end-slice.md` §9): the next integer above the file's current maximum, **read from
  the file at the moment of the append**. `end-phase.md` step 7's reconcile asserts
  uniqueness — one `sort | uniq -d` — before it counts, and a collision is fixed by
  renumbering the later-provenance entry. Measured: one arc closed with **106 entries
  under 104 identifiers**, all four minted the same day by two slice reviews writing
  into different regions of a 1,500-line list, and the document scoping the next
  phase already named one of the duplicates — resolving by content to one entry and
  by number to two. Nothing downstream can detect this: every step addresses entries
  by number, and the retirement bullet's promise that moving entries *verbatim* keeps
  an old reference resolving is precisely what a collision breaks.

### Changed
- **[installable]** **Absorption by a retro is not a closed state.** `sdlc-retro.md`
  step 6's flip now carries a disposition — `implemented in <commit>` /
  `ruled unpreventable` / **`RULING OPEN`** — and only the first two close the entry;
  step 2's sweep reports absorbed-with-open-ruling entries beside unabsorbed ones,
  with how many phases have passed since absorption. The escalation rule in
  `end-slice.md` §9 and the template's *Bookkeeping rules* names absorption
  explicitly as not closed. Absorption records that a finding was **transmitted**,
  and the process was treating transmission as resolution: one hazard reached
  **eleven** recorded recurrences with two retros and two owner rulings inside that
  span, because each absorption reset the count to zero.
- **[installable]** **The age rule re-checks the upstream artifact before it carries
  an entry.** `sdlc-retro.md` step 2 carries any friction entry older than one phase
  into the report automatically and asked nothing about whether the defect still
  existed upstream. The ninth report is the specimen: its finding 7 was filed against
  a template whose defect had been removed **in the very release the report was
  written against**, with the corrected file sitting in the project's own kept kit
  folder. A defect fixed in a release the project has not taken is a finding about
  the update, not about the kit.
- **[installable]** **`change-verify` §3 gains the long-running-process shape.** A
  web app's front door binds a socket and serves forever, and the skill's *execute
  and capture the output* cost two failed attempts before it worked — twice in one
  arc, once with the skill dispatched, which makes it a text gap rather than an
  operator lapse. Three traps, each named with its remedy: `subprocess.run(timeout=)`
  discards the output it was about to prove the pass with (use `Popen` +
  `terminate()` + `communicate()`); a pipe-attached child buffers stdout so the
  banner under test never arrives (set the unbuffered switch in the child's
  environment); and printing captured UTF-8 to a cp1252 console raises **after** a
  run that actually succeeded.
- **[installable]** **`change-simplify` §3 prices the gate between moves.** *One move
  at a time, gate between* is right and its cost scales with suite runtime — the one
  thing a maturing project reliably grows; at a ~100-second suite two moves cost
  three full runs and a poll loop each, and a session never told what it may trim
  invents the trade silently. Between moves: lint, typecheck, and the tests covering
  the axis the move touched — enough to locate a break to the move that caused it.
  After the last move: the full gate, once. Which form ran is stated in the report.
- **[installable]** **The mutation rules that bite when the loop is hand-rolled are
  stated in the command** (`end-slice.md` §5): one mutation at a time reverting
  between, and a stated **3–8** sample where a file offers more targets than are
  worth exhausting. `mutation-testing` keeps its file and is untouched — **no
  invariant-3 divergence note is owed** — but two field arcs measured **zero**
  activations against roughly a hundred mutations actually run, so
  `reference/SKILLS.md` no longer claims *`/end-slice`'s mutation-check step invokes
  it*: it is reference depth, and the row now says so and says not to restore the old
  wording. Same reasoning as 0.26.0's 7.4b — a rule delivered by relevance-based
  dispatch is a rule delivered never.
- **[adoption-only]** `PROJECT_INDEX.template.md` seeds the identifier-allocation
  rule in the Deferred backlog comment; `SDLC.template.md` carries the canonical
  statement of every rule above (invariant 2), including a new bookkeeping rule — **a
  check records its verdict whether or not it found anything**, because every
  judgement about whether a check earns its place needs that denominator.
- **[installable]** `sdlc-update.md` and the root README carry the mirrored 0.27.0
  transition note: both changes arrive by updating, and the fifth key means the
  **first slice closed after updating reports `INCOMPLETE - problems: lenses`** —
  a one-time relearning, narrow, fixed by `git commit --amend` like any other key.
  The note also warns that a project already on 0.26.0 has the dangerous restore
  wording installed and should not run the §5 recipe on a file whose slice work is
  uncommitted until it updates.

### Repo (not shipped in the bundle)
- `tools/close-out-check.py` grows the fifth key through every pass. The two verbatim
  adopter bodies are **kept unedited and pinned in both directions**: as filed they
  now fail on `lenses:` **alone** — which is the update transition, proven rather
  than asserted in prose — and with the line added they pass. Editing the field
  evidence to make the suite green would have deleted the only proof that the failure
  is narrow. New cases: `missing_lenses`, `empty_lenses_payload`, `duplicated_lenses`
  (two review passes each writing a verdict), plus an `anchor_dropped_lenses`
  mutation so the new counter is itself under the mutation pass.
- `FEATURE_PLAN.md` §70 records the triage and §70.7 the five rulings, including the
  two clock questions answered from evidence rather than judgement: the STD-lens
  clock could not be read and is re-started (above), and the **bare-flagging arming
  bar is measured and unmet** — 121 log lines over the arc with 4 WOULD-BLOCK false
  candidates on one documentation commit, against a bar of zero, so the backstop
  stays log-only. `change-simplify`'s criterion was ruled mis-specified and re-written
  once, knowingly spending its no-extension commitment; CONTRACT's first arc was ruled
  not spent, so its clock starts at the first arc run under 0.26.0.

## 0.26.0 — 2026-08-21

One release, combined by owner ruling (`FEATURE_PLAN.md` §67.7 (d), against the
recommendation to ship RECON alone). **RECON** (`FEATURE_PLAN.md` §63.3 Class A, §67)
answers the theme both adopters filed the same day: *every step in the kit verifies
that an act occurred, and no step verifies that a count still holds.* The backlog said
101 with a shipped entry inside it; the gate record said 676 against a measured 678;
the bookkeeping rule said one line against a measured 58; the product contract read
current with three ratified behaviors absent from the tree. The kit had patched that
class four times, always one row at a time and always after the damage — so the fifth
patch is a pass over every row rather than a fifth row. Beside it ship the **four
independents** (§63.1 7.4a/7.4b, 7.5, 7.6; §63.2 8.3) and the §64 license residue.

### Added
- **[installable]** `end-phase.md` step 7 opens with a **reconcile pass**, before any
  bullet asks the owner anything: every recorded number and carried claim re-derived
  from the tree and this close's own gate evidence, reported `recorded X / measured Y`
  — divergences first, agreements collapsed to one line. No new gate run; step 2's
  evidence is the measurement. Three subjects: the **backlog reconciled before it is
  counted** (mark `— done (<commit>)` on what this arc closed, then report the open
  count and how many the pass itself just closed, so convert/defer/drop is asked of
  the reconciled number); the **whole *Records* table**, not the two rows the kit
  shipped procedures for — including rows an adoption authored, which are
  structurally unreconciled from birth; and the **contract's absent direction** — for
  every ratified decision in a prior phase spec with neither an entry nor a recorded
  drop, is the behavior in the tree? Absent → an explicit restore/drop ruling, a drop
  amending the source spec, so every decision reaches a terminal state and the walk
  shrinks close by close. It runs at **every** close: the one-time backfill runs once
  by definition, and the preserved-contract check's population — entries on touched
  surfaces — can never reach a behavior that never became an entry.
- **[adoption-only]** `close-out.template.sh` gains a third mode, **`docs-check`**:
  `git show --numstat` for `spec/PROJECT_INDEX.md` on a close-out docs commit, reported
  against an in-file budget of **25** added lines. **Log-only on every install** — it
  exits 0 even on its own errors and can never fail a step — joining the bare-commit
  class rather than the check mode, because the payload legitimately varies (one status
  line plus the backlog and friction entries a slice really produced). The file stays
  **verbatim**: no new placeholder, the index path canonical, the budget a constant.
  Seven proof cases and six mutations join `tools/close-out-check.py` (21 unit + 7 docs
  + 15 stop cases, 22 mutations, 0 survivors).

### Changed
- **[adoption-only]** `SDLC.template.md` — *Phase end* step 6 carries the reconcile
  pass (invariant 2: the template is the canonical statement); *Bookkeeping rules*
  gains **a recorded number is reconciled before it is read** and the **half-delivered
  split**; slice-loop step 12 names the budget and its observer; the checker note
  covers the third mode; step 8's mutation trigger and step 4's RED gain the
  characterization shape; *Product contract* gains the absent direction, and the
  backfill bullet inherits it.
- **[installable]** The **half-done marker grammar is split, not half-marked**
  (`end-phase.md`'s backlog bullet): the delivered part takes its own
  `— done (<commit>)` and retires; the remainder opens as a new numbered entry with
  fresh provenance. The grammar stays three-valued, and *unmarked* now means only
  *untouched* — previously a half-delivered entry took the unmarked branch and was
  indistinguishable from one nobody had touched.
- **[installable]** `end-slice.md` §9 names the number beside the rule and runs
  `docs-check` on the docs commit, quoting it in the hand-back (§10's detail list
  gains the line).
- **[installable]** **7.5 — the mutation check and RED reach a characterization
  slice.** Both steps were scoped to what a slice *added* (`end-slice.md` §5,
  `next-slice.md` §4), so a slice whose tests pin existing behavior triggered neither
  and recorded the evidence a README edit records — measured on an arc's
  highest-stakes slice, 129 tests over the module guarding a non-regenerable
  database. The mutation trigger now reads the other way round for such a slice
  (mutate the production code each new test pins, sample stated), and RED is
  **manufactured and still observed** (assert the wrong value first, watch it fail,
  then assert what the code does) rather than taking the zero-form.
- **[installable]** **7.4a/7.4b — the byte-safe revert is inlined, not dispatched.**
  `end-slice.md` §5 now states the mechanism: undo a mutation with
  `git checkout -- <path>` and confirm `git status --short` clean, never by writing
  the file's text back through a whole-file read-then-write, which normalizes line
  endings, trailing newline, and encoding — four working-tree corruptions in one arc.
  The vendored `mutation-testing` skill is **untouched**, so no invariant-3 divergence
  note is owed; the ruling (§67.7) rests on the adopter's own ledger measuring zero
  activations against roughly a hundred mutations run — a fix delivered by
  relevance-based dispatch is a fix delivered never.
- **[installable]** **7.6 — `change-verify` constrains the environment before it
  drives anything.** §3 now opens by enumerating what the run touches (credentials,
  data directory, outbound calls, queue, clock) and pointing each somewhere disposable
  or confirming it inert, with the isolation stated in the report beside §5's
  environment record. Recording the environment was previously the only environment
  step and it ran *after* the run: the specimen redirected the data directory, left
  the credentials alone, and minted a live OAuth token that read the owner's real
  calendar. Half-isolated is not isolated.
- **[installable]** **8.3 — an acceptance-checklist assignment is no longer
  terminal** (`plan-phase.md`, testability sweep): it names the path a real caller
  reaches the behavior by, or is flagged **test-only at plan time** with what would
  create the seam. Nothing downstream asked how an assigned item was reached, and the
  sweep was then cited as proof every exit criterion had an observer.
- **[installable]** **The §64 residue is closed** (`end-phase.md` step 2): a
  verification script's license depends on where it lives. A throwaway driver under a
  session temp directory is not a production write at all (0.25.0), so it needs none;
  committing one under the repo makes it production source and it takes the ordinary
  red-green path. Neither case is an exemption, and reaching for one is the signal the
  script wanted to be outside the repo.
- **[installable]** `sdlc-update.md` and the root README carry the mirrored 0.26.0
  transition note: the `docs-check` half arrives with the verbatim script, the
  invocation line does not, and a first close after updating should expect the
  reconcile pass to surface divergences accumulated under earlier releases.
- **[installable]** `sdlc-setup.md` names the third mode where the checker note is
  resolved — same line, nothing extra proven or offered, because a mode that cannot
  fail a step cannot lie about one.

## 0.25.0 — 2026-08-18

Two batches. **CLASSIFY** (`FEATURE_PLAN.md` §63.3 Class B, §64; owner-ruled
2026-08-17 into this release): both of the TDD guard's classifiers match *text*
rather than the artifact they name — a path string that is not a repo path, and
command text that merely mentions the runner. Both dialects, both false-positive
fixes, both field-measured in the seventh and eighth field reports filed the same
day. The cost they impose is the one that matters for a control: a guard that speaks
about acts that never happened teaches the operator to route around it.

README (`FEATURE_PLAN.md` §56.3 (e), owner-ruled 2026-08-15; built §62): the sixth
field report's §8 answered. `/sdlc-setup` neither created nor checked a human README
in either mode — New mode's scaffold list had no README entry, Existing mode read one
only as analysis evidence — so an adopted project's only human-facing run
instructions sat in PROJECT_INDEX's environment-gotchas section. Deliberately
lightweight, as measured: a minimal human entry point (what the app is, how to run
it, where the process docs live) — links, never a second home for process truth.

### Added
- **[adoption-only]** `templates/README.template.md` → `README.md` — name and
  one-liner, a Run block, and links to `spec/PROJECT_INDEX.md`, `spec/SDLC.md`, and
  `CLAUDE.md`, with the precedence comment (a spec file wins on disagreement; run
  detail longer than a command belongs in Environment gotchas). **Zero new
  placeholders**: it reuses Round 1's `{{PROJECT_NAME}}`/`{{PROJECT_ONE_LINER}}` and
  Round 3's owner-shell-verified `{{RUN_COMMAND}}`/`{{STOP_COMMAND}}`, resolved with
  the same values as `CLAUDE.md`'s Commands block.
- **[installable]** `sdlc-setup.md`: New mode's scaffold instantiates it beside
  `CLAUDE.md` (a pre-existing README is never overwritten — the Existing-mode offer
  applies instead); Existing mode's feedback halt gains the offer — absent → offer
  the template, present → the file stays the project's, but its documented run
  command is read against the owner-verified one and a disagreement is an owner
  finding at the halt (the recorded specimen: a documented run command that died at
  import for the owner while every agent-side run passed). The close-out exit check
  gains `README.md` when this setup instantiated it — a README setup did not write
  is not setup's to scan (invariant 4's scoping rule, ledger updated). The
  instantiated `README.md` is **project-owned** from that moment: both ownership
  tables carry it, and no update ever touches it.

### Changed
- **[adoption-only]** **A file outside the repository is no longer production
  source** — `templates/tdd-guard-claude.template.py` and
  `templates/tdd-guard.template.sh`. An absolute path not under the repo root kept
  its absolute form, failed `TEST_PATH_PATTERN`, matched the extension-only
  `SOURCE_GLOB`, and was charged the same refactor license as an edit to the module
  guarding an adoption's authoritative database. Measured over one arc: 13 denials, 5
  of them on a session scratchpad, and 12 writes licensed for `/end-phase` step 1's
  mandated `change-verify` pass — a command whose own text mentions no license
  anywhere (`FIELD_REPORT_2026-08-17.md` finding 3). A **relative** path stays in
  scope: it can only be relative to the resolved root, and skipping it would be a
  hole, not a scoping fix. The shell dialect never attempted the reduction at all, so
  this also closes a live misclassification there — an absolute path to
  `tests/conftest.py` matched neither `TEST_PATH_PATTERN` form and fell through to
  `SOURCE_GLOB`, charging a *test* edit as a production write.
- **[adoption-only]** **The test-command pattern is matched with quoted arguments
  stripped** — both guard dialects. `TEST_CMD_PATTERN` is substring-shaped by design
  (`*pytest*`, `*mvn*test*`), so against the raw string it fired on any command whose
  text mentioned the runner: a `git commit -m` quoting the RED command, an append
  writing a RED record — three spurious notices in one phase
  (`FIELD_REPORT_2026-08-17b.md` finding 2). Not Java-specific: every row of the
  recipe table has the shape, the `*pytest*` default included. Known cost, stated in
  both guards and the recipe: a runner reachable only inside a quoted argument
  (`bash -c "pytest"`) no longer counts. The compound-command check deliberately
  still reads the raw command — a stripping bug there would admit a genuine compound
  and record a false green.
- **[adoption-only]** `GATE_RECIPES.md`: the pattern table keeps its substring shape
  and gains the two rules above beneath it, each with its measured specimen and its
  stated cost.
- **[installable]** `sdlc-update.md` and the root README carry the 0.25.0 transition
  note (mirrored): neither fix arrives by updating — the instantiated guard is
  project-owned — with the shell dialect's extra consequence stated at the halt, and
  a `guard.log` read on the next real session as the confirmation step.

### Repo (not shipped in the bundle)
- `KIT_INVARIANTS.md`: invariant 4 restated with the conditional scope; the
  invariant-13 denominator list gains the Existing-mode README run-command read
  (mirrored in `/kit-check`, now "as of 0.25.0"). Root `CLAUDE.md`'s flow diagram
  and exit-check quote, and the root README's file tree, updated to match.
- `tools/tdd-guard-claude-check.py` and `tools/tdd-guard-check.py`: both classifier
  fixes pinned in both dialects, each with the negative case that keeps the fix from
  becoming a hole (a relative path still in scope; an absolute path inside the repo
  still production; a real run with a quoted argument still counted) and each with
  its own mutation, so the suites fail if either fix is reverted. The shell suite
  additionally pins `tests/conftest.py` by absolute path as a test edit — the
  misclassification the reduction closed.
- `FIELD_REPORT_2026-08-17.md` and `FIELD_REPORT_2026-08-17b.md` ingested (the
  seventh and eighth), triaged in `FEATURE_PLAN.md` §63; root `CLAUDE.md`'s report
  roster and the README file tree updated.

## 0.24.0 — 2026-08-15

PIN (`FEATURE_PLAN.md` §61, owner-directed 2026-08-15): the Claude hook-pin finding,
field-measured the same day at an adopter's 0.23.0 update. On Claude Code a hook
carrying the per-hook `"shell": "bash"` key **never fired** — on `Stop` and on
`PostToolUse` alike, no error, no log, no feedback — while an unpinned twin beside it
fired, measured on **both routes** (2.1.231 headless; 2.1.233 interactive, driven
via winpty — the CLI auto-updated between the same-day benches); the adopter's
pinned gate hook had been silently inert for an unknown span. The same pinned block
had measured working 2026-08-13 with the CLI version unrecorded: **version drift
under an auto-updating CLI**, not a route artifact — and nothing the kit ships
depends on the pin anymore. This is
the 0.18.0 launcher lesson recurring on the dialect that skipped the split, one layer
down: not the shell mangling the body, but the dispatch layer never running it.

### Changed
- **[adoption-only]** **Every Claude-dialect hook is launcher-neutral — the 0.18.0
  split, applied.** `templates/claude-gate.template.sh` (new) holds the gate-hook
  body with its placeholders (`{{SOURCE_GLOB}}`, `{{HOOK_LINT_CMD}}`,
  `{{HOOK_TYPECHECK_BLOCK}}`) → project-owned `.github/hooks/sdlc-gate-claude.sh`;
  `templates/skill-ledger-claude.template.sh` (new, no values) holds the ledger body
  → `.github/hooks/sdlc-skill-ledger.sh`; the close-out backstop block becomes an
  inline launcher-neutral `sh -c "… stop-check …"` (value-free, no file needed).
  `settings.template.json` now carries bare launcher lines only and **no `"shell"`
  key anywhere** — the guard blocks' `python …` lines were always neutral. The
  shipped wiring is byte-for-byte the shape field-proven on the adopter 2026-08-15:
  gate framed exit-2 on a deliberate lint error, ledger line read back from a real
  `Skill` dispatch, backstop classification logged from a real session stop.
- **[adoption-only]** **The hook-environment probe gains the dispatch check, and
  bench measurements record the CLI version.** `GATE_RECIPES.md` *The hook
  environment*: everything the probe measured was about the shell a hook would run
  in; none of it proved the CLI dispatches the hook, and a hook that never fires is
  invisible to every body-level probe. Item 4 now registers a pinned-vs-unpinned
  probe pair and reads the markers back. The recipe's pin claims (backstop wiring,
  ledger paragraph, prove-by-firing) are re-stated as dated per-route measurements;
  `COPILOT.md`'s mapping rows updated to the split artifacts.
- **[installable]** `sdlc-setup.md`: the Claude gate hook installs as a pair
  (script instantiated, settings block a bare launcher); the ledger accept installs
  the script beside the block, and a decline installs neither; the backstop block
  is the launcher-neutral form; the close-out exit check's scope gains
  `.github/hooks/sdlc-gate-claude.sh`.
- **[installable]** `sdlc-update.md` and the root README carry the 0.24.0
  transition note (mirrored): none of this arrives by updating — the settings file
  and hook scripts are project-owned — and until the rewire lands by hand, a Claude
  project's gate hook, ledger, and backstop **may never have been running on some
  routes**. The 0.22.0 note's "load-bearing pin" sentence now points forward
  (crossing both releases installs the 0.24.0 form directly, the 0.16.0→0.18.0
  precedent).

### Repo (not shipped in the bundle)
- `tools/gate-hook-check.py` — the Claude suite reads the body from its new
  template home and locates every wiring block **by matcher, never by array
  index**: through 0.23.0 it read `PostToolUse[0]`, which 0.21.0's guard blocks
  had silently re-pointed at the observe-test launcher — the Claude gate hook was
  **unproven from 0.21.0 until 2026-08-15**, the suite passing while testing the
  wrong block. New wiring cases pin the bare launcher lines and the
  no-`"shell"`-key property so the measured-dead pin cannot be silently
  reintroduced. Both dialects green under both parsers after the change.

## 0.23.0 — 2026-08-15

CONTRACT (`FEATURE_PLAN.md` §56–§57, owner-ruled 2026-08-15): the product contract —
the sixth field report's P0 answered. Report §§2–5 collapsed to one root cause: no
artifact stated what the product currently does, so nothing downstream could be
obligated to preserve it — a Phase-01 owner-ratified dashboard behavior was absent
from the adopter's tree with every gate, test, and review green, and its only schema
remnant was deleted by a later cleanup slice as an unconsumed artifact.

CONTEXT (`FEATURE_PLAN.md` §59, owner-directed 2026-08-15): two context-engineering
fixes grounded in adopter measurements. A real adoption's `spec/PROJECT_INDEX.md`
reached 143.6 KB / 1,820 lines — 69% of it deferred backlog — read by every fresh
session at start, because growing sections gain entries at every slice close and
nothing ever removes a closed one; and every daily command loaded the whole ~40–50 KB
`spec/SDLC.md` to read a handful of one-line facts scattered through its doctrine.

### Added (CONTEXT)
- **[adoption-only + installable]** The index's exit path: `SDLC.template.md`
  *Bookkeeping rules* gains the closed-item retirement rule, and `/end-phase`
  post-merge bookkeeping executes it — from the two growing record sections,
  backlog entries whose line carries a closing marker (`— done (<fix commit>)` /
  `— dropped (owner, <date>)`, written by the backlog presentation as each verdict
  is taken) and friction lines
  `absorbed` more than a phase ago move
  **verbatim** to `spec/PROJECT_INDEX_HISTORY.md` (created by the command on first
  retirement, one dated section per phase close, numbering and provenance preserved
  so old references resolve; Environment gotchas are bounded — delete when fixed —
  and never retire). An entry without its marker never retires, and the step
  re-reads what it moved and pulls back any entry lacking one — the visible
  failure, now on invariant 13's list. The retro's closed-item sweeps read the
  history file too, all sections, not only the window's (repeat counts are
  cross-phase by nature) —
  retirement splits that population, and a sweep reading only the index has a
  denominator it did not enumerate. `CLAUDE.template.md`'s spec-loading table gives
  the history file its only trigger: never at session start.
- **[installable]** `/plan-phase` step 5 (and `SDLC.template.md` phase-start step 3):
  the phase spec stays lean enough to be read whole at every slice — bulk research
  and interview detail go to a linked appendix file with its own spec-loading row
  (a real adoption's 173 KB phase spec taxed every session of its arc).

### Changed (CONTEXT)
- **[adoption-only]** `SDLC.template.md` restructured around a *Records* section:
  every per-project value the commands read (scope, gate commands, baseline,
  coverage floor, CI line, hook/environment line, the guard/ledger/close-out notes,
  model policy) now lives in one bounded section — a command session loads those
  lines, not the doctrine — with the governing rules unchanged below it (*The Gate*,
  *Gate baseline*, *Coverage floor* keep their headings and text). The values moved;
  no rule changed.
- **[installable]** The four daily commands, `/sdlc-retro`, and `CLAUDE.template.md`'s
  spec-loading table point their `spec/SDLC.md` reads at *Records* (gate, baseline,
  checker invocation, model policy). On a spec not yet restructured the pointers
  degrade soft — the facts are the same lines at their old positions.
- **[installable]** `sdlc-update.md` and the root README carry the second half of the
  0.23.0 transition note (mirrored): the *Records* fold moves recorded values
  verbatim — never re-derived from the template; the history file is created by
  `/end-phase`, nothing to create at update time; `CLAUDE.md`'s table diff arrives
  by hand.

### Added (CONTRACT)
- **[adoption-only]** `templates/PRODUCT_CONTRACT.template.md` →
  `spec/PRODUCT_CONTRACT.md` (project-owned, placeholder-free, seeds empty): the
  current-truth statement of owner-ratified externally observable behavior — one
  line per behavior, grouped by surface, each naming its ratifying decision
  (`P<NN> D<M>`) and its enforcement (`pinned: <test>` | `claim-only (<date>)`,
  invariant-14's grammar at product altitude). Current truths only: phase specs stay
  the decision record; a behavior leaves the contract only by ratified retirement,
  never by omission. A closing *Trust boundaries* section carries high-consequence
  invariants (untrusted-data classifications, scheme/rendering policies).
  `SDLC.template.md` gains the canonical *Product contract* section: read at phase
  boundaries only (slices inherit entries via the phase spec — context minimization
  untouched), the pinned-test rule, the deletion rule, and the mid-flight backfill.
- **[installable]** `/plan-phase` gains the **preserved-contract sweep**: the
  contract's entries on surfaces the phase touches are carried into the spec's new
  *Preserved Behaviors* section with their pins; an entry the phase would remove or
  alter is an owner question (halt 1/3), never a planning decision; when a touched
  surface **consumes** data the contract classifies untrusted, those invariants are
  re-read — the consumer-side blind spot the field report named.
- **[installable]** `/end-phase`: halt 4 records a **per-item verdict** on the
  acceptance checklist (met / deferred / dropped — an unmet item without a recorded
  disposition is the halt not finished); the whole-arc review gains the
  **preserved-contract check** (`preserved contract: <finding, file and line |
  clean | n/a>` — each entry on a rewritten surface still names a pin that exists
  and ran in this arc's gate); post-merge bookkeeping gains the **contract
  reconcile** (met behaviors enter the contract, pins named; the one-time
  owner-confirmed backfill offered where the contract is empty with merged phases
  behind it).
- **[installable]** `REVIEW_LENSES.md`: the unconsumed-artifact lens's fix path now
  searches the contract and ratifying specs before any deletion — a hit is a spec
  conflict (halt 3), not a cleanup (field specimen: a dead-artifact cleanup deleted
  the remnant of a ratified behavior); the disposal-intent lens covers deleting or
  gutting a contract-pinned test (retires only by contract edit). Trigger summaries
  updated in `/end-slice` §4 and `SDLC.template.md` (slice-loop step 7 and phase-end
  step 4).

### Changed (CONTRACT)
- **[installable]** `sdlc-setup.md` instantiates the contract in both modes; Existing
  mode seeds it **empty by design** — backfill at setup would be invented facts; the
  owner-confirmed backfill is `/end-phase`'s job at the first phase close.
- **[installable]** `sdlc-update.md` and the root README carry the 0.23.0 transition
  note (mirrored, per the update procedure's two-statement rule): the file arrives
  by hand, the spec wins until the `SDLC.template.md` diff is folded, the contract
  starts empty on purpose.
- **[adoption-only]** `CLAUDE.template.md`'s spec-loading table gains the
  contract's row (phase boundaries only — never per-slice).

## 0.22.0 — 2026-08-14

VER.3 (`FEATURE_PLAN.md` §52, owner-approved 2026-08-13): the close-out checker's
stop-time backstop — the enforcement seat VER.1 reserved, filled after its own
pre-registered probe, logging trial, and deny ramp (all six criteria met on both
dialects, §52.8). Plus the `change-simplify` redirect and the lens-attribution
contract (§53–§54, owner rulings 2026-08-14), closed out by the pre-release
`/kit-check` (§55), whose sixteen fixes ride along.

### Added
- **[installable]** **The close-out checker gains a `stop-check` mode and an
  optional stop-hook wiring per CLI — the backstop for the `/end-slice` escape.**
  The updated `sdlc-close-out.sh` reaches adopted projects automatically
  (kit-owned, the 0.20.0 precedent); the wiring below is offered, never auto-installed.
  `templates/close-out.template.sh` (the parse now shared by both modes) classifies
  the session's *unpushed* commits at stop time: a **defective** record (a key
  missing, empty, or duplicated) logs a would-block naming the commit and problems;
  a **bare** commit (no record keys) flags only when the TDD guards' session state
  shows slice-loop work, and that class is log-only by design. `stop-check` fails
  **open** (its errors log and exit 0) where `check` stays fail-closed — one file,
  both directions, each stated in its header. Wiring: new
  `templates/close-out-hook.template.json` → `.github/hooks/sdlc-close-out.json`
  (Copilot, `agentStop`, verbatim, kit-owned like its `.sh` sibling) and a `Stop`
  block in `settings.template.json` behind the `"shell": "bash"` pin (measured
  2026-08-13: the pin holds on `Stop`, runs Git Bash, delivers the payload on
  stdin). Offered by `sdlc-setup.md` step 6 beside the checker install, two-state
  recorded in the same `{{CLOSE_OUT_CHECK_NOTE}}` line; `GATE_RECIPES.md` carries
  the recipe and the measured facts; logging mode always — blocking is armed later
  via `.git/sdlc-close-out/deny-enabled`, and never by setup. The armed mode is
  bench-proven on both dialects (2026-08-14 deny ramp, all six pre-registered
  criteria): a blocked session on either CLI received the reason and amended the
  commit with the honest stated-skip form rather than fabricating evidence.
- **[installable]** **`change-simplify` redirected after three arcs without a
  catch** (owner ruling 2026-08-14, `FEATURE_PLAN.md` §53; the skill is now on a
  final clock — one confirmed catch in two arcs or deletion). Three direction
  fixes, built from the founding miss (a duplicated `LogCaptor` test helper this
  pass called "nothing to do" and `diff-review` caught on the same diff): test
  code is named in scope; the Reuse axis is **searched, not eyeballed** — every
  added symbol checked against the repo before "no duplication"; and the report
  gains per-axis verdicts with the Reuse search named, so "nothing to do" is
  distinguishable from "did not look".
- **[installable]** **Lens verdicts are now attributed** (owner ruling 2026-08-14,
  `FEATURE_PLAN.md` §54: the three STD lenses survived their audit only because
  no catch *could* be credited to a lens — the review never named one).
  `REVIEW_LENSES.md`'s preamble states the contract — an applied lens reports
  `<lens>: <finding | clean>`, a review applying none writes `no lens triggered` —
  and `end-slice.md` §4, `end-phase.md`'s arc review, and `SDLC.template.md`
  step 7 mirror it. The three lenses are on a final two-arc clock that only
  lens-named catches satisfy.
- **[installable]** **`sdlc-update.md` learns the 0.22.0 transition**: the checker
  script updates automatically (its new mode arrives with the file), the wiring is
  offered where the checker note predates the backstop, a recorded decline is
  settled; `.github/hooks/sdlc-close-out.json` joins the kit-owned classification
  row and pathspec, and the ownership table's `.github/hooks/*.json` project row
  now names it as the exception.

## 0.21.0 — 2026-08-12

The sdlc-kit#6 doc batch (`FEATURE_PLAN.md` §49, owner-approved 2026-08-12): the
Phase 04 retro's two confirmed findings, each a check trusting a record its tooling
never produces. Plus VER.2 (`FEATURE_PLAN.md` §50): the §48 deny-message reword and
the Claude Code TDD-guard dialect, built from the §31.12 probe run and proven
offline and live before entering the tree. Closed out by the pre-release
`/kit-check` pass (§51), whose fixes ride along below.

### Added
- **[adoption-only]** **The TDD-ordering guards gain a Claude Code dialect —
  `templates/tdd-guard-claude.template.py` → `.github/hooks/sdlc-tdd-guard.py`,
  offered per CLI, logging mode first.** Same state machine as the Copilot pair
  (G1 observed-red + refactor license, G2 stop check), shared `.git/sdlc-tdd/`
  state and deny flag; every signal path rebuilt from the 2026-08-12 probe
  (§50): observation reads the **event split** (`PostToolUse` fires only on
  success; failures arrive as `PostToolUseFailure` with the exit code as a text
  header of `error`), matchers cover **`Bash|PowerShell`** (the shell tool's
  hook-visible Windows name is `PowerShell` — the display-name trap a third
  time), hook command lines are shell-neutral `python` launchers (the default
  Windows hook shell is PowerShell; the undocumented per-hook `"shell"` key is
  deliberately not relied on), deny uses the documented JSON
  `permissionDecision` form, Stop honors `stop_hook_active` under the
  documented 8-cap. `settings.template.json` carries the four hook blocks
  (setup removes them on decline, ledger-style); `sdlc-setup.md`'s offer is now
  both-CLIs; `sdlc-update.md` re-offers to Claude-Code-only projects whose
  guard note recorded the old CLI fact rather than a decline. Proof:
  `tools/tdd-guard-claude-check.py` — 33 cases, 12 mutations, all caught — and
  live logging-mode bench sessions on both guard paths (violation + full
  red-green cycle), recorded in the bench's `ENF_PROBE_NOTES.md`. Timeout fail
  direction is undocumented and stated as such (inv 15).

### Fixed
- **[adoption-only]** **The refactor license no longer says "close-out"
  (FEATURE_PLAN §48, field-confirmed by sdlc-kit#6 finding 3).** The guard's deny
  message and the `{{TDD_GUARD_NOTE}}` text named the license's cases under a
  "close-out" label, and a literal reader mid-slice bounced off the word — twice
  observed, once at the cost of a whole skill going unused. Both now name the case,
  not the phase: "a behavior-preserving edit at any point in the cycle (refactor,
  simplification, mutation testing — including a temporary mutation to prove a test
  of existing behavior bites)". The script header's origin-story sentences stay.
  **[installable]** half: `sdlc-setup.md`'s note-resolve wording (the third site the
  §48 list missed) states the same. Hand-apply: reword the deny message in
  `.github/hooks/sdlc-tdd-guard.sh` and the guard note in `spec/SDLC.md` to the new
  template text.
- **[installable]** **The skill-activation ledger's evidence claim is scoped to what
  the hook can see.** The ledger records **tool-dispatched** activations only: an
  owner-typed slash command is injected by the CLI with no tool call and writes no
  line — on both CLIs, since Claude Code's `.claude/commands/` are harness-expanded
  and never dispatch the `Skill` tool either. Field evidence (sdlc-kit#6 finding 1):
  a four-phase ledger, alive and faithful for every tool-dispatched skill, held zero
  lines for its slash-typed slice closes, and the retro sweep's first draft read
  that absence as "end-slice never ran". `/sdlc-retro`'s step-evidence sweep now
  states the bound and rules a missing line for a slash-invocable command **no
  signal either way**; the offer/record wording in `sdlc-setup.md`, `sdlc-update.md`,
  and `GATE_RECIPES.md` says "tool-dispatched" wherever it said "skill activation".
  **[adoption-only]** half: the `{{SKILL_LEDGER_NOTE}}` comment in
  `SDLC.template.md` requires the resolved note to carry the same bound —
  hand-apply: add the sentence to the skill-ledger note in `spec/SDLC.md` (one
  sentence: the ledger records tool-dispatched activations only; a missing line for
  a slash-invocable command is no signal either way).
- **[installable]** **The coverage-floor ratchet works on stacks whose check prints
  no figure and whose threshold lives outside the workflow file.** The old bullet
  assumed CI prints a coverage percentage and the threshold lives in the CI workflow
  file; on a Maven/JaCoCo adoption `jacoco:check` prints only pass/fail — the
  ratchet could never fire — and the threshold lives in the build file, so "assert
  the two homes agree" named the wrong home (sdlc-kit#6 finding 2). `/end-phase` now
  reads the measured number off the enforced run's own output — CI's printed figure
  where one exists, else the coverage report artifact the same run produced — and
  sets the threshold "in whichever artifact carries it"; re-running coverage outside
  the enforced invocation stays forbidden. `/plan-phase`'s testability-sweep example
  updated to match. **[adoption-only]** half: `SDLC.template.md`'s *Coverage floor*
  paragraph and phase-end step 6 restated the same way — hand-apply: replace the
  *Coverage floor* procedure paragraph in `spec/SDLC.md` with this release's
  template text (or fold the two changes: figure source and threshold home).
- **[adoption-only]** **The pre-release `/kit-check` pass: the Claude-guard dialect's
  derived statements catch up (invariant 7).** `reference/COPILOT.md` still declared
  the TDD guards Copilot-only in three places after the dialect entered the tree —
  the mapping-table row, the "Copilot-only by nature" sentence, and the guard
  section, whose deferred-port rationale is now recorded as resolved by the
  2026-08-12 probe. And `SDLC.template.md`'s phase-end Notes-cell vocabulary gains
  the failure form `/end-phase` already records — hand-apply: add
  `deploy NOT verified — <what was seen>` to the deploy bullet's Notes-cell forms in
  `spec/SDLC.md`. **[installable]** half: `skills/diff-review/SKILL.md` no longer
  implies `/code-review` exists on both CLIs (it is Claude Code only, as
  `/end-slice`, `/end-phase`, and the process file already said).

## 0.20.0 — 2026-08-10

VER.1 (`FEATURE_PLAN.md` §37.4, design pre-registered as §46 before any code,
owner-approved 2026-08-10): the close-out evidence record stops being prose-only —
a script now fails loudly when a slice commit's record is silently absent. Includes
the pre-0.20.0 `/kit-check` fixes (§47) — the largest being the delivery gap: the
update path's new-files clause, both classification scripts, and both denominator
checks were blind to the one file this release adds; all now name it.

### Added
- **[installable]** **The close-out evidence checker: `templates/close-out.template.sh`
  → `.github/hooks/sdlc-close-out.sh`, both CLIs, always, verbatim.** A dependency-free
  POSIX sh script that reads the slice commit body off `git log` and verifies the
  R5 record **structurally**: `RED:` at least once, `quality:` / `mutation:` /
  `verify:` exactly once each, every line non-empty after the colon — presence or
  stated-skip form, never omitted, with duplicates of the singletons failing because
  nobody knows which line is the record. Presence only, never truth — its own pass
  output says so — and its failure message steers to the true record ("never invent
  evidence the session did not produce"), not to manufacturing one. Exit 0/1/2
  (complete / incomplete / cannot check); it **fails closed** as a command step, the
  deliberate opposite of the hook fail-open rule. Kit-owned at update time: it takes
  no project values (the sole `.github/hooks/` file that doesn't). Proof:
  `tools/close-out-check.py`, a 21-case corpus (every skip form, each key
  missing/empty/duplicated, mid-line lookalikes, CRLF, two verbatim adopter record
  bodies) plus 8 mutations, all caught; S4 dialect agreement proven through the
  PowerShell→sh chain and live in a Copilot CLI session.
- **[installable]** **`/end-slice` gains step 8, "Verify the record" — and renumbers
  again**: PROJECT_INDEX 8→9, hand-back 9→10. The step runs the checker on the commit
  just made — the artifact `/sdlc-retro` reads, not a draft — in the agent's shell
  tool, taking the recorded invocation for the CLI running the session, quotes its
  output in full either way, and remediates INCOMPLETE by `git commit --amend` with
  the real outcome or the stated-skip form, before anything is pushed. The same file
  gains the `RED:` zero-form in its step-7 record contract (next entry), and the
  hand-back inventory now lists the record check's quoted output.
- **[adoption-only]** **The `RED:` zero-form closes a contract gap the checker design
  surfaced**: a slice with no behavior batches (docs, config — the contract's own
  `verify:`-skip examples) had no legal `RED:` line, since "one per behavior batch"
  and "never omitted" are unsatisfiable together at zero. `SDLC.template.md` step 10
  and `end-slice.md` step 7 now name `RED: none — no behavior batches this slice`.
  `SDLC.template.md` also gains slice-loop step 11 (verify the record; 11→12, 12→13)
  and the `{{CLOSE_OUT_CHECK_NOTE}}` placeholder beside the gate — the proven checker
  invocation per installed CLI, each form run before recorded, machine-scoped like
  its sibling notes, resolved by setup's step 6, which now installs the
  checker and proves it by watching it fail INCOMPLETE against a pre-record commit
  (a New-mode repo defers that proof to setup's own close-out commit; a re-adoption
  whose `HEAD` already carries a record proves against an older ref).
  Measured 2026-08-10 and recorded where setup will need it: Copilot CLI's shell
  tool on Windows resolves no `sh` (and its PATH's `bash` is WSL's, the corrupting
  route); there the
  working invocation derives sh from the git on its PATH, and the note carries the
  literal proven form.

## 0.19.1 — 2026-08-09

The FBK batch (`FEATURE_PLAN.md` §44, owner-approved 2026-08-09): every hook's
feedback audited against one criterion — usable context for the model, on failure
*and* on success. Plus the pre-0.19.1 `/kit-check` fixes below.

### Added
- **[adoption-only]** **Counted test observations are spoken, completing the 0.19.0
  spoken-refusal fix.** That fix left counted runs silent, so the guard's state
  machine stayed invisible on the success side: a session learned its run counted
  only by the next deny not arriving. `observe-test` now echoes each counted run as
  postToolUse `additionalContext` — the state fact it produced, never an
  instruction. GREEN: the stop guard is satisfied, with the reminder that full-suite
  assurance stays the end-slice gate's job (the any-counted-green ruling, spoken
  where it applies). RED: the write license it earned — or, when no test file has
  been edited this session, that it licenses nothing yet, because a message claiming
  a license G1 would refuse is confidently wrong at the exact moment it is trusted.
  Refused runs speak as before. Suite grows to 50 cases and two new mutations
  (re-silencing the counted GREEN, and the counted REDs, must both be caught —
  seventeen total). `sdlc-tdd-guard.sh` is project-owned: existing projects get this
  as a hand-apply; the `.json` launcher is unchanged.

### Fixed
- **[adoption-only]** **The Claude Code gate hook frames its lint failure instead of
  dumping raw linter output.** Through 0.19.0 the failure branch emitted the linter's
  output alone — no statement of which hook fired, which file it checked, or what is
  expected — while the Copilot dialect always framed. Both dialects now open with
  "SDLC gate hook: lint/typecheck failed on the file just edited. Fix it before
  continuing: \<file\>", and the empty-typecheck echo (a stray blank line) is gone.
  `.claude/settings.json` is project-owned: hand-apply for existing Claude Code
  adoptions.
- **[adoption-only]** **The Copilot gate hook says when it truncates.** `emit()` caps
  `additionalContext` at 8000 characters; through 0.19.0 the cut was silent, so lint
  output clipped mid-error read as complete — the silent-failure shape the hook
  exists to refuse, in its own output. The capped text now ends with
  `…[truncated by the gate hook at 8000 chars]`, inside the cap. `sdlc-gate.sh` is
  project-owned: hand-apply; the `.json` launcher is unchanged.

### Fixed (pre-0.19.1 `/kit-check`)
- **[installable]** **The update procedure now names the 0.19.0 and 0.19.1
  hand-applies.** Neither release had a transition note despite seven
  hand-apply-bearing changes between them — the first hook-changing releases to
  skip the 0.16.x/0.18.0 precedent. `sdlc-update.md` step 5 and the root README's
  update section now carry a combined note (four 0.19.0 guard fixes, three 0.19.1
  hook-feedback fixes, all template-diff hand-applies, launchers unchanged), and
  the README's "adoption-only… affects new adoptions, not yours" claim now states
  the standing exception: template changes to project-owned files reach existing
  projects only by hand.
- **[installable]** **CLI-specific tools are no longer asserted as universal.**
  `AskUserQuestion` (a Claude Code tool, absent from `COPILOT.md`'s mapping) is
  qualified per-CLI at its six sites in four commands; `end-slice.md`'s commit
  step names both CLIs' multi-line literal forms (heredoc on a POSIX shell tool,
  here-string on PowerShell) instead of prescribing "the Bash tool with a
  heredoc"; `sdlc-setup.md`'s no-hook branch now names the third home of the
  edit-time-hook claim (`CLAUDE.md`'s *Runtime Conventions* Enforcement clause),
  which carries no placeholder and so nothing else flags — a declined-hook
  adoption would otherwise ship a CLAUDE.md asserting edit-time enforcement that
  does not exist.
- **[adoption-only]** **Reference-doc reconciliations.** `COPILOT.md`'s
  unresolvable "R5.3" batch reference removed; the `disable-model-invocation`
  tension settled from in-tree history (the field arrived with the vendored
  `hypothesis-tests` copy — `SKILLS.md` now records it and its per-CLI meaning,
  `COPILOT.md` scopes "deliberately not adopted" to kit mechanism);
  `GATE_RECIPES.md`'s dated proof paragraph re-stamped 2026-08-09 count-free (it
  certified a body 0.19.1 rewrote — the 0.16.0 specimen recurring) and the bench
  anchored at first use; the guard-note rationale in `SDLC.template.md` and setup
  updated for a guard that now speaks (the note is proactive, the guard's
  messages reactive); the guard suite's hardcoded "fifteen ways" corrected to
  derived-only.

## 0.19.0 — 2026-08-08

### Fixed (pre-0.19.0 `/kit-check` batch)
- **[installable]** **The guard descriptions sessions actually read caught up with
  the guard.** `sdlc-update.md`'s re-offer bullet still described the 0.16.0
  semantics ("deny a production write when no failing test has been observed, and
  block a stop while the suite is red") — wrong on the refactor license, the
  any-counted-green denominator, and session scoping, and it is the text an owner
  reads when deciding the re-offer. Also in the same batch: `end-slice.md` qualifies
  `/code-review` as Claude Code only (its `end-phase.md` sibling always did) and
  states the project-convention-wins rule at the commit recipe; `next-slice.md`'s
  merge-drift gate run points at the recorded definition and baseline;
  `sdlc-update.md` and the root README now treat a recorded *Agent CLI:* line the
  repo's own artifacts contradict as a finding, not a value to proceed on;
  `sdlc-setup.md`'s close-out points at the recorded *Kit home repository* line
  instead of a hardcoded URL, qualifies its final gate run and measured violation
  counts with the shell they ran in; `change-verify`'s re-entry pointer names the
  step that runs (3), not just the one that specifies (2).
### Changed (pre-0.19.0 `/kit-check` batch)
- **[adoption-only]** **The guard note's required content now states all three
  licenses-and-rules, and the disposal-intent trigger reached the canonical file.**
  Three findings converged on the same gap: the refactor license was documented
  only in GATE_RECIPES (not installed) and the guard's own deny message, while the
  `{{TDD_GUARD_NOTE}}` required content — whose stated purpose is "nowhere else the
  session reads at slice time says them" — never mentioned it, and the
  disposal-intent lens pointed reviewers at the note for exactly that content. The
  note's required content (template comment + setup bullet) now carries the third
  rule, the mode-deciding flag file, the per-clone caveat, and the proof record;
  `SDLC.template.md`'s slice-loop lens-trigger list gains the §41 disposal-intent
  trigger `end-slice.md` already had (the direction that mattered: the canonical
  file wins, and it was the one missing the newest lens); the mutation check names
  its environment (the session's shell, the gate's own scope) in both homes.
  Root-doc side, not shipped: the stale "four `{{HOOK_*}}`" count in `CLAUDE.md` and
  `KIT_INVARIANTS.md` (GATE_RECIPES documents eight plus two prose ones), the
  retro's ledger-alive precheck added to invariant 13's denominator list, the root
  README's update step 6 acknowledging accepted-offer artifact writes with the
  do-them-last rule, and the bundle README's project-owned enumeration gaining the
  0.18.0 ledger hook. Three design-shaped findings deferred with revisit conditions
  (`IMPROVEMENT_PLAN.md` §13); five discarded with reasons recorded in
  `FEATURE_PLAN.md` §43.

### Added
- **[adoption-only]** **The TDD guard's declared refactor license — the second TDD
  license G1 was missing.** Through 0.18.0 G1 licensed a production write only through
  a fresh red, so the behavior-preserving close-out passes the kit itself installs
  (`change-simplify`, mutation testing) had no lawful path once the slice was green.
  Measured in the field (ai-news-dashboard Phase 03, 2026-08-08): three consecutive
  slices ran synthetic test-edit/red cycles at close-out, and one legitimate
  simplification was dropped as not worth the dance — the session was observed
  deriving the full bypass recipe before declining on effort, not principle. A
  production write is now also allowed while `.git/sdlc-tdd/refactor-license` exists
  **and** a green run has been observed this session. The file is the session's own
  one-line declaration (step and move); every write under it is logged with that line
  so `diff-review` can audit the window, a test edit revokes it, a new session clears
  it, and it survives reds on purpose — mutation testing's expected reds and the
  revert of a failed refactor move are production writes too, with G2 still refusing
  a red stop. The deny message names both ways out. Suite grows to 42 cases and three
  new mutations (a bare declaration must not license, the revocation must not be
  dropped, the license must not leak across sessions). Like the entry below, this is
  a hand-apply for existing projects; the `.json` launcher is unchanged.

### Fixed
- **[adoption-only]** **The TDD guard speaks when it refuses to count a test run.**
  Through 0.18.0 the observe hook wrote a refusal (compound command, or a payload with
  no exit-code trailer) only to `.git/sdlc-tdd/guard.log` and emitted nothing, so the
  session learned about it at its next unexplained deny. Measured in the field
  (ai-news-dashboard Phase 03, 2026-08-08): three thrash episodes, misattributed
  beliefs that compile-failure reds and `-Dtest=` selectors do not count (both false —
  the guard reads exit codes only), and a probe of the separator list, all downstream
  of the silent refusal. Both refusal shapes now emit the reason and what IS allowed
  ("flags and single-test selectors are fine; use the runner's quiet flag, not a
  pipe") as postToolUse `additionalContext` — the same measured schema the gate hook
  uses; counted runs stay silent. Suite grows to 35 cases and a ninth mutation
  (re-silencing the refusal must be caught). `sdlc-tdd-guard.sh` is project-owned:
  existing projects get this as a hand-apply; the `.json` launcher is unchanged.
- **[adoption-only]** **A single `&` now refuses to count, like every other
  separator.** Through 0.18.0 the guard's compound-command list caught only the
  doubled forms (`&&`, `||`) plus `;` and `|`, so a single-`&` compound's exit code
  could record a false observation; the field's `cmd /c "… & …"` probe (2026-08-08)
  was refused only by the `;` inside its expanded `PATH` value — luck, not design.
  The separator classes are now single-character (`;`, `&`, `|`), which covers the
  doubled forms by containment. Suite grows to 44 cases and a thirteenth mutation
  (regressing to the doubled-only list must be caught). Hand-apply, same file as
  above; the `.json` launcher is unchanged.
- **[adoption-only]** **The stop guard is session-scoped: no writes, nothing to
  guard** (owner-decided 2026-08-08). Through 0.18.0 G2 fired on every `agentStop`
  unconditionally, so a session with no production write and no test edit —
  `/plan-phase`, docs, bookkeeping, `/sdlc-retro` — could not stop clean in deny
  mode, refused with "no green test run has been observed" against work that runs
  no tests by design (masked so far by logging mode, where it only wrote
  WOULD-BLOCK lines). G1 now records when a production write actually goes through
  (`.git/sdlc-tdd/prod-write-observed`, cleared per session like every other
  observation), and stop-check stands down when neither that marker nor a test
  edit exists. A denied write arms nothing — the tree never changed — while a test
  edit alone still arms the guard, because a written test never run is exactly the
  never-ran stop G2 exists to refuse. Suite grows to 48 cases and two new
  mutations (dropping the stand-down, and arming from a denied write, must both be
  caught — fifteen total). Hand-apply, same file as above; the `.json` launcher is
  unchanged.
- **The stop guard's green is documented as any counted green — division of labor,
  not a gap** (sdlc-kit#5 finding 4, owner-decided 2026-08-08). A targeted
  single-test green satisfies G2 by design: full-suite assurance is the end-slice
  gate's job, and the backstop never runs tests inline. Stated in the guard header
  and required content for the `spec/SDLC.md` guard note (template comment + setup),
  so the boundary is written where sessions and owners actually read.

### Changed
- **The guard note now states the two rules the guards impose on every session**
  (sdlc-kit#5 finding 5): a test run registers only as a single bare command (flags
  and single-test selectors are fine), and the stop guard's green is any counted
  green. Nowhere else a session reads at slice time said either — the vendored TDD
  skill stays un-diverged (inv 3); the coordination lives in the note that exists
  exactly when the guards do. Existing guard-running adoptions extend their note by
  hand.
- **New review lens: the disposal-intent test** (`REVIEW_LENSES.md`, trigger added
  to `/end-slice`). A test added and then deleted, skipped, or gutted by the same
  slice — or a new test reaching into mock-policy-fenced internals under armed
  guards — is a key, not a test: the write it licensed merged having been "tested"
  by nothing that survives. Derived in the field before it was ever executed
  (2026-08-08); the refactor license removed the price advantage, this lens covers
  the residue.

## 0.18.0 — 2026-08-07

The observability release, plus a discovery that reshaped every Copilot-dialect hook
the kit ships. The OBS batch (`FEATURE_PLAN.md` §38) added the skill-activation
ledger — machine evidence of which skills actually ran, closing the gap where
presence is not activation — and re-verified `COPILOT.md` against live sources
(two tracked upstream issues had moved: prompt files are declined-for-skills, so the
command packaging is permanent; the hook tool-name vocabulary is now documented).
Building the ledger surfaced the release's biggest fact: **the hook shell follows the
launching shell's PATH, and the WSL launcher route re-parses hook command lines**,
corrupting backslashes and `$(cat)` — which had silently disabled the TDD guards on
that route and made the gate hook report a *false* "no JSON parser" on every edit.
All three hooks are now boundary-proof by construction: bare launcher lines in JSON,
logic in script files that never cross the boundary, each pinned by its proof suite
and proven live on both launcher routes.

**Updating an adopted project — three hand-applies, all project-owned:**
(1) the TDD-guard pair: replace `.github/hooks/sdlc-tdd-guard.json` with the 0.18.0
template verbatim (it inherits the offline proof) and apply the small root-defaulting
diff at the top of `sdlc-tdd-guard.sh`; (2) the gate hook: `.github/hooks/
sdlc-gate.json` becomes a bare launcher you replace verbatim, and the logic moves to
a new `.github/hooks/sdlc-gate.sh` instantiated from `templates/copilot-hook.
template.sh` with the source glob, lint command, and typecheck block read out of your
current JSON before replacing it; (3) re-run the hook proof (a deliberate lint error
must produce feedback) and the hook-environment probe, **launched the way your
operator actually launches the CLI** — the hook shell is per-launcher, and a proof
certifies only the route it ran on. `/sdlc-update` step 5 carries the full notes,
including the offer-when-absent path for the new ledger.

### Added
- **[adoption-only]** **The skill-activation ledger** — an optional, logging-only
  hook on both CLIs appending one timestamped line per skill activation to
  `.git/sdlc-skill-ledger.jsonl` (`templates/skill-ledger.template.json` on Copilot;
  a `"Skill"`-matcher block in `settings.template.json` on Claude Code). Offered at
  setup, never imposed; declines recorded with their date under the two-state rule.
  Probe-proven first: skill invocation fires the post-tool-use event under
  `toolName: "skill"` / `tool_name: "Skill"`, relevance-based activation logging
  identically to explicit (`FEATURE_PLAN.md` §38.2).
- **[installable]** `/sdlc-retro`'s step-evidence sweep reads the ledger as machine
  evidence, with its negative case stated: a silent ledger reports "hook health
  unknown", never per-skill no-evidence. `/sdlc-update` gains the ledger
  offer-when-absent branch with both contradiction directions reachable.
- **[adoption-only]** `templates/copilot-hook.template.sh` — the gate hook's logic
  as a script file (all placeholders live here; the JSON is a bare launcher), with
  `resolve_path` translating absolute-Windows patch-header paths so the gate lints
  the real file on either launcher route.
- **[installable]** Operator levers recorded in `COPILOT.md`: `/rubber-duck` (a
  lever, not a step — conversation-only output cannot satisfy an evidence-shaped
  step) and plan mode (session-folder artifact; press-sourced hard-block with the
  MCP-connected exception). Plus the re-verified capability record: `/fleet`, the
  fourteen-event hooks reference, the exit-2 deny channel, `policy.d`, the
  documented tool-name list, `/skills reload`.

### Changed
- **[adoption-only]** **Every Copilot-dialect hook body is launcher-boundary-proof**:
  `tdd-guard.template.json` and `copilot-hook.template.json` carry bare launchers
  (no backslash, no `$`, no quotes — pinned by suite cases so they cannot be
  silently re-cleverified); the guard script trusts a repo-root cwd when
  `SDLC_REPO_ROOT` is unset.
- **[installable]** Every hook proof and the hook-environment probe name their
  launch route; `{{HOOK_ENVIRONMENT}}` records the route first; the `timeoutSec`
  basis records the route it was timed on.
- **[installable]** The skills-listing check is per-CLI: `/skills reload` confirms
  in-session on Copilot; Claude Code still needs a fresh session.
- Twenty-four findings from the pre-release `/kit-check` fixed in-session
  (`FEATURE_PLAN.md` §38.8) — headline: invariant 13's denominator extended (the
  ledger proof step, the skills-listing check, the deploy verification), the
  `{{SKILL_LEDGER_NOTE}}` resolver made unconditional (the §31.15 no-resolver
  specimen, recurring), the deploy verification's negative case stated, and
  python-pro's self-declared-MIT status no longer flattened to "all MIT".

## 0.17.0 — 2026-08-06

Six process rules extracted from a whole-tree audit of the second adopter after two
merged phases (`FEATURE_PLAN.md` §33, the R6 batch), plus eighteen findings from the
pre-release `/kit-check` (§34). The audit's meta-result restates the enforcement
lineage's thesis on fresh evidence — every mechanized rule held, every prose-only rule
bent — but the six rules answer a narrower gap: the checks that existed were
diff-shaped or claim-shaped, and none could see absence. An artifact nothing consumes,
a promised log line never written, a floor that never fires, a spec claim the tree
does not back, a finding that contradicts a ratified decision, a catch cited as if it
were a fix — each shipped through every existing check, and each now has the one step
positioned to notice it.

**Updating an adopted project:** the canonical statements live in `SDLC.template.md`,
which an update never re-instantiates — the updated commands point at spec sections
your project's copy does not yet carry, and `spec/SDLC.md` wins over the commands by
its own first paragraph. `/sdlc-update` step 5 carries the 0.17.0 transition note;
fold the template diff into your spec files with your owner.

### Added
- **[installable]** **Halt 4 reads the log.** The acceptance run's log output is part
  of the acceptance surface, read against the recorded logging conventions
  (`CLAUDE.md`, *Runtime Conventions*); silence at a boundary the conventions promise
  is a finding. Absence appears in no diff, so no review-shaped step could catch it —
  the founding case promised INFO at run boundaries and ERROR on failure and had
  neither after two merged phases, with no logging config at all.
  (`SDLC.template.md` halt 4; `/end-phase` §3.)
- **[installable]** **A finding that contradicts a ratified spec decision is a spec
  conflict, not a backlog line.** `diff-review` names it as such at CRITICAL — the one
  finding class the close-outs may not defer *or fix* by default: it takes halt 3, and
  whether the code or the decision yields is the owner's call. Founding case: an N+1
  merged into a backlog directly against the phase spec's own "single JOIN FETCH to
  avoid N+1" decision. (`SDLC.template.md` halt 3; `diff-review/SKILL.md`;
  `/end-phase` backlog presentation; `/end-slice` triage carries the carve-out.)
- **[installable]** **A coverage floor is proven to fire when established.** Set it
  above the observed number, run the commands the gate and CI actually execute, watch
  the failure, then set the real value — once, at establishment or inheritance, and
  now also at Existing-mode setup when CI already claims a floor. Two homes agreeing
  on a number proves nothing about whether the enforcing step ever runs: the founding
  case recorded "enforced in pom.xml" while `jacoco:check` bound to a phase neither
  the gate nor CI ever reached. (`SDLC.template.md` *Coverage floor*; `/end-phase`;
  `/sdlc-setup` Existing mode; `GATE_RECIPES.md` *Coverage*.)
- **[installable]** **The unconsumed-artifact lens, at arc review.** Every artifact
  the arc introduced — entity, table/column, endpoint, config key, public API — names
  its production consumer; "next phase will use it" is acceptable only said out loud,
  as a deferred-backlog entry. Slice reviews see changed paths; none of the three
  founding catches (an entity with no production writer, a seeded column with no
  accessor, factory overloads only tests called) ever appeared as a changed path.
  (`REVIEW_LENSES.md`; `/end-phase` §5; `SDLC.template.md` phase-end review.)
- **[installable]** **The retro attaches dispositions and sweeps spec claims against
  the tree.** A catch may be cited as evidence a practice worked only with its
  disposition attached — fixed in `<commit>`, or open in the backlog — and an open one
  lists under damage, never wins alone (the founding retro cited two still-open
  defects as wins). And every concrete artifact the spec files name — paths,
  harnesses, configs, floors — is stat-checked, absences reported with their age (a
  named isolation config had never existed across two phases and two retros).
  (`/sdlc-retro` §2 and the interview.)

### Changed
- **[installable]** **Eighteen pre-release `/kit-check` findings fixed.** The ones an
  adopter can observe: `/end-slice`'s lens-routing (and the template's) now carries
  the three trigger clauses the lens file always stated — a trusted check script,
  logging added around a failure path, logging near credentials — which could
  previously never fire through the routing; a backlog entry's cause is reproduced in
  the environment it was observed in, and a failed reproduction elsewhere downgrades
  to "could not reproduce here" instead of rewriting the entry; the retro's
  gate-trajectory comparison names its shell with CI authoritative; the retro's
  citation read is per-CLI (it named `.claude/commands/` as universal, false on a
  Copilot-only adoption); the gate-baseline record names the shell it was measured
  in, and lives in `spec/SDLC.md` only — `PROJECT_INDEX`'s phase block now points
  there instead of restating counts that went stale silently; the model-policy pin is
  marked claim-only between edits; `/sdlc-setup` names all four hook facts restated
  in prose (`{{HOOK_TOOLS}}`/`{{SOURCE_EXT}}` were resolved only generically);
  `/sdlc-update`'s Notes name `explore.agent.template.md` as installable-on-Copilot.
- **[adoption-only]** `GATE_RECIPES.md` anchors "the bench" at first use and its
  *Coverage* procedure gains the prove-it-fires step; the kit-development invariant
  ledger and `/kit-check` extend invariant 13's denominator with the coverage-floor
  establishment proof — the second consecutive release where that list went stale,
  and the first where it was caught before the tag.

## 0.16.1 — 2026-08-06

One field arc on 0.16.0 produced all three fixes (`FEATURE_PLAN.md` §31.18 and §32; the
seventh field report, filed as `sdlc-kit#4`): the guards' first real defect — found by
arming them — and the two findings of the report. The theme is the arc's own: the
process executed faithfully, and the vulnerabilities were in the seams — a red accepted
without asking what produced it, a hand-back delivered in the same breath as the commit
it described.

### Fixed
- **[adoption-only]** **G1 could be satisfied without writing any test.** Armed for
  deny, a session was denied twice, then ran `mvn test -Dtest=ThisTestDoesNotExist` —
  non-zero because nothing matched — and the guard recorded `RED observed (exit 1)` and
  licensed the write. The denial mechanism was not at fault; the broken step was the
  inference that a red implies a test. G1 now requires both halves of "you changed a
  test this session, then watched it fail": the test-file edit must exist and the red
  must be newer than it. The offline suite gained this exact case first and the case
  was **watched to fail against the 0.16.0 guard before the fix landed**, plus a
  mutation that reverts the fix so the suite keeps enforcing it. The known cost: a
  **resumed** session's first production write is denied until a test file is touched
  (state is session-scoped, so the old branch's leniency for that case was the hole);
  the deny message names the way out. **Installed guards are project-owned — apply by
  hand**: replace the G1 licensing line in `.github/hooks/sdlc-tdd-guard.sh` with the
  0.16.1 template's (one `if` line), or re-instantiate keeping your three patterns.
- **[installable]** **`/next-slice` chained into `/end-slice`, committing and pushing
  with no inspection moment.** §5 said "tell the owner the slice is ready … and run
  `/end-slice`" — one instruction, and close-out runs without asking, so the summary
  and the commit it described arrived in the same turn. The fix is a **command
  boundary, not a sixth halt**: `/next-slice` now stops at the slice-ready hand-back
  and the owner runs `/end-slice`; `/end-slice` carries the mirror guard (owner-typed
  only — reached without the owner asking, it stops); `SDLC.template.md` states the
  rule — autonomy runs *within* a command, never across the boundary between commands
  — in the slice loop and in the halt-points preamble. The five halt points stand
  unchanged.
- **[installable]** **`/sdlc-retro` offered to submit upstream with no path to the
  kit's repository URL.** The retro had to ask the owner for the URL before it could
  act on an approved submission. `spec/SDLC.md` now records it at adoption
  (`{{KIT_HOME_REPO}}` in the template; setup resolves it from the kit README's opening
  — a step, not a new question), retro §6 resolves it *before* presenting the submit
  decision (fallback: the clone URL in the installed `sdlc-update`, written into
  `spec/SDLC.md` when used), and `/sdlc-update` backfills the line on update from the
  URL it actually cloned — never overwriting one already recorded.

### Changed
- **[installable]** **Ten pre-release `/kit-check` findings fixed** (the pass is
  recorded in the kit repo's planning docs). The ones an adopter can observe:
  `/sdlc-setup` no longer describes the three kit-written skills as vendored (both
  modes); `/sdlc-update`'s copy rule states sources and destinations per-CLI instead
  of naming `.claude/commands/` as universal, and — new — when the *Kit home
  repository:* line is already present it is **compared against the URL the update
  actually cloned from**, a mismatch going to the owner as a finding; the gate steps
  in `/end-slice` and `/end-phase` name the shell "green" was observed in, CI
  authoritative on disagreement; the slice `verify:` record names the shell it ran
  in, template and command in step, with the explicit rule that an agent-shell pass
  does not stand in for the owner's acceptance halt; `reference/SKILLS.md` no longer
  claims setup checks the session skill listing (setup verifies files and installed
  copies; the listing is confirmed in a fresh session); `/end-phase`'s coverage-floor
  bullet is stack-neutral; three placeholder-mapping gaps in `/sdlc-setup` closed
  (New-mode test layout, the empty-but-stated PROJECT_INDEX values, `{{SOURCE_GLOB}}`
  named beside the `{{HOOK_*}}` set).

## 0.16.0 — 2026-08-05

The ENF batch (`FEATURE_PLAN.md` §31.5–§31.14): Copilot CLI gets a deterministic
backstop for the two steps the field kept losing — write the test first, do not stop
while red — and the edit-time hook gets three defects fixed, two of which meant it was
never actually running. The batch's theme is the one the bench kept proving: **the
process verified the artifact and was silent about the environment the check itself
would run in.** Every hook fact below was measured on a bench against Copilot CLI
1.0.77, not read out of documentation; where the docs and the bench disagreed, the bench
won and the reference says so.

### Added
- **[adoption-only]** **The TDD-ordering guards — optional, Copilot CLI only.** Two hook
  files (`templates/tdd-guard.template.sh` + `.json` → `.github/hooks/sdlc-tdd-guard.*`)
  that make TDD ordering mechanical rather than advisory: **G1** denies a production
  write when no failing test run has been observed in this session since the last test
  edit, **G2** blocks a stop while no green run has been observed or the latest is red.
  They install in **logging mode** and stay there — deny is armed by the owner, by
  creating `.git/sdlc-tdd/deny-enabled`, after reading enough of the log to confirm the
  guard recognises the project's own test runs. Trial-first, per the pre-registered
  protocol in §31.8/§31.10: a logging trial met all seven criteria, then a deny ramp met
  five of six and the sixth failed, was fixed, and re-passed. State is session-scoped, so
  yesterday's red cannot license today's write. A **cooperative backstop, not a security
  boundary** — shell-tool writes are invisible to it, and a bench session was observed
  reading the guard's own source.
- **[installable]** **`/sdlc-setup` offers the guards** at New-mode step 6, deriving the
  test-path and test-command patterns from answers it already has rather than asking
  cold, and requiring the proof step (make each guard fail once) before they are trusted.
  A decline is **recorded with its date**, never deleted — see the update rule below.
- **[installable]** **The hook-environment probe.** A hook runs in the shell the agent
  CLI resolves, not the one you type in; on a Windows machine with WSL installed that was
  measured to be WSL bash, where neither the project's paths nor its toolchain exist.
  Setup now measures that shell from the CLI's own session and records what it found in
  `spec/SDLC.md` (`{{HOOK_ENVIRONMENT}}`) — which shell answered, which JSON parser it
  offers, and whether the project's own lint command runs there.

### Fixed
- **[adoption-only]** **The Copilot gate hook never ran — on any edit.** On 1.0.77 the
  write tool is `apply_patch`, whose `toolArgs` is raw patch text rather than the
  JSON-encoded string every other tool sends. The hook body JSON-parsed it
  unconditionally, so on the only write tool that fires it fell to its "could not find
  the file" branch every single time. It now parses the patch text, handles multi-file
  patches, and skips `Delete` headers.
- **[adoption-only]** **The Claude Code gate hook failed *silently*.** Where it could not
  find the edited file's path it ran `exit 0` and checked nothing — a silently green
  gate, in the kit's own file, indistinguishable from a clean edit. It now reports on
  stderr and exits 2 for every case it cannot handle: no parser, no path, file missing,
  unusable `CLAUDE_PROJECT_DIR`. Loud-when-it-cannot-run was never a Copilot property;
  that dialect was just the only one that had it.
- **[adoption-only]** **The hooks' undocumented `python` dependency is gone.** Both
  dialects shelled out to `python` while Prerequisites never mentioned it and the FAQ
  answered *"Does this require Python? No."* Both hooks and the guard now carry **two
  parser implementations, python and node, and detect which is present at run time** —
  detection rather than a setup question, because an owner answers for the shell they
  type in while the hook runs in a different one. With neither present, all three say so
  on every edit instead of passing quietly. `node` is not implied by Copilot CLI, which
  is why both ship: four of its five install methods are standalone binaries.
- **[adoption-only]** **Windows CRLF could silently disable both hooks.** Python's
  `print()` emits `\r\n`; the hooks split that output and compare fields to literals, so
  a stray `\r` makes `[ "$st" = "ok" ]` false and sends the hook down its "did not run"
  branch on every edit. Git Bash masks it (MSYS `sed` strips CR); WSL bash does not, and
  WSL exposes Windows `python.exe` through `PATH` interop. All three bodies now strip it.
- **[installable]** **The README's Prerequisites and FAQ told the truth's opposite.**
  Prerequisites now lists "either `python` or `node`, for the edit-time hook only", and
  the FAQ is split into *must my project be Python* (no) and *does the kit need it* (one
  of the two, for the hook), saying plainly that the old answer was wrong.

### Changed
- **[installable]** **`/sdlc-update` re-offers the guards to a project that never had the
  choice.** It reads the *Agent CLI:* line to skip Claude-Code-only projects, then checks
  whether the guard files exist; absent-with-a-recorded-decline is a settled decision that
  gets one sentence, while absent-with-no-record means the project predates the offer and
  gets the full one. Absent guards look identical on disk either way, which is why the
  decision is recorded in prose rather than inferred from the tree.
- **[installable]** **Both statements of the update procedure carry the same warning:**
  the instantiated hooks are **project-owned**, so none of the hook fixes above reach an
  adopted project by updating. They arrive as a changelog entry the owner re-applies by
  hand — and until they do, a Copilot project's edit-time gate has never run.
- **[adoption-only]** `reference/COPILOT.md`'s tool-name provenance table is replaced by
  measurements: `apply_patch`, `powershell` and `view` observed; the **documented**
  `edit` and `create` did not fire on any tested flow. Per-agent `model:` pinning is
  confirmed honoured and skill `model:` confirmed ignored, closing the pending-bench note
  from 0.15.0. `jq` is dropped as a suggested hook substitute — it was never a shipped
  path and never tested, and two proven dialects replace it.

### Fixed by the pre-release `/kit-check` pass
Fifteen findings from the full invariant pass, all fixed before the tag. The ones that
would have shipped: `{{TDD_GUARD_NOTE}}` had no resolver on a Claude-Code-only adoption,
so setup's close-out `{{` check would have fired on the commonest adoption shape with
nothing to write; `spec/SDLC.md` asserted an edit-time hook exists while the new step 6
sanctions declining one; the guard's recorded logging-vs-deny mode named no enforcing
artifact and went stale by design the moment deny was armed, and `/sdlc-update` held that
record and the flag file in the same step without ever comparing them; the recipe's dated
"verified, six cases" certified a hook body that had been replaced; and "never denies on
its own failure" was true of the guard script but not of the hook layer above it, which
this same file had measured failing closed on `preToolUse`. Also: a project-fact
assertion in `sdlc-update.md`, kit-development pointers (`FEATURE_PLAN.md §31.7`, bare
invariant numbers) inside files an adopter receives, and invariant 13's own enumeration
of checks — stale, and therefore unable to lead anyone to the checks this release added.

### Repo (not shipped in the bundle)
- `tools/gate-hook-check.py` and `tools/tdd-guard-check.py` — re-runnable proofs for the
  three shipped hook artifacts, covering both dialects under both parsers, with every
  silent case also run dirty. The guard tool additionally **mutates the guard six ways
  and requires its own suite to catch each**; during this batch it caught its own decay,
  reporting `STALE mutation no longer applies` rather than passing while testing nothing.

## 0.15.0 — 2026-08-05

The R5 batch (`FEATURE_PLAN.md` §31): the sixth field report — the first from a second
adopter, and the first from a Copilot CLI adoption — triaged and fixed. Its theme is
the kit's own hazard-4 rule arrived at independently: *an instruction to do is
unenforceable; an instruction to produce evidence that could only exist if it was done
is enforceable.* Every substantive change here converts a written step into an
evidenced one.

### Added
- **[installable]** **`/end-slice` gains step 6, slice verification** — the
  `change-verify` skill run at slice close, in exactly the shape the quality pass
  already uses: **optional, and never silent**. The skill's own description always said
  "before committing a nontrivial slice", but no slice-level step fired it — on Copilot
  CLI, where skill activation is relevance-based, it demonstrably never ran, and an
  ingestion break survived a slice close-out to surface at phase end, four fix commits
  later. Commit, PROJECT_INDEX, and hand-back renumber to 7/8/9.
  (`templates/SDLC.template.md` slice loop gains the matching step 9;
  `skills/change-verify/SKILL.md` *How to use* now names the step, so skill and
  process state one trigger.)
- **[installable]** **Observed-RED evidence.** RED was written, never evidenced: the
  template said "write one test", not "run it and watch it fail". Now
  `templates/TESTING.template.md`'s RED step demands the observed failing run;
  `/next-slice` §4 records each observation **as it happens** (command, failing line,
  exit code — it cannot be reconstructed at close-out); the slice commit body carries
  the `RED:` lines and the `verify:` outcome as the durable record; `/end-slice`'s
  hand-back states them per behavior batch, with **"not observed" stated, never
  omitted**. The mutation check proves test *sensitivity*; this is the first artifact
  proving red-before-green *ordering*.
- **[installable]** **`/sdlc-retro` gains a step-evidence enumeration sweep** — reads
  the steps `spec/SDLC.md` names and reports each as ran / caught / skipped-with-reason
  / no evidence, off the records the two changes above create. Silent non-activation
  surfaces by enumeration instead of by damage; the report skeleton gains a *Step
  evidence* table.
- **[adoption-only]** **Copilot model routing is operator-performed, and now says so.**
  Setup's tier question states what ratifying `auto` forfeits (process-heavy commands
  may route below the work's tier — a field run paid for this in manual overrides);
  the `spec/SDLC.md` model-policy shape names which commands run at which tier and the
  moment the operator sets the model (`/model` / `COPILOT_MODEL`, before a High-tier
  command); `reference/COPILOT.md` records the three operator levers and marks the
  Copilot-model `model:` pin **unverified pending a bench run** — no per-file pins
  ship until the bench answers.

### Changed
- **[installable]** **Friction-log entries get one prescribed shape** —
  `- <date> — <friction> — open`, flipped by the retro to `absorbed by retro <date>`.
  `templates/PROJECT_INDEX.template.md` prescribes it, `/end-slice` writes it,
  `/sdlc-retro` flips it: one format for writer and sweep, so status is read, not
  inferred.
- **[adoption-only]** `reference/SKILLS.md` — new section: kit skills must never be
  updated via `gh skill install`/`update`, which inject provenance frontmatter
  (repository, ref, tree SHA) into `SKILL.md` and compare against an upstream that is
  not the kit. CLI-neutral: the extension targets six agents including Claude Code.
  `reference/COPILOT.md` cross-references it, and records three dated hook facts for
  any future enforcement batch (`preToolUse` fails open on timeout, `agentStop`'s
  eight-block cap and `stop_hook_active`, `userPromptTransformed` is mutation-only).

### Fixed
- **[installable]** `reference/REVIEW_LENSES.md` — its header still said "`/end-slice`
  §3 points here"; the lens pointer has lived in §4 since the 0.14.0 renumber.

## 0.14.1 — 2026-08-05

A patch release: the Copilot bootstrap becomes documented, plus three findings from a
full `/kit-check` over the 15 invariants. No process change and no new rule — nothing
here alters what a slice or a phase must do.

### Fixed
- **[installable]** `skills/change-verify/SKILL.md` — step 5 told the operator to record
  a resolved toolchain path in `CLAUDE.md` *Environment gotchas*. That section lives in
  `spec/PROJECT_INDEX.md`; the instantiated `CLAUDE.md` has no such section, so the
  pointer resolved nowhere in an adopted project (invariant 5).
- **[installable]** `commands/sdlc-update.md` — said "the six `SKILL.md` files share a
  basename" where the kit ships **eight**. Written when six was correct and not updated
  when `change-simplify` and `change-verify` arrived in 0.14.0 (invariant 7).
- **[installable]** `commands/sdlc-retro.md` — the citation rule covered "a vendored
  skill", silently excluding the three kit-written ones from the rule about which copy
  of a file a report quotes (invariant 11).

### Changed
- **[adoption-only]** **Both READMEs now document how to bootstrap `/sdlc-setup` on
  Copilot CLI**, which neither did. Both said to copy `commands/sdlc-setup.md` into
  `.claude/commands/` and open Claude Code — on Copilot that does nothing: it reads no
  `.claude/commands/` and has no markdown slash commands (`github/copilot-cli#618`).
  The mapping existed in `reference/COPILOT.md` and in setup's own install list, but
  never as an install instruction, and setup cannot install its own entry point — so a
  Copilot adopter had no way in. Both READMEs now carry the packaging step, and say to
  confirm `/skills` lists it before running, since a frontmatter parse failure is
  silent.
- **[adoption-only]** `reference/COPILOT.md` — records why `sdlc-setup` is the one
  hand-packaged command, and quotes the description in its example frontmatter, since an
  unquoted example is what later grows a `: ` and drops the file silently.
- **[adoption-only]** `reference/SKILLS.md` — the kit-commands row named only
  `.claude/commands/`; it now carries both CLIs' destinations and the bootstrap
  exception.
- **[adoption-only]** `sdlc-kit/README.md` — dropped two claims 0.14.0 falsified
  elsewhere but left standing here: "delivered as Claude Code prompt files", and that
  setup installs "the vendored TDD skill set" (it installs eight skills, five vendored
  and three kit-written).

## 0.14.0 — 2026-08-03

The PORT batch: the kit runs on **GitHub Copilot CLI** as well as Claude Code
(`FEATURE_PLAN.md` §21, built as §23–§30, shipped as one release per §26). The process
itself does not change shape — same phases, slices, TDD cycles, five halts — but the kit
stops assuming which CLI is reading it. Three things made that possible and each is a
change an adopter can feel: skills move to a directory **both** CLIs read, the kit stops
depending on a Claude-Code-only review plugin and ships its own reviewer, and the two
remaining Claude Code built-ins the kit leaned on are replaced by portable equivalents.

**Read the two *Changed* entries before updating** — one is a file move and one renumbers
`/end-slice`'s steps. Neither is visible as a plain addition.

### Added
- **[installable]** `skills/diff-review/` — the kit's own two-axis reviewer, **required**,
  named by `/end-slice` step 4 and `/end-phase` step 5. **Spec** (does the change
  implement the slice's or phase's exit criteria, and only those — including scope creep
  and *silent narrowing*, the failure a green gate cannot catch) and **Standards**
  (`CLAUDE.md` *Runtime Conventions* first, a structural-smell baseline only if the
  project documented nothing), reported side by side and never merged. Its prime
  directive is **never invent the spec**: an inferred spec reviews the diff against
  itself and always passes, so "no spec located" is a legitimate axis result. Names no
  CLI-specific agent, tool, or model, so both CLIs run the same reviewer. Kit-written,
  not vendored — see `reference/SKILLS.md` for the design debt to `mattpocock/skills`.
- **[installable]** `skills/change-simplify/` — the post-green quality pass named by
  `/end-slice` step 3 (reuse, simplification, efficiency, altitude). Unlike the reviewer
  it **edits**, so **behavior is frozen**: one behavior-preserving move at a time with
  the gate between, and an improvement that would change behavior is a finding rather
  than an edit. The step is optional; the skill is not, because the decision to skip is
  only available if the skill is there to skip.
- **[installable]** `skills/change-verify/` — the phase-level verification named by
  `/end-phase` step 2. Exercises the arc through the path a real caller takes rather than
  through the test harness, which is the gap a green gate structurally cannot cover.
  **A pass not observed is not a pass**: every claimed run must appear as the exact
  command, the literal bytes it printed, and the exit code, and anything that could not
  be exercised is reported *not exercised* rather than assumed.
- **[adoption-only]** `reference/COPILOT.md` — the Copilot CLI mapping: install paths per
  artifact, the hook dialect, target-CLI detection, what the kit loses there and what
  stands in, four measured authoring hazards, and the alternatives considered and
  declined (shipping the kit as a plugin; emitting `AGENTS.md`).
- **[adoption-only]** `templates/copilot-hook.template.json` — the edit-time gate hook in
  Copilot's dialect. Records that `postToolUse` **cannot block** (it advises, like Claude
  Code's exit-2), that `timeoutSec` defaults to 30 and **timeouts fail open** — a
  timed-out hook reads as a pass, which the generated `spec/SDLC.md` now says out loud —
  and that the `matcher` regex is anchored, so tool names must be exact.
- **[adoption-only]** `templates/explore.agent.template.md` — a read-only sweep profile
  for Copilot's `.github/agents/`, used by `/plan-phase` and the Existing-mode surveys.
- **[installable]** `sdlc-setup.md`: **target-CLI detection**, proposed from positive-only
  signals and confirmed by the owner. The absence of one CLI's marker is never evidence
  of the other — Copilot CLI stamps no session marker at all, so its detection rests on
  repo artifacts and `PATH`, and `CLAUDE.md`/`AGENTS.md`/`.claude/skills/` discriminate
  nothing because both CLIs read them. The answer is recorded in `spec/PROJECT_INDEX.md`
  so `/sdlc-update` reads it rather than sniffing.
- **[installable]** `sdlc-update.md` classifies the Copilot-side artifacts
  (`.github/skills/`, `.github/hooks/`, `.github/agents/`) and handles the 0.14.0 skills
  move as a removal-and-re-add. `.github/copilot-instructions.md` and `AGENTS.md` are
  recorded as **project-owned** — setup writes neither.
- **[adoption-only]** `PROJECT_INDEX.template.md` records the project's agent CLI.

### Changed
- **[installable] The five vendored skills MOVED, they were not re-added.** They lived in
  `.claude/commands/<name>.md` through 0.13.0 and now live in
  `.claude/skills/<name>/SKILL.md`, one directory per skill. **An update removes the old
  path and adds the new one; do not end up holding both** — two copies of `tdd` with
  different content is the one outcome the update must not produce, and `/sdlc-update`
  checks for it. The reason for the move is the whole batch: `.claude/skills/` is read by
  Copilot CLI too, so one copy now serves both. The seven commands deliberately did *not*
  move — a command sitting in a skills directory can be invoked by the model unbidden.
- **[installable] `pr-review-toolkit` is demoted from required to optional**, and Claude
  Code only. This is the other half of the `diff-review` entry above and an adopter
  reading a bare addition would miss it: the per-slice and whole-arc reviews used to name
  a per-machine plugin, so a Copilot adopter was told to run a reviewer that did not
  exist for them and every new developer owed an install step. **Nothing requires it
  now.** It stays installed and stays usable as an optional deepening at phase end;
  nobody needs to uninstall anything, and team onboarding loses the per-machine step
  entirely. (Measured caveat kept in `reference/COPILOT.md`: it *can* be made to run on
  Copilot, but only through an install path its vendor has announced as deprecated.)
- **[installable] `/end-slice` gained a step, so its later steps renumbered.** The new
  optional quality pass is step 3; review is now step 4, commit 6, record 7, hand-back 8.
  A project whose own notes cite `/end-slice` step numbers will be stale after updating —
  `/sdlc-update` flags this and does not edit project-owned docs to fix it.
- **[adoption-only]** `SDLC.template.md`: the matching slice-loop step (old 6–10 became
  7–11), `change-verify` named in phase-end step 1, and both review steps now name
  `diff-review` instead of the plugin.
- **[installable]** `end-phase.md` step 2 names `change-verify` for the phase-level
  verification it previously described only as "smoke test, end-to-end run, manual
  script", and step 3 draws on it — an arc reaching the acceptance halt with nothing
  observed puts the owner in front of a system no one has run.
- **[adoption-only]** `reference/SKILLS.md`'s *Recommended built-ins* table is now a
  **per-CLI availability table**: one row per pass, a Claude Code column and a Copilot
  column, and the rule that where a row offers both you run one. The kit's equivalents
  are deliberately named unlike the built-ins (`change-verify`, `change-simplify`) so
  installing them shadows nothing.
- **[adoption-only]** `reference/COPILOT.md`'s loss table: of five rows, four are closed.
  Only `/code-review` remains a real loss, and it is the one the kit never required.

## 0.13.0 — 2026-08-03

The STD batch: the kit's first product-quality standards — logging, error handling,
secure coding — last of the owner-ordered LEG → COP → STD queue (`FEATURE_PLAN.md`
§18, built as §22), in the shape the first field report taught: checks that fail
loudly, not prose rules. Owner decisions honored: secure coding ships as review
lenses, not a command; conventions ship as setup interview + project-owned record +
lenses + gate rules where mechanical. Two new template placeholders
(`{{LOGGING_CONVENTIONS}}`, `{{ERROR_CONVENTIONS}}`), taught to setup in the same
release; no new files; no halt-point changes.

### Added
- **[adoption-only]** `CLAUDE.template.md` gains a *Runtime Conventions* section —
  how the project's code logs and fails, recorded at setup, each bullet noting which
  parts are mechanically enforced (linter rule IDs) versus review-only. A convention
  changed without its linter rule is a claim, not a control.
- **[installable]** `sdlc-setup.md`: the **runtime-conventions ask** (New mode
  Round 3) — how the software logs (framework, level meanings, what may never be
  logged) and how it fails (fail fast or degrade, wrapping at boundaries, whether
  blind catches are ever acceptable), then the matching gate rules proposed for the
  chosen toolchain, with one adopted rule's violation included in the hook
  verification. Existing mode **discovers first** (frameworks imported, level usage,
  bare/blind-catch count, which rules the linter config already enables) and
  proposes with each rule's measured current violation count — new-rule violations
  land in the measured gate baseline, never a setup-time fix spree.
- **[installable]** `reference/REVIEW_LENSES.md`: three lenses — **logging and
  swallowed errors** (every new handler names where the signal goes; the level is a
  routing decision checked against the recorded conventions; one failure, one
  ERROR), **untrusted input** (name every interpreter the input reaches and the
  mechanism neutralizing it there; canonicalize-then-prefix-check paths built from
  input; deserializers that can execute are not for untrusted data), and **secrets
  and exposure** (a secret has exactly one home; a new surface names its enforcing
  control as configured where the code actually runs; error output to a caller is a
  disclosure decision). The file states their provenance: shipped as standards, not
  from a field catch — each enters the audit regime individually.
- **[adoption-only]** `reference/GATE_RECIPES.md` gains **Runtime-standards rules**:
  per-linter rule sets (ruff `E722`/`BLE001`/`B904`/`T20` + the bandit `S` family;
  eslint `no-console`/`no-empty`/`no-eval` kin + `no-floating-promises`; .NET
  `latest-recommended` analyzers; golangci-lint `errcheck` + `gosec`; checkstyle
  `EmptyCatchBlock`/`IllegalCatch`; clippy `unwrap_used`/`expect_used`/
  `print_stdout`). Rules live in the linter's own config, so the existing gate and
  edit-time hook enforce them with no new command, proven the way the hook is
  proven: one deliberate violation must fail the lint run.

### Changed
- **[adoption-only]** `SDLC.template.md` slice-loop step 6 and **[installable]**
  `end-slice.md` §3: the lens-trigger summary now also fires when the slice added a
  catch or failure path, took in outside data or passed it to an interpreter, or
  touched credentials or an externally reachable surface.

### Fixed
Seven pre-existing defects caught by the release `/kit-check` (all older than this
batch; invariants 2, 3, and 5):
- **[installable]** `end-phase.md` acceptance-review note told the session to fix a
  run command proven broken in the owner's shell in `CLAUDE.md` only, leaving
  `spec/SDLC.md`'s halt-4 line naming the broken command — it now names both homes.
- **[adoption-only]** `SDLC.template.md` halt 5 now carries the reviewer-routing
  clause `end-phase.md` already shipped (a team may route merge approval through a
  human PR reviewer, recorded in the project's `spec/SDLC.md`) — the rule existed
  only in the command, and the template is canonical.
- **[adoption-only]** `PROJECT_INDEX.template.md`: the Phase block now carries a
  coverage-floor line. `/end-phase` and `SDLC.template.md` both assert the floor
  recorded in `spec/PROJECT_INDEX.md` matches the workflow value — against a
  template that had no such field, making a "not done until they are" step
  unsatisfiable on a clean adoption.
- **[installable]** `sdlc-retro.md`: the read-the-citation-off-the-file rule now
  names the copy an adopted project actually holds (installed command / instantiated
  template) — the kit-repo paths it required do not exist where the kit folder was
  deleted, which the rule's own hard gate turned into an unsatisfiable requirement.
- **[installable]** `sdlc-setup.md` now resolves two placeholders it never named:
  the integration-vs-unit boundary in `spec/TESTING.md` (both modes), and
  `{{EXTRA_SPEC_ROWS}}` in `CLAUDE.md`'s spec-loading table (empty for a new
  project; one row per on-demand doc discovered on an existing one).
- **[adoption-only]** `GATE_RECIPES.md`: the hook table now states that `CLAUDE.md`'s
  prose restatement (`{{HOOK_TOOLS}}`, `{{SOURCE_EXT}}`) resolves from the same
  values, so the prose and the hook cannot disagree.

## 0.12.0 — 2026-08-03

The LEG batch: owner-led legibility work from the `FEATURE_PLAN.md` §18 brainstorm,
first of the owner-ordered LEG → COP → STD queue. Input-side and output-side
legibility in one batch: LEG.1 adds the owner hand-back standard (words in), LEG.2 is
the measured token pass over the bundle (words out), baselined on the tree that
includes LEG.1 so the tension stays honest. No new files, no new placeholders, no
halt-point changes.

### Added
- **[adoption-only]** `SDLC.template.md` *Owner halt points* (LEG.1): **the hand-back
  standard** — every owner-facing moment (each of the five halts, and the hand-back
  that ends each command) opens with an executive summary in plain-English bullets;
  every decision the owner is being asked to make is **numbered and explicitly
  marked** (`Decision 1: …`) with options and a recommendation; supporting detail
  follows the summary and never interleaves with it. Motivation: five generations of
  rigor fixes made the agent's output correct, and none asked whether the owner
  could follow it — the owner reports phase/slice output too detailed to follow.
- **[installable]** the six installed commands enforce the standard at their
  halt/hand-back steps, each restating the format inline so it survives in an
  adoption whose project-owned `spec/SDLC.md` predates it: `plan-phase.md` steps
  2 and 6 (the spec presentation opens with a summary; everything being ratified is
  numbered), `next-slice.md` steps 2, 4, and 5 (a derived number that differs from
  the ratified one returns as its own marked decision), `end-slice.md` steps 3 and 7
  (the hand-back restructured: summary first, dispositions as detail), `end-phase.md`
  steps 3, 5, 6, and 7 (post-merge bookkeeping presents its several owner decisions
  together, numbered — never one at a time buried in the bullet that raised each),
  `sdlc-retro.md` steps 2 and 6 (the submit-upstream call is a marked decision),
  `sdlc-update.md` steps 4 and 5 (per-file DRIFTED calls and un-manifested-file
  halts are numbered decisions).

### Changed
- **[installable]** LEG.2, the measured token pass — wording-only trims, no rule,
  halt, or completion condition touched: `plan-phase.md`, `end-slice.md`,
  `end-phase.md`, `sdlc-retro.md`, `sdlc-setup.md` (largest win: Existing mode
  restated New-mode asks verbatim; now cross-references). **[adoption-only]** two
  trims in `SDLC.template.md`. Bundle counts, `wc -w` / bytes÷4 over
  `git ls-files`: 27,882 → 27,765 words, ~46,677 → ~46,487 estimated tokens
  against the post-LEG.1 baseline. The measured finding: SIMP (0.10.0) already
  took the wording fat; what remains is rules, negative cases, and
  confirmed-catch evidence the §16 audit protects. Vendored `skills/**`
  untouched.
- Root-side, no marker: README's field-report count corrected to five (was four)
  — caught by `/kit-check` inv 9 during the batch's closing pass.

## 0.11.0 — 2026-08-03

The R4 batch: the fix batch of the fifth field report (`FIELD_REPORT_2026-08-02.md`,
filed as `sdlc-kit#2`), triaged in `FEATURE_PLAN.md` §15 — ten rules in the report's
damage order, run after SIMP by owner decision. The report's theme shapes the heaviest
rows: **the kit specified what each step must produce and almost never what makes it
done** — R4 gives the phase-boundary steps the completion conditions SIMP deliberately
left to it. No new files, no new placeholders, no halt-point changes.

### Added
- **[installable]** `end-phase.md` §5 (R4.1, R4.3): spawning the review fan-out
  re-asserts the §1 clean-tree precondition where it is load-bearing — the reviewers
  share the session's tree, and a real arc lost two uncommitted fixes to a reviewer's
  `git checkout` while the fix-batch commit claimed both. The corollary travels with
  it: a commit message may not claim a fix that has no test pinning it. And the
  review's completion condition: done only when **every** reviewer has returned — the
  fix batch is assembled after the last return, goes through the gate as one unit, and
  a later-arriving finding re-opens the review rather than starting a second batch.
- **[installable]** `end-slice.md` §3 (R4.1): the slice reviewer reviews the
  uncommitted working diff by design, so the discipline binds to the agent — the
  review is **read-only in the shared tree**: no `git checkout/restore/stash`; fixes
  come back as findings, never as edits.
- **[installable]** `end-phase.md` §3 (R4.2): when no slice's exit criteria required
  running the application — an arc behavior-neutral by construction — the composed
  system runs **locally against real data before the PR opens**. The acceptance halt
  passes vacuously on exactly those arcs; the arc that bought this rule found its
  worst defect in that pass, three commits before the PR, with 474 hermetic tests
  green throughout. `plan-phase.md` step 4 flags the all-slices-behavior-neutral
  condition at planning time.
- **[installable]** `plan-phase.md` steps 4–5 (R4.5): each slice's exit criteria name
  **what observes them and when** — a local command, the gate, CI on the main branch,
  or the owner; a criterion naming an observer that does not run at that point is a
  planning defect, not a slice problem. The kit's own ratchet phrasing is the standing
  exposure for every adopter whose CI runs only on the main branch — a real arc wrote
  the unsatisfiable criterion twice in one planning session.
- **[installable]** `reference/REVIEW_LENSES.md` (R4.4): third lens — **shared state
  under concurrency**: for every object that outlives a request or is reachable from
  more than one, name the runtime's concurrency model and state what serializes
  access. Specimen measured rather than asserted: 410 of 600 concurrent selects
  returned the wrong question's passages under the stdlib threading server — two
  browser tabs is enough. `end-slice.md` §3's trigger enumeration gains the matching
  third trigger.
- **[installable]** `end-slice.md` step 6 (R4.6): the friction log gets its writer —
  friction with the *process* is written to the Kit friction log at slice close, or
  never (one adoption's retros produced 23 findings across three arcs while the log
  gained zero entries). This is the writer R3.8's contingent keep waits on (§16).
- **[installable]** `end-slice.md` step 6 (R4.7): slice close-outs record **status
  only — one line**; detail lives in the phase spec and the commit message (already
  the better record). A real adoption wrote 83–163 lines per slice into its index
  five times and corrected it once per arc. R3.7's phase-close archival bullet stays
  as the safety net by owner decision (§16). **[adoption-only]**
  `PROJECT_INDEX.template.md`'s section comments state the write rule and name the
  friction log's writer.
- **[installable]** `end-slice.md` §6 (R4.8): a control that hands the operator a
  remediation command must scope that command to the population the control actually
  flags — an unscoped fix-everything one-liner corrupted two PNGs whose magic bytes
  legitimately contain CR LF. The *verify the denominator* lens applies to the
  control's own output.
- **[installable]** `sdlc-retro.md` step 5 (R4.10): the citation gate — a finding
  quotes the implicated text at a section number **read off the file at writing
  time** (or, for a silence finding, locates the silence between two named steps that
  do exist), and names **every home** of the quoted wording. Two consecutive reports
  shipped citations written from memory of the process — step numbers for steps that
  do not exist — every one caught only maintainer-side.
- **[adoption-only]** `SDLC.template.md` mirrors every command-side rule above
  canonically (inv 2): halt 4, phase-start item 3, slice-loop items 6 and 9,
  phase-end item 4, and the bookkeeping gotcha rule.
- Root-side, no marker: `FEATURE_PLAN.md` §5 gains the trial-protocol rule (R4.9) — a
  trial pre-registers **what the change is supposed to buy and how that is measured**,
  alongside its safety criteria. F3's four criteria all measured safety, and a trial
  that cannot fail on value cannot justify shipping.

## 0.10.0 — 2026-08-03

The SIMP batch: the simplification pass the fifth field report ranked first (finding 7,
`sdlc-kit#2`) and the kit's own §12 standing note had already called for — run as its
own batch, **before** the R4 fix batch, by owner decision. The audit behind it is
`FEATURE_PLAN.md` §16: 38 adopter-facing rules enumerated from the 0.5.0–0.9.0
releases, each asked *what did you catch, in which adopter, when* — 24 carry confirmed
post-ship catches, and the verdict is the report's own prediction: a pruning, not a
retreat. **This batch adds no new process rules.**

### Removed
- **[installable]** The `sdlc-surveyor` agent and with it the entire `agents/` →
  `.claude/agents/` install mapping (the surveyor was its only occupant since 0.6.0).
  Four releases, zero observed uses across four real arcs — the analysis sweeps absorb
  the fact-fetching it was designed for, and §12 had already recorded that continued
  non-use would be a signal about the step, not noise. Owner-decided 2026-08-03.
  Ripples: `plan-phase.md`'s feasibility check keeps the practice (verify seams by
  quoting the codebase) without the agent; `sdlc-setup.md` no longer installs agents;
  the model-policy Low tier loses its "kit-set" instance; `reference/SKILLS.md` loses
  the kit-agents row; both READMEs and the flow diagram lose the mapping.
- **[installable]** `sdlc-update.md` step 5 gains the mapping's retirement mechanism —
  the first **removed-from-install-set** clause, symmetric to the new-files clause: a
  file in the old manifest's install mapping but absent from the target's is deleted
  when it classified `UNCHANGED`, and goes to the owner when `DRIFTED`. The
  classification script still enumerates `.claude/agents/` so projects on 0.6.0–0.9.0
  can transition. The root README's update section states the same clause (inv 8).
  Machinery the deletion needs to reach adopters — not a new process rule.

### Changed
- **[installable]** Six "do this" rules converted toward "this is done when" — the
  fifth report's cross-cutting theme (the gate, the only step with a completion
  condition, was the only step that never failed) applied to the survivors that admit
  one in a single clause: slice-review triage (`end-slice.md` §3 — done when every
  finding is dispatched and the hand-back names the discards), the mutation check
  (`end-slice.md` §4 — done when every new guard has been seen to fail on exactly its
  own test), re-derivation (`next-slice.md` §2 — done when every marker had its
  proportional check and every `estimated` number carries a derivation), the
  coverage-floor reconcile (`end-phase.md` step 7 — not done until the homes are
  identical), gotcha escalation (`end-slice.md` §6 — exactly two closed states; a
  sharper note is neither), and the friction sweep (`sdlc-retro.md` §2 — done when no
  unabsorbed entry is left unreported). **[adoption-only]** `SDLC.template.md` mirrors
  the first five canonically (inv 2). The whole-arc review and the acceptance pass are
  deliberately untouched — their completion conditions are R4 additions, not
  conversions.

### Audited, kept, on the record (§16)
- The doubles lens (five releases, no attributed catch, failure class demonstrably
  alive) — owner-decided keep. R3.7's archival bullet — kept as the safety net behind
  R4's coming prevention. R3.8's aging rule — kept contingent on R4 giving the friction
  log a writer. Kit-development invariants (14, 15) out of audit scope.

## 0.9.0 — 2026-08-01

The R3 batch: the eight findings of `FIELD_REPORT_2026-08-01.md` (the fourth field
report — a different adopter's fifth phase, a three-slice security arc, filed as
`sdlc-kit#1`). Every claim was verified against the tree at 0.8.0 before triage rather
than accepted: seven stood, one was already fixed in 0.7.0, and three had their scope
or attribution corrected — recorded in `FEATURE_PLAN.md` §12. The report's theme is the
kit's widest yet and now carries invariant 15: **the process verifies the artifact and
is silent about the environment it will run in.** Four of the eight findings are
instances of that one gap. Same shape as R2 and G1 — markdown-only, no new placeholders,
no tooling, no new halt point.

### Added
- **[installable]** `plan-phase.md` step 4: the consequence sweep's hits must now answer
  two questions. **Is it actually inert?** — a claim that a consequence is neutralized
  by configuration ("ships dormant", "off in prod", "merging changes nothing") names
  the variable and **quotes its value from the artifact that configures production**,
  never from the test environment, which is usually configured to make the claim true.
  **What is the independent off switch?** — a control whose only lever also disables an
  unrelated system has no rollback. A real arc called a spend cap dormant in its spec,
  its PR body, and its index while the deployment manifest committed the variable that
  made it enforce from the first request; the test conftest neutralized that same
  variable suite-wide, so every in-repo signal agreed with the wrong conclusion.
  **[installable]** `end-phase.md` step 7 asks the question the deploy outcome does not
  — *what did this deploy turn on*, and what disables each newly-live control by itself.
- **[installable]** `plan-phase.md` steps 3/5/6 + `next-slice.md` §2: a decision
  carrying a number is tagged **`measured`** (naming the run, count, or query behind it)
  or **`estimated`**, and the slice that implements an `estimated` one derives it
  *before* starting — a differing result goes back to the owner as a question and the
  decision is re-tagged. Extends the `measured`/`suspected` vocabulary the backlog
  already uses to where numbers are first ratified. Seven of forty-four decisions on one
  arc were corrected on contact with code, one of them a cap whose approved value
  implied roughly two orders of magnitude more spend than intended.
- **[installable]** `end-phase.md` step 7: the red gate baseline gets the mechanism the
  coverage floor already had — report the count beside the recorded one, then lower it,
  schedule lowering it, or have the owner **ratify holding it** with the number of arcs
  it has been unchanged. One adoption held a typecheck count across four arcs and twelve
  recorded gate runs while its `SDLC.md` called it a ceiling to drive down.
  **[adoption-only]** `SDLC.template.md` states the procedure and the rendering rule: an
  unchanged baseline reads `N (unchanged for K arcs)`, never `held` — a stall must not
  look like an achievement.
- **[installable]** `end-slice.md` §6: a gotcha recorded in **three consecutive slices**
  becomes a gate step, a hook, or a test — or is ratified unpreventable and says so with
  its recurrence count. One adoption recorded the same line-ending hazard four times,
  each note sharper than the last, each one followed, and it recurred every time.
  **[adoption-only]** `SDLC.template.md` bookkeeping rules state it canonically;
  `PROJECT_INDEX.template.md`'s Environment gotchas comment points at it.
- Kit-development (not shipped): **invariant 15** — every verification step names the
  environment it verifies against — added to `KIT_INVARIANTS.md` with its specimen and
  to `/kit-check`'s reading passes.

### Fixed
- **[installable]** `end-phase.md` §5 and `end-slice.md` §3: **verify each review
  finding against the source before it enters a fix batch, and report the findings that
  did not survive alongside those that did.** Nothing previously sat between "run the
  review" and "apply fix batches". Two of five reviewers on one arc produced CRITICALs
  whose stated trigger was factually false; followed literally, the step would have
  taken both fixes into a live authorization path. The reporting half is not optional —
  a discarded finding is evidence about the reviewer.
- **[installable]** `sdlc-setup.md` (both modes) and `end-phase.md` §3: a command the
  **owner** will execute is verified in the **owner's shell**, not an agent's — the
  owner runs the acceptance command during setup and pastes the result, and the resolved
  interpreter path is recorded in Environment gotchas. A documented run command was
  broken for one owner (a conda `base` interpreter their profile put on `PATH`) and
  verified working by agents, whose tool-shells never load that profile, for four
  phases of green gates. **[adoption-only]** `SDLC.template.md` states it at the
  acceptance-review step.
- **[installable]** `sdlc-retro.md` §2: the friction-log sweep now reads the log for
  **status and age**, not only content — unabsorbed entries are reported with how many
  phases they have survived, and anything older than one phase is carried into the new
  report automatically. The absorbed-marker convention existed; nothing read it.
- **[installable]** `end-phase.md` step 7 + **[adoption-only]**
  `PROJECT_INDEX.template.md`: index sections are marked **bounded** or **growing**, and
  closed-phase per-slice detail is archived into that phase's own spec file at the phase
  close. One adoption's single source of truth reached 2,400 lines with the answer to
  "what do I do next" buried above five phases of merged history. Nothing is deleted —
  the file is a dashboard first and an archive never.

## 0.8.0 — 2026-07-22

The G1 batch: the five accepted kernels of `CRITICAL_GAPS_ANALYSIS.md`, an external
review of the kit at 0.7.0 that was challenged before acceptance — the verdict, the
owner answers that re-weighted it, and the rejected remainder (enforcement engine, risk
profiles, full secure-development lifecycle, slice PRs, deployment lifecycle states)
are recorded in `FEATURE_PLAN.md` §11. Every accepted change follows R2's shape: small,
reconcile-shaped, markdown-only — no new files, no new placeholders, no tooling.

### Added
- **[installable]** `end-phase.md` step 7: the deploy question now ends in a
  **verified, recorded outcome** — the deployed artifact is checked against the
  platform's own record (the deploy run's SHA, the dashboard's deployed-commit field)
  and the result lands in the Phase History row's Notes cell (`deployed+verified
  <date>` / `deploy pending — <where tracked>` / `n/a — no deploy`), with a pending
  deploy carried in START HERE until verified. **[installable]** `sdlc-setup.md`'s two
  deploy questions also capture how a deploy is verified (same `{{DEPLOY_NOTE}}`
  placeholder, richer resolution). **[adoption-only]** `SDLC.template.md` phase-end
  step 6 states it canonically; `PROJECT_INDEX.template.md`'s Phase History comment
  and `CLAUDE.template.md`'s `/end-phase` summary mention the outcome.
- **[installable]** `next-slice.md` §3 + **[adoption-only]** `SDLC.template.md` Shape:
  the **hotfix exception** — an urgent production fix while an arc is open branches
  `fix/<slug>` off main with its own minimal PR and Phase History row, the only
  sanctioned second unmerged branch; afterward the arc branch merges main and re-runs
  the gate before its next slice, so the arc never drifts silently from production.
- **[adoption-only]** `GATE_RECIPES.md`: security checks CI already runs (dependency
  audit, secret scan, static analysis) are part of "the gate must match CI" — fast
  ones join the local gate, slow or credentialed ones stay CI-only but are listed in
  the gate section of `spec/SDLC.md`. **[installable]** `sdlc-setup.md`'s Existing-mode
  survey collects them.
- **[installable]** `plan-phase.md` step 4 + **[adoption-only]** `SDLC.template.md`
  phase-start step 2: the **consequence sweep** — behaviors touching auth, money,
  irreversible data operations, credentials, or regulated data must name their extra
  verification in the spec and appear in Risks & Deferred; consequence and size are
  different axes, and smallness is no exemption.
- Kit-development (not shipped): **invariant 14** — a recorded value names its
  enforcing artifact and the step that writes it reconciles the two — added to
  `KIT_INVARIANTS.md` with its specimen (the third field report's floor drift) and to
  `/kit-check`'s reading passes.

## 0.7.0 — 2026-07-22

The R2 batch: all three priority rows of `FIELD_REPORT_2026-07-22.md` (the third field
report — the first full arc run on kit 0.6.0), plus the distribution-readiness work
ahead of opening the repository to a general audience. The report's cross-cutting theme
runs through every fix: a number recorded in prose is not the number the machine
enforces — wherever a value lives in two places, bump both, then assert they agree.

### Fixed
- **[installable]** `end-phase.md` step 7 gains the coverage-floor bullet the ratchet
  was missing: if CI's printed coverage rose this arc, set the floor in the CI workflow
  file to just under CI's printed number in the same docs commit, then **assert** that
  the floor recorded in the index and the value in the workflow file are identical —
  the record is a claim, the workflow value is the enforcement. A real arc recorded
  "28 → 32" in two prose homes while CI silently enforced 28 (finding 1).
  **[adoption-only]** `SDLC.template.md` states the boundary procedure canonically
  (*Coverage floor* section + *Phase end* step 6).
- **[installable]** `next-slice.md` §2 re-derivation is now proportional to the
  `measured`/`suspected` marker it previously read and then ignored: `measured` →
  spot-check that the cited anchors and behavior still hold; `suspected`, or a
  `measured` entry whose anchors drifted or whose spot-check surprises → full
  reproduce-or-disprove, re-tagged with what it finds. Every wrong-cause catch on
  record stays in the full-treatment class (finding 2). **[adoption-only]**
  `SDLC.template.md` slice-loop step 2 mirrors the rule.
- **[installable]** `sdlc-update.md` step 5 now prescribes the bundle-replacement
  mechanism instead of leaving it to improvisation: copy-over-in-place — remove only
  the files the old version's manifest lists, then `cp -r $K/. sdlc-kit/`, never
  `rm -rf` the directory. The improvised `rm -rf` failed half-done on a real Windows
  update (directory busy after every file was unlinked) and on any platform opens a
  window with no bundle at all (finding 3). The root README's update section states
  the same mechanism.
- `reference/SKILLS.md` no longer claims `python-pro.md` carries "no license text" —
  the file's frontmatter self-declares `license: MIT`; the record now says so while
  keeping its redistribution status unverified (no locatable upstream). Found by this
  release's `/kit-check` pass.

### Changed
- Release assets now use stable, version-free names (`sdlc-kit.tar.gz`, `sdlc-kit.zip`,
  `sdlc-kit.CHECKSUMS.txt`) so the README's `releases/latest/download/…` one-liner
  works verbatim. The version still travels in the tag, the release title, and
  `sdlc-kit/VERSION` inside the archive. Applies from the next tag; releases up to
  v0.6.0 keep their `sdlc-kit-<version>.*` names, and the README says so.
- Root README: prerequisites stated (Claude Code, git, a POSIX shell with `sha256sum`),
  the download one-liner fixed, and a new *Reporting problems and field reports*
  section. The bundle README states the same prerequisites (manifest regenerated).

### Added
- `.github/ISSUE_TEMPLATE/` — a one-finding bug-report template and a field-report
  template mirroring the shape `/sdlc-retro` emits, so submitted reports arrive in the
  form the triage process already consumes.

## 0.6.0 — 2026-07-20

The agents-and-model-tiers batch (`FEATURE_PLAN.md` F2), plus two residues from the
0.5.0 migration. Two governing rules, both now stated in `SDLC.template.md`:
parallelism is **read-only fan-out within a step only** (never implementation, never
across slices), and every owner interaction stays in the main session — subagents
cannot ask, so no halt point moves. The five-halt-point invariant stands.

### Added
- **[installable]** New install mapping — the first new destination since
  `REVIEW_LENSES.md`: `agents/` → `.claude/agents/`, project-scoped agent definitions
  inherited on clone like the commands. Initial set is one file, deliberately:
  `sdlc-surveyor.md`, a read-only mechanical-collection agent (`tools: Read, Grep,
  Glob`; `model: haiku` — kit-set, because collection gains nothing from a bigger
  model). It collects and reports verbatim, with denominators; it never analyzes.
  Both classification scripts (`sdlc-update.md` step 3 and the root README's update
  section) now enumerate `.claude/agents/` with an `agents/` prefix match, and their
  denominator checks count both destination directories. Updaters from ≤0.5.0 receive
  the agent via the new-in-install-set clause, not classification.
- **[installable]** `plan-phase.md` step 4: the seven adversarial sweeps run as
  **parallel read-only subagents** — the command's heaviest context load, delegated;
  findings return to the main session, where every question and decision stays with
  the owner. Sweep agents analyze and therefore inherit the session model — the haiku
  surveyor is explicitly excluded from this step. The feasibility check names
  `sdlc-surveyor` (it locates seams; it does not judge them).
- **[installable]** `sdlc-setup.md` gains the **model-policy poll** (both modes, the
  process-fit round): a three-tier recommendation (High `opus` — planning, analysis,
  adversarial review; Medium `sonnet` — code to an existing spec; Low `haiku` —
  mechanical collection) confirmed or adjusted by the owner. Recorded in
  project-owned homes only: the policy as `{{MODEL_POLICY}}` in `spec/SDLC.md`, the
  optional pinned session default as `{{DEFAULT_MODEL}}` in `.claude/settings.json`
  (`"model"` key; line deleted when the owner keeps the harness default). Aliases
  only, never model IDs. Setup never writes a model into an installed command file —
  the rejected shape of field-report #1. `opusplan` on `plan-phase.md` remains
  deferred for lack of field evidence. `plan-phase.md` opens with a one-line pointer
  to the recorded policy.
- **[adoption-only]** `SDLC.template.md`: the read-only fan-out rule and the model
  policy section (`{{MODEL_POLICY}}`); `settings.template.json`: the `"model"` line
  (`{{DEFAULT_MODEL}}`). Placeholders #35 and #36, both resolved by the poll.
- **[adoption-only]** `PROJECT_INDEX.template.md` seeds a **Kit friction log**
  section — process friction (tooling noise, workarounds, silent moments) gets a
  dated one-line home the moment it is felt. `/sdlc-retro`'s recorded-but-unactioned
  sweep mines this section first **[that half installable]** and treats its absence
  on an older adoption as a small finding. Residue of the 0.5.0 migration: TFit's
  friction log had no kit-side counterpart for other adopters.
- **[adoption-only]** Setup's `.gitattributes` guidance widens from `*.md text eol=lf`
  to `* text=auto eol=lf` (New mode writes it; Existing mode offers it, with a scoped
  fallback for owners wary of repo-wide policy). The `*.md`-only pin was measured to
  miss four non-markdown bundle files (`LICENSE`, `MANIFEST.sha256`, `VERSION`,
  `settings.template.json`) on the 0.5.0 TFit update — same phantom-modification
  noise class, one size smaller. The repo-wide form is what this kit's own
  `.gitattributes` uses.

### Fixed
- **[adoption-only]** `reference/SKILLS.md` onboarding checklist said "the five SDLC
  commands"; the set has been seven since 0.4.0 (`sdlc-retro`, `sdlc-update`). Its
  Required table gains the kit-agents row.
- **[adoption-only]** Halt 3's template wording scoped design questions "mid-slice";
  `end-phase.md` has always (correctly) halted on design questions found by the
  whole-arc review too. The template now owns that scope — "mid-slice or by a
  review" (this release's `/kit-check`, invariant 2).
- Root README: the file tree still marked `mutation-testing.md` optional (always
  installed since 0.5.0), and the update section lacked the command's "claim only
  what was checked" rule — both brought back into agreement (invariants 7, 8).

## 0.5.0 — 2026-07-20

The retro-fix batch: all 15 priority rows of `FIELD_REPORT_2026-07-20.md` — the first
real run of `/sdlc-retro`, on the same adoption that produced the first field report.
Cut ahead of the planned agents batch because the report's top rows are a live defect
class in the update path itself. The report's cross-cutting theme — checks whose
denominator was assumed rather than enumerated — is the thread through nearly every
entry below.

### Fixed
- **[installable]** `sdlc-update.md` step 5 no longer replaces a kept `sdlc-kit/`
  folder blind: it enumerates the folder's **actual contents** against the manifest
  first, reports anything un-manifested, and HALTs — a project put that file there, and
  one real update silently deleted a project's only local copy of two commits of
  authored work while reporting "nothing project-owned touched". Step 6 now permits
  that reassurance only when the final diff was actually read (report finding 1).
- **[installable]** `sdlc-update.md` step 4 reports **content-changed counts separately
  from touched counts**, so "5 changed, 19 touched" replaces the flat "24 modified"
  whose known-meaningless noise is exactly where the deletion above went unread
  (finding 12, the mechanism of finding 1).
- The root README's update section mirrors both changes plus the arc-boundary rule —
  the command and the section state the same procedure by definition.
- **[installable]** `end-slice.md` §3 named a review tool that does not exist ("the
  code-review skill"); a real run substituted silently and well, which is why nobody
  looked. The per-slice reviewer is now `pr-review-toolkit:code-reviewer`, the built-in
  `/code-review` is identified as the owner-typed escalation, and any substituted tool
  must be named in the hand-back (finding 6; `reference/SKILLS.md` and setup's step 1.2
  check follow).

### Added
- **[installable]** `end-slice.md` gains a **mutation-check step**: every new guard,
  branch, or error path is deleted or inverted once and the suite watched to fail on
  exactly the intended test. The kit shipped `mutation-testing.md` and no workflow step
  ever invoked it; used by habit on a real project, it caught a test that could not
  have failed and proved a production defect's root cause — the single
  highest-yield check in the kit, previously reachable only by memory (finding 4).
  `mutation-testing.md` accordingly flips from offered to always-installed
  (`sdlc-setup.md` step 5, `reference/SKILLS.md`) — updaters who declined it at
  adoption receive it as a new-in-install-set file.
- **[installable]** `end-slice.md` §3 gains the two lenses slice review structurally
  lacked, both paid for in production: name each **consumer** of a changed error/return
  path and what it did with the old behavior (finding 2 — two arcs, two defects that
  survived every slice review, one live in production); and ask whether any **test
  double** omits a side effect or simplifies the error surface of what it replaces
  (finding 5 — a recorder that dropped one flag assignment hid a live bug through four
  reviews).
- **[installable]** `next-slice.md` §2: **re-derive a backlog entry's stated cause
  before writing any fix** — 3 of 3 entries checked on a real project stated a wrong
  cause, and a fix aimed at a fictional trigger can be right anyway, pass every test,
  and teach the next reader a false fact (finding 3). Deferred entries now mark their
  cause **measured** or **suspected** at the writing end (`end-slice.md` §3,
  `templates/PROJECT_INDEX.template.md`).
- **[installable]** `next-slice.md` §3 states the branch rule mode-independently —
  slices accumulate on one arc branch until `/end-phase`; only `/end-phase` opens a
  PR — and checks for **any unmerged arc branch**, not just "am I on main".
  STABILIZATION branches are named for the arc's theme, not their first slice
  (finding 7; `end-slice.md` notes state the accumulation rule its PR prohibition
  always assumed).
- **[installable]** `end-phase.md` post-merge bookkeeping asks the **deploy question**
  (merging is not shipping — a production fix once sat unshipped behind exactly this
  missing step) and **surfaces the backlog** with severity counts for one owner
  decision: convert, defer, or drop (findings 9, 10). Neither is a new halt; the
  five-halt-point invariant stands.
- **[installable]** `sdlc-update.md` states *when* to update: at a phase/arc boundary,
  never with an arc in flight — three updates once landed in the three hours before an
  arc's first slice, and which kit version governed which slice is now
  unreconstructable (finding 8).
- **[installable]** `sdlc-setup.md`: warns that a kept `sdlc-kit/` folder is kit-owned
  and **volatile** (project notes go to a project-owned path); checks `.gitattributes`
  defines an `eol` for `*.md` and offers `*.md text eol=lf` in both modes (findings 1,
  12 — the one-line fix for the phantom-modified noise).
- **[installable]** `sdlc-retro.md` step 1 gains the co-development clause — when the
  kit's own repo is at hand, orientation reads the kit-side planning docs too — and
  step 2 sweeps for **recorded-but-unactioned friction** on both sides. The first real
  retro missed a friction item the kit's plan had already recorded and labeled as retro
  material; the command could only mine what the project wrote down (finding 12's
  method note).
- **[adoption-only]** `templates/SDLC.template.md` carries the canonical statement of
  every process change above: the one-arc-one-branch-one-PR rule in *Shape*, halt 2
  narrowed to skip owner-decided slices (finding 11 — the owner's instinct was to
  delete it; the retro narrowed it instead), the re-derive rule, the renamed reviewer
  and its two lenses, the mutation-check step, and the deploy question + backlog
  presentation at phase end. New placeholder `{{DEPLOY_NOTE}}`, resolved by a new
  deploy-procedure question in both setup interviews — the placeholder contract holds.
- **[adoption-only]** `templates/TESTING.template.md` mock policy: a double that stands
  in for production code must reproduce its **side effects and error surface**, or the
  test drives the real thing (finding 5).
- **[adoption-only]** `templates/CLAUDE.template.md` command summaries follow
  (mutation check; deploy question).

## 0.4.0 — 2026-07-19

The improvement loop gets its input side: `/sdlc-retro` turns a finished phase into
evidence, so the next plan rests on what a run actually taught rather than on what
someone remembered to write down. Cut ahead of the feature plan's schedule (which put
0.4.0 after the agents batch) so the command can be exercised on a real adoption —
the same reason the last two releases were cut, and the same reason they found defects.

### Added
- **[installable]** `commands/sdlc-retro.md` — `/sdlc-retro`, lessons-learned extraction
  at a phase boundary. The improvement loop had a proven output side (field report →
  plan → batches → release → migrate) and a manual input side: `FIELD_REPORT.md` was
  written by hand, so the kit's evidence supply depended on someone volunteering a
  retrospective. The command mines what the process already forces onto disk —
  deferred-backlog provenance tags, the gate-baseline trajectory in `spec/SDLC.md`,
  Phase History, `git log` friction signals — then interviews the owner and sorts every
  lesson into exactly two piles: project facts into the project's own files, process
  findings into `spec/SDLC_RETRO_<date>.md` in the shape of `FIELD_REPORT.md`. It never
  submits anything; whether a finding reaches the kit is the owner's call. Refuses to
  run on a project with too little history rather than manufacturing findings.
- **[adoption-only]** `templates/CLAUDE.template.md` lists `/sdlc-retro` alongside the
  four daily commands, so an adopting project learns the command exists. A command
  installed and named nowhere the project reads is a command nobody runs.
- **[installable]** `end-phase.md` step 7 offers `/sdlc-retro` after the phase closes.
  Every other kit command is reachable from the process — `SDLC.md` names `/plan-phase`,
  `/plan-phase` hands off to `/next-slice`, `/end-slice` to `/clear`. The retro had no
  caller, which for *this* command is self-defeating: it exists because the evidence
  supply depended on someone volunteering a retrospective. It is offered rather than
  required, and stays out of `SDLC.template.md` deliberately — a mandatory retro after
  every phase is the ceremony the retro's own "what would you delete?" question exists
  to catch. The failure it prevents is silent: no error, no drift, no `/kit-check`
  finding, just a command that ships in every bundle and never runs.

### Fixed
- The root README's *Updating an adopted project* section was missing the
  **new-files-in-the-target** clause that `sdlc-update.md` step 5 already had — so the
  two statements of the procedure disagreed, which the kit defines as a bug. A human
  following the README by hand would finish step 4 with no instruction that would ever
  create a newly-installed file, and step 6's verification checks only files you copied,
  so the omission verified clean. Found by `/kit-check` invariant 8 while adding
  `sdlc-retro.md` — the first new installed file since the clause was written, and
  exactly the case it exists for.
- **[adoption-only]** `reference/SKILLS.md`'s kit-command row listed five commands,
  omitting `sdlc-update` (shipped in 0.3.0) and `sdlc-retro`. It is a derived statement
  of the install mapping, so it now names its source of truth instead of quietly drifting
  from it a third time.
- **[installable]** `sdlc-update.md` step 5 now says explicitly that files **new in the
  target version's install set** are copied in — classification never sees them (the
  project does not hold them yet), and the command's first real run (TFit,
  0.2.0 → 0.3.0, which introduced two new installed files) had to infer this from the
  source list rather than being told.

## 0.3.0 — 2026-07-19

Everything the field report asked for that 0.2.0 did not ship — and the kit's own
self-check, whose first run found 15 more defects, all fixed here.

### Fixed
- The *Updating an adopted project* procedure hashed the **working tree**, which reports
  every file as drifted for any Windows adopter whose project does not pin line endings —
  the kit stores LF, their checkout holds CRLF. The check looked like it worked and was
  uniformly wrong. It now hashes committed content (`git cat-file -p :path`), which is LF
  on every platform. Found by running the documented procedure against a real adopted
  project rather than a synthetic one.
- The retroactive path for projects adopted before 0.2.0 is now a complete script, and
  notes that `v0.1.0` predates the restructure (kit files at `commands/`, not
  `sdlc-kit/commands/`).
- Both scripts now avoid a trap that produced confident wrong answers: probing for a path
  with `git cat-file … | sha256sum` reports the *pipeline's* status, so a missing path
  yields the hash of empty input and silently matches the wrong entry. Documented, along
  with a denominator check, since the failure mode is a plausible result rather than an
  error.

The three fixes above changed no file inside `sdlc-kit/`. The entries below do, and reach
adopters at the next release; the bundle manifest is regenerated in the same commits (the
release workflow *verifies* the manifest rather than regenerating it, so a stale one
fails the next tag push).

### Added
- **[adoption-only]** `{{SDLC_SCOPE}}` in `SDLC.template.md`, directly below the title,
  and **[installable]** `/sdlc-setup` now asks in both modes whether the process governs
  the whole repo or a subset, and what is explicitly out of scope. Mixed repos are
  common; the first adoption had to record this decision in three files by hand.
- **[adoption-only]** `SDLC.template.md`, CI section: when local and CI disagree about a
  measurement, CI is authoritative — and the disagreement is itself a finding to explain
  before any threshold moves. The kit previously never contemplated the two disagreeing.
- **[installable]** `end-slice.md` §5 (and the matching bookkeeping rule in
  `SDLC.template.md`): a slice that adds a tool, runtime, or service the gate now
  requires records it and adds it to CI in the same commit — a gate dependency
  discovered by a contributor's red run is a documentation bug.
- **[installable]** `end-phase.md` §3: to exercise failure paths during acceptance
  without risking authoritative data, prefer breaking the connection over corrupting
  the data — stop the server; the failure paths are identical and no real data moves.
- **[adoption-only]** `PROJECT_INDEX.template.md`: a dedicated *Environment gotchas*
  section (previously these facts had no home of their own inside *Notes & gotchas*);
  the Existing-mode adoption-row convention for Phase History
  (`| — | **SDLC adopted** | pre-SDLC | … |`, back-filled rows marked as recorded for
  the arc, not as process history); and backlog provenance tags
  (`"(slice review, <date>)"`) — the practice the field report's own retrospective
  called the most useful part of the run.
- **[adoption-only]** `TESTING.template.md` §*Test Isolation — Enforced, Not Promised*:
  the field report's near-miss (a suite calling the live Google Calendar API for three
  slices, green the whole time) as a headline rule — *partial isolation is worse than
  none, because it reads as complete* — plus three checks the kit specifies without
  shipping code: outbound network blocked, credentials unreachable, every home/data-dir
  seam isolated. A new `{{ISOLATION_HARNESS}}` placeholder records where the harness
  lives and the proof that each check has been made to fail.
- **[installable]** `reference/REVIEW_LENSES.md` — deep-dive review lenses behind a
  conditional pointer in `end-slice.md` §3, read only when the slice's diff matches a
  trigger (error-propagation changes; pattern sweeps or trusted check-scripts), so
  ordinary slices pay no context for them. The error-propagation lens: a new raise is
  done when every caller has been re-read; the mirror question *what did I stop seeing?*;
  a status code is a claim about fault. The verify-the-denominator lens takes its worked
  examples from the 0.2.0 session's three confidently-wrong checks rather than the field
  report's miscount — in each, the check returned a *plausible* answer, so nothing
  prompted a second look — paired with the rule that a check is only trustworthy once it
  has been made to disagree. Unlike the rest of `reference/`, this file is **installed**
  (`→ .claude/commands/REVIEW_LENSES.md`, both setup modes) so the pointer resolves in
  projects that removed the kit folder after setup; it is kit-owned, joins the
  manifest/update path, and the README's classification scripts now try the `reference/`
  prefix alongside `commands/` and `skills/`.
- **[adoption-only]** `TESTING.template.md`: a *Skip discipline* subsection beside the
  mock policy — a test must **fail**, not skip, when a tool it requires is absent; a
  silently-skipped test is the same false green as one that reached the real service —
  and *What a test may assert about errors* in §Test Isolation: asserting "returns empty
  on error" is usually pinning a bug (assert that the error propagates instead), and a
  new invariant is checked against what the system already does, not what sounds right.
- **[installable]** `/sdlc-setup` authors the isolation harness for the detected stack
  (New mode step 4; Existing mode proposes it at the feedback halt) and **proves each
  check by its negative case** — a deliberate violation must fail the suite loudly,
  naming what was attempted, before the check is described as enforced. If the owner
  defers it, the gap goes to the backlog and `{{ISOLATION_HARNESS}}` records what is
  actually enforced today — never enforcement that does not exist. Acceptance was run
  for real in a non-Python stack (Node): the harness authored from the spec alone
  failed loudly on a deliberate `fetch` (naming the address) and a credential-path
  read, then ran 3/3 green with a shell-set token provably not reaching tests.
- **[installable]** `commands/sdlc-update.md` — the update procedure as an installed
  command, closing the field report's #14 outright. It classifies every installed file
  against the manifest of the version the project is **on**, hashes committed content
  (never the working tree), tries all three install prefixes with a denominator check,
  halts exactly once (per-file owner decision on drifted files — never auto-overwritten),
  touches nothing project-owned, and re-stamps `spec/SDLC.md` last so an aborted update
  never claims a version it does not hold. The command and the root README's *Updating an
  adopted project* section deliberately state the same procedure twice — they are
  cross-pointed, a disagreement between them is defined as a kit bug, and keeping them in
  agreement is a `/kit-check` invariant candidate. `SDLC.template.md`'s update pointer
  now names `/sdlc-update` instead of the home-repo README, which an adopted project may
  not hold.
- **[installable]** `/sdlc-setup` Existing mode: the analysis step now globs for
  pre-existing `PROJECT_INDEX.md` / `INDEX.md` / `STATUS.md` anywhere in the tree and
  surfaces hits at the feedback halt with an offered rename of the pre-existing file —
  the kit is about to make `spec/PROJECT_INDEX.md` the single source of truth, and a
  same-named neighbor is how a session reads the wrong file. If the owner keeps both
  names, the disambiguation is recorded in project-owned files (Environment gotchas), not
  in command prose. Scoped to Existing mode, as planned; renaming the kit's own file
  remains deferred until the update path has been exercised at scale.
- **[installable]** `end-phase.md` §5: one sentence on why the whole-arc review exists —
  slice reviews each see one layer, so arc-level bugs live in the seams between slices
  and are invisible to every per-slice review by construction.
- **[adoption-only]** `SDLC.template.md`, gate-baseline section: a count can also hold
  still because the checker stopped looking — suppressions, skipped tests, and constructs
  that hide code from analysis freeze the number while shrinking what it measures.
  **Flagged unsolved:** this is a prose warning, which the field report's own thesis says
  is the weak form of a fix. The real mechanism records *checker reach* (suppression
  count, `Any`-expression share) alongside the error count so a flat count with degrading
  reach becomes visible; designing that is deliberately deferred — it is placeholder- and
  setup-work sized like a batch of its own.
- **Kit self-check** (root-only; nothing an adopter receives): `KIT_INVARIANTS.md`, the
  canonical ledger of 13 invariants — each carrying the real shipped defect that
  motivated it, as the check's negative case — and `/kit-check`
  (root `.claude/commands/kit-check.md`), an agent reading pass over the ledger, not a
  grep suite: the greppable checks (README tree, manifest currency, `{{` census, step
  references) run as commands inside it, but the invariants that have actually shipped
  defects (a false project fact in prose, a semantically-resolved placeholder, a pointer
  that dangles only post-setup) are invisible to pattern matching — the literal
  placeholder name-match was tried and produced 24 false positives out of 32. Both live
  at the root because invariant 12 forbids kit-development-only files in the bundle —
  the batch as first planned put them *in* the bundle, which would have installed a
  kit-development command into every adopting project.

### Fixed — by /kit-check's first real run

The pass was run before shipping it and disagreed immediately: 15 findings, all fixed
in this release. The ones with teeth:

- **[installable]** `end-phase.md` asserted *"branch protection requires the CI check"*
  — a repo-configuration fact that is false for any adopter without branch protection,
  the same defect class as 0.2.0's baseline assertion (nothing in setup configures or
  verifies branch protection). The command now states the rule without asserting the
  enforcement; **[adoption-only]** `SDLC.template.md`'s CI section softened to match.
- **This changelog's own marker definition classified all of `reference/**` as
  adoption-only** — contradicting the install mapping (and its own entries):
  `reference/REVIEW_LENSES.md` is installed and tracks upstream, so a future change to
  it filed per the old definition would have been tagged *[adoption-only]* and never
  routed to adopters by `/sdlc-update`, which reads these markers. Header fixed;
  **[installable]** `sdlc-update.md`'s Notes no longer repeat the stale generalization.
- The README's manual update procedure **had no verification step**: `/sdlc-update` §6
  re-classifies against the target manifest to prove the classifier discriminates, and
  the README — the stated path for pre-command adopters — went straight from copy to
  re-stamp. Added, along with the command's replace-a-kept-`sdlc-kit/`-folder-wholesale
  step, which the README also lacked (a stale kept folder sits beside a re-stamped
  `spec/SDLC.md` claiming a version it does not hold). Both were disagreements between
  the procedure's two statements — found by the invariant recorded when the second
  statement was written.
- **[installable]** `sdlc-setup.md` Existing mode installed the edit-time hook with no
  proof it blocks — the deliberate-lint-error verification existed only in New mode,
  and Existing mode is both the field-tested path and the riskier install (hook
  *merging*). The proof is now required in both modes.
- **[installable]** `skills/python-pro.md` carried a "Reference Guide" table pointing
  at five `references/*.md` companion files that exist nowhere — not in the kit, not
  installed — so a Python session was instructed to load five dangling paths. Table
  removed; the divergence from upstream is recorded in `reference/SKILLS.md`, whose
  provenance note (with `THIRD_PARTY_NOTICES.md`) now also states plainly that
  `python-pro.md` has no identified upstream license, rather than implying blanket MIT.
- **[installable]** `sdlc-setup.md`'s close-out exit check grepped all of `.claude/`,
  which contains the installed copy of `sdlc-setup.md` itself — a file that
  legitimately names placeholders — so the check false-positived on every adoption
  (plan §8.11, left for this batch deliberately). Scoped to exactly the instantiated
  files: `CLAUDE.md spec/ .claude/settings.json`.
- **[adoption-only]** `SDLC.template.md` + **[installable]** `sdlc-setup.md` +
  `reference/GATE_RECIPES.md`: the coverage floor now has a recorded home — a
  `{{COVERAGE_FLOOR}}` line in the gate section (`TBD from first CI run` until one
  exists), resolved by both setup modes, enforcement staying in CI. Previously the
  "record TBD" instruction named no destination.
- Smaller finds, same pass: the canonical template never stated two rules the installed
  commands enforce (push at slice end; the conditional review lenses) — both added
  **[adoption-only]**; `{{STOP_COMMAND}}` had no producing interview question (now
  asked with the run command, both modes, **[installable]**); the formatter was asked
  for and never routed anywhere (now in scaffold step 1); `plan-phase.md` read a
  "product direction" section `PROJECT_INDEX.template.md` does not scaffold (pointer
  trimmed, **[installable]**); the root file tree was missing `.gitattributes` and
  `.gitignore` (invariant 5's first mechanical catch).

## 0.2.0 — 2026-07-19

Version identity, an update path, and the two defects the first field report found in the
shipped kit.

### Fixed
- **[installable]** `commands/end-slice.md` asserted *"The typecheck baseline is green"*
  unconditionally, which is false on any project adopted with a red baseline — a mode the
  kit advertises as supported. Both `end-slice.md` and `end-phase.md` now read the gate
  baseline from `spec/SDLC.md` instead of assuming it. Root cause, now a kit invariant:
  **a command file may not state a fact about the adopting project.**
- **[installable]** `/sdlc-setup` asked for a coverage floor defaulting to **70%**, and
  **[adoption-only]** `reference/GATE_RECIPES.md` justified that number as "Dungeon Daddy
  uses ≥70%" — a constant imported from another project and never measured. Both removed.
  The floor is now set from the first green CI run using CI's exact invocation, and only
  ever raises. *A remembered constant is not a measurement.*

### Added
- `sdlc-kit/VERSION`, `sdlc-kit/MANIFEST.sha256`, `sdlc-kit/LICENSE`, and a bundle-local
  `sdlc-kit/README.md`, so a downloaded artifact is self-describing, verifiable, and
  carries its MIT license text as redistribution requires.
- This changelog.
- Root README: *Updating an adopted project* — the manual update procedure and the
  file-ownership table.
- Release workflow (`.github/workflows/release.yml`): packages `sdlc-kit/` as
  `sdlc-kit-<version>.tar.gz` and `.zip` on tag push and attaches them to the release.
- **[adoption-only]** `{{KIT_VERSION}}`/`{{ADOPTION_DATE}}` in `SDLC.template.md`, so a
  later update knows its baseline without guessing, and `{{GATE_BASELINE}}`, which gives
  the measured gate baseline one definite home for the commands to read. **[installable]**
  `/sdlc-setup` resolves all three — the baseline only after it has actually measured it.

- `.gitattributes` pinning text files to LF. Checksums are only meaningful if the bytes
  are identical on every platform; without this a Windows checkout hashes CRLF and a
  Linux one hashes LF, so the same kit version would report drift on every file.

### Changed
- Repo restructured: `sdlc-kit/` is now the shippable product; the root holds
  documentation *about* the kit. **[installable]** — the only installable file this
  touched is `commands/sdlc-setup.md`, whose close-out step pointed at a kit-local README
  that the restructure removed; it now points at the home repo. No behavior change.

## 0.1.0 — 2026-07-19

Initial extraction of the Agentic SDLC kit from the Dungeon Daddy project: the two-mode
`/sdlc-setup` command, the four daily commands (`plan-phase`, `next-slice`, `end-slice`,
`end-phase`), the vendored MIT TDD skill set, five templates, and the gate/skills
reference docs.

Tagged retroactively at `bdc0ba1`. The commit after the initial one added only
`FIELD_REPORT.md` and touched no installable file, so the installable surface is identical
across both commits — which is what makes the retroactive tag honest.
