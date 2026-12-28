# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This repo contains **no application code** — it is a distributable kit of Claude Code
prompt files (commands, skills, templates, reference docs) that describes and automates a
software development lifecycle. There is nothing to build, lint, or test. The only
verification available is reading for internal consistency: `/kit-check` runs that
reading pass against the canonical ledger in `KIT_INVARIANTS.md` (see *Invariants*
below for the working summary).

The kit is **not applied to itself**: there is no `spec/`, no gate, no phase branches
here. Work on this repo is ordinary editing plus careful cross-file consistency.

## Repo layout: product vs. docs about the product

The repo root is **not** the kit. `sdlc-kit/` is the shippable product — the only folder
that is copied into an adopting project, and the unit that gets packaged as a release
artifact. Everything at the root (`README.md`, `CLAUDE.md`, every `FIELD_REPORT*.md` — the README's
file tree is the one enumeration of them — `IMPROVEMENT_PLAN.md`, `FEATURE_PLAN.md`,
`FEATURE_PLAN_HISTORY.md`, `KIT_INVARIANTS.md`, `LICENSE`, the root `.claude/commands/`,
the root `tools/` — re-runnable proofs for the shipped hook artifacts and the
close-out evidence checker, plus `slice-profile.py`, the one measurement among them,
which are kit-development checks and not part of the process the kit installs)
is documentation *about* the kit and must never end up in an adopter's repo.
`FEATURE_PLAN.md` carries only the standing decisions, running clocks, and active work;
its retired sections (§1–§51, moved in two passes) live in `FEATURE_PLAN_HISTORY.md`
with numbering preserved, so a `FEATURE_PLAN.md §N` reference with N ≤ 51 — here or in
any older document — resolves there.

When adding a file, the question is always: does an adopting project need this at setup or
slice time? Yes → `sdlc-kit/`. No → root.

Paths below written as `commands/…`, `templates/…` are relative to `sdlc-kit/` — the same
way they read once the folder is sitting in a target project.

## Architecture: three layers, one direction of flow

```
sdlc-kit/ (the product)  ──/sdlc-setup──▶  target project
  templates/*.template.*                     CLAUDE.md, README.md (when absent), spec/*.md
                                             (Claude Code: .claude/settings.json — bare
                                              launchers only — plus .github/hooks/
                                              sdlc-gate-claude.sh, sdlc-tdd-guard.py)
                                             (Copilot: .github/hooks/, .github/agents/)
                                             (both CLIs: .github/hooks/sdlc-close-out.sh,
                                              sdlc-impact.py, sdlc-cosmetic.py and
                                              sdlc-state.py, plus
                                              sdlc-skill-ledger.sh where accepted —
                                              one body for both since 0.31.1)
  commands/*.md                              .claude/commands/*.md
                                             (Copilot: .github/skills/<name>/SKILL.md)
  skills/<name>/SKILL.md                     .claude/skills/<name>/SKILL.md
                                             (project-scoped; both CLIs read it)
  reference/*.md                             (stays put — consulted by setup, not installed,
                                              EXCEPT REVIEW_LENSES.md → .claude/commands/;
                                              UPDATE_NOTES.md is read by /sdlc-update)
```

