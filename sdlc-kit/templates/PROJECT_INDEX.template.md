# {{PROJECT_NAME}} — Project Index

Single source of truth for phase/slice status and what to do next. Updated at every
`/end-slice` and `/end-phase` — never left for "later". The deferred backlog is
`spec/BACKLOG.md`; its rules are in its header, and this file carries no count of it.

**Agent CLI:** {{TARGET_CLI}} — which install mapping this project holds;
`/sdlc-update` reads it to know which directories are kit-owned here. Changing CLI
means re-running `/sdlc-setup`, not editing this line.
<!-- SETUP: resolve to `Claude Code`, `Copilot CLI`, or `both`. -->

Sections are marked **bounded** or **growing**. A bounded section holds one current
statement and a close **replaces** it; a growing one gains entries, and closed ones
retire to `spec/PROJECT_INDEX_HISTORY.md` at the phase close. A number this project
enforces has **one home** and every other mention links to it. The rules are in
`spec/SDLC.md`, *Bookkeeping rules*. Every slice reads the bounded sections — *Phase*,
*START HERE* and the two gotcha sections — and the growing ones by search; the
close-outs' `docs-check` reports the file's size in bytes.

## Phase — *bounded*

**{{INITIAL_PHASE_STATUS}}**
<!-- SETUP: New Project mode: "PRE-PHASE-1. Project scaffolded <date> via /sdlc-setup.
     No feature phases yet — run /plan-phase to define Phase 1.
     Coverage floor: recorded in spec/SDLC.md."
     Existing Project mode: either
     "STABILIZATION. SDLC adopted <date> via /sdlc-setup on an existing codebase.
      Gate baseline: recorded in spec/SDLC.md (its single home — do not restate the
      counts here, they would go stale silently when the baseline moves).
      Coverage floor: recorded in spec/SDLC.md."
     or "BUILD — Phase NN <title> (spec/PHASE_NN_*.md)" if adopting mid-feature,
      followed by the same two pointer lines:
      "Gate baseline: recorded in spec/SDLC.md.
      Coverage floor: recorded in spec/SDLC.md."
     In every mode the coverage-floor line is a POINTER, like the baseline's: the floor's
     one home is spec/SDLC.md *Records*, and /end-phase asserts that value against the
     enforced threshold (the CI workflow file, or the build file's check rule where the
     workflow only invokes the check). A figure written here is a third copy, and the
     reconcile's search for the old value will report it. -->

## START HERE — Next work — *bounded*

One short block a fresh session can act on: what is in flight (branch names,
uncommitted state), the next slice, and any decision that is the owner's. An
OWNER-DECIDED item is recorded here with its date.

{{START_HERE}}

## Phase History — *growing*

One row per phase: the phase, its title, the PR, the merge date, and in Notes the
deploy outcome in its recorded form (`spec/SDLC.md`, *Phase end*), anything the deploy
turned on, and at most one further clause. What the arc decided and measured is the
phase spec's.

| Phase | Title | PR | Merged | Notes |
|---|---|---|---|---|
{{PHASE_HISTORY_ROWS}}
<!-- SETUP: Existing Project mode: seed an adoption marker —
       | — | **SDLC adopted** | pre-SDLC | <date> | via /sdlc-setup |
     — plus a few back-filled pre-SDLC rows from git history, recorded so the arc of
     the project is visible, not because they followed this process ("pre-SDLC" is a
     fine PR value). New Project mode: leave empty. -->

## Kit friction log — *growing*

Process friction, not code findings: a step that cost more than it returned, a rule
worked around, tooling noise, a moment the process was silent. One line each, in
exactly this shape, written `open` by `/end-slice` and flipped in place when a retro
absorbs it:

```
- <YYYY-MM-DD> — <the friction, one sentence> — open
- <YYYY-MM-DD> — <the friction, one sentence> (×3, last S7) — open
- <YYYY-MM-DD> — <the friction, one sentence> — routed to backlog #<N> (<YYYY-MM-DD>)
- <YYYY-MM-DD> — <the friction, one sentence> — absorbed by retro <YYYY-MM-DD> — <implemented in <commit> | ruled unpreventable | RULING OPEN>
```

A friction that recurs raises its line's count and adds no prose. `routed to backlog`
is closed: the project fixed it on its own side, and the entry named carries the fix.
Of a retro's dispositions, only the first two close an entry. `RULING OPEN` stays live and never
retires, however old; `/sdlc-update` flips one to `implemented in kit vX.Y.Z` when the
owner confirms the applied release fixed it. An entry with no status word is one
`/sdlc-retro`'s sweep has to guess about.

- (none yet)

## Environment gotchas — *bounded*

Machine, OS and tooling facts that bite a fresh session or a new contributor,
including the toolchain paths the owner's shell resolves. One line each; delete when
fixed. The third consecutive slice to record the same one escalates it
(`spec/SDLC.md`, *Bookkeeping rules*).

- (none)

## Notes & gotchas — *bounded*

Durable, non-obvious facts a fresh session needs and cannot derive from code. One to
three lines each; environment facts go in the section above.

{{NOTES}}
<!-- SETUP: New Project mode starts this as "- (none)". -->
