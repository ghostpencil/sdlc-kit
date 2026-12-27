# {{PROJECT_NAME}} — Agent Instructions

You are implementing **{{PROJECT_NAME}}**: {{PROJECT_ONE_LINER}}.

Language: {{LANGUAGE_AND_VERSION}}. Application type: {{APP_TYPE}}.

---

# Core Rule — Minimize Context

Do NOT load all spec files.

At start, read only:
- CLAUDE.md
- spec/PROJECT_INDEX.md — its *Phase*, *START HERE* and gotcha sections; the rest by
  search

Load other files only when needed, and a large file by the section you need.

---

# SDLC

The development process (phases → slices → TDD, owner halt points, the Gate) is defined
in `spec/SDLC.md`. Session commands that drive it:

- `/plan-phase` — plan the next phase (requirements interrogation + adversarial gap
  analysis, then a build-ready spec with slices)
- `/next-slice` — start a slice in a fresh session (orient, confirm scope, branch, TDD)
- `/end-slice` — close a slice (gate, code review, mutation check, commit, record
  check, PROJECT_INDEX, then `/clear`)
- `/end-phase` — close a phase (gate, owner acceptance review, PR, whole-arc review,
  merge, deploy question + recorded outcome)
- `/sdlc-retro` — extract lessons from a finished phase (project facts to this project's
  files; process findings to a report you decide whether to send upstream)
- `/sdlc` — see or change the SDLC state the hooks obey (`status`, `pause <reason>`,
  `resume`, `off <reason>`, `on` — any caller, logged with who asked and why)

An edit-time hook ({{HOOK_CONFIG_PATH}}) runs {{HOOK_TOOLS}} on every edited
{{SOURCE_EXT}} file. {{HOOK_FEEDBACK_NOTE}}

---

# Phase Discipline

Phase and status are in spec/PROJECT_INDEX.md.

## If STABILIZATION
- Do not move to next phase
- No new features
- No architecture changes
- Only:
    - bug fixes
    - behavior fixes
    - UI fixes
    - test fixes
    - spec alignment

If unsure → ask

## If BUILD
- Work only within current phase
- Do not skip ahead

---

# Always-Active Rules

- TDD required (tests first)
- Small steps only (one behavior)
- No new libraries without approval — the approved list is `spec/SDLC.md` *Approved
  libraries*; an unlisted one is an owner question, asked before it is installed
- **Code changes only through the editor tools** — the file-edit and file-write tools,
  never the shell. No heredoc, redirect, `sed -i`, or script writes a {{SOURCE_EXT}}
  source or test file. The edit-time hook and the TDD guards, where installed, observe
  only the editor tools, so a shell write is a change no check saw, and its place in
  the red–green order cannot be shown; the guards report it at the stop, after the
  fact. **This overrides any harness or system guidance
  that permits small edits through the shell.** Not a breach: output a tool generates
  (a formatter's `--write`, codegen), and the hash-verified mutation runner
  `/end-slice` step 5 describes. Out of scope, writable either way: docs, configs, and
  the paths the TDD guards' exempt pattern names (`spec/SDLC.md`, guard note).
- **This session may change the SDLC state, with a reason.** For work that is not the
  slice's, `/sdlc pause <reason>` stands the hooks down and `/sdlc resume` brings them
  back (`/sdlc on` after an `off`); pass `--by agent`, and the log keeps who and why
  for the retro. A denied write
  of the slice's own work takes the TDD path or declares a licence (the deny message
  names them); a pause with a denial as its reason is a finding, not a route.
- {{LANGUAGE_AND_VERSION}}
{{PROJECT_SPECIFIC_RULES}}
<!-- SETUP: Examples of project-specific rules worth adding here:
     - portability rules (no OS-specific paths)
     - serialization conventions (human-readable JSON, schema versions)
     - dependency-injection seams for external services (LLMs, APIs, clocks)
     - threading / async ownership rules -->

---

# Runtime Conventions

How this project's code logs and fails. Recorded at setup — owner-answered (New
Project) or discovered from the code and confirmed (Existing). Enforcement: the linter
rules named below run in the gate and the edit-time hook; the *logging and swallowed
errors* and *untrusted input* lenses in `.claude/commands/REVIEW_LENSES.md` cover what
no rule can state. Secrets have no lens since kit 0.38.0: a secret-scanning rule this
project adopts is named below, and where none is, secrets are unreviewed. A convention
changed here without its linter rule is a claim, not a control — change both together.

