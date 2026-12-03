# Field report (kit 0.43.1, Phase 01 of the fourth adopter): 8 findings — obligations written in one place and needed in another

**Source:** [sdlc-kit#23](https://github.com/ghostpencil/sdlc-kit/issues/23), filed
2026-11-29 — the **fourteenth** field report, and the first from the fourth adopter:
their first phase after adoption, produced by `/sdlc-retro`. Written against **0.43.1**,
which is what the arc ran on and was then the latest release. **Generalized here**, as
the earlier adopters' reports are: the findings, evidence, quoted kit text and numbers
are as measured, but the project name, its paths and module names, its commit SHAs, its
PR number, its option and command names, and its backlog and decision identifiers are
removed. The issue body itself is un-anonymized; where the two disagree the issue is
right. `#N` below always means a kit issue. The triage lives in `FEATURE_PLAN.md` §103,
together with #24, #25 and #26; the fixes shipped in **0.44.0** (§105).

**Read the triage before acting on the priority table.** Finding 6's first ask — don't
block on `F401`/`F821` partway through an edit — already shipped, in 0.35.0, as the
opt-in half-way lint variant; what stood was that the offer left no record (§103.1 G).
Finding 1 is not new: §93.7 had already given the plan-time clause enumeration its own
design section, held and unwritten, and this finding raises that section's priority
rather than adding a ruling (§103.2). Finding 5 went to the owner without a
recommendation and was ruled separately: the prohibition's sentence stays, and an
explicit owner delegation gets a recorded form (§103.9). The other five stand as filed
and shipped in 0.44.0; finding 2 shipped on its reader side, a search `/next-slice`
runs, not the writer-side forwarding.

---

**Adopter profile.** The fourth adopter: a Python 3.11 standard-library CLI — a lab
controller that drives Claude Code sessions — on Claude Code under Windows 11 with Git
Bash. Adopted 2026-11-28 in New Project mode on kit **0.43.1**: the first new-project
adoption to file a report.

**Window.** Phase 01, the first phase after adoption: an owner decision protocol. Six
slices (S1–S6), merged as one PR on 2026-11-29: 18 arc commits, 34 files,
+5,573/−45.

**Headline numbers, all measured:**
- Gate baseline 0 lint / 0 type / 0 test failures from start to finish.
- Tests went from 0 to 376.
- CI coverage 98.41%; a floor of 98 was established at the close.
- CI was green on every push.
- Backlog: 21 entries, 15 open after the close.
- `sdlc-state.log` holds 23 transitions, every one by a command, with no `pause` and no
  `off` mid-arc (the owner's clone).

The findings are numbered and ordered by the damage they caused.

## 1. A ratified decision's second clause had no slice to build it, and reached the end of the arc

**Severity: HIGH.** It was a CRITICAL spec conflict, caught at the whole-arc review.

**What happened.**
- A ratified phase decision read: "[an owner-supplied free-text field] is free text,
  stored and **shown**, never interpreted."
- The slice plan cites that decision once, on S2, the request and response schemas. S2
  can parse a response but has nothing to display it with.
- S6, which builds the command that displays the records, cites its own behaviors and
  decisions and not that one.
- No behavior carries the "shown" clause either.
- Six slice reviews passed. The `/end-phase` whole-arc review, under the *unconsumed
  artifact* lens, found that two fields of the owner-response record had no production
  reader.
- It was fixed by owner ruling at halt 3.

**Kit text implicated.** `commands/plan-phase.md`, the *Slices* paragraph after the spec
skeleton: "Behaviors map onto slices — no behavior left unassigned." This is the only
home (searched across `spec/SDLC.md` and the installed commands). The rule covers
**behaviors**, but a decision clause that never became a behavior has no owner. Each
slice's `diff-review` *Cited decisions* check opens only the decisions its own slice
cites, so no slice was ever positioned to see the orphaned clause.

**Fix.** Extend the sentence: "…no behavior left unassigned, and **every observable
clause of a ratified decision is carried by a behavior or a slice**: list any decision
whose clauses split across slices beside each slice that builds part of it." The
testability sweep in `/plan-phase` step 4 is where to check it. The owner confirmed this
direction in the interview.

## 2. A backlog entry addressed to a later slice has no reader at that slice

**Severity: MEDIUM.**

**What happened.**
- A backlog entry written by S2's `diff-review` read: "S5 should freeze it (a read-only
  mapping or a tuple of pairs) before drafts are ledgered or replayed".
- S5 ledgers and replays drafts, and the field is still a plain `dict`.
- Neither the phase spec's S5 entry nor START HERE named the entry, so the instruction
  never reached S5.
- Siblings that happened to sit on the planned path fared differently. Two were closed
  by their target slices. A third (S6 must load a file option through the project's
  strict JSON parser) was delivered by S6 but not marked done until the phase-close
  reconcile.

**Kit text implicated.**
- `commands/next-slice.md` §1 *Orient*: "**Do not load `spec/BACKLOG.md`**: a slice
  that works a backlog entry reads that one entry, found by searching the file for its
  number". A slice only knows it works an entry if something else tells it.
- The second home is `templates/CLAUDE.template.md`'s spec-loading row (quoted from the
  instantiated `CLAUDE.md`): "never at session start, and never loaded by
  `/next-slice`".
