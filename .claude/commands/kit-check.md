# Kit Check

Verify this repository against the invariant ledger in `KIT_INVARIANTS.md`. This is an
agent **reading pass**, not a grep suite: most invariants are semantic — a false project
fact in command prose, a placeholder asked for in different words than its name, a
pointer to a section that exists in the kit repo but not in an adopted project — and
pattern matching has been tried against them and failed (the literal placeholder
name-match produced 24 false positives out of 32). The greppable minority run as
commands inside the pass. This command is kit-development tooling; `/sdlc-setup` never
installs it.

Prime directive: **an all-clear from a check that cannot fail proves nothing.** For
every invariant, report not just the verdict but what a violation would have looked
like — each ledger entry's specimen is that statement. Run the full pass before cutting
any release.

## How to use

`/kit-check` — full pass. `/kit-check 5 7` — scope to specific ledger entries, e.g.
after an edit that only moved pointers. A scoped run must say what it skipped.

## Workflow

### 1. Load the ledger

Read `KIT_INVARIANTS.md` (canonical — it wins over any summary) and root `CLAUDE.md`.
The numbering below is the ledger's.

### 2. Mechanical checks first

Run these as commands; each states its negative case in the ledger.

- **9 — README tree:** `git ls-files` versus the root README's file tree. Every tracked
  file appears (directory-level entries like `tdd-references/` cover their contents);
  every tree entry exists on disk.
- **10 — manifest:** recompute SHA-256 from committed content
  (`git cat-file -p :sdlc-kit/<path>`) for every bundle file; diff against
  `MANIFEST.sha256`. Entry count must equal `git ls-files sdlc-kit | wc -l` minus one
  (the manifest itself). Report the denominator, not just "matches".
- **4 — `{{` census:** `grep -rc '{{' sdlc-kit/commands sdlc-kit/skills
  sdlc-kit/reference/REVIEW_LENSES.md` → hits in `sdlc-setup.md` only,
  and setup's close-out check names exactly `CLAUDE.md spec/ .claude/settings.json`.
  **The comment census, same invariant (0.43.0):**
  `grep -n '<!--' sdlc-kit/templates/*.md | grep -v '<!-- SETUP:'` → exactly one line,
  `README.template.md`'s. Any other hit is an untagged comment: either setup's
  instruction missing its tag, or a rule hidden where setup will not delete it and
  no reader is told to look. Then read three tagged comments at random and confirm
  none holds a rule a later reader needs — the tag is a claim, and the 0.42.1 build
  made that claim about every comment and was wrong about a dozen.
- **6 — step references:** `grep -nE 'step [0-9]' sdlc-kit/commands/*.md`, then read
  each referenced step and confirm it is the one the sentence means.
- **13 — the `tools/` proof suites are RUN, not read:** invariant 13's population names
  them, and reading one establishes only that it *states* its negative cases. Run all
  ten — `python -u tools/{gate-hook,tdd-guard,tdd-guard-claude,skill-ledger,impact,close-out,shipped-lint,rederive,sdlc-state}-check.py`,
  and `python -u tools/cosmetic-check.py --ts <dir> --ts <dir>` with one directory per
  supported `typescript` major (each holding `node_modules/typescript`; or `COSMETIC_TS`,
  separated by `os.pathsep`) — and quote each exit code beside its case and mutation
  counts. `cosmetic-check` also needs a JDK and a .NET SDK, and `shipped-lint-check`
  needs ruff; a missing toolchain or no `--ts` reports SKIPPED and exits 1 INCOMPLETE,
  which is a finding, not a pass. A suite that cannot complete is the finding whatever it
  reads like: `skill-ledger-check.py` read as a model proof through five passes while
  crashing on its first Claude case, and three cases were unexercised for six releases
  (`FEATURE_PLAN.md` §75). Two costs to plan for rather than discover: the mutation
  passes dominate — measured 2026-10-24 on 0.40.0, `tdd-guard-check` under 5 minutes
  end to end at the default `TDDGUARD_JOBS=8` (279 s; 407 s at 4, 288 s at 16 — more
  workers queue on the Windows `sh` forks inside the guard, ~0.2 s a call since the
  0.40.0 fork cut; it was ~29 minutes at 4 before that, plan §90), `impact-check`
  ~8, `close-out-check` ~8
  and `tdd-guard-claude-check` under 2 (all four stop each mutation at its first failing
  case and run 8 at a time — `tdd-guard-check` runs the segments that reach the mutated
  lines first and the whole suite only if none fails, and every line it prints carries
  the time; `IMPACT_JOBS` / `CLOSEOUT_JOBS` / `TDDGUARD_JOBS=1` runs
  serially), `cosmetic-check` ~6, `gate-hook-check` under 2 (its six suite × parser
  runs go concurrently), `rederive-check` under 1, `sdlc-state-check` under 1 — and all
  ten buffer stdout — hence `-u`. Run them one at a time: two concurrent copies of a
  suite share its output file and slow each other several-fold. A scoped
  run that skips them says so, in those words, because "13: pass" over unrun suites is
  exactly the all-clear this command's prime directive forbids.