`commands/sdlc-setup.md` is the entry point and the only file that reads the others. It
runs in two modes — **New Project** (interview → scaffold → establish a green gate) and
**Existing Project** (analyze → propose → confirm → generate, merging never overwriting) —
and it instantiates every template, installs the four daily commands, `sdlc-retro.md`,
`sdlc-update.md`, `sdlc.md`, the vendored TDD skill set, and the two kit-written change passes
(`diff-review`, `change-verify`), writes the edit-time hook, and installs the close-out
evidence checker (`.github/hooks/sdlc-close-out.sh`, verbatim, both CLIs; its stop-time
backstop was retired in 0.38.0), the architecture-impact adapter
(`.github/hooks/sdlc-impact.py`, verbatim, both CLIs, never offered — it is inert
without an Understand Anything graph) and the cosmetic classifier
(`.github/hooks/sdlc-cosmetic.py`, verbatim, both CLIs, never offered — it can only
grant the TDD guards' comment/format exemption) and the SDLC state helper
(`.github/hooks/sdlc-state.py`, verbatim, both CLIs, never offered — a command step the
hooks never run) — those four are the kit-owned files in that directory; every other
file there is project-owned.
`commands/sdlc-update.md`
brings an adopted project forward to a newer kit release; it and the root README's
*Updating an adopted project* section state the same procedure and must agree. The
per-release version notes are the exception: one home, never restated — the command's
step 5 for 0.32.0 onward, `reference/UPDATE_NOTES.md` for 0.14.0–0.31.3 (moved there in
0.37.0, read from the kit clone at update time), which since 0.47.0 also holds three
transition readings that left `/end-phase` — and the README points at them.

The process the kit installs is **phases → slices → TDD cycles**, gated by lint +
typecheck + tests, with exactly five owner halt points. `templates/SDLC.template.md` is
the canonical statement of that process; the four daily commands (`plan-phase`,
`next-slice`, `end-slice`, `end-phase`) are its automation. `spec/PROJECT_INDEX.md` (from
`PROJECT_INDEX.template.md`) is the single source of truth in an adopted project — the
load-bearing piece that lets a fresh session orient in seconds.

**The install split is by how a file is invoked, not by what it contains.** The eight
commands are user-typed entry points and go to `.claude/commands/` (on Copilot CLI,
packaged as `.github/skills/<name>/SKILL.md` — the flow diagram above shows both); the
six skills —
four vendored, two kit-written (three from 0.14.0 until `change-simplify` was retired in
0.38.0) — are model-invocable and go to
`.claude/skills/<name>/SKILL.md`. Both are
project-scoped, so both travel with a `git clone` — that was always the point, and until
0.14.0 it was served by putting everything in `.claude/commands/`. The move happened
because `.claude/skills/` is read by Copilot CLI as well, so one copy now serves both
CLIs; the commands stayed put for the opposite reason, since a command sitting in a
skills directory can be invoked by the model unbidden. The Copilot column of every
mapping is in `sdlc-kit/reference/COPILOT.md`, and `commands/sdlc-setup.md`'s install
list (New mode step 5) is the definition both READMEs and `sdlc-update.md` derive from —
keep them in step if you touch install paths. (An `agents/` → `.claude/agents/`
mapping existed on kits 0.6.0–0.9.0 and was retired in 0.10.0 with its only occupant,
the surveyor; `sdlc-update.md` still classifies `.claude/agents/` for the transition,
and now also handles the 0.14.0 skills move as a removal-and-re-add.)

## Invariants to preserve when editing

The canonical, full ledger is `KIT_INVARIANTS.md` at the root — 16 invariants, each with
the real defect that motivated it — and `/kit-check` is the reading pass that verifies
them. The six below are the working summary; on disagreement the ledger wins.

1. **The placeholder contract.** Templates carry `{{PLACEHOLDER}}` markers; setup must
   resolve every one, and its exit check is
   `grep -r '{{' CLAUDE.md spec/ .claude/settings.json` (plus `README.md` when setup
   instantiated it) — scoped to the instantiated
   files, because the installed `sdlc-setup.md` legitimately names placeholders.
   Adding a placeholder to a template without teaching `sdlc-setup.md` to ask for it
   breaks that check. **A comment in a markdown template is setup's instruction, tagged
   `<!-- SETUP:` and deleted by setup** (its close-out counts them, 0.43.0); a rule a
   later reader needs is body text, never a comment. `README.template.md`'s one
   untagged comment is the only exception. Current set spans `templates/` and the hook recipe in
   `reference/GATE_RECIPES.md` (which documents the hook and guard ones —
   `{{HOOK_*}}`, `{{SOURCE_GLOB}}`, `{{TEST_PATH_PATTERN}}`, `{{TEST_CMD_PATTERN}}`,
   `{{TEST_REPORT_PATTERN}}`, `{{GUARD_EXEMPT_PATTERN}}`).
2. **`SDLC.template.md` wins.** It says so itself: if a command and the SDLC file
   disagree, the file is right and the command is the bug. A process change therefore
   usually touches the template *and* one or more commands — check both.
3. **`skills/` has two provenance regimes.** Six files (four directories) came from
   upstream MIT repos; two (`diff-review`, `change-verify`) are kit-written with no
   upstream. `reference/SKILLS.md` records per-file provenance and
   verification dates, and `THIRD_PARTY_NOTICES.md` carries the attributions *and* says
   which files it does not cover. Editing a vendored skill diverges it from upstream —
   note that in `reference/SKILLS.md` rather than silently drifting. Describing a
   kit-written skill as vendored is the same defect pointed the other way.
4. **Gate recipes must match reality, not defaults.** `reference/GATE_RECIPES.md`
   repeatedly instructs setup to prefer the commands a project already runs in CI over the
   kit's suggested ones — "the gate must match CI, or the gate lies."
5. **The README's file tree** enumerates every file in the repo; adding or renaming one
   means updating it.
6. **Nothing kit-development-only may live under `sdlc-kit/`.** That folder is shipped
   verbatim to adopters and packaged as a release artifact; the field report, this file,
   and the improvement plan stay at the root.

## FIELD_REPORT.md is the open backlog

`FIELD_REPORT.md` documents the first external adoption (a Python project, Existing
Project mode) and lists 14 numbered gaps, each naming the file(s) that need to change,
with a prioritized table at the end. Treat it as the issue tracker — but check
`IMPROVEMENT_PLAN.md` §2 for what is already done before acting on it. The two findings
that were load-bearing context for any edit are both resolved: **#1** (a command
asserting a project fact) was fixed in v0.2.0 and became the invariant that commands
state no project facts; **#14** (no update path) is closed by `commands/sdlc-update.md`
plus the root README's update procedure — the two state the same procedure and must
agree.