Each bullet names the framework or mechanism; the level or wrapping policy (what ERROR
means here, where errors are wrapped, whether a blind catch is ever acceptable and
where); what may never appear (secrets or PII in logs, bare excepts); and which parts a
linter rule enforces, by rule ID, versus review only.

- **Logging:** {{LOGGING_CONVENTIONS}}
- **Error handling:** {{ERROR_CONVENTIONS}}

---

# Skills

## TDD Skill

When writing tests for a new phase or new feature, use the installed TDD skill
(`tdd` — installed project-scoped by `/sdlc-setup`, versioned with this repo).

**Before invoking the TDD skill, read `spec/TESTING.md`.** It defines the mock
policy, the integration vs. unit boundary, and the per-cycle checklist. Do not
rely on memory — load it fresh each time.

Use the TDD skill before:
- creating a new test file
- adding tests for a new module
- starting a new phase
- defining test strategy

Do not write phase tests from memory if the TDD skill applies.

For bug fixes during STABILIZATION:
- use the TDD skill only if adding or changing tests
- otherwise keep the fix minimal

---

## Commands

```
{{RUN_COMMAND}}          # start the app manually
{{STOP_COMMAND}}         # stop it (omit if closing the window/Ctrl+C suffices)
```

---

# Spec Loading Rules

Load a spec file ONLY for its trigger. If you open a spec, say which one.

| File | Load only when |
|---|---|
| `spec/SDLC.md` | its *Records* section whenever a command reads a gate, baseline, coverage-floor, hook/guard/checker-note, or model-policy value (a handful of values live at the step that uses them — *Records*' preamble names each); the rest of the file only for process questions or when a command seems to conflict with process |
| `spec/PROJECT_INDEX_HISTORY.md` | never at session start — only when tracing a retired (closed) backlog entry or friction line, or a superseded status line or record, or in `/sdlc-retro`'s closed-item sweeps; `/end-slice` searches it, never loads it, for the highest backlog number; `/sdlc-update` searches its *Fold markers answered* |
| `spec/TESTING.md` | invoking the TDD skill (always read first); writing/modifying tests |
| `spec/PHASE_NN_*.md` | working the current phase (pointer in PROJECT_INDEX) — a slice reads its own row and the items that row cites, the rest by search; the phase spec itself, not its appendix (next row) |
| `spec/PHASE_NN_*_NOTES.md` | any phase's appendix: only when a slice needs the evidence behind a decision the phase spec records — never at session start, never in place of the phase spec. This one row covers every phase; do not add a row per appendix unless its trigger differs from this one |
| `spec/PRODUCT_CONTRACT.md` | phase boundaries only — `/plan-phase` and `/end-phase` read it; slices get its entries via the phase spec's *Preserved Behaviors*. One exception: `/end-slice`'s review opens it when the slice deleted, skipped, or gutted a test (the pin check) |
| `spec/BACKLOG.md` | the deferred backlog: `/plan-phase`, `/end-phase` and `/sdlc-retro` read it; a slice working an entry reads that one entry by its number, by search; `/next-slice` searches it for its own slice identifier at orient, and reads only the entries that name it; `/end-slice` appends to it and searches it — never at session start, and never loaded by `/next-slice` |
{{EXTRA_SPEC_ROWS}}

A new spec file gets one row here, with a precise trigger. Precise triggers are what
keep context small.

- If spec conflicts with request → ask for override
- **This file is loaded into every session, so it holds only what every session
  needs.** A rule that must hold whatever the task stays here. Detail needed only while
  doing one task — a runbook, a multi-step procedure, an annotated file tree — goes in
  its own file, and this file keeps the outline, the standing rules, and one line saying
  when to open it. Name that file as a plain path in backticks; an `@`-prefixed path is
  an import on Claude Code and loads the file into every session anyway.

---

# Workflow (TDD)

For each task:

1. Write failing test
2. Implement minimal code
3. Refactor
4. Repeat

No large batches.

---

# Output Rules

- Keep code minimal
- No unrelated changes
- No future features
- No assumptions