- **Lens↔rule map denominator** (`reference/GATE_RECIPES.md`, *The lens↔rule map*,
  against `reference/REVIEW_LENSES.md`) — a command-level consistency rule with no
  ledger entry of its own: the map is new and earns one if its criterion
  (`FEATURE_PLAN.md` §74.8) reads. Three parts. Every `## Lens:` heading in
  `REVIEW_LENSES.md` has exactly one map entry and vice versa — a lens added without a
  map row is the stale-derived-statement class this pass keeps catching. Every entry
  claiming a mechanized half names a rule for **each** language carrying a gate recipe
  in this file, or says in words that the language has none; silence about a language
  is the finding, since it reads as an oversight and gets filled in with an invented
  rule ID. And no entry names a language with no gate recipe here. The map states rule
  IDs, so it is also the one place in `reference/` where drift is expected rather than
  suspected: the check is that each entry is *present and attributed*, never that a
  named ID still exists upstream — the section's own header already says the linter's
  docs win.

### 3. Reading passes

For each, read the named files in full — do not sample — and cite evidence per verdict.

- **1 — no project facts:** every declarative sentence in `commands/*.md`
  that could be false for *some* adopting project (a baseline state, a
  stack, a number, a tool) is a finding. Commands may only point at where the project
  records the fact.
- **2 — no contradiction with `SDLC.template.md`:** compare each command's process
  claims (gate, halt points, baseline handling, bookkeeping) against the template; also
  the mirror — any rule a command enforces must appear in the template.
- **3 — placeholder mapping:** enumerate every `{{PLACEHOLDER}}` in `templates/` and
  `reference/GATE_RECIPES.md`; for each, name the `sdlc-setup.md` step or interview
  round that resolves it, matching **semantically**. Unresolvable → finding; a setup
  question with no placeholder to fill is worth a note.
- **5 — pointers resolve post-setup:** enumerate file-and-section pointers in installed
  files (`commands/`, `skills/`, `reference/REVIEW_LENSES.md`); verify each
  target exists in what setup installs or instantiates, not merely in this repo.
- **7 — install mapping:** take `sdlc-setup.md`'s install list (New mode step 5) as the
  definition; verify every derived statement against it — both READMEs, root
  `CLAUDE.md`'s flow diagram, `sdlc-update.md`'s table, `reference/COPILOT.md`'s mapping
  table, and the prefix lists in **both**
  classification scripts, including their denominator checks (`.claude/agents/` stays
  enumerated there for the 0.6.0–0.9.0 transition, though the mapping is retired).
  The definition is now per-CLI: verify each derived statement against the column that
  applies to it, and treat a statement that names one CLI's path as universal as a
  finding.