Its cross-cutting conclusion is worth applying to new work: the kit is strong at
*specifying* process and weak at making it *self-checking*. Prefer changes that fail
loudly (scaffolded blockers, commands that read a recorded baseline) over changes that add
more prose rules.

`FIELD_REPORT_2026-07-20.md` is the second report from the same adoption — the first real
run of `/sdlc-retro` (F1's acceptance evidence), with 12 findings and a 15-row priority
table, all 15 rows actioned by R1 (`FEATURE_PLAN_HISTORY.md` §7, shipped as v0.5.0). Its
cross-cutting theme extends the first report's: checks whose *denominator* was assumed
rather than enumerated — including inside the kit's own `/sdlc-update`.

`FIELD_REPORT_2026-07-22.md` is the third — the first full arc run on kit 0.6.0, with 3
findings and a 3-row priority table. Its theme sharpens the lineage again: a number
recorded in prose is not the number the machine enforces, and the kit's bookkeeping
updates the prose without reconciling against the enforcing artifact. `FEATURE_PLAN_HISTORY.md`
§10 records how it was triaged.

`FIELD_REPORT_2026-08-01.md` is the fourth — a different adopter's fifth phase, filed as
`sdlc-kit#1`, with 8 findings and a priority table. Its theme is the widest yet and now
carries an invariant of its own (15): **the process verifies the artifact and is silent
about the environment it will run in** — a gate green in the test environment said
nothing about a control that was live in production, and four of its eight findings are
instances of that one gap. `FEATURE_PLAN_HISTORY.md` §12 records the triage, including the three
claims that did not survive verification against the tree and the one already fixed in
0.7.0.

`FIELD_REPORT_2026-08-02.md` is the fifth — the same adopter's sixth phase (its first
BUILD arc, and the first report written against the then-current release, 0.9.0), filed
as `sdlc-kit#2`, with 10 findings and a priority table whose top row is owner-ranked:
finding 7, a simplification pass auditing every rule added since 0.5.0 against a
confirmed catch, runs **as its own batch before any R4 fix batch**. Its theme completes
the lineage: **the kit specifies what each step must produce and almost never what makes
it done** — the gate is the only step with a completion condition and the only step that
never failed. `FEATURE_PLAN_HISTORY.md` §15 records the triage: nine of ten findings stood
(three with step-number or scope corrections), and the work shipped as two batches —
SIMP, the simplification pass (v0.10.0), then R4, the ten-rule fix batch (v0.11.0,
§17).

