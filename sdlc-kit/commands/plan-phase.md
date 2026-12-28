# Plan Phase

Turn a phase idea into a build-ready `spec/PHASE_NN_*.md` by **interrogating the owner**
and **adversarially attacking the requirements** until no material gaps remain. The spec
is written last, not first. Process reference: `spec/SDLC.md` — **read by section,
never whole**: find the heading a step names (`grep -n '^##' spec/SDLC.md`) and read
that range.

Prime directive: **never fill a gap with an assumption.** Every gap, ambiguity, or
contradiction becomes a question to the owner. If the owner answers "you decide," record
your choice as a numbered decision marked *(proposed)* and get it approved with the final
spec — silence is never approval.

## How to use

`/plan-phase` — at a phase boundary, or when `/next-slice` finds nothing to slice.
Optional argument to skip candidate selection: `/plan-phase 12` or
`/plan-phase user accounts`.

This command is analysis-heavy: state the tier the model policy records for planning
(`spec/SDLC.md`, *Model policy*; `/model` to switch) before the interview starts.

## Workflow

### 1. Orient

Record that planning has begun: `python .github/hooks/sdlc-state.py set phase --by
plan-phase` (state `phase`, `stage: planning`; `spec/SDLC.md` *Shape*). A project
without that helper skips this and says so. If the state reads `paused`, say so in one
line; this write replaces it.

Read `spec/PROJECT_INDEX.md` and `spec/BACKLOG.md` — the deferred backlog, read whole
here because candidate selection weighs every open entry. Then, only
as needed: any roadmap file, any design doc named for the candidate, and the project's
scope/feature spec if one exists. Context-minimization rule applies.

### 2. Candidate selection — owner halt 1

Present the candidate phases (roadmap order, deferred backlog pressure, anything the
owner raised) with a recommendation and a one-line value statement each — plain-English
bullets per the hand-back standard (`spec/SDLC.md`, *Owner halt points*).
AskUserQuestion (on Claude Code; plain chat where the CLI lacks it).
Record the choice as OWNER-DECIDED with the date.

### 3. Requirements interview — grill in rounds

Interview the owner with AskUserQuestion in batches (≤4 questions per round). Prefer
concrete options with trade-offs over open-ended questions; use previews (mock output,
ASCII UI sketches, sample API payloads) when the difference is visual. Keep going until
a full round surfaces nothing new. Cover, minimum:

- **User-visible value** — what does the user actually see or do differently?
  Ask for a worked example: "walk me through one concrete use of this."
- **Scope edges** — for each borderline capability: in or out? Everything cut goes to
  Non-Goals by name, so it can't creep back silently.
- **Behavior specifics** — for each behavior: trigger, inputs, rule, output, and what
  the user sees. Vague verbs ("handles", "manages", "supports") are not answers — push
  for the rule.
- **Trust boundaries** — for anything an external or non-deterministic system touches
  (LLM, third-party API, user-supplied data): may it mutate authoritative state
  directly, propose-and-validate, or read-only? "The <external system> decides X" is a
  red flag to resolve, not record.
- **Failure & emptiness** — what happens when the dependency call fails, the list is
  empty, the target is missing, the action repeats, existing data predates the feature?
- **Tuning** — which numbers are adjustable parameters (name where they live) vs
  structural rules? For every number that ends up in a decision, ask where it came
  from: a run, a count, or a query (**measured** — record which) or a guess, an
  analogy, or a round figure that felt right (**estimated**). Ask for the measurement
  when it is cheap to take now; a cap, a limit, a batch size, or a budget approved
  without one is approved against nothing.

### 4. Adversarial gap analysis — attack the requirements

After the interview, actively try to break the requirements. The sweeps are this
command's heaviest context load, and they are read-only — run each applicable sweep as
its own **parallel read-only subagent** (give it the phase idea, the interview's
answers, and the relevant spec pointers) — the CLI's own read-only agent type where it
has one, otherwise the `explore` profile `/sdlc-setup` installed. Where the CLI cannot
fan out, run the sweeps one after another; dropping a sweep for time is a gap in the
analysis, not a saving, and is reported as one.
Sweep agents analyze, so they inherit the session model. Findings come
back to **this** session: each becomes a new interview question (back to
step 3) or a recorded decision, and every question goes to the owner from here — no
subagent ever interacts with the owner.