- The writer side, `commands/end-slice.md` step 9's append, lets a deferral name a
  future slice in free text with no forwarding.

**Fix (either side).**
- When `/end-slice` appends an entry that names a later slice of the current phase, it
  also writes `(backlog #N)` into that slice's entry in the phase spec. The pointer then
  travels with the spec, which `/next-slice` already reads.
- Or `/next-slice` searches the backlog for its own slice ID (a search, not a load).

## 3. A documented runtime convention could be broken and deferred by default

**Severity: MEDIUM.** Caught at halt 4.

**What happened.**
- `CLAUDE.md` *Runtime Conventions* says handlers and levels are configured only at the
  CLI entry point, and that INFO is "controller state transitions and gate requests and
  dispositions, one line each".
- S6 shipped the CLI with no handler. Its own review recorded that as a backlog entry,
  deferred because "logs are diagnostics, never evidence, and the output is accurate".
  Meanwhile S6's `lenses:` line read "logging and swallowed errors: clean".
- `/end-phase` halt 4's log-reading rule surfaced it as a finding, and it was fixed.

**Kit text implicated.** `commands/end-slice.md` step 4's buckets: "**Defer:**
style/structure improvements, latent issues with no current trigger." The one override
is narrower than the conventions: "One finding class overrides the buckets: a finding
that contradicts a **ratified spec decision**". It is mirrored in `commands/end-phase.md`
step 7: "One class is exempt from default deferral: an entry that contradicts a
**ratified spec decision**". A violation of a convention the owner recorded at setup
falls outside both, so the reviewer could legally file it as style.

**Fix.** Add documented runtime conventions to the override in both homes: "a finding
that contradicts a ratified spec decision **or a `CLAUDE.md` Runtime Convention** is
neither fixed silently nor deferred — fix it, or put it to the owner". Also, the
*logging and swallowed errors* lens should check the entry point's handler setup
against the recorded conventions, not only the handlers inside the diff.

## 4. The merge step is silent on the arc branch

**Severity: LOW.** It cost an owner decision.

**What happened.** At halt 5 the owner had to add "Merge with the delete option". The
merged branch has no further use: `/plan-phase` starts the next arc from `main`.

**Kit text implicated.** `commands/end-phase.md` step 6, which gives
`gh pr merge <PR#> --merge   # or --squash / --rebase: use the strategy the repo's`
followed by `git checkout <main> && git pull`. Nothing in it covers the branch.

**Fix.** Default to `gh pr merge <PR#> --merge --delete-branch`, then
`git fetch --prune`, and keep the branch only at the owner's word. The owner chose this
in the interview.

## 5. Owner-delegated acceptance has no recorded form

**Severity: LOW.** It matters more in a project that measures owner assistance.

**What happened.**
- At halt 4 the owner asked the agent to run checklist items 1–9. The reason given in
  the interview was time, not a judgement on the rule.
- The agent ran them, by two routes, and recorded them as "agent-run at owner's
  request".
- The kit gives no wording for this, so the provenance was invented on the spot. A later
  reader of the Phase History, or of the contract's "met" entries, cannot tell a
  delegated acceptance from one the owner performed. For this project that distinction
  is itself experimental data.