`FIELD_REPORT_2026-08-15.md` is the sixth — not an arc retro but a whole-project review
of ai-news-dashboard (four merged phases, Copilot CLI) against 0.22.0, filed as planning
input. Its theme moves the lineage up a level: **the process supervises the work in
front of it, and no artifact carries the accumulated product contract** — Phase 01
owner-ratified dashboard behaviors are absent from the current tree with every gate,
test, and review green, and the one schema remnant was deleted by a later cleanup slice
as an unconsumed artifact. `FEATURE_PLAN.md` §56 records the triage: the P0 findings
verified with a sharpened mechanism (the behavior was never delivered — acceptance
passed anyway), one premise relocated (the visualization integration lives in a file
outside this repo, held until after the improvement batches), the rest already absorbed
or held. All six dispositions were ruled 2026-08-15; the CONTRACT design is §57.

`FIELD_REPORT_2026-08-17.md` and `FIELD_REPORT_2026-08-17b.md` are the **seventh and
eighth**, filed the same day by both adopters against 0.24.0 — the first arc retro from
the first adopter (Phase 07, BUILD, `sdlc-kit#7`, anonymized: do not de-anonymize it or
its filename) and the second adopter's Phase 05 (`sdlc-kit#8`). `FEATURE_PLAN.md` §63
records the triage: all ten findings stand, three with corrections, and two are worse
than reported — the TDD guard's path defect exists in **both** dialects (the Copilot
shell guard never attempts ROOT-relativization at all), and the contract-adjudication
gap is permanent rather than per-arc (the backfill is one-time, and the
preserved-contract check's population cannot reach a behavior that never became an
entry). Their shared theme continues the lineage and names it most sharply yet: **every
step in the kit verifies that an act occurred, and no step verifies that a count still
holds** — the backlog said 101 with a shipped entry inside it, the gate baseline said
676 against a measured 678, the bookkeeping rule said one line against a measured 58,
and the product contract said current with three ratified behaviors absent. §63.3 sorts
the ten into two classes; §63.4 reads the two arcs against the standing clocks.

`FIELD_REPORT_2026-08-21.md` is the **ninth** — the first adopter's Phase 08
(`sdlc-kit#9`, anonymized like its predecessor: do not de-anonymize it or its filename),
still against 0.24.0, filed five days after 0.26.0 shipped. Nine findings plus an
owner-posted correction that reproduces the report's own finding 1. `FEATURE_PLAN.md`
§70 records the triage, and it is the first report where **the collision with shipped
work is most of the triage**: six findings stand, and three do not survive as filed —
finding 7 was fixed in 0.24.0 itself (carried in by `/sdlc-retro`'s age rule, which
never asks whether the upstream artifact still holds the defect), finding 4's premise is
false against the text it quotes and its fix is the option §67.7 ruled against, and
finding 9's first half is **inverted**: 0.26.0's inlined `git checkout -- <path>` restore
recipe destroys uncommitted work at the step that invokes it, because `end-slice.md` §5
runs before §7 commits. Read §70.2 before acting on the report's priority table. Its
theme extends the eighth's: **the kit verifies that a step ran, never that it could have
caught anything, or that a decision it recorded reached a terminal state** — a fire-proof
stood in for a catch-proof, a reconcile bullet visited the documents it names and left
the number wrong in two others, and an absorbed finding counted as a closed one.

`FIELD_REPORT_2026-09-01.md` is the **tenth** — the first adopter's Phase 09
(`sdlc-kit#10`), and the first written against the **then-current** release, 0.30.0.
Generalized in this repo the way the seventh and ninth are (the issue body itself is
un-anonymized; do not de-anonymize the file or its filename). Six findings, and it is the
first report in the lineage that **collides with nothing already shipped** — no premise
false, no fix already ruled against, nothing closed by a later release. `FEATURE_PLAN.md`
§76 records the triage: all six stand, three need their fix re-aimed (§76.2 — finding 3's
cited trigger and named file are both wrong, and finding 6's damage claim is defused by
the template it quotes), and §76.3 adds a **seventh finding the report did not make** —
the same command-restates-half-the-contract defect found in `change-simplify`, where it
lands on a final, no-extension clock. Its theme completes the lineage's current arc: **a
rule that lives in only one artifact erodes silently, and the kit's own controls are now
the main source of that erosion.** §76.5 reads the arc against the five standing clocks —
three of which this arc is the first ever able to move.