- **Walkthrough** — write a short end-to-end usage script exercising the feature.
  Every moment the script forces you to invent something unspecified is a gap.
- **Trust-boundary sweep** — scan for any behavior where an external system, model, or
  untrusted input mutates authoritative state. The application disposes; violations get
  redesigned as proposal + validator or an application-owned rule.
- **Preserved-contract sweep** — read `spec/PRODUCT_CONTRACT.md` whole (it is bounded
  by design; if it is absent, the project predates it — say so, and the phase-close
  reconcile owns the backfill offer). List the entries on surfaces this phase
  touches and carry them into the spec's *Preserved Behaviors* section verbatim,
  pins included, **each cited by its `(P<NN> D<M>)` tag, never by a line number**,
  which shifts; slices then inherit them from the phase spec, which is what keeps
  the contract out of the per-slice read. **An entry the phase would remove or alter
  is an owner question** — at this halt or halt 3, never a decision the plan makes:
  a rewrite that drops a ratified behavior is indistinguishable from an
  implementation simplification unless someone is made to say which it is. When a
  touched surface
  **consumes** data the contract's *Trust boundaries* section classifies untrusted,
  re-read those invariants and carry the applicable ones the same way — the
  producer's boundary rules were ratified in a phase spec no later phase reads, and
  a consumer-side rewrite can expose stored hostile data without touching any
  ingestion point.
- **Consequence sweep** — scan the behaviors for changes to authentication or
  authorization, money or financial calculation, destructive or irreversible data
  operations (migration, deletion, retention), credential handling, or regulated data.
  Each hit names its extra verification in the spec — in the slice's exit criteria or
  the acceptance-review checklist — and appears in Risks & Deferred. A hit absorbed
  silently is the finding; consequence and size are different axes, and smallness is
  no exemption. Three questions every hit must answer:
  - **Is it actually inert?** Any claim that a consequence is neutralized by
    configuration — a flag, an environment variable, "ships dormant", "off in prod",
    "merging changes nothing" — must name the variable **and quote its value from the
    artifact that configures production**: the deployment manifest, the platform's
    environment settings, the compose or workflow file. Never from the test
    environment, which is usually configured to make exactly this claim true, and
    never from the code that reads the variable. A dormancy claim that cannot be
    quoted from a production artifact is an open question, not a decision.
  - **What is the independent off switch?** Each hit names the lever that disables it
    alone. A control whose only lever also disables something unrelated — the identity
    layer, the whole feature set, the service — has no rollback, and that is a finding
    now rather than during the incident it causes.
  - **What does its verification write, and where?** The sweep scans behaviors; this
    question scans the checks. For every verification a hit names, and every
    acceptance-checklist step that runs a command, say what it writes when run against
    real data, and where — and whether "point it at a copy" redirects **every** store
    the command touches, not only the one the instruction names — a second store
    outside the copied directory is written for real.

  One more question, asked of the phase rather than of a hit: **does this phase put
  production code under a path the TDD guards exempt or the process scope excludes?**
  Read the guard note's exempt pattern and *Scope* (`spec/SDLC.md` *Records*) against
  where the slices will write. A directory exempted when it held one-off scripts stops
  deserving it the day a module lands there, and nothing else re-reads the pattern. A
  yes is a numbered decision: narrow the pattern, or move the code.
- **Cross-system sweep** — list every existing subsystem the feature reads or writes.
  Each touched system needs a stated interaction rule (or an explicit "unaffected").
- **Persistence & compatibility sweep** — new/changed models → migration plan, seed/
  fixture data, and the live-data question: what happens to existing saves/databases/
  configs created before this feature? Preserve-and-extend; never break existing data.