**Kit text implicated.** `commands/end-phase.md` step 3: "The owner exercises the
product themselves (run command in CLAUDE.md) — do not perform this review on the
owner's behalf." Its canonical home is `spec/SDLC.md` *Owner halt points* (halt 4),
from `templates/SDLC.template.md`.

**Fix.** Keep the rule, and name the exception: "If the owner explicitly delegates the
run, record each verdict as `met — agent-run at owner's request (<date>)`. Note that
the owner-shell environment was not exercised, and say in the hand-back which
environment the run used."

## 6. The edit-time hook blocks harmless intermediate states

**Severity: LOW.** The owner never saw it; the agent paid.

**What happened.** The Kit friction log entry from 2026-11-28 has stayed open for one
phase, recurring at S2 (~20 blocks), S5 (~18) and the Phase 01 close (~6). A multi-edit
change gets checked after every edit. Whichever order the edits go in, one state fails:
writing the use first reads `F821`, and writing the import first reads `F401`. Asked in
the interview, the owner answered "Invisible", so the whole cost fell on the agent. That
cost is real, since each block is a blocking report that buries genuine ones (for
example a real `E501` at the close).

**Re-checked against upstream:** 0.43.1 was the latest tag, and the installed body
`.github/hooks/sdlc-gate-claude.sh` came from `templates/claude-gate.template.sh` at that
release.

**Kit text implicated.** `templates/claude-gate.template.sh`, and `spec/SDLC.md`
*Records*' hook note: "Its feedback is blocking — fix it before moving on."

**Fix.** For `F401` and `F821` only, report without blocking when the same file is
edited again within the same turn, or let the Stop/close-out run be the blocking point
for those codes. Every other rule keeps blocking.

## 7. A TDD-guard violation in logging mode went unread for the whole arc

**Severity: LOW.**

**What happened.**
- `guard.log` recorded `[claude:pre-write] VIOLATION production write without observed
  red: <a production module>` three times during S3. It followed a test edit that went
  straight to GREEN.
- S3's close-out did not mention it. It was first read at the Phase 01 close.