`FIELD_REPORT_2026-10-19.md` is the **eleventh** — the first from the third adopter
(`sdlc-kit#17`, their Phase 01, TypeScript on Claude Code, against 0.33.0), generalized
like the first adopter's reports (do not de-anonymize it or its filename). It cites six
issues filed mid-arc by the first and third adopters (#11–#16), which stay issues only;
`FEATURE_PLAN.md` §84 triages all seven together. Read §84.2 before acting on the
report's priority table: two fixes would break something as filed — #13's launcher
prefix denies every Copilot edit (PowerShell expands `${CLAUDE_PROJECT_DIR:-.}` to
empty), and classifying test runs on the leading executable breaks every wrapper — and
§84.4 adds five defects nobody filed, among them the guard's false GREEN, §83.4's
copy of a plugin's broken commit detector, and a guard that charges config files and
tool scratch as production source. Its theme: **the controls observe proxies
instead of the facts they guard** — a test run read from the command's spelling, a
failure from any non-zero exit, "nothing was written" from the absence of an Edit call.

`FIELD_REPORT_2026-11-12.md` and `FIELD_REPORT_2026-11-19.md` are the **twelfth and
thirteenth** — the first adopter's Phase 27 and Phase 30 retros (`sdlc-kit#19`, `#20`),
both on 0.40.1 and generalized like their predecessors (do not de-anonymize them or their
filenames). `FEATURE_PLAN.md` §93 triages them with #18, a single finding from the same
adopter's Phase 18 close that stays an issue only. Read §93.1–§93.2 before acting on
either priority table: the twelfth's "no lens fires" is half false (a doubles question
exists; its wording is the gap — it was asked of both doubles that hid the field defects,
and both passed), the 0.36.0 shell-write detector saw one of seven writes because it
skips a file later touched through the editor, and the thirteenth's summary-line fix
collides with a measured recipe rule. §93.4 adds a defect nobody filed: `/end-phase`'s
old-value search runs before the write that makes a value old. Their themes: **rules the
agent must remember fail, checks that run do not**, and **the defects that mattered
lived outside any single diff** — in a procedure, in a clause no slice owned, in a ruling
made mid-arc. §94 is the clock reading over the same adopter's Phases 13–32.

`FIELD_REPORT_2026-11-29.md`, `FIELD_REPORT_2026-11-30.md` and
`FIELD_REPORT_2026-12-02.md` are the **fourteenth, fifteenth and sixteenth** — the
first from the **fourth adopter** (a Python CLI on Claude Code under Windows, New
Project mode, adopted on 0.43.1): its Phase 01, 03 and 04 retros (`sdlc-kit#23`, `#26`,
`#25` — the Phase 03 retro was filed after Phase 04's), generalized like their
predecessors (do not de-anonymize them or their filenames). `FEATURE_PLAN.md` §103
triages them with #24, the Phase 02 findings, which stay an issue only; the batch
shipped as 0.44.0 (§105). Read §103.1–§103.2 and §103.7–§103.9 before acting on any
of the three priority tables: the half-way lint remedy the reports escalate had shipped
in 0.35.0 (what stood was that the offer left no record), narrowing pytest's RED
pattern refuses every new module's first red (ruled instead: a strict pattern offered
at setup and update, and a count of collection-error reds at slice close — the
adopter's log showed one red-to-green episode in ten never saw an assertion fail), and
re-opening halt 4 collides with "five halts and no sixth" (the re-verdict or waiver is
taken inside the merge halt). The decision clause no slice owned (the fourteenth's
finding 1) is the held plan-time clause enumeration on a second adopter. Their themes
are one observation at three distances: **obligations written in one place and needed
in another**, **checks anchored to the moment a thing is written, not to the moment it
stops being true**, and **records produced without a reader** — and §103 adds that a
logging-mode guard violation is not only unread at close but unspoken when it happens.

## Writing conventions for these files

Command files are prompts, not documentation. The established shape is: a title, a
one-paragraph statement of what the command does plus its process reference, a **prime
directive** line where one applies (`sdlc-setup`: never assume, never overwrite;
`plan-phase`: never fill a gap with an assumption), a *How to use* section with the
invocation and optional arguments, then *Workflow* as numbered steps. Owner halt points
are called out inline and explicitly (*halt 2*, "— HALT", "the ONE owner halt"). Prose is
hard-wrapped near 90 characters.