- **Testability sweep** — every behavior must be pinnable by a deterministic test, or
  explicitly assigned to the acceptance-review checklist. **An assignment to the
  checklist is not terminal: it names the path a real caller reaches the behavior by,
  or it is flagged test-only here and now.** Write the path down — the input that
  triggers it, the surface it appears on, what the owner will do at halt 4 to make it
  happen. If no real caller can reach it in this phase — there is no seam to inject
  the malformed input, the failure needs a service nobody can break on demand — say so
  in the spec **at plan time**, with what would create the seam, so the halt inherits
  a known limit instead of discovering one. "Feels right" is not an exit criterion.
  Each slice's exit criteria name **what observes them and when** — a local command,
  the gate, CI on the main branch, or the owner. A criterion naming an observer that
  does not run at that point is a planning defect, not a slice problem: "raise the
  coverage floor from CI's printed number" is unsatisfiable on an arc branch whenever
  CI runs only on the main branch, and everywhere on a stack whose check prints no
  figure. Separately: if **every**
  slice comes out behavior-neutral by construction (nothing runs until an activation
  moment), flag it in the spec now — `/end-phase` will owe a local real-data pass of
  the composed system before the PR, and an acceptance checklist written entirely for
  the activation moment is the tell.
- **Contradiction sweep** — check the answers against each other, against product
  direction, and against locked decisions in prior specs. Surface conflicts; never
  quietly pick a side.
- **Minimal-version attack** — what is the smallest version that still delivers the
  value? Anything above that line must be justified or moved to a later phase.

Verify feasibility claims against the codebase (does the seam we're assuming exist?)
before locking decisions that depend on them — quote what is actually there, with its
path, rather than judging from memory of the code. **The same holds for what a decision
assumes outside the codebase.** A claim about an external tool — a CLI's flag, what a
command prints, what a service returns — is checked by running a probe now and quoting
the tool's own output, with its version; a decision that rests on a measured figure
quotes the raw capture the figure was read from, not the summary of it. A claim nobody
could probe is tagged **estimated**, which step 6 puts in front of the owner.

### 5. Draft the spec

Only when Open Questions is empty (or contains only *(proposed)* decisions awaiting the
step-6 approval), write `spec/PHASE_NN_<SLUG>.md`:

```
# Phase NN — Title
## Goal                 (user-visible value, 2–3 sentences)
## Owner Decisions      (D1… numbered, dated; (proposed) items flagged; any decision
                         carrying a number tagged measured — with the run, count, or
                         query behind it — or estimated; every library the phase will
                         add not yet in spec/SDLC.md *Approved libraries* is one,
                         named, and on approval joins that list)
## Behaviors            (B1… — trigger, rule, output, what the user sees)
## Non-Goals            (everything cut, by name)
## Trust Boundaries     (what external systems may propose/read; what only the app does
                         — omit if no external systems are touched)
## Preserved Behaviors  (product-contract entries on surfaces this phase touches,
                         carried verbatim with their pins — the preserved-contract
                         sweep fills it; omit if none)
## Data & Migration     (models, migration id, seed/fixtures, existing-data impact)
## User-Visible Surface (screens/endpoints/CLI touched + acceptance-review checklist
                         for /end-phase)
## Slices               (S1… in dependency order — scope, exit criteria, test approach;
                         `none` only for a slice touching no production source —
                         comments and layout excepted — and no test file: the
                         docs-only slice, `spec/SDLC.md` slice loop; each row
                         cites the D and B ids it builds, by part where split;
                         last line: Not built by a slice: <ids (reason)>)
## Risks & Deferred     (known risks, explicitly deferred items)
```

Slices must each be one-session-sized, with exit criteria a named observer can verify
at the point they are claimed — a test, the gate, CI on the main branch, or the
acceptance checklist (step 4's testability sweep is the check on the observer, not on the
size).

**Every decision and behavior is named in *Slices*.** Each item opens with its bold id
(`**D7**`, `**B3**`), and each is cited on the slice row that builds it, or listed on one
line at the end of *Slices* — `Not built by a slice: D1, D2 (scope); D28 (process)` —
with its reason (`scope`, `process`, `acceptance only`, `deferred`, `internal`). A
behavior is cited **by its own id**: citing the decisions under it does not count,
because a slice's review reads only what its row cites. **An item whose observable
clauses land on different slices is cited by part**: `D15 (parse)` on the schema slice,
`D15 (shown)` on the slice that displays it — a decision reading "stored and **shown**",
cited whole on the schema slice, leaves "shown" built by no one. The part is what that
slice's review quotes against the build. Step 6 checks the citations; the split into
parts is yours, and the owner sees it at approval.

**Each slice carries a size line, and step 6 shows them side by side**:
`size: <N> behaviors, <N> decisions, ~<N> TDD cycles`. Nothing else measures a slice
before it starts. **Size costs in both directions.** A large row risks a session that
outgrows its context before close-out. A small row still pays one whole orient and one
whole close-out, which cost about the same whatever the slice builds — so two adjacent
small rows with no owner halt between them, neither waiting on the other's review, are
drafted as one row, or kept apart for a reason you can state. A merged row must still be
one-session-sized against what this project's earlier slices took: read the `actual:`
lines under the slice rows of the last two phases' specs, where they carry them, before
writing a size line. The line sets no
bound and forces neither a split nor a merge — a number that fits one project is wrong
for the next — it makes the outlier and the merge candidate visible to the owner at
approval, where either costs a line in the spec. `/next-slice` step 2 is the second
chance for the split.

**Write the spec so a slice can read its own part.** `/next-slice` reads the *Goal*,
the slice's row, the items that row cites, *Non-Goals* and *Preserved Behaviors* — not
the file — so each decision and behavior stands on its own under its bold id: what a
slice needs to build it is in the item, never only in a neighbour or in prose between
items. Decisions, behaviors, slices, and checklists are the spec; interview
transcripts, survey output, and other bulk research go to an appendix file the spec
links (`spec/PHASE_NN_<SLUG>_NOTES.md`), loaded only when a slice needs it.
`CLAUDE.md`'s spec-loading table carries one row for every such appendix
(`spec/PHASE_NN_*_NOTES.md`): check the row is there, add it once if this project's
table lacks it, and add a row of this appendix's own only when its trigger differs
from that one.

### 6. Approval — owner halt

**First, run the close-out checker's `plan-check` mode on the spec** — in the agent's
shell tool, using the invocation recorded in `spec/SDLC.md` (*Records*) with
`plan-check spec/PHASE_NN_<SLUG>.md` where that line says `check`. `UNCITED` names each
decision or behavior no slice row cites and the *Not built by a slice* line does not
list: cite it, split it, or list it with its reason, then run it again. Its exit is 1,
and no spec goes to approval on it. `CANNOT CHECK` is a defect in the spec's shape (no
*Slices* section, no bold ids) or in the invocation; fix it, never skip it. Quote the
`OK` line in the hand-back, and the `parts` line where it prints one: for an item cited
by part, its bold sub-labels beside the parts that cite it — a count for the owner,
never a verdict. The check reads items, not clauses.