**Kit text implicated.** `commands/end-slice.md` step 1 counts only "the `paused:
unguarded production write` lines in `.git/sdlc-tdd/guard.log` … dated since the slice's
base commit". `VIOLATION` lines, which are the whole output of logging mode, are never
read at slice close. `spec/SDLC.md` *Records* leaves it to the owner, who "arms deny
after reading a few sessions of `.git/sdlc-tdd/guard.log`", and nothing presents that
log to them.

**Fix.** Have `/end-slice` step 1 also count the `VIOLATION` lines since the slice base
and state them beside the RED evidence. Logging mode exists to produce exactly the
evidence the owner's arm-or-not decision needs.

## 8. `change-verify` names cp1252 as a hazard for the verifier, not for the product

**Severity: LOW.** It was caught by luck during the whole-arc review.

**What happened.**
- On this machine, redirected `stdout`/`stderr` are cp1252. The CLI crashed with
  `UnicodeEncodeError` (exit 1) whenever untrusted text outside cp1252 reached a piped
  stream, and the ledger itself stayed intact.
- Every verification pass ran the CLI with output going to the console or the agent's
  capture, so no step piped it.
- It was found in the arc review by probing a non-ASCII task ID, and fixed.

**Kit text implicated.** `skills/change-verify/SKILL.md` §3, the third trap: "captured
output is usually UTF-8 and a Windows console is usually cp1252, so echoing the evidence
raises an encoding error on a run that actually passed." It treats the encoding gap as
something that can break the verifier's evidence, not as a path the product takes.

**Fix.** Add one sentence after that trap: "The same gap is a product path. On Windows,
run one CLI check with its output redirected to a file and with non-ASCII input, because
that is how a script or a pipe will call it."

## What worked well

The owner chose all four of these as worth protecting from a future simplification.
Each catch is listed with its disposition:

- **Per-slice mutation check.** It found a guard that survived the suite in 5 of 6
  slices: S2's NaN guard, S3's closed-envelope field, three S4 gate guards, S5's
  after-terminal replay guard and S6's size cap. Every one got a pinning test in that
  slice's own commit.
- **The whole-arc *unconsumed artifact* lens.** It caught the decision-clause gap
  (finding 1) that six slice reviews could not see.
- **Halt 4's rule to read the run's logs against the conventions.** It caught the
  missing logging handler (finding 3).
- **Phase-end verification through the real CLI.** It found the logging gap, and the
  probing it prompted found the cp1252 crash.
- Also earning its place: the **slice-level review lenses**. They caught S1's unwalkable
  tree read as clean, S2's unbounded echo of untrusted names, and S3's raw
  `OSError`/`UnicodeEncodeError`, all fixed in their slice commits. And the **phase-close
  reconcile pass**, which found 3 backlog entries the arc had delivered but nobody had
  marked, and two *Records* reach notes that had become false.

## Step evidence

| Named step | Phase 01 evidence |
|---|---|
| Observed RED (`/next-slice` TDD) | ran: `RED:` lines in all 6 slice commits; `tdd` skill dispatched 6× (skill ledger, owner's clone) |
| `/end-slice` review (`diff-review`) | ran 6×; backlog tags `(S1…S6 diff-review)` |
| Review lenses | caught: S1 denominator, S2 untrusted input, S3 error propagation, S5 logging (one ERROR per failure); S4 and S6 clean, though S6's "logging … clean" missed the handler (finding 3) |
| Mutation check | caught: survivors in S2, S3, S4, S5, S6 (pinned); S1 7/7 failed as intended |
| Slice verification | ran (inline) in all 6 `verify:` lines; the `change-verify` skill was not dispatched at slice close, which the slice loop allows |
| Close-out record check | ran: no slice commit lacks a record line |
| `/end-phase` gate | ran: 0/0/0, 371 → 376 passed |
| Phase-level `change-verify` | caught: the missing logging handler |
| Architecture impact view | skipped, with reason: the graph was declined at adoption, so `UNAVAILABLE` |
| Halt 4 owner acceptance | ran, agent-run at the owner's request (finding 5): 9/9 met |
| Whole-arc `diff-review` | caught: the decision-clause conflict, the cp1252 crash and a negative numeric option accepted |
| Preserved-contract check | skipped, with reason: no contract entries existed before this close |
| Close reconcile pass | caught: 3 delivered-but-unmarked backlog entries and 4 diverging *Records* rows |
| Coverage-floor proof | ran: at 99, "FAIL Required test coverage of 99% not reached. Total coverage: 98.41%" |
| `docs-check` | ran: all three lines quoted at the close |

## Suggested priority

| # | Change | File(s) | Effort |
|---|---|---|---|
| 1 | Map every observable ratified-decision clause to a behavior or slice | `commands/plan-phase.md` (*Slices* rule, step 4 sweep) | S |
| 3 | Make a Runtime Convention violation exempt from default deferral | `commands/end-slice.md` step 4; `commands/end-phase.md` step 7 | S |
| 2 | Forward a slice-addressed backlog entry into that slice's phase-spec entry | `commands/end-slice.md` step 9 (or `commands/next-slice.md` §1) | S |
| 7 | Count guard `VIOLATION` lines at slice close | `commands/end-slice.md` step 1 | S |
| 4 | `--delete-branch` and prune by default at merge | `commands/end-phase.md` step 6 | XS |
| 5 | A recorded form for owner-delegated acceptance | `commands/end-phase.md` step 3; `templates/SDLC.template.md` halt 4 | XS |
| 8 | Name cp1252 piping as a product path | `skills/change-verify/SKILL.md` §3 | XS |
| 6 | Don't block on `F401`/`F821` partway through an edit | `templates/claude-gate.template.sh` | M |

## Cross-cutting theme

**Obligations were written down in one place and needed in another, and nothing carried
them across.**
- The decision's display clause was written into the decision list and needed in S6
  (finding 1).
- The backlog entry was written by S2's review and needed in S5 (finding 2).
- The logging convention was written into `CLAUDE.md` and needed by S6's review
  (finding 3).
- The guard's violations were written into `guard.log` and needed at the slice close
  (finding 7).

In each case the record existed and was accurate. What was missing was a step that hands
the obligation to the step that has to act on it. Phase-end review caught three of the
four, which shows the nets work. All three were still caught one arc later than the work
that created them.