- **8 — update procedure agrees:** `sdlc-update.md` beside the root README's *Updating
  an adopted project*: same classification rules, same ownership table, same traps —
  and the README carries no per-release version note of its own (their one home is the
  command's step 5, plus `reference/UPDATE_NOTES.md` for 0.14.0–0.31.3).
- **11 — provenance, two regimes, not conflated:** the six *vendored* `skills/` files
  (four directories; `tdd-references/` counts per file)
  match `reference/SKILLS.md`'s verification claims or have their divergence documented
  there; the two *kit-written* ones (`diff-review`, `change-verify`) have no upstream
  to verify against, and the check is the opposite —
  they must not be described as vendored, and `THIRD_PARTY_NOTICES.md` must say the
  notices do not cover them.
- **12 — bundle purity:** scan `git ls-files sdlc-kit` for anything an adopter should
  not receive.
- **13 — negative cases:** every check the kit specifies states how it is proven to
  fail. Take the enumeration from the ledger's own list rather than from here, and treat
  a check that appears in neither as the finding it is — the denominator is the part of
  this invariant that goes stale silently. As of 0.47.0 that list is: the isolation
  harness spec, the edit-time hook verification, the hook-environment probe and its
  dispatch check (the pinned-vs-unpinned probe pair, CLI version recorded), the
  TDD-guard proof step and its logging-to-deny ramp, the skill-ledger proof step, the
  close-out evidence checker and its setup proof step (four keys as of 0.38.0 —
  `lenses:` joined them fail-closed in 0.27.0, its negative case being the review
  verdict that previously had no durable home at all; a pre-0.38.0 `quality:` line is
  seen to be ignored, and the retired `stop-check` stub to stay silent), the checker's
  docs-budget observer (log-only; its negative case lives in the proof suite, not in
  an arming ramp), the retro's
  ledger-alive precheck and its spec-claims-against-the-tree sweep, the
  skills-listing check, the setup exit checks, the Existing-mode README run-command
  read, the slice loop's mutation check, the
  coverage-floor establishment proof, the deploy verification, the
  preserved-contract check and the product-contract reconcile, the
  unconsumed-artifact lens's deletion-path contract search, the retirement step's
  closing-marker re-read (0.27.0: it reads the friction line's disposition, so an entry
  marked `RULING OPEN` must be seen NOT to retire), the backlog uniqueness assert at
  the phase close and at every slice close (0.41.0), the phase close's second old-value
  search and the test-double fidelity lens (both 0.41.0), the close-out checker's loaded-size line and the phase close's move check (both 0.42.0; the move check restated 0.42.1; `/sdlc-update`'s 0.42.0 and 0.43.0 moves are instances of it), the
  checker's backlog line (its `MISPLACED` status 0.43.1) and setup's `SETUP:` comment check (both 0.43.0), the retro's open-ruling sweep and its age-rule upstream re-check,
  the update
  classifier, the release workflow's manifest verification, the impact adapter's
  four-state taxonomy (0.28.0; negative cases in `tools/impact-check.py`) and its
  inside-the-change-set freshness rule (0.33.0) and its coverage and
  plugin-fix modes (0.35.0; refresh-check retired in 0.41.0, plugin-fix's Copilot hook script included), the hook
  launchers' missing-script stop block, git-directory resolution through a linked
  worktree's `.git` file, and the guard's WSL mount candidate root (all 0.31.1), the
  Claude-dialect hooks' Copilot-payload stand-down (0.31.3), the docs-only slice's
  confirmation (0.32.0; its verification's docs form retired in 0.41.0) with its classifier clause,
  the cosmetic classifier (negative cases in `tools/cosmetic-check.py`), and the guard
  patterns' shell-case-pattern check (`sh -n`; P1/P2 in `tools/tdd-guard-check.py`)
  (all 0.34.0), the shipped-Python lint check (0.34.1, `tools/shipped-lint-check.py`),
  the guards' runner-report RED rule and its setup proof, the never-runs commands, the
  guard-exempt pattern, the edit-time hook's file scope, the Copilot commit detector,
  the scripted mutation runner, and
  `/sdlc-update`'s friction enumeration (all 0.35.0; its grouped-counts sum, 0.42.1), `/sdlc-update`'s hook-script
  walk-through and its helper's stops (0.35.1), the helper's amendment retirement
  (`tools/rederive-check.py`), the guards' cosmetic test edit and their
  outside-the-editor report, `/sdlc-update`'s fold markers, the Claude Code launchers'
  root anchor, and the impact adapter's phase-scope untracked line and gone files
  (all 0.36.0), the SDLC state's hook stand-down and its helper's
  transitions (0.39.0) with the reason-required `off`, the recorded caller and the
  in-flight `off`'s kept stage (0.40.0), the gate hooks' CR-ended state word (0.40.1), the retro's state-log reading (0.40.0), the guards' first-editor-write question (0.41.0), the
  impact adapter's two-commit freshness rule and the recipe's opt-in Python typecheck
  block (both 0.44.0; negative cases in `tools/impact-check.py` and
  `tools/gate-hook-check.py`), setup's strict RED-pattern proof, the slice close's
  guard-log counts, the CI read at slice close and at orient, and the phase close's
  `not exercised:` search, acceptance delta and `search again:` clause (all 0.44.0), the
  close-out checker's `plan-check` mode and the cosmetic classifier's no-API TypeScript
  (both 0.45.0), the command byte budgets, the state helper's `license` and `context`
  verbs, the Copilot guard's session key and `/end-slice`'s read of the installed guard
  for it (all 0.46.0), the state helper's `brief` and `suite` verbs, `plan-check`'s
  parts line, the gate hooks' block log and pass note, the Claude guard's background
  launch and the strict pattern's in-body-import red, the format-in-place variant's
  proof, and `/end-phase`'s run of the pins by name (all 0.47.0), the
  `tools/` proof suites, and this command.
- **14 — recorded values name their enforcement:** enumerate every step in `commands/`
  and `templates/` that records a value or state (floors, baselines, statuses, deploy
  outcomes); each names the artifact that enforces or evidences it and the step that
  reconciles the two, or is explicitly claim-only.
- **16 — a control's record says whether its trigger occurs on its own:** every control
  record `templates/SDLC.template.md` seeds — the coverage floor's row included, as a
  threshold with a prove-it-fires rule — and every `commands/sdlc-setup.md` step
  that writes one, demands the catch **by name** (what was flagged) and a **reach
  note** — whether the flagged state arises in ordinary operation or was constructed
  for the proof. Every install proof in the kit is already a catch-proof, so the
  finding is never "it only proves the control ran"; it is a record that settles reach
  by silence. A row saying only that the control executed is the violation.
- **15 — verification names its environment:** enumerate every verification verb in
  `commands/` and `templates/` (verify, confirm, check, prove, accept, ratify, and
  "green"); each names where the check runs and whether that place is what the claim is
  about — production configuration for a claim about production, the owner's shell for
  a command the owner types, the run that produced a number. An unqualified "verified"
  over a claim whose truth is environment-dependent is the finding.

### 4. Report

One table: invariant / verdict (**pass** / **finding** / **skipped**) / evidence —
a row whose first column is a name rather than a number is one of this command's
own consistency rules, carried the same way and reported the same way — where
a pass's evidence includes the violation it looked for and did not find. Findings are
fixed as ordinary edits in the session (or recorded in `IMPROVEMENT_PLAN.md` if larger);
this command itself changes nothing.