Present the spec per the hand-back standard (`spec/SDLC.md`, *Owner halt points*):
open with a plain-English executive summary in bullets — what the phase delivers, the
slice count, the top 3 risks — then everything the owner is being asked to ratify,
**numbered and explicitly marked** (`Decision 1: …`): each *(proposed)* decision, and
each number tagged **estimated** (the owner is ratifying those against no measurement,
and `/next-slice` re-derives each one before the slice that implements it), and each
item cited **by part**, with its parts and the slices that carry them (`D15: parse → S2,
shown → S6`) — the split is a judgment the check cannot make, so the owner reads it.
Show the slices' size lines side by side, naming any row that stands well clear of the
rest and any adjacent small rows you kept apart, with the reason. The full
decision list and slice breakdown follow as detail — the owner approves from the
summary; the spec file is where the detail lives. On approval: create
`feat/phase-NN-<slug>` off the up-to-date main branch, then
`python .github/hooks/sdlc-state.py set phase --phase NN --by plan-phase`,
flip `spec/PROJECT_INDEX.md` to BUILD with the spec pointer and OWNER-DECIDED note,
add each library the spec ratified to `spec/SDLC.md` *Approved libraries*, commit the
spec + index + that list (docs commit), and hand off: **`/clear`, then `/next-slice`.**

## Notes

- Rounds of ≤4 questions beat one giant questionnaire — later questions should depend
  on earlier answers.
- If interrogation stalls ("I don't know yet"), park the behavior in Risks & Deferred
  and shrink the phase rather than spec on guesses.
- A phase plan that survives step 4 unchanged is a smell — attack harder.
