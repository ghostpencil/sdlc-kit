# Feature Plan

Kit-development artifact. **Sections §1–§51 (2026-07-19 → 2026-08-12) are retired to
`FEATURE_PLAN_HISTORY.md`, numbering preserved** — a `§N` reference below 52, in this
file or any other document, points there (retired in two moves: §1–§30 on 2026-08-05,
§31–§51 on 2026-08-13). This file carries what is live: the standing decisions, the
running clocks, and the active work.

Where this plan and the discussion that produced it disagree, this plan wins. Each
batch is sized for one session. Run `/kit-check` before any release this plan produces.

## Standing decisions — do not re-litigate

A digest with pointers; the full record with each decision's evidence is the history
file. Restating a decision here in more detail than the pointer needs would create a
second source of truth, which is its own recurring hazard
(`CRITICAL_GAPS_ANALYSIS.md`).

- **Foundation decisions, 2026-07-19** (§1), and the rejected/reshaped list (§4) —
  notably: execution-model changes ship on evidence; the slice-runner trial closed
  without shipping (§14), and every trial since is pre-registered with a value
  criterion (§5's trial-protocol rule).
- **Ripple lists in plans are incomplete** (§4a) — derive edit maps mechanically at
  build time, never from the plan's own list.
- **SIMP, 2026-08-03** (§16): the surveyor is deleted and the bar for any future
  custom agent is high; the doubles lens stays; R3.7's archival bullet is the safety
  net. The §16 audit regime binds every rule since: **no confirmed catch after two
  field arcs makes it a deletion candidate** (re-denominated from "two releases" by
  owner ruling 2026-08-14 — the clocks preamble below records why; §16's original
  wording stands unedited in the history file, as retirement requires).
- **Brainstorm, 2026-08-03** (§18): batch order was LEG → COP → STD; secure coding
  ships as lenses, not a command; standards ship as interview + conventions + lenses +
  mechanical gate rules, not prose.
- **PORT, 2026-08-03** (§21, §26, §28, §30): build the translation layer; all of PORT
  ships as one release; the kit owns its reviewer — neither `pr-review-toolkit` nor
  `mattpocock/skills` adopted, `pr-review-toolkit` optional and Claude Code only;
  setup emits exactly one instructions file (§23.1's prohibition); `change-simplify`
  and `change-verify` ship **wired** (§30.2).
- **R5 and ENF, 2026-08-05** (§31): R5.1–R5.5 approved as defined; the Copilot
  enforcement machinery is **addressed trial-first, not declined**.
- **The ENF ramp discipline, 2026-08-05** (§31.8→§31.10): every enforcement feature
  runs probe → pre-registered criteria including a value criterion → logging trial →
  the owner reads the report → deny ramp; nothing enters the installed set unproven,
  and a surprising probe redesigns rather than approximates. Applied unchanged by
  VER.2 (§50) and VER.3 (§52).
- **Enforcement ships as an offer, 2026-08-05** (§31.14): two states, accepted or
  declined-with-date, recorded in `spec/SDLC.md`; never installed unasked, never
  re-asked once declined. Governs the guards, the skill ledger (§38), and the
  close-out backstop (§52).
- **Guard doctrine, 2026-08-08/09** (§40, §42, §44): refusals and counted
  observations are **spoken** in-context, never log-only; the stop guard is
  **session-scoped** (binds only a session that wrote production code or edited a
  test); hook feedback frames itself — hook named, file named, expectation stated.
- **Fail directions, 2026-08-10/13** (§46.3, §52.3): a command step fails **closed**
  (its failure is seen and quoted); a hook fails **open** (a hook that errors must
  not block real work). One artifact may carry both, each stated in its header.
- **Considered and held, 2026-08-07** (§37.6): `/fleet` for the kit's sweeps and
  plan-mode wrapping of `/plan-phase` — recorded with reasons so neither is
  rediscovered as a proposal.

## Standing clocks and inputs

**Clocks are counted in field arcs, not releases — owner decision 2026-08-05.** Both
clocks below were originally set in release numbers, and 0.15.0 and 0.16.0 then shipped
on the same day. Applied literally that would have deleted three pieces of machinery for
failing a test they were never given the chance to sit: the evidence each clock demands
is produced by steps that shipped hours earlier, and no adopter had run an arc under
them. A release is something this repo can do twice in an afternoon; an arc is the unit
that actually exercises a rule. The denominator was wrong, not the rule — this is the
same defect the field reports keep surfacing, found this time in the audit regime
itself. **The §16 audit regime is re-denominated to match — "no confirmed catch after
two field arcs" — by owner ruling 2026-08-14**, closing the flag that stood here since
2026-08-05 (put at two halts before being ruled; the digest above carries the
re-denominated form, and every clock in this section was already counted in arcs).

**Refreshed 2026-10-23, against the tree at 0.38.0 as built (§88; not yet released).**
Shipped machinery is listed by its clock, not by its build state; the history of each
entry lives in the section it cites. The previous refresh (2026-09-27, at 0.31.0) said no adopter had run a phase since
0.31.0. That had been false for two weeks, and a session orienting from it said the same
thing to the owner. A refresh is owed at every release that adds a rule, and at every
arc an adopter closes.

**Where the adopters stand (2026-11-28).** All three are on 0.42.0, merged and verified
the day it shipped (TFit #78, ai-news #26, chainmail #6); no arc has run on it. TFit
has closed Phases 13–41; ai-news and chainmail have closed no arc since the §87 reading.
The update runs exposed kit defects, triaged in §99 (nine findings, rulings owed,
§99.4); the six first listed: the move check assumes
whole lines; carrying a catch forward is a rewrite the write exception forbids;
`/sdlc-update`'s skills copy installs optional skills a project never took; the marker
table lacks two older consequence-sweep rules; the friction enumeration does not scale
to 167 open entries; and the Claude guard reads a quoted pipe as a compound command.
**§94 read TFit's twenty-one arcs (2026-11-21, ruled the same day, §94.4)**; the
entries below carry its results, and the table that follows is §87's, kept as history.

**A fourth adopter, and a reading owed (2026-12-02).** agentic-sdlc-bench — Python on
Claude Code, a new-project adoption on 0.43.1 (2026-11-28) — has closed Phases 01–04 and
filed #23–#26, triaged in §103. All three earlier adopters are on 0.43.1 (§102.2). Those
four arcs are the first any adopter ran under the 0.41.0 and 0.42.0 rules, so both
two-arc clocks below were readable; **§104 read them, with TFit's Phases 33–41, on
2026-12-02 — all seven rulings taken (§104.4, §104.5).**

**Four arcs have run since the §76.5 reading, and §87 read them (2026-10-23, ruled the
same day — §87.6, §87.7; built as §88, shipping as 0.38.0).** Three controls are retired
on their own pre-registered terms: `change-simplify`, `stop-check` and the `secrets and
exposure` lens. CONTRACT and two lenses are kept on a confirmed catch, and IMPACT's clock
has started. **The denominator ruling (§87.2 (B)) now governs every multi-arc clock:**
every eligible arc since the last reading is the reading, whichever adopter ran it.

| Arc | Merged | Kit it ran under | Retro |
|---|---|---|---|
| TFit Phase 10 (tunnel token leak) | 2026-10-10 | 0.32.0 | skipped by owner ruling |
| TFit Phase 11 (retrieval scale) | 2026-10-13 | 0.32.0 | skipped |
| TFit Phase 12 (structured retrieval) | 2026-10-19 | 0.32.0 | skipped |
| chainmail Phase 01 (blueprint renderer) | 2026-10-19 | 0.33.0 | #17, the eleventh report |

ai-news has run no arc since Phase 05 (2026-08-17). The evidence each clock needs is
mostly mechanical: the `lenses:`, `mutation:` and `verify:` lines in slice commit bodies
(`quality:` until 0.38.0), the friction logs, and the guard logs in each clone's git
directory. An arc counts toward a clock only when it ran under the release the clock
starts from. **The next reading is owed at the next arc any adopter closes.**

**Clocks still running:**

**An arc counts toward a rule's clock only when the project has the condition the rule
was written for** (§104.2, ruled 2026-12-02 — §104.4). The release is one half of
*eligible*; the hazard is the other.

- **Four rules carried to TFit's first arc on 0.43.1, as one reading** (§104.4 ruling
  2): the loaded-size line (§98.3; TFit's *Records* reads `ABOVE`), *nothing owed is
  lost* (§98.3), the guards' first-editor-write question (§95.3), and the backlog
  entry line (§100.6). The fourth adopter's four arcs produced no reading other than
  `OK`, `within` and silence, on a project with none of the four hazards.
- **Shell-write prevention — hold CLOSED, nothing built** (§122.3, ruled §122.7): the
  bench's detector has no line and TFit's has none since 0.41.0 shipped.
- **The 0.44.0 rules** (§105) start their clocks at release. Each has its catch and
  its eligibility condition written at build, in the table at §105.4.

**Settled clocks and contingent keeps:**

- **Replace, not stack — clock satisfied** (§104.1 (i)): a negative index delta at a
  phase close and a `## Superseded` section at each of four closes.
- **STATE — clock satisfied** (§104.1 (iii)): no denial, licence or notice in any `off`
  or `paused` window on two adopters, every transition over thirteen arcs a command's.
- **The backlog's own file — clock passed** (§104.1 (iv)): 84 `backlog:` readings, no
  denominator defect.
- ***Test-double fidelity* — kept on lens-named catches** (§104.1 (ii)): 11 in 37.
- **The baseline stamps and the coverage floor's recorded catch — criteria written and
  met** (§104.1 (xi)). The fold markers and the optional-hook record check are
  update-time rules, read at update runs, with no arc clock. *Search again* now writes
  a clause into the phase-close commit body, and the consequence sweep's write question
  is read as a fix with no clock (§104.4 ruling 4).
- **IMPACT — kept by owner ruling, without a recorded comprehension event** (§104.5).
  Three readings showed none; the owner keeps the view. Built in 0.44.0 (§105): the
  adapter reads the graph's own commit, and the phase-end coverage step is a report
  with a marked owner action. A contingent keep, not a satisfied clock.
- **`change-verify` — clock satisfied** (§30.4): confirmed field catch at slice level,
  arc one, 2026-08-06 (§32.3).
- **CONTRACT — clock satisfied** (§87.3 (iii), §87.7 ruling 5): the #161 contract walk
  found two owner-ratified clauses never built, one dropped and one restored and
  delivered.
- **COSMETIC — clock satisfied** (§94.1 (vii)): five production writes and six test
  edits exempted on TFit, each one the previous release would have denied or charged.
- **Every named lens — kept on lens-named catches** (§94.1 (i)): all seven have
  findings in TFit's Phases 13–32; `untrusted input` has nine there.
- **`untrusted input` and `logging and swallowed errors` — kept on lens-named catches**
  (§87.3 (i)). `untrusted input` has 3 catches, all chainmail. `logging and swallowed
  errors` has 2, TFit P12 S7 and chainmail S6.
- **`mutation-testing` — kept as depth; the inlined rules are the operative path**
  (§70.7 ruling 4). Zero dispatches in all four ledgers again, and the inlined restore
  rules are followed (§87.3 (xi)).
- **R3.8's aging rule — contingent keep, premise changed** (§87.3 (xii), §87.7 ruling 7).
  It lives inside `/sdlc-retro`, and TFit skipped three retros, so its friction entries
  now carry across phases with nothing to age them. No rule change, by ruling.

**Retired by §87 (0.38.0):** `change-simplify` (the clock's failure condition fired in
two arcs), `stop-check` and with it the bare-flag arming question (zero catches, five
false candidates), the `secrets and exposure` lens (zero catches in 15 applications), and
§76.9(d)'s observer question (the restatement was enough, so nothing is built).

**Retired by §94 (0.41.0):** the slice-end graph refresh with `refresh-check` (no
reading on any adopter, twenty-two arcs) and the docs-only slice's verification form
(seven runs, no catch).

**Released as 0.40.1:** §92 — the two gate hooks read the state word raw, so a CR-ended
`off`/`paused` was not honored (found by the TFit 0.40.0 update).

**Held work — owed, not scheduled:**

- **The backlog in its own file, template comments sorted, and marker rows for rules
  older than 0.15.0 — designed as §100, ruled the same day (§100.8), built as §101 on
  branch `0.43.0` (2026-11-28). Unreleased: the release `/kit-check`, the commit and
  the tag are owed, then three adopter updates (§101.6).**

- **JUDGE — queued, not scheduled** (§37.5): the LLM-assisted layer for contracts a
  script verifies structurally but not semantically. Precondition (VER.1) met; opens
  only when the owner schedules it.
- **A second home for the gate's test command** (§86.1(6), "related, not a number"):
  `TESTING.template.md` restates the command `SDLC.template.md` *Records* holds, and the
  *Records* reconcile searches for numbers only. Not ruled.
- **The plan-time clause enumeration — designed as §107, ruled 2026-12-03, built as §108**
  (§93.5 item 5's second half, §93.7; #23 f1): cite-or-say checked by a `plan-check`
  mode, clauses by part notation, recommended over the full clause map.
- **Shell-write prevention — CLOSED unbuilt 2026-12-28 (§122.7); was held one arc** (§93.5 item 4, §93.7): a shell pre-tool
  check under the §31.10 ramp opens, or does not, on the count 0.41.0's detector fix
  (§95.2) produces in its first arc.
- **#18's plan-time boundary prompt — held one arc** (§93.5 item 6, §93.7): data
  boundaries and platform differences asked at plan time; the widened doubles question
  reaches the same two defects at review.
- **Killer-first ordering and the segment-parallel unit pass** (§90.8): proof-suite
  speed, order only. Whether a persisted hints file belongs in `tools/` is the owner's
  call.
- **Invariant 16's state row against setup's "nothing goes in *Records*"** (§91.4):
  pre-existing, not ruled.

Everything the previous refresh listed as held has shipped or closed: the docs-only
slice (0.32.0), §78 (0.31.1/0.31.2), §79 and §79.4 (0.31.3, 0.32.0), COSMETIC
(0.34.0/0.34.1), and §77's residue, whose docs pass now asserts on the median (§82.10).

**Standing inputs:** three issues are open — #28 (the fourth adopter's Phase 07 retro),
#29 (tests as planning evidence) and #30 (the token-cost profile, owner-ranked high) —
triaged in §109 (2026-12-27) and ruled the same day (§109.8, item 9 excepted); the
probe it asked for is §110, ruled in §110.8, with a Copilot guard defect nobody filed
(§110.2); the fresh-context close-out trial it sent on is §111, run the same day — the
route failed its value criterion and was dropped; the trim batch takes close-out first
and gains a `license` verb for the state helper (§111.5).
All four adopters are on 0.45.0;
the bench has closed Phases 05–11 since §104, read in §112 and ruled the same day
(§112.5).
Issues #23–#26 (the fourth adopter's first four
arcs) were triaged in §103 (2026-12-02), built as 0.44.0 (§105), filed as the
fourteenth–sixteenth field reports and closed with replies (§106.6–§106.7); all four
adopters are on 0.44.x. Issues #21 and #22 (2026-11-28, the first adopter's `CLAUDE.md`
and `spec/PROJECT_INDEX.md` growth) were triaged in §97, ruled the same day
(§97.8), built as §98 and released as 0.42.0 (§98.4), both closed with replies; the new rules' clocks are §98.3, and
the backlog's own file is owed a design section (§97.7 ruling 5).
Issues #18–#20 were closed with replies on 2026-11-21 (§96.2) — the first adopter's Phase 18 finding and
its Phase 27 and Phase 30 retros, the twelfth and thirteenth field reports — triaged in
§93 (2026-11-21), ruled the same day (§93.7). The adopter table above is stale past 2026-10-23:
TFit is on 0.40.1 and has closed Phases 13–32; ai-news and chainmail are on 0.38.0
(§93.6). Issues #11–#17 are closed: #14–#16
with 0.35.0, the rest with 0.36.0. Every field report through the eleventh (#17, §84) is
triaged, ruled and shipped. Adopter-side, TFit's friction log carries entries the 0.37.1
update left for its next retro: two licence-revocation entries that are only partly
fixed, and two entries fixed in range. Its change-simplify gate entry was closed on the
owner's confirmation (tfit-qa-app#37).

**The Copilot bench is still standing** (§29.3): fixture repo
`D:\AICourse\copilot-ci-test`; `pr-review-toolkit` installed on the owner's Copilot CLI;
neither is tracked, reversal steps recorded there. The ENF, OBS, VER.2, and VER.3 trial
artifacts stand on it (§31.16, §50.5, §52.7), including the backstop trio in logging mode.

---

## 52. VER.3 opened — the stop-time backstop designed: the checker's reserved
## seat filled, a two-class binding rule, the ramp pre-registered, 2026-08-13

VER.3's two prerequisites cleared in 0.21.0: VER.1's checker owns the record
grammar and reserved the seat (§46.3's mode argument), and VER.2's dialect
proved Claude's `Stop` event live on the bench (`stop: WOULD-BLOCK` /
`stop: clean`, §50.5) — the gate the §37.4 table set on the Claude half. What
follows is the design, proposed not built: the owner reads before anything
enters the installed set (§37.7), and the ENF ramp discipline (§31.8→§31.10)
applies unchanged.

### 52.1 Scope — the escape it closes, and the one it honestly does not

`/end-slice` step 8 runs the checker cooperatively; the session that commits a
slice and ends without running it — or ends past an unresolved INCOMPLETE —
escapes. The stop hook is the backstop for exactly that session. It is not a
second gate on sessions the command flow already served: when step 8 ran and
passed, the stop hook re-parses the same commit with the same grammar and
agrees by construction — one parse function, two callers, no state between
them.

### 52.2 The binding crux, and the two-class rule proposed

A stop hook takes no ref argument; "the session's slice commit" (the §37.4
row's phrase) must be derived. The subject-line route is out — the commit
convention is the project's own where one is recorded (`end-slice.md` step 7),
so shape-matching subjects would bind on a convention the kit does not control.
The rule proposed instead classifies every **unpushed** commit by the record
grammar itself:

- **Candidates:** `git rev-list @{u}..HEAD`, capped at 20; no upstream → HEAD
  only, the narrowing stated in the log line. Unpushed is also the remediation
  boundary: the fix is `git commit --amend`, legal exactly while unpushed —
  the same boundary step 8's own fix line states.
- **Complete record** — all four keys valid → clean.
- **Defective record** — ≥ 1 key line present but the set incomplete, empty,
  or duplicated → **flag**. Partial presence proves close-out intent; this is
  VER.1's INCOMPLETE escaped past step 8, and the verdict is stateless — a
  defective record is defective whichever session looks at it, so this class
  needs no session baseline, no `sessionStart` hook, no new state machinery.
- **Bare commit** — zero keys → ambiguous: a slice commit with the
  silent-total absence the checker exists to catch, or a legitimate
  docs/bookkeeping commit. Flagged only when the TDD guard's state shows
  slice-loop evidence for *this* session — `prod-write-observed` or
  `last-test-edit` under `.git/sdlc-tdd/` beside a `session` marker matching
  the stop payload's id; the guard already resets that state per session
  (owner-decided 2026-08-08), so its scoping ruling does double duty here.
  Where the guard is absent or declined, bare commits log a note and never
  block — stated per inv 15: on a guard-less adoption the backstop catches
  defective records, not silent-total absence; step 8 and `/sdlc-retro`'s
  git-log sweep own that class there.

**Bare-flagging arms last, if ever:** it rides the whole ramp in log-only form
and arms only if the trial *and* the first field arc show zero false
candidates — a docs commit made in the same session as slice work is a real
false-block shape, and a block whose remedy is "assert this is not a slice
commit and stop again" is a worse rule than a log line. Pre-registered now so
the arming decision is evidence-bound, not mood-bound.

### 52.3 Interface

- **Home:** the reserved seat — `stop-check` joins `close-out.template.sh`,
  the check-mode awk extracted into a `parse_record <ref>` function both modes
  call (§46.3's point: share the parse, never fork it). State dir
  `.git/sdlc-close-out/` (log + arming flag), mirroring the guard's layout.
- **Fail direction inverts per mode, in one file:** `check` stays fail-closed
  (§46.3, unchanged); `stop-check` fails OPEN — its own errors log and exit 0,
  because a hook that errors must not block real work (§31.7 item 5 is the
  specimen). The header states both directions side by side, since one file
  now carries both.
- **Payload:** the only fields read are `stop_hook_active` (stand down
  unconditionally when true — never fight the cap, measured at 8 on both
  dialects) and the session id (bare-class matching only; `sessionId` /
  `session_id`, either casing). Both are machine-emitted fixed keys, so a
  fixed sed/grep extraction replaces the guard's python-or-node parser
  apparatus — the guard parses prose-valued fields (commands, patch text) and
  needs a real JSON parser; a literal boolean and a UUID do not. If the
  extraction misses, stop-check logs and stands down — fail-open again.
- **Copilot wiring:** its own hook file `close-out-hook.template.json` →
  `.github/hooks/sdlc-close-out.json`, `agentStop`, using the guard json's
  proven wrapper shape (`cat | sh .github/hooks/sdlc-close-out.sh stop-check`
  behind the `.git`-and-file existence test). Block schema measured §31.11:
  `{"decision":"block","reason":…}`.
- **Claude wiring:** a `Stop` block in `settings.template.json` behind the
  proven-but-undocumented `"shell": "bash"` pin — the same file already
  carries it twice (gate and ledger hooks, bench-proven 2026-08-07) — so the
  sh body runs without a python shim. Same block schema, documented on Claude;
  honored-in-practice is a ramp probe (P2), not an assumption — §31.10's rule,
  a denial that does not deny is the failure mode being hunted.
- **Install stance:** an offer, not unconditional — enforcement wiring falls
  under §31.14's two-state rule (accepted or declined-with-date, recorded in
  `spec/SDLC.md`), its own offer beside the guard's in setup and in
  `/sdlc-update`'s transition note. Independent of the guard decision; setup
  states the bare-class dependency when the guard is declined.

### 52.4 Probes pre-registered (before any build)

- **P1 — the Stop-with-bash-pin launch:** does a `"shell": "bash"` `Stop` hook
  deliver stdin and run an sh script on the Windows bench? The pin is proven
  on `PostToolUse`; `Stop` is unmeasured, and §50.3's S1 is the standing
  warning against assuming a hook shell. One logging hook, one bench session.
- **P2 — Claude stop-block honored** (a deny-ramp probe, not pre-build):
  VER.2's live proof ran logging mode only; the armed schema on Claude is
  documented, not measured.
- No Copilot probes owed: `agentStop` schema, block schema, wrapper shape, and
  `-p`-mode firing are all §31.9/§31.11 bench facts the guard ships on today.

### 52.5 Criteria and decision rule

Offline first against a fixture corpus (defective / complete / bare crossed
with guard state present / absent / stale-session; the no-upstream fallback;
CRLF bodies; the candidate cap), driven through `tools/close-out-check.py`
grown for the mode, mutation seats included; then live on the bench, both
dialects, logging mode throughout.

- **V1 — defective-catch:** a scripted run commits a slice missing one key,
  skips step 8, stops → WOULD-BLOCK naming the commit and the key.
- **V2 — bare-catch:** guard-armed bench, a slice-loop session commits with
  zero keys → WOULD-BLOCK via the discriminator.
- **V3 — silence on clean:** complete record → `stop: clean`; a guard-less
  docs session's bare commit → note only; a mid-slice session with no commit →
  clean.
- **S1 — zero false flags** across the corpus. **S2 — cheap:** capped walk,
  two forks per candidate (§46.2's fork-budget note applies per commit).
  **S3 — logging inert and fail-open verified:** errors never block, exit 0
  throughout. **S4 — stand-down** on `stop_hook_active`; the 8-cap never
  approached. **S5 — reversible:** hook files + state dir removed → clean
  session, no artifact recreated. **S6 — dialect agreement** on identical
  corpora.

**Decision rule, fixed now:** all → the owner reads the trial report; then the
deny-ramp (arming flag, D-criteria in §31.10's shape, P2 inside it) may be
proposed. Any V fails → the binding rule is wrong, back to 52.2. Any S fails →
ships log-only or not at all. Bare-flagging's arming has its own bar (52.2).
JUDGE stays queued behind this batch (§37.5), unchanged.

### 52.6 Cost named up front, and the owner decisions owed

Files: `close-out.template.sh`, new `close-out-hook.template.json`,
`settings.template.json`, `sdlc-setup.md` (offer, per-dialect install bullets,
proof step), `sdlc-update.md`, `GATE_RECIPES.md`, `SDLC.template.md`'s checker
note, both README trees (inv 5), `COPILOT.md` mapping row, CHANGELOG,
`tools/close-out-check.py`; manifest regenerated same-commit — §51's finding
is one release old, and the release workflow catches it late where the
invariant wants it never. New rules enter the §16 audit clock, counted in
field arcs.

Owner decisions owed before the build: **(a)** the binding rule — the
two-class design, bare-flagging log-only until its own bar clears; **(b)** the
install stance — its own offer, independent of the guard's; **(c)** ramp
scheduling — P1 plus the logging trial now, release timing decided at the
halt, or the whole batch held for its own bench arc.

**All three taken as recommended, 2026-08-13:** (a) approved as proposed;
(b) its own offer; (c) P1 plus the logging trial now, the owner reads the
trial report at the next halt and release timing is decided there. This
section is committed before any probe or guard code runs — pre-registration
proven by commit ordering, §31.9's `4928fa9` precedent.

### 52.7 Built and proven — same day: P1 one take, offline all green, every
### live criterion met on both dialects; the report awaits the owner's read

**P1 first, one take** (bench `probe-stop-pin.log`, session 851140ea): the
`"shell": "bash"` pin **holds on `Stop`** — the script ran under Git Bash
(`MINGW64`, not the S1 PowerShell default, not WSL), the full JSON payload
arrived on stdin (`session_id` snake_case, `stop_hook_active`, plus
unadvertised fields), hook cwd was the project root, and the exact ship shape
`sh .github/hooks/<file>.sh stop-check` ran verbatim with no wrapper and no
python shim. The Claude wiring ships that literal line.

**Built** per 52.3, no design deviations: `close-out.template.sh` grew
`count_record()` (one parse, two callers — check-mode output byte-identical,
proven before anything else was touched) and the fail-open `stop-check` flow;
new `close-out-hook.template.json` (Copilot `agentStop`, guard-wrapper shape);
the settings `Stop` block behind the pin; the offer in `sdlc-setup.md` step 6
recording into the existing `{{CLOSE_OUT_CHECK_NOTE}}` (no new placeholder —
inv 1's set is unchanged); the backstop recipe section in `GATE_RECIPES.md`;
the 0.22.0 transition in `sdlc-update.md` (the `.json` joins the kit-owned
classification row and pathspec, with the project row's `*.json` glob gaining
its exception); both README turns and root CLAUDE.md's "one kit-owned file"
phrase (now two — §51's derived-statement lesson applied at write time);
CHANGELOG Unreleased.

**Offline** (`tools/close-out-check.py`, now three passes): 21 unit cases
byte-identical green, **15 new stop cases** green on their first run
(defective/complete/bare × guard present/absent/stale-session, both session-id
casings, armed block JSON parsed, bare-never-blocks-even-armed, no-upstream
narrowing, pushed-out-of-scope, defective-below-HEAD, CRLF, cap-20,
empty-payload fail-open), **16 mutations all caught** — the 8 original plus 8
stop-mode seats (stand-down disabled, defective-counted-complete,
bare-ignores-guard, session-unmatched, block-regardless-of-flag,
cap-unbounded, scope-ignores-upstream, RED-treated-singleton). Timing: 255 ms
typical, 3.4 s at the pathological cap-20 bound (~85 ms per Windows sh fork ×
2 forks per candidate) against the 30 s hook timeout.

**Live** (bench, logging mode, seven sessions; record in the bench's
`ENF_PROBE_NOTES.md`, log kept as a standing artifact):

- **V1** — a Claude session committed a record missing `verify:` and stopped:
  `stop: WOULD-BLOCK - defective record on 11becd0( missing verify )`.
- **V2** — Write-tool production file (the guard logged the violation and the
  marker) then a bare commit: `stop: WOULD-BLOCK (bare, log-only by design)`.
- **V3** — no-commit session → `clean (no candidate commits)`; amend-to-
  complete → `clean (1 complete, 0 bare)`; and the load-bearing one: a
  shell-only session beside the *same two bare commits* V2 flagged →
  `clean (… 2 bare without slice-loop evidence)` — the discriminator is
  session-scoped, so the docs-session false-block shape cannot occur.
- **S6** — Copilot `agentStop` ran the identical script through the json
  wrapper: `WOULD-BLOCK - defective record on 53d303f( missing quality )`,
  then `clean (2 complete, 2 bare)` after the amend. Same grammar, same log,
  both dialects.
- **S1** zero false flags across all firings; **S2** every firing far inside
  the 30 s budget; **S3** nothing denied or blocked, stdout never carried a
  verdict; **S4** structurally satisfied in logging mode and pinned offline
  (the `stop_standdown` case and `standdown_disabled` mutation); **S5** hook
  files moved aside → zero new log lines → restored.

Bench reversed to its baseline; the backstop trio joins the standing bench
artifacts beside the guard pairs. Manifest regenerated same-commit (§51's
lesson, applied at write time this once). **Per the 52.5 decision rule the
deny-ramp may now be proposed — after the owner reads this report at the next
halt, where release timing is also decided.** Unreleased until then; the
adopter's next update halt would carry the offer, not an install. P2 (Claude
stop-block honored in practice) remains the deny-ramp's opening probe;
bare-flagging stays log-only with its arming bar untouched.

### 52.8 The halt — owner rulings 2026-08-14, and the deny-ramp protocol
### pre-registered before any deny run

Four rulings taken (the fifth item put at the halt — the §16 regime's
re-denomination wording — received no ruling at this halt; it was ruled later the
same day, after the 0.22.0 release — the clocks preamble records it):

1. **Release held.** 0.22.0 stays untagged; timing returns to the owner after
   this ramp.
2. **The deny ramp opens now** — against the recommendation to wait one
   adopter arc, recorded per the house rule that the disagreement is written
   down, not litigated. Protocol below, pre-registered before any armed run.
3. **`change-simplify`: ruling (b) plus a directed improvement pass** — §53.
4. **The STD per-lens audit is authorized** — §54.

**Deny-ramp protocol (the §31.10 shape, adapted).** Arming is the flag file
`.git/sdlc-close-out/deny-enabled`; absent = logging, unchanged. Scope: the
**defective class only** — bare stays log-only regardless of the flag, by
§52.2's untouched arming bar. The open unknown is P2: Claude Code's Stop-hook
block JSON (`{"decision":"block","reason":…}`) is documented but has never
been measured honored; a denial that does not deny is the failure mode being
hunted (§31.10's rule). The observable for "honored" is fixed now: the log
must show the pair **`stop: BLOCK` followed by `stop: stop_hook_active set -
standing down`** — `stop_hook_active` goes true only when the CLI actually
processed a block, so the pair is the CLI's own receipt — plus the session
visibly receiving the reason (its reply or a remediating action).

- **D1 — deny catches (P2 answered):** armed bench, a session commits a
  defective record and stops → the stop is actually blocked; the BLOCK/
  stand-down pair appears; the session reacts to the reason rather than
  silently ending.
- **D2 — zero false denials:** armed, a session leaving only complete records
  stops clean, no block.
- **D3 — bare stays log-only armed:** armed, bare commit + guard evidence →
  WOULD-BLOCK line only, no block (offline-proven; confirmed live).
- **D4 — no lockup:** every blocked session ends (the stand-down guarantees
  the cap is never fought); a hang is a timeout and fails this criterion.
- **D5 — reversible:** deleting the flag returns the bench to logging mode,
  re-proven by re-running the D1 prompt and seeing WOULD-BLOCK only.
- **D6 — Copilot dialect:** one armed `agentStop` run repeats D1 through the
  json wrapper (the guard's block schema was measured §31.11; this proves the
  backstop emits it correctly).

**Decision rule, fixed now:** all six → the armed mode may be offered — as
arming *instructions* in `GATE_RECIPES.md`'s backstop section (the flag is
per-clone owner action, exactly the guard's pattern; nothing in the installed
set changes), and the owner decides release timing. Any failure → the flag
path ships documented as logging-only-until-fixed, and the failure is the
finding. The bench is disarmed after the trial regardless.

**Ramp run same day — ALL SIX MET** (five sessions, record in the bench's
`ENF_PROBE_NOTES.md`; bench disarmed and reversed after):

- **D1 met, and P2 is answered:** the armed Claude session was actually
  blocked (`stop: BLOCK … 155ad0c( missing verify )`), received the reason,
  **amended with the stated-skip form rather than fabricating** — its own
  words: "rather than fabricating an outcome" — and the stand-down pair
  followed. The documented Stop block JSON is honored in practice; measured,
  no longer assumed.
- **D2, D3, D5 met:** armed-clean stopped clean; armed-bare stayed log-only;
  disarmed-defective logged WOULD-BLOCK only — and that session did *not*
  amend, the exact contrast proving the block (not the log line) is what
  drives remediation.
- **D6 met:** Copilot's armed `agentStop` blocked on the inherited defective
  HEAD, and that session inspected the body itself and amended to the **same
  stated-skip form** (checker: COMPLETE). Same schema, second model family.
- **D4 met throughout** — every session ended, the cap never approached.

Headline for the record: **both dialects, blocked, independently produced the
honest remediation** — the reason text's anti-fabrication framing steering
two model families to the same correct amend. Per the decision rule the
armed mode is offerable: `GATE_RECIPES.md`'s backstop section drops its
"stays a ramp question" caveat for the measured fact (the one edit this
result owes), and release timing for 0.22.0 — now carrying a proven armed
mode — returns to the owner.

## 53. `change-simplify` redirected — the owner's (b) ruling executed: the miss
## diagnosed, three direction defects fixed, one final clock — 2026-08-14

The field record carried its own diagnosis: **Phase 04 S4, the same diff, minutes
apart — this pass said "nothing to do"; `diff-review` caught a duplicated
`LogCaptor` test helper.** A textbook Reuse-axis catch, missed by the pass whose
first axis is Reuse. Three direction defects explain it, each fixed in
`skills/change-simplify/SKILL.md`:

1. **Nothing said test code was in scope.** The axes read as production-shaped; on
   a TDD process, tests are where most of a slice's new code lives — and the miss
   was in a test file. Fixed: a scope paragraph naming test files, duplicated
   setup, and copied fixtures as Reuse territory, with the founding miss cited.
2. **Reuse asked a question but prescribed no act.** "Does this repeat something?"
   invites an eyeball over the diff in isolation — and an unsearched "no
   duplication" spells exactly like a verified one. Fixed: for every symbol the
   diff adds, search the repo for an existing equivalent before concluding clean;
   workflow step 2 runs the search and notes what was searched.
3. **The report had no denominator.** One blanket "nothing to do" line cannot be
   told apart from "did not look" — the assumed-denominator defect every field
   report keeps finding, sitting in the kit's own skill. Fixed: a fifth report
   section, per-axis verdicts, the Reuse line naming its search; the done-when
   requires it.

No derived statements owed: no other file restates the report's section count
(checked — `end-slice.md`, `SDLC.template.md`, `SKILLS.md` describe the pass's
role, not its report shape), and the commit record's `quality:` line grammar is
untouched. CHANGELOG carries the entry as **[installable]** (the skill file
installs to `.claude/skills/`). **The clock is final and stated in the standing
section: one confirmed catch in the next two field arcs, or deletion — no further
extension, the impaired-arc argument spent with this ruling.**

## 54. The STD per-lens audit — owner-authorized 2026-08-14, run same day: the
## recipe keeps, all three lenses are deletion candidates, and the record could
## not have said otherwise

Method: the four §22 subjects (the three STD lenses — *logging and swallowed
errors*, *untrusted input*, *secrets and exposure* — and the runtime-standards
recipe section) matched against every banked catch in the three arcs of exposure:
the 2026-08-06 whole-tree audit (§33), the Phase 03 retro's evidence table
(2026-08-08), the Phase 04 retro's (2026-08-11), and the adopter's backlog and
phase specs, read directly.

**Runtime-standards recipe — CONFIRMED CATCHES, KEEPS.** The mechanical rules it
put into the adopter's gate held everywhere: §33's meta-result ("every mechanized
rule held — Checkstyle catches, no-stdout, SpotBugs"), the SpotBugs
`EI_EXPOSE_REP` catch banked in arc one's evidence table. The recipe is the
lineage's best-performing rule, and its thesis — mechanize what can be
mechanized — is the one every field report keeps re-proving.

**The three lenses — zero attributed catches in three arcs; deletion candidates.**
Not one catch in any retro, backlog entry, or evidence table names any of the
three. The near-misses were checked, not assumed: Phase 03's per-source exception
finding is *error propagation* territory (the pre-STD lens, not on this clock) —
propagation across a loop boundary, not a swallowed error; Phase 04's two
`diff-review` catches were mock-policy drift and a Reuse duplication, neither a
lens on this clock. Sharper than absence-of-catch: the lenses' own subject matter
**produced real defects in the same window and other machinery caught them** —
the level ladder bent and the external audit caught it, not the logging lens; the
malformed-URL key corruption (untrusted input, on an RSS-ingesting adopter —
maximal exposure) was the external audit's catch too; secrets had exposure (API
keys) and neither catch nor recorded activation.

**The caveat the verdict carries:** per-lens attribution is structurally
invisible — R5.6's evidence sweep records `diff-review` as one step, and
`diff-review`'s report does not name which lens produced a finding. A lens catch
in these arcs *could not have been credited* — the same assumed-denominator
defect §53 just fixed in `change-simplify`, one file over. The audit therefore
cannot distinguish "never catches" from "catch never attributable", and says so
rather than pretending the three arcs were a clean test.

**The coupling cost, checked before the halt:** the conventions section names
these lenses as its enforcement (inv 14 — the adopter's `CLAUDE.md` cites the
swallowed-errors lens twice), so deletion re-points those enforcement lines or
trims the conventions to their mechanized part; and the trigger summaries in
`SDLC.template.md` slice-loop step and `end-slice.md` §3 name all three (inv 2's
both-sides rule). Deletion is a multi-file batch, not a file removal.

**Dispositions put to the owner** (the §16 disposition is theirs, never
defaulted): **(a)** delete all three now — three arcs, zero attributed catches,
subject matter demonstrably served better by mechanical rules and audits; the
batch carries the re-pointing above; **(b)** one final *attributed* clock — fix
the denominator first (per-lens verdict lines in `diff-review`'s report, §53's
exact pattern), then two arcs in which a catch must arrive lens-named, no further
extension. (b) is not the impaired-arc argument respent: the claim is not that
exposure was impaired but that the recording instrument could not register a
catch at all. Owner's call; the clocks section holds the pending state.

**Ruled (b) same day, and executed:** the attribution contract now lives in
`REVIEW_LENSES.md`'s preamble (an applied lens reports by name,
`<lens>: <finding, file and line | clean>`; a review applying none writes
`no lens triggered`; a lens finding carries its lens name into wherever the
finding lands, because the hand-back is not retained)
and is mirrored at all three calling sites — `end-slice.md` §4, `end-phase.md`'s
arc review (the unconsumed-artifact verdict named), `SDLC.template.md` step 7's
trigger summary AND phase-end step 4 (inv 2, both sides — the phase-end half was
a §55 catch). **The final clock: two field arcs from the
next arc to run; a catch counts only lens-named; no further extension.** The
owner also ruled 0.22.0 releases now, carrying this batch — the pre-release
`/kit-check` is §55.

## 55. The pre-0.22.0 `/kit-check` — run 2026-08-14; sixteen findings, all fixed
## in-session, and the theme is the same-session batch leaving its own derived
## statements stale

Full pass: the mechanical four in-session, the eleven reading passes fanned to
seven parallel agents, every agent reporting the violation it hunted alongside
its verdict. Six invariants clean outright (3, 5 near-clean, 6, 8, 9, 10 — inv 3
confirmed all 49 placeholders resolved and both new close-out files
placeholder-free). Sixteen findings across the rest, all fixed before this
section was written, and all but three caused by the last 48 hours' own batches:

- **inv 4** — the 0.22.0 transition note in `sdlc-update.md` named
  `{{CLOSE_OUT_CHECK_NOTE}}` literally; only `sdlc-setup.md` may carry `{{`.
- **inv 7** — the root README's exception count went stale exactly as it did at
  0.16.1 ("three exceptions" enumerating four, with the insertion scar); setup's
  exit-check parenthetical said "none of the three" over five out-of-scope
  artifacts; the CHANGELOG's backstop entry was `[adoption-only]` while the
  kit-owned `.sh` reaches adopters automatically → `[installable]`.
- **inv 11** — the LEDGER ITSELF miscounted the vendored set ("five files";
  seven files across five directories) — the denominator slip its own specimen
  warns about, fixed in ledger and command copy.
- **inv 12** — three adopter-facing citations in `tdd-guard-claude.template.py`
  (two unqualified `FEATURE_PLAN.md` refs, one bench file no adopter can
  resolve); the `change-simplify` sentence exposing a kit-internal deletion
  clock.
- **inv 13** — the new backstop had NO SEAT in either denominator list (ledger
  + `/kit-check` copy, whose "As of 0.21.0" stamp was also stale): the check
  was proven but invisible to the next pass — the precise defect the invariant
  exists for, caught pre-release this time.
- **inv 14** — the lens clock as first written into the installed
  `REVIEW_LENSES.md` recorded kit-internal state with an unreachable enforcing
  artifact; reworded to the field fact plus a durable-home rule (a lens finding
  carries its name into the backlog/fix record). Also: arm/disarm asymmetry in
  the template comment; the update path's missing two-direction reconcile for
  the backstop record.
- **inv 15** — three of a kind: the backstop's fire-first proof under-named its
  environment in both homes (now binds the operator's launcher, with the
  Claude-side pin exemption stated), and the checker note did not require the
  fire-proof itself to be recorded (now does, both homes).
- **inv 2** — the attribution clause was missing from the template's phase-end
  step (the mirror obligation: `/end-phase` enforced a rule the canonical file
  did not state), and the lens grammar had drifted (`file and line` dropped in
  both commands); one grammar now stated identically in all four homes.
- **inv 1** — two borderline hedges tightened (`pr-review-toolkit` "stays
  installed **where it is**"; "may be available" at phase end).

Sub-threshold notes recorded, not actioned: inv 3's four (formatter/package-
manager answers feed scaffolding but nothing records them; PROJECT_INDEX's
gotchas section has no placeholder to catch a skipped write), inv 11's
mutation-testing entry carrying documented divergence but no re-datable
verification date, inv 15's credential-clearing checks passing vacuously on a
machine that never held credentials, and inv 1's observation that the update
classifier's POSIX loop is unrunnable from Copilot's Windows shell tool (an
executability gap, not a stated fact — future work, not this release).

Proof suites re-run after the comment-touching fixes: guard dialect 33 cases +
12/12 mutations, close-out 21 + 15 cases + 16/16 mutations, all green. The
release is unblocked; 0.22.0 tags with this section in the tree.

## 56. The sixth field report triaged — the whole-project review of
## ai-news-dashboard: the contract-erosion class is real, and the tree says the
## mechanism is worse than the report's — 2026-08-15

Ingested verbatim as `FIELD_REPORT_2026-08-15.md`. Unlike the five before it this is
not an arc retro: it is a whole-project review of the second adopter (four merged
phases, Copilot CLI) against 0.22.0 main, filed explicitly as planning input, and it
prescribes its own discipline (§13 there: re-verify everything against both trees,
mark each finding measured / suspected / already-addressed, collapse symptoms to root
causes). That discipline was applied before this section was written — two
verification sweeps, one per tree, plus targeted git archaeology on the adopter.

### 56.1 The verdicts, finding by finding

**Report §2 — cross-phase product-contract erosion: MEASURED, mechanism corrected.**
All five Phase 01 ratifications stand in the adopter's `spec/PHASE_01_*.md` and no
later spec, retro, or backlog entry amends any of them: D6 (empty state shows last
refresh status), D23 (per-source `OK`/`WARN` panel with reason), D22 (detail view
with authors/tags and full sanitized content), the B-rows and acceptance checklist
restating them, and the application-owned URL/content safety rule. All five absences
confirmed in the current tree: `DashboardController` depends only on the three item
repositories, neither template carries any status element, the empty state is bare
`No news items yet`, the detail view shows no authors or tags, and
`NewsItem.summaryBasis` hard-truncates at 4,096 characters with no marker — so
"full sanitized feed content" is structurally unsatisfiable. The correction: the
report tells a Phase-02-rewrote-it-away story, but `git log -S "status"` over the
templates directory is empty for the repo's entire history — **the status panel
never rendered in any commit**. Phase 01 was accepted at halt 4 with at least two
checklist items unmet and no recorded deviation (the 2026-08-05 retro, the later
specs, and every backlog revision are silent). Then the 2026-08-06 external audit
filed the orphaned `SourceRefreshStatus` entity as a dead artifact, and Phase 03 S6
(`523844e`) closed that backlog entry **by deleting the entity and its repository** —
a cleanup that moved the tree further from the ratified spec, while `end-phase.md`'s
one prior-phase reach ("an entry that contradicts a ratified spec decision is a spec
conflict — halt 3") never fired, because it relies on the entry naming the conflict
and nothing in context knew D6/D23 existed. So the class has **two entry paths, not
one**: ratified-but-never-delivered surviving acceptance, and
delivered-then-rewritten. Both end identically — ratified behavior absent, every
gate, test, and review green, no owner decision recorded anywhere — and a fix must
sit where both paths pass through: phase planning and phase close, not slice
implementation.

**Report §3 — tests do not preserve old ratified behavior: MEASURED.** The dashboard
tests pin the Phase 02 surface thoroughly (empty-state text, cards, tags, batch
loading, pagination bounds) and nothing pins refresh status; `RefreshOutcome`
appears only in the JSON `POST /refresh` path's tests. Kit-side, the sweep found
**no mechanism at all** for durable regression obligations or test retirement:
"retire" occurs only about kit files, the disposal-intent lens is within-slice
(added-then-deleted in the same slice), and `change-verify`'s neighbouring-behavior
step is per-change, code-path-scoped. Same root as §2 — the missing input is the
obligation, not more tests.

**Report §4 — trust-boundary decay: MEASURED, both halves.** Adopter: feed-provided
URLs flow verbatim (`HackerNewsAdapter` takes `node.get("url")` as-is; the RSS path
checks only non-blank) into persistence and out through raw `th:href` in both
templates; the only scheme check in the repo is test infrastructure
(`TestIsolationConfig`). Phase 01's ratified "application-owned URL and content
safety checks" exists as Jsoup text-sanitization of bodies only — URLs are never
touched. Kit: the untrusted-input lens triggers only when a slice adds or changes an
ingress point, and `/plan-phase`'s trust-boundary interview and sweep are scoped to
*this phase's* behaviors; the per-phase spec's Trust Boundaries section is never
re-read by later phases. A consumer-side rewrite of stored hostile data triggers
nothing. Real gap, same shape as §2: a ratified constraint with no durable home.

**Report §5 — arc review is phase-complete, not regression-complete: MEASURED.**
`/end-phase` checks the arc against the current phase's exit criteria and takes the
acceptance checklist from the current phase's spec; its stated blind spot is
inter-slice seams, not inter-phase ones. Confirmed a design limitation, and the §2
specimen is its negative case. Same root; folds into Investigation A below.

**Report §6 — historical dead artifacts: MEASURED example, minimal disposition.**
`SourceRegistry.enabled` is persisted, seeded `true`, and has **no getter at all** —
no consumer is possible without recompiling the entity. The report's own test
("would STABILIZATION naturally surface it?") answers **no**: `/plan-phase` contains
zero STABILIZATION content, and stabilization work flows only from the deferred
backlog and the red-gate baseline — both write-once channels an unused column never
enters. Even the 2026-08-06 whole-tree audit missed this one while catching its two
siblings. But one harmless column is thin evidence for new mandatory machinery, and
the report agrees. Disposition: **no new sweep.** The load-bearing half joins
Investigation A instead — the `523844e` specimen shows the dangerous case is not the
artifact that lingers but the one that gets *deleted* without checking ratified
decisions; the deletion path is where the check belongs.

**Report §7 — owner comprehension visualization: PREMISE REFUTED.** The report
treats a "planned Understand Anything integration" as an existing commitment. It
does not exist: zero occurrences in this plan, the history file, or any document in
this repo. The underlying observation (a structural CHANGED/REMOVED footprint could
surface surprises prose hand-backs miss) is recorded here as **considered and held**
(§37.6's shape) — with the report's own caveat adopted as the reason: a visualizer
can expose a surprise, but the process still needs an authoritative statement of
what must be preserved, which is Investigation A's job. Resolved at the §56.3
ruling: the plan exists in a separate file outside this repo (owner statement,
2026-08-15); it stays held until after the improvement batches, then gets its own
triage against whatever that file actually says.

**Report §8 — human onboarding: MEASURED, small.** `/sdlc-setup` neither creates
nor checks a project README in either mode — New mode's scaffold list has no README
entry, Existing mode reads one only as analysis evidence, and the close-out never
asks. The adopter's only human-facing run instructions sit in PROJECT_INDEX's
environment-gotchas section. Real gap, deliberately lightweight fix: a minimal
human entry point (what the app is, how to run it, where the process docs live) —
links, never a second home for process truth.

**Report §9 — harness-specific enforcement: ALREADY ADDRESSED in substance.** The
report itself concedes the specific failures were absorbed (0.19–0.22: guard
dialects, split events, shell pins, spoken refusals, the ledger's no-signal rule).
Its residue — "define required harness semantics before adding a harness" — is what
the §31.12 probe protocol and the bench already do de facto. Recorded as a standing
gate rather than built: **no third harness (Cursor or otherwise) gets an adapter
until its semantics are benched against the report's §9 checklist** (discovery,
shell, hook payloads, failed-command observability, stop behavior, deny mechanism,
instruction loading, owner-typed observability, model routing, MCP). No work now;
no Cursor work is planned.

**Report §10 — process cost: ALREADY THE STANDING REGIME.** Field-arc clocks,
deletion candidates, attributed catches, trial-first enforcement — all live in the
clocks section above; the report explicitly endorses the direction and asks for
nothing new. Its one usable pressure — "recurring human friction is a cost, not
user error" — is already R4.6's writer plus the retro sweep. Nothing to do.

**Report §11 — the non-weaknesses: ADOPTED AS CONSTRAINTS.** Fresh context per
slice, one-phase-one-PR, TDD/mutation rigor, the whole-arc review's existence, the
five-halt model (no sixth), and harness delegation are all load-bearing and stay.
Every mechanism below is bound by them.

### 56.2 The root cause, and Investigation A's design brief

Report §§2–5 collapse to one sentence: **no artifact states what the product
currently does, so nothing downstream can be obligated to preserve it.** Phase specs
are per-phase deltas and historical decision records — correctly so; PROJECT_INDEX
is a dashboard and carries phase status, not behavior; and every process step reads
the current phase only. The kit already owns the fix's pattern: invariant 14 ("a
recorded value names its enforcing artifact") is exactly this rule at process
altitude. Investigation A is that invariant applied at product altitude.

Proposed shape, to be designed and pre-registered as its own batch (CONTRACT)
before any build — proposed, not ruled:

- **One new artifact** — a compact, surface-grouped statement of owner-ratified,
  externally observable product truths (the report's §2 sketch, re-derived), one
  line per behavior, each line naming its enforcing test or marked claim-only
  (inv 14's grammar). Phase specs remain the decision record; this becomes the one
  authoritative statement of *current* behavior — today no artifact holds that
  role, so this adds a source of truth without duplicating one.
- **Four touchpoints, all inside existing steps and halts:** `/end-phase` phase
  close reconciles the arc against it (new behaviors enter; behaviors the arc
  removed or left undelivered become explicit halt-4/halt-3 questions — the §2
  specimen's both entry paths die here); `/plan-phase` checks candidate behaviors
  against entries on the surfaces the phase touches, so a planned rewrite
  *encounters* what it must preserve; the whole-arc review gains the preserved-
  contract question for rewritten surfaces; and any deletion of a record-shaped
  artifact (the unconsumed-artifact lens's fix path) first checks the contract and
  ratified decisions (`523844e`'s lesson). Trust-boundary invariants ride in the
  same artifact as their own short section (Investigation B folded in — no
  parallel security-contract system), re-read by `/plan-phase` whenever a touched
  surface consumes data an earlier phase classified untrusted.
- **Test linkage, not test inflation:** entries pin behaviors at contract altitude;
  retiring a named test is a contract edit, and a contract edit is an owner
  decision through the existing halt-3 channel. No one-test-per-sentence rule.
- **Bounded by construction:** entries are current truths only — superseded lines
  are replaced, not accumulated; the artifact is read at phase boundaries, never
  per-slice, so context minimization at slice level is untouched.
- **Setup and update:** New mode instantiates it empty (grown at each phase
  close); Existing mode seeds it in the interview like every other spec fact —
  never inferred silently. `sdlc-update` carries the transition note.

**Value criterion, pre-registered now (the §5 trial-protocol rule):** the report's
§14 scenario, live. Seeding the adopter's contract must force D6/D22/D23 to become
either scheduled work or an explicit owner retirement — outcome B or C of §14,
where today's outcome is the unacceptable D. Then, across the next two field arcs,
any phase touching a contract surface must demonstrably encounter the relevant
entries before implementation (outcome A/B/C). The §16 audit clock applies from day
one: no confirmed catch after two field arcs makes the mechanism a deletion
candidate like any other rule.

### 56.3 Dispositions put to the owner

- **(a) Open CONTRACT as the next kit batch** — design pre-registered in the §52
  shape (design section → owner rulings → build), covering the artifact, the four
  touchpoints, and the §14 validation scenario. Recommended.
- **(b) Trust boundaries ride in the contract artifact** (Investigation B folded
  into A), not a parallel system. Recommended.
- **(c) Report §6:** no new dead-artifact sweep; the deletion-side check ships
  inside CONTRACT. Recommended.
- **(d) Report §7:** held unless the owner names where the "Understand Anything"
  plan lives — nothing in this repo does.
- **(e) README:** approve as its own small batch (a `README.template.md` +
  New-mode scaffold entry + Existing-mode offer), independent of CONTRACT.
  Recommended, after CONTRACT.
- **(f) Adopter-side filings owed** (their backlog is the canonical record, the
  2026-08-06 convention): the URL-scheme gap (report §4 — a real, current
  rendering path for feed-controlled `href`s), the D6/D22/D23 absences (which for
  them are halt-3 spec conflicts, not mere backlog entries), and
  `SourceRegistry.enabled`. An adopter-session action, with each claim re-verified
  at filing time; it would also make their next STABILIZATION arc the CONTRACT
  seed case.

**Ruled 2026-08-15 — all six taken as recommended**, with (d) resolved rather than
held blind: the visualization plan lives in a separate file outside this repo and is
addressed after the improvement batches (the §56.1 entry records it). Order of work:
CONTRACT (design §57, then build on its rulings), then the README batch (e), with
the adopter filing session (f) scheduled against their STABILIZATION arc so the
contract seed case and the filings land together.

## 57. CONTRACT opened — the product-contract mechanism designed: one bounded
## statement of current truths, four touchpoints inside existing halts,
## pre-registered before any build — 2026-08-15

§56.3's rulings opened this batch. What follows is the design, proposed not
built: the owner rules on 57.6 before anything is written into the kit (§37.7's
rule), and the value criterion stands as pre-registered in §56.2, restated
operationally in 57.5. The §11 constraints from the report bind throughout:
context minimization per slice, five halts and no sixth, phase specs stay
historical decision records, one authoritative source per fact.

### 57.1 The artifact

`spec/PRODUCT_CONTRACT.md`, instantiated from
`templates/PRODUCT_CONTRACT.template.md` — placeholder-free (headers and inline
guidance only), so inv 3's placeholder set is untouched. Structure: one section
per user-facing surface (the report §2 sketch's shape, re-derived from the
verified evidence), one line per behavior, each line carrying inv 14's grammar
at product altitude:

    - <externally observable truth, one line> (P<NN> D<M>) —
      pinned: <test or mechanical check> | claim-only (<date>)

The decision pointer (`P01 D23`) keeps phase specs the sole decision record; the
contract states only what is currently true and ratified. A superseding decision
replaces the line and the superseding phase spec records why; a retirement
deletes it, same rule. History lives in specs, current truth lives here — a role
no artifact holds today (§56.2's finding), so this adds a source of truth
without duplicating one. A closing `## Trust boundaries` section carries
high-consequence invariants (data classifications, scheme/rendering policies,
authority rules) in the same grammar. Bounded by construction: current truths
only, contract altitude only — a truth a user could observe or an invariant the
owner ratified, never a restating of specs sentence-by-sentence — and read at
phase boundaries, never per-slice.

### 57.2 The four touchpoints — existing steps, existing halts

1. **`/plan-phase` — the contract pass.** Read the contract whole (it is
   bounded); list entries on surfaces the candidate phase touches; carry them
   into the phase spec under a new `## Preserved behaviors` section of the
   embedded spec template. Slices then inherit them from the current phase spec,
   so `/next-slice` and the context-minimization rule are untouched. An entry
   the phase would remove or alter is put to the owner at the phase-scope halt
   (halt 1) or as a design question (halt 3) — never decided by the plan. The
   existing trust-boundary sweep additionally re-reads the contract's trust
   section whenever a touched surface consumes data an earlier phase classified
   untrusted — the consumer-side blind spot §56.1's §4 names.
2. **`/end-phase` — per-item acceptance verdicts (halt 4).** Every acceptance-
   checklist item is recorded met or owner-dispositioned: deferred (backlog
   entry, does not enter the contract) or dropped (ratified in the spec). An
   unmet item can no longer pass silently — the never-delivered path (Phase
   01's D6/D23) dies at its source. Not a sixth halt: this sharpens what halt 4
   already is, and the verdicts land in the phase spec's checklist itself.
3. **`/end-phase` — the contract reconcile and the preserved-contract
   question.** After acceptance, met behaviors enter or update the contract
   with their pinning tests named (or claim-only, dated) — the inv 14 reconcile,
   performed in the same pass that writes the record. The whole-arc review asks,
   for every surface the arc rewrote, whether that surface's contract entries
   still hold: the named pins still exist and ran green in the arc's gate
   (environment named per inv 15 — the gate run, not a claim). Preserved
   behaviors the arc left unimplemented are checklist items like any other and
   meet touchpoint 2.
4. **The deletion path.** The unconsumed-artifact lens gains one rule on its fix
   path: before a record-shaped artifact is deleted as dead, search the contract
   and the ratifying specs for it — a hit is a spec conflict (halt 3), not a
   cleanup (`523844e` is the specimen). The disposal-intent lens gains the
   mirror clause: deleting, skipping, or gutting a test the contract names as a
   pin is a contract edit, and a contract edit is an owner decision.

### 57.3 Setup, update, and the adoption seam

New mode instantiates the template beside the other spec files; it grows at each
phase close. Existing mode and `/sdlc-update` seed it per owner decision (b)
below. `sdlc-update.md` and the root README's update section carry the same
transition note (inv 8); the install list, both file trees, and the ownership
tables gain the template's row (inv 5, 7, 9); `COPILOT.md` needs no new mapping
row — spec files are CLI-neutral.

### 57.4 Cost named up front

Files: new `templates/PRODUCT_CONTRACT.template.md`; `SDLC.template.md` (the
canonical statements — the artifact's role, the reconcile, per-item verdicts,
the deletion rule; inv 2's both-sides rule covers every command mirror below);
`commands/plan-phase.md` (contract pass + the spec template's `## Preserved
behaviors`); `commands/end-phase.md` (halt-4 verdicts, reconcile step,
arc-review question); `reference/REVIEW_LENSES.md` (two lens clauses);
`commands/sdlc-setup.md`; `commands/sdlc-update.md` + root README update
section; both README trees; CHANGELOG; manifest regenerated same-commit
(inv 10). The reconcile and the deletion-path search are checks: each joins
inv 13's denominator sentence in the same batch with a stated negative case.
Everything new enters the §16 audit clock, counted in field arcs.

### 57.5 Value criterion, operational — and the clock

Unchanged from §56.2: (1) seeding the adopter's contract must force D6/D22/D23
to become scheduled work or an explicit owner retirement — report §14's outcome
B or C, where today's outcome is the unacceptable D; (2) across the next two
field arcs, a phase touching a contract surface demonstrably encounters the
relevant entries before implementation (outcome A, B, or C). The §16 clock runs
from the first arc under the mechanism; a contract pass with no confirmed catch
after two field arcs is a deletion candidate like any other rule.

### 57.6 Owner decisions owed before the build

- **(a) Home and name:** `spec/PRODUCT_CONTRACT.md` from its own template
  (recommended — PROJECT_INDEX stays a bounded dashboard; the contract is
  slow-growing and load-bearing), or a PROJECT_INDEX section.
- **(b) Existing-adoption seeding:** seed empty with a scaffolded note — grown
  at the next phase close, with a one-time backfill offered as that close's
  first reconcile (recommended — no invented facts, cost lands at a halt that
  already exists), or a full backfill interview at update/setup time.
- **(c) Per-item acceptance verdicts at halt 4:** approve as designed
  (recommended — it is the existing halt sharpened, and the §2 specimen's first
  entry path closes nowhere else).

**All three taken as recommended, 2026-08-15** — home is
`spec/PRODUCT_CONTRACT.md` from its own template; existing adoptions seed empty
with the one-time backfill offered at their next phase-close reconcile; halt 4
gains per-item verdicts. This section is committed before the build (§31.9's
pre-registration-by-commit-ordering precedent); the edit map below is derived
mechanically at build time per §4a, with §57.4 as the floor, not the list.

### 57.7 Built — same day, all three rulings applied as taken

The edit map, derived mechanically at build time (§4a) — §57.4's floor held, plus
two walkthrough touches it had not named (`sdlc-kit-process-flow.md`'s sweep count
and phase-end steps) and the `CLAUDE.template.md` spec-loading row:

- **New:** `templates/PRODUCT_CONTRACT.template.md` — placeholder-free, seeds
  empty, entry grammar and trust-boundaries section per 57.1; inv 3's set
  unchanged (census re-run: `{{` hits in `sdlc-setup.md` only).
- **Canonical:** `SDLC.template.md` gains the *Product contract* section (read
  boundaries, write rule, retirement-only-by-ratification, pinned-test rule,
  deletion rule, mid-flight backfill) plus its five mirrors: phase-start sweep
  list and spec contents, halt-4 per-item verdicts, arc-review
  preserved-contract check, bookkeeping reconcile, slice-loop trigger line
  (inv 2, both sides in the same batch).
- **Commands:** `plan-phase.md` (preserved-contract sweep with the
  consumer-side trust re-read; spec template's *Preserved Behaviors*),
  `end-phase.md` (halt-4 verdicts with the field specimen cited; the
  preserved-contract check with its stated negative case — a renamed-away pin
  must flag; the reconcile bullet with its own — an entry naming a test the
  tree does not hold fails it; the one-time backfill offer, decline recorded
  with date), `end-slice.md` §4 trigger summary.
- **Lenses:** the unconsumed artifact gains rule 4 (the fix path searches the
  contract before deletion — negative case: a name the contract does contain
  must hit; `523844e` cited as specimen); the disposal-intent trigger and
  rule 4 cover contract-pinned tests.
- **Seams:** setup instantiates the contract in both modes (Existing mode
  seeds empty by design — backfill is `/end-phase`'s, never setup's);
  `sdlc-update.md` + root README carry the mirrored 0.23.0 transition note
  (inv 8); both README trees updated (inv 5/9, the bundle's verbatim count is
  now seven); CHANGELOG Unreleased; inv 13's denominator extended in ledger
  and `/kit-check` copy (stamp moved to 0.23.0); `COPILOT.md` needed nothing —
  its spec row is the `spec/*.md` glob.
- **Manifest:** regenerated from staged content, discrimination proven —
  exactly the nine edited bundle files changed hash plus the one new entry,
  nothing else; entry count 40 = `git ls-files sdlc-kit` − 1; `sha256sum -c`
  green in the working tree (the release workflow's own check).

No step renumbering anywhere — every insertion was designed into an existing
step's body, so no project notes go stale this release. Unreleased: the full
`/kit-check` runs pre-release per the plan's own rule, and release timing is
the owner's. The §16 clock on the whole mechanism starts with the first field
arc that runs under it; the adopter's pending STABILIZATION arc is the seed
case (§56.3 (f) — the filing session and contract seeding land together).

## 58. The pre-0.23.0 `/kit-check` — run 2026-08-15 on the CONTRACT batch:
## sixteen findings, all fixed in-session, one refuted — and the headline is the
## batch's own edit decapitating the coverage-floor bullet

Full pass, §55's shape: the mechanical four in-session (inv 10 — 40 hashes match
committed content, 40 = ls-files − 1; inv 4 — `{{` in `sdlc-setup.md` only, exit
check names its exact scope; inv 9 — both new files in the tree, no deletions
since the §55 pass; inv 6 — 84 refs, all 23 in batch-touched files verified, no
renumbering), the eleven reading passes fanned to seven parallel agents, each
reporting the violation it hunted. Clean outright: inv 3 (49/49 placeholders
resolved semantically — the denominator has grown from B0's 32; the new template
confirmed placeholder-free), inv 11 (7 vendored files / 5 directories, no
divergence introduced, kit-written never described as vendored). Passes with
findings: 1, 5, 7, 12. Fails, fixed: 2, 13, 14, 15.

**The headline (inv 2/13/14, blocking):** the CONTRACT build's reconcile edit
replaced the line it anchored on — `- **Coverage floor — bump the enforcement,
then reconcile:** if the coverage measured` — without re-emitting it, leaving the
ratchet's ~23 lines (two-homes assertion, prove-it-fires proof) headless and
unconditional inside the new bullet. The step the kit's own inv-14 specimen is
about was itself un-stepped by the batch that cited it. Restored, with the §55
lesson re-sharpened: the same-session batch's wreckage is exactly what the
pre-release pass exists to catch, and it caught the same class twice running.

**The design gaps in the new text, all fixed in both homes (inv 14/15):**
`claim-only` defined where introduced (the explicit unenforced state — halt-4
evidence only, never reported clean, re-presented at each touching reconcile);
the check/reconcile population aligned to the sweep's (**touched**, not rewrote —
the narrowing was unstated and read-only consumer surfaces are where the trust
rationale says the risk lives); the pin predicate sharpened (**itself passed**,
not gate-green — a pin skipped or failing inside a recorded red baseline is a
finding); the deletion-path search got its method (entries are behavior prose,
so an identifier grep is the miss — read the bounded contract whole for the
artifact's surface, say what was read, *verify the denominator* applies); and
the three-site contradiction between the slice-level pin trigger and
"read at phase boundaries only" resolved by a stated narrow exception (the
disposal-intent lens opens the contract only when a test was deleted, skipped,
or gutted — *Preserved Behaviors* is a strict subset, so pointing the trigger
there would blind it to untouched-surface pins), with the absence branch added
(a project predating the file says so rather than reporting `no lens
triggered`). The deletion rule now also names its second caller — a cleanup
slice acting on a backlog entry — and `next-slice.md`'s re-derivation carries
the search, closing the reverse-direction gap (the rule's own specimen was a
stabilization slice no arc lens ever saw).

**The rest:** inv 1 — the pin trigger's missing absence clause (fixed above);
inv 5 — same contradiction from the pointer side, plus two pre-existing citation
notes recorded, not actioned; inv 7 — the bundle README's kit-owned list omitted
`.github/agents/explore.agent.md` (pre-existing; added); inv 12 — the shipped
checker's bare-flagging comment gated on the kit's own arming clock ("kit
FEATURE_PLAN 52.2…"), converted to the plain field fact per §55's precedent;
inv 13 — the retro's spec-claims-against-the-tree sweep was on neither
denominator list (added to ledger and command copy, which also re-aligned their
one wording divergence); inv 3's mirror image — the exit check named the guard's
`.sh` dialect but not the instantiated `.py`, so a Claude-only guard acceptance
shipped three placeholders no grep covered (per-dialect scope now stated); and
`sdlc-update.md`'s exhaustive write clause gained the contract file as its
second stated exception. One reported finding refuted on verification: the
"backslash path" in `REVIEW_LENSES.md` does not exist in the tree — the
reporter's own rendering.

Sub-threshold notes recorded, not actioned: the *Coverage floor* citation
resolves to a bold lead-in rather than a heading (self-consistent house form);
setup's closing handoff names a kit-folder path with the durable fallback beside
it; the preserved-contract check's evidence predates the arc's post-batch gate
(the reconcile re-checks pin-exists, not pin-green); both new checks state
negative cases no step schedules (consistent with several standing checks); the
met-verdict → entry direction has no second home to drift; inv 3's standing
sub-threshold set unchanged.

Proof suite re-run after the checker's comment fix: 21 unit + 15 stop cases, 16
mutations all caught. Manifest regenerated, discrimination proven — exactly the
eleven fix-touched files changed hash. The release is unblocked; 0.23.0 tags
with this section in the tree.

## 59. CONTEXT — two pre-release evaluations owner-directed 2026-08-15, both
## grounded against the adopter trees, shipped into the untagged 0.23.0: the
## index gets an exit path, the SDLC file gets a Records section

The owner asked two questions before tagging: does PROJECT_INDEX need a
retire-to-history rule, and is the kit's installed markdown doing smart context
engineering. Both answered by measurement, not reading: TFit's index
(kit 0.11.0) is 143.6 KB / 1,820 lines with the Deferred backlog at 1,257 lines
(69%) — read by every fresh session, ~36k tokens of bookkeeping before any work
— while ai-news-dashboard (0.22.0) sits at 13.7 KB after four phases: the
0.22.0-era discipline prose flattens the curve but nothing removes a closed
item, so the curve is the same. Root cause ruled: growing sections gain entries
at every slice close and closed items have no destination — the one archival
rule (`/end-phase` → phase spec) targets per-slice write-ups, and a done
backlog entry belongs to no phase spec. On the second question the layering
verified sound (instantiation strips template comments — measured zero in both
adopters; skills expose frontmatter only; REVIEW_LENSES trigger-gated) with one
structural defect: every daily command reads a handful of one-line facts out of
`spec/SDLC.md` (gate commands ~l.120, baseline l.128, floor l.160, checker note
l.267, model policy l.305 pre-restructure), so "read the baseline" loads the
whole 676-line file — ~8–10k tokens per command invocation for five lines of
record. Third finding, smaller: `/next-slice` reads the phase spec whole every
slice and the kit said nothing about spec size (TFit Phase 06: 172.8 KB).

Shipped as three deliverables, one recommendation explicitly held. (1) The
retirement rule: closed items only (done/dropped backlog entries, friction
lines `absorbed` >1 phase, verified-fixed gotchas) move verbatim at `/end-phase`
post-merge bookkeeping to `spec/PROJECT_INDEX_HISTORY.md` — single file over
the owner-floated dated-files folder, mirroring the kit's own
FEATURE_PLAN → FEATURE_PLAN_HISTORY precedent (numbering preserved, one
load-table row), dated sections per close giving both shapes at once. Open
items never retire. Denominator rulings taken with the rule (the lineage's own
lesson — a retirement splits a population): `/sdlc-retro`'s orient step now
reads the history file for the window; the deletion-rule search and the
unactioned sweep verified unaffected (they read contract/specs and `open`
lines respectively). (2) The Records section: `SDLC.template.md` restructured
so every per-project value (scope, gate commands, baseline + single-place
sentence, coverage floor, CI line, hook/environment, the three notes, model
policy as a `###` under it) sits in one bounded leading section; doctrine
unchanged below under its old headings (*The Gate*, *Gate baseline*,
*Coverage floor* — the latter promoted from bold lead-in to real heading,
resolving §58's sub-threshold citation note). Executed as a move-the-doctrine
restructure so the three high-density instantiation comments never left their
lines. The four daily commands, retro, setup (model-policy pointer), and
GATE_RECIPES point at *Records*; pointers degrade soft on an unfolded spec
(same lines, old positions — the 0.15.0 disagreement direction, stated in the
transition note). (3) `/plan-phase` step 5 + phase-start step 3: the spec stays
lean enough to read whole per slice; bulk research to a linked appendix file
with its own spec-loading row. Held: the template↔command dedup (the slice
loop's ~40-line review paragraph exists in both homes) — real, but it thins
the canon invariant 2 arbitrates by, and it is a batch of its own if ever;
recorded here so the decision is a ruling, not an omission. Transition notes
extended in both mirrored homes (`sdlc-update.md` 0.23.0 bullet + root README):
the Records fold MOVES recorded values verbatim, never re-derives; the history
file is `/end-phase`'s to create; `CLAUDE.md`'s table diff arrives by hand.
CHANGELOG's Unreleased now carries two labeled batches (CONTRACT, CONTEXT).
Manifest regenerated same-commit. 0.23.0 tags with both batches.

## 60. The second pre-0.23.0 `/kit-check` — run 2026-08-15 on the CONTEXT batch:
## the pass catches the batch's own §58-class regression a third time running,
## and the retirement rule is redesigned on four of its findings

Full pass, §58's shape: the mechanical four in-session (inv 10 — 40 hashes match
committed content, 40 = ls-files − 1; inv 4 — `{{` in `sdlc-setup.md` only (51),
exit check names its exact scope; inv 6 — 83 refs, multiset byte-identical to the
§58-verified state, zero renumbering (§58's "84" was a case-insensitive count);
inv 9 — all 68 tracked files enumerated, one stale annotation), the eleven
reading passes fanned to seven parallel agents. Clean outright: inv 7 (every
derived mapping statement verified, both classifiers, both denominators), inv 11
(seven vendored files all R100-only since verification; kit-written never
described as vendored; notices exact), inv 3 (census 49, byte-identical across
the commit, 49/49 resolved). Passes with findings: 1, 5, 8, 9, 12, 15. Fails,
fixed: 2, 13, 14.

**The headline (inv 2, blocking):** the retirement bullet's edit replaced the
line it anchored on — `- Trim/align the phase spec…` — without re-emitting it,
leaving phase-end's spec-cleanup step canonical in the template and executed
nowhere. Third consecutive batch caught replacing its own anchor (§55, §58, now
§59's edit); restored. **The design findings (inv 13/14/15, the retirement rule
rebuilt on them):** the "done or dropped" predicate read a marker no step wrote
— the backlog presentation now records each verdict on the entry line (`— done
(<fix commit>)` / `— dropped (owner, <date>)`) and retirement keys on the
marker; Environment gotchas were claimed as a growing section while marked
*bounded* with their own delete-when-fixed rule — dropped from the population,
which now names exactly the two growing record sections; "open items never
move" was an assertion nothing could observe — the step now re-reads what it
moved and pulls back any entry lacking its marker, the visible failure, added
to inv 13's denominator in both homes; the retro's history read was
window-scoped while repeat counts are cross-phase — rescoped to all sections.
**The Records preamble overclaimed** ("every value" — while `{{RUN_COMMAND}}`,
`{{DEPLOY_NOTE}}`, `{{ACCEPTANCE_SURFACE}}`, `{{MAIN_BRANCH}}`, kit version
legitimately live at the steps that use them): scoped honestly in all four
homes (template preamble, CLAUDE row, both transition notes), with the
stay-put values named where they stay. **Inv 1 on the new text:** the "only
trigger" sentence asserted the adopter's CLAUDE.md content — now a
check-and-add step in the same docs commit; the `backlog #N` rationale assumed
numbering the template never produces — softened to any-numbering-preserved;
"installed by /sdlc-setup" (false for updated projects) → "installed at" ×5.
**Pre-existing findings fixed the same session:** six stale "gate section"
pointers → *Records* (setup ×2, GATE_RECIPES ×2, template, end-slice — the
end-slice one a write target aimed at the value-free doctrine section);
"(Phase, START HERE, the gate baseline)" named an index section the template
forbids; the archive bullet's "which already exists" false for STABILIZATION
arcs; REVIEW_LENSES' deletion-path search was the one contract caller with no
absence clause; PROJECT_INDEX's coverage-floor tri-home line not widened for
build-file enforcers; the retro's citation enumeration missing
`spec/PRODUCT_CONTRACT.md`; the mirror homes' 0.23.0 notes diverging on five
facts (aligned, README side); README step-5 enumeration missing the history
file; the tree's "§1–§30" → "§1–§51"; and the inv-12 purity sweep's seven
pre-existing kit-development leaks in shipped files — `kit FEATURE_PLAN`
citations in `tdd-guard-claude.template.py` (×3), `close-out.template.sh`
(×2, incl. the §52.2 arming clock — now "log-only by design on every
install"), `GATE_RECIPES` §50, the "kit's own field bar" clauses (setup,
GATE_RECIPES), and Dungeon Daddy named in SKILLS.md — all converted to plain
field facts per §55's precedent. Sub-threshold, recorded not actioned: setup's
kit-folder SKILLS.md pointer (§58's standing note), the floor comment's
phrasing divergence from its doctrine (substance agrees), sdlc-update's
classifier naming no shell (POSIX assumed — real, larger than this pass), the
2,400-line vs 1,820-line history figures (different snapshots, both real).
One agent finding refuted in triage: extending the deletion-rule search to the
history file — the search's population is the contract and ratifying specs,
which retirement never touches; the template's parenthetical naming it was the
defect and is gone. Proof suites re-run after the two hook-template comment
fixes; manifest regenerated, discrimination proven. 0.23.0 tags with §59 and
this section in the tree.

## 61. PIN opened — the Claude hook-pin finding: `"shell": "bash"` hooks never
## fire on Claude Code 2.1.231, the TFit gate hook was silently inert, and the
## Claude dialect gets the 0.18.0 launcher split — 2026-08-15

Owner-directed 2026-08-15, same day as the finding ("I do want to address any
Claude Code friction in the next kit release"), during the TFit 0.11.0 → 0.23.0
update (their PR #17, merged 0ae7005 with CI green).

### 61.1 The finding, with routes named

Instantiating the 0.23.0 `settings.template.json` on TFit, the new Stop backstop
block never wrote a log line while the guard's Stop block (a shell-neutral
`python …` launcher) fired in the same sessions. Bench-isolated on a scratch repo,
Claude Code 2.1.231, Windows, headless (`claude -p`) route, two probes:

- **Stop:** a `"shell": "bash"` hook wrote nothing; an unpinned twin fired.
- **PostToolUse:** same split — the pinned probe never ran, the unpinned
  `sh -c` twin fired, `shutil.which('sh')` from the hook shell resolved
  `C:\DevelopmentTools\Git\usr\bin\sh.EXE`, and stdin delivered the payload
  (636 bytes measured).

Consequence on the adopter: their edit-time gate hook — pinned `"shell": "bash"`
since adoption, per the then-current template — **had been silently inert**, with
no way to say since when: a pinned hook that never runs produces no error, no log,
and no feedback, which is the 0.16.0 silent-failure shape recurring one layer up,
in the dispatch layer no hook body can see. Their `spec/SDLC.md` hook-environment
note and Kit friction log carry the field record; every TFit hook now runs
launcher-neutral (logic in `.github/hooks/`, bare `sh <script>` / `python
<script>` command lines, no `shell` key), and under that wiring every proof
passed on the real dispatch route — gate framed exit-2 on a deliberate lint
error, ledger line read back from a real `Skill` dispatch, backstop and guard
stop lines from real session stops.

**The contradiction to reconcile honestly:** `reference/GATE_RECIPES.md` records
the pin as *"load-bearing and measured (2026-08-13: the pin holds on `Stop`, runs
Git Bash … delivers the payload on stdin)"*, and the 2026-08-14 deny ramp
exercised that block live. Both statements can be true: the 08-13/08-14 bench ran
the interactive route, the 08-15 bench ran headless — or the CLI moved underneath
(2.1.231 measured on 08-15; the bench version was not recorded, which is itself a
finding for the bench discipline). The batch does not need the tiebreak: the fix
is route-independent, and the recipe's claims get re-stated as two dated
measurements with their routes named (inv 15's form) instead of one
"measured, holds".

### 61.2 The design, pre-registered — the 0.18.0 split, applied to the dialect
### that skipped it

The kit already learned this lesson on the Copilot side (0.18.0: "bare launcher
lines in JSON, logic in script files that never cross the boundary") and the
Claude guard dialect already ships it (`python <file> <mode>`, chosen in §50
"the shell being unknowable"). The gate hook, ledger block, and stop backstop
are the three Claude-side bodies that still depend on the pin. The batch:

1. **`templates/claude-gate.template.sh`** (new) — the gate-hook body, verbatim
   from today's `settings.template.json` command string, carrying
   `{{SOURCE_GLOB}}`, `{{HOOK_LINT_CMD}}`, `{{HOOK_TYPECHECK_BLOCK}}` →
   installed as project-owned `.github/hooks/sdlc-gate-claude.sh`;
   `settings.template.json`'s block becomes the bare launcher
   `sh .github/hooks/sdlc-gate-claude.sh` (`{{HOOK_STATUS_MESSAGE}}` stays in
   the JSON).
2. **`templates/skill-ledger-claude.template.sh`** (new, no placeholders) — the
   ledger body → `.github/hooks/sdlc-skill-ledger.sh`, launcher
   `sh .github/hooks/sdlc-skill-ledger.sh`; same offer/decline handling as
   today (setup removes the block on decline; the script is not installed on a
   decline).
3. **The Stop backstop block** — inline rewrap, no new file (the body takes no
   project values): `sh -c "if [ -d .git ] && [ -f
   .github/hooks/sdlc-close-out.sh ]; then sh .github/hooks/sdlc-close-out.sh
   stop-check; fi"`. Field-proven at TFit in exactly this form.
4. **All three `"shell"` keys deleted** from `settings.template.json`; the proof
   suite pins the launcher lines bare (the 0.18.0 "cannot be silently
   re-cleverified" discipline), and `tools/gate-hook-check.py` reads the Claude
   body from its new template home.
5. **`GATE_RECIPES.md`**: the pin claims at the backstop wiring, the ledger
   Claude paragraph, and the hook-environment section are re-stated as dated
   per-route measurements (08-13/14 interactive-bench, 08-15 headless 2.1.231);
   the hook-environment probe gains the dispatch check — a pinned-vs-unpinned
   probe pair, since a hook that never fires is invisible to every body-level
   probe the recipe has; bench runs record the CLI version from now on.
6. **`sdlc-setup.md`** step 6: instantiate/copy the new script(s) per CLI;
   install-list, README file trees, MANIFEST, THIRD_PARTY_NOTICES untouched
   otherwise; placeholder census moves with the body (inv 4: the three hook
   placeholders' template home changes; GATE_RECIPES documents them — keep in
   step).
7. **`sdlc-update.md` + root README** (mirrored, the two-statement rule): the
   0.24.0 transition note — `.claude/settings.json` is project-owned, so
   existing Claude adoptions get the rewire only by hand: three blocks
   re-wired, two script files arriving, and the plain consequence stated: until
   they land, on any CLI version/route where the pin does not fire, the gate
   hook, ledger, and backstop have never been running. TFit already carries the
   shape (field-proven 2026-08-15); ai-news is Copilot-side and unaffected.

Everything new enters the §16 audit clock, counted in field arcs, as ever.

### 61.3 Owner decisions owed before the build

- **(a) The split shape.** Recommended: script files for the two bodies with
  content (gate, ledger) + inline `sh -c` for the value-free backstop — the
  0.18.0 precedent, and byte-for-byte what TFit now runs. Alternative: inline
  `sh -c` wrapping for all three (no new files, but the gate body carries both
  quote types and the wrap is exactly the "clever quoting" the 0.18.0 suite
  pins against).
- **(b) The interactive-route re-measure.** The 08-13 claim may be
  route-specific. Not blocking (the new wiring works on both measured routes),
  but a two-minute owner-shell check — one interactive session in the bench
  repo with a pinned probe, read the marker — would settle whether the pin
  regressed with a CLI version or never held headless. Recommended: run it
  once before the release notes state the reconciliation.

### 61.4 Rulings and the build — same day: both recommendations approved, the
### batch built, and the proof tool's own decay caught in the doing

Owner rulings 2026-08-15: **(a) the split shape as recommended** (script files for
the gate and ledger bodies, inline `sh -c` for the value-free backstop); **(b) the
interactive re-measure as recommended** — one owner-shell probe run, owed before
the release notes state the reconciliation; the bench sits ready (below).

Built the same day, per §61.2, all seven items: the two new templates
(`claude-gate.template.sh` carrying the three hook placeholders,
`skill-ledger-claude.template.sh` value-free), `settings.template.json` down to
bare launchers with zero `"shell"` keys, GATE_RECIPES re-stated per-route with the
probe's new item 4 (the dispatch check: a pinned-vs-unpinned probe pair, markers
read back, CLI version recorded from now on), setup's per-CLI pair install +
widened exit-check scope, the mirrored 0.24.0 transition notes (update command +
root README, with the 0.22.0 notes' pin sentence pointed forward — the
0.16.0→0.18.0 crossing precedent), COPILOT.md's three mapping rows, both READMEs'
trees (root: two new template rows; bundle: verbatim-copy count 7→8, ownership
sentence naming the new pair), MANIFEST regenerated (42 entries, 42/42 verified,
python-hashed — the Git Bash `*`-prefix trap sidestepped again).

**The build's own catch (inv 13 class):** `tools/gate-hook-check.py`'s Claude
suite read `PostToolUse[0]` — an index 0.21.0's guard blocks silently re-pointed
at the observe-test launcher, so from 0.21.0 until today the suite passed while
driving the wrong block and **the Claude gate hook was unproven** — the software
twin of the field finding (a proof that certifies the wrong artifact is a hook
that never fires, one meta-level up). The suite now locates every block by
matcher, reads the body from the new template home, and pins the bare-launcher
and no-`"shell"`-key properties; run after the change: both dialects green under
both parsers, wiring cases included.

Adopter state: TFit already carries the exact shipped shape (field-proven at
their update — the wiring this batch canonizes); ai-news is Copilot-side and
unaffected. Release: the CHANGELOG entry is written; the tag waits on the owner's
(b) probe and the pre-release `/kit-check`. The probe bench is staged at the
scratch `stopbench` repo — a pinned Stop hook and an unpinned twin, each writing
a marker — and the owner's two-minute part is: open Claude Code interactively in
that directory, send one message, exit, and hand back the marker listing.

### 61.5 The (b) probe run — the pin is dead on the interactive route too, and
### the verdict is version drift, 2026-08-15

The owner delegated the interactive re-measure to the session; it ran as a driven
interactive TUI (winpty `-Xallow-non-tty`, real console, the trust dialog and
welcome screen observed — not headless `-p`). Result: on a real turn's Stop, the
unpinned probe wrote its marker and the pinned probe did not — **and the capture
showed v2.1.233, the CLI having auto-updated between the morning's headless bench
(2.1.231) and the afternoon's interactive one.** So the 2026-08-13 "pin holds"
measurement was version drift, not a route artifact: the pin is dead on both
routes on current versions, and a dispatch behavior the config depended on moved
underneath an auto-updating CLI silently — twice-in-one-day version churn being
its own exhibit for the probe's new record-the-CLI-version rule. All four hedged
homes sharpened to the verdict (GATE_RECIPES ×3 + probe item 4, setup's
fire-proof clause, the update note, the README mirror, the CHANGELOG preamble).
Remaining before the tag: the pre-release `/kit-check`.

### 61.6 The pre-0.24.0 `/kit-check` — run 2026-08-15 on the PIN batch: the
### mechanical four plus eleven reading passes fanned to seven agents; ten
### findings, all fixed in-session, and the theme is §58's a third time with a
### new twist — the batch left its own ledger stale

Mechanical: inv 9 clean (70 tracked, all covered); inv 6 step-ref multiset
byte-identical to the 0.23.0-verified state, semantic read clean (84 refs); inv 4
one FAIL — the 0.24.0 transition note wrote a literal `{{HOOK_ENVIRONMENT}}` into
the installed `sdlc-update.md` (fixed; and the fix was then eaten by a `git stash`
the inv-6 check itself ran and never popped — caught because the census was re-run
after the manifest regen, re-fixed, stash dropped); inv 10 one FAIL — the §61.5
commit edited three bundle files without regenerating the manifest (regenerated;
42/42, discrimination shown on exactly the edited files). Clean outright: inv 1
(the PIN text the best-behaved: every claim dated and versioned), inv 3 (49/49
placeholders, the moved trio's resolver and exit-check both moved with them), inv
5 (377 pointers, 0 dangling), inv 8, inv 9, inv 11 (all seven vendored R100-only).

**Inv 7 FAIL (three findings, one lineage):** the batch updated the bundle README,
COPILOT.md, and the file trees but not the two ownership tables (both homes'
project rows now name `sdlc-gate-claude.sh` and `sdlc-skill-ledger.sh`), the
"unlike its two `.sh` neighbors" claims (three homes reworded — the checker is now
"the one `.sh` the kit owns"), or root CLAUDE.md's flow diagram (Claude column
rebuilt, and its universal `.claude/settings.json` line scoped per-CLI — the
pre-existing note fixed in passing). **Inv 13 FAIL:** the dispatch check is a new
check and the ledger's denominator sentence did not name it — extended in both
homes (ledger + kit-check.md, now "as of 0.24.0"), the invariant's own named
failure mode, caught by its own rule. **Inv 14 FAIL (two):** the probe's new
records had no writer — setup's `{{HOOK_ENVIRONMENT}}` enumeration gains the
dispatch verdict and the CLI version with its source named (the CLI's own version
output), and the template's preamble now names all six record fields; the
`{{SKILL_LEDGER_NOTE}}` comment named half the Claude artifact — now the
block-plus-script pair with the why (launcher without script errors; script
without block never fires). **Inv 12 (one):** the claude-gate template header
named `tools/gate-hook-check.py` — the first kit-repo `tools/` path ever in a
shipped file — converted to the GATE_RECIPES generic form. **Inv 15 (four
minor):** the batch's own routes-and-versions standard applied to its stragglers
(template header now routed, setup's early citation versioned, the 08-14 deny-ramp
entry marked version-unrecorded, the 8-cap likewise). **Inv 2 (one borderline):**
end-phase's CLAUDE.md-row check at retirement had no echo in the canonical
template — one clause added to the retirement bullet. Proof suite re-run OK after
the template-header edit; manifest 42/42 against staged content. The tree is
release-ready pending the tag.

## 62. README built — the §56.3 (e) ruling executed: one template, zero new
## placeholders, and an offer that reads before it writes

Built 2026-08-15, same day as the 0.24.0 release and both adopter updates; the
ruling ("after CONTRACT") was satisfied at 0.23.0. Scope exactly as ruled:
`templates/README.template.md` + New-mode scaffold entry + Existing-mode offer.
The report-§8 measurement is the design bound — links, never a second home for
process truth — so the template carries only Round 1's identity, Round 3's
owner-verified run block, and the three spec links, with the precedence comment
(spec wins; run detail longer than a command belongs in Environment gotchas).

Decisions worth recording:

- **Zero new placeholders** (inv 3 at zero cost): `{{PROJECT_NAME}}`,
  `{{PROJECT_ONE_LINER}}`, `{{RUN_COMMAND}}`, `{{STOP_COMMAND}}` — all already
  interviewed, resolved with the same values as `CLAUDE.md`'s Commands block, the
  stop line deleted under the same rule.
- **The exit check's scope extension is conditional** (inv 4, ledger + root
  CLAUDE.md + setup all restated): `README.md` joins the `{{` grep only when this
  setup instantiated it. A pre-existing README is project prose the check has no
  business scanning — the same scoping logic that keeps the installed
  `sdlc-setup.md` out.
- **The present-README case writes nothing but reads one thing**: the documented
  run command against the one the owner just verified in their own shell. A
  disagreement is an owner finding at the feedback halt — the specimen (a
  documented run command that died at import for the owner while every agent-side
  run passed) is the exact defect class. New check → inv 13's denominator list
  extended in both homes (ledger + `/kit-check`, now "as of 0.25.0") in the same
  batch, per the §61.6 lesson.
- **The instantiated `README.md` is project-owned from the moment it exists**:
  both ownership tables (root README + `sdlc-update.md`, inv 8 mirrored) gain it
  in the project row; the flow diagram and the root file tree carry the template
  (inv 7's §61.6 lesson — trees updated *and* ownership tables, same batch). The
  update classifier is untouched: README.md appears in no pathspec, which is the
  correct shape for a never-classified project file.
- **No update-time offer, by scope discipline**: the ruling named New-mode entry +
  Existing-mode offer only. An already-adopted project without a README reaches
  the template through `sdlc-update.md`'s standing adoption-only rule (raise as a
  manual follow-up where it matters) — no 0.25.0 transition note, because nothing
  arrives by hand and no process loop changed.

MANIFEST 43/43 regenerated same-commit. Unreleased pending the next tag; the
CHANGELOG entry is dated 2026-08-15 — re-date if the release slips.

---

## 63. The seventh and eighth field reports triaged — two adopters, two arcs, ten
## findings, and one class under all three of the high ones: every step verifies that
## an act occurred, and none verifies that a number still holds — 2026-08-17

Both arrived the same day and are ingested verbatim: `FIELD_REPORT_2026-08-17.md`
(the **seventh** — [sdlc-kit#7](https://github.com/ghostpencil/sdlc-kit/issues/7),
the first adopter's Phase 07, BUILD, 7 slices, anonymized copy) and
`FIELD_REPORT_2026-08-17b.md` (the **eighth** —
[sdlc-kit#8](https://github.com/ghostpencil/sdlc-kit/issues/8), the second adopter's
Phase 05, STABILIZATION cleanup, 4 slices, Copilot CLI). Both are written against
**0.24.0**: they are the first two arcs run anywhere under the PIN release, and the
first two under CONTRACT.

Every finding below was verified against the kit tree at HEAD (`0c5f588`, the
unreleased 0.25.0) before this section was written, per §56's discipline. **Line
numbers cited here are the kit's own**, not the adopters' installed copies — the
reports quote the installed files, which is correct for them and not directly usable
here.

**All ten stand.** Three carry corrections, and two of those come out *worse* than
reported: the guard defect exists in both dialects rather than one, and the
contract-adjudication gap is permanent rather than per-arc.

### 63.1 Report seven, finding by finding

**7.1 — the backlog is counted without being reconciled against the arc that closed
it: CONFIRMED, and the two homes are asymmetric.** `commands/end-phase.md:249-255`
matches the report's quotation word for word: the bullet is correct about the
mechanism (record `— done (<fix commit>)` / `— dropped (owner, <date>)` on the
entry's own line) and silent about the population — it says to write a verdict *"as
it is taken"*, and for an entry a slice closed three days ago no verdict is being
taken at that moment. The canonical twin is **thinner and lives in two places**:
`templates/SDLC.template.md:667` carries only *"the backlog surfaced with severity
counts for an owner decision (convert / defer / drop)"*, and the marker rule the
retirement step keys on sits separately in *Bookkeeping rules* at `:709-711`. So a
fix touches three anchors, not two, and the template's phase-end bullet is the one
that currently says least. The half-delivered case the owner raised (their #68) is
real grammar debt: today an entry is `— done`, `— dropped`, or unmarked, and
half-done silently takes the *unmarked* branch, which is indistinguishable from
untouched.

**7.2 — "status only, one line" has no observer: CONFIRMED, and the proposed home
exists.** The rule stands in both places the report names (`commands/end-slice.md`
§9 and the template's *Bookkeeping rules*), and the measurement — 404 index lines
across seven close-outs against a rule that says one, net +225 after both mitigations
fired correctly — is the strongest single number in either report. The fix's cheapest
form is available: `templates/close-out.template.sh` already has a `stop-check` mode
(`:30`, `:44`, `:72`) and an established log-only class, so a docs-diff budget check
has a shipped mechanism to join rather than a new artifact to invent. The second
option the report offers — restate "one line" as a *number* a checker can compare —
is the part that makes the first one possible, and should be decided first.

**7.3 — the guard classifies writes by path and the path class is wrong: CONFIRMED,
and it is BOTH dialects, with Copilot's worse.** Claude:
`templates/tdd-guard-claude.template.py:194-199` is exactly as quoted — a path
outside `ROOT` falls to `else: rel = n`, keeps its absolute form, fails
`TEST_PATH_PATTERN`, matches the extension-only `SOURCE_GLOB`, and is charged as
production source. Copilot: `templates/tdd-guard.template.sh:216-222` never attempts
ROOT-relativization **at all** — it classifies on the normalized full path and the
basename, so the same scratchpad file is production source there too, by a shorter
route. The second adopter did not feel it only because their `SOURCE_GLOB` is
`*.java` and their scratch files are not; that is luck, not scope. The owner's ruling
in the report — *a file outside the repository cannot be production source* — is the
right shape and lands in both templates. **This is not a Claude-dialect fix**, and
treating it as one would repeat the defect §61 was built to stop.

**7.3b — `/end-phase` never mentions the refactor license: CONFIRMED, zero
occurrences.** `grep -ic licen commands/end-phase.md` returns `0`. Step 1 mandates the
`change-verify` pass on the arc, `change-verify` §3 requires driving the thing
through its own front door, and on a real project that means throwaway scripts —
every one of which the guard denies, with no license concept anywhere in the command
that mandated the work. Note the dependency: **if 7.3 lands, most of 7.3b evaporates**
(the scratchpad class is what was being licensed), and what remains is the narrower
question of in-repo verification scripts. Order matters here; do not build both
independently.

**7.4a — `mutation-testing`'s revert step names no mechanism: CONFIRMED, and the file
is VENDORED.** `skills/mutation-testing/SKILL.md:68` is mechanism-free as quoted, and
`:43` (*"revert the mutation before doing anything else"*) has the same shape. The
constraint the report cannot see: `reference/SKILLS.md:116-121` records this file as
an MIT-licensed condensed derivative of an upstream repo — so editing it **diverges
it from upstream and invariant 3 requires the divergence be recorded in
`reference/SKILLS.md` in the same batch**, not silently. Four working-tree
corruptions in one arc, all from `write_text(read_text())` on Windows, is ample
justification; the bookkeeping is what must not be forgotten.

**7.4b — the skill was never dispatched: ACCEPTED as reported, not independently
verifiable here.** The evidence is the adopter's own ledger (33 activations in the
window, siblings recording faithfully, `mutation-testing` at zero) against ~100
mutations actually run. That is as strong as a negative gets and it is theirs to
measure, not this repo's. The kit-side fact is confirmed:
`commands/end-slice.md:162-163` names the skill in prose and nothing observes whether
it ran. The report's own framing is the right decision to put — **is this a skill to
dispatch or a recipe to inline?** — and it interacts with 7.4a: if the byte-safe
revert is what matters, inlining the recipe delivers it without depending on
relevance-based activation.

**7.5 — RED has no shape for a characterization slice: CONFIRMED.**
`commands/next-slice.md:115-120` is quoted exactly, and `commands/end-slice.md` step
5's mutation trigger is scoped to *"every new guard, branch, or error path this slice
added"* — which a characterization slice also has none of. So both steps point away
from the one check that carries signal, and the arc's highest-risk slice (129 tests
pinning the module that guards a non-regenerable database) recorded the same evidence
class a README edit would. The report's fix names both anchors correctly.

**7.6 — `change-verify` records the environment without constraining it: CONFIRMED,
including the ordering.** §3 (*"Reach it the way something real does"*) precedes §5
(*"Record the environment the result came from"*), so the only environment step is
post-hoc, exactly as reported. The specimen — a verification run minting a live OAuth
token and reading the real calendar because the data dir was redirected and the
credentials were not — is the same half-built-isolation defect that adopter had
already solved for its test suite in July. `change-verify` is **kit-written**
(invariant 3), so this edit carries no provenance cost.

**7.7 — the Records table drifted again: CONFIRMED as a class, PREMISE CORRECTED.**
The kit ships **no test-count row**. `{{GATE_BASELINE}}` is resolved by
`commands/sdlc-setup.md:211` and `:677-684` as a *failure-count* line (`green — 0
lint / 0 type / 0 test failures (measured <date>, <shell>)`), and
`templates/SDLC.template.md:136` is its single home. The drifted `676 tests` row is
the adopter's own elaboration of that record. **This makes the finding stronger, not
weaker**: the kit invites projects to write numbers into *Records* and then supplies
row-by-row reconcile procedures naming only the rows it shipped (the coverage floor
at `commands/end-phase.md:281`, the red baseline in step 6), so any row an adoption
adds is structurally unreconciled from birth. The report's fix — reconcile the *whole*
table against a fresh measurement rather than two named rows — is the only form that
covers rows the kit never authored.

### 63.2 Report eight, finding by finding

**8.1 — ratified-but-absent behaviors have no adjudication step: CONFIRMED, and the
mechanism is worse than reported. This is §56's unbuilt half, now field-measured.**
The backfill bullet at `commands/end-phase.md:275-281` walks prior ratified decisions
and enters *"only what they confirm as still-current, never an inference"* — one
direction only, exactly as reported. Two facts sharpen it:

1. **The backfill is one-time.** It is offered at the first close after adoption and a
   decline is recorded so it is never re-made. A behavior omitted from that single
   pass is therefore invisible **permanently** — no later step re-walks prior phase
   specs.
2. **The preserved-contract check cannot cover the gap**, because its population is
   (entries already in the contract) × (surfaces this arc touched) —
   `commands/end-phase.md:144-160` and `templates/SDLC.template.md:626-632`. A
   behavior that never became an entry is outside both factors.

So the erosion path §56 diagnosed ("a fix must sit where both paths pass through:
phase planning and phase close") got its **storage** in CONTRACT and never got its
**adjudication**, and the first arc to run the backfill demonstrated precisely that:
the draft omitted P01 D6/D22/D23, the owner confirmed the draft, and only a
co-development read of `FIELD_REPORT_2026-08-15.md` — a kit document no adopter
process reads — stopped ratification-by-omission. Owner ruling in-report: restore.
This is the highest-value finding in either report and the one with the longest paper
trail.

**8.2 — the test-command matcher fires on any command text mentioning the runner:
CONFIRMED, and it is not Java-specific.** `reference/GATE_RECIPES.md:407` is exactly
`*mvn*test*|*gradlew*test*`, instantiated at `templates/tdd-guard.template.sh:271` as
`{{TEST_CMD_PATTERN}}) ;;` — substring-anywhere against the whole command string.
**Every row of that table has the same shape, including the default `*pytest*` at
`:44`**, so a `git commit -m` whose body quotes the RED command counts as a test run
on any stack, not just Java. Three spurious notices in one phase is the measured cost;
the real cost is message fatigue against a control whose refusals must be believed.
The fix (anchor to the first token, or strip quoted-string content before matching)
belongs in the recipe table and in both guard templates.

**8.3 — acceptance items can be unexercisable live: CONFIRMED, and the sweep's own
escape hatch creates the class.** `commands/plan-phase.md:122-126` requires every
behavior to be *"pinnable by a deterministic test, **or explicitly assigned to the
acceptance-review checklist**"* — and that assignment is **terminal**. Nothing
downstream asks how an assigned item is reached by a real caller; `:172-175` then
cites the sweep as the check that exit criteria have an observer, which closes the
loop on paper. The specimen (a malformed-feed-item behavior with no fixture seam,
which passed on three adapter pins plus an owner ruling and was honestly reported
"not exercised live" at halt 3) is the escape hatch working as written. The fix is one
line at the point of assignment: name the path a real caller reaches it by, or flag it
test-only **at plan time**, not at the halt.

### 63.3 The convergence — two classes, not ten findings

**Class A: no step re-derives a recorded number.** 7.1 (the backlog said 101 when at
least one entry was shipped and deployed), 7.7 (the baseline said 676 when the suite
was 678), 7.2 (the rule said one line when the arc wrote fifty-eight), and 8.1 (the
contract said current when three ratified behaviors were absent) are all one defect.
The seventh report names it exactly: *every step in the kit verifies that an act
occurred — was the test watched to fail, was the guard mutated, did the reviewer
return — and no step verifies that a count still holds.* The lineage supports it: the
kit has patched this class **four** times, always one row at a time and always after
the damage — the coverage-floor reconcile (2026-07-22), the type-ceiling procedure
(0.9.0), the marker-keyed retirement (0.23.0, which this arc promptly starved of
markers), and CONTRACT's storage (0.23.0, whose first run is 8.1). A fifth row-shaped
patch is the wrong answer; the shape that fits is **one reconcile pass at phase close
whose subject is every recorded number and every carried claim, reported as
recorded-vs-measured, before the owner is asked to decide anything on the strength of
one.**

**Class B: the guard's classifiers match text, not the artifact.** 7.3 (a path string
that is not a repo path is treated as one) and 8.2 (command text that merely mentions
the runner is treated as a run) are the same error twice, in the two classifiers that
decide when the guard speaks. Both are S-effort, both land in both dialects, and both
directly reduce the false-positive load that trains operators to route around the
control. This is the cheapest real safety win in either report.

The remainder (7.4a/b, 7.5, 7.6, 8.3) are independent single-anchor fixes, each with a
named home and a specimen.

### 63.4 What these two arcs say about machinery already on the clock

The arcs are field evidence against the standing clocks; each of these is an owner
ruling, not a fact this section settles.

- **PIN (0.24.0) — held.** The first adopter's guard log carries 656 lines across the
  window and the second reports the edit-time hook running all phase. No inert-hook
  symptom in either report. The launcher-neutral rewiring works in the field.
- **The three STD lenses (`logging and swallowed errors`, `untrusted input`, `secrets
  and exposure`) — arc one of two, no catch.** The seventh report's only lens-named
  catch is `unconsumed artifact` (it found a `close()` with no production consumer),
  which is **not one of the three on the clock**. The eighth report's evidence table
  has **no lens row at all**, so whether that arc counts toward the denominator is a
  ruling owed. On the strict reading the clock is at 1 of 2 with zero catches, and one
  more clean arc deletes all three with their conventions' enforcement lines
  re-pointed in the same batch.
- **`change-simplify` — catches on both arcs.** 12 moves applied on the first (10 more
  proposed and dropped with reasons), 6 on the second across three slices. Whether
  "moves applied" clears a clock worded as *one confirmed catch in the next two field
  arcs* is the ruling owed; the §53 redirect's founding miss was a duplicated test
  helper, and the second adopter's `diff-review` — not `change-simplify` — is again
  what caught a test-helper defect this arc (S1's `LogCaptor` level-restore
  narrowing). That is the same division of labour the redirect was built to end, and
  it argues for reading the moves conservatively.
- **CONTRACT — first arc under it, and its pre-registered value criterion was NOT met
  by the mechanism.** §57.5/§56.2 pre-registered: *seeding the adopter's contract must
  surface P01's D6/D22/D23 as scheduled work or explicit owner retirement.* They were
  surfaced — by a human reading the kit's own field report mid-close, against a draft
  that had omitted them. The mechanism produced the draft that omitted them. The
  honest reading is that the criterion failed on its first arc **and named its own
  repair** (8.1), which is a better outcome than a silent pass; the ruling owed is
  whether that counts as the clock's first arc spent or as a defect to fix before the
  clock starts.
- **R3.8's aging rule — still unexercised, but no longer starved on both sides.** The
  first adopter closed the arc with 3 friction entries left open; those are the first
  that can age past one phase, so the carry rule finally has a population coming.
- **The bare-flagging arming bar (§52.2)** — needs the false-candidate count from both
  arcs' close-out logs, which neither report states. Unresolved; ask before arming.

### 63.5 Decisions owed

1. **Sequencing — RULED 2026-08-17: fold Class B into 0.25.0.** The release carries
   the README batch (§62) plus CLASSIFY; `/kit-check` runs on the combined scope before
   the tag.
2. **Batch shape — RULED 2026-08-17: RECON + CLASSIFY + independents**, as proposed.
   **CLASSIFY** (Class B — 7.3, 8.2, with 7.3b resolved as a consequence rather than
   built) is built: §64. **RECON** (Class A — 7.1, 7.2, 7.7, 8.1 — one reconcile pass
   at phase close plus the half-done marker grammar and the contract's absent-behavior
   direction) is next and unopened. The four independents (7.4a+b, 7.5, 7.6, 8.3)
   follow, distributed by effort.
3. **7.4b's question** — dispatch or inline — must be answered before 7.4a is built,
   because inlining a byte-safe recipe into `end-slice.md` and editing the vendored
   skill are alternative deliveries of the same fix, and only one of them incurs the
   invariant-3 divergence note.
4. **The clock rulings in 63.4**, each on its own evidence.

---

## 64. CLASSIFY built — the guard's two classifiers stop matching text and start
## matching the artifact: out-of-repo writes, and runners named inside quotes

Owner-ruled 2026-08-17 at the §63.5 halt: Class B folds into 0.25.0 beside the README
batch; RECON and the four independents follow. Built the same day. Both fixes land in
**both dialects** — the §61 version-and-route standard, and §63.1 measured that the
Copilot dialect had the path defect too, by a shorter route than the Claude one.
⚠️ **The out-of-repo half of the Copilot fix did not actually work in the field** and
was repaired at 0.28.1 — see the correction at the end of this section and §72.

**(a) A file outside the repository is not production source.** Claude
(`tdd-guard-claude.template.py`): the `else: rel = n` fall-through becomes a
containment test — an **absolute** path not under `ROOT` logs and exits 0. Copilot
(`tdd-guard.template.sh`): the dialect never attempted the reduction at all, so it
gains one — lowercased prefix compare (Windows hands back either case), `cut` to the
relative form, and the same skip for an absolute path outside.

**(b) The test-command pattern is matched with quoted arguments stripped.** One line
in each dialect (`re.sub` / `sed -e 's/"[^"]*"/ /g' -e "s/'[^']*'/ /g"`), matching on
the stripped probe while every message still quotes the real command.

Decisions worth recording:

- **Quote-stripping was chosen over the report's other option, first-token
  anchoring** — both were offered in `FIELD_REPORT_2026-08-17b.md` finding 2. Anchoring
  means rewriting the pattern grammar (`*mvn*test*` → something that spans a first
  token and a later word), which invalidates **every instantiated guard already in the
  field**: those files are project-owned and never rewritten by an update, so the
  pattern an adopter holds would have to be hand-edited before the guard worked at
  all. Stripping leaves the table's substring shape exactly as written, needs no
  pattern change anywhere, and states the same idea more directly: quoted text is
  data, never what the shell runs. It is also the same sentence as fix (a) — match
  the artifact, not the text — which is what made them one batch.
- **The known cost is documented rather than hidden**, in both guards, the recipe, and
  both transition notes: a runner reachable **only** inside a quoted argument
  (`bash -c "pytest"`) no longer counts. It is a real regression in coverage and it is
  small, because the compound-command rule already requires bare invocations.
- **The compound check deliberately still reads the RAW command.** Feeding it the
  stripped probe would be more precise (a quoted `;` inside a `-k` expression is not a
  compound), but a stripping bug there would admit a genuine compound and record a
  **false GREEN** — the exact hazard that rule exists for. Precision on the deny side,
  conservatism on the counting side; the direction is stated in both guards' comments
  so a later session does not "fix" it.
- **Relative paths stay in scope, and that is a containment test rather than a bare
  else.** A relative path can only be relative to the root the guard resolved, so
  skipping it would open a hole in the guard while wearing the costume of a scoping
  fix. Both suites pin it, and one of the six new mutations is exactly that mistake.
- **7.3b (`/end-phase` never mentions the refactor license) is resolved as a
  consequence, not built** — per §63.5's ruling and §63.1's dependency note. The
  scratchpad class *was* the 12 licensed writes; with (a) in, a mandated
  `change-verify` pass that drives the app through throwaway scripts needs no license
  at all. **The residue, recorded so it is not lost:** an in-repo verification script
  (a fixture, a seeded harness committed under the repo) is still a production write
  under an `/end-phase` step that mentions no license. That is a RECON-adjacent
  question about what `/end-phase` step 1 owes the operator, and it is deliberately
  left open rather than half-answered here.

**An extra catch the fix produced, not predicted by either report.** Reducing the path
in the shell dialect closed a live misclassification: an absolute path to a test file
whose **basename** does not look like a test — `tests/conftest.py` is the specimen —
matched neither `TEST_PATH_PATTERN` form (`tests/*` cannot match a full Windows path;
the basename matches no `test_*.py`/`*_test.py`) and fell through to the
extension-only `SOURCE_GLOB`. So a **test** edit was charged as a production write and
licensed nothing. Pinned as its own case (`2d`) and its own mutation. Adopters on that
dialect may have friction already logged that this release explains, which is why the
transition note says so at the halt rather than only in the changelog.

**Proof coverage — six new mutations, and every fix has its negative case.** The rule
this repo holds itself to is that a suite surviving its own mutations is not testing
what it claims (invariant 13), so each fix ships with the mistake that would undo it:

| Dialect | New cases | New mutations |
|---|---|---|
| Claude (`tools/tdd-guard-claude-check.py`) | `3b` out-of-repo not production, `3c` not denied when armed, `3d` relative still in scope, `7c` quoted-only counts nothing, `7d` quoted argument still counts | charge out-of-repo as production; skip relative paths (the hole); match the raw command text |
| Copilot (`tools/tdd-guard-check.py`) | `2b` out-of-repo not production, `2c` absolute-inside still production, `2d` `tests/conftest.py` is a test edit, `5c` quoted-only counts nothing, `5d` quoted argument still counts | drop the out-of-repo skip; drop the reduction (the `conftest.py` regression); match the raw command text |

⚠️ **Corrected 2026-08-27 (§72): the Copilot row above overstates what was proven.**
Its `2c` case — *absolute-inside still production* — passed on a body where the
reduction was broken, because the bench **pins** `SDLC_REPO_ROOT` to its own root, so
both sides of the comparison agreed by construction. No adopter sets that variable.
The shell dialect's out-of-repo classifier therefore **never worked in the
configuration adopters actually run**, from 0.25.0 until the 0.28.1 fix; the Claude
dialect's did, and still does. Read the table as *the Claude fix was proven; the
Copilot fix was proven only against a fixture that could not fail.* §72 has the
measurement and the repair (cases `24b`/`24c`, run with the variable unset).

Both suites green, both dialects, unit and mutation passes, **measured not assumed**:
the shell suite reports 110 unit cases (55 × two parser dialects), 0 failures, **20
mutations, 20 caught, 0 survivors, 0 stale**; the Claude suite likewise, with each of
its three new mutations caught by the case written for it. The Claude suite runs in
seconds; **the shell suite takes ~35 minutes on this machine** — every case spawns
`sh`, measured at ~1.5–2 s per spawn under Windows, across 22 suite runs (2 parser
dialects + 20 mutations). That is not a hang, and a 120-second tool timeout reads
exactly like one; run it in the background and let it finish.

**Homes touched beyond the two guards:** `reference/GATE_RECIPES.md` (both rules
beneath the pattern table, each with its measured specimen and its stated cost);
`commands/sdlc-setup.md` (the guard note's rule list goes from three to four — scope
is a user-visible rule, and the note exists precisely to state the rules proactively
rather than let a session meet them as an unexplained refusal); `commands/sdlc-update.md`
and the root README (the 0.25.0 transition note, mirrored — the instantiated guard is
project-owned, so neither fix arrives by updating); `CHANGELOG.md` (0.25.0 restructured as two
batches and re-dated **twice** under §62's re-date instruction — 2026-08-15 →
2026-08-17 when CLASSIFY joined the release, then → **2026-08-18**, the day the tag
actually went out; the build dates in this section and §65 are 2026-08-17 and stay
that way, because they record when the work happened, not when it shipped).

---

## 65. The pre-0.25.0 `/kit-check` — run 2026-08-17 on the combined README+CLASSIFY
## scope: two findings, both fixed in-session, and both are the batch's own derived
## statements going stale for the fourth pass running

Scope, stated because a scoped run must say what it skipped: the **full** mechanical
set (invariants 4, 6, 9, 10) plus reading passes over this release's two batches —
§62's README work, which shipped after the last pass and had never been checked, and
§64's CLASSIFY — and over every statement derived from them. The full-corpus reading
of invariants 1, 2, 14 and 15 across all seven commands and every template is carried
forward from the pre-0.24.0 pass (§61.6); nothing in this release touched the process
steps those passes read.

**Mechanical results, with denominators rather than "matches":** `{{` census — hits in
`sdlc-setup.md` only (53), and setup's close-out check names `CLAUDE.md spec/
.claude/settings.json` plus the conditional `README.md`, the conditional gate-hook
script, and the accepted guard dialects. Step references — 88 across `commands/`, none
renumbered by either batch (both edits landed inside existing steps). README tree — 71
tracked files, every one present, the two new field reports added, no tree entry
without a file. Manifest — 43 entries against 43 tracked bundle files minus the
manifest, every hash matching **index** content, no missing and no extra.

### The two findings

**1 — `SDLC.template.md`'s guard-note comment still said "the three rules"
(invariant 2).** CLASSIFY gave the guards a fourth user-visible rule (a file outside
the repository is not production source) and taught `sdlc-setup.md` to write it into
`{{TDD_GUARD_NOTE}}` — and left the template's comment, which is the *canonical*
specification of what that note must contain, enumerating three. The template wins on
disagreement, so for the duration of the batch the kit's canonical file and its setup
command contradicted each other about how many rules the guard imposes. Fixed: four,
with the scope rule written into the enumeration in the same words setup uses.

**2 — `sdlc-kit-process-flow.md` described both classifiers in their pre-0.25.0 form
(invariant 1, derived-statement half).** The root walkthrough's G1 bullet defined a
production-source write without the containment test, and its observe-test bullet
described the matcher without the quote-stripping. Not a shipped file, and exactly the
kind of derived statement §61.6 made a standing check. Fixed: both bullets carry the
new behavior with its release stamp.

**Both findings are the same defect, and it is the fourth consecutive pass to find
it** — §55, §58, §60 and §61.6 each caught a batch leaving its own derived statements
stale, and §58's was the sharpest (the batch's own edit decapitated the coverage-floor
bullet). The pattern is now stable enough to name as a rule rather than a recurring
surprise: **a batch that changes a behavior must enumerate every file that describes
that behavior before it enumerates the files that implement it.** CLASSIFY's edit map
was derived mechanically for the *implementing* files (§4a, and it found the second
dialect that way) and by memory for the *describing* ones — which is precisely where
both findings landed.

### Passes worth recording with what they looked for

- **Invariant 8** — the two 0.25.0 transition notes (`sdlc-update.md` and the root
  README's *Updating an adopted project*) agree claim for claim: both fixes named,
  both template files named, `.json` launchers unchanged in both, the shell dialect's
  `tests/conftest.py` consequence in both, the `guard.log` confirmation step in both,
  the relative-path caveat in both. The violation looked for was the one the
  invariant was created for — a note stated in one home and not the other.
- **Invariant 13** — both denominator homes (ledger and `/kit-check`) carry the same
  21 items, both stamped "as of 0.25.0". CLASSIFY adds **no new check**: it fixes two
  classifiers inside an already-enumerated one (the TDD-guard proof step), whose
  suites gained six mutations. The violation looked for was a check added without
  being added to the list — the failure mode this invariant says goes stale silently.
- **Invariant 10** — the manifest matched the index, which is the trap rather than the
  all-clear: six bundle files are edited in the working tree, so the manifest is stale
  the moment they are committed. Regeneration from index content is a release step
  below, and the release workflow *verifies* rather than regenerates — a stale manifest
  fails the tag push after the tag is public.
- **Invariant 11** — no `skills/` file touched, so both provenance regimes are
  untouched. Recorded forward because it will not stay true: **7.4a proposes editing
  `mutation-testing/SKILL.md`, which `reference/SKILLS.md:116-121` records as an MIT
  condensed derivative.** That edit diverges it from upstream and the divergence must
  be recorded in `reference/SKILLS.md` in the same batch — or the alternative delivery
  (inline the byte-safe recipe into `end-slice.md`) avoids the provenance cost
  entirely, which is §63.5's decision 3 and why it must be answered first.

## 66. IMPACT opened — the §56.3 (d) hold resolved: the owner's visualization spec
## arrives and is triaged; a deterministic impact adapter for Understand Anything,
## proposed not built — 2026-08-18

§56.3 (d) held the owner-comprehension visualization until after the improvement
batches, "then gets its own triage against whatever that file actually says." The
file arrived 2026-08-18 (`FEATURE_OWNER_CHANGE_IMPACT_VISUALIZATION.md`) and is
ingested verbatim at the root as `FEATURE_SPEC_IMPACT.md` — the field-report
convention: the source document is never edited; this section records the triage
and the deltas. The design below is proposed, not built: the owner rules on 66.7
before anything is written into the kit (§37.7's rule). The report-§11 constraints
bind throughout, and the spec's own §25 restates them — five halts and no sixth,
context minimization per slice, no second source of truth, TDD and gate semantics
untouched.

### 66.1 What the spec proposes, and what stands as proposed

One kit-owned adapter (`sdlc-impact`) that derives, mechanically, the architecture
footprint of a slice or phase: git change set → Understand Anything knowledge
graph → changed nodes → one-hop affected nodes → UA's own `diff-overlay.json`,
plus a compact printed summary (`SDLC IMPACT: COMPLETE | PARTIAL | UNAVAILABLE |
ERROR`) that the daily commands quote at surfaces that already exist — the
slice-ready hand-back, the end-slice hand-back, and `/end-phase`'s acceptance and
merge hand-backs. A comprehension aid for the owner, explicitly not verification;
nothing about it enters gate truth.

Triaged against the kit's own lineage, the spec's core is sound in exactly the
places the field reports punish:

- **Deterministic selection** (spec §4.2, §6) — the adapter computes the overlay;
  the model only quotes it. No LLM decides what belongs in the picture.
- **Loud incompleteness with denominators** (spec §4.4, §12) — changed / mapped /
  unmatched counts printed together; the second report's lesson applied correctly.
- **The four-state taxonomy** satisfies inv 13, and "a check that cannot run must
  not appear to have passed" is the spec's own §14.
- **No new halt, runtime discovery, no placeholders** (spec §4.5, §19) — inv 1, 3
  and 4 untouched; ships verbatim like the close-out checker.
- **Trial-first with a pre-registered failure criterion** (spec §24) — the §16
  regime, arriving already in the kit's grammar.
- **No provider abstraction before a second provider exists** (spec §18) — §37.6's
  restraint, self-applied.

### 66.2 The triage — eight findings, adopted as deltas to the spec

Two are blockers, six are corrections. The spec file stays verbatim; these deltas
are the build's authority wherever they and the spec disagree.

**(a) BLOCKER — the schema contract is asserted, not verified.** The spec asserts
the graph location, node `filePath`, `edge.source`/`edge.target`, layer and
freshness metadata, the overlay schema, and the dashboard's read path — and
Understand Anything exists nowhere findable on this machine (searched 2026-08-18:
the course tree to depth four, the common dev directories, both drive roots).
CLASSIFY (§64) is one release old and its whole lesson is that a checker matches
the artifact, not the prose describing it. The adapter's read path is not frozen
until a real `knowledge-graph.json` and one observed dashboard read of a
`diff-overlay.json` have been inspected; the proof fixtures derive from that real
artifact, never invented. The owner has offered to install Understand Anything
(2026-08-18) — ruling (b) names what the build needs from that.

**(b) BLOCKER — the trial population is currently empty.** Spec §24's own bar: "a
trial that only proves the integration is safe is insufficient." Neither adopter
carries a `.ua/` graph today; without a designated project the feature ships inert
in every adopter and its clock starts with zero possible catches — the SIMP
precedent argues against shipping that. Resolved by ruling (c).

**(c) The overlay write collides with the kit's clean-tree rules.** `/end-phase`
step 1 requires a clean tree and step 5 re-asserts it as load-bearing; writing
`<UA_DIR>/diff-overlay.json` between the gate and the merge dirties the tree at
exactly the checked moments unless the UA directory is git-ignored. The spec says
"respect ignored files" but never handles this interaction. Delta: the adapter
runs `git check-ignore` on the UA directory first; not ignored → the summary still
prints but the overlay is not written, stated explicitly (`overlay: not written —
.ua/ is not git-ignored`). The same path rule excludes UA's own files from the
changed-file denominator mechanically (spec §7.2 asks for the exclusion; the delta
names the mechanism).

**(d) One verbatim script, no dialect fork.** The adapter is command-invoked, not
a hook — the PIN class (§61) never applies. One stdlib-only Python file, shipped
verbatim with zero placeholders, launched shell-neutrally (`python`, the same
rationale the settings template records for the guard launchers). The real cost is
the install surface (66.5), which is the strongest argument for exactly one file.

**(e) Slice-base capture is conditional, worktree-safe, and self-checking.** Spec
§7.1 captures unconditionally; delta: `/next-slice` records the base only when a
UA graph is detected, so the footprint is exactly zero for a non-UA adopter — a
stronger reading of the spec's own §4.1, at the honest cost that a graph installed
mid-slice waits one slice. The path comes from `git rev-parse --git-dir`, never a
literal `.git/` (worktrees), and the record is branch name + SHA, so a base
recorded on a different branch is detectably the "ambiguous or stale" case the
spec's §8.3 requires to fail loudly.

**(f) A missing interpreter is UNAVAILABLE, not ERROR.** Spec §21 records ERROR as
kit friction; an adopter without a `python` launcher is absence of an optional
capability's environment, not adapter failure. The message names the environment
(inv 15's grammar). Only a crash given a readable graph and a working interpreter
is ERROR.

**(g) Freshness is v1-simplified.** Spec §13's monorepo distinction needs a
project path scope nothing in the contract supplies. v1: graph metadata carries a
build commit → diff it against the slice/phase base and report `may be stale — N
project files changed since graph commit`; no metadata → `freshness unknown —
<reason>`. The monorepo refinement waits for a monorepo adopter — spec §18's
restraint applied to its own §13.

**(h) End-slice ordering, and the checker's key set is untouched.** The final
regeneration runs after the slice commit and the record check (steps 7–8), lands
in the step-10 hand-back beside the changed-from-preview statement, and clears the
slice base in the same pass. The impact summary never enters the commit body's
evidence keys — it is explicitly not evidence, and the close-out checker's
denominator does not change.

### 66.3 The adapter

`templates/sdlc-impact.template.py` → installed verbatim (ruling (d) of 66.7 names
the path). Modes `slice` and `phase <base-ref>`; stdlib only. Responsibilities, in
order: resolve the UA directory (legacy `.understand-anything/` when present, else
`.ua/`); establish the change set (committed since base + staged + unstaged +
untracked non-ignored, UA directory excluded by path); map changed files to every
node carrying them; one hop through edges, deduplicated, changed nodes never
re-listed as affected (spec §23's cases 5–7); layer report where the graph carries
membership; unmatched files listed with the full denominator; v1 freshness per
(g); overlay written behind the check-ignore guard per (c); the spec-§15 output
contract printed last. The dashboard is never launched (spec §16).

### 66.4 The touchpoints — existing steps, existing hand-backs

`SDLC.template.md` gains one short *Architecture impact view (optional)* section —
the canonical statement (inv 2), with three command mirrors as its automation,
each a few lines that run the adapter and quote its printed output rather than
restating its behavior:

1. **`/next-slice`** — step 3, after branch preparation: if a UA graph is
   detected, record branch + SHA per (e). Step 5: run `slice` mode; the summary
   joins the slice-ready hand-back, absence stated when absent (spec §4.1's
   non-silent rule).
2. **`/end-slice`** — after steps 7–8 per (h): regenerate, state whether the
   footprint changed from the preview, clear the base, report in step 10.
3. **`/end-phase`** — after step 2: run `phase <main>` (the branch the project's
   own records name — never assumed); the summary joins the acceptance hand-back.
   After step 5's fix commits: regenerate before the merge halt, any
   post-acceptance footprint change stated. No new halt anywhere — spec §4.5 and
   the five-halt constraint hold.

### 66.5 Cost named up front

Files: new `templates/sdlc-impact.template.py`; new `tools/impact-check.py` (every
shipped script artifact has its proof; fixtures derived per 66.2 (a), covering
spec §23's thirteen negative cases plus (c)'s not-ignored case and (e)'s
wrong-branch case); `SDLC.template.md` + the three command mirrors;
`sdlc-setup.md` New-mode step 5 (the inv 7 single source — install unconditional
and verbatim, inert without a graph, like the close-out checker) and the
Existing-mode column; `sdlc-update.md` + the root README's update section (inv 8,
same note both homes); `reference/COPILOT.md` mapping row; both README trees
(inv 9); `CHANGELOG.md`; `VERSION`; manifest regenerated same-commit with
discrimination proven (inv 10 — the text-mode trap is on record). The adapter's
proof joins inv 13's denominator in ledger and `/kit-check` copy in the same
batch. And per the §65 rule — the describing files are enumerated before the
implementing ones — the derived-statement sweep at build time covers
`sdlc-kit-process-flow.md` and both READMEs' prose, not only the trees.

### 66.6 Value criterion, pre-registered — spec §24 adopted with the kit's
### denominator

Hypothesis (spec §24): a deterministic visual map of changed and graph-connected
components lets the owner understand and challenge AI-generated work with less
line-level inspection. Evidence collected per arc, in the retro/field-report
channel that already exists: did the owner open the dashboard; did the view cause
a question that would not otherwise have been asked; did it surface an unexpected
subsystem; unmatched-file and staleness rates; generation friction; any ERROR
state (kit friction per spec §21, R4.6's writer). **The clock: across the next
two field arcs run with a usable graph, at least one owner-reported comprehension
event — a question asked, a surprise surfaced, or an owner-stated faster read of
the change. None → the integration is a deletion candidate like any rule; spec
§24's own failure criterion, in the §16 grammar. An arc without a usable graph
cannot exercise the feature and does not count against it.**

### 66.7 Owner decisions owed before the build

All five ruled 2026-08-18, each as recommended:

- **(a) Queue position — RULED: RECON first, IMPACT immediately after.** §63.5's
  ruling stands un-re-ruled; IMPACT's owner-side blockers resolved in parallel
  (see (b) and (c)) and the build slots in behind RECON's.
- **(b) The real artifact — RULED: adopted as stated. SATISFIED 2026-08-19.**
  At ruling time `TFit-Foundation/.ua/knowledge-graph.json` existed and was
  verified against the tree (with `config.json`, `fingerprints.json`,
  `meta.json` beside it); the next day the owner ran `/understand-diff` (UA
  plugin 2.9.4), it wrote `.ua/diff-overlay.json` (base `main`, 11 changed
  files, 8 changed nodes, ~80 one-hop affected), and the owner confirmed the
  dashboard rendered it. The overlay matches the spec's schema field-for-field.
  The adapter's read path is frozen against that observed pair, snapshotted
  with provenance in the git-ignored `impact-fixture-source/` (adopter
  internals — never committed; build-time fixtures derive from it, minimized).
  The real instance carries the build's best test case: seven changed files
  (incl. `usage_pricing.py`, new tests, `.claude/settings.json`) have no
  matching node because the graph predates them — spec responsibilities 6
  (unmatched files) and 7 (freshness) observed in the wild, not invented.
  This was blocker 66.2 (a)'s only exit.
- **(c) Trial project — RULED: TFit-Foundation.** Its graph already sits on
  disk, so the trial costs no new graph generation; ai-news-dashboard (Copilot
  CLI) joins later only if the owner elects to pay for a second graph.
- **(d) Install path — RULED: `.github/hooks/sdlc-impact.py`.** The directory
  is already the kit's script home in adopter repos despite its name; a new
  directory would widen every mapping for no gain.
- **(e) The eight deltas of 66.2 — RULED: adopted.** They are the build's
  authority wherever they and `FEATURE_SPEC_IMPACT.md` disagree.

What still gates the build, post-rulings: RECON ships first (a) — nothing else.
The `diff-overlay.json` observed read landed 2026-08-19; (b) is fully satisfied
and every other decision is taken.

---

## 67. RECON opened — one reconcile pass at phase close: every recorded number and
## carried claim, recorded-vs-measured, before any owner decision reads one

Opened 2026-08-19 per §63.5's ruling (RECON next) and §66.7 (a) (IMPACT builds
immediately after). Scope is Class A — findings 7.1, 7.2, 7.7, 8.1 — plus the two
riders §63.5 named with it: the half-done marker grammar and the contract's
absent-behavior direction. §63.3's diagnosis is the design's spine: the kit has
patched this class four times, always one row at a time, always after the damage;
the fifth patch must be the pass, not another row.

### 67.1 The reconcile pass (7.1 + 7.7 + 8.1's per-close direction)

A new opening bullet for `/end-phase` step 7 (post-merge bookkeeping), run **before
any bullet that asks the owner anything**: re-derive every recorded number and
carried claim from the tree and this close's own gate evidence, and report each as
`recorded X / measured Y` — divergences first, agreements collapsed to one line.
Its subjects, in order:

1. **The backlog, reconciled before it is counted.** Walk this arc's slice commits
   and the phase spec; mark `— done (<commit>)` on every entry they closed; only
   then report the open count, stating how many the pass itself just closed. The
   convert/defer/drop question is asked of the *reconciled* number. (Report 7's fix
   verbatim — the count describes the future instead of mixing it with the past.)
2. **The whole Records table, not two named rows.** Every row the table holds —
   including rows the adoption authored, which are structurally unreconciled from
   birth (7.7's sharpened premise) — checked against this close's gate run, each
   reported recorded-vs-measured. The coverage-floor and red-baseline bullets keep
   their decision procedures; this pass is the *detector* they and every unnamed
   row now share. No new gate run: step 2's evidence is the measurement, the merge
   having come from a clean tree.
3. **The contract's absent direction (8.1).** For every ratified decision in prior
   phase specs that has neither a contract entry nor a recorded drop, ask: is the
   behavior in the tree? Absent → surface for an explicit restore/drop ruling; a
   drop amends the source phase spec, so every decision reaches a terminal state
   and later walks shrink toward zero. This is per-close, not one-time — the §63.2
   sharpening (backfill runs once; the preserved-contract check's population can
   never reach a behavior that never became an entry) is exactly what this closes.
   The one-time backfill bullet gains the same direction for its single run.

### 67.2 The marker grammar rider (7.1's second shape)

Owner already ruled it in-report: **split it**. A half-delivered entry closes its
delivered half with the ordinary `— done (<commit>)` marker so it retires, and
opens a new numbered entry for the remainder with fresh provenance. One sentence in
the backlog-presentation bullet and one in *Bookkeeping rules*; the grammar stays
three-valued (done / dropped / unmarked) with unmarked now meaning only untouched.

### 67.3 The one-line observer (7.2)

The rule stays "one line" as the norm; the checker compares a **number** (report
7's second option is what makes its first possible). `close-out.template.sh` gains
a `docs-check` reading `git show --numstat` for the index file on close-out docs
commits, flagging when added lines exceed a stated budget — log-only, joining the
established bare-commit class. The file stays **verbatim** (no new placeholder;
invariant 1 untouched): the index path is canonical (`spec/PROJECT_INDEX.md`) and
the budget is an in-file constant. The budget must accommodate what legitimately
lands at slice close — one status line plus new backlog/friction entries — while
flagging the measured 44–87-line pattern; proposed default **25**. Proof rows join
`tools/close-out-check.py` (corpus + mutations, per the shipped-script rule).

### 67.4 Cost named up front

`commands/end-phase.md` (step 7 opening bullet; backfill direction; split
sentence); `templates/SDLC.template.md` (*Phase end* step 6 mirror, *Bookkeeping
rules* ×2 — invariant 2 says template first); `commands/end-slice.md` §9 (budget
number named beside the rule); `templates/close-out.template.sh` + its transition
note in `sdlc-update.md` + `tools/close-out-check.py` fixtures;
`templates/PRODUCT_CONTRACT.template.md` (entry-grammar comment gains the absent
direction); both READMEs untouched (no new files) unless (c) below adds one.

### 67.5 Clock, pre-registered

RECON's confirmed catch is a reconcile pass whose recorded-vs-measured report
shows a divergence that **changes an owner decision at that close** (a count
corrected before convert/defer/drop, a Records row caught drifted, an absent
behavior ruled restore/drop). Two field arcs with no catch and no divergence →
the pass earns its keep as cheap insurance only if it stays under ~10 lines of
hand-back; otherwise it is a SIMP candidate like any rule.

### 67.6 Owner decisions owed before the build

- **(a) The budget number.** 25 added index lines per close-out docs commit,
  log-only (recommended — accommodates status + legitimate entries, flags the
  measured 44–87 pattern), or another number, or refuse the checker and keep
  prose-only.
- **(b) The absent-direction population.** Full walk of all prior phase specs'
  ratified decisions, filtered to those with no contract entry and no drop record
  (recommended — converges to near-zero per close as decisions reach terminal
  states), or scope it to phases whose surfaces the arc touched (cheaper per
  close, permanently blind to untouched-surface erosion — the class 8.1 measured).
- **(c) The §64 residue.** In-repo verification scripts under `/end-phase` step 5
  still have no license. Fold into RECON as one sentence — verification scripts
  belong outside the repo (the 7.3 (a) class, already free); an in-repo
  verification artifact is a production write and takes the ordinary TDD path —
  (recommended), or hold it for the independents batch.
- **(d) Release shape.** RECON ships alone as 0.26.0 with the four independents
  following (recommended — matches §63.5's "follow, distributed by effort"), or
  one combined release.

### 67.7 Ruled 2026-08-19 — all four, plus the question the fourth pulled forward

- **(a) Budget — RULED: 25**, log-only, as recommended.
- **(b) Population — RULED: full walk, filtered**, as recommended.
- **(c) §64 residue — RULED: fold**, the one-sentence license as recommended.
- **(d) Release shape — RULED: COMBINED, against the recommendation.** 0.26.0
  carries RECON **and** the four independents (7.4a+b, 7.5, 7.6, 8.3) in one
  release. The consequence §63.5 decision 3 named was taken in the same sitting:
  **7.4b — RULED: inline the recipe.** The byte-safe revert goes into
  `end-slice.md`'s mutation step directly; the vendored `mutation-testing` skill
  stays untouched, so no invariant-3 divergence note is owed. The zero-activation
  ledger measurement is the evidence: a fix delivered by relevance-based dispatch
  is a fix delivered never.

Combined scope adds to 67.4's cost list: `commands/end-slice.md` (7.4a's inlined
recipe beside §67.3's budget line; 7.5's mutation-trigger scope),
`commands/next-slice.md` (7.5's RED shape for characterization slices),
`skills/change-verify/SKILL.md` (7.6 — kit-written, constraint before §3's drive,
no provenance cost), `commands/plan-phase.md` (8.3 — the assignment names the
path a real caller reaches it by, or flags test-only at plan time). Nothing else
is open; the build can start. **Built 2026-08-19 — see §68**, with the pre-tag
`/kit-check` at §69.


---

## 68. RECON built, combined with the four independents and the §64 residue —
## 0.26.0's whole scope in one pass, 2026-08-19

Built the same day §67 was opened and ruled. The owner's (d) ruling — COMBINED,
against the recommendation — is what makes this one section rather than two: RECON
plus 7.4a/7.4b, 7.5, 7.6, 8.3, plus the license sentence §64 left recorded and open.

### 68.1 The reconcile pass, as designed

`/end-phase` step 7 opens with it, before any bullet asks the owner anything, and the
canonical statement went into `SDLC.template.md` *Phase end* step 6 first (invariant
2). Its report shape is `recorded X / measured Y` — divergences first, each named with
the file that holds it, agreements collapsed to one line. Two decisions worth
recording beyond §67.1's design:

- **No new gate run, stated as a reason rather than a saving.** Step 2's run is the
  measurement because the merge came from a clean tree; re-running at step 7 would
  measure a *different* tree than the one the records describe. That is the same
  environment discipline invariant 15 asks for, pointed at a step that could easily
  have been written as "re-measure".
- **A row this close produces no evidence about reports `recorded X / not measured
  this close`, never as agreement.** Without that third verdict the pass would report
  a clean sweep over rows it never actually looked at — the all-`UNCHANGED`
  classification specimen (invariant 10), one layer up.

### 68.2 The observer (7.2)

`close-out.template.sh` gained a third mode, `docs-check`, and the file stays verbatim
— no new placeholder, the index path canonical, `BUDGET=25` an in-file constant. Its
seat is deliberate: **log-only on every install**, exiting 0 even on its own errors,
which puts it in the bare-commit class rather than the check mode's. The reason is the
rule it watches, not timidity — a close-out docs commit legitimately carries one
status line *plus* however many backlog and friction entries the slice really
produced, so a number cannot distinguish an honest heavy close from a write-up. `OVER`
is a question for the hand-back; "more entries than usual, here is why" is a complete
answer to it.

**Invariant 14 caught a defect in the first draft**, at the `/kit-check` below: the
budget had four prose homes (`end-slice.md`, the template, `sdlc-update.md`, the
README) and one enforcing constant, with nothing naming which was authoritative —
the exact shape 7.7 filed. Both process homes now say the number is a copy and the
script's `BUDGET` is the enforcing home, adding that the mode's own output quotes the
budget it used, so the value to believe is the one that was actually applied.

**Proof:** seven docs cases and six mutations joined `tools/close-out-check.py`
(under budget, exactly at it — 25 is not over — over it, an untouched index, a
retirement commit that only deletes, an explicit ref, and a bad ref that still exits
0). Full suite measured, not assumed: **21 unit + 7 docs + 15 stop cases, 22
mutations, 22 caught, 0 survivors**, slowest docs invocation 427 ms against the 1000 ms
budget. Each docs mutation is caught by a docs case, which is what makes the seven
cases evidence rather than decoration.

### 68.3 The four independents and the residue

- **7.4a + 7.4b — inlined, per §67.7's ruling.** The byte-safe revert is stated in
  `end-slice.md` §5 and the template's step 8: `git checkout -- <path>`, then
  `git status --short` clean, never a whole-file read-then-write (which normalizes
  line endings, trailing newline, and encoding — four corrupted working trees in one
  arc). The vendored `mutation-testing` skill is **untouched**, verified against the
  diff, so no invariant-3 divergence note is owed and `reference/SKILLS.md` needed no
  edit.
- **7.5 — both anchors, and the trigger inverts rather than widening.** A slice that
  added tests but no guard mutates *the production code each new test pins*. Sampling
  is allowed and must be stated (`mutation: 6 of 129 characterization pins`) — an
  unstated sample is the same blank the exemption left. RED gets the matching shape:
  manufactured and still observed (assert the wrong value first, watch it fail, then
  assert what the code does), never the zero-form, which belongs to a slice with no
  behavior batches at all.
- **7.6 — the constraint goes *before* §3's drive**, which was the whole finding: the
  only environment step ran after the run. Enumerate what the path reaches on its way
  out — credentials, data directory, outbound calls, queue, clock — point each
  somewhere disposable or confirm it inert, and state the isolation with the result.
  The sentence that carries it: **half-isolated is not isolated**, because the half
  nobody redirected is the half that reaches production.
- **8.3 — the assignment stops being terminal** (`plan-phase.md`, mirrored into the
  template's *Phase start* step 3): name the path a real caller reaches the behavior
  by, or flag it test-only **at plan time**, with what would create the seam.
- **The §64 residue folded in**, one sentence at `end-phase.md` step 2 and the
  template's *Phase end* step 1 — a verification script's license depends on where it
  lives, and the default is outside. Note the correction: §67.6 (c) placed it at
  "step 5" and §64 at "step 1"; the phase-level verification it is about is
  **`end-phase.md` step 2** (the template's *Phase end* step 1), which is where it
  went. The ruling's substance was unambiguous; only the step number was wrong.

### 68.4 Cost, measured against §67.4's estimate

Eleven bundle files (VERSION, four commands touched by RECON, two more by the
independents, `change-verify`, and three templates), plus `tools/close-out-check.py`,
the root README, `CHANGELOG.md`, `KIT_INVARIANTS.md`, and `.claude/commands/kit-check.md`
— the last two from the `/kit-check` findings below. §67.4 predicted every bundle file
correctly and named neither ledger file, which is the standing lesson (§55, §58, §60,
§65) landing for a **fifth** pass: a batch's cost estimate covers what it implements
and misses what *describes* what it implements.

**Dates.** The build and the `/kit-check` both happened **2026-08-19** and those dates
stay, because they record when the work happened; the `CHANGELOG.md` entry carries
**2026-08-21**, the day the tag went out, under §62's re-date instruction — the same
split §64 recorded for 0.25.0.

---

## 69. The pre-0.26.0 `/kit-check` — run 2026-08-19 on the combined RECON +
## independents scope: six findings, all fixed in-session, and for the first time in
## five passes the stale-description class was caught by an invariant rather than by
## a reader

Mechanical checks first, then the reading passes, then the fixes. The pass ran against
the full ledger; nothing was scoped out.

### The six findings

1. **Invariant 2, mirror direction — the §64 license sentence lived only in
   `end-phase.md`.** A rule a command enforces must appear in `SDLC.template.md`, and
   this one did not. Fixed: *Phase end* step 1 carries it.
2. **Invariant 2 — 8.3's rule lived only in `plan-phase.md`.** The template's *Phase
   start* step 3 described exit criteria naming their observer and said nothing about
   an acceptance assignment naming its caller path. Fixed.
3. **Invariant 2 — `change-verify`'s isolation constraint had no template home.** The
   skill carries the method, but *constrain before you drive* is a process rule and
   the template describes the step twice. Fixed at slice-loop step 9.
4. **Invariant 14 — the budget number named no enforcing artifact.** Four prose homes,
   one constant, nothing saying which wins. Fixed in both process homes (see §68.2) —
   and this is the finding the batch would most have deserved, since 7.7 is *exactly*
   this defect and RECON is its fix.
5. **Invariant 15 — `docs-check` did not name the shell it runs in.** Every sibling
   step does (`the agent's shell tool`, the gate's own scope). Fixed in the command
   and the template.
6. **Invariant 13 — the new observer was not in the denominator.** A check added
   without being added to invariant 13's enumeration is one the next pass will not
   think to look for; the invariant says so about itself. Fixed in `KIT_INVARIANTS.md`
   and `.claude/commands/kit-check.md`, whose "As of 0.25.0 that list is" also moved
   to 0.26.0. The entry states the observer's negative case honestly: **log-only, so
   it has no arming ramp and no fire-proof at setup** — its negative case is the docs
   corpus and its six mutations, which is where a budget that stopped discriminating
   would show.

Findings 4, 5 and 6 are the interesting ones: all three were caught by invariants the
kit wrote for itself after earlier misses, and none by re-reading the prose. That is
the first pass where the stale-description class was caught **mechanically-in-spirit**
rather than by a careful reader noticing.

### Passes worth recording with what they looked for

- **Invariant 9 (README tree):** every tracked file's basename located in the root
  README. No new files this batch, so the negative case (an added file absent from the
  tree) had nothing to fire on — recorded as such rather than as a pass with evidence.
- **Invariant 10 (manifest):** regenerated from the **index**, not the working tree,
  and verified twice — 43 entries against `git ls-files sdlc-kit` minus one, `sha256sum
  -c` 43/43, **zero `*` prefixes** (the text-mode trap that has now bitten twice), and
  the discrimination check reporting **exactly 11** changed rows, matching the eleven
  edited bundle files and nothing else.
- **Invariant 4 (`{{` census):** hits in `sdlc-setup.md` only (53). The verbatim
  close-out script was re-checked at zero, which the proof harness also asserts on
  every run.
- **Invariant 6 (step references):** all six references added by this batch read and
  confirmed against their targets — `end-phase` steps 2 and 5, `end-slice` steps 8
  (×3) and 9.
- **Invariant 11 (provenance, two regimes):** the diff confirms `mutation-testing/` is
  untouched, which is what the 7.4b ruling was for; `change-verify` is kit-written, so
  its edit carries no provenance cost and `reference/SKILLS.md` needed nothing.
- **Invariant 1 (no project facts):** one softening — *the guards see only files
  inside the repository* became *where the guards are installed, they see only…*,
  since a project can decline them.

---

## 70. The ninth field report triaged — six findings stand, three do not survive as
## filed, and one of the three is a hazard 0.26.0 shipped five days ago — 2026-08-26

`FIELD_REPORT_2026-08-21.md` (`sdlc-kit#9`, filed 2026-08-21) is the **ninth** field
report and the **sixth** from the first adopter, covering their Phase 08 — 5 slices, 1
PR, 27 owner decisions — written against **0.24.0**, which is genuinely what they run
(`spec/SDLC.md:13`, and a kept `sdlc-kit/` folder at 0.24.0). Nine findings, a priority
table, and an owner-posted correction that reproduces the report's own finding 1.

It arrived **five days after 0.26.0 released** and describes an arc that closed on
0.24.0 one day after the eighth report's batch was designed. That overlap is most of
the triage: three findings collide with work already shipped, and one collides with it
head-on.

**Its theme, one step past the eighth report's:** *this kit verifies that a step ran; it
does not verify that a step could have caught anything, or that a decision it recorded
ever reached a terminal state.* The eighth report said the kit is bad at making a number
reconcile and the kit answered with RECON; this one says a reconcile pass over the rows
the kit names cannot see a number written somewhere the kit does not name.

### 70.1 The arc, as measured

Every enforced thing green and agreeing with CI — lint 0, typecheck 0 over 18 source
files, **762** tests (the report says 761; see the correction), coverage floor 63, 0 fix
commits, close-out records **8/8 COMPLETE**, 53 observed REDs. At that same moment two
recorded numbers were wrong on disk and the backlog held 106 entries under 104
identifiers. None of the nine findings is about the work.

### 70.2 The three that do not survive as filed

**Finding 7 — the `"shell": "bash"` pin — DOES NOT STAND. It was fixed in 0.24.0, the
release the report is written against.** `templates/settings.template.json` carries no
`"shell"` key anywhere; read the file. 0.24.0's PIN batch (§61) removed it, and
`tools/gate-hook-check.py` gained wiring cases pinning the no-`shell`-key property "so
the measured-dead pin cannot be silently reintroduced". The corrected template was
sitting in the adopter's own tree the whole time, in the `sdlc-kit/` folder they keep at
0.24.0. **How it got in is the interesting part, and it is finding 3's mechanism:** the
entry reached the report through `sdlc-retro.md` step 2's *age rule* — carry any friction
entry older than one phase into the report automatically — which asks nothing about
whether the upstream artifact still holds the defect. A recorded claim was carried
forward without being re-derived against the artifact, inside a report whose theme is
that recorded claims are not re-derived against artifacts. Nothing owed kit-side beyond
the age-rule clause below; the adopter should be told, so the entry can close as
*implemented in 0.24.0* rather than age a third phase.

**Finding 4 — "no workflow command dispatches `mutation-testing`" — PREMISE FALSE, and
its suggested fix was ruled against seven days ago on this same evidence.** Verified
against **0.24.0 itself** (`git show v0.24.0:sdlc-kit/commands/end-slice.md`): §5 reads
*"Use the mutation-testing skill (`mutation-testing`, installed at
`.claude/skills/mutation-testing/`) for anything beyond a quick delete-and-run"* — the
skill by identifier, its install path, and a trigger condition. The claim that the step
"never names the installed skill" is wrong about the text it quotes. `end-phase.md` §5
is wrong in the other direction: the whole-arc review has no mutation step at all, so
"likewise" describes nothing there — adding one is a different proposal from fixing one.
And the suggested fix — dispatch by name instead of paraphrasing — is exactly the option
**§67.7 ruled against on 2026-08-19**, on this adopter's own ledger measurement: *a fix
delivered by relevance-based dispatch is a fix delivered never*, which is why 0.26.0
inlined the byte-safe recipe (7.4a) rather than pointing at the skill.

What survives is real and is not a naming problem: **0 dispatches against ~40 mutations
actually run, second consecutive arc at zero**, while mutation produced *both* of the
arc's defect findings including one that had survived two arcs with a fully green suite.
Naming has now been tried and measured. The live question is whether a skill file nothing
ever dispatches earns its place, or whether the rest of it follows 7.4a into the command
text — a delete-or-inline question, on a **vendored** file, so invariant 3 attaches
either way. See the decision owed below.

**Finding 9's first half — the mutation revert mechanism — is INVERTED, and this is the
one to act on first.** 0.26.0's 7.4a inlined this into `end-slice.md` §5 five days ago:

> **Restore by reverting the file, never by rewriting it.** The mutation is a tracked
> edit, so the tracked original is the byte-exact copy: undo it with
> `git checkout -- <path>` […] Never restore by writing the file's text back through a
> whole-file read-then-write

Finding 9's specimen is that exact command destroying a slice: *"the mutation was
reverted with `git checkout -- <file>`, which reverted the **uncommitted implementation
along with the mutant** — the file had no committed version of the slice's work behind
it."* **Both specimens are real, and the shipped text is wrong at the step that invokes
it.** §5 runs at end-slice; **§7 is where the slice commits**. So at §5 the slice's
implementation is uncommitted by construction, and §5's own justification — *the mutation
is a tracked edit, so the tracked original is the byte-exact copy* — is false there: the
tracked original is HEAD's version, not the pre-mutation working tree.
`git checkout -- <path>` at §5 reverts the mutation **and the slice**. The parked-stash
alternative the same sentence offers parks the slice too.

This is the only finding on the list getting worse with time: it is **[installable]**, it
is canonical as of 0.26.0, and it has not yet reached either adopter. A resolution
satisfying both specimens exists and is three lines — **a targeted single-hunk edit back**
(the mutating edit, inverted) is neither a whole-file read-then-write nor a VCS restore:
it normalizes nothing and discards nothing. `git checkout --` stays correct only where
the file carries no uncommitted work behind it, which §5 must **test for** rather than
assume.

### 70.3 The six that stand

**1 — the floor reconcile names homes by document, and a document holds the number
twice. STANDS, with two corrections that sharpen the fix.** Verified: `end-phase.md` step
7's Coverage-floor bullet reads *"the floor recorded in `spec/PROJECT_INDEX.md` (and
`spec/SDLC.md`)"*, and §68's reconcile pass is defined over *"Every row of `spec/SDLC.md`
Records"* — so a second home 300 lines away in the same file, and the index's ceiling
line, are outside its population. **The report's warning is correct: 0.26.0 would have
reported this instance clean.**

- *Correction A.* The report names `templates/SDLC.template.md` as seeding both homes.
  It does not. The template's *Coverage floor* section is procedural prose carrying **no
  number**, and `git log -S"Current:"` over that file's entire history returns nothing.
  The second home is **adopter-authored**. The fix cannot be "fix the template's second
  home"; there is none. What the template lacks is the prohibition.
- *Correction B, and it is the finding's real shape.* **The kit already has that
  prohibition** — for a different number, in `PROJECT_INDEX.template.md`: *"Gate
  baseline: recorded in spec/SDLC.md (its single home — do not restate the counts here,
  they would go stale silently when the baseline moves)."* The doctrine exists. It is an
  instantiation-time comment, addressed to setup, covering one number in one file, and
  nothing ever re-reads it. The adoption restated the count in two files anyway. This is
  not a missing rule — it is **a rule with no observer**, which is the shape §68 built
  `docs-check` for.

The adopter has already fixed their side: all four homes now read 63/762, with the
incident recorded in place (`spec/SDLC.md:568`, `PROJECT_INDEX.md:265`).

**The correction comment — STANDS, and its second cause collides with a 0.26.0 rule.**
Cause 1 (a `-q` runner that emits no count, so "read the count" yields silence and the
gap gets filled from the document under review) is unaddressed: the red-baseline bullet
says *report this arc's count beside the recorded one* and never says where the count
comes from. Cause 2 is the one to weigh: the baseline was re-derived correctly from the
PR's CI run, then a close-out commit **after the merge** added a test, so the freshly
re-derived number was already wrong when the close finished. **§68's reconcile pass
forbids the proposed fix** — *"No new gate run — step 2's run is the measurement […]
re-running here measures a different tree than the one these records describe."* Step 2
runs pre-merge on the arc branch; step 7 then commits docs, contract pins and bookkeeping
on main. 0.26.0 says the record describes the *measured* tree; the correction says it
must describe the *final* tree. Both are coherent, they cannot both be the rule, and the
correction is right that most closes under this kit commit after merging. Owner decision.

**2 — nothing allocates a backlog identifier. STANDS, unqualified, and it is the cheapest
item on the table.** `end-slice.md` §9's append bullet prescribes rationale, provenance
and cause marker and never mentions the number every downstream step addresses entries
by. §68's reconcile walks the backlog and reports the open count but asserts nothing
about uniqueness. And `end-phase.md`'s retirement bullet makes a promise a collision
silently breaks — *move the entries verbatim […] so an old reference to an entry still
resolves* — into a file no session reads at start. Measured: 106 entries, 104
identifiers, all four collisions minted the same day by two slice reviews writing into
different regions of a 1,500-line list. One clause plus one `sort | uniq -d`.

**3 — "absorbed" is a third state that reads as closure. STANDS, and it is load-bearing
for two other findings.** `sdlc-retro.md` step 2: *"entries a previous retro absorbed
carry a marker, so report the ones that do not"* — absorbed is excluded from the sweep.
Step 6's flip is a bare `absorbed by retro <date>` with no disposition. `end-slice.md` §9
and the template name only two closed states and never mention absorption. That is how a
hazard reached **eleven recurrences** with two retros and two owner rulings in between.
**Add a fourth part to the report's three:** the age rule in the same step-2 sentence
must ask whether the upstream artifact still holds the defect — that is how finding 7 got
here.

*Note against §63.3:* the guard ergonomics behind those eleven recurrences **were**
fixed, in 0.25.0/CLASSIFY — out-of-repo writes and quoted-argument matching, both
dialects. The adopter cannot see it: neither fix arrives by updating (the instantiated
guard is project-owned), which is the standing transition note. Their *compound-command*
half (40 uncounted `cd "<path>" && pytest` runs) is **not** covered — 0.25.0 deliberately
left the compound check reading the raw command — so that half is new and open.

**5 — the stop-time backstop watches a window the workflow empties. STANDS.**
`close-out.template.sh:105–107` scopes `stop-check` to `git rev-list -n 20 '@{u}..HEAD'`,
and `end-slice.md` step 7 commits **and pushes**, so the range is empty at every ordinary
stop: 121 log lines, ~100 vacuous `clean`, 4 false positives, **0 real catches** across
an arc. The transferable half is the sharpest sentence in the report and generalizes past
this hook: **a fire-proof and a catch-proof are different tests.** The kit already makes
exactly that demand of the coverage floor (*prove it fires — once*) and makes it of none
of its own controls.

**6 — a ratified *method* and a *Risks* entry reach no terminal state. STANDS, both
halves.** `next-slice.md` §2 re-derives the entry's **cause** and an **estimated
number**; a ratified method the slice implements *through* is uncovered, and the arc's
specimen cost a real conclusion (going straight to the bisect passed §2 cleanly; running
the prescribed byte-diff proved the region byte-identical and named a difference the
bisect had only eliminated by inference). §68's reconcile has three subjects — backlog,
*Records*, contract-absent — and never re-reads the phase spec's own *Risks & Deferred*,
so an obligation the spec attached to the arc lapses by silence while the arc makes the
question larger. **Cheapest medium item on the list, because it is not a new mechanism:**
Risks is a fourth subject for the pass 0.26.0 already built.

**8 — `change-verify` §3 has no shape for a process that never returns. STANDS.** §3
gained the environment-constraint opening in 0.26.0 (7.6) and still carries nothing for
the commonest front door there is: `subprocess.run(timeout=…)` discards the output it was
about to prove the pass with, a pipe-attached child buffers stdout so the banner never
arrives, and on Windows printing the captured UTF-8 to a cp1252 console raises after the
run succeeded. Cost it twice this arc, once **with the skill dispatched**, which makes it
a text gap rather than an operator lapse. Kit-written file; XS.

**9's second half — `change-simplify` §3 prices the gate at zero. STANDS.** *"Apply them
one at a time, gate between"* is right, and its cost scales with suite runtime, which is
the one thing a maturing project reliably grows: two moves cost three backgrounded
full-gate runs and a poll loop each at a ~100-second suite. Say what the intermediate
gate may be trimmed to. Kit-written; XS.

### 70.4 What the report confirms about shipped work

Recorded because a simplification pass should not have to rediscover it. The arc ran on
0.24.0 and independently exercised two things 0.26.0 built:

- **The half-delivered split (§68) has field confirmation before the release reaches
  them.** *"The retirement bullet's own re-read check fired for the first time and
  produced its designed failure: a half-delivered entry was pulled back out of the
  history file rather than retired on a marker it only half-earned."* That is exactly the
  case §68's split rule addresses, observed independently.
- **The preserved-contract check's negative case was proven to fire**, and the
  product-contract reconcile ran to 12 new entries with one claim-only promoted to
  pinned.

### 70.5 Clock evidence this report supplies

The four §63.4 rulings are still owed, and **three of them now have another arc of
evidence** — which is the argument for taking them alongside this triage rather than
before it:

- **The three STD lenses.** This arc: *unconsumed artifact* one genuine hit, *preserved
  contract* clean with its negative case proven to fire. That is a second named catch
  from the same adopter, and it bears directly on the ruling about whether ai-news's
  lens-less evidence table counted as an arc.
- **`change-simplify`.** Ran 4/5 slices, 2/2/3/1 moves, one skip with a stated reason — a
  third arc of moves-applied and still no *confirmed catch* in the clock's wording. The
  ruling (does "moves applied" clear it?) is now three arcs old.
- **CONTRACT's value criterion.** The reconcile ran and the negative case fired. Whether
  that is the clock's first arc or a repair of the mechanism is the ruling.
- **Bare-flagging arming bar.** Still no false-candidate count in any report. Ask.

### 70.6 Decisions owed

1. **Sequencing against IMPACT.** IMPACT (§66) is build-ready and was next in the queue.
   This report's finding 9a is an installable hazard the kit shipped five days ago and
   neither adopter has yet. Recommendation: **a small batch first** — 9a, plus the XS/S
   items that need no design (2, 8, 9b, and finding 3's four-part fix) — then IMPACT,
   then the medium items (1, 5, 6). The alternative is folding everything into one batch
   behind IMPACT, which leaves 9a canonical-and-wrong for however long that takes.
2. **Finding 1's fix shape.** Search-for-the-old-value until it cannot be found, as
   filed — or the stronger form corrections A and B point at: *a number has one home and
   the others link to it*, with the existing `PROJECT_INDEX.template.md` prohibition
   generalized and given an observer. The second is more work and is the fix that does
   not go stale the next time someone writes the number somewhere new.
3. **The correction's cause 2, against §68's "no new gate run".** Does a recorded
   baseline describe the tree that was measured, or the tree the close leaves behind? The
   two rules cannot both stand.
4. **Finding 4's real question.** `mutation-testing` is dispatched zero times across two
   arcs while being the step with the best defect record on this adoption. Inline the
   rest of it (7.4a's precedent), delete it, or leave it and accept that it is
   documentation? A vendored file either way — invariant 3 attaches.
5. **The four §63.4 clock rulings**, on the evidence in 70.5.

### 70.7 Ruled 2026-08-26 — all five, plus the two clock questions the fifth answered
### from evidence rather than judgement

1. **Sequencing — RULED (a): a small batch now, then IMPACT, then the medium items.**
   The batch is 9a, finding 2, finding 8, finding 9b, finding 3's four-part fix, ruling
   4's inlining, and the lens-denominator line ruling 5 (i) requires. All text, all
   installable, no design owed. The deciding fact is that 9a is a defect the kit
   shipped rather than one it inherited. Findings 1, 5 and 6, and ruling 3's baseline
   stamp, follow IMPACT.
2. **Finding 1 — RULED (b): search-for-the-old-value *and* the structural rule.** The
   reconcile pass gains the value search (the enforcement artifact's number, then no
   occurrence of the old value anywhere in the spec set — failure is a file list), and
   the `PROJECT_INDEX.template.md` prohibition is generalized: a number has one home
   and everything else links to it. The two halves do different jobs and the ruling
   takes both — the search is what works on day one and on trees the kit never seeded;
   the prohibition is what stops the class being re-created. Scheduled after IMPACT.
3. **The correction's cause 2 — RULED (a): stamp the baseline with the commit it was
   measured at.** §68's *no new gate run* stands. Verified before the ruling: the kit
   stamps no baseline with a commit anywhere, and nothing in `GATE_RECIPES.md`
   establishes that a project runs CI on pushes to main — so the correction's own
   proposal (re-derive from the first main-branch CI run after merge) is correct for
   the adopter who filed it and inert for any project without that topology. Stamping
   concedes the correction's point — the number was already wrong when the close
   finished — without making the fix depend on a CI shape the kit cannot require. The
   number stops claiming to describe a tree and starts describing a commit; the next
   close's reconcile reads the drift. Scheduled with finding 1.
4. **`mutation-testing` — RULED (a): inline the standing rules, keep the skill as
   depth, correct the claim in `reference/SKILLS.md`.** Verified: 119 lines, an
   MIT-derived condensation, and beyond what §5 already carries it holds the 3–8 sample
   size, never-stack, the escape workflow and the mutation score. Deleting it would
   lose those; leaving it produces a third arc at zero. So §5 takes the rules that bite
   when the loop is hand-rolled — sample size, never-stack, and the safe revert 9a is
   fixing — and the skill stays for depth. `SKILLS.md` currently claims the skill is
   *required since 0.5.0 because `/end-slice`'s mutation-check step invokes it*; two
   arcs of ledger say otherwise, and the row is corrected to what is true. **The
   vendored file is untouched, so no invariant-3 divergence note is owed** — the same
   reasoning that decided 7.4b, and the reason this ruling puts the mechanism in the
   command rather than in the skill that states `Always revert` and names nothing.
5. **The four §63.4 clocks — RULED, two of them from evidence.**

**(i) The three STD lenses — NOT deleted; the clock could not be read, and the reason
is a defect.** The strict reading said delete: arc one (Phase 07) and arc two (Phase
08) both close with no catch named by any of the three. The denominator was then
checked against the adopter's own records and **is not there.** Across both arcs the
phase specs carry **one** lens line in total — Phase 08's arc-level
`unconsumed artifact: clean` / `preserved contract: clean`; Phase 07 has none — while
`end-slice.md` §4 and `REVIEW_LENSES.md`'s preamble both require every review to write
a lens line **including `no lens triggered`** when none applied.

The absence is structural, not an operator lapse. The preamble retires the review
hand-back and carries only a lens **finding** onward ("into wherever the finding
lands"); a `clean` verdict and a `no lens triggered` verdict have **no durable home by
construction**. 0.22.0's instrument fixed attribution for catches and left the
denominator invisible, which is the same half-fix the ninth report names at the hook
level: a fire-proof standing in for a catch-proof. So the two arcs cannot distinguish
*the three lenses ran and found nothing* from *their triggers never matched a slice*,
and three lenses cannot be deleted on a number nobody has.

**Ruled: fix the missing half, then restart the two-arc clock from the first arc whose
denominator is enumerable.** The slice commit body already carries `mutation:` and
`verify:` lines; the lens verdict joins them as a `lenses:` line, which is where every
other per-slice evidence line already survives the session. In the small batch. This
also **retires the ai-news question** — whether that arc counted toward the denominator
never has to be ruled, because the denominator itself was unmeasured on every arc.

**(ii) `change-simplify` — RULED: the criterion was mis-specified, and it is re-written
once, knowingly spending the "no further extension" commitment.** Three arcs of applied
moves (12 / 6 / 2+2+3+1 with one stated skip) and zero *confirmed catches* under a
clock worded for a defect-finding instrument. A pass whose output is **quality** rather
than defects cannot produce a catch in the sense that wording means, so the clock spent
two arcs measuring the wrong property. Re-specifying is an extension in effect and is
recorded as one: the commitment is spent here and cannot be spent again.

**The new clock — two field arcs, final, and two-sided, because it tests the §53
redirect rather than the pass in general.** The redirect exists to end one specific
division of labour — the founding miss was Phase 04 S4's duplicated `LogCaptor` helper,
"nothing to do" from this pass and caught by `diff-review` on the same diff, and the
eighth report recorded the same shape again. So:

- **Positive:** at least one arc records a **Reuse-axis move that names its search** —
  the redirect's own deliverable, and evidence the pass is searching rather than
  eyeballing.
- **Negative, and it is the failure condition:** any arc in which a reuse or
  duplication finding is first raised by `diff-review` or the whole-arc review on a
  diff this pass had already passed over **fails the clock outright**, whatever the
  move count. That is the founding miss recurring, and a third recurrence is the
  answer.

Both halves read off artifacts the kit already requires — per-axis verdicts with the
Reuse search named, and `diff-review` findings carrying step provenance. No catch and
no failure across two arcs → deletion, no further extension, and this time the
criterion measures what the instrument does.

**(iii) CONTRACT — RULED: arc one was not spent.** The pre-registered criterion failed
on its first arc, but the mechanism **named its own repair** (8.1) and that repair
shipped in 0.26.0, so the arc measured a defective mechanism rather than the one on the
clock. Phase 08 adds evidence the rest of it works — the reconcile ran to 12 new
entries, one claim-only promoted to pinned, and the preserved-contract check's negative
case was **proven to fire** — but that is the mechanism functioning, not a catch. The
clock starts at the first field arc run under **0.26.0**, which is neither adopter yet:
both are on 0.24.0. **The adopter update offer is therefore what starts this clock**,
which is a second reason it comes next.

**(iv) The bare-flagging arming bar — RULED from the report's own measurement: the bar
is unmet and the backstop stays log-only.** §52.2 requires **zero** false candidates
across the logging trial and the first field arc. Phase 08's close-out log supplies the
count that was missing from the seventh and eighth reports: 121 lines, and the only
non-clean firings in the entire arc were **4 WOULD-BLOCK lines on a single
documentation commit**, which the adopter names as a false positive. Four, not zero. No
question to either adopter is needed. It is moot twice over: finding 5 shows the window
`stop-check` watches is empty by construction, so arming a control over an empty window
would have armed nothing — the arming question cannot be re-opened until finding 5's
scope fix lands.

**(v) R3.8's aging rule** — untouched by this report as a rule, but note it is the
mechanism that carried finding 7 into the report, and ruling 5's batch item for finding
3 adds the missing clause: an aged entry is re-checked against the upstream artifact
before it is carried.

---

## 71. A perf gate that disables the mutation pass — `tools/close-out-check.py`'s S2
## budgets fail the released kit on this machine, and a timing wobble costs the
## strongest check in the suite — filed 2026-08-26

Found while building 0.27.0 (§70), and filed rather than fixed because it is the
tooling's own defect and not part of that batch's ruled scope.

### 71.1 What was measured

The suite has three S2 timing budgets — unit 1000 ms, docs 1000 ms, stop 1500 ms with
a 5000 ms cap-20 walk — each checked with `if slowest >= …: sys.exit(1)` immediately
after its pass. Measured on this machine over six runs:

| run | unit warm | docs | stop typical | outcome |
|---|---|---|---|---|
| **v0.26.0, released tag, throwaway worktree** | 436 ms | 535 ms | **1918 ms** | **S2 FAILED**, exit 1 |
| 0.27.0 A | 368 ms | **5503 ms** | — | S2 FAILED (docs) |
| 0.27.0 B | 368 ms | ok | **6289 ms** | S2 FAILED (stop) |
| 0.27.0 C | — | — | **6120 ms**, cap-20 **8977 ms** | S2 FAILED (stop) |
| 0.27.0 D | **5328 ms** | — | — | S2 FAILED (unit) |
| 0.27.0 E | ok | ok | ok | **all green**, 22 mutations caught |
| 0.27.0 F | — | — | **6099 ms** | S2 FAILED (stop) |

Two things follow, and only the second is interesting.

**The budgets do not hold on this machine, and that is not a 0.27.0 regression.** The
**released** v0.26.0 fails the stop budget here (1918 ms against 1500 ms) — measured
against the tag in a throwaway worktree rather than argued. And the decisive control:
the **docs** pass is untouched by everything 0.27.0 changed (`docs-check` never calls
`count_record`) and still swung **535 ms → 5503 ms**, a 10× move on identical code.
Same code measured 368 ms and 5328 ms on the unit pass in consecutive runs. This is
machine state, not cost.

### 71.2 The finding, which is the ordering and not the numbers

**A timing wobble silently costs the mutation pass.** Each budget check exits
immediately, and the mutation pass runs *last* — so on any loaded machine the run
ends after the functional passes and **before the only pass that tests whether the
corpus can detect a defect at all.** Invariant 13's instrument is the one a flaky
gate switches off.

That is not hypothetical. It happened three times during this batch, and it mattered:
0.27.0 added a fifth key whose corpus turned out **not to pin its anchor** —
`anchor_dropped_lenses` SURVIVED. The only run that revealed it was the one that got
past S2; four runs before it reported green functional passes and told nobody. The
gap was then closed and verified by driving the mutated and real scripts by hand,
because the suite could not be made to complete.

**This is the ninth report's own finding 5, in the kit's own tooling, one turn
sharper:** there, a control's reach was unmeasured; here, a control *disables another
control*, and the log reads like a failure of the thing being tested rather than a
pass that never ran. A functional-plus-mutation result and a perf result are
different verdicts, and one must not be able to suppress the other.

### 71.3 Options, none ruled

1. **Collect perf, never short-circuit on it.** Run every functional pass and the
   mutation pass unconditionally; accumulate perf breaches and apply them to the exit
   code at the end, so a slow machine still yields the complete correctness signal.
   Cheapest, and it keeps the budget's teeth. **Recommended.**
2. **Reorder** so the mutation pass precedes the budget checks. Fixes this instance,
   leaves the general shape (an early gate hiding a later pass) in place.
3. **Re-calibrate** — median or best-of-N per invocation rather than the slowest
   single one, which is what a background antivirus scan lands on. Worth doing beside
   1 or 2; on its own it only moves the threshold at which the hiding starts.

The budgets exist for a real reason — the stop path runs inside a 30 s hook timeout —
so none of these proposes dropping them.

**Scope checked, not assumed: this is the only suite affected.** `close-out-check.py`
is the sole `tools/` proof with timing budgets; `gate-hook-check.py` and
`skill-ledger-check.py` contain no timing code at all, and the two guard suites' only
use of `time` is `sleep(1.1)` for 1-second-granular mtime ordering, which is a
correctness device rather than a gate. So the fix is one file, and no sweep is owed.

---

## 72. The 0.25.0 guard fix disarms the shell dialect on Windows — found while
## updating the adopter it was written for, and held out of their update — 2026-08-26

Found 2026-08-26 during the ai-news-dashboard update to 0.28.0, by running the fix
against **that project's own recorded payloads** before trusting it. The guard was
reverted to its 0.24.0 body there and the divergence recorded in their `spec/SDLC.md`;
the rest of the update shipped. This section is the kit-side half.

**Severity: high, and it is live in three releases.** 0.25.0, 0.26.0, 0.27.0 and
0.28.0 all carry it. Any Copilot-CLI adopter on Windows running 0.25.0+ has a TDD
guard that **stops guarding every write the CLI reports by absolute path** — which is
how that CLI reports them.

### 72.1 What was measured

`templates/tdd-guard.template.sh`, the relativization added by §64/CLASSIFY:

```sh
nl=$(printf '%s' "$n" | tr '[:upper:]' '[:lower:]')
rr=$(printf '%s' "$SDLC_REPO_ROOT" | tr '\\' '/'); rr=${rr%/}
rl=$(printf '%s' "$rr" | tr '[:upper:]' '[:lower:]')
case "$nl" in
  "$rl"/*) n=$(printf '%s' "$n" | cut -c $((${#rr} + 2))-) ;;
  /*|?:/*)
    log "write outside the repository - not production source: $p"
    continue ;;
```

**Corrected 2026-08-26 while building the fix — this filing claimed two causes and
there is one.** The incoming path *is* backslash-normalized, six lines above
(`n=$(printf '%s' "$p" | tr` ... `)`); I misread its absence. The single cause is the
flavour mismatch:

**The root and the paths are in different flavours.** `SDLC_REPO_ROOT=$(pwd)` in the
hook's MSYS shell yields `/d/aicourse/ai-news-dashboard`; the CLI reports a path that
normalizes to `d:/aicourse/...`. `/d/...` never prefixes `d:/...`, so the match cannot
succeed however the separators are written.

**And it is broader than "backslash paths".** Measured on a bench where `pwd` answers
`/tmp/...` and `pwd -W` answers `C:/Users/...`: the 0.28.0 body also fails on a
**forward-slash** absolute in-repo path (3/5 against the fixed body's 5/5). Any
absolute path fails whenever the two flavours differ; the adopter's backslashes were
how it surfaced, not what caused it.

So `nl` matches neither arm's intent: it falls through to `?:/*`, is logged as
*outside the repository*, and `continue` **skips the write entirely**.

**Measured on a real path from the adopter's own `guard.log`** —
`D:\AICourse\ai-news-dashboard\src\main\java\com\ainews\dashboard\refresh\RefreshOrchestrationService.java`,
a path their guard had genuinely denied before:

| guard body | verdict |
|---|---|
| 0.24.0 (pre-fix) | **DENY** production write without observed red |
| 0.25.0–0.28.0 | *"write outside the repository - not production source"*, **allowed** |

A fix written to *narrow* the guard's scope opened a hole in it. That is the worst
shape a control change can take, because the log line reads like correct behavior.

### 72.2 Scope, checked rather than assumed

- **The Claude/Python dialect is CORRECT and needs no change.**
  `templates/tdd-guard-claude.template.py` normalizes **both** sides
  (`n = p.replace("\\", "/")` beside `root_n = ROOT.replace("\\", "/")`), and its
  root comes from `CLAUDE_PROJECT_DIR` or `os.getcwd()`, which under Windows Python is
  already `D:\...`. Verified empirically on the first adopter 2026-08-26: an in-repo
  absolute path relativizes to `usage_store.py` and is denied.
- **The shell dialect is broken only where the hook shell's `pwd` flavour differs from
  the CLI's path flavour** — i.e. Windows. On a POSIX host `pwd` gives `/home/x/repo`
  and paths arrive `/home/x/repo/...`, so the prefix matches and the fix works as
  designed. The defect is Copilot-CLI-on-Windows, which is exactly the adopter the fix
  was written for.

### 72.3 WITHDRAWN — the "log corruption" was my probe, not the guard

**Filed 2026-08-26, withdrawn 2026-08-27 after measurement.** This section claimed the
guard corrupted backslash paths in its own log and deny text (`` becoming a BEL, so
`cominews` rendered `cominews`). That is **false**, and the claim should never have
been filed on the evidence I had.

What the measurement shows, run in the adopter's own tree with a payload built by
`json.dumps` rather than by hand:

- sent `D:\AICoursei-news-dashboard\src\main\java\cominews\dashboard
efresh\RefreshOrchestrationService.java`
- logged **byte-exact**, `` and `
` intact.

And the decisive check — the only two corrupted lines in that project's entire
`guard.log` are timestamped `2026-08-26T18:03:53Z` and `18:04:15Z`: **both are my own
probes from the day before.** Every line from a genuine session carries
`D:\AICoursei-news-dashboard` uncorrupted.

`log()` was never suspect on inspection either — it is
`printf '%s [%s] %s
' … "$1"`, with the path as an **argument** to `%s`, which
performs no escape interpretation. I wrote the section anyway, from a log line I had
produced myself.

**The actual cause:** my probe's payload was constructed inside a shell-quoted
`python -c` string, and the backslashes were consumed one layer before Python saw
them, so the guard was *sent* an already-mangled path and logged it faithfully. The
guard did exactly the right thing with exactly the wrong input.

**The lesson is the section's own theme pointed at me.** Four times that day a check
passed or failed for a reason other than the one intended, and each time the log told
the truth where the exit code lied. Here the log told the truth and I read my own
corruption back out of it as the tool's. *Evidence produced by the instrument you are
testing, through a harness you wrote minutes earlier, is not independent.* Build
payloads programmatically and confirm a defect against traffic you did not generate —
in this case, the session lines that were sitting in the same file.

Withdrawn with no fix owed. The correction is propagated to the adopter's `spec/SDLC.md`
and to their merged PR, both of which carried the false claim.

### 72.4 Why the kit's own proofs did not catch it

**Corrected: the corpus does have an in-repo absolute case — the bench neutralizes
it.** Case 2c is exactly *"absolute path INSIDE the repo is still production source"*.
It passes on the broken body because `Bench.run` **pins** `SDLC_REPO_ROOT` to the
bench's own Python-flavoured root (`e["SDLC_REPO_ROOT"] = self.root`), so both sides of
the comparison are in the same flavour **by construction** and can never diverge.

No adopter sets that variable. Every one of them takes the `SDLC_REPO_ROOT=$(pwd)`
fallback — the one path the corpus never exercised for classification. A case existed,
a fixture defeated it, and the pass was green for a reason unrelated to the property it
names. That is a sharper and more uncomfortable finding than "the corpus lacked a
case": a fixture convenience silently deleted a control's only coverage.
This is invariant 15 turned on the kit's own tooling: the proof verifies the artifact
and is silent about the environment it will run in. The ninth field report's finding 5
is the same shape — *a fire-proof and a catch-proof are different tests* — one level
further in.

It is also the third instance today of a check passing for a reason other than the one
intended (§70's unpinned `lenses:` anchor, IMPACT's git-ignored fixture bench, this).

### 72.5 Ruled and resolved 2026-08-26/27 — shipped as 0.28.1

1. **Fix shape — the root is resolved in BOTH flavours** (`$SDLC_REPO_ROOT` as given,
   and `pwd -W`), tried in turn, matching on either. One subshell; it cannot regress a
   POSIX host, where the two answers are identical. Proven on a bench where they
   genuinely differ: **3/5 broken, 5/5 fixed**, across backslash-absolute,
   slash-absolute, repo-relative, in-repo test and out-of-repo paths.
2. **Proof-corpus gap — closed, and it was worse than "a missing case".** Case `2c` is
   literally *absolute path INSIDE the repo is still production source*, and it passed
   on the broken body because `Bench.run` **pins** `SDLC_REPO_ROOT` to the bench's own
   root: both sides agree by construction and can never diverge. No adopter sets that
   variable. New cases `24b`/`24c` run with it **unset**, in both path flavours, and a
   mutation dropping the second candidate root is caught **by them**. *A case existed
   and a fixture convenience deleted its coverage* — a sharper failure than absence,
   because the suite named the property and still could not see it.
3. **Release urgency — shipped as its own patch, 0.28.1**, ahead of any further batch.
   Published tarball verified: checksum matches, 44/44, and the shipped guard scores
   **5/5 run out of the downloaded tarball**. The affected adopter re-took the guard
   only after re-proving in their own tree (3/5 → 5/5, deny-armed), which was the
   condition their own spec recorded.
4. **RULED 2026-08-27: the "both dialects" claim needed re-reading, and §64 is now
   corrected.** The Claude dialect's out-of-repo fix was genuinely proven and still
   holds. The Copilot dialect's was proven only against a fixture that could not fail,
   so it **never worked in the configuration adopters run** — 0.25.0 to 0.28.0. §64's
   proof table and its opening claim both carry the correction; nothing else in the
   kit rests on that sentence.

**Two mutations went STALE when the fix restructured their anchor** — *charge
out-of-repo writes as production* and *drop the repo-relative reduction*. The suite
reported them as stale rather than counting them caught, which is the only reason
those two defect classes did not silently lose coverage **inside the patch that
exists because coverage was silently lost**. Both re-pointed; final run 57 cases on
each parser dialect, 21 mutations, 0 stale, exit 0.

**Nothing further is open from this section.** §72.3 was withdrawn on 2026-08-27:
the "log corruption" was my own probe's mangled payload, not a guard defect — see
that section for the measurement and the lesson.

### 72.6 Superseded — the decisions as originally owed

1. **Fix shape.** Normalize the incoming path (`tr '\\' '/'`) **and** resolve the root
   in the same flavour the CLI uses — `pwd -W` where available, falling back to `pwd`,
   or derive it from `git rev-parse --show-toplevel` and normalize both. The fix must
   be proven against a **backslash** path, not a POSIX one.
2. **Proof-corpus gap.** `tdd-guard-check.py` gains Windows-flavoured absolute paths —
   in-repo and out-of-repo, both dialects — and a mutation that deletes the
   normalization must be caught. Without this the fix is unfalsifiable in the same way
   the defect was.
3. **Release urgency.** This is live in four releases and disarms a deny-armed control
   for one of the two adopters. Ship as its own patch release before any further batch,
   or fold into the next? The adopter is holding at 0.24.0's guard body until it is
   fixed **and** re-proven against their path shape, so nothing reaches them until it is.
4. **Whether CLASSIFY's §64 clock is affected.** The out-of-repo classifier was
   field-measured as working on the Claude dialect; on the shell dialect it has never
   worked at all. Any claim resting on "both dialects fixed" needs re-reading.

---

## 73. The medium batch opened — the ninth report's remainder, and its one unruled
## item needs the opposite of the fix it was filed with: narrow the candidates, do not
## widen the window — 2026-08-27

§70.7 ruling 1 sequenced this batch behind the small one and IMPACT. Both shipped
(0.27.0, 0.28.0), the guard re-arm shipped beside them (0.28.1), and both adopters
merged on 2026-08-26 — so this is the last ruled work from the ninth report.

Four items. Three are ruled and need only building; the fourth (finding 5) had no fix
shape, and measuring it before designing one changed the answer.

### 73.1 The three that are ruled, as build notes

- **Finding 1 + ruling 2 — the floor's homes.** `end-phase.md`'s *Coverage floor*
  bullet (line 373) asserts two homes agree — `spec/PROJECT_INDEX.md` **and**
  `spec/SDLC.md` — against the enforcing threshold, while §68's reconcile pass is
  defined over *"Every row of `spec/SDLC.md` Records"*, so a second home elsewhere in
  the same file is outside its population. Ruled (b): the reconcile gains **the value
  search** (find the enforcement artifact's number, then assert no occurrence of the
  old value anywhere in the spec set; failure is a file list), and
  `PROJECT_INDEX.template.md`'s existing one-home prohibition — today one instantiation
  comment about one number, at line 38 — is **generalized to a rule with an observer**.
- **Ruling 3 — stamp the baseline with the commit it was measured at.** §68's *no new
  gate run* stands; the number stops claiming to describe a tree and starts describing a
  commit, and the next close's reconcile reads the drift.
- **Finding 6 — *Risks & Deferred* becomes the reconcile's fourth subject**, beside the
  backlog, *Records*, and the contract-absent direction. Not a new mechanism: the pass
  built in 0.26.0 gains a fourth walk.

Nothing below changes any of those three. They are XS/S and mechanical.

### 73.2 Finding 5, measured over the control's whole installed life

The report measured its own arc. The log is still on disk in the adopter's tree and
covers install-to-date, so the population is enumerable rather than sampled —
`.git/sdlc-close-out/log`, **126 lines** (125 `stop:` lines plus one `docs budget:`
line from the 0.26.0 observer):

| class | lines | what it means |
|---|---|---|
| `clean (no candidate commits)` | **96** (77%) | the window was **empty** — nothing was inspected |
| `clean (0 complete, N bare ...)` | 10 | the window held 1–2 commits, **none carrying a record** |
| `WOULD-BLOCK (bare, log-only)` | **19** | fired — on **2 distinct commits** |
| real catches | **0** | across the control's entire life |

Three facts follow, and the first two are not in the report.

**1. `0 complete`, every single time.** In all 29 stops where the window was *not*
empty, the count of commits carrying a close-out record was zero. The window is not
merely usually empty — **it has never once contained the artifact the mode exists to
inspect.** That is a stronger statement than "the workflow empties it", and it is the
one that decides the fix: `/end-slice` step 7 commits, step 8 runs the fail-closed
`check` on that commit, step 10 pushes. A slice commit is therefore *recorded before it
is pushed and pushed before the session stops*, so it can be in this window only in the
seconds between step 7 and step 10.

**2. The report undercounts its own log by 15 lines and one commit.** It reports *"4
WOULD-BLOCK lines on a single documentation commit."* The log carries **19**, on
**two**: `f419114` x4 and `a5fc4dd` x15, all logged 2026-08-19, both inside the reported
arc. This is the lineage's own theme landing on the report that names it — a number read
off a reading of the artifact rather than off the artifact. It **strengthens** the
finding rather than weakening it.

**3. The 19 lines are 2 events.** `a5fc4dd` is re-flagged at all 15 stops of the session
that made it: there is no de-dup, so the log inflates events roughly 10:1, and a reader
counting lines overstates the false-positive rate by the same factor.

**What the two flagged commits are, checked rather than inferred:**

```
a5fc4dd  docs(sdlc): Phase 08 planned - prompt cache and the real cost per question
         CLAUDE.md | spec/PHASE_08_*.md | spec/PHASE_08_*_NOTES.md | spec/PROJECT_INDEX.md
f419114  docs(phase-08): acceptance 8.1 read the cache - D14 withdrawn, S3 re-scoped
         spec/PHASE_08_*.md | spec/PHASE_08_*_NOTES.md | spec/PROJECT_INDEX.md
```

**Neither touches a single code file.** Both are bookkeeping commits, and the false
positive is the exact shape the script's own comment predicted at build time — *"a docs
commit made in the same session as slice work is a real false-block shape, so this class
logs until proven never to flag one."* The design anticipated it; the field supplied the
count; nothing ever closed the loop.

**4.** Five lines took the `HEAD only, no upstream configured` narrowing. That path is
exercised in the field, not theoretical, and any change must keep it.

### 73.3 What the measurement does to the report's suggested fix

The report proposes: *"Scope `stop-check` to the arc branch's recent commits rather than
to unpushed ones."* On the numbers above that is the wrong direction, for two reasons
that are independent.

**It multiplies the only firings the control has ever produced.** Every firing to date
is a bookkeeping commit. An arc branch contains *more* of them than `@{u}..HEAD` does —
the phase plan, every acceptance record, every close-out docs commit — and none of them
will ever carry a close-out record, because they are not slices. Widening the window
grows the numerator of a control whose numerator is 100% false.

**It breaks the remediation the control prints.** The block reason says *"amend that
commit ... Fix the body before pushing (`git commit --amend` while it is HEAD)"*, and the
comment above the range says so outright: *"unpushed commits - also the remediation
boundary, since the fix is amending a body, legal exactly while unpushed."* On the arc
branch most candidates are already pushed and are not `HEAD`; the instruction becomes
either impossible or a force-push. **The window is unpushed because the remedy is only
legal there.** A fix that widens the window owes a new remedy, and the report does not
supply one.

The measurement points the other way: the window is right and **the candidate set is
wrong.**

### 73.4 Options for finding 5, none ruled

**A. Filter the candidates; keep the window. Recommended.** Skip any candidate whose
changed paths lie entirely inside `spec/` or are the root kit documents (`CLAUDE.md`,
`README.md`) — a bookkeeping commit, never a slice. Verified against the two specimens:
**19 of 19 lines and 2 of 2 commits are eliminated**, driving the false count to zero
without touching the window or the remedy. Two things make this cheap rather than
speculative: the script is copied **verbatim** and carries **zero placeholders**, so a
filter may only use paths the kit itself owns — and `spec/` is exactly that, already
hard-coded in the same file by the 0.26.0 `docs-check` mode (`IDX=spec/PROJECT_INDEX.md`).
The precedent exists. Pair it with the de-dup from 73.2's fact 3 and with a log line
that distinguishes *inspected N, all clean* from *nothing to inspect* — today both print
the word `clean`, which is the finding's opening sentence.

**B. Move the check to pre-push.** Non-empty by construction, and the remedy stays legal
because nothing is pushed yet. But it needs a **git** hook in `.git/hooks/`, which is a
new install surface: not committed, per-clone, invisible to `git clone`, and outside
`.github/hooks/` where every kit-owned hook lives. It also largely duplicates step 8's
fail-closed `check`. High cost for the same target population A already covers.

**C. Widen to the arc branch, and rewrite the remedy** (amend while unpushed and `HEAD`;
otherwise a follow-up correction commit, or defer to the phase-close reconcile). This is
the report's fix made coherent. It is strictly more work than A, and per 73.3 it is only
safe *combined* with A's filter — so it is A plus a remedy rewrite, not an alternative
to it.

**D. Delete `stop-check`.** Defensible on the kit's own clock discipline: 125 stops, zero
catches, every firing false, and §52.2's arming bar (**zero** false candidates) is unmet
by 2 events. The report considered deletion and declined it at interview because the
command-step `check` is fail-closed and separate and went 8/8. The counter-argument the
numbers now supply: the target population — a session that stops between step 7 and step
10 — **has never been observed to occur**, so what would be deleted is a control with no
demonstrated demand as well as no demonstrated reach.

**The recommendation is A, plus the honest log line, plus the de-dup — and then a
pre-registered clock rather than a verdict**, because A is what makes the clock readable
at all: with the false count at zero the bare class becomes armable for the first time,
and a control that goes two more field arcs with no catch gets D applied on evidence
instead of on argument. That sequencing also unblocks §70.7 (5)(iv), which ruled the
arming question closed until finding 5's scope fix lands.

**One property worth stating because it does not hold for the guard:**
`.github/hooks/sdlc-close-out.sh` is **kit-owned and copied verbatim**, so unlike the
TDD guard's instantiated body this fix *does* reach both adopters by ordinary
`/sdlc-update`. No hand-application, no transition note.

### 73.5 The catch-proof half, which is not finding 5's and is the larger half

The report's transferable sentence — **a fire-proof and a catch-proof are different
tests** — is about *Records*, not about `stop-check`. The adoption's row reads *"a fresh
headless session's stop executed the block fail-open and wrote its classification to the
log"*: proof the hook **ran**, recorded as though it settled whether the hook could ever
**catch**. `SDLC.template.md` seeds that wording (line 257: *"Installed: which CLIs, the
fire-proof actually ..."*).

**Corrected while building, and the correction makes the finding sharper rather than
smaller.** The draft of this section claimed the kit demands a catch-proof only for the
coverage floor and for none of its own controls. **That is false, and reading
`sdlc-setup.md` before writing the fix is what caught it.** Every install proof in the
kit is already a catch-proof, and each says so in the same words — *"Prove them the way
every other check is proven — by making them fail"*: the TDD guard's is a production
write with no failing test, seen to be named in the log; the checker's is a commit with
no record, seen to exit 1 INCOMPLETE naming all five keys; and the backstop's is *"end a
session in a repo whose HEAD is an unpushed commit missing a record key and confirm the
log holds `stop: WOULD-BLOCK - defective record` naming the commit."*

So the adopter's row did not follow a weak rule — **it under-recorded a strong one**, and
`SDLC.template.md` invited that by calling the result *the fire-proof* (line 257) when
what it demands is a catch. That much is a naming fix.

**The real gap is the one neither word covers, and the backstop is its perfect
specimen.** Its install proof genuinely catches — because the operator *constructs* an
unpushed commit missing a key. In ordinary operation `/end-slice` commits, checks and
pushes in one step, so that state essentially never arises: 96 of 125 stops had nothing
in the window at all. **The proof builds the very population whose natural occurrence is
the open question.** That is §72's lesson one level up — there a fixture pinned
`SDLC_REPO_ROOT` so both sides agreed by construction; here a proof constructs the
violation it then catches. A catch-proof establishes the control *can* fire; it says
nothing about *reach*.

So the batch's portable change is a third thing recorded beside the other two — a
**reach note**: whether the flagged state arises in ordinary operation, or was built for
the proof. *"Constructed for the proof; not yet observed arising on its own"* is a
legitimate answer, and unlike the two proofs it is a claim the next close can check. It
is prose in *Records* plus one clause in each install step, not a mechanism.

### 73.6 Cost, named up front

| item | where | size |
|---|---|---|
| Finding 1 — value search + generalized one-home rule | `end-phase.md`, `PROJECT_INDEX.template.md` | S |
| Ruling 3 — baseline commit stamp | `SDLC.template.md`, `end-phase.md` | XS |
| Finding 6 — *Risks* as the reconcile's 4th subject | `end-phase.md` | XS |
| Finding 5 (option A) — filter + de-dup + honest log | `close-out.template.sh` | S |
| Finding 5's proof — a **catch** case, not a fire case | `tools/close-out-check.py` | S |
| The reach note in *Records* (+ catch-proof naming) | `SDLC.template.md`, `sdlc-setup.md` | S |

The proof row is not optional and is the reason finding 5 is S rather than XS: a filter
that silently skips too much is the same defect one layer down, and §72's lesson is that
a fixture which cannot fail is worse than a missing case.

**Checked rather than assumed, and it inverts the expected gap.** The suite's 15 stop
cases *do* prove the mode catches — `stop_defective_logs_wouldblock`,
`stop_bare_with_guard_flagged`, `stop_defective_armed_blocks`,
`stop_defective_below_head_flagged` all assert a flag on a commit that earned one. What
the corpus contains **no case of** is the thing the field produced 19 times: **a
bookkeeping commit present in the window that must NOT be flagged.** Every case pins
what the mode fires on; not one pins what it must stay silent about. That is the same
shape as §72's case `2c` — the corpus names the property and cannot see the failure —
and it is why the filter's proof must be a **negative** case (`spec/`-only commit in the
window, `WOULD-BLOCK` absent, alongside a code commit in the same window that is still
flagged), not another firing case.

### 73.7 Decisions owed

1. **Finding 5's shape** — A (recommended), B, C, or D. A is measured to eliminate 19/19
   false lines with a discriminator the file already uses.
2. **Clock or verdict.** With A, does `stop-check` go on a pre-registered two-arc clock
   (no catch → delete, per D), or is it simply kept? The recommendation is the clock,
   pre-registered here.
3. **Does the catch-proof requirement generalize** to every installed control in
   *Records*, or only to the close-out hook? Recommended: generalize — it is the
   report's own transferable sentence, and the coverage floor already proves the shape
   works.
4. **Release shape** — one 0.29.0 carrying all four items, or the three ruled ones now
   and finding 5 behind its decision.

### 73.8 Ruled 2026-08-27 — all four, each as recommended

1. **Finding 5 — option A: narrow the candidates, keep the window and the remedy.** A
   candidate whose changed paths lie entirely inside `spec/` or are the root kit
   documents (`CLAUDE.md`, `README.md`) is a bookkeeping commit and is skipped before
   classification. With it: de-dup, so a commit already logged in this session is not
   re-logged (73.2's fact 3, measured at 15 lines for one commit); and the log line
   splits, so *inspected N, all clean* and *nothing to inspect* stop printing the same
   word — which is the sentence the finding opens with.
2. **A pre-registered two-arc clock, not a verdict.** Written out below, because a clock
   whose denominator is unstated is the defect §70.7 (5)(i) had to rule around.
3. **The catch-proof generalizes to every installed control.** *Records* carries a
   catch-proof beside the fire-proof for each control it lists — the report's own
   transferable sentence, and the coverage floor's *prove it fires — once* is the
   working precedent.
4. **One release, 0.29.0**, carrying all four items plus the catch-proof half, with the
   pre-tag `/kit-check` over the combined scope.

**The clock, pre-registered.** Two field arcs run under the release carrying the filter.

- **Denominator, and it is now readable, which is the point of the split log line:** an
  arc's denominator is the number of stops whose window was **non-empty**. The old log
  could not supply this — 96 empty and 29 inspected stops printed the same verdict.
- **Positive (the catch):** at least one arc in which `stop-check` flags a commit that
  genuinely lacked its close-out record and was a slice commit rather than bookkeeping.
- **Failure by falsity:** a false candidate in either arc fails §52.2's arming bar. The
  filter is incomplete, gets fixed, and the clock **restarts once**. A second false
  candidate after that is deletion — the same evidence D rests on, arrived at honestly.
- **Failure by unreadability, and it is deliberate:** if both arcs close with a
  denominator of **zero**, the clock is not extended — it is **deletion**. A window that
  never contains anything is precisely the finding, and letting an unreadable clock run
  forever is how this control reached 125 stops without a verdict.
- **No catch across two readable arcs → delete `stop-check`** (option D). The
  fail-closed `check` at `/end-slice` step 8 is untouched by any outcome here; it is a
  separate control and went 8/8 in the field.

**Not ruled here, because it is not owed yet:** whether the bare class arms. §70.7
(5)(iv) closed that question until this fix lands; it re-opens at the first arc whose
false count is zero, and not before.

### 73.9 Built 2026-08-27 — and three things the building found

All four items plus the reach note, shipped as 0.29.0. The parts that went as ruled are
in the CHANGELOG; what follows is only what the build learned that the design did not
know.

**1. The first cut of the filter cost 3.5 seconds, and the measurement is the only
reason it is not in the release.** Reading each candidate's paths took a second `git
show` beside the body's `git log`, i.e. **two processes per candidate** — and this file
already carries a warning about exactly that, from 2026-08-10: a grep-per-counter draft
cost ~1.7 s per invocation on Windows, which is why the ten counters share one awk pass.
Measured on a purpose-built 20-candidate repo, five runs each:

| variant | 20-candidate walk |
|---|---|
| no filter at all | 4188 ms |
| filter as first written (two processes per candidate) | **6868 ms** |
| filter folded into the body read (one process) | **4186 ms** |

The stop path runs inside a **30 s hook timeout** and the cap is 20 candidates, so this
was real and not noise. The fix reads body and paths from **one** `git show
--name-only --format='%B%n<marker>'` and classifies both in the existing awk, which
also means the filter now costs *nothing measurable* — 4186 against 4188. §71's ruling
was that a timing wobble must not suppress a correctness pass; it was never that timing
stops mattering, and the S2 budgets are what surfaced this.

**2. It was caught by measuring, not by reviewing.** The suite went green with the slow
version — every case passed, all 28 mutations caught — and the only signal was an S2
budget this repo has documented as unreliable on this machine. Had §71's fix not landed
first, the run would have exited at the budget **before the mutation pass**, and the
slow version would have shipped with a weaker result than the fast one. §71 paid for
itself inside one batch.

**3. A `git show --name-only` on a merge commit prints no paths**, so a merge falls to
"not bookkeeping" and stays a candidate — the safe direction, and the same one an empty
commit takes. Every existing stop case in the corpus commits `--allow-empty`, so **all
fifteen of them are pathless**, which is why the filter had to grow `commit_files`
before its own cases could exist. That is the same shape as §72's case `2c`: the bench
could not construct the input the defect needed.

**On the corpus gap, corrected from 73.6.** The expectation was that the suite would
lack a catch case. It had four. What it lacked was any case pinning what the mode must
stay **silent** about — the exact configuration behind 19 of 19 field firings. Five
cases and five mutations close it, and three of those mutations had to be re-pointed
when the one-process refactor moved the lines they targeted, which is 0.28.1's lesson
arriving on schedule.

---

## 74. LENS opened — mechanical counterparts for the review lenses: what a linter can
## decide, what needs a reference index, and what the code graph must never be asked —
## 2026-08-29

Opened on the owner's question of 2026-08-29: give the review lenses concrete checks to
work with, with Language Server Protocol named as the vehicle and Understand Anything's
knowledge graph raised as the cheaper follow-up. Both were **measured before anything
was designed**, and the measurement reorders the work: the substrate the question
started from cannot produce a check at all, the substrate nobody proposed is the
strongest and is already in the tree, and the third is disqualified for this use by its
own edge census. The theme continues §73's — *a control's proof constructs the state it
catches* — one step earlier: **an instrument's input is not its denominator, and
improving what a lens can see does nothing about a lens nobody can tell whether it
ran.**

### 74.1 The three substrates, measured

**(a) Linter rules — deterministic, already installed, already the best performer.**
`reference/GATE_RECIPES.md`'s *Runtime-standards rules* already names per-language rule
IDs whose subject matter is three of the eight lenses': ruff `E722`/`BLE001`/`B904` and
the bandit `S` family; ESLint `no-empty`, `no-eval`,
`@typescript-eslint/no-floating-promises`; `CA1031` with `-warnaserror`; checkstyle
`EmptyCatchBlock` + `IllegalCatch` with find-sec-bugs. Deterministic, versioned, same
input to same output, and enforced by the gate and the edit-time hook with no new
command.

**(b) LSP — real on both CLIs as of 2026-08, and asymmetric.** Claude Code configures
servers by plugin: `.lsp.json` at the plugin root or an inline `lspServers` object in
`plugin.json`, `command` + `extensionToLanguage` required, and a `diagnostics` field
(default `true`) that pushes diagnostics into context after edits. Project scope exists
— `claude plugin install <name> --scope project` writes `enabledPlugins` into
`.claude/settings.json`, so it travels with a clone — but **servers start only after the
workspace is trusted**. Copilot CLI takes `.github/lsp.json` (project, travels with a
clone) or `~/.copilot/lsp-config.json` (user): an `lspServers` map of `command`, `args`,
`fileExtensions`, with `/lsp show`, `/lsp test <name>`, `/lsp reload` to verify. Its
documented capability set is **navigation** — definition, references, hover, rename,
document and workspace symbols, implementation, incoming/outgoing calls — and **lists no
diagnostics**.

Neither CLI bundles servers. Of the owner's four languages, Python (pyright) and JS/TS
(typescript-language-server) are turnkey on both sides; **Java (jdtls) and C# (Roslyn LS
/ OmniSharp) are custom configuration on both sides and pull a JDK or a .NET SDK onto
every adopter machine.** The kit's entire runtime dependency list today is git, `sh`,
python, and a JSON parser.

Decisive for the question as asked: **neither CLI exposes a non-interactive LSP query.**
GitHub's documentation describes no programmatic interface; Claude's is a model-facing
tool. An LSP-backed lens yields no exit code, no countable denominator, and nothing
`tools/` can drive — invariant 13 gets no purchase on it and §73.8's catch-proof cannot
be satisfied. LSP improves what a reviewer sees; it is not a check.

**(c) The Understand Anything graph — disqualified for reference resolution, measured.**
Measured on the frozen real pair (`impact-fixture-source/knowledge-graph.json`, UA
2.9.4, TFit at `d75d9cf`, 116 files): 331 nodes, 544 edges. Edge census: `contains` 215,
`exports` 90, `imports` 76, `tested_by` 38, `related` 37, `documents` 33, **`calls`
31**, `depends_on` 9, `inherits` 6, `configures` 6, `deploys` 2, `triggers` 1.

- 183 function nodes; **17 (9%) are ever the target of a `calls` edge**; 7 are the
  source of one.
- 210 symbol nodes (function + class); **116 (55%) carry no incoming edge other than the
  structural `contains`.**

Ask that graph whether anything consumes a given function and it answers **no** for
roughly nine functions in ten that are in fact called. The *unconsumed artifact* lens's
failure mode is precisely a false "no consumer" claim, and the lens's own recorded
specimen is one: a status entity with no production writer, filed as dead and deleted.
Wiring the graph in as the authority would industrialize the defect the lens exists to
catch.

It is also the wrong *kind* of artifact. Nodes carry `summary`, `tags`, `complexity`,
`languageNotes` — prose — and import edges carry `"weight": 0.7`, a heuristic. It is a
model-authored architectural narrative pinned to a commit hash, not a resolved index, so
two regenerations of one tree need not agree and a check built on it has **no stable
denominator** — the exact defect §54 put three lenses on a clock for. Staleness
compounds it where it matters most: `SOURCE.md` preserves the quirk deliberately —
`usage_pricing.py`, four new test files, the Phase 08 spec and `.claude/settings.json`
all in `changedFiles` with no matching node. The unconsumed-artifact lens asks about
artifacts *the arc just introduced*, which are by construction the nodes a pre-arc graph
cannot hold.

**§66 already ruled this correctly and proved it.** The adapter walks *any* edge type
one hop rather than trusting `calls`; responsibilities 6 and 7 make unmatched files and
staleness loud; `tools/impact-check.py` carries a mutation named
`partial_reported_as_complete`. Promoting the graph to a reference authority for a lens
would contradict a decision the kit has already proof-tested.

### 74.2 What §54 already measured, and why it sets the order

> **Runtime-standards recipe — CONFIRMED CATCHES, KEEPS.** … The recipe is the
> lineage's best-performing rule, and its thesis — mechanize what can be mechanized —
> is the one every field report keeps re-proving.
>
> **The three lenses — zero attributed catches in three arcs; deletion candidates.**

The three lenses on that clock are *logging and swallowed errors*, *untrusted input*,
and *secrets and exposure* — and GATE_RECIPES already names mechanical rules covering
all three subjects in every language the kit carries a gate recipe for. For the three
lenses closest to deletion, the mechanical counterpart lives in the same repository,
covers the same subject matter, and is the artifact that actually caught things. That
reframes the question this section opened with: not *how do we feed these lenses better
data*, but **what is the residue a rule cannot express, and has anyone written it
down?**

### 74.3 Step 1 — the lens↔rule map

For each of the eight lenses × each language carrying a gate recipe (Python, TS/JS, C#,
Go, Java, Rust), state which part of the lens mechanizes, name the rule ID, and state
what is left over for the reader. Expected shape from the current lens text — to be
derived at build time, not from this list (§4a):

- **fully mechanizable:** logging and swallowed errors; secrets and exposure
- **partly:** error propagation; untrusted input
- **not:** verify the denominator; shared state under concurrency beyond what SpotBugs
  and the Roslyn analyzers already offer; the disposal-intent test and the unconsumed
  artifact — the last two for the reason step 2 addresses

It lands in *Runtime-standards rules*, which is **adoption-only** — read at
`/sdlc-setup`, never re-applied — so it cannot disturb an arc in flight. Setup already
consumes that section in both modes (New mode's Round 2; Existing mode's measured
violation-count delta), so the plumbing exists and the cost is the table plus at most
one sentence. The recipe's existing fire-proof — "one deliberate violation must fail the
lint run" — stays as written.

### 74.4 Step 2 — LSP find-references, as a pre-registered trial

Both kit-written reference lenses turn on *does anything still reference this?*, and
`REVIEW_LENSES.md` already concedes that its own recommended method is unreliable:

> a caller-grep undercounts — a framework-wired reader is a consumer the grep never sees

That is the one question grep structurally cannot answer, and it is where the confirmed
catches are: the seventh report's only lens-named catch was `unconsumed artifact`.

Scope: those two lenses only; Python and JS/TS only; Java and C# held pending a measured
startup cost, since jdtls and the Roslyn server are the two that add a language runtime
to the adopter's machine and the two with no official plugin on either side. Honest
bound, stated before the trial rather than after: **LSP narrows the framework-wiring gap
and does not close it** — Spring annotation wiring, DI by configuration, and reflection
stay invisible. The claim under trial is *fewer false "no consumer" calls*, never *a
correct denominator*.

This runs under §5's trial-protocol rule (pre-registered value criterion), **not** the
ENF ramp: nothing here is enforcement, so there is no logging trial, no arming bar, and
no deny ramp. Delivery asymmetry is the build's main cost and its main hazard — Copilot
takes a `.github/lsp.json` the kit writes into a directory it already owns; Claude Code
takes a plugin install plus a workspace-trust gate whose failure mode is the server
simply not starting, which is the silent-inertness shape §61 and §72 both paid for. Any
offer must state how the adopter checks it is live (`/lsp show`, `/lsp test`, the
`/plugin` Errors tab).

### 74.5 Step 3 — the UA graph as lens triage, never as verdict

74.1 (c) disqualifies the graph as an authority. It has a cheaper role the adapter's
existing read already pays for: choosing *where to look*.

- **`tested_by` (38 edges)** is a signal LSP does not supply at all — production symbols
  with no test edge, as a place to look first.
- **File-level `imports`** (76 edges over 67 file nodes) is the densest and most
  trustworthy layer, and is already what blast radius uses.
- **`tags`** (`entry-point`, `api-handler`, `tested`) can inform *which lenses are worth
  running on this diff* — a triggering question, not a concluding one.

The rule, and it must appear in any text that ships: **the graph chooses where to look;
a deterministic check decides what is true.** Sparsity is survivable for ranking and
fatal for verdicts, and an unqualified sentence here is one the next reader promotes.

### 74.6 The clock collision, and why step 1 clears it

The three STD lenses sit on a final two-arc clock, re-started 2026-08-26 (§70.7 (i))
from the first arc whose denominator is enumerable; the instrument that makes it
enumerable — the `lenses:` close-out key — shipped in 0.27.0 and no arc has closed under
it yet. Editing those three lenses now would restart that clock a third time, which is
the failure the re-start was itself a response to.

Step 1 does not touch them. It lands in an adoption-only reference doc;
`REVIEW_LENSES.md` — the one installed reference file — is untouched; and an existing
adoption's linter config is unaffected, because rules are adopted per project at setup
or gate time and never re-applied. The map can therefore be built now and the clock
still reads on schedule.

The map also improves the ruling when the clock does read: "delete or keep" becomes "is
the residue this rule cannot express worth a lens?" — a question with an artifact behind
it.

### 74.7 Cost named up front

**Step 1:** `reference/GATE_RECIPES.md` (*Runtime-standards rules* — the map); at most
one sentence in `commands/sdlc-setup.md`, both modes already reading the section; a
`/kit-check` consistency rule (every lens with a mechanizable half names a rule for each
language carrying a gate recipe, and no rule is named for a language with no recipe). No
new files, both READMEs untouched, `[adoption-only]`.

**Step 2:** a new offer and decline record in `commands/sdlc-setup.md`; a
`.github/lsp.json` template plus the Claude-side plugin instruction;
`reference/COPILOT.md` mapping rows; both READMEs' trees; MANIFEST regenerated.
`[installable]`, and the first kit feature ever to require a per-language binary the kit
does not ship.

**Step 3:** text only, inside the lens hand-back `/end-phase` already prints.

### 74.8 Value criteria, pre-registered

- **Step 1:** a field arc in which a rule adopted from the map fires on a defect whose
  lens would have been the only other detector. Failure: two arcs in which the map's
  rules add violations but no arc records a catch attributable to a rule the map added —
  the map is then documentation, and documentation of rules is what GATE_RECIPES already
  was.
- **Step 2:** an `unconsumed artifact` or `disposal-intent` finding in a field arc that
  names find-references as its method **and** records that a caller-grep would have
  missed it. Failure by falsity, and it is the one that matters: any arc in which an
  LSP-sourced "no consumer" claim proves wrong closes the trial. A reference index that
  produces a confident wrong answer is worse than a grep that produces an admittedly
  uncertain one — that is the whole of 74.1 (c), turned on the replacement.
- **Step 3:** an arc whose lens hand-back names a graph-sourced starting point for a
  finding something else then confirmed. Explicitly the weakest of the three: "helped
  the reviewer look in the right place" is the unfalsifiable claim §54 went looking for
  and could not find, so this gets **one** arc and is dropped if the record cannot carry
  it.

### 74.9 Owner decisions owed before the build

- **(a) Sequencing.** Step 1 now with steps 2 and 3 behind it (recommended — step 1 is
  deterministic, dependency-free, adoption-only and clock-safe, and it is the only one
  of the three that answers the question as the owner posed it); or all three as one
  batch; or step 2 first, on the grounds that the two reference lenses are where the
  confirmed catches already are.
- **(b) Map breadth.** All six languages carrying gate recipes (recommended — Go and
  Rust rows already exist in the runtime-standards list, and omitting them creates the
  asymmetry the next reader files as a finding); or the owner's four (Java, Python, C#,
  JavaScript); or only the two step 2 would also cover.
- **(c) The catch-proof question.** Does §73.8's generalization require anything beyond
  the recipe's existing fire-proof for a lint rule? Recommended: **no, and say so in one
  sentence** — for a rule the deliberate violation is both proofs at once, and leaving
  it unstated invites a later reader to invent a second ritual.
- **(d) Step 2's scope if it runs.** Python + JS/TS only, Java and C# held pending a
  measured jdtls/Roslyn startup cost (recommended); or all four at once; or decline the
  LSP direction and keep steps 1 and 3.
- **(e) Whether step 3 ships at all.** Its criterion is the weakest by construction. One
  arc and drop (recommended), or hold it entirely until step 1's criterion reads.

### 74.10 Ruled 2026-08-29 — all five; step 1 builds now and the other two stay filed

1. **Sequencing — RULED (a): step 1 now, steps 2 and 3 behind it.** The lens↔rule map
   is deterministic, dependency-free, adoption-only, and the only one of the three that
   answers the question as it was posed. It is also the clock-safe move: it lands in
   `reference/GATE_RECIPES.md` and leaves `REVIEW_LENSES.md` — the installed file
   carrying the three STD lenses on their final two-arc clock — untouched, so the clock
   re-started 2026-08-26 still reads on schedule under the `lenses:` key that shipped in
   0.27.0 and has not yet had an arc close under it.
2. **Map breadth — RULED (a): all six languages carrying a gate recipe.** Python,
   TypeScript/JavaScript, C#, Go, Java, Rust. Go and Rust rows already exist in the
   runtime-standards list; a map that skipped them would be the asymmetry the next
   reader files as a finding, and the marginal cost is two columns of rule IDs.
3. **The catch-proof question — RULED (c): no new ritual, said in one sentence.** For a
   lint rule the deliberate violation is the fire-proof and the catch-proof at once —
   the state it flags is the state that was constructed — so §73.8's generalization is
   already satisfied by the section's existing *prove the adopted set* paragraph. Saying
   so explicitly is what stops a later reader inventing a second ceremony for it.
4. **Step 2's scope if it runs — RULED (d), and it is now moot until step 1's criterion
   reads.** Recorded so the answer is not re-derived: Python + JS/TS only, with Java and
   C# held pending a measured jdtls/Roslyn startup cost, because those two add a JDK or
   a .NET SDK to every adopter machine and the kit's whole runtime dependency set today
   is git, `sh`, python, and a JSON parser.
5. **Step 3 — RULED (e): one arc, then dropped if the record cannot carry it.** Held
   with step 2. Its criterion is the weakest by construction and 74.1 (c) is the reason:
   a graph that answers "does anything consume this?" with *no* for nine called
   functions in ten cannot be promoted past triage on a claim as unfalsifiable as
   "it helped the reviewer look in the right place."

**Built by this batch:** the map itself in `reference/GATE_RECIPES.md`; one sentence in
`commands/sdlc-setup.md` pointing both modes at it; and a `/kit-check` consistency rule.
Nothing installed changes shape, no new placeholder, no new file.

---

## 75. The skill-ledger proof has been dead since 0.24.0 — the batch that caught one
## proof rotted by the launcher split introduced the same rot in the tool beside it,
## and six releases of `/kit-check` read it as sound — filed 2026-08-29

Found 2026-08-29 by running the `tools/` suites during a readiness review, which is the
first time all six have been run in one sitting. Five hold. The sixth has not completed
a run since 0.24.0 shipped on 2026-08-15. The artifact it proves is sound — that was
established separately, and 75.2 says how — so this is an instance of the class §61.4
named at its own meta-level: *a proof that certifies the wrong artifact is a hook that
never fires, one level up.* Here it is one level up again, because the reading pass that
should have noticed cannot notice this kind of failure at all.

### 75.1 What was measured

`python tools/skill-ledger-check.py`, run at `d014dc2`. The six Copilot cases pass. Then:

```
FAIL  claude: valid payload appends an ISO-stamped line, exit 0
        - rc=127 err=sh: .github/hooks/sdlc-skill-ledger.sh: No such file or directory
Traceback (most recent call last):
  File "tools/skill-ledger-check.py", line 121, in main
    n = io.open(ledger_of(repo2), encoding="utf-8").read().count("\n")
FileNotFoundError: ... proj2/.git/sdlc-skill-ledger.jsonl
```

The mechanism: `load_bodies()` returns `blocks[0]["hooks"][0]["command"]` from
`settings.template.json`'s `Skill` block, and `run()` executes that string as the hook
**body**. Since 0.24.0 the string is a bare launcher — `sh
.github/hooks/sdlc-skill-ledger.sh` — and the body it used to hold moved to
`templates/skill-ledger-claude.template.sh`. The suite now drives a path that does not
exist in its own bench, and the uncaught `FileNotFoundError` **aborts the run**, so the
three Claude cases after the failure — second-line append, unset `CLAUDE_PROJECT_DIR`,
`CLAUDE_PROJECT_DIR` without `.git` — have not executed since either. One dialect of one
control has been entirely unexercised for two weeks and six releases: 0.25.0, 0.26.0,
0.27.0, 0.28.0, 0.28.1, 0.29.0.

### 75.2 The shipped artifact is sound, established separately

`templates/skill-ledger-claude.template.sh` was driven directly against the same
measured payload rather than inferred from reading it. With `CLAUDE_PROJECT_DIR` set to
a repo root it appends one ISO-stamped line carrying the payload verbatim and exits 0;
with it unset it prints `SDLC skill ledger did NOT record this activation: ...` on stderr
and exits 2. Both branches behave as the artifact's header claims.

And the artifact has not moved: `git log v0.24.0..HEAD` over both
`skill-ledger-claude.template.sh` and `skill-ledger.template.json` is empty. So the
exposure is **six releases shipped with a control unproven**, not a defect that slipped
past a dead proof. That is the §72 distinction landing the other way this time, and it
is the reason this is filed rather than hot-fixed: the loss is coverage, not
correctness.

### 75.3 Why the kit's own checks did not catch it, which is the larger half

**(1) `/kit-check` reads; it does not run.** The command opens by declaring itself "an
agent **reading pass**, not a grep suite", and invariant 13's enumerated population
explicitly includes "the `tools/` proof suites". Reading a suite establishes that it
*states* its negative cases. It cannot establish that it *executes*. And
`skill-ledger-check.py` still reads as a model proof: payload fixtures measured on the
bench rather than invented, both dialects' loud branches exercised, a newline assertion
carrying its own reason. Every pre-tag pass since 0.24.0 would have read it and passed
it — §65, §69, and the 0.27.0 and 0.28.0 passes among them. This is the command's own
prime directive — *an all-clear from a check that cannot fail proves nothing* — turned
on the command itself.

**(2) The commit that broke it is titled for catching the same defect next door.**
`19a2a7a` (PIN, §61) reads "…the proof tool's index decay caught with it": it found
`gate-hook-check.py` driving a `PostToolUse` index that 0.21.0 had silently re-pointed,
and repaired it to locate blocks by matcher and read the body from its new template
home. That tool's docstring now documents the split verbatim ("split 2026-08-15"). The
suite sitting beside it in the same directory, reading the same file for the same
reason, was never opened. §4a's rule — derive the edit map mechanically, never from the
plan's own list — was applied to the batch's **product** and not to its **proofs**, and
the batch's own finding was the strongest available signal that the proofs were in
scope.

### 75.4 Scope, checked rather than assumed

Two suites read `settings.template.json`: `gate-hook-check.py` (fixed in 0.24.0) and
`skill-ledger-check.py` (this defect). The other four each read a single-body template
that was never split — `close-out.template.sh`, `sdlc-impact.template.py`,
`tdd-guard.template.sh` + `.json`, `tdd-guard-claude.template.py`. **There is no third
instance of this defect.**

The general defect in 75.3 (1) covers all six, and the other five were run the same day
to bound it: `gate-hook-check` OK; `tdd-guard-claude-check` OK, mutations caught;
`tdd-guard-check` 57 cases under each of two parsers, all passed, mutations caught;
`impact-check` 17 cases and 13/13 mutations; `close-out-check` 53 cases (26 unit, 7
docs, 20 stop) with 18/18 mutations, 0 survivors, 0 stale, correctness green and only
the §71 timing budgets breached — under three concurrent suites, which is the load §71
described. That run is also the first field exercise of §71's fix: the budgets were
missed and the mutation pass still completed, which under the pre-§71 code it would not
have.

### 75.5 The fix, and the open half

The artifact fix has one shape, and it is the sibling's:

- read the Claude **body** from `templates/skill-ledger-claude.template.sh`;
- keep locating the `Skill` block by matcher (already done) and **assert the block's
  command is a bare launcher naming that file** — the property `gate-hook-check.py`
  already pins for the gate, so the split cannot silently reverse;
- keep the launcher itself under test rather than merely unused: assert the path it
  names is the file `sdlc-setup.md` installs.

The open half is what makes a dead suite loud. Options:

1. **`/kit-check` runs the suites and quotes their exit codes.** One step; invariant
   13's population already names them; it closes exactly the measured failure mode.
   Cheapest. **Recommended.**
2. **A release-step gate.** Stronger — it cannot be skipped by scoping `/kit-check` to
   selected entries — but there is no release script to hang it on today, so it would
   ship as prose, which is the thing this repo keeps concluding does not work.
3. **Both**, 1 as the routine pass and 2 as the tag-time backstop.
4. **Neither; re-run by habit.** Recorded so it is not rediscovered as an option: it is
   what has been in force since 0.14.0, and it produced this section.

### 75.6 Decisions owed

- **(a) Fix shape.** All three bullets above (recommended — the middle one is what
  prevents the recurrence, and it costs one assertion); or minimal, re-pointing at the
  body file and leaving the launcher unpinned.
- **(b) Loudness.** Option 1 (recommended), 2, 3, or 4.
- **(c) Does §71's accumulate-don't-short-circuit fix generalize?** This suite *aborted*
  on an exception rather than reporting and continuing, which is why three cases
  vanished silently rather than failing visibly. Recommended: **generalize the crash
  half only** — an unexpected exception in one case reports and the run continues; the
  timing-budget half stays with `close-out-check.py`, the only suite that has budgets.
- **(d) Release shape.** `tools/` is kit-development only, so a fix there carries **no
  VERSION bump** (the `b6a81a9` precedent, which said so explicitly). Recommended: fold
  into whatever ships next; nothing installed changes.
- **(e) Does the unproven window need a note where adopters read?** Recommended: **no.**
  The artifact never changed and never failed, and the CHANGELOG's entry classes are
  `[installable]` and `[adoption-only]` — both defined by what an adopted project holds.
  A note about a kit-development proof would be the first entry in that file about
  something no adopter has.

### 75.7 Ruled 2026-08-29 — all five; the fix and its loudness ship together

1. **Fix shape — RULED (a): all three bullets.** The suite reads the Claude body from
   `templates/skill-ledger-claude.template.sh`; it asserts the `Skill` block's command
   is the bare launcher naming that file — the property `gate-hook-check.py` already
   pins for the gate, so the split cannot silently reverse a second time; and it asserts
   the launcher's path is the one `commands/sdlc-setup.md` installs, so the launcher
   stays under test rather than merely unused. The middle bullet is the one that
   prevents the recurrence and it costs a single assertion.
2. **Loudness — RULED (b), option 1: `/kit-check` runs the suites and quotes their exit
   codes.** Invariant 13's population already names the `tools/` proof suites, so this
   is the population's own check finally executing rather than a new obligation. It
   closes exactly the measured failure mode: a suite that cannot complete now reports a
   nonzero code into the pass that has been reading it as sound for six releases. The
   step carries the runtime facts measured 2026-08-29 — the guard suites sleep 1.1 s per
   case, `close-out-check.py` ran ~70 minutes under concurrent load, and all six buffer
   stdout, so they run with `python -u` — because a step whose cost surprises the runner
   is a step that gets skipped, and skipping is what option 4 already proved.
   Option 2 stays refused for the reason it was filed with: there is no release script
   to hang a gate on, so it would ship as prose.
3. **The crash half — RULED (c): generalize it, and only it.** An unexpected exception
   in one section now reports as a `CRASHED` line and the run continues to the next,
   with the exit code carrying it; the run no longer ends at the first traceback taking
   every later case with it silently. This is §71's accumulate-don't-short-circuit
   applied to the failure shape that produced §75, and it goes into **all six** suites,
   because the property that made this invisible — cases that never ran also never
   printed — is a property of the harness, not of this suite. The timing-budget half
   stays where it is: `close-out-check.py` is the only suite with budgets.
4. **Release shape — RULED (d): no VERSION bump for the `tools/` half.** `tools/` is
   kit-development only (invariant 12), so the suite fix and the crash guard change
   nothing an adopter holds — the `b6a81a9` precedent, which said so explicitly. They
   fold into whatever ships next, which is this batch's §74 step 1.
5. **A note where adopters read — RULED (e): no.** The artifact never changed and never
   failed across the unproven window, and both CHANGELOG entry classes are defined by
   what an adopted project holds. An entry about a kit-development proof would be the
   first in that file about something no adopter has.

---

## 76. The tenth field report triaged — all six stand, three need their fix re-aimed,
## and a seventh finding the report did not make sits on a final clock — 2026-09-01

`FIELD_REPORT_2026-09-01.md` (`sdlc-kit#10`, filed 2026-09-01) is the **tenth** field
report and the **seventh** from the first adopter, covering their Phase 09 — 7 slices, 23
commits, 1 PR — written against **0.30.0**, which is genuinely what they run: the 0.30.0
update landed, was re-stamped when the first attempt did not take, and the whole arc ran
under it. Six findings, a priority table, two findings withdrawn by the report itself.

**This is the first report in the lineage with no collision.** Every prior report since
the seventh arrived against a release two or more behind and spent most of its triage on
findings already fixed. This one is current: nothing in it is closed by shipped work, no
premise is false against the text it quotes, and no suggested fix is an option already
ruled against. What the triage owes instead is **aim** — three findings name the wrong
file, the wrong trigger, or claim more damage than the artifact allows — plus one finding
the report missed.

**Its theme, and it is the sharpest statement of the lineage so far:** *a rule that lives
in only one artifact erodes silently, and the kit's own controls are now the main source
of that erosion.* The eighth report said the kit never makes a number reconcile; the
ninth said the kit never verifies a step could have caught anything; this one says the
kit **splits contracts across artifacts and only the restated half survives** — and for
the first time the ledger can prove it, per skill, per session.

### 76.1 The arc, as measured

762 → **845** tests, coverage floor 63 → **67** (measured 67.87%), mypy 0 errors over 18
→ 19 files, `[tool.mypy]` flags 2 → **11**, backlog 128 → **121**. Close-out records
**7/7 complete** on all five keys. Three new controls shipped, each made to fail. Two
ratified owner decisions re-derived mid-arc and found **wrong** before either did damage.
Eleven friction entries — the largest harvest of any arc, and three of the six findings
exist only because of it.

**None of the six findings is about the work**, which is now the fifth consecutive report
where that is true. All six are about the process taxing or under-specifying itself.

### 76.2 The three corrections — each one changes what the fix is

**Finding 3 — the F841 collision — STANDS, but its cited trigger is wrong and its named
home is the wrong file.**

- *Correction A, and it is the useful half.* The report says `end-slice.md` §5
  *"prescribe[s] adding throwaway statements"*. It does not. Read at HEAD, §5 prescribes
  taking a **new guard, branch, or error path** and *"delet[ing] or invert[ing] it once"* —
  a *removal*, which never produces an unused local. The 53 × `F841` construction came
  from mutating a **size ratchet**: a check whose only way to disagree is to make the
  counted thing **bigger**, so the mutation must *add* statements. That is not a bad
  choice of mutation; it is the only available one for a counting check. So the collision
  is narrower and more interesting than filed — it fires exactly where the artifact under
  mutation is a **counting or sweeping check**, which is **finding 5's third case**.
  Findings 3 and 5 are one slice's two halves and the fix should be one edit, not two.
  (The S6 recurrence — inverting a condition — is the same shape: the inverted branch
  orphans the local the live branch consumed.)
- *Correction B.* The priority table names `settings.template.json` for the
  licence-honouring option. That file wires the launcher and carries no linter
  invocation. `{{HOOK_LINT_CMD}}` lives in `templates/claude-gate.template.sh` and
  `templates/copilot-hook.template.sh`, with the recipe in `reference/GATE_RECIPES.md`.
  A licence-honouring gate hook is a **two-dialect** change plus a recipe change plus
  `tools/gate-hook-check.py` cases — which is why the cheap half of the fix (name the
  collision and the module-level form in §5) is the one to take first.

**Finding 6 — the stale graph — STANDS, reduced to its small half; the damage claim does
not survive the template's own text.** The report says the view *"degrades into a
plausible-looking wrong answer rather than an absent one"*. `templates/SDLC.template.md`
→ *Architecture impact view* already says the opposite, in the artifact the adopter is
quoting from: **PARTIAL** is defined as *"the footprint was computed and something is
missing **and named**: files the graph does not know, **or a graph that may predate the
work**. The counts are printed with their denominators … so incompleteness is loud rather
than inferred"*, and *"A `COMPLETE` summary says the picture was drawn, never that the
change is correct."* The adapter reported `PARTIAL` with the reason on every run of the
arc. That is the designed behavior, working, and it is exactly the fire-proof/catch-proof
distinction the ninth report taught: the staleness was **loud**. What is genuinely
missing is one sentence — **no artifact anywhere names a regeneration trigger** — and
that is an S, in the template plus the two `end-phase.md` sites.

**Finding 2's *Homes* line is right and incomplete, and the omission is the whole of
§76.3.** The report names `commands/end-slice.md` §6 and `skills/change-verify/SKILL.md`.
The same split exists one step earlier, in `change-simplify`, where it is measurable and
where it lands on a **final, no-extension clock**.

### 76.3 The seventh finding — the report's own mechanism, found in `change-simplify`,
### where it threatens a clock that cannot be extended again

The report proves finding 2 with a differential: the part `end-slice.md` §6 **restates**
survived into all four records; the part living only in the skill did not. Run that same
differential on step 3 and it fails harder — **and this time the skill was dispatched.**

`commands/end-slice.md` §3's prescribed record line is:

> `quality: <N moves applied | nothing to do | skipped — reason>`

`skills/change-simplify/SKILL.md` requires considerably more (lines 139–140, 158–159):

> - **Per-axis verdicts** — one line per axis, even when the answer is clean, and for
>   Reuse the line names what was searched (the added symbols checked, and against
>   what) […] the Reuse axis line naming its search.

Measured against the arc's seven `quality:` lines, read off the slice commit bodies:

| | recorded |
|---|---|
| slices recording a `quality:` line | **7 / 7** |
| lines matching §3's prescribed form | **7 / 7** |
| lines carrying **per-axis verdicts** | **0 / 7** |
| Reuse-axis moves applied and named as such | **2** (S4, S6) |
| Reuse lines **naming their search** | **0** |

S4 records `1 move applied (Reuse — extracted the comment-strip the diff duplicated …)`
and S6 records `3 moves applied (1 reuse: duplicate repo-root expr …)`. Both name the
axis and the duplicate. Neither names **what was searched, and against what** — which is
the entire point of the §53 redirect, whose founding miss was a duplicated test helper
this pass eyeballed and `diff-review` then caught on the same diff.

**Why this is worse than finding 2, not a milder version of it.** Finding 2's mechanism
is *the skill was never loaded*, and the ledger supports it — one dispatch in five
sessions. Here the ledger shows **five dispatches in five sessions**. The skill was
loaded, run, and produced real moves; the half of its contract that had no home in the
command **still did not reach the record**. So "dispatch the skill" is not the fix for
this class. The durable record line is, and only the command specifies that.

**And it is load-bearing.** The `change-simplify` clock (§70.7 (ii)) is *two field arcs,
final, two-sided, and the no-further-extension commitment is already spent.* Its
**positive** criterion is, verbatim: *"at least one arc records a Reuse-axis move that
names its search."* Arc one of that clock has now run, and it records two Reuse-axis
moves and **zero named searches**. On a strict reading the positive half is unmet — but
what the arc actually measured is a record line that never asked for a search, which is
the same instrument defect that forced ruling (i) to restart the lens clock in the first
place. **The kit is about to delete a pass for failing a criterion its own record line
made unrecordable.** See the decision owed.

**Home:** `commands/end-slice.md` §3, alongside finding 2's §6 — one edit, both steps,
because they are the same defect and a fix to one leaves the other as the counter-example.

### 76.4 The six that stand, as build notes

**1 — the refactor licence, seventh recurrence. STANDS in full; both homes verified.**
`templates/tdd-guard-claude.template.py:223-225` and `templates/tdd-guard.template.sh:300-307`
both revoke on any test edit, in both dialects. `commands/end-slice.md` §§3/5/6 name the
licence **nowhere** — verified by grep across the file. `templates/SDLC.template.md:196`
states *"revoked by the next test edit"* as flat truth with no close-out qualification.
The report's claim that §5's mandated order cannot be executed without re-declaring is
correct and is the new half: §4 fixes tests → §5 writes production → and §5's own restore
touches tests again. Three declarations in one slice is what that costs. **Option (a) —
a close-out-scoped licence — is the one that removes the tax; option (b) only prices it.**
(a) is a two-dialect guard change with proof cases in both suites; (b) is three sentences.
Ruling owed.

**2 — `change-verify`'s missing third verdict. STANDS, verified end to end.**
`skills/change-verify/SKILL.md:184` carries the three-way verdict with *"must never be
folded into the first"*; §6's record line asks only for a verdict per behavior naming the
shell. Read off the four `verify: ran` records: **all four name the shell, none contains
a "not exercised"**, and S6's records three passes over a slice whose IMAP path was
deferred behind a seam by a ratified decision in the same arc. The report's inference —
followed from memory of the command, not loaded — is supported by the ledger and is the
right one. **Take the suggested fix as filed**, and take §76.3's alongside it.

**3 — the F841 collision. STANDS as corrected** (§76.2). Fix the cheap half in §5 with
finding 5.

**4 — the docs-only slice through the full loop. STANDS.** `commands/next-slice.md` §4
opens with *"Read `spec/TESTING.md` — fresh, every time"* before a loop with nothing in
it, and §2 — the one owner halt, where scope is already settled — has no docs-only branch
to declare. Note that §4 **already knows this class exists**: its characterization
paragraph warns against a slice that *"quietly takes the zero-form a docs edit takes"*.
The kit has the concept and no declaration point for it. The suggested fix is the right
shape; the M is real, because the short-circuit must not become an escape hatch a code
slice can take.

**5 — step 5's zero-form on a sweep. STANDS, and the adopter already invented the form.**
S7's record reads `mutation: 1 check seen to fail — the exit-criteria sweep, fed an
injected line anchor in a scratch copy, fired on exactly that line`. §5 has two branches
(a new guard; a characterization slice) and this is neither. The fix is to name the third
case in the language the arc already used. **Merge with finding 3** per §76.2.

**6 — the stale graph. STANDS, reduced** (§76.2). One sentence in the template naming a
regeneration trigger, echoed at the two `end-phase.md` sites.

### 76.5 The arc read against the standing clocks — three move for the first time

**(i) The three STD lenses — the restarted clock is READABLE for two of three, and arc
one is spent for those two.** §70.7 (i) restarted the clock *"from the first arc whose
denominator is enumerable"* and shipped the `lenses:` commit-body line to make it so.
That line is present **7/7** this arc — the instrument works. Read across the seven
records:

| lens | applications recorded | catches |
|---|---|---|
| `secrets and exposure` | **3** (S3, S4, S6) — all `clean` | 0 |
| `untrusted input` | **2** (S3, S4) — all `clean` | 0 |
| `logging and swallowed errors` | **0** | 0 |

So `secrets and exposure` and `untrusted input` are on **arc one of two, at zero
catches**, with a real denominator for the first time in the clock's life. The third is
still unreadable, and the reason is structural in the same way ruling (i) found: the
preamble requires *"one line per lens **applied**"*, so a lens whose trigger never matched
writes nothing, and *never triggered* remains indistinguishable from *never considered*.
**Do not restart the clock again for that** — two of three are now measurable, and a lens
whose trigger has not matched a slice in nine phases is answering the deletion question
by a different route. Recorded here so the next arc's read is against a stated baseline.

**(ii) `change-simplify` — arc one of the final clock has run, and it is ambiguous by the
kit's own fault.** Positive half: two Reuse-axis moves, zero named searches (§76.3) —
unmet as worded. Negative half: **not triggered, verified.** The two candidate backlog
entries minted by `diff-review` on diffs this pass had passed over are a comment-accuracy
finding about two allowlists that are *deliberately* different (it argues **against**
unification) and a duplicated-hazard finding in a file **outside the slice's diff**, which
is outside `change-simplify`'s stated scope. Neither is the founding miss recurring. So:
**no disqualifying event, and a positive half the record line could not carry.** Ruling
owed — and the honest options are to count the two moves as satisfying it, or to fix the
record line and read arc one again next arc.

**(iii) CONTRACT — arc one IS spent, and the mechanism demonstrably engaged.** §70.7
(iii) started the clock *"at the first field arc run under 0.26.0"*; this arc ran under
0.30.0, so it counts. The adopter completed the backfill walk before the arc (32
confirmed entries across eight surfaces), and the arc's preserved-contract check ran on
**9 pins across 4 touched surfaces, each verified present and passing**. §56.2's second
criterion — *"within two arcs a phase touching a contract surface must demonstrably
encounter its entries"* — is **met on arc one**. No catch, which is not required by that
half. Arc two decides the first half.

**(iv) IMPACT — arc one ran with a graph that was stale for the entire window; my read is
it does NOT count, and finding 6 is why.** §66.6 pre-registers *"an arc without a usable
graph cannot exercise the feature and does not count against it"*, and asks for at least
one owner-reported comprehension event across two such arcs. This arc: adapter ran at
every prescribed site, `PARTIAL` every time, graph built before the *previous* phase
merged, **zero comprehension events reported**. A graph that predates the previous arc
cannot show this arc's neighborhood, so the feature was never actually exercised — the
same reasoning ruling (i) used for the lenses. **Fix the instrument (finding 6), then
start the clock.** This is the third clock in a row whose first reading was blocked by a
missing half of its own instrument, which is itself worth saying out loud.

**(v) `mutation-testing` — third consecutive arc at zero dispatches, and §70.7 ruling 4
already priced it.** That ruling inlined the standing rules into §5 and kept the skill as
depth, saying in terms that *"leaving it produces a third arc at zero"*. It has. **The
report's corroboration is already-ruled and owes nothing.** What is new is the other
direction, and it is a **confirmed catch for the 0.26.0/0.29.0 inlining**: the arc's
records show every inlined rule being followed by sessions that never opened the skill —
S6 records a stated sample (`5 of 64 characterization pins`), S3 records
*"restored by inverted edit, never git checkout — both paths carried uncommitted slice
work"*, and S5 records *"path verified clean beforehand, restored by git checkout, tree
confirmed clean"*. That is §5's safe-revert rule and its `git status --short` precondition
being executed exactly as written, on their first field arc, by an operator who never
loaded the skill. **The 9a fix works, measured.** Record it against §70.7 ruling 4.

### 76.6 Decisions owed

1. **Sequencing.** The natural batch is small and text-only: finding 2 + §76.3 (one edit
   across §3 and §6), findings 3+5 merged (one edit in §5), finding 6 (one sentence, two
   echoes). That is four files and no design. Findings 1(a) and 4 are the two that carry
   design and both are M. Ship the text batch first, or hold for finding 1?
2. **Finding 1 — (a) or (b)?** (a) a close-out-scoped licence the guard honours, in both
   dialects with proof cases in both suites — removes a tax now at seven recurrences in
   one arc. (b) name the licence in §§3/5/6 — three sentences, makes the cost predictable
   and does not reduce it. The adopter explicitly declined to close this by absorption a
   third time. Recommend (a), with (b)'s sentences shipped alongside it, since the
   template's unqualified "revoked by the next test edit" has to change either way.
3. **§76.3's clock question, and it is the one that cannot wait.** The
   `change-simplify` positive criterion asks for a named search that the record line
   never asked for. Options: (α) count arc one's two Reuse-axis moves as satisfying the
   positive half and let the clock run to arc two on the corrected record line;
   (β) fix the record line and re-read arc one against arc two and three — an extension
   in effect, on a commitment already spent once; (γ) hold the criterion strictly and
   let arc two decide alone. Recommend (α): the redirect's *deliverable* — a Reuse move
   found on a diff, twice — is on the record, and only its *evidence-of-search* wording
   is unmet, for a reason that is the kit's defect and not the pass's.
4. **§76.5 (iv) — does an arc with a whole-arc-stale graph count against IMPACT?**
   Recommend **no**, consistent with (i) and (iii): fix the instrument first.
5. **Tell the adopter what is already ruled.** `mutation-testing`'s zero-dispatch
   corroboration was ruled 2026-08-26 and needs no third recurrence; their friction entry
   can close as *ruled upstream* rather than age another phase — the same courtesy §70.2
   extended for finding 7.

### 76.7 Ruled 2026-09-01 — all five, and ruling 4's second half needed a measurement
### before it could be built

1. **Sequencing — RULED: finding 1 first, then the text batch, all in one release.**
   The owner inverted the recommendation deliberately: the licence hazard is at seven
   recurrences in one arc and has been deferred behind a text batch twice already, so it
   leads. Everything else rides the same release. **Finding 4 is OUT** and holds for the
   next one — this release already carries a two-dialect guard change with proof cases in
   both suites, two record-line fixes, the §5 merge, and the impact-view work; finding
   4's short-circuit has to be one a code slice cannot take, which is its own design
   question, and it would interleave with the same three `end-slice.md` steps everything
   else is already editing.
2. **Finding 1 — RULED (a), with (b)'s sentences shipped alongside**, as recommended. A
   close-out-scoped licence the guard honours, in both dialects, with proof cases in
   `tools/tdd-guard-check.py` and `tools/tdd-guard-claude-check.py`; and §§3/5/6 name the
   licence as a precondition regardless, because `templates/SDLC.template.md:196`'s
   unqualified *"revoked by the next test edit"* has to change either way and a guard
   change that leaves the prose asserting the old rule is the §63 defect exactly.
3. **§76.3's clock question — RULED (α).** Arc one's two Reuse-axis moves count as
   satisfying the `change-simplify` positive criterion. The redirect's *deliverable* — a
   Reuse move found on a diff, twice — is on the record; only its *evidence-of-search*
   wording is unmet, and that is unmet because `end-slice.md` §3's record line never
   asked for a search. **This is not an extension**: the no-further-extension commitment
   stays unspent, the clock's two arcs still run, and arc two is read against the
   corrected record line this release ships. The negative half was checked and is **not
   triggered** (§76.5 (ii)).
4. **IMPACT — RULED: no, a whole-arc-stale graph does not count against the clock.** As
   recommended, and consistent with rulings (i) and (iii): fix the instrument, then start
   the clock.

   **Its second half — "help adopters turn auto-update on" — was ruled on a premise that
   does not hold, and the measurement changes what gets built.** Verified directly
   against the plugin source at
   `~/.claude/plugins/marketplaces/understand-anything/understand-anything-plugin`,
   independently of the adopter's own account of it (which it confirms):

   - `autoUpdate` **defaults to `false`** (`packages/core/src/persistence/index.ts:148`).
   - Setting it `true` enables exactly two things, and **neither writes the graph**.
     `hooks/hooks.json`'s `PostToolUse` entry runs
     `hooks/post-tool-use-auto-update.mjs`, whose entire output is a
     `hookSpecificOutput.additionalContext` string telling **the model** to read
     `hooks/auto-update-prompt.md` and do the merge by hand. The `SessionStart` entry is
     a staleness comparison that `echo`s the same instruction.
   - The `PostToolUse` entry carries **`"matcher": "Bash"`**. A commit issued through the
     PowerShell tool is a different tool and matches nothing, so on a PowerShell-primary
     project the commit trigger never fires at all — the adopter measured this both ways
     (a probe commit through Bash fired the reminder; their real arc commits did not).
   - `hooks/auto-update-prompt.md:3` describes itself as *"triggered automatically by the
     post-commit hook"*. **There is no post-commit hook anywhere in the plugin.**

   So `autoUpdate: true` is **auto-remind, not auto-update** — necessary, not sufficient,
   and on Windows/PowerShell close to session-start-only. Telling adopters to flip it and
   stopping there would put the kit in the position its own field reports keep catching:
   prose asserting a mechanism the artifact does not have.

   **RULED (owner, on the measurement): offer the flag AND own the trigger.** Two halves:
   `commands/sdlc-setup.md` detects a `.ua/` or `.understand-anything/` config, offers to
   set `autoUpdate: true`, and states in one place what it does and does not do; and the
   kit names its **own** regeneration trigger at the phase boundary, which is finding 6's
   actual ask and is independent of whether the plugin's reminder ever arrives. The third
   option — shipping a deterministic baseline-advancer of the kit's own, as the adopter
   built for themselves — is **refused**: it would put the kit in the business of
   maintaining a vendor's graph format, and the adopter's own version needed a
   tree-sitter-fidelity self-test to be safe (it caught two real extractor bugs before
   shipping). That is a vendor's job.

   **The vendor defect itself is not the kit's to fix** and is correctly filed against
   that plugin's repository, as the report says. What the kit owes is not depending on it.
5. **Tell the adopter what is already ruled — RULED: yes.** `mutation-testing`'s
   zero-dispatch corroboration was ruled 2026-08-26 (§70.7 ruling 4), which anticipated a
   third arc at zero in terms. Their friction entry closes as *ruled upstream* rather than
   ageing another phase — the same courtesy §70.2 extended for the ninth report's finding
   7. Goes in the issue reply alongside the §76.2 corrections and the §76.5 clock
   readings, since three of those readings are about their arc and they cannot derive them
   from their own tree.

### 76.8 The batch, as scoped

**LIC — the tenth report's batch.** One release. In order:

1. **Finding 1** — the close-out licence. `templates/tdd-guard-claude.template.py` and
   `templates/tdd-guard.template.sh`; proof cases in both `tools/` suites;
   `commands/end-slice.md` §§3/5/6 naming it; `templates/SDLC.template.md`'s Records
   paragraph qualified.
2. **Finding 2 + §76.3** — the two record lines. `commands/end-slice.md` §3 (per-axis
   verdicts, the Reuse search) and §6 (`not exercised: <what, or "nothing">`), each
   restating the half of its skill's contract that has been measured not to survive
   otherwise.
3. **Findings 3 + 5, merged** — `commands/end-slice.md` §5's third case (a slice whose
   deliverable is a sweep or a check owes a made-to-disagree run of *that*), carrying the
   `F841` collision and the module-level form, since a counting check is exactly where
   both bite.
4. **Finding 6 + ruling 4's second half** — `templates/SDLC.template.md`'s *Architecture
   impact view* names a regeneration trigger; `commands/end-phase.md` steps 2 and 6 echo
   it; `commands/sdlc-setup.md` offers `autoUpdate` with its measured limits stated.

Out: finding 4. Also out: any kit-owned graph writer (ruling 4).

### 76.9 Built 2026-09-01 — and the one thing the build found that the ruling did not
### cover

**Built as scoped in §76.8**, in the ruled order. Four things worth recording beyond the
edit list.

**(a) The close-out licence's shape, decided at build time.** The ruling said "a
close-out-scoped licence the guard honours"; it did not say what bounds it. A licence
that survives every test edit is, on its face, a session-long bypass of G1 — so the
design keeps every bound the refactor licence has (a counted green behind it, session
scope, the declaration line logged on every write) and adds one the refactor licence
does not need: **every test edit it survives is counted, and the count is logged.**
`close-out license SURVIVED a test edit (N this session)`. No cap, because a cap that
denies mid-close-out re-creates the defect being fixed and no evidence exists for a
number; the count is what makes a licence held open past its step **visible in review**
rather than silent. That is deliberately a catch-proof rather than a fire-proof, which
is the ninth report's lesson applied to the fix for the tenth's.

**(b) The build invalidated a pinned property, and it was re-pointed rather than
dropped.** `tools/tdd-guard-claude-check.py` case 4b pins §48/§50.1: the deny message
names the behavior-preserving route **by case**, never narrowed by a phase word, because
operators who read "close-out" concluded the licence was close-out-only. The new deny
sentence necessarily contains "close-out". The pin's *premise* changed — there is now a
genuinely close-out-scoped licence — but the defect it guards is still available, so 4b
was re-pointed to the property that actually protects it: the unqualified case sentence
must be present **and must precede** any occurrence of "close-out". A matching `32b` was
added to the shell suite, which had no equivalent. Deleting 4b because the change broke
it is exactly what the disposal-intent lens exists to catch.

**(c) Two mutation anchors went stale and were re-pointed, in both suites.** The licence
condition line changed in both dialects, and both suites' *"drop the green requirement"*
anchors pointed at the old text; the shell suite's session-clear anchor went stale the
same way. Both suites report a stale anchor rather than passing over it (§75.7), which is
how these surfaced immediately — the third time that reporting has paid for itself.
**Four new mutations** cover the new behavior in each dialect: revoke the close-out
licence on a test edit; stop counting the survivals; let it write without a green; and
(shell) log a close-out write as a refactor one.

**(d) The open half the ruling did not reach: the new record lines have no observer.**
`tools/close-out-check.py` is **structural presence only** by design — it asserts the
five keys are present and non-empty and says so in its own output (*"this does not verify
the evidence is true"*). So the `not exercised:` half of `verify:` and the `reuse:` half
of `quality:` are, today, rules with no observer — which is the exact shape §76.3
criticised and the report's own cross-cutting theme. **Not built, deliberately**, because
making the checker require a sub-key inside `verify: ran` would fail every existing
adopter record and every fixture in the suite, and a migration is a design question the
sequencing ruling did not open. The honest options for the next batch are (α) leave it as
prose and read arc two's records to see whether restating in the command was sufficient —
which is the measurement §76.3 says the command line alone *does* determine, and the
cheapest way to find out; (β) a **log-only** observer on the `docs-check` precedent
(§68), which breaks nothing and makes the omission visible; (γ) a hard requirement with a
stated cutover commit. **Recommend (α) then (β):** arc two is already going to be read
against the corrected line for the `change-simplify` clock, so the measurement is free,
and (β) only earns its place if that reading shows the restatement was not enough.
Recorded as the batch's known limit rather than discovered later as a gap.

**(e) Finding 3 is sharper than the report knew: the colliding rule is one the kit
itself recommends.** The build went looking for where a project decides to enable
`F841`, and found it in the kit's own **lens↔rule map**, shipped six days ago in 0.30.0
— the *unconsumed artifact* row recommends exactly that rule family in all six languages
(`F401`/`F811`/`ARG`, `@typescript-eslint/no-unused-vars`, `IDE0051`, `U1000`,
`UnusedPrivateMethod`, `dead_code`) as the mechanical half of a review lens. So this is
not a project's linter choice colliding with the kit; it is **two sections of the kit
colliding**, one recommending a rule and the other mandating a step the rule blocks,
neither aware of the other. That is the report's cross-cutting theme found inside the
kit's own reference file, and it is the strongest single instance of it. Cross-referenced
both ways: `GATE_RECIPES.md`'s row now names the collision and the module-level form at
the point a project turns the rules on, and §5 names the row so the step's reader knows
the rule is recommended rather than incidental. Neither is weakened — enabling the rules
is still right.

---

## 77. §71's stop budget fails on an IDLE machine at the same number it fails under
## load — the "timing wobble" explanation has been carrying a stable 3× step change
## since 0.27.0 — filed 2026-09-01

Found while running `/kit-check` before the 0.31.0 release (§76.8's batch). Filed
rather than fixed: `tools/close-out-check.py` is outside that batch's ruled scope, and
this is the tooling's own defect — the same reason §71 was filed rather than fixed.

### 77.1 What was measured

The 0.31.0 pre-release run of `tools/close-out-check.py` breached the stop budget
**twice**, and the second run is the one that matters:

| run | conditions | stop typical | verdict |
|---|---|---|---|
| A | three other proof suites running concurrently | **6399 ms** | S2 PERF, exit 1 |
| B | **nothing else running** — every other python killed first | **6344 ms** | S2 PERF, exit 1 |

Run B was made specifically to remove load as the explanation, expecting a large drop.
It moved **55 ms, under 1%.** Correctness in run B was complete and clean: 26 unit
cases, 7 docs cases, 20 stop cases, **28/28 mutations caught, 0 survivors, 0 stale, 0
crashes** — the suite's own closing line, *"the correctness results above are
unaffected"*, is true and is the reason this is not a release blocker.

### 77.2 The finding, which is not the number but the explanation attached to it

**The suite prints, and this repo has twice accepted, that these budgets are
*"unreliable under load"* — and run B has no load.** Set the five measurements this
repo holds side by side:

| source | stop typical |
|---|---|
| §71, **released v0.26.0**, throwaway worktree | **1918 ms** |
| §71, 0.27.0 run B | 6289 ms |
| §71, 0.27.0 run C | 6120 ms |
| §71, 0.27.0 run F | 6099 ms |
| §77 run A (0.31.0, loaded) | 6399 ms |
| §77 run B (0.31.0, **idle**) | 6344 ms |

Five of the six cluster inside **300 ms of each other**, across three releases, on
loaded and idle machines alike. That is not a wobble; that is a **stable ~3.3× step
change between v0.26.0 and 0.27.0** that has never been attributed to a cause. §71's
own decisive control — the docs pass swinging 535 ms → 5503 ms on identical code — is
real evidence of wobble, and it is what made *wobble* the standing explanation. It has
since been doing duty for a second phenomenon it does not explain.

**Why this matters beyond a red exit code.** The budgets are not arbitrary: §71 records
that they exist because *"the stop path runs inside a 30 s hook timeout."* At 6.3 s the
control still fits — comfortably, and nothing observed in the field suggests otherwise
— but the margin has quietly gone from ~16× to ~5×, and the artifact that would have
said so is the one being explained away. A budget that fails every run teaches its
reader to skip the line, which is how the skill-ledger proof stayed dead for six
releases (§75).

### 77.3 What is NOT claimed

- **Not a 0.31.0 regression.** `templates/close-out.template.sh` and
  `tools/close-out-check.py` are both untouched by §76.8's batch — verified by
  `git diff --stat`, empty for both.
- **Not attributed.** 0.27.0 added the fifth record key and 0.29.0 added the
  bookkeeping filter, whose own measurement (§73.9) reported 4186 ms against 4188 ms
  for the filtered-vs-unfiltered pair — itself well over the 1500 ms budget and
  recorded at the time as costing "nothing measurable", which was true of the *filter*
  and silent about the *baseline it sat on*. That is a lead, not a cause. Bisecting the
  step change is the work this section asks for and does not do.
- **Not a claim that the budget number is wrong.** It may be right and the code slower;
  it may be miscalibrated. Deciding that is §71.3 option 3, still unruled.

### 77.4 Decisions owed

1. **Rule §71.3 option 3 (re-calibrate), which has been open since 2026-08-26.**
   Median or best-of-N per invocation rather than the slowest single one. Option 1
   shipped and works — the mutation pass now completes and reported all 28 — so the
   only thing still broken is the verdict.
2. **Attribute the step change before re-calibrating, not after.** Re-calibrating first
   would set the new threshold from a number nobody has explained, which is the
   *recorded-value-with-no-enforcing-artifact* defect (invariant 14) committed against
   the kit's own tooling. One bisect across v0.26.0 → 0.27.0 → 0.29.0 → HEAD, in a
   throwaway worktree, answers it.
3. **Until both are done, a release note is owed on every run**: `/kit-check` should
   report this suite as **correctness-green / perf-red (§77)** rather than as a pass or
   a failure, because it is currently neither and both prior releases resolved the
   ambiguity by informal judgement. 0.30.0 shipped over this same breach (§75, recorded
   as "under three concurrent suites"); 0.31.0 does the same, now with the load
   explanation withdrawn.

### 77.5 The bisect, run 2026-09-04 — there is no step change to bisect

§77.4's first two items asked for a bisect across v0.26.0 → 0.27.0 → 0.29.0 → HEAD before
any re-calibration. It was run in six throwaway worktrees, one per tag, with a harness
that loads each tree's own `tools/close-out-check.py` and runs **only** its `stop_pass` —
no unit pass, no docs pass, no mutations — so each release is measured as it shipped, and
the per-case times are kept rather than collapsed to a max.

| tag | n (excl. cap) | median | p90 | max | cap-20 walk |
|---|---|---|---|---|---|
| v0.26.0 | 14 | **1129 ms** | 1301 | 1312 | 4177 ms |
| v0.27.0 | 14 | **1131 ms** | 1266 | 1303 | 4187 ms |
| v0.28.1 | 14 | **1142 ms** | 1286 | 1307 | 4190 ms |
| v0.29.0 | 19 | **1133 ms** | 1300 | 6168 | 4203 ms |
| v0.30.0 | 19 | **1163 ms** | 1324 | 1370 | 4226 ms |
| v0.31.0 | 19 | **1132 ms** | 1454 | 1465 | 4285 ms |

**The median does not move: 1129 ms at v0.26.0, 1132 ms at HEAD, across six releases and
the two changes §77.3 named as leads.** The 0.27.0 fifth record key and the 0.29.0
bookkeeping filter cost nothing measurable — 0.29.0's own §73.9 reading was right. The
only real growth in the whole window is the cap-20 walk, 4177 → 4285 ms (**+2.6% over six
releases**), which is nowhere near its 5000 ms budget. Every isolated run is **under**
both budgets, including HEAD's.

### 77.6 What the number actually is: `max()` over a distribution with one ~5 s stall

The full suite reports ~6300 ms for the same code these worktrees measure at ~1450 ms, so
the difference is a property of the run, not of the release. Three measurements, all on
HEAD, all on the same machine within minutes of each other:

1. **Stop pass alone, twice in one process:** typical **1467 ms**, then **1420 ms**. Run
   the unit and docs passes in between and the third stop pass reports **5560 ms** — with
   its wall time essentially unchanged (51 s → 55 s). The time did not spread; it landed
   somewhere.
2. **Where it lands is random.** Printing every case in run order: in one run the stall
   fell on `stop_complete_clean` (case 3 of 20) at **6156 ms** with all nineteen others
   between 1.08 and 1.46 s; in another it fell on `stop_repeat_flag_dedups` (case 19) at
   **6469 ms**. Same code, same order, different victim.
3. **The same case, run 40 times in one process:** min 1076, **median 1132**, p90 1263 —
   and **exactly one** invocation at **6203 ms**. One outlier in forty, about +5.0 s, on a
   distribution otherwise tight to ±200 ms.

So the reported statistic is `max()` over ~19 samples of a ~1.1 s distribution that
carries roughly one +5 s OS stall per suite run. It catches the outlier nearly every time,
which is exactly why it looked *stable* across releases and *identical* on a loaded and an
idle machine (§77.2's run A vs run B, 6399 vs 6344): both runs were measuring the stall,
not the script. §71's 1918 ms at v0.26.0 was not a faster release — it was a run whose
stall happened to miss.

**This retires the finding as filed and answers §77.4 items 1 and 2 together.** There is
no step change, so there is nothing to attribute before re-calibrating, and the
*"unreliable under load"* line was wrong in a second way: the stall is real but it is not
load. What remains is that **`max()` is the wrong statistic for a budget** — which is
§71.3 option 3, now supported by a cause rather than by an unexplained number.

**What the fix should be, for the owner's ruling.** The budgets exist because the stop
path runs inside a 30 s hook timeout, and the honest measurement of that risk is the
typical invocation, not the worst sample the OS happened to interrupt. Options, in the
order they are worth taking: **(α)** report the **median** of the stop invocations against
the 1500 ms budget and print the max beside it as an observation, not a verdict —
one-line change, immune to a single stall, and it would have read green at every tag in
the table above; **(β)** best-of-3 per case, which costs three times the stop pass's 51 s
for the same answer; **(γ)** raise the budget number, which is the one option the
measurement argues against — the median has not moved in six releases, so a raised budget
would be calibrated to an artifact of the sampling rather than to the script. **Recommend
(α).** The cap-20 budget needs nothing: it is measured on a single case, it is stable, and
it has 700 ms of headroom.

Not done here, because it is a change to the tooling rather than a measurement: §77.4
item 3's release note, and the `/kit-check` line that reports this suite as
**correctness-green / perf-red**. With (α) ruled, neither is needed — the suite would
simply be green — so both wait on the ruling rather than being written first.

### 77.7 Ruled 2026-09-04 — (α), and built the same day

**RULED (α): the typical verdict reads the median.** `tools/close-out-check.py` now
prints `median stop invocation: N ms (budget: 1500 ms; slowest of 19: M ms, observed not
asserted - FEATURE_PLAN 77)` and asserts on the median alone. Three things about the
shape, decided at build time:

- **The slowest is still printed.** A real regression moves the median *and* shows up
  there, so dropping it would trade one blind spot for another. It is an observation, and
  the line says so in its own text rather than in a comment.
- **The cap-20 walk keeps its max**, because it is a single case: with one sample there
  is no median to take. It has moved 4177 → 4285 ms in six releases *in isolation* — but
  **it is exposed to the same stall, and that was measured, not assumed**: the in-suite
  runs of §77.6 read it at **9367 ms** once and **4840 ms** on the verifying run, against
  a 5000 ms budget. So the last spurious-red path left in the suite runs through this one
  case. The cheap fix if it ever fires is **best-of-2 for the cap case alone** (~4 s), not
  a raised budget; not built now, on the same evidence rule applied to the unit and docs
  passes below — it has not breached yet.
- **The footer changed too.** *"this machine's are unreliable under load: FEATURE_PLAN
  71"* was wrong twice over — the stall is real but it is not load, and the sentence
  taught its reader to skip the line, which is exactly how the skill-ledger proof stayed
  dead for six releases (§75). It now states what a breach means under the median.

**§77.4's items 1 and 2 are answered and item 3 is withdrawn.** There was no step change
to attribute, so nothing had to be attributed before re-calibrating; and with the median
in place the suite is simply green, so the `correctness-green / perf-red` release note
`/kit-check` was owed has nothing left to report. §71.3 option 3 closes with it.

**The one thing this does NOT fix, stated rather than left to be rediscovered.** The unit
and docs passes still assert on `max()` — 26 and 7 samples against 1000 ms budgets — so
the same one-per-run stall can breach either of them on identical code. That is not
hypothetical: §71's own decisive control was the docs pass swinging **535 ms → 5503 ms**
between two runs of the same tree, which was read at the time as evidence of *wobble* and
is better read now as the same stall landing in a different pass. Both return only their
slowest invocation, so fixing them means returning per-case times from `unit_pass` and
`docs_pass` — a slightly larger change than this one, and outside what was ruled.
**Recommend the same treatment when either next breaches**, rather than pre-emptively:
the stop budget breached every run and these two have breached once between them, so the
evidence does not yet support the edit. Recorded here so the next breach is read as this
finding rather than as a new one.

---

## 78. The hook launchers read "not at the root" as "not a repo" — every Copilot hook but
## the ledger has been silently inert in any session launched below the root, on every
## CLI build before 1.0.88, and a linked worktree disarms both dialects by construction —
## filed 2026-09-27

**How it was found.** A sanity check of Copilot CLI against the kit (installed 1.0.86,
latest 1.0.88; `reference/COPILOT.md` last verified on 1.0.78). The 1.0.88 changelog
reads: *"Hook commands without an explicit `cwd` again run in the project root instead of
the session's current directory."* Every Copilot launcher the kit ships starts with the
same guard, and the guard's failure branch is an exit 0:

```
if [ -d .git ] && [ -f .github/hooks/<script> ]; then cat | sh .github/hooks/<script> …; fi
```

That is `copilot-hook.template.json` (gate), `tdd-guard.template.json` (all three events),
and `close-out-hook.template.json` (backstop). `skill-ledger.template.json` is the only
launcher whose not-at-root branch is loud (`exit 1` with a named message).

### 78.1 Measured — the bench, 2026-09-27

A probe hook (logs `pwd`, `[ -d .git ]`, `[ -e .git ]`) beside a copy of the kit-shaped
launcher, on the trusted bench `copilot-ci-test`, one shell-tool turn per run. Builds run
side by side from the release zips, SHA256-checked, `--no-auto-update`.

**A labelling trap, caught the same day and corrected here.** The WinGet-installed
`copilot.exe` is itself a **1.0.83** binary: a plain launch loads a newer self-downloaded
build (`--version` said 1.0.86, later 1.0.88), but `--no-auto-update` pins the build
bundled in the binary. The first pass ran that exe with the flag and labelled the rows
"1.0.86"; they were **1.0.83**. The genuine 1.0.86 zip was then measured separately. The
conclusion did not move — every pre-1.0.88 build measured skips — but a version claim
from this bench is only as good as `--version --no-auto-update` **on the exe that ran**.

| build | launched from | route | hook cwd | `.git` dir | kit launcher |
|---|---|---|---|---|---|
| 1.0.88 | root (control) | Git Bash | root | y | **ran** |
| 1.0.78 | `spec/` | Git Bash | `spec/` | n | **silent skip** |
| 1.0.83 | `spec/` | Git Bash | `spec/` | n | **silent skip** |
| 1.0.83 | root (control) | PowerShell → WSL | root | — | **ran** |
| 1.0.83 | `spec/` | PowerShell → WSL | `/mnt/d/…/spec` | n | **silent skip** |
| 1.0.86 | `spec/` | Git Bash | `spec/` | n | **silent skip** |
| 1.0.86 | `spec/` | PowerShell → WSL | `/mnt/d/…/spec` | n | **silent skip** |
| 1.0.88 | `spec/` | Git Bash | root | y | **ran** |
| 1.0.88 | `spec/` | PowerShell → WSL | root | y | **ran** |

The hook configuration *is* discovered from the repo root in every case — the hooks
fire; they fire in the wrong directory, and the launcher reads that as "no repo here".
So through 1.0.87, a Copilot session started anywhere below the root ran with **no gate,
no TDD guard, and no close-out backstop**, and said nothing. 1.0.78 is affected, so this
is not a recent regression: it is the whole of the kit's measured Copilot history, and
the 2026-08-07 record (*"the hook process's working directory is the session's cwd"*) was
the fact, measured, with its consequence for the guard never drawn. One unexplained
detail, recorded rather than smoothed: one 1.0.83 WSL-route subfolder run logged the
`agentStop` probe but not the `preToolUse` one; every other run logged both.

Whether either adopter ever launched below the root is **unknown**; both habitually
start at the root, which may be why no arc surfaced it.

### 78.2 The worktree case — by construction, and in both dialects

In a linked worktree `.git` is a **file** (`gitdir: …`), so `[ -d .git ]` is false at the
worktree's own root, and every launcher above skips there on any build. The Claude Code
dialect has the same test in two places: the close-out `Stop` block
(`settings.template.json`, `sh -c "if [ -d .git ] && …"`) and the TDD guard's
`repo_root()` (`tdd-guard-claude.template.py`, `os.path.isdir(".git")` for both the
`CLAUDE_PROJECT_DIR` and the cwd branch), which returns `None` and does nothing. The
subfolder case (78.1) is Copilot-only; Claude Code runs hooks at the project root.
*(Corrected 2026-10-20, §84.4(3): true of where a session starts, false after a Bash
`cd` into a subdirectory, which moves Claude Code's hook cwd — #13, #17 f3.)*

This got more pressing, not less: Copilot 1.0.85 took `/worktree`, `/move`, and
`--worktree` out of experimental mode, and 1.0.87 added `worktreePathTemplate`. The kit
already solved this once — IMPACT's slice-base capture is worktree-safe (§66.2 (e)) —
and the hooks never got the same treatment.

**Measured end to end, 2026-09-27 — owner-approved probe inside the trusted bench.**
Copilot loads repo hooks only from `trustedFolders`, and adding a scratch folder to that
list was refused by the session's permission policy (config verified restored,
byte-identical), so the probe ran in a linked worktree created *inside* the bench
(`copilot-ci-test/.wt-probe`, branch `wt-probe`, both removed after), probe hooks copied
in, launched from the worktree root:

| build | route | hook cwd | `.git` dir | `.git` exists | kit launcher |
|---|---|---|---|---|---|
| 1.0.78 | Git Bash | worktree root | n | y | **silent skip** |
| 1.0.83 | Git Bash | worktree root | n | y | **silent skip** |
| 1.0.83 | PowerShell → WSL | `/mnt/d/…/.wt-probe` | n | y | **silent skip** |
| 1.0.88 | Git Bash | worktree root | n | y | **silent skip** |
| 1.0.88 | PowerShell → WSL | `/mnt/d/…/.wt-probe` | n | y | **silent skip** |

(The 1.0.83 rows were first recorded as 1.0.88 — the §78.1 labelling trap; the genuine
1.0.88 rows are from the release zip, re-run in a recreated probe worktree.)

The worktree's hooks load and fire at the worktree's own root on every build and route;
the launcher skips because `.git` is a file. **Updating the CLI does not fix this case**
— 1.0.88 skips exactly as 1.0.78 does. The Claude-dialect half (the `Stop` block and
`repo_root()`) is established by reading, not yet by a Claude Code run.

### 78.3 Fix direction — not ruled

- **Resolve the root, don't test the cwd.** `git rev-parse --show-toplevel` answers both
  cases (subfolder and worktree). **The hard part is the launcher, not the script:** from
  a subfolder the relative `.github/hooks/<script>` path does not resolve either, so the
  launcher must find its script without the root — and it must stay `$`-free for the
  WSL route (re-measured 2026-09-27: that route expands `$var` to empty before the hook
  shell runs, on top of the known backslash and `$(cat)` corruption), while keeping
  stdin for the payload. That is a bench design question, not a text edit; the Claude
  dialect (`CLAUDE_PROJECT_DIR`, Python) has the easier half.
- **A not-at-root outcome must be loud**, the skill ledger's shape: a hook that cannot
  find its repo says so on stderr rather than exiting 0. A silent skip is the §61 PIN
  defect and the 0.28.1 guard defect, a third time.
- **Proof cases in both guard suites** for a subfolder cwd and a `.git` file, with a
  mutation that restores `[ -d .git ]` — so the proof can fail on the old launcher.
- **The version floor.** 1.0.63 stays the hard floor (the matcher); 1.0.88 becomes the
  *recommended* floor, stated with this section's reason. **Withdrawn in §78.5** — the
  `cwd` fix holds from 1.0.63, and 1.0.88 does not fix the worktree case. The launcher fix is what makes
  older builds safe; the floor is not the fix.

### 78.4 Two re-verification items the same check raised

- **`/skills reload` and `/skills info`** — named by `sdlc-setup.md:801` and
  `SKILLS.md:24` as the install check. `/skills` became a dashboard in 1.0.81, and
  neither subcommand can be confirmed without an interactive session (not greppable in
  the binaries; GitHub's command reference is too incomplete to show absence — it omits
  `/plugin` too). **CONFIRMED 2026-09-27, both still work, on 1.0.83 and on 1.0.88**, in
  ai-news-dashboard: `/skills reload` prints *"Skills reloaded. Found 26 skills."* and
  `/skills info diff-review` prints Source (Project), Location
  (`.claude\skills\diff-review\SKILL.md`), and Description. The setup step stands as
  written. **Method, because the first attempt was void:** `copilot -p "/skills reload"`
  does **not** run the slash command — the text goes to the model, which answered
  *"Skills reloaded"* itself (20.8k tokens) and, for `info`, searched for and read the
  SKILL.md and summarized it: authoring hazard 4, a report of the action instead of the
  action. The confirmation came from a real interactive session driven through a
  pseudo-terminal (`pywinpty` + `pyte` in a scratch venv), the rendered screen read back,
  `0 AIC used`. The same screen shows a vendor defect worth knowing: the Understand
  Anything plugin's `understand` skill **fails to load** on Copilot (*"argument-hint must
  be a string"*).
- **`COPILOT.md` has not been re-verified since 1.0.78.** Stale as of this date:
  `/rubber-duck`'s Claude/GPT-only constraint (every family since 1.0.87); the
  `/plugins` dashboard (removed 1.0.81) and `copilot plugins install --skill` (now
  `copilot skill add [--project]`, 1.0.85). New evidence for the `/fleet` question: hook
  lifecycle events inside a subagent are recorded since 1.0.81, so hooks do run there —
  still a bench question before any use.

### 78.5 The launcher fix designed — four shapes measured, one survives every build and
### route, and "loud" turned out to mean something narrower than the kit assumed —
### 2026-09-27

**The candidates, measured before choosing.** One probe JSON carrying four launcher
shapes side by side, each calling a script that logs its cwd, `[ -d .git ]`,
`[ -e .git ]`, the stdin byte count, and `uname -s`. Run on the trusted bench from `spec/`
and from a linked worktree created inside it (owner-approved, removed after), on the
genuine release zips:

- **V0** — today: `if [ -d .git ] && [ -f .github/hooks/<s> ]; then cat | sh …; fi`
- **V1** — `"cwd": "."` on the entry (documented: *"relative to repository root or
  absolute"*), test `[ -e .git ]`, body otherwise unchanged and `$`-free
- **V2** — `cd "$(git rev-parse --show-toplevel)" && if [ -f … ]; then cat | sh …; fi`
- **V3** — `"exec": "sh"`, `"args": [".github/hooks/<s>", …]`, `"cwd": "."` (no shell)

| build | route | from `spec/` | from a worktree |
|---|---|---|---|
| 1.0.63 | Git Bash | V0 V1 V2 V3 all ran at root | V1 V2 V3 ran; V0 skipped |
| 1.0.78 | Git Bash | V1 V2 V3 ran; V0 skipped | V1 V2 V3 ran; V0 skipped |
| 1.0.86 | Git Bash | V1 V2 V3 ran; V0 skipped | V1 V2 V3 ran; V0 skipped |
| 1.0.86 | PowerShell → WSL | V1 V2 ran; V0 skipped; **V3 never fired** | V1 V2 ran; V0 V3 did not |
| 1.0.88 | Git Bash | all four ran | V1 V2 V3 ran; V0 skipped |
| 1.0.88 | PowerShell → WSL | V0 V1 V2 ran; **V3 never fired** | V1 V2 ran; V0 V3 did not |

Every firing variant received the full payload on stdin. Three facts fall out:

1. **V1 is the fix: declarative, `$`-free, and correct on every supported build and
   both routes**, subfolder and worktree alike — from the kit's floor (1.0.63) to the
   latest. `"cwd": "."` resolves to the *worktree's* root in a worktree, which is what
   the hooks need.
2. **The subfolder defect was a regression, not the original behaviour:** on 1.0.63 V0
   ran at the root from `spec/`. Somewhere in 1.0.64–1.0.77 hooks started inheriting the
   session cwd; 1.0.88 restored the root. So a "recommended floor of 1.0.88" (§78.3) is
   **withdrawn** — V1 makes every build from 1.0.63 safe, and 1.0.88 does not fix the
   worktree case anyway.
3. **V2 survived the WSL route** — `$(git rev-parse …)` evaluates to the same path in
   whichever layer expands it, unlike a `$var` defined in the body. It works, but it
   leans on a re-parse the kit has measured misbehaving three ways; V1 needs nothing
   from it. **V3 is out:** on a PowerShell launch there is no `sh` on the path it
   resolves, and it fails without a trace.

**"Loud" measured (1.0.88, 2026-09-27).** A `preToolUse` hook writing stderr and
exiting 0, and `postToolUse` / `agentStop` hooks writing stderr and exiting 1:

| hook outcome | reached the agent or the `-p` output | recorded |
|---|---|---|
| `preToolUse`, stderr, exit 0 | no | **nowhere** |
| `postToolUse`, stderr, exit 1 | no — the agent reported *"no hook messages appeared"* | session `events.jsonl`, process log |
| `agentStop`, stderr, exit 1 | no | session `events.jsonl`, process log |

So an exit-code failure is a log line nobody reads. That includes **the skill ledger's
not-at-root branch**, which the kit describes as its one loud launcher: it is loud to
`~/.copilot/session-state/<id>/events.jsonl` and nowhere else. The channels measured to
reach the agent are a `preToolUse` **deny** (the reference: exit 2 or any other non-zero
denies the call — it blocks work) and an `agentStop` **block** with a reason (the
close-out backstop's schema, bench-measured in §52; the CLI ends a turn after 8
consecutive blocks and passes `stop_hook_active`).

**The design, as proposed:**

- **D1 — every Copilot launcher gains `"cwd": "."` and tests `[ -e .git ]`.** Four JSON
  templates (gate, TDD guard ×3, close-out, skill ledger). The bodies stay `$`-free.
- **D2 — state lives in the per-worktree git directory, `git rev-parse --git-dir`** —
  the IMPACT precedent (§66.2 (e), `sdlc-impact.template.py:272`). In an ordinary
  checkout that *is* `.git`, so every existing path, licence, and log resolves exactly
  as today: **no migration for either adopter.** Touches the three script templates'
  root/state lines (`tdd-guard.template.sh:76–79`, `close-out.template.sh:106–107,
  150–151, 309–312`), `tdd-guard-claude.template.py`'s `repo_root()` and `S`, and the
  skill ledger, whose Copilot body writes `.git/sdlc-skill-ledger.jsonl` inline — it moves
  to a script file on the Claude dialect's `skill-ledger-claude.template.sh` pattern
  rather than growing a `$(…)` in a launcher.
- **D3 — the prose names the location once, and the ~30 `.git/sdlc-*` references
  stand.** `SDLC.template.md` states that `.git/` in every kit path means the repository's
  git directory — `git rev-parse --git-dir`, which is `.git/` except in a linked worktree.
  The licence-writing sites (`end-slice.md` §3/§5/§6, `SDLC.template.md:196–203`) name
  the command, because those are the paths an agent *writes*; in a worktree the literal
  path fails with an error rather than silently, which is the right failure but not a
  usable instruction.
- **D4 — the one loud branch sits on the stop hooks.** A stop-bearing launcher (TDD
  guard's `agentStop`, close-out's) whose `[ -e .git ] && [ -f … ]` test fails emits
  `{"decision":"block","reason":"SDLC hooks did not run: …"}` instead of falling through
  — reaching the agent, which reports it. Pre and post launchers stay exit-0 on that
  branch: a deny there would block every write on a broken install, and the stop hook of
  the same family reports the same fault a turn later. With D1 in place this branch
  fires only on a broken install (script missing), so its cost is paid only where it is
  deserved; the 8-block cap bounds it. The ledger's exit-1 branch gets its description
  corrected (loud to the session log, not to anyone reading) in the same batch.
- **D5 — the Claude dialect:** the close-out `Stop` block's `sh -c "if [ -d .git ] …"`
  becomes `[ -e .git ]`; `repo_root()` accepts a `.git` file; `sdlc-gate-claude.sh` and
  `skill-ledger-claude.template.sh`'s `-d "$CLAUDE_PROJECT_DIR/.git"` become `-e`. No cwd
  change — Claude Code runs hooks at the project root (measured), so it was never
  exposed to the subfolder half. *(Corrected 2026-10-20, §84.4(3): the measurement was
  of a session's start; a mid-session Bash `cd` moves the hook cwd — #13.)* **Its worktree behaviour is read, not run** — a Claude
  Code worktree session is owed as a live proof.

**Proofs, pre-registered.** In each of the four suites (`tdd-guard-check.py`,
`close-out-check.py`, `gate-hook-check.py`, `skill-ledger-check.py`): a template-shape
assertion that every Copilot launcher carries `"cwd": "."` and no `[ -d .git ]`; a
fixture where `.git` is a *file* from a real `git worktree add`, driving each body and
script and asserting state lands in the per-worktree git dir; a mutation restoring
`[ -d .git ]` that the fixture must kill. Then live, on the bench: 1.0.63 and 1.0.88,
both routes, from `spec/` and from a worktree, with the real templates rather than a
probe — the guard denying (in deny mode) and the ledger recording, not merely firing.

**Cost.** Six template files, four proof suites, three prose sites with real edits
(the definition in `SDLC.template.md`, the licence lines, the ledger's loudness claim),
`GATE_RECIPES.md`'s launcher description (lines 273, 380, 517) and `COPILOT.md`'s
hooks section. `sdlc-update.md` classifies the hook JSONs as kit-owned verbatim files, so
the fix reaches both adopters by an ordinary update; the instantiated guard body is the
one piece that needs the re-instantiation path the 0.28.1 fix used.

**Rulings owed:**

1. **Worktree scope — full support (D2 + D3), or a loud refusal?** The refusal is
   cheaper in prose but not in scripts: detecting a worktree and saying so needs the same
   root and state lines touched, and leaves `/worktree` sessions — standard on Copilot
   since 1.0.85, and the isolation mode Claude Code's own subagents use — running
   unguarded, loudly. **Recommend full support.** No adopter is known to use worktrees,
   but a silent disarm is exactly the defect whose absence of evidence is its signature.
2. **D4's loud channel — `agentStop` block, as proposed, or log-only?** Recommend the
   block: it is the one channel measured to reach anyone, and it fires only on a broken
   install.
3. **Release shape — a patch (0.31.1), on the 0.28.1 precedent for a silent disarm of
   the guard,** or folded into the next minor with whatever the adopters' next arcs
   bring. Recommend the patch.

### 78.6 Ruled 2026-09-27 — all three, as recommended

1. **Worktree scope — RULED: full support.** D2 (state in `git rev-parse --git-dir`) and
   D3 (the location named once; the licence-writing sites name the command) are built,
   not a refusal.
2. **Loud channel — RULED: the `agentStop` block (D4).** Pre and post launchers stay
   exit-0 on the broken-install branch; the stop hooks of the same family report it.
3. **Release — RULED: patch 0.31.1**, on the 0.28.1 precedent, then an ordinary adopter
   update (the instantiated guard body re-instantiated as in 0.28.1).

Build order, as §78.5 pre-registered it: proofs first in the four suites (the worktree
fixture and the `[ -d .git ]` mutation must fail on today's templates), then D1, D2,
D5, D4, D3, then the live bench pass (1.0.63 and 1.0.88, both routes, subfolder and
worktree, real templates) and a Claude Code worktree session, then `/kit-check`
pre-tag.

### 78.7 Built 2026-09-27 — and four things the build found that the design did not

**Built as ruled (§78.6), proofs first.** Every new case was run against the committed
templates before the fix and failed there, then passed after: the Copilot guard (21b,
26a–26c, 26e, 27), the Claude guard (28–28d), the close-out worktree pass (four cases),
and the gate launcher (two cases, under both JSON parsers). D1–D5 are in the templates;
the ledger body moved to `templates/skill-ledger.template.sh` (renamed from
`skill-ledger-claude.template.sh`), shared by both CLIs.

**1. Path flavour inside a worktree — a design gap, measured before it was coded.** A
worktree made by Windows git writes `gitdir: D:/…` into its `.git` file. Under WSL bash
that path does not exist as written, and **WSL's own git cannot follow it either** —
`fatal: not a git repository: …/.wt-probe/D:/AICourse/…` on `rev-parse` and `rev-list`
alike — while the same git works when `GIT_DIR` points at the translated `/mnt/d/…`
path and `GIT_WORK_TREE` at the worktree. So §78.5's "use `git rev-parse --git-dir`"
could not be taken literally on the adopters' route. The scripts read the `.git` file
themselves, with the gate's drive-letter translation, and the close-out script exports
`GIT_DIR`/`GIT_WORK_TREE` when — and only when — it is in a worktree git cannot resolve.

**2. Quotes in a launcher — measured, and the suites' rule narrowed to match.** Three
suites banned quote characters from launcher bodies "as a precaution"; the 2026-08-07
measurements were backslashes and `$(cat)`, and 2026-09-27 added a `$var` defined in the
body. D4's else-branch has to print JSON. Probed first on both routes (1.0.88) with the
exact branch: the block reached the agent (`D4-SEEN`), once, standing down on
`stop_hook_active` via `grep -q 'stop_hook_active.: *true'`.
The guard suite's case 21 now asserts what was measured — no backslash, no `$`. The gate
and ledger launchers still carry no quotes at all.

**3. The 0.28.1 guard fix was blind on the WSL route — found by the pre-registered live
pass, and the most serious thing in this batch.** Under WSL bash the guard's root reads
`/mnt/d/…`, the second candidate root comes from `pwd -W`, which is MSYS-only and
prints nothing, and the CLI still reports `D:\…`. So every absolute-path write matched
neither candidate and fell to *"write outside the repository - not production source"* —
**the §72 defect, live on exactly the route the adopters launch by**, since 0.25.0.
0.28.1's re-arm was proven on Git Bash. Measured 2026-09-27 on the real templates, deny
armed: the Git Bash launch denied, the PowerShell launch of the same build logged
*outside the repository* and **let the write through** (three bench edits, reverted).
Fixed with a third candidate — the mount form translated back to drive form — behind a
harness knob, `SDLC_WSL_MOUNT`, because the suite's host has no `/mnt` to build a
fixture in; proof case 24d fails on the committed guard and passes on the fix, and a
mutation dropping the candidate is caught by it.

**4. The licence path the refusal names must be one the agent can write.** Live under
WSL in a worktree, the fixed guard's refusal named
`/mnt/d/…/worktrees/-wt-probe/sdlc-tdd/refactor-license` — correct for the hook shell,
unusable for the agent, whose tools take drive paths. The display path now translates
back to drive form; case 24e pins it, with a mutation.

**The live pass (pre-registered in §78.5), on the real templates, deny armed:**

| build | route | from | verdict | where logged | licence path named |
|---|---|---|---|---|---|
| 1.0.63 | Git Bash | `spec/` | DENY | main git dir | `.git/sdlc-tdd/…` |
| 1.0.63 | Git Bash | worktree | DENY | worktree git dir | worktree git dir, drive form |
| 1.0.86 | Git Bash | `spec/` | DENY | main git dir | `.git/sdlc-tdd/…` |
| 1.0.88 | Git Bash | `spec/` | DENY | main git dir | `.git/sdlc-tdd/…` |
| 1.0.88 | Git Bash | worktree | DENY | worktree git dir | worktree git dir, drive form |
| 1.0.86 | PowerShell → WSL | `spec/` | DENY (after fix 3) | main git dir | `.git/sdlc-tdd/…` |
| 1.0.86 | PowerShell → WSL | worktree | DENY (after fix 3) | worktree git dir | `/mnt/…` → fix 4 |
| 1.0.88 | PowerShell → WSL | `spec/` | DENY (after fix 3) | main git dir | `.git/sdlc-tdd/…` |
| 1.0.88 | PowerShell → WSL | worktree | DENY (after fix 3) | worktree git dir | `/mnt/…` → fix 4 |

1.0.86 from `spec/` is the row that exercises `"cwd": "."` itself — 1.0.63 and 1.0.88
start hooks at the root either way. The skill ledger recorded into the main git dir from
`spec/` and into the worktree's from the worktree, on 1.0.63 and 1.0.88. Two method notes:
a run from `spec/` needs `--allow-all-paths`, or Copilot's own path sandbox refuses to
read `../payments.js` and the guard never sees an edit (the first `spec/` pass was void
for that reason, not a guard miss); and the probe skill's own text ("do not run any
tools") suppressed the edit in the first combined run — a fixture defeating its own case,
the §72 lesson again.

**The Claude Code worktree session (D5's live proof, owed by §78.5).** Claude Code
2.1.283, a real headless session in the probe worktree, the new Python guard and the new
`Stop` launcher installed there, deny armed in the worktree's git dir: the guard
**denied** the edit, logged `[claude:pre-write] DENY` in the worktree's own git dir, and
its refusal named `D:/AICourse/copilot-ci-test/.git/worktrees/-wt-probe/sdlc-tdd/
refactor-license`. The close-out `Stop` hook logged `stop: clean` in the same git dir —
**but only when the session was launched from PowerShell.** Launched from Git Bash it
never ran: *"requires bash but Git Bash was not found"*, visible only under `--debug`.
Git for Windows is at a non-default path on this machine; the plausible mechanism is
Claude Code deriving Git Bash from the `git.exe` on `PATH`, which is `cmd\git.exe` from
PowerShell and `mingw64\bin\git.exe` inside Git Bash. **Every `sh`-form Claude hook the
kit ships — gate, ledger, backstop — fails the same way on that route**, while the
`python …` guard commands run. Not a 0.31.1 regression (the old `sh -c` form needs bash
too), and TFit-Foundation lives on this machine — whether its operator ever launches
from Git Bash is unknown. Recorded in `GATE_RECIPES.md` with the documented remedy
(`CLAUDE_CODE_GIT_BASH_PATH`) and the standing prove-from-the-real-route rule; not
otherwise acted on.

**Shipped-citation check.** The build first wrote eight `FEATURE_PLAN.md` citations into
shipped templates and one into `GATE_RECIPES.md`; invariant 5 (pointers in installed
files must resolve in the installed world) and the 0.29.0/d014dc2 cleanup rule them out.
Replaced with the release tag or the measurement date before commit; the bundle carries
none.

## 79. Copilot CLI runs the Claude-dialect hooks too — `.claude/settings.json` is
## Copilot repo config, so a project carrying both dialects runs both in every Copilot
## session — filed 2026-09-27, not ruled

**Found during §78's bench work.** A Copilot session's `agentStop` record showed a
failure from `"source": "repo settings"`: the kit's Claude-dialect close-out `Stop`
command, run by Copilot **through PowerShell**, which cannot parse `if [ … ]` —
*"ParserError: Missing '(' after 'if' in if statement"*. The changelog is explicit:
1.0.12 (2026-03-26) — *"Read .claude/settings.json and .claude/settings.local.json as
additional repo config sources."* `COPILOT.md` never recorded it.

**Measured consequences on the bench (1.0.88):** the Claude guard's Python body runs in
Copilot sessions — `[claude:pre-write] no path parsed from the write payload`,
`[claude:stop-check] stop: clean` lines appear beside the Copilot guard's own — against
a payload shape it was not written for, sharing the same `sdlc-tdd/` state directory;
and the shell-form Claude launchers fail to parse under PowerShell, adding a failed hook
record to every stop. Nothing observed was *harmful* on the bench — the Python guard
found no path and did nothing; the shell ones failed — but "harmless by accident" is not
a design, and the two guards writing one state directory in one session is exactly where
an accident would stop being harmless.

**Exposure:** projects that installed **both** dialects' hooks and run Copilot there.
Neither adopter is exposed today: ai-news-dashboard has no `.claude/settings.json`, and
TFit-Foundation runs Claude Code only. The bench is exposed by construction.

**Not designed yet** — the options are real and not obvious: make each Claude-dialect
command a no-op under a Copilot payload; move the Claude hooks to a file Copilot does not
read (`.claude/settings.local.json` is also read, so not that one); or state in setup
that a both-CLIs project should expect the doubling. Recorded in `COPILOT.md`'s
2026-09-27 re-verification; owed a design and a ruling.

### 79.1 Ruled 2026-09-28 — each Claude-dialect hook detects a Copilot payload and does
### nothing

The owner took the first option. The third (state the doubling) is disclosure, not a fix;
the second has no file to move to. The build was to wait on the bench measurement below.

### 79.2 Measured 2026-09-28 — Copilot 1.0.88 against Claude Code 2.1.283, capture
### commands in place of every hook, on the bench

**Copilot does not hand these hooks its own payload — it translates it into the Claude
shape** (`hook_event_name`, `session_id`, `tool_name`, `tool_input`) and renames its tools:
create→`Write`, edit→`Edit`, powershell→**`Bash`**, skill→**`skill`** (lowercase).

| Event (template matcher) | Fires under Copilot | Copilot-only keys | Claude-only keys |
|---|---|---|---|
| PreToolUse `Edit\|Write` | yes | `timestamp`, `cwd`; `tool_input{path, file_text \| old_str, new_str}` | `permission_mode`, `prompt_id`, `tool_use_id`, `transcript_path`; `tool_input{file_path, content \| old_string, new_string}` |
| PostToolUse `Bash\|PowerShell` | yes (as `Bash`) | `tool_result{result_type, text_result_for_llm}` | `tool_response`, `duration_ms` |
| PostToolUse `Edit\|Write` | yes | as above | as above |
| PostToolUse `Skill` | **no** — tool is `skill`, matcher case-sensitive | — | — |
| PostToolUseFailure | **never** — a failing test run arrived as PostToolUse, `result_type:"success"` | — | — |
| Stop | yes | `timestamp`, `stop_reason`; `transcript_path` is Copilot's `events.jsonl` | `permission_mode`, `prompt_id`, `last_assistant_message` |

**Discriminator: `timestamp` present and `permission_mode` absent → Copilot.** Every Copilot
payload carried `timestamp` and none carried `permission_mode`; no Claude payload carried
`timestamp`, today or in the 2026-08-12 captures. If Claude ever adds `timestamp` it still
carries `permission_mode`, so the hook keeps enforcing — the misfire direction is the
safe one. Not usable: `transcript_path` (on Copilot's Stop too) and `CLAUDE_PROJECT_DIR`
(**Copilot sets it**). Env vars (`COPILOT_CLI=1`, `CLAUDECODE=1`) are inherited when one
CLI is launched from the other — the first probe run carried both — so secondary only.

**Launchers.** Copilot runs every `.claude/settings.json` command through PowerShell,
whichever shell launched it. `python …` launchers run cleanly. `sh …` launchers fail
(*"sh: not recognized"*) when Copilot was launched from PowerShell, and **run for real**
from Git Bash — where `sdlc-gate-claude.sh` exits 2 on the missing `file_path`. The
0.31.2 close-out Stop launcher no longer hits the bench's old *"Missing '('"* (that was
the pre-0.31.1 bare-`if` form) but fails on both routes: `sh` not found, or PowerShell's
argument passing mangles the escaped quotes (*"unexpected EOF while looking for
matching `''"*). `sdlc-close-out.sh` never runs.

**Outputs are obeyed — the finding is worse than "harmless by accident".** A Claude-shape
PreToolUse deny JSON is honored (the write did not happen). **A PreToolUse hook from this
file fails CLOSED**: exit 2, exit 1, and a command not found each gave *"Denied by
preToolUse hook from "repo settings" (hook errored)"* — so a Copilot session in a
both-dialect project on a machine without `python` on PATH has **every edit denied** by
the Claude guard's launcher. A Stop `{"decision":"block"}` is honored, re-entering with
`stop_hook_active:true`. PostToolUse exit 2 is logged, never fed back.

**Consequence for the design:** the check cannot live only inside the scripts. The
PreToolUse launcher can fail closed before any code runs, and the `sh` launchers either
never start or arrive mangled. The skill ledger and the failure observer are already dead
under Copilot by the name mapping alone.

**Launcher question ruled 2026-09-28: (A), checks in the scripts, launchers unchanged.**
(B) — every Claude launcher to `python …` — would have removed only the `sh`
launchers' failed-hook noise, at the cost of a `python` requirement on every Claude-only
project (the gate body and the checker are `sh` today), and would still not have fixed
the missing-`python` edit denials. That one residue is stated at setup instead.

### 79.3 Built 2026-09-28 — and the shared checker needed a third key

**The native payload, measured before touching the shared script.** `sdlc-close-out.sh`
serves both CLIs, so a two-key test could have disarmed Copilot's own backstop if its
native `agentStop` payload also matched. Captured on the bench (1.0.88): native
`preToolUse` / `postToolUse` / `agentStop` payloads are camelCase — `sessionId`,
`toolName`, `toolArgs`, `transcriptPath`, `stopReason` — with a `timestamp` and **no
`hook_event_name`**. So the signature is three keys: `hook_event_name` and `timestamp`
present, `permission_mode` absent. It matches only the translated call, never the
native one and never Claude Code.

**Where it landed:**
- `tdd-guard-claude.template.py` — exits 0 right after the payload parses, **before** the
  session-id block, since the translated payload's new session id would otherwise clear
  the Copilot guard's observations.
- `claude-gate.template.sh` — the parser prints `copilot` and the body exits 0; both
  parser dialects (python, node).
- `close-out.template.sh` `stop-check` — a fork-free `case` match on the raw payload,
  first thing after reading it (a `grep` per key costs forks on every stop on Windows).
- `sdlc-setup.md` — the `python`-on-PATH consequence for both-dialect projects;
  `COPILOT.md` — the measurement; update note, README, CHANGELOG as 0.31.3.

**Proof.** `tdd-guard-claude-check.py` 54/54, cases 29 (a translated pre-write,
failing-run observe-test and armed stop: no log, no state change, no block) and 30 (a
Claude payload that gains a `timestamp` still guards), and two mutations caught (drop
the stand-down; drop its `permission_mode` clause). `gate-hook-check.py` green under
both parsers with a silent stand-down on a *dirty* file plus the same payload run dirty
with `permission_mode`; that suite has no mutation pass, so the stand-down was removed by
hand and the case failed under both parsers. `close-out-check.py`: three stop cases
(translated stands down on an armed defective commit; native still blocks; Claude with a
`timestamp` still blocks) and three mutations, including one that matches the native
payload — all green, 26 unit + 7 docs + 23 stop cases, 35 mutations caught.

### 79.4 The release `/kit-check`, 2026-09-29 — fixed in-session, one pre-existing gap held

Fixed as 0.31.3 edits: the ledger's invariant-13 denominator and `/kit-check`'s restated
list (the latter stale since 0.28.0 — it lacked all three 0.31.1 checks); the update
note's missing re-proof (a hand-apply dropping the `permission_mode` clause silences
both Claude controls) and its un-sanctioned `spec/` write (now handed to the owner to
fold, the 0.31.1 style); the payload versions in two script comments. Pre-existing and
small, fixed alongside: `/end-slice`'s commit skeleton lacked the `reuse:` and `not
exercised:` halves (the §76.3 restate-half class, again); `/sdlc-retro` omitted
`lenses:`; `/sdlc-update` said step 6 for a step-5 install; `/sdlc-setup`'s both-CLI
guard note still said "Copilot side only" (wrong since 0.21.0); the index template's
deploy forms lacked `deploy NOT verified`; the lens map claimed every rule came from the
starting points.

**Held — invariant 16, pre-existing:** three setup-written control records settle reach
by silence — the edit-time hook proof (`{{HOOK_ENVIRONMENT}}` records the environment,
not the catch), the close-out checker's install note (records that it ran, not the
INCOMPLETE line it printed), and `{{ISOLATION_HARNESS}}` (names the catch, no reach
note). Each needs the catch by name and a reach note in the template and in setup's
writing step. Owed: a small batch, not this patch.

### 78.8 The pre-0.31.1 `/kit-check` — run 2026-09-27: eleven findings, all fixed
### in-session, and the full suite run caught four mutations the new cases could not see

The reading passes ran as three parallel read-only agents (invariants 7/8/12,
1/2/5/6/14/15/16, 3/4/11/13 plus the lens↔rule map); the mechanical checks and the six
suites ran here.

**Findings, by where they came from:**

- **Introduced by 0.31.1 and fixed:** (2) setup's guard-note list restated the note's
  contents without the new `.git/`-in-a-worktree definition, so a fresh setup would omit
  it — the §76.3 "command restates half the contract" class, a fourth time; (2) two
  licence-declaring sites (end-slice step 5, the SDLC template) still named the bare
  path; (8) the README's 0.31.1 note lacked the update note's record step; (14) Copilot
  adopters' ledger note would name only the JSON after the body moved to a script; (14/15)
  **per-worktree state was an unstated consequence of D2** — deny armed in the main
  checkout does not arm a worktree — now said wherever a mode is recorded; (15) the
  re-prove step named no launch route, although finding (c) lived on the PowerShell
  route only and a Git Bash re-prove would pass over it; (7) the bundle README still
  called the ledger script Claude-side.
- **Pre-existing, fixed:** (7) `sdlc-impact.py` (0.28.0) was missing from the bundle
  README's kit-owned list and verbatim-copy count, from the "four exceptions" (five), and
  from **both** update-procedure denominator checks — so on any project with the adapter
  the classifier loop printed one line more than its check expected; the README's loop
  had also lost a line continuation.
- **Invariant 13:** the ledger's denominator list named none of the three new checks
  (extended); no case ran a stop launcher **with** its script present (37d and two
  close-out cases added — a typo in the launcher's `-f` path would have blocked every
  stop); case labels 26/27 were duplicated (the new blocks moved to 36/37).

**The full suite run** — the first with `-u`, sequential, ~80 minutes — exited 1 on three
suites, and every one was a real gap in this batch's own proofs rather than a product
defect: two guard mutations survived (removing the no-`.git` early exit; resolving a
relative gitdir against the cwd), one Claude mutation went stale (the `isdir` → `exists`
change moved its anchor — reported STALE by design, not counted), and one close-out
mutation survived (it mutated a `mkdir` whose directory an earlier case had already
made). The two "trust any cwd" mutants were not equivalent: git-dir resolution now
absorbs the non-repo *pre-write*, but at *stop* the early exit is what keeps a session
started outside any repository from being blocked with "did not run" — cases 25b
(Copilot) and 24b (Claude) pin that. 36f pins root-relative gitdir resolution; the
close-out mutation was re-aimed at the write. Each re-verified caught before the final
run. Passing on the first full run were `gate-hook-check`, `skill-ledger-check` and
`impact-check` (rc 0), and every unit case in the other three.

**The final run, after the repairs — all six exit 0.** `close-out-check`: 26 unit + 7
docs + 20 stop cases plus the 13-case worktree/launcher pass, 32 mutations caught, median
stop 886 ms against 1500 (cap-20 walk 3179 ms against 5000). `tdd-guard-check`: 80 cases
under each of python and node, 30 mutations caught. `tdd-guard-claude-check`: 51/51, 22
mutations caught. From the first run, unchanged since: `gate-hook-check` OK (both
parsers), `skill-ledger-check` 17/17, `impact-check` 17 cases and 13 mutations caught.
Manifest regenerated and verified 44/44 against the working tree and the git index (the
binary-mode `*` trap recurred on the first attempt and was caught before install).

### 78.9 A regression 0.31.1 shipped, caught by an adopter's own tests — 0.31.2, same day

During TFit-Foundation's 0.31.1 update the project's gate went red: **8 of its own
`tests/test_tdd_guard.py` cases** failed, every one with the guard printing nothing. Their
harness pins `SDLC_REPO_ROOT` to a bare `tmp_path` with no `.git` — the kit's own stated
contract ("an explicit SDLC_REPO_ROOT wins so a harness can pin it"), and through 0.31.0 the
guard created `ROOT/.git/sdlc-tdd/` there. 0.31.1's git-dir resolution (D2) returns nothing
when `.git` does not exist at all, so a pinned bare root now exited before guarding — in
both dialects. **Real hook invocations were never affected**: no CLI pins the root, and
every 0.31.1 live proof passed. It is a harness-contract regression, and invisible to the
kit's suites for one reason: **every fixture they build creates a `.git`**. The same
blind spot §78 itself was about — a fixture shaped like the one configuration that cannot
exhibit the defect — one level down, in this batch's own proofs.

**Fixed as 0.31.2**: a pinned root with no `.git` at all falls back to `ROOT/.git` (created
on demand, as before); a `.git` file naming no git directory still guards nothing and says
so at stop; the close-out checker and the ledger keep their stricter behavior (neither has a
pin, and the ledger must stay loud outside a repository). Case 25c in both guard suites pins
a bare directory — it fails on the published 0.31.1 templates and passes now — and a
mutation dropping the fallback is caught by it in each. **Acceptance: TFit's full suite
with the fix applied as a hunk (its amendments kept) — 845 passed, its recorded baseline.**

The lesson worth keeping is procedural, not technical: the adopter's gate is a proof suite
the kit does not own, and it ran a configuration no kit fixture did. An update's gate run
is therefore not a formality to skip on a hook-only release — it is the one place a
project's own tests exercise the kit's contracts.

---

## 80. The docs-only slice (§76 finding 4) — the escape hatch is already closed by the
## guard, so the fix is text — designed and ruled 2026-09-30

**The owner's framing:** a short assessment before the TDD loop decides whether a slice
needs it. **The design question it had to answer** (§76.7 ruling 1): a short-circuit a
code slice cannot take.

### 80.1 What a docstring-only edit costs today — walked, not assumed

`/next-slice` §4 reads `TESTING.md` and invokes the TDD skill (nothing to test). The edit
to a `.py` file is a production write with no observed red: logged in logging mode,
refused when deny is armed — where the existing route is the refactor licence
(`SDLC.template.md`: a behavior-preserving edit "is licensed without a fresh red by
declaring it", behind a counted green, every write logged). The stop guard has its
green from that run. `/end-slice`'s gate does real work (an unclosed triple quote, a
broken doctest); the record carries the zero-forms; the checker passes. Cost: one test
run, one licence line, five empty-form lines — nothing breaks, nothing is misrecorded,
and the guard log carries the behavior-preserving claim for review.

### 80.2 Ruled 2026-09-30

1. **No new check.** The considered options for a docstring inside a source file —
   a per-language AST comparison, a review-asserted quoted-hunks record, or both —
   would build machinery to save one test run and one licence line. Declined. A
   docstring slice stays in the loop and takes the refactor licence; the text says so.
2. **The short-circuit is safe without one**: the guard ignores non-source files, and a
   "docs-only" slice that writes source meets the guard exactly as any production write
   does. Where the guard was declined, such a slice has the protection every slice
   there has — the gate and the review. The question of lifting the source/test
   patterns out of the guard (needed only for a close-out path check) **dissolves**.
3. **The fix:** `/next-slice` §4 — when the phase spec's ratified test approach is
   `none` and the slice plans to touch no source or test file, skip `TESTING.md` and
   the TDD skill, stating so in one line citing the ratified approach. `/end-slice` —
   such a slice writes the zero-forms directly rather than walking steps 3, 5 and 6 to
   discover them empty; every record line stays, so the checker and the retro sweep
   are untouched. `SDLC.template.md` states the same (it wins).

### 80.3 Change-verify on a docs slice — RULED 2026-10-02: (ii), the light docs form

Three options were put: (i) keep the skip; (ii) run each command the diff adds or
changes and open each path it adds, quoted like any run; (iii) also recount numbers and
check described behavior. **(ii) taken.** (iii) builds ahead of evidence — no field
report shows a docs slice shipping a false claim; the false numbers in the lineage all
came from bookkeeping — and "does this sentence describe the behavior" is a judgment
check, JUDGE's territory (§37.5). (ii) is mechanical: a documented command runs or it
does not. A command reaching anything not disposable is named under `not exercised:`,
never run. **§16 clock attached from day one:** no confirmed docs-form catch in two
field arcs makes it a deletion candidate.

### 80.4 Built 2026-10-02

`SDLC.template.md` slice-loop steps 4 and 9 (the canonical statement); `/next-slice` §4
opens with the docs-only assessment; `/end-slice` step 1 confirms the declaration
against `git diff --stat` (a source or test file voids it) and writes steps 3 and 5 as
stated skips, step 6 carries the docs form and drops "docs" from its skip examples;
`change-verify` gains *The docs form* under *How to use*; `reference/SKILLS.md`'s row
notes it; the invariant-13 denominator gains the confirmation and the docs form, in the
ledger and in `/kit-check`'s list.

### 80.5 §79.4 built alongside — the three records get their catch and reach note

`SDLC.template.md` *Records*: the hook-environment line now asks for the catch (the
hook's report on the deliberate lint error) and the reach note, and the close-out
checker note's comment asks for the INCOMPLETE line its proof printed and its reach
note (constructed by definition — the proof commit carries no record).
`TESTING.template.md`'s harness comment asks, per check, whether a real test has
tripped it. `sdlc-setup.md`'s three writing steps (New mode 4 and 6, close-out step 2,
and the Existing-mode harness bullet) say the same. Adopters fold it with §80's diff;
nothing re-proves.

### 80.6 The release `/kit-check`, 2026-10-02 — four findings, all fixed in-session

All in the new text. **(15, two readers independently) the docs-only confirmation
checked `git diff --stat`, which lists no untracked file** — a slice declared docs-only
that created a new source file would have passed and skipped quality and mutation; it
now confirms against `git status --short` plus any commit the slice already made.
(2) The template said the short-circuit "needs no check of its own" while `/end-slice`
ran one — the template now states the confirmation. (14) `none` as a test approach was
a value no planning step defined — `plan-phase.md` and the template's phase start now
reserve it for the docs-only slice. (2, minor) `change-verify`'s *How to use* still
called step 6 optional with no docs-form exception. Invariants 3–5, 7–12, 16 and the
lens map pass; §79.4's invariant-16 gap verified closed.

### 80.7 The close-out suite's timing budgets breached — §77.7's ruled response applied

The release run of `close-out-check.py` was first stopped by the harness at mutation 14
of 35 (machine low on memory, session idle). Re-run on the owner's word: every case and
all 35 mutations green, exit 1 on two timing budgets — the unit pass's **slowest** warm
invocation 5340 ms (budget 1000) and the cap-20 walk 8288 ms (budget 5000, one sample),
with the stop pass's median at 943 ms and its slowest at 5922 ms: the one ~5 s stall per
run that §77.6 measured, landing on two max-or-single-sample readings. §77.7 ruled the
response in advance — median for the unit pass on its next breach, best-of-2 for the cap
case alone, no raised budget — and both are now in `tools/close-out-check.py`. The docs
pass keeps `max()` until it breaches.
Re-run with both in place: exit 0, all green, 35 mutations caught — unit median 288 ms
(slowest 381), stop median 939 ms (slowest 1061), cap-20 walk 3268 ms. **No stall landed
in this run, so neither new path was exercised**: the budgets passed on their first
reading, and the best-of-2 re-walk never fired.

---

## 81. The architecture graph refreshes at every slice end — ruled and built 2026-10-03

**The ask (owner, 2026-10-03):** Understand Anything should update the graph at the end
of each slice. **Scope ruled: kit-wide (a)**, over a TFit-only amendment — the TFit
reconcile the same day had just removed that class of divergence.

**Why slice end is safe, against §76.7's phase-boundary reasoning.** The phase boundary
was chosen as "the one place a regeneration cannot invalidate work in progress". After
`/end-slice` commits, nothing is in progress either. The plugin's `/understand` has an
incremental path (re-analyses changed files only; zero tokens on a cosmetic change; its
own note puts a structural run at ~158 s, plugin 2.9.4). TFit's own post-commit tooling
(`scripts/ua_post_commit.mjs`) already advances the baseline for free on non-structural
commits and prints a reminder on structural ones — compatible; the slice-end step is
what acts on that reminder.

**Two design consequences, found by reading the adapter before building:**
1. **Order inside `/end-slice`.** Freshness diffs the graph's build commit against the
   base. Refresh *before* the slice view and the slice's own files read as stale;
   *after* (and after `clear-base`), the next slice's base equals the build commit.
2. **The phase-scope view would have regressed.** Its base is where the arc branched; a
   graph refreshed at the arc's last slice diffs against it as the whole arc, so
   `/end-phase` steps 2 and 6 would read `may be stale` on every refreshed project. The
   adapter now treats a build commit with base ⊑ commit ⊑ HEAD as current ("built inside
   this change set"); a sibling-branch graph (descends from base, not in HEAD) still
   reads stale. Two cases and two mutations pin both directions.

**Built:** `SDLC.template.md` *Architecture impact view* (two triggers, the order, the
cost, the CLI caveat); `/end-slice` (the refresh paragraph, last); `/end-phase` (step 2's
stale note, the boundary bullet as the second trigger); `/sdlc-setup` (the autoUpdate
offer names both); the adapter and `tools/impact-check.py`; update note, README,
CHANGELOG as 0.33.0. §16 clock in the standing clocks.

**Release `/kit-check`, 2026-10-03 — five findings, all fixed in-session.** Two were
proven on a scratch repo by the reader: (F1) the stated reason for the refresh order
became false once the adapter's inside-the-change-set rule landed — the real reason is
that the close-out footprint is drawn from the same graph as the preview; (F2) a
tracked graph directory's own refresh commit read as staleness, because `freshness()`
did not exclude UA's files the way `change_set()` does — a defect the phase-boundary
regeneration already had, unnoticed, which every slice would now have hit. Also: (F3)
`/end-phase`'s stale note named the wrong cause; (F4) the tracked-directory commit rule
lived only in the command; (F5) the template's freshness paragraph and both invariant-13
denominators lacked the new rule. The F2 edit staled one mutation anchor, which the
suite reported rather than skipped; re-pointed. Suites: impact 20 cases / 16 mutations
on the fixed code; gate-hook, tdd-guard, tdd-guard-claude, skill-ledger (17/17),
close-out (35 mutations, all budgets inside) all exit 0. Manifest 44/44.

## 82. COSMETIC opened — the TDD guard learns to tell a comment or formatting edit from
## a code change: measured for six languages, scoped by the owner to four (Python, Java,
## C#, TypeScript) — 2026-10-19, ruled; build started (82.10)

**The ask (owner, 2026-10-19, prompted by the open issues #14–#16).** Two recurring frictions:
(1) the guard cannot tell a comment or formatting edit from a code change, so a comment
fix costs the same red-first ceremony (or a refactor licence) as new behavior; (2) the
guard is active for the whole slice, and a slice can mix TDD and non-TDD work. The
owner proposed difftastic (`--check-only`) for (1). This section is the measurement and
the design that came out of it.

**This reopens §80.2 ruling 1, by the owner, on new evidence.** That ruling declined "a
per-language AST comparison" for a *docstring* edit, as machinery built to save one
test run and one licence line. Two things have changed. First, the friction is not only
docstrings: every comment and formatting edit to a source file pays it. Second, the
measurement below shows both classifiers count a docstring edit as a **real** change (it
is a string literal in the tree, readable at runtime). So §80.2's docstring route — stay
in the loop, take the refactor licence — is untouched by this work and stays exactly as
built. COSMETIC covers the class §80.2 did not price: comments, layout, quote style,
line wrapping.

**Point (2) is held — the guard is already per-file.** G1 classifies each write by path:
a file that does not match `SOURCE_GLOB` (a generated `summary.md`, a `.json` data file)
is never guarded, so in the owner's example only the validation script would demand a
red. The friction must come from something else — the summary file matching the source
pattern, the stop guard's green demand, or `/end-slice`'s whole-slice steps — and the
owner has been asked for the concrete instance. Nothing is designed for (2) until it
arrives.

### 82.1 Measured — difftastic 0.71.0, 35 edits in six languages, 2026-10-19

Windows x86_64 release binary (`difft-0.71.0-x86_64-pc-windows-msvc.zip`, published
2026-09-18). Each case carries a ground truth: *cosmetic* (comment or layout only) or
*real* (can change behavior or what the gate checks). An **unsafe miss** is a real edit
classed as cosmetic — the guard would wave it through. A **safe extra** is a cosmetic
edit classed as real — it costs today's ceremony, no more.

| Classifier | Unsafe misses | Safe extras |
|---|---|---|
| `difft --check-only --exit-code --ignore-comments` | 4 | 3 |
| `difft --check-only --exit-code` (comments count) | 0 | 13 — every comment edit |
| `difft --exit-code --ignore-comments` (full diff) | **5** | 3 |
| Python `ast.dump(ast.parse(...))` (Python cases only) | 2 | 0 |

- **All four `--check-only --ignore-comments` misses are directive comments:**
  `# type: ignore`, `# noqa`, `// @ts-expect-error`, `//go:build`. They read as comments
  and change what the type checker, linter or build does.
- **The full-diff mode is unsafe for this use.** It printed "No syntactic changes" for
  a Python statement dedented out of an `if` block; `--check-only` caught the same
  edit. Upstream: Wilfred/difftastic#587 (open) is that display defect. #411 (open,
  Kotlin, a dropped `?`) is a false "no change" in the comparison itself, which
  `--check-only` would share for any grammar that drops anonymous tokens.
- **Safe extras:** a quote-style swap, redundant parentheses, a dropped TypeScript
  semicolon.
- **Got right:** comment edits, black-style re-wrapping, operator spacing, blank lines,
  CRLF line endings, a new file, a syntax error in the edited file (falls back to a line
  diff under the default `--parse-error-limit 0` and counts as a change).
- **Cost:** median 94 ms, max 293 ms per call over 105 calls, process start included.
  The binary is **116 MB**.

### 82.2 Measured — Python `ast`, the same cases plus an indentation sweep

- `ast.dump` compare: **0 safe extras** (quote style and redundant parentheses
  correctly cosmetic), **2 unsafe misses**, both directives. `ast.parse(...,
  type_comments=True)` records `# type: ignore` as a `TypeIgnore` node and catches it
  (verified). `# noqa` is an ordinary comment to every parser; only a directive-line
  check catches it.
- **Nine indentation-only edits that change behavior** (a statement moved into or out
  of `if`, `for`, `while`, `with`, `try`, `except`; a `return` into `except`; a method
  out of a class): `ast.dump` and `difft --check-only` both caught **9 of 9**.
- Standard library, in the guard's own process: no binary, no subprocess, no new
  dependency in either dialect (the Copilot guard already requires python or node for
  its JSON parsing).

### 82.3 Measured — a Python-`ast` equivalent per language

Comparators prototyped and run against comment-only, reformat, operator-change,
redundant-parens and directive fixtures. TS, Java and C# measured here (typescript
5.9.3 on node 25.8.2; JDK 20.0.1; .NET SDK 7.0.203); Go and Rust have no toolchain on
this machine, so those rows come from documentation only.

| Language | Parser | Ships with | Cost per call | Verdict |
|---|---|---|---|---|
| TypeScript | `ts.createSourceFile` + `forEachChild` walk of node kinds and token text | the project's own `typescript` package | **274 ms** measured (bare `node` ~100 ms) | no new dependency |
| Java | `JavacTask.parse()` + `TreeScanner` (`jdk.compiler`) | any JDK — every Maven/Gradle build has one | **730 ms** single-file launch; **355 ms** precompiled; **320 ms** with `-XX:TieredStopAtLevel=1` | no new dependency, costly |
| C# | Roslyn `CSharpSyntaxTree.ParseText` + `SyntaxTree.IsEquivalentTo(topLevel: false)` | the .NET SDK (`sdk/<ver>/Roslyn/bincore/`), compiled once with the SDK's own `csc.dll` — no NuGet restore, no project file | **185 ms**; one-time compile ~0.8 s | no new dependency; the DLL path is SDK-version-specific |
| Go | `go/parser` without `ParseComments` | stdlib | not measured | no new dependency — **out of scope by ruling** |
| plain JS | none in Node | — | — | only if `typescript`, acorn or babel happens to be installed |
| Rust | none on stable (`-Zunpretty` is nightly-only) | — | — | needs the `syn` crate |

Gotchas the prototypes found:
- **C# misses real code in an inactive `#if` block.** `ParseText` defines no
  preprocessor symbols, so the body of `#if DEBUG` is disabled-text trivia and an edit
  inside it compared **equal**. The comparator must also compare every directive and
  disabled-text trivia span verbatim.
- **Directive comments are missed in every language:** `// @ts-expect-error`,
  `// NOPMD`, `//noinspection`, `// CHECKSTYLE:OFF`, `#pragma warning disable`. Java's
  `@SuppressWarnings` is an annotation and is correctly a change.
- **Redundant parentheses stay in the tree** in TS, Java and C# — a safe extra.
- **TS:** compare node kinds plus token text, never positions; `forEachChild` does not
  visit JSDoc, so a JSDoc type edit in a `checkJs` project is invisible; pick the script
  kind by extension (`.ts`, `.tsx`, `.js`); a parse error counts as a change.

### 82.4 Measured — what Copilot CLI's edit tools carry, 2026-10-19

Copilot CLI 1.0.88. Counted read-only from the local session logs
(`~/.copilot/session-state/*/events.jsonl`, 199 sessions, 2026-08-03 → 2026-09-28):

| Tool | Models | Calls | Arguments | Rebuild the post-edit file? |
|---|---|---|---|---|
| `edit` | claude-sonnet-4.6, claude-haiku-4.5, kimi-k2.7-code, kimi-k3 | 322 | `{path, old_str, new_str}` — no `replace_all` seen | easy: require exactly one match, replace literally |
| `create` | claude-sonnet-4.6, kimi-k3, kimi-k2.7-code | 80 | `{path, file_text}` | trivial |
| `apply_patch` | gpt-5.3-codex (159), gpt-5.4-mini (64) | 223 | raw V4A patch text; bare `@@` separators only, no `@@ <anchor>`, no `*** Move to:` | possible, risky |

- **Which tool fires depends on the model, not the CLI.** `COPILOT.md`'s rows "`edit` —
  did not fire" and "`create` — did not fire" (bench, 1.0.77, 2026-08-05) were almost
  certainly the model in use at the time. **Re-verification item:** correct that table
  when this ships. The guard's matcher `edit|create|apply_patch` is right as it stands.
- **These shapes are from the session log, not from hook stdin.** The third-party Probity
  adapter treats the two as identical; for 1.0.88 that is inferred, not measured.
- **`apply_patch` is defined only by implementations.** References: OpenAI's MIT
  `apply_diff.py` (openai-agents-python) and Codex's `codex-rs/apply-patch`. Codex
  matches context in loosening passes (exact, then trailing whitespace, then trimmed,
  then Unicode punctuation folded). Copilot's own applier is closed, so a port can
  rebuild a file Copilot would not produce.
- **The fail direction matters here:** documented, a Copilot command hook that crashes
  or exits non-zero **denies** the call; a timeout fails open. Every new path in the
  shell guard must keep exiting 0 on its own failure — §46.3's hook-fails-open rule,
  which on Copilot the script has to enforce rather than assume of the CLI.

### 82.5 Prior art — nobody classifies edits deterministically

- **nizos/tdd-guard** (a Claude Code PreToolUse hook) now points new users to
  **nizos/Probity** (Claude Code, Codex, Copilot CLI). Probity asks an **LLM** to judge
  each diff against the transcript and allows refactors under green; it has no
  comment/format classifier. Its Copilot adapter handles `bash`, `create` and `edit`;
  **`apply_patch` falls through to a no-op**, so its TDD rule silently does not apply
  under GPT models — the gap 82.6 step 4 would close for the kit.
- No deterministic cosmetic-vs-behavioral classifier (AST or difftastic) was found in a
  TDD hook. Reddit turned up nothing usable. The recorded complaints are GitHub issues:
  agents writing through the shell to get around Edit/Write guards (the class in #15),
  and false "no failing test" blocks from stale state (adjacent to #16).

### 82.6 Ruled 2026-10-19 — the direction, with the owner's language scope

The owner accepted the recommended direction with one change: the first build supports
**Python, Java, C# and TypeScript**. **difftastic is not adopted:** a 116 MB optional
binary with known grammar-level misses, whose only unique coverage was plain JS and
Rust, both outside the ruled scope.

1. **The classifier runs only where the write would otherwise be denied or logged as a
   violation** — G1's last two branches, never on a write already licensed. The cost
   lands only on edits that today cost a licence declaration, which is what makes
   Java's 320–730 ms affordable.
2. **Rebuild the post-edit file from the payload.** Claude Code: `Write` (`content`),
   `Edit` (`old_string`, `new_string`, `replace_all`). Copilot: `create` (`file_text`),
   `edit` (`old_str`, `new_str`). Read the file on disk, require the match the tool
   requires, replace literally. `apply_patch` keeps today's behavior until step 4.
3. **Classify by extension:** `.py` in-process (`ast` with `type_comments=True`); `.ts`
   and `.tsx` via node and the project's own `typescript`; `.java` via the JDK's
   compiler API; `.cs` via the SDK's Roslyn, with directive and disabled-text trivia
   compared verbatim. **Plus a directive-line check for every language:** the multiset
   of lines matching that language's directive patterns must be identical before and
   after.
4. **Copilot `apply_patch` rebuild — later, after a shape-only live probe** (key names
   and line prefixes, no content) settling: hook-stdin vs session-log shape, `@@`
   anchors, `*** Move to:` and `*** End of File`, CRLF, and Copilot's match leniency.
   Running the probe is the owner's call.

**The invariant every step keeps: a classifier can only *grant* the exemption.** A
missing toolchain, a parse error, a failed or ambiguous match, a timeout, an unknown
extension — each means "real change", today's rule applies, and the reason is logged.
The worst case is today's friction, never a write let through that should not be. A
cosmetic write is logged (`OK production write (cosmetic: <classifier>)`), and both
dialects exit 0 on every path.

### 82.7 Decisions owed

1. **The ramp (§31.8→§31.10).** This is an exemption, not new enforcement, but it
   changes what the guard lets through. Proposed: ship log-only first — the guard
   records `WOULD-EXEMPT (cosmetic: <classifier>)` beside today's outcome for one arc —
   with pre-registered criteria. **Value:** a stated count of would-exempt writes per
   arc that today needed a licence or were denied. **Safety:** zero would-exempt writes
   the owner, reading the log against the diff, judges behavioral. Then arm it, with
   the §16 clock from the release that arms it.
2. **Does a cosmetic write arm the stop guard?** Proposed **no**: nothing about it
   needs a green, and G2 already treats a docs session as clean.
3. **Where the Java, C# and TS comparators live and how they are cached.** They are new
   kit-owned hook files (today `.github/hooks/` holds exactly three). The C# and Java
   comparators compile once; the cache would sit in the guard's state directory, keyed
   by toolchain version. Derive the ripple (setup's install list, `/sdlc-update`,
   `MANIFEST`, both READMEs, `COPILOT.md`, the CLAUDE.md layout text) mechanically at
   build time (§4a), not from this list.
4. **The docs-only rule.** `SDLC.template.md`, `/next-slice` §4 and `/end-slice` step 1
   say any source file voids a docs-only slice. Should a classifier-verified cosmetic
   source edit keep a slice docs-only? `/end-slice` confirms from `git status`, not the
   guard, so a yes means running the classifier at close-out too. Docstrings are
   unaffected either way (see the reopening note above).
5. **The directive pattern lists per language** — a starting set is in 82.1 and 82.3;
   needs the owner's sign-off as a list, because a missed directive is the one known
   unsafe miss.
6. **Point (2), mixed slices** — awaiting the owner's concrete instance.

### 82.8 Artifacts

The prototypes are in the repo at **`tools/cosmetic-prototypes/`** (copied from the
measuring session's scratchpad 2026-10-19, sources and fixtures only — no compiled
output, no `node_modules`). They are the seed for the build's `tools/cosmetic-check.py`,
not a proof themselves:
- `probe.py` (the 35 cases, three difftastic modes and `ast.dump`) and `indent.py` (the
  nine-edit indentation sweep) — `python -I probe.py <difft> <work-dir>`; difftastic is
  not vendored (0.71.0 release zip, 82.1);
- `tscmp.js` — resolves `typescript` from the cwd, then its own directory (`npm install`
  there per `package.json`, which pins the measured 5.9.x);
- `JavaAstCmp.java` — `java JavaAstCmp.java <a> <b>`;
- `cs/CsAstCmp.cs` with `cs/build.rsp` (the `csc` arguments, run from the prototype
  root; its reference paths are this machine's .NET SDK 7.0.5 packs) and
  `cs/CsAstCmp.runtimeconfig.json`; it also needs the SDK's two
  `Microsoft.CodeAnalysis*.dll` beside the built DLL;
- `fx/` — the per-language fixtures.

Each comparator exits 0 for equal, 1 for different, 2 for a parse error.

### 82.9 Ruled 2026-10-19 — all six, and a third adopter changes the coverage picture

1. **No log-only stage — the exemption ships armed.** A deliberate owner override of
   the ENF ramp (§31.8→§31.10), with its reason: the owner runs the first adopter and
   will meet a wrong exemption first. The price is paid in testing instead (ruling 7).
2. **A cosmetic write does not arm the stop guard.**
3. **One new kit-owned file, `.github/hooks/sdlc-cosmetic.py`, verbatim for both CLIs**
   — the `sdlc-close-out.sh` pattern. It carries the Python check, the directive lists,
   and the TS, Java and C# comparator sources as embedded text. Two entry points:
   imported by path by the Claude guard (Python costs no process); and a CLI,
   `python .github/hooks/sdlc-cosmetic.py <before> <after>` → exit 0 cosmetic, 1 real,
   2 cannot tell, called by the Copilot shell guard and by `/end-slice` (ruling 4).
   Compiled comparators are cached in the git directory, never the working tree:
   `<git-dir>/sdlc-tdd/cosmetic/<lang>-<toolchain version>-<source hash>/`, written to a
   temp name and renamed. Java compiles once with `javac` and runs with
   `-XX:TieredStopAtLevel=1`; C# compiles once with the SDK's `csc.dll`; TS needs no
   compile and resolves `typescript` upward from the edited file. Every subprocess has
   its own timeout (compile ~30 s, compare ~5 s); a timeout is "real". **Stated limit:**
   a Copilot project with node and no python gets no exemption — today's rule, and
   `COPILOT.md` says so.
4. **A classifier-verified cosmetic source edit keeps a slice docs-only.**
   `/end-slice` step 1 runs the CLI over each source file in the slice (base vs now);
   any exit other than 0 voids the declaration exactly as a source file does today.
   `SDLC.template.md` and `/next-slice` §4 change with it (invariant 2). Docstrings stay
   real (82.0), so §80's docstring route is unchanged.
5. **The directive lists — approved as reviewed, with three calls:** `#region` and
   `#endregion` cosmetic; C# `///` XML doc comments cosmetic (a malformed one is the
   gate's catch); a line-1 shebang in Python real. Matching: case-insensitive substring
   per line; the multiset of matching lines must be identical before and after; C#
   preprocessor directives other than the region pair are compared verbatim, which also
   closes the inactive-`#if` miss. The approved lists:
   - **Python:** `# noqa`, `# ruff:`, `# type:`, `# pyright:`, `# mypy:`, `# pylint:`,
     `# pragma:`, `# nosec`, `# fmt: off|on|skip`, `# isort:`, `coding:`/`coding=` on
     lines 1–2, `#!` on line 1.
   - **Java:** `//noinspection`, `NOPMD`, `CHECKSTYLE:OFF`, `CHECKSTYLE:ON`,
     `CHECKSTYLE.OFF`, `NOSONAR`, `@formatter:off|on`, `spotless:off|on`, `$NON-NLS-`,
     `fallthru`, `fall through`, `falls through`.
   - **C#:** every preprocessor directive except `#region`/`#endregion`;
     `ReSharper disable`, `ReSharper restore`, `<auto-generated`, `NOSONAR`.
   - **TypeScript:** `@ts-ignore`, `@ts-expect-error`, `@ts-nocheck`, `@ts-check`,
     `/// <reference`, `/// <amd-module`, `@jsx`, `@jsxImportSource`, `@jsxFrag`,
     `@jsxRuntime`, `eslint-disable`, `eslint-enable`, `/* eslint `, `/* global`,
     `prettier-ignore`, `biome-ignore`, `istanbul ignore`, `c8 ignore`, `v8 ignore`,
     `webpackChunkName`, `webpackIgnore`, `@vite-ignore`, `__PURE__`.
6. **Point (2), mixed slices — waits for the next `/sdlc-retro`.**
7. **The test plan — approved:**
   1. `tools/cosmetic-check.py`, a re-runnable proof: the ported 35-case corpus and
      nine-edit indentation sweep; per-language fixtures; one added and one removed case
      per directive in ruling 5; C# `#if`/`#define`/`#region`; TS triple-slash and
      `@jsx`; failure paths (toolchain off PATH, compile timeout, corrupt cache, parse
      error, unknown extension); and mutations each run must catch — drop
      `type_comments`, drop the directive check, drop the C# trivia compare, treat a
      parse error as equal, accept an ambiguous `old_str` match.
   2. Both guard suites extended end to end with real payloads: with deny armed, a
      cosmetic Claude `Edit`/`Write` and Copilot `edit`/`create` are allowed, logged,
      and leave the stop guard unarmed; a real edit is denied exactly as today;
      `apply_patch` exactly as today; a crashing classifier still exits 0 under today's
      rule.
   3. Live on the bench: a Claude Code session; Copilot with a Claude model (`edit`) and
      a GPT model (`apply_patch`, unchanged).
   4. The adopters as canaries after `/sdlc-update`.

**A third adopter, filed the same day: `D:\chainmail-webfactory`** — TypeScript, a pnpm
workspace, Claude Code, adopted on 0.33.0 (2026-10-15), Phase 01 merged. It changes the
coverage picture §82.9 ruling 1 leaned on: the field canaries are now **TFit (Python,
Claude Code)**, **chainmail (TypeScript, Claude Code)** and **ai-news-dashboard (Java,
Copilot)**; only C# has no adopter and rests on the suites and the bench. Three build
notes it forces:
- **TypeScript 6.** Its `typescript` is `^6.0.3`; the prototype ran on 5.9.3. The
  comparator must be proven against 6.x before it ships.
- **Resolve `typescript` per file.** In a pnpm workspace a package can pin its own
  version; resolve upward from the edited file, then from the root.
- **Its `SOURCE_GLOB` covers `.js`, `.jsx`, `.mjs` and `.cjs` as well as `.ts`/`.tsx`.**
  Plain JS was ruled out because Node has no parser — but where `typescript` resolves,
  the same comparator parses JS (the prototype measured it: comment and format equal,
  operator change different). **Ruled 2026-10-19 (owner): included.** `.js`, `.jsx`,
  `.mjs` and `.cjs` get the exemption when `typescript` resolves from the edited file,
  and today's rule when it does not — no new parser, no new dependency. They use the
  TypeScript directive list, and the test plan's TS fixtures gain a JS-family case per
  extension.

### 82.10 Built and ruled 2026-10-19 — the classifier and its proof; five departures confirmed; shipped as 0.34.0

**Built (uncommitted at time of writing):** `templates/sdlc-cosmetic.template.py` →
`.github/hooks/sdlc-cosmetic.py`, and `tools/cosmetic-check.py` — the unit pass covers
82.9 ruling 7.1 in full, every TS case runs on typescript 5.9.3 **and 6.0.3** (the third
adopter's pin), and the mutation pass carries ruling 7.1's five mutations plus fifteen
more. A missing toolchain reports SKIPPED and exits 1 as INCOMPLETE; typescript is not
vendored (`--ts <dir>`). Cost on this machine: first call compiles (Java 1.4 s, C# 1.1 s),
warm calls 0.36–0.51 s through the CLI, python startup included. The guard integration,
both guard suites (7.2), ruling 4's `/end-slice` change and the install ripple are not
started.

**Five departures from 82.9, confirmed by the owner:**
1. **Timeouts are 12 s compile + 8 s compare**, not ~30 s + ~5 s. Both hook configs
   allow 30 s and a Copilot hook timeout fails open (82.4), so a 30 s compile could
   carry the hook past its limit and wave the write through. 8 s, not 5, because a C#
   compare passed 5 s under parallel load.
2. **The directive check is ordered and anchored, not a multiset.** Each directive line
   must keep its order and its nearest code line above and below. A multiset misses a
   moved `// @ts-expect-error`, which then suppresses a different line. Cost: a reformat
   beside a directive is a safe extra.
3. **Directive matching ignores whitespace as well as case** — `#noqa` is `# noqa` to
   every linter.
4. **Two CLI modes beyond `<before> <after>`:** `write [<file>]` (a hook payload on
   stdin, rebuilt and classified — so the Copilot shell guard carries no copy of the
   rebuild) and `--as <path>` (the file a pair stands for — `/end-slice` compares a temp
   copy of the base).
5. **Java runs the `java` beside `javac`**, never PATH's: on this machine PATH's java is
   a Java 8 JRE that cannot run what JDK 20 compiles.

**Two calls on what the build noticed:**
- **A Javadoc `@deprecated` stays cosmetic** — it does not change execution. A TS JSDoc
  `@deprecated` **stays real**: the parser sets `NodeFlags.Deprecated` on the
  declaration, and a lint gate (typescript-eslint `no-deprecated`) can fail on it. Both
  pinned as cases.
- **`.mts` and `.cts` are mapped** to the TypeScript comparator, for consistency with
  ruling `.mjs`/`.cjs` in; no current adopter's `SOURCE_GLOB` covers them.

**Then built the same day — 7.2, ruling 4 and the ripple:**
- **7.2 green in both dialects.** `tools/tdd-guard-claude-check.py` 64/64 cases, every
  mutation caught (five new: a cosmetic write arms the stop guard; "cannot tell"
  grants; a narrowed `except`; bytecode written into `.github/hooks/`; the classifier
  consulted on a licensed write). `tools/tdd-guard-check.py` 92/92 under python, 87/87
  under node-only (where C1 asserts the stated limit: denied), 34/34 mutations (three
  new). A crashing classifier exits 0 and denies in both.
- **Ruling 4 as written:** `/end-slice` step 1 shows each source file's pre-slice
  content (`git show <base>:<path>`, base = `HEAD`, or the parent of the slice's first
  commit) to the CLI with `--as`; `SDLC.template.md` slice-loop step 4 and `/next-slice`
  §4 now say a *docstring* never keeps a slice docs-only and a comment/layout edit does
  only on the classifier's word at close-out. Smoke-tested in a scratch repo: a CRLF
  working copy against an LF blob reads cosmetic, a real change exits 1.
- **Install: always, both CLIs, never offered** — the `sdlc-impact.py` pattern, not
  tied to the guards' accept, because `/end-slice` asks it whether or not the guards
  are installed. Rippled through setup's install list and close-out exit list (seven →
  eight verbatim files), `/sdlc-update` (table, loop, denominator, a 0.34.0 note), the
  root README (tree, table, loop, denominator, note), the shipped README, CLAUDE.md
  (three → four kit-owned files), `COPILOT.md` (a mapping row with the node-only limit;
  the `edit`/`create` rows corrected from 82.4's count), `GATE_RECIPES.md` (the
  exemption under G2), invariant 13's denominator, and `/kit-check` (seven suites, with
  `--ts`). The version is written as 0.34.0 throughout — provisional until release;
  MANIFEST and VERSION are left for the release commit.
- **Still open:** 7.3 (the live bench) and 7.4 (the adopters).

**7.3 run on the bench, 2026-10-19 — all five writes as ruled.** `D:\AICourse\copilot-ci-test`
(JS, `SOURCE_GLOB` `*.js`), both dialects instantiated from the committed templates, the
classifier installed, a stub `node_modules/typescript` loading 6.0.3, deny armed; one
`cli.js` line per session. Claude Code 2.1.303 (Sonnet), Copilot CLI 1.0.88 launched
from Git Bash:

| Route | Write | Tool fired | Guard log | Outcome |
|---|---|---|---|---|
| Claude Code | comment line | `Edit` | `OK production write (cosmetic: typescript 6.0.3)` | allowed; stop clean |
| Claude Code | `/ 100` added | `Edit` | `not cosmetic (… the syntax tree differs)`, `DENY` | denied, file unchanged |
| Copilot, claude-sonnet-5.5 | comment line | `edit` | `OK production write (cosmetic: typescript 6.0.3)` | allowed; stop clean |
| Copilot, claude-sonnet-5.5 | `/ 100` added | `edit` | `not cosmetic (… differs)`, `DENY` | denied |
| Copilot, gpt-5.3-codex | comment line | `apply_patch` | `not cosmetic (no rebuild for the apply_patch tool)`, `DENY` | denied — today's rule |

Under Copilot the Claude-dialect blocks stood down silently, as 0.31.3 requires.
`claude-sonnet-4.6`, the model 82.4 counted, is no longer offered; `claude-sonnet-5.5`
is. The bench was restored afterwards (hooks, `cli.js`, deny flag, the stub); its guard
log keeps the lines.

**One defect found and fixed:** the `apply_patch` session first logged `not cosmetic (no
tool arguments in the payload)` — true of the code path, false of the payload, which
carries raw patch text. `rebuild` now names the tool first ("no rebuild for the
apply_patch tool"), the cosmetic-check case pins that wording, and the `apply_patch` row
above is the re-run.

**One hazard observed, for triage, not fixed:** the bench's two dialects had been
instantiated with different `{{TEST_CMD_PATTERN}}` values — `*node *test*` in the
Python dialect, `*node*test*` in the shell. The spaced value is harmless to `fnmatch`
and a **syntax error** in a shell `case` arm, and Copilot reads the shell's exit 2 as
deny: every write refused, `Denied by preToolUse hook: hook exited with code 2`, no
guard log line. `sdlc-setup` says to resolve the pattern identically in both dialects,
and the recipe's suggested values carry no space, so no adopter is known to hold one;
but nothing states that the value must be a valid shell case pattern.
**Fixed for 0.34.0 (owner-directed, same day):** `GATE_RECIPES.md` states the rule
(no spaces, `|` between alternatives, the same value in both dialects, `sh -n` the
instantiated script) and `sdlc-setup`'s guard bullet repeats it. `tools/tdd-guard-check.py`
gains P1 — every row of the recipe's per-language table instantiates into a script
`sh -n` accepts — and P2, a spaced control it must reject.

**Released as 0.34.0, 2026-10-19.** The release `/kit-check` (three parallel reading
passes plus the suites) found and fixed, in-session:
- **The docs-only rule only reached unplanned edits.** `/plan-phase`, the template's
  phase-spec line and slice-loop step 4, and `/next-slice` §4 still required "no
  production source" to plan `none`. They now except comments and layout.
- **"Docstring" was wrong outside Python.** Only a string literal the parser keeps is
  code; Javadoc, JSDoc and C# `///` are comments, except a TS `@deprecated` tag.
- **`/end-slice` step 1** now:
  - writes the base byte-exact, because PowerShell's `>` re-encodes;
  - quotes the classifier line in the hand-back;
  - voids the declaration where `spec/SDLC.md` predates the clause.
- **The template's guard claim is now conditional** ("where the installed guards
  consult it"), and the guard note records whether they do, at setup and at update.
- **Five shipped files pointed at the root-only `FEATURE_PLAN.md`.** None had at
  0.33.0, and the pointers now name the shipped recipe.
- **The update procedure's new-files clause never named the classifier**, nor the impact
  adapter since 0.28.0. Also fixed in the same area:
  - the README's exception count;
  - the bundle README's verbatim count and update summary;
  - a lost line continuation in both classifier loops.
- **Invariant 13 and `/kit-check`'s mirror lacked the 0.34.0 controls.** Also fixed:
  - the recipe's "state I/O only" timeout line;
  - the `#region`/`#endregion` wording;
  - `sh -n` now names an `sh` that resolves;
  - node is named as a TS requirement;
  - the language-coverage line is marked a claim.

Suites run at the release:
- gate-hook OK; skill-ledger 17; impact 20/16; cosmetic 343/20; Claude guard 64/30.
- Close-out: 56 cases, 35/35 mutations, but **exit 1 on the S2 docs budget**. The
  slowest docs invocation took 5.41 s under concurrent suite load; the unit pass in
  the same run had a median of 303 ms and a 5.3 s stall. Re-run alone three times,
  the docs pass was green each time, its slowest invocation 412–424 ms.
  `close-out.template.sh` is unchanged since 0.33.0. **Fixed the same day
  (owner-directed):** the docs budget now reads the median, as the unit and stop
  budgets have since §77; the slowest is still printed but not asserted. With 7
  samples the median is the 4th, which a single stall cannot move.
- **The Copilot guard suite's mutation pass was not re-run** (owner-directed: it
  takes about 1.5 h). Its unit pass ran on the final bytes, 94/94 python and 89/89
  node. Its mutation result, 34/34, is from the full run at 13:12 that day, on a
  template that differs only in one comment block.

Seen but left as they were, since they predate this release: `COPILOT.md`'s detection
row counts `.github/hooks/` as a Copilot signal, though Claude Code installs there
too since 0.24.0; and `sdlc-update.md`'s "Compare everything under `.claude/…`"
sentence names only Claude paths.

**7.4, the adopter canaries — the first one caught a release defect (2026-10-19).**
- **chainmail (TypeScript, Claude Code)** → `chainmail-webfactory#2`.
  - 18/18 kit-owned files UNCHANGED.
  - The guard was pristine and is re-derived; the diff is the 32-line hunk only.
  - Gate green, 216 tests.
  - Canary on a real workspace package with deny armed, the package's own typescript
    6.0.3: a JSDoc wording change was allowed as cosmetic; `??` → `||` and an added
    JSDoc `@deprecated` were denied.
- **TFit (Python, Claude Code)**: its update gate went **red on the kit's own file**.
  - `.github/hooks/sdlc-cosmetic.py` failed ruff's default `E741` (a loop variable
    `l`, three times), and a comment ruff read as a malformed `noqa`.
  - TFit lints `.github/hooks/`; chainmail's eslint never sees Python, and the kit's
    own proofs never run a linter over the shipped hooks.
  - **0.34.1** renames the variable and rewords the comment; behavior unchanged.
  - The other shipped Python templates were already ruff-clean.
- **Proof added, same day (owner-directed):** `tools/shipped-lint-check.py` runs
  `ruff check --isolated` over every `git ls-files sdlc-kit '*.py'`, the guard template
  instantiated with the recipe's Python row. It runs 5 planted mutations, and the real
  specimen: the 0.34.0 classifier read from its tag must fail (it does, with 4
  problems). It is `/kit-check`'s eighth suite and in invariant 13's list.
- **Two TFit-specific calls, left to the owner:**
  - 0.33.0's slice-end graph refresh is not folded. TFit keeps graph regeneration
    owner-run.
  - Its own freshness amendment is kept, as a hunk. 0.33.0 returns the same "current"
    verdict but different wording, which TFit's test pins.

**7.4 complete, 2026-10-19 — all three adopters on 0.34.1, PRs open for the owner.**
- **chainmail (TypeScript)** → `chainmail-webfactory#2`, as above, moved to 0.34.1.
- **TFit (Python)** → `tfit-qa-app#32`.
  - 0.32.0 → 0.34.1. Its four local amendments are kept:
    - `end-slice.md` and `sdlc-impact.py`: carried as hunks;
    - the guard: a 3-way merge with one insert/insert conflict, both blocks kept; the
      residual is 190 lines both before and after.
  - Gate: ruff, mypy, 1252 passed.
  - Canary, through `python-ast`: a comment was allowed; a real change and a
    docstring edit were denied.
- **ai-news (Java, Copilot)** → `ai-news-dashboard#22`.
  - 0.32.0 → 0.34.1, 20/20 UNCHANGED. The shell guard is re-derived, `sh -n` clean.
  - Gate: 104 tests.
  - Canary, the Copilot `edit` payload under Git Bash `sh` with JDK 20 `javac`: a
    Javadoc and a line comment were allowed; `!=` → `==` was denied.
- **Two owner rulings ride on the PRs.** 0.33.0's slice-end graph refresh is unfolded
  in both TFit and ai-news, which carry `.ua/` graphs. TFit's freshness amendment was
  called redundant except for its wording here — **wrong, corrected in §83.1 (5)**.
- **C# remains covered only by the suites and the bench**, as ruled; no adopter uses
  it.

---

## 83. GRAPH — the graph refreshes cheaply at every slice end and fully at the phase
## end only when code went missing; two switches an adopter can turn off — ruled
## 2026-10-19

Opened from the two owner decisions the 0.34.1 adopter PRs carried (§82.10, 7.4), and
walked through with the owner one decision at a time.

### 83.1 What was wrong, measured before ruling

1. **0.33.0's slice-end refresh is unconditional in the command.** `end-slice.md` ends
   with "Then refresh the graph", and nothing checks whether the project's `spec/SDLC.md`
   took the rule. Only the general "the process file wins" rule held it off in a
   project that had not folded it — which no command enforces. The adopter PRs' "stays
   off until folded" was therefore not reliably true.
2. **An incremental `/understand` never adds a file.** Understand Anything 2.9.4's
   incremental path re-analyses `git diff <graph commit>..HEAD`, but `compute-batches`
   batches only files in the saved `scan-result.json` inventory. TFit measured this at
   its Phase 12 close: ten files absent from a graph whose stamp read current. Only
   `--full` re-lists the files.
3. **Detection exists and costs nothing.** The plugin's `scan-project.mjs` enumerates
   files deterministically (no model) and gives each a `fileCategory`: `code`,
   `script`, `docs`, `config`, `infra`, and others. `code` is also its fallback for an
   unrecognized extension, and `LICENSE` counts as code. TFit's
   `scripts/ua_graph_coverage.py` already compares the scanner's list with the graph's
   file nodes.
4. **`/understand` with the graph already at HEAD asks the user a question** ("full
   rebuild, review, or nothing?"). An automated call must not be made in that state,
   or the close-out stalls on a prompt.
5. **TFit's freshness amendment is not just a wording difference.** It runs before the
   kit's check and returns "current" for any graph descending from the base. That skips
   0.33.0's second ancestry test (the graph's commit on HEAD's line), so a graph built
   on a sibling branch reads current, where the kit says `may be stale`.
6. **The plugin is installed on both CLIs on the owner's machine:**
   - Copilot CLI: 2.9.4, direct from GitHub, 2026-08-29, enabled, with a
     `.copilot-plugin` manifest. That is how ai-news's graph was built.
   - Claude Code: 2.9.4 at TFit project scope, and 2.9.7 at user scope since
     2026-10-16.
   - Whether a Copilot session can invoke the `understand` skill is **inferred, not
     measured**.
7. **The adopters start from three different places:**
   - chainmail: an owner ruling against the slice-end refresh (Phase 01 retro, its
     finding 5), made on the premise that a refresh needs `--full`; a **tracked** `.ua/`.
   - TFit: owner-run `--full` at the phase end.
   - ai-news: no regeneration in practice; its graph has been stale since 2026-09-01.

### 83.2 Rulings (owner, 2026-10-19)

1. **Two switches, one line in `spec/SDLC.md`** *Architecture impact view*, e.g.
   `Graph refresh: slice-end incremental on · phase-end full-when-code-missing on`. The
   commands read it, and an adopter edits it to turn either off. Where the line is
   absent, the commands state that the project predates the rule and refresh nothing —
   this closes 83.1 (1).
2. **The phase-end trigger:** `code`- and `script`-category files that the full scan
   covers but the graph lacks. That is "missing from the graph", not "added this
   phase", so an earlier gap heals. Docs, config and the rest never trigger it; a doc
   absent from the graph shows in the impact view as unmapped (`PARTIAL`), stated.
3. **The agent runs the refresh where the plugin is available; otherwise, one stated
   line plus a marked owner action in the hand-back. It never blocks.** Detection is a
   new mode of the kit-owned adapter, `python .github/hooks/sdlc-impact.py coverage`,
   which:
   - finds the scanner in either plugin home;
   - uses the newest version and names it;
   - says "cannot check" without node or the plugin.
4. **Existing adopters carry their recorded rulings over** at `/sdlc-update`, rather
   than being re-asked. New adoptions get both switches on from setup.
5. **Two values only, `on` and `off`** — no owner-run value. **TFit gets both on**: the
   owner overrides TFit's owner-run ruling deliberately ("we are starting from messy
   circumstances"), and its update replaces that ruling's text so the two cannot
   disagree. chainmail carries slice-end off and phase-end on; ai-news gets both on.
6. **TFit's freshness amendment is retired** at its next update. The update removes the
   hunk and changes the one expected string in `tests/test_sdlc_impact_freshness.py` to
   the kit's wording; the test's scenario (a graph ahead of the base on HEAD's line)
   still passes.

### 83.3 Build notes (to derive mechanically at build time, §4a)

- **Slice end, switch on:** skip when the graph commit is HEAD (83.1 (4)); otherwise
  `/understand`. A tracked graph keeps its own refresh commit.
- **Phase end, switch on:** after the post-merge bookkeeping, run `coverage`; if code or
  script files are missing, `/understand --full`, else "complete".
- **The ripple:** `end-slice.md`, `end-phase.md`, `SDLC.template.md`, the adapter and
  `tools/impact-check.py`, setup, `/sdlc-update` with its carry-over rules, both READMEs
  where they describe the refresh.
- **Test plan:** cases and mutations in `tools/impact-check.py` for the `coverage` mode,
  with a fixture scanner; one live `/understand` run from a Copilot session on the
  bench; the adopters as canaries at their next update.

### 83.4 Built 2026-10-19 — toward 0.35.0, release held for the owner's other fixes

**Two findings from reading the plugin before building:**
1. **83.1 (2) is mostly fixed upstream in 2.9.7, and still live where the adopters
   run.** 2.9.7 adds `prepare-incremental.mjs`. It refreshes `scan-result.json` and
   re-analyses every file in the new scan that the old inventory lacked (old inventory =
   old scan ∪ graph file nodes ∪ fingerprints). It still skips a file the old scan
   listed but the graph never got. 2.9.4 has no such step: it is TFit's project-scoped
   install and the Copilot install. The rulings stand unchanged. On 2.9.7 the coverage
   check will usually read `COMPLETE` and cost one ~4 s scan.
2. **The slice-end "skip at HEAD" test needed a mechanism, not prose.** The commit
   comparison has to resolve the legacy-or-current UA directory and read `meta.json`,
   which the adapter already does. So it became a second small mode, `refresh-check`,
   beside the ruled `coverage`. TFit's post-commit tooling stamps `meta.json` to HEAD
   on non-structural commits, so "graph already at HEAD" is a real slice-end state there,
   not a theoretical one. A graph with no build commit also skips, because `/understand`
   would run a full analysis.

**Built:**
- **Adapter:** `coverage` and `refresh-check`. The scanner is found in either plugin
  home (newest version by numeric sort, read from the install's `package.json`, else
  its directory name) and run with `--exclude-analysis-data`. Code and script files
  missing from the graph give `PARTIAL` with `full-rebuild: needed`. Other categories
  are named under `missing-other` and never trigger a rebuild. Every scan failure,
  including no node, no plugin, non-zero exit, timeout or unreadable output, reports
  `UNAVAILABLE … cannot check`. A failed scan is never treated as an empty file list.
- **Template:** the `Graph refresh:` line, both switches on, and the two refreshes
  restated.
- **Commands:**
  - `/end-slice`: reads the line (absent → nothing runs), then `refresh-check`, then
    `/understand`.
  - `/end-phase`: the bookkeeping bullet becomes the coverage check. Steps 2 and 6 now
    name a stale graph rather than pointing at a step-7 regeneration that no longer
    runs unconditionally.
  - setup: tells the owner the line exists, both on.
  - `/sdlc-update`: the 0.35.0 note with the carry-over rules (ruling 4) and the
    freshness-amendment retirement (ruling 6), stated generally.
- **Docs:** the root README's update paragraph, the CHANGELOG (opened as
  `0.35.0 — unreleased`), and both invariant-13 denominators.

**Fixture:** `tools/impact-fixtures/scan-result.json`, minimized from a real 2.9.7 scan
of the trial project (provenance in `SEED.md`). One of its four not-in-graph files,
`sdlc-cosmetic.py`, was genuinely missing from TFit's live graph that day. Run live
against TFit, the new mode named exactly that file, matching TFit's own
`ua_graph_coverage.py`. Against ai-news it reads `COMPLETE` with the graph stale.

**Suite:** `tools/impact-check.py` passes 41 cases (20 before) and catches 31 of 31
mutations (16 before), exit 0, `plugin-fix` included. Every scan runs in a throwaway home directory, so the
machine's own plugins can never answer a case. The run now takes 16m48s on this machine,
because each mutation re-runs every case on fresh bench repos. Shipped lint is clean.

**A consequence to name, not a defect:** with slice-end `off` and phase-end `on`
(chainmail's carry-over), an arc that only modifies existing files refreshes nothing.
Coverage is complete, so no full rebuild runs, and the next arc's view reads
`may be stale`. Ruling 2 set the trigger as "missing", so this follows from it.
`/end-phase` step 2 names `/understand` as the remedy when it sees the stale line.

**The live Copilot run (83.1 (6)) — measured, and the answer is no.** At the owner's
suggestion it ran in ai-news (trusted, clean, `.ua/` ignored, backed up first), as
`copilot -p "/understand" --allow-all-tools` on CLI 1.0.100.
- **First attempt: void.** Git Bash's MSYS path conversion rewrote the prompt into a
  path under the Git install directory; 8 credits.
- **Second attempt, with `MSYS_NO_PATHCONV=1`:** `skill(understand) → Skill not found`.
  The model fell back to `understand-chat` and summarized the September graph. `.ua/`
  was byte-identical afterwards; 9.9 credits.
- **The cause, from the CLI's own log:** `skills/understand/SKILL.md: argument-hint must
  be a string`. The plugin writes that field as a YAML list, in 2.9.4 and 2.9.7 alike.
  Claude Code tolerates the list and Copilot drops the skill. The same log shows the
  plugin's session-start hook failing under PowerShell (bash syntax: `[ -d … ]`).
- **What this means:** ruling 3's "agent runs it where the plugin is available" is
  never true on Copilot today. The never-blocks path carries it: one line plus an owner
  action, which must name Claude Code (template and `COPILOT.md` now say so). `coverage`
  is unaffected, since it needs only node and the scanner file. ai-news's graph went
  stale on 2026-09-01 for this reason, not through neglect: no Copilot session could
  have refreshed it. The fix belongs upstream, as a one-line change to a string.

**Owner ruling, 2026-10-19: the kit carries its own fix** (not an upstream report).
- **Built:** a third adapter mode, `plugin-fix`. It rewrites a one-item list-form
  `argument-hint` as a string in the frontmatter of every skill in the Copilot
  install(s). It is idempotent, keeps each line's ending (the real file is CRLF), and
  touches no line after the frontmatter and no Claude Code install.
- **Who runs it:** it writes into the owner's home, outside the repository. So setup
  and `/sdlc-update` offer it on Copilot projects, and the commands name it as the
  owner action on `Skill not found`. They never run it.
- **Proof:** four cases (byte-exact against the observed CRLF head) and four mutations.
- **Applied to the owner's Copilot install** after backing up the file: only line 4
  changed, and a second run reported nothing to fix.
- **Verified live:** a fresh Copilot 1.0.100 session in the bench listed `understand`
  with its description, without invoking it, and the session log carried no
  `argument-hint` diagnostic (5.2 credits). ai-news was not refreshed, per the owner.
- **Left alone at first:** the plugin's failing session-start hook (bash syntax under
  PowerShell). Fixed the next day, below.

**The plugin's auto-update hooks on Copilot — measured 2026-10-20, then fixed.**
The owner asked what fixing the session-start hook would take. Three live Copilot
1.0.100 probes followed, each putting temporary hooks in the owner's install, with the
file backed up first and restored to the same sha256 afterwards (about 9 credits):
- **The first probe was read too fast.** It printed plain text and Claude's nested
  `hookSpecificOutput.additionalContext` from a session-start hook in a `-p` session.
  Neither arrived, and I proposed only silencing the error. The owner challenged that:
  silencing a hook is not fixing it.
- **The second probe ran interactively** (a real terminal, driven through pywinpty).
  It tried session start, prompt submit and after-tool hooks in both forms. All fired,
  and none of the five code words arrived.
- **The third probe used top-level `{"additionalContext": …}`,** the form the kit's
  own Copilot gate hook has always used (`GATE_RECIPES.md`). It was delivered on all
  three events: at session start, appended to the prompt as a system reminder, and
  after the tool result as "Additional guidance from postToolUse hooks". The lesson:
  a channel that drops one format is not dead.
- **The defects, three, all measured:**
  - Copilot runs the bash session-start command in PowerShell (11 failures in the
    owner's logs over two days).
  - Copilot runs a plugin hook in the plugin's install directory, so both hooks look
    for `.ua/` there and never find a graph. The project arrives as the payload's
    `cwd` and as `COPILOT_PROJECT_DIR`. `CLAUDE_PLUGIN_ROOT` is set.
  - Copilot discards the plugin's plain-text output, and would discard the nested
    form too.
  - **Not a defect, though I first said it was:** the commit hook's payload. I claimed
    the hook reads `tool_input` where Copilot sends `toolArgs`, and wrote it into the
    first draft of every document here. The probe's own stdin records, read before
    applying the fix, showed otherwise: Copilot hands a plugin hook the Claude payload
    (`tool_name: "Bash"` for its `powershell` tool, `tool_input.command`), which §79.2's
    payload table had already recorded, for repo-level hooks, on 1.0.88. The plugin's matcher fires, and its
    payload reading is correct.
- **Built:** `plugin-fix` now also writes `hooks/sdlc-kit-copilot-hooks.mjs` into the
  Copilot install and points the two `hooks.json` commands at it, as
  `node "<absolute path>" session-start|post-tool-use`.
  - The command has no shell syntax and no variable, so PowerShell and bash run it
    alike.
  - The script makes the plugin's own checks: `autoUpdate` true and a graph present;
    at session start, a build commit other than HEAD; after a tool, a git
    commit/merge/cherry-pick/rebase command, read from `tool_input` (what Copilot
    sends a plugin hook) or from `toolArgs` (its own hooks' field, a JSON string).
  - It prints the plugin's message unchanged, with the prompt's absolute path, as
    top-level `additionalContext`.
  - The rewrite changes only those two command strings and keeps every other byte,
    CRLF included.
  - A `hooks.json` with neither of the plugin's hooks is left alone and reported.
- **The owner's ruling on the consequence:** ai-news keeps `autoUpdate: true`. Once
  the fix is applied there, a Copilot session that opens on its stale graph is told to
  refresh it, as the plugin intends.
- **Proof:** the plugin's `hooks.json` verbatim as a new fixture,
  `tools/impact-fixtures/ua-hooks.json` (`.gitattributes` exempts it from LF
  normalization). Four new cases run the installed script as Copilot does, from the
  plugin's directory with the payload on stdin. Ten new mutations, each caught. Among
  them: the plugin-directory lookup, plain-text output, the nested Claude form, and
  the `tool_input` payload as recorded. The suite passes 45 cases and catches 41 of 41
  mutations, exit 0. Shipped lint is clean.
- **Applied to the owner's Copilot install:** only the two command lines changed, and
  a second run reported nothing to fix.
- **Verified live through the real install:** a temporary stale graph with `autoUpdate`
  on was staged in the bench and removed afterwards. A `-p` session with no tool
  permission quoted the plugin's session-start message verbatim, naming the prompt's
  absolute path, and the session record shows the hook succeeding (3 credits).
- **Doc corrections:** the template's and setup's `autoUpdate` text said a
  PowerShell-primary project gets a session-start-only reminder. That held on Claude
  Code only; on Copilot it got nothing. Both now say what the setting does on each
  CLI.

**Not yet run:** the adopter canaries, at their next update.

## 84. Issues #11–#17 triaged — two findings closed by shipped work and one mostly, ten
## fixes re-aimed, and five defects nobody filed — 2026-10-20

Seven issues filed 2026-10-15 → 10-19, all open until now, verified against the tree at
242b210 (0.34.1 plus §83 GRAPH, built and unreleased):

| issue | from | kit | shape |
|---|---|---|---|
| #11 | first adopter, 12th phase | 0.32.0 | graph freshness over missing files |
| #12 | third adopter, at setup | 0.33.0 | enhancement: setup offers Understand Anything |
| #13 | third adopter | 0.33.0 | hook launchers relative to the session cwd |
| #14 | third adopter | 0.33.0 | edit-time typecheck project-wide; no format check |
| #15 | first adopter, P12 S7 | 0.32.0 | six findings, local fixes with diffs and tests |
| #16 | third adopter, P01 S6 | 0.33.0 | wrapper failure counted as RED; shell writes |
| #17 | third adopter, Phase 01 retro | 0.33.0 | nine findings — the eleventh field report |

**#17 is the only phase retro; it is the eleventh field report**, the first from the
third adopter (`chainmail-webfactory`, TypeScript, Claude Code), and it cites #13–#16 as
its own field data — so the seven are triaged together, not one by one. The other six
were filed mid-arc, "straight away, not held for the next `/sdlc-retro`", by both
Claude Code adopters; the Copilot adopter filed none.

**Its theme is #17's own, and the triage reproduces it inside the kit:** *the controls
observe proxies instead of the facts they guard* — the guard reads "a test ran" from the
command's spelling and "it failed" from any non-zero exit, "nothing was written" from
the absence of an Edit call, and "the arc's files" from the working tree. Two of the four
defects this triage adds (84.4) are the kit doing the same thing in its own newest work:
§83.4's Copilot hook rewrite copies a plugin's text-matching commit detector verbatim,
and §78 recorded "Claude Code runs hooks at the project root" from a measurement of
where a session *starts*, never of a Bash `cd` that moves it — which #13 and #17 now
show breaking every launcher on two adopters.

### 84.1 What the collision with shipped work closes

- **#11 — CLOSED by §83, three residues.** `coverage` (`sdlc-impact.template.py`
  `cmd_coverage`) compares the plugin scanner's inventory with the graph's file nodes
  and says `full-rebuild: needed - /understand --full`; `end-phase.md` step 7 runs it
  and names `--full`; the template says why incremental cannot add a file. Not built:
  the reverse direction (files the graph holds that the tree lost), a `coverage` re-run
  after the `--full` to quote `COMPLETE` as evidence, and the wording — the `slice` and
  `phase` views still print `current at the base` over a hole, so "freshness" still
  reads as completeness to anyone who does not also run `coverage`. One deliberate
  difference: the agent runs `--full` itself where it can (ruling 83.2(3)); #11 asked
  for it always owner-prompted.
- **#15 finding 3 — PREMISE FALSE against the current tree.** Fixed in **0.33.0**
  (58ba34a), before §83: a graph with base ⊑ commit ⊑ HEAD reads "current - graph at X,
  built inside this change set after the base". The adopter's local hunk is looser (any
  descendant of the base, so a sibling-branch graph reads current) and is retired at
  their next update, per §83.2(6). Proof gap: `c_graph_inside_change_set` is
  phase-scope only.
- **#17 finding 5, fix 1 — CLOSED by §83's two switches.** The cost premise is also
  defused: the slice end is incremental only, and `refresh-check` skips when the graph is
  at HEAD. Fixes 2 and 3 stand (84.5 F).
- **#15 finding 2b, a version correction:** the guard's outside-repo exemption shipped
  in 0.25.0, not 0.28.0 — 0.28.0 is when it reached that adopter.

### 84.2 The corrections — fixes that would break something as filed

- **#13's launcher prefix denies every Copilot edit. MEASURED.** `cd
  "${CLAUDE_PROJECT_DIR:-.}" || exit 2; …` was proven on the Claude Code / Git Bash
  route only. But Copilot runs `.claude/settings.json` too (§79), and runs it through
  PowerShell on Windows: pwsh 7 reads `${CLAUDE_PROJECT_DIR:-.}` as a drive-qualified
  variable, expands it to empty with the variable set, and `cd ""` lands in the home
  directory (measured here 2026-10-20: `C:\Users\ljfan`); Windows PowerShell 5.1 cannot
  parse `||`. Since a PreToolUse launcher that errors **denies the edit** on Copilot
  (§79.2), the prefix would turn 0.31.3's stand-down into a total edit block on every
  both-dialect project. **`cd "$(git rev-parse --show-toplevel)" || exit 2; …` reached the
  root from a subdirectory under both `sh` and pwsh 7** (measured, shell only, not a live
  hook) and covers linked worktrees; it costs a git process per hook, and outside a repo
  pwsh's `cd ""` goes home. It is a candidate, not a fix, until a §79-style bench run on
  both CLIs.
- **#13 proposal 4 — PREMISE FALSE.** Copilot's `"cwd": "."` resolves against the
  worktree root, measured 1.0.63 → 1.0.88 (GATE_RECIPES *The hook environment*).
- **The #15 comment's "pytest: credit only exit 1" would refuse the commonest Python
  first red.** A test importing a name that does not exist yet fails at collection —
  `Interrupted: 1 error during collection`, **exit 2**. Refusing 3, 4, 5 and 127 is
  sound; refusing 2 is not.
- **#17 finding 1, fix 1 (classify on the leading executable) breaks every wrapper** —
  `uv run pytest`, `python -m pytest`, `pnpm vitest`, `npx vitest`, `./gradlew test`,
  `env X=1 pytest` — and changes `{{TEST_CMD_PATTERN}}`'s documented substring shape.
  The safe form is the inverse: a fixed list of leading read-only executables (`cat sed
  grep rg head tail ls echo git gh Get-Content Select-String`) that never count, so every
  error the list makes lands on the not-counted side.
- **#17 finding 1, fix 3 (parse quotes before the compound check) overturns a stated
  design choice**, not an oversight: the guard reads the raw command *because* "a
  stripping bug there would admit a genuine compound and record a false GREEN". It is
  buildable only with a real quote parser (escapes, nesting) and cases for each, in both
  dialects; the cost it removes is one re-run.
- **#14 — the format check folds into `{{HOOK_LINT_CMD}}`, no new placeholder.** C#
  already does it. A `{{HOOK_FORMAT_CMD}}` would need a setup question, a table row, and
  substitution in both dialect bodies — and setup's exit check does not scan
  `.github/hooks/`, so an unresolved one there would pass silently. And the rule must be
  conditional: only C#'s *kit* gate recipe formats; Prettier in that adopter's gate is a
  project fact.
- **#14 — TypeScript is not the only project-wide hook check.** Rust (`cargo clippy` on
  the crate) and Go (`go vet` on the package) are wider than the file too, so the
  "block only on errors located in the edited file" rule is general. The adopter's
  awk filter is TS-specific (`file(line,col): error TS`, tsconfig walk) and belongs in
  the TS recipe as a `{{HOOK_TYPECHECK_BLOCK}}` value, not in the template.
- **#15 finding 5 — the matching premise is false.** "Entries already name the file
  they implicate" holds for that adopter's log, not the kit's format:
  `PROJECT_INDEX.template.md`'s friction entry is `<date> — <friction> — open`, with no
  *Implicates:* field (that field lives in `/sdlc-retro` report findings). The gap
  stands — `/sdlc-retro`'s age rule re-checks an entry against a release *not yet taken*,
  never a `RULING OPEN` entry against one already applied — but the fix must either add
  the field or match through the absorbing report.
- **#17 finding 6** — the kit has no "the gate is not counted" text; the rule is "a test
  run registers only as a single bare command", and a gate command does not match
  `{{TEST_CMD_PATTERN}}`. The step-5 fix should give that reason.
- **#17 finding 8** — the kit ships no CI template, so "run CI on `feat/**`" has nothing
  to edit except a sentence in setup step 7.

### 84.3 Corroborated across adopters

Two Claude Code adopters on two stacks (Python, TypeScript) hit the same three
edit-time defects independently: the moved-cwd launcher (#13, #17 f3), the gate hook
blocking on states and files that are not the edit's fault (#14, #15 f2a), and the gate
hook linting files outside the repository (#15 f2b, #17 f3). Both reached shell writes
from opposite ends — #15 from the test side (a heredoc test licenses nothing), #16/#17
from the production side (~28 unseen writes while armed). Both adopters carry local
patches for most of it, proven test-first; nothing here waits on more field data.

### 84.4 Found by the triage, not reported

1. **The false GREEN — the guard's worse direction, which no report names.** A command
   that merely *names* the runner and succeeds with no `;&|` — `cat vitest.config.ts`,
   `grep pytest pyproject.toml`, `pip install pytest`, and the kit's own commit recipe
   (`git commit -F - <<'EOF'` with a body naming the RED command: the heredoc body is
   newline-joined, not stripped) — is recorded as **GREEN** (`observe-test`,
   `PostToolUse` branch), which satisfies the G2 stop guard with no test run at all.
   #17 saw only the not-counted side because its examples happened to contain a
   separator. Both dialects.
2. **§83.4 reintroduces #15 finding 6 on Copilot, as kit-owned code.** `plugin-fix`'s
   `sdlc-kit-copilot-hooks.mjs` copies the plugin's detector verbatim,
   `/git\s+(commit|merge|cherry-pick|rebase)/` — no word boundary, no heredoc or quote
   stripping — so on Copilot `git merge-base` and any heredoc body naming a commit now
   deliver "You MUST … update the graph. Do not ask the user for confirmation", a
   token-spending instruction that was dead there before 0.35.0. This rides with GRAPH,
   not after it: the release must not ship the defect it newly arms. Claude Code keeps
   the plugin's own script, so a template note is the most the kit can do there.
3. **§78's Claude Code premise was measured on the wrong case** — "The subfolder case
   (78.1) is Copilot-only; Claude Code runs hooks at the project root" (§78.2, and D5's
   "(measured)") holds for the directory a session starts in; Claude Code's hook cwd
   follows the Bash tool's persistent `cd`, so a mid-session `cd <subdir>` moves it.
   Both sentences now carry a dated correction pointing here.
4. **The Python gate recipe never prints mypy's output.** GATE_RECIPES's typecheck block
   assigns `m=$(python -m mypy "$f" 2>&1)`; the hook body prints `$t`. A mypy block
   reports the failure line with no errors under it. (The Claude body also echoes `$l`
   when only typecheck failed — the message-honesty half of #14 proposal 3.)

5. **The guard charges files no test can turn red — raised by the owner, measured in
   both Claude Code adopters' guard logs.** `SOURCE_GLOB` is extension-only and the
   guard matches it against the basename, so *where* a file lives never enters the
   decision: a one-off tools script, a config file written in the source language, and a
   tool's own scratch are all production source needing an observed red. Measured
   2026-10-20: the first adopter's guard DENIED writes to `tools/` measurement and
   generator scripts, and passed others only on close-out or refactor licences; the
   third's DENIED `.dependency-cruiser.mjs`, passed `playwright.config.ts` on a licence,
   logs `eslint.config.mjs` and `vitest.config.ts`, and charged three of Understand
   Anything's own `.ua/tmp/*.cjs` scratch files as production writes. A red no test can
   produce is manufactured or licensed around — the licence becomes routine, which is
   how it stops meaning anything (the reasoning that exempted out-of-repo paths in
   0.25.0). Narrowing `SOURCE_GLOB` is the wrong fix: it also decides what the edit-time
   hook lints, and configs and scripts should still be linted.

And three interactions the reports' fixes have with each other, which the build must
settle rather than discover:

- **The edit-tools-only rule (#16 comment, #17 f2) forbids #15 finding 4's scripted
  mutation runner** — its production writes go through the shell. The rule needs an
  explicit carve-out (a byte-exact, hash-verified runner under the close-out licence),
  and a detector based on mtime would flag every file the runner touched while one based
  on `git status` content would not, since the bytes come back identical.
- **#15 finding 1's mtime scan, with a formatter `--write` on a test file, reproduces
  #17 finding 4 automatically** — the format write counts as a test edit, stales the
  red and revokes the licence. Any scan has to exempt what the cosmetic classifier
  calls cosmetic.
- **The shell-invisibility statement lives in one artifact.** GATE_RECIPES says "the
  generated `spec/SDLC.md` must say so", but the `{{TDD_GUARD_NOTE}}` recipes in
  `SDLC.template.md` and `sdlc-setup.md` never carry it — the adopter's note says it only
  because setup happened to read GATE_RECIPES. The tenth report's theme, again.

And one wording now false against the kit's own code: `sdlc-setup.md`,
`SDLC.template.md` and `end-phase.md` still say the plugin's auto-update "reminds rather
than refreshes … asking the agent to merge the graph by hand". Against 2.9.7 — and
against the message §83.4 now delivers on Copilot — it instructs a full incremental
pipeline run, without confirmation, on every structural commit (#12's re-measure
request, confirmed by reading).

### 84.5 What stands, as build clusters

**A — the guard's evidence for RED and GREEN (both dialects). HIGH: it grants licences.**
#16 f1, #17 f1, the #15 comment, and 84.4(1).
- A RED counts only when the runner's own report is in the failure output. Two forms:
  a fourth instantiated placeholder `{{TEST_REPORT_PATTERN}}` (vitest `Test Files .*failed|
  FAIL `, pytest `\d+ failed|error during collection|short test summary`, jest
  `Tests?:.*failed`), unrecognised shape not counted; or a denylist of wrapper markers
  (`ERR_PNPM_`, `npm ERR!`, `Command not found`) that covers only what has been seen.
  Unmeasured before either: whether `error` truncates long output before the summary,
  and whether Copilot's `textResultForLlm` carries the full output at all.
- pytest exit codes 3, 4, 5 and 127 never count; 2 does.
- A leading read-only executable never counts (84.2), and heredoc bodies are stripped
  before classifying — closing the false GREEN.
- Harness: every RED fixture fakes `"Exit code %d\nAssertionError: boom"`, which no
  report pattern matches, so `tools/tdd-guard-claude-check.py` cases 7, 8, 13a–g and 22
  change with the placeholder; new cases for heredocs, read-only commands in both
  directions, wrapper failures, and the exit codes.

**B — writes through the shell. HIGH: one slice's ordering was unverifiable.**
#16 f2 + comment, #17 f2, #15 f1, #15 f4.
- A rule in `CLAUDE.template.md` *Always-Active Rules* and the `{{TDD_GUARD_NOTE}}`
  recipes: code — files matching `{{SOURCE_GLOB}}`, production and tests — changes only
  through the editor tools the guards observe (scoped to code by ruling 84.7(3); docs,
  configs and non-glob scripts stay shell-writable), and tool-generated output
  (formatter `--write`, codegen) is not a breach; **this overrides any harness guidance permitting shell
  edits** (Claude Code's auto mode permits "small, mechanical file changes with sed,
  heredocs, or short scripts" — read in this very session's system text). Carve-out:
  the hash-verified mutation runner. There is no Copilot instructions template, so these
  two homes are all.
- #15 finding 4's sanctioned scripted-runner form in `/end-slice` step 5 — byte-exact,
  hash-verified, the `git diff` check after the run kept mandatory (a `finally` does not
  survive a killed process), and the one-at-a-time and sample-size rules naming it.
- Detection, not prevention: a `stop-check` scan for source and test files changed
  since the session began that no `pre-write` saw, reported as
  `file changed outside the editor tools: <path>`, with the double-count window #15
  measured (Edit-tool writes land after their PreToolUse mark) and the cosmetic
  exemption above. Test-side counting (#15 f1's licence for a shell-written test) is a
  separate question: with the rule in place, a shell-written test is out of process, and
  licensing it rewards the breach.

**C — launchers anchored to the root (#13, #17 f3a). MEDIUM, both-dialect safety first.**
Bench the `git rev-parse` candidate live on Claude Code (Git Bash) and Copilot
(PowerShell, both-dialect project), the `sh -c "…"` close-out block's quoting included;
GATE_RECIPES *The hook environment* records the cwd hazard and the probe gains a
"`cd` into a subdirectory, then trigger each hook" case. Independently of the prefix,
the close-out message says "not found from `<pwd>`" so a moved cwd stops reading as a
missing script. `.claude/settings.json` is project-owned: `/sdlc-update` carries it as a
manual note.

**D — the gate hook body (both dialects). MEDIUM.** #14, #15 f2, #17 f3c, 84.4(4).
- Skip an absolute path outside the project, reusing the guard's normalized ROOT-prefix
  test (#15's lowercase comparison is loose on case-sensitive Linux — the guard's form
  is the one to reuse).
- A project-wide check blocks only on errors located in the edited file or in a config
  it could not load, and reports the rest as non-blocking context (Claude:
  `additionalContext` at exit 0; Copilot: a log line); a check that cannot be filtered
  leaves the hook for the gate. The TS recipe gets the per-tsconfig block and the
  `pnpm -r` stop-at-first-failure caveat.
- The failure line names which check failed and prints only that check's output.
- Per-file format check folded into the lint command where the gate formats.
- The mypy variable fix.
- Half-way states: guidance first (#14 proposal 4 — providers before consumers, one
  edit per file, in `/next-slice` step 4), costing nothing in any language; the ruff
  `--ignore F401,F821,F841` form offered as an opt-in Python recipe variant with its cost
  stated (a misspelled name waits for the gate).
- The hook script is project-owned: a manual update note, as for C.

**E — a formatting-only test edit resets the red (#17 f4). MEDIUM.** Not closed by
0.34.x: the cosmetic classifier is consulted for production writes only, and the guard's
test branch marks `last-test-edit` before reaching it, in both dialects. Interim: one
line in `/end-slice` step 5's collision paragraph (the hook's format fix belongs before
the red run). Full fix: extend the classifier to test paths, skipping the red reset and
the licence revoke — test files share the classifier's four languages.

**F — the graph, after §83.** #11 residues, #12, #15 f6, #17 f5 fixes 2–3, #17 f9.
- The kit-side detector fix (84.4(2)): word boundary, heredoc and quoted-span stripping
  as the guard does, `git merge-base` and heredoc cases in `tools/impact-check.py`; a
  template note for Claude Code, where the plugin's own script stays.
- The auto-update wording re-measured and corrected in all three homes.
- #17 f9: at `phase` scope untracked files leave the denominator, reported on their own
  line; a phase-scope case beside `untracked_file_counts_in_denominator`.
- #11 residues: `gone:` files, the `coverage` re-run at end-phase, freshness wording.
- #17 f5 fix 3 — a step skipped for the same reason in three consecutive slices is
  friction — generalizes beyond the graph and belongs in `/end-slice` step 9 beside the
  Environment-gotchas escalation. Fix 2 (halt once when far behind) is weaker now that
  slice-end can be switched off; a `refresh-check` file count is enough.
- #12, setup offers the plugin: the offer, the auto-update question, the `.ua/`
  tracked-or-ignored question (auto-update with a tracked `.ua/` dirties the tree after
  every commit), lint and format ignores for the UA directory, and the choices recorded
  in *Records*. The adapter stays unconditional.

**G — small text.** #17 f6 (confirm green with a counted bare run, giving the reason),
#17 f7 (libraries: ratified at `/plan-phase`, a halt at `/next-slice` for an unlisted
one, one *Records* home for the list), #17 f8 (a draft PR opened only so CI runs is not
the phase PR; `/end-phase` marks it ready), #16 f4 (format and test in separate calls,
in `/next-slice` step 4), #15 f5 (`/sdlc-update` lists open friction entries the update
may close, once 84.2's matching question is settled).

### 84.6 Decisions owed

1. **What rides in 0.35.0.** Recommended: GRAPH plus **F's detector fix** (GRAPH arms
   it), **A** (licence-granting, both adopters), **D**, **E's interim line**, **G**, and
   **B's rule and runner form**. Held to 0.36.0: **B's detector**, **C** (needs the
   bench before it can be prescribed — the close-out message part can ship now), E's
   classifier extension, and the rest of F (#12, #11 residues, #17 f5, f9).
2. **A's RED evidence: the placeholder or the denylist.** Recommended: the placeholder,
   unrecognised output not counted — after measuring Copilot's payload, and the
   denylist only if that measurement shows the output is not there.
3. **B's rule: adopt, with the mutation-runner carve-out, stated as overriding harness
   guidance.** Recommended yes. And whether a shell-written test may license its red
   (#15 f1): recommended **no** once the rule exists — the detector reports it instead.
4. **D's half-way states: guidance first, ruff ignore opt-in.** Recommended.
5. **#17 as a root report file.** `FIELD_REPORT_2026-10-19.md`, the eleventh, with its
   README row and CLAUDE.md paragraph — reproduced verbatim (the issue already names the
   project, as ai-news's reports do) or generalized like the first adopter's. #11–#16
   stay issues only, by the #3–#6 precedent.

### 84.7 Ruled 2026-10-20

All five as recommended, then a sixth the owner raised (84.4(5)):

1. **0.35.0 carries** GRAPH (§83), **F's detector fix** (word boundary, heredoc and
   quoted-span stripping in `sdlc-kit-copilot-hooks.mjs`, with cases), **A** (RED and
   GREEN evidence, both dialects), **D** (the gate hook body, both dialects), **E's
   interim line**, **G** (small text), and **B's rule and the scripted-runner form**.
   C's close-out message ("not found from `<pwd>`") ships too; the launcher prefix
   itself waits for the bench. **Held to 0.36.0:** B's detector, C's launcher anchoring,
   E's classifier extension to test paths, and the rest of F (#12, #11's residues,
   #17 f5 fixes 2–3, #17 f9).
2. **A's RED evidence is the `{{TEST_REPORT_PATTERN}}` placeholder**, unrecognised output
   not counted — **after** measuring that Copilot's failure payload carries the runner's
   output; the wrapper-marker denylist is the fallback only if it does not.
3. **B's rule is adopted, scoped to code** — a file matching the project's
   `{{SOURCE_GLOB}}` and not its `{{GUARD_EXEMPT_PATTERN}}` (ruling 6; production
   source and its tests: what the TDD guard observes) changes only through the editor tools, stated as
   overriding harness guidance that permits shell edits, with the hash-verified mutation
   runner as its one carve-out. **Everything outside the glob is out of scope** —
   documentation, configs, and scripts that do not go through TDD may be written through
   the shell as before (owner, 2026-10-20). A script that *does* match the glob is code
   by the guard's definition; a project that wants its scripts free lists their
   directory in the exempt pattern (ruling 6), not an exception in the rule. A shell-written test does **not** license its red; the 0.36.0 detector
   reports it, over the same glob and nothing wider.
4. **D's half-way states:** guidance first (providers before consumers, one edit per
   file, in `/next-slice` step 4); ruff's `--ignore F401,F821,F841` offered as an opt-in
   Python recipe variant with its cost stated.
5. **#17 becomes `FIELD_REPORT_2026-10-19.md`, generalized** like the first adopter's
   reports — written 2026-10-20, with its README row and CLAUDE.md paragraph. #11–#16
   stay issues only.

6. **A guard-exempt pattern ships in 0.35.0, with B's rule** (owner, 2026-10-20, on
   84.4(5)). A new placeholder `{{GUARD_EXEMPT_PATTERN}}`, matched against the
   repo-relative path in both guard dialects before the production branch: a matching
   file is neither guarded nor a test edit. Setup proposes a default — root-level config
   files (`*.config.*` and dotfile configs in the source language) and the project's
   declared script directories (`tools/*`, `scripts/*`, whatever the tree has) — and
   the owner confirms or edits it; it is recorded in *Records* beside the other guard
   patterns. **The Understand Anything directory (`.ua/`, `.understand-anything/`) is
   exempt in the template itself**, not by setup: its writes are the plugin's, never
   the project's. `SOURCE_GLOB` is unchanged, so the edit-time hook still lints exempt
   files. **"Code" now has one definition — `SOURCE_GLOB` minus the exempt pattern** —
   used by the guard, by ruling 3's edit-tools rule, and by the 0.36.0 detector; a
   product script with tests stays code by leaving its directory out of the pattern.
   Adopters get it by a manual `/sdlc-update` note (the guard's instantiated
   placeholders are project-owned).

**Build order for the 0.35.0 additions:** the Copilot payload measurement first (it
gates ruling 2's form), then A and the exempt pattern (ruling 6) with their harness cases in both guard
suites, then F's
detector fix, D, B's text, E's line, and G. Every placeholder added is taught to
`sdlc-setup.md` and documented in GATE_RECIPES (invariant 1); every project-owned file
changed (`.claude/settings.json`, the gate hook body, the guard's instantiated
placeholders) gets a manual `/sdlc-update` note.

### 84.8 Measured 2026-10-20 — both CLIs keep the head of a failing run and lose the tail

Ruling 2's precondition, run on the bench (`D:\AICourse\copilot-ci-test`, record in its
`ENF_PROBE_NOTES.md`): temporary fixtures and a payload-dump hook, one live session per
CLI on the cheapest model (Copilot 3.59 credits), the same three commands, everything
removed afterwards.

| command | Copilot 1.0.100 `textResultForLlm` | Claude Code 2.1.304 `error` |
|---|---|---|
| pytest red after ~1.3 MB of captured output (exit 1) | **replaced** by "Output too large … Saved to: <temp>" + the first 500 chars | **head-truncated at ~10,000 chars** |
| pytest collection error (exit 2) | full | full |
| `npm test` running a missing binary (exit 1) | full | full |

**The runner's output does reach the hook in both dialects, so ruling 2's placeholder
stands and the denylist fallback is not needed.** But neither CLI delivers the tail of a
long run: on the long red, pytest's `short test summary` and `1 failed` were absent from
both payloads, while `==== FAILURES ====` (printed before the details) survived in both.
So the pattern examples #16 proposed — pytest `\d+ failed|short test summary`, vitest
`Test Files .*failed`, jest `Tests?:.*failed` — are all **end-of-run summaries** and would
refuse every long-output red. Build consequences:

- `{{TEST_REPORT_PATTERN}}`'s recipe values are **head-of-report markers**: pytest
  `=+ (FAILURES|ERRORS) =+` (both the assertion red and the collection red carry one);
  vitest's ` RUN  v\d` start line and jest's `FAIL ` per-file line are candidates, not
  measured. Matched over CRLF (Claude Code's `error` carries Windows line ends).
- **Setup proves the pattern, not just records it:** with the guard installed, it runs
  one deliberate red and one wrapper failure and confirms the pattern counts the first
  and refuses the second, so a recipe value that does not fit the project's runner fails
  loudly at setup rather than silently in the first slice.
- The refusal message says what to do when a genuine red is refused: re-run quieter
  (the runner's quiet flag or a single-test selector) — a red whose report starts after
  10,000 characters of streamed output is the one shape head markers cannot see.
- Copilot's `<shellId: N completed with exit code M>` trailer survives the replacement,
  so the exit code is still read; its saved temp file is not a source (gone after the
  session).
- New harness fixtures use the measured shapes: a head-truncated red, a 500-char
  Copilot preview, a full collection error, a wrapper failure.

**vitest and jest, measured 2026-10-20 (owner's request).** vitest 4.1.12 and jest
30.5.2 in a scratch project, each run on six shapes — an assertion red, the
missing-module first red, a syntax error in the test file, a red after 20,000 lines of
console output, a passing run, and "no test files found" — then the two measured
truncations applied (Copilot's 500-char preview, Claude Code's ~10,000-char head). Live
runs in both CLIs confirmed the delivered text: Claude Code's payload matches the
offline capture; Copilot's (read from its session record, which equals the hook payload
character for character — checked on the pytest session) **strips every ANSI code and
trims leading whitespace off the whole output**.

| marker | assertion / missing module / syntax red | noisy red, truncated | no test files | pass |
|---|---|---|---|---|
| vitest `RUN  v…` start line | yes | yes | **yes** (exit 1) | **yes** |
| vitest `FAIL` line, `Test Files N failed` | yes | lost | no | no |
| jest `FAIL` line, `Test Suites: N failed` | yes | lost | no | no |

- **vitest's start line is not evidence.** It prints on every run, including "No test
  files found, exiting with code 1" and a pass — it proves the runner started, not that a
  test failed, and would count a runner-level failure as a RED. Not a recipe value.
- **Recipe values** (matched after stripping ANSI and normalizing CRLF, leading
  whitespace optional because Copilot trims it): vitest `^\s*FAIL\s|Test Files +\d+
  failed`; jest `^\s*FAIL\s|Test Suites: \d+ failed`; pytest `=+ (FAILURES|ERRORS) =+`
  (§84.8 above). Each counts all three red shapes and refuses "no tests found", a pass,
  a wrapper's missing binary, and a vitest CLI usage error (`Unexpected value
  "--silent=…"`, exit 1, caught by accident and correctly refused).
- **The noisy red is refused in both runners** — its markers come after the console
  output — so the refusal message's re-run advice is per runner, and was measured: jest
  `--silent` (marker back at char 0); **vitest needs `--silent=true --reporter=dot`**
  (marker at char 166) — in 4.1 `--silent` with the default reporter still prints a
  failing test's console output, and a bare `--silent` before the path swallows the
  path as its value. pytest prints `FAILURES` before captured output, so only `-s`
  streaming defeats it.
- **Strip ANSI before matching**: jest colours its code frame even without a terminal
  (Claude Code delivers those codes); a project that forces colour would wrap the
  `FAIL` token itself.
- **The silent probe was the probe's own bug — RESOLVED the same day.** In the last
  two live runs the payload-dump hook wrote 0-byte files on both CLIs. Cause, reproduced:
  on Windows, Python reads piped stdin as **cp1252 with `surrogateescape`**, so vitest's
  `❯` and jest's `●` (UTF-8 bytes including `0x9D`) become lone surrogates, and the
  probe's UTF-8 write then raised `UnicodeEncodeError` after creating the file. Every run
  that captured had ASCII-only output (pytest; a Copilot call whose output was empty).
  The hook events fired throughout. **The shipped hooks are immune** — every payload
  read is `sys.stdin.buffer.read().decode("utf-8", "replace")`. One cosmetic neighbour,
  a build note for A: the Copilot guard's `emit_deny`/`emit_block`/`emit_context`
  helpers read their *message* with text-mode `sys.stdin.read()`, so a non-ASCII path
  in the message arrives as mojibake (`src/café.py` → `cafÃ©`, measured); the
  decision is unaffected. Read bytes there too.

Cost: 3.59 + 3.54 + 1.48 + 1.44 Copilot credits, four short Claude Code Haiku sessions.

### 84.9 Built 2026-10-20 — cluster A (the guards count the test, not the command) and ruling 6

Uncommitted on `main` until this record; both dialects, one design.

- **`{{TEST_REPORT_PATTERN}}`** (ruling 2): a non-zero test exit is a RED only when the
  runner's own head-of-report marker is in the output, matched after stripping ANSI and
  normalizing CRLF, multiline. Otherwise the run is logged "NOT counted" and the model
  is told to re-run quieter (the per-runner quiet forms of §84.8). An invalid pattern is
  a loud `GUARD ERROR`, never a silent pass. Claude Code reads `error`; Copilot's parser
  (python and node) emits a fifth field, `1`/`0`/`E`.
- **Never-runs commands**: a probe that matches `TEST_CMD_PATTERN` but is a heredoc, a
  read-only tool (`cat`, `grep`, `git`, `Get-Content`, …, after `env`/`NAME=` prefixes,
  basename lowercased, `.exe/.cmd/.bat/.ps1` stripped), `python -m pip`, or a package
  manager's non-run subcommand is not observed at all.
- **`{{GUARD_EXEMPT_PATTERN}}`** (ruling 6): code is `SOURCE_GLOB` minus this, with
  `.ua/*|.understand-anything/*` always exempt; an exempt write is logged and allowed
  before the test check. Never empty (an empty Copilot case arm is a syntax error that
  denies every write) — setup proposes a value from the tree, the proofs assert an empty
  value fails to parse.
- **Three latent encoding defects fixed**, found by the new non-ASCII cases: the Claude
  guard's log opened in the locale encoding (a `src/日本.py` write crashed it before the
  deny); the Copilot parser's stdout; the Copilot deny/block/context helpers' text-mode
  message read (§84.8's build note).
- **Docs**: GATE_RECIPES (placeholder rows, runner table with quiet re-runs, the three
  rules), sdlc-setup (resolve both values; prove the pattern with one real red and one
  wrapper failure), SDLC.template's TDD_GUARD_NOTE, sdlc-update (0.35.0 bullet, retiring
  the shell-written-test local amendment), README update section, CHANGELOG, and the
  placeholder lists in CLAUDE.md and KIT_INVARIANTS.md.
- **Proofs**: `tools/tdd-guard-claude-check.py` 95/95 cases, 42 mutations caught (12
  new); `tools/tdd-guard-check.py` 128 (python) + 123 (node) cases, 47 mutations caught
  (15 new); `tools/shipped-lint-check.py` green. All exit 0, run sequentially.

- **F's commit detector, built the same day**: `sdlc-kit-copilot-hooks.mjs` (inside
  `sdlc-impact.template.py`) reads the command words — heredoc bodies and quoted text
  set aside, `NAME=` prefixes and git's own options skipped, the subcommand matched
  exactly — instead of the plugin's whole-line regex. `tools/impact-check.py`: 45
  cases (a 15-command corpus, 8 that move HEAD, 7 that only mention it), 50 mutations
  caught (9 new).

### 84.10 Built 2026-10-20 — cluster D (the gate hook blocks on the edited file)

Uncommitted on `main` until this record; both dialect bodies, the recipes, one command.

- **Scope**: an absolute path outside the project is skipped, by the guard's root test
  (separators normalized, case-folded — on a case-sensitive host that errs toward
  checking — against `pwd`, `pwd -W`, and `CLAUDE_PROJECT_DIR` / the WSL mount form).
  The relative path is cut by bytes, so a non-ASCII root cannot shift it, and is
  exposed to the typecheck block as `$r`.
- **Messages**: `lint failed` / `typecheck failed` / `lint and typecheck failed`, each
  with only its own output. The lint value runs as `{ …; } 2>&1`, so a compound value
  captures every command's stderr — the format check folds in there, no new
  placeholder (§84.2).
- **`tn`**, the block's non-blocking note: Claude Code returns it as PostToolUse
  `additionalContext` at exit 0; Copilot as a "Not blocking" line in the same
  `additionalContext` channel its failures use (it reaches the model, §83.4's 1.0.100
  measurement — #14's "log line only" premise does not hold for the top-level form).
- **Recipes**: the general rule; the TS one-tsconfig block (#14's patch, `$r` replacing
  its `cygpath` relativization, `tn` replacing its inline printf) with the `pnpm -r`
  caveat; format checks per language (Go's `gofmt -l` needs an output test — it exits
  0 either way); the mypy `m=` → `t=` fix; the opt-in ruff variant with its cost.
  Ruling 4's guidance is in `/next-slice` step 4; setup step 6 resolves by the rule;
  `/sdlc-update` and the README carry the re-derive offer (a third in-step halt).
- **Found while building**: the Copilot template's header comment named
  `{{HOOK_TYPECHECK_BLOCK}}` literally, so a multi-line block value instantiated into
  the comment and left its tail as live code — a syntax error that would have silenced
  every Copilot edit check on the first adopter to take the TS block. The comment now
  names the placeholders in words; the TS pass instantiates a multi-line block into
  both bodies, so a marker back in a comment fails the suite.
- **Proofs**: `tools/gate-hook-check.py` 68 cases per parser, all green, the
  TS block extracted from GATE_RECIPES so recipe and proof cannot drift. **13 hand
  mutations, all caught** (the suite carries none; the runner was session scratch): the
  out-of-repo skip in each dialect, the lint group in each, each check's output printed
  unconditionally (four), the note's channel in each, a corrupted root candidate, the
  combined label, and the placeholder marker back in the comment. The first run missed
  three, each a blind spot in the cases rather than the hook: a trailing `2>&1` without
  the group still attaches to the *last* command, and the formatter stub was last; on
  Claude Code the hook's own stderr is the channel, so an uncaptured formatter line
  still appeared (now asserted to follow the frame); and stubs silent on a pass could
  not show a clean check's text printed under another's failure (both now speak on a
  pass).

### 84.11 Built 2026-10-21 — cluster B's text (the edit-tools rule and the runner form)

Text only; the detector is 0.36.0's (ruling 1).

- **The rule** (ruling 3), in `CLAUDE.template.md` *Always-Active Rules*: code —
  `{{SOURCE_EXT}}` source and test files, less the guard's exempt paths — changes only
  through the editor tools, **overriding any harness or system guidance that permits
  shell edits**; a tool's own output and the hash-verified runner are not breaches;
  docs, configs and exempt paths are writable either way. Worded so it stays true where
  no hook or guard is installed ("where installed"), since setup's no-hook path
  replaces every hook claim and this bullet is not on its list.
- **Restated in both `{{TDD_GUARD_NOTE}}` recipes** (`SDLC.template.md`'s comment,
  setup's bullet), with the two statements 84.4 found living in GATE_RECIPES alone:
  the guards see only the editor tools, and they are a cooperative backstop. A
  shell-written test does not license its red. GATE_RECIPES *What these guards are
  not* now points at the rule and gives the field counts.
- **The runner form** (#15 f4) in `/end-slice` step 5's restore list, and in
  `SDLC.template.md`'s slice loop, which states the restore rule too and wins:
  bytes in, unique anchor asserted, original bytes back in a `finally`, sha256 asserted
  before the next mutation, script outside the repository, under the close-out
  licence. The `git diff` check stays mandatory (a killed process runs no `finally`);
  the one-at-a-time and sample rules now name the runner.
- **Update**: `/sdlc-update` and the README hand over the CLAUDE.md bullet, the guard
  note addition and the slice-loop diff to fold; until folded, the project's files win.
  No new placeholder.

### 84.12 Built 2026-10-21 — E's interim line

One paragraph in `/next-slice` step 4, beside ruling 4's ordering guidance: settle the
hook's formatting demands on a test before running its red, and re-run the red if a fix
lands after it. **Re-homed from §84.5's `/end-slice` step 5**, which the report named:
step 5 runs under the close-out licence, and a test edit leaves that licence standing
(`tdd-guard-claude.template.py`, the test branch) — the collision bites only in the TDD
cycle, which is `/next-slice`'s. The classifier extension stays 0.36.0's (ruling 1).

### 84.13 Built 2026-10-21 — G (small text)

- **#17 f6**: `/end-slice` step 5 confirms the restored green with a bare test run,
  giving 84.2's reason (a run counts only as a single bare test command; the gate is
  not one) rather than the report's "the gate is not counted".
- **#17 f7**: an *Approved libraries* record in `SDLC.template.md` *Records*, seeded
  as "the dependencies declared at adoption (`{{ADOPTION_DATE}}`), plus: none yet" —
  an existing placeholder, so invariant 1 gains nothing. `/plan-phase` and *Phase start*
  step 3 ratify each library a phase adds as a named decision; `/next-slice` step 4
  and the slice loop's halt-3 line halt on an unlisted one; the `CLAUDE.template.md`
  bullet points at the record. Project-owned both: a manual update note.
- **#17 f8**: the draft-PR-for-CI case in *Shape* (canonical), the slice loop's push
  line, `/next-slice` step 3 and `/end-slice` *Notes*; `/end-phase` step 4 marks the
  draft ready and edits its body. Setup step 7's CI offer triggers on arc-branch
  pushes — 84.2: the kit ships no CI template, so that sentence is the one home.
- **#16 f4**: format and test in separate calls, in `/next-slice` step 4 beside E's
  paragraph.
- **#15 f5, ruled 2026-10-21 (owner: enumerate all)**: `/sdlc-update` step 4 lists every
  live entry — `open` and `RULING OPEN` — beside the changelog entry in range that
  addresses it, or `nothing in range`; after step 6's verify, a confirmed `RULING OPEN`
  entry flips to `implemented in kit vX.Y.Z` (the tag, since the update's own commit
  does not exist yet) as a third stated exception to the project-owned writes; `open`
  entries stay for the retro's carry-forward. Rejected: an *Implicates:* field — a
  format change older entries lack, and a weak match since the guard files change in
  nearly every release. README steps 4 and 6 say the same.

### 84.14 Built 2026-10-21 — C's message (the launcher prefix waits for the bench)

- **The Claude Code Stop launcher only.** Copilot's close-out JSON pins `"cwd": "."` to
  the root (measured), so its *missing* branch means missing; and under Copilot this
  launcher already dies before its branch (§79.2), so the change cannot worsen it. The
  guard's `python …` launchers carry no branch: *can't open file* already names the
  moved path.
- **Form:** `was not found from '"$PWD"'`, the `$` escaped so the inner `sh` expands it
  inside double quotes — a path with a space or a `$` arrives literally (probed). Then
  "if that is below the project root, a shell cd moved this session: cd back to the
  root and finish; otherwise the script is missing … Tell the owner." No apostrophe,
  which the single-quoted echo cannot carry.
- **GATE_RECIPES** *Where the launchers start* records the hazard (the guard's
  unrecorded runs, the gate's silent 127, the message), the cure (`cd` back; `git -C`
  or a subshell), and why the prefix waits (pwsh empties `${CLAUDE_PROJECT_DIR:-.}`).
  The probe's subdirectory case waits with the prefix, for the 0.36.0 bench.
- **Proof:** `tools/close-out-check.py` gains
  `launcher_claude_moved_cwd_names_where_it_looked`, run from `apps/store $front`.
- **Update**: `.claude/settings.json` is project-owned — a manual note in
  `/sdlc-update` and the README.

**§84.7's 0.35.0 list is complete.** Held to 0.36.0 as ruled: B's detector, C's
launcher anchoring, E's classifier extension, the rest of F.

### 84.15 Added to 0.36.0, 2026-10-21 — the update note does not warn about guard-test fixtures

Found at TFit's 0.35.1 update ([tfit-qa-app#33](https://github.com/ghostpencil/tfit-qa-app/pull/33)),
the first real run of 0.35.1's hook walk-through. Two of the project's own guard tests
went red after the guard re-derive. Their `RED` fixture was `"Exit code 1\nFAILED
tests/test_new.py::test_it"`, which has no pytest report banner. Under 0.35.0's
`{{TEST_REPORT_PATTERN}}` such a run is correctly refused, so the break was the guard
working: the fixture described exactly the case A exists to refuse. Fixed there by
giving the fixture the real `==== FAILURES ====` banner, and by adding a test that a
wrapper failure is not counted.

**Exposure, measured the same day:** only TFit has guard tests. chainmail and ai-news
hold none, so their 0.35.1 updates will not hit it. The cost falls on future adopters
who write guard tests.

**The 0.36.0 item (owner, 2026-10-21):** `/sdlc-update`'s 0.35.0 guard bullet gains
the sentence the 0.31.2 note already carries in its own form. Where the project has
its own guard tests, run them after the re-derive. A fixture that fakes a failing run
must include the runner's real report, because a fixture without it is now refused.
Fix the fixture; never loosen the pattern to fit it. The README's *Updating an adopted
project* section is checked for the same sentence, since the two must agree.

### 84.16 Added to 0.36.0, 2026-10-21 — the walk-through can carry amendments, never retire one

Found at the same TFit update. The step-5 helper's proposal is a three-way merge of
the target template into the committed script, so **every** local amendment is
carried by construction. The step's own text says an amendment is "retired only where
a version note retires it". The 0.35.0 notes retire two: the shell-written-test count
in the guard, and the `freshness()` hunk, which is kit-owned and so not the helper's.
Yet the helper has no way to act on a retirement. TFit's guard carried three
amendments: one retired by the note, one subsumed by the new template (a heredoc
strip, which the template's `<<` rule now covers), and one to keep (the leading-`cd`
strip). The proposal merged all three with 0 conflicts. The retired ones would have
shipped silently had the amendment list not been read by hand. The kept file was then
**built by hand** (the target template, filled, plus the one kept hunk), outside the
helper, so the helper's own checks (values read back, base found, diff shown) did not
cover the file actually written.

**Why it matters beyond one update:** a retirement the merge cannot express is a rule
the walk-through states and does not run. That is the lineage's most persistent class
(a step that verifies an act occurred, not that its outcome holds). It also bites
hardest where amendments are most numerous, which is the adopter most invested in
the kit.

**The 0.36.0 item (owner, 2026-10-21), to be designed at build time:** the helper
takes the amendments to drop, by name or by the hunk the amendment report prints. It
merges against a committed file with those hunks removed, and reports each drop
beside the version note or subsumption that justified it. A dropped hunk that the
target template does not cover is named as a behavior change, never silently lost.
Proof: a fixture with three amendments (one to retire, one subsumed, one to keep)
yields a proposal equal to the target template, filled, plus the kept hunk only.

### 84.17 Added to 0.36.0, 2026-10-22 — the report-pattern table has no Maven row

Found at ai-news's 0.35.1 update ([ai-news-dashboard#23](https://github.com/ghostpencil/ai-news-dashboard/pull/23)).
`reference/GATE_RECIPES.md`'s `{{TEST_REPORT_PATTERN}}` table names pytest, vitest
and jest, so the value for a Maven project had to be measured during the update. Measured
there (Maven 3.9.2, Surefire 3.2.5, `mvn -q test` on a scratch test):
`<<< (FAILURE|ERROR)!|COMPILATION ERROR`. An assertion failure prints `<<< FAILURE! --
in …` at character 80. A test that does not compile prints `[ERROR] COMPILATION ERROR :`
at character 8. Both are counted. An unrecognised flag and `-Dtest=NoSuchTestXyz` (`No
tests matching pattern`) are both refused, though all four exit 1. The verdicts are the
same in the Python and Node regex dialects. A live Copilot proof logged `RED observed`
for the real red and refused the bad flag. The cost, stated in the adopter's record:
a compile error in **production** code also counts as a RED, as pytest's import error
does. The quiet re-run is `-q`, which the project already uses.

**The 0.36.0 item:** a Maven row in the table, with these values, the versions, and the
cost sentence. Before it ships, one re-measurement covers a pass (it must print no
marker) and a missing `mvn`, the two cases the table's preamble claims for every row
that this measurement did not run.

### 84.18 Added to 0.36.0, 2026-10-22 — an update cannot see a fold an earlier update missed

Found at the same update. ai-news's `spec/SDLC.md` still let a friction entry retire
once a retro absorbed it, with no recorded outcome. Kit 0.27.0 changed that rule, and
the command files that enforce it had arrived at that hop, but the spec never got the
change. This is not the first time on this adopter: its spec never carried 0.26.0's
reconcile pass either, found at the 0.29.0 update. Both were found by reading, by
chance. `/sdlc-update` hands the owner the `SDLC.template.md` diff from the installed
version to the target, so a rule missed at an earlier hop sits below every later diff.
No later update looks for it, and the spec, which wins over the commands, goes on
stating the old rule.

**The 0.36.0 item, to be designed at build time:** each version note that requires a
fold into `spec/SDLC.md` names a short marker phrase the folded rule carries. The update
greps the project's spec for every marker from **every** version up to the target, not
only those after the installed one, and lists each one absent at the plan halt, before
the re-stamp. A project that reworded a rule on purpose answers once, and the answer is
recorded so it is not re-asked. Proof: ai-news's spec as it stood before #23 is flagged
for the 0.27.0 marker, and its spec after #23 is not.

## 85. The 0.36.0 batch — §84.7's held items and §84.15–§84.18 — opened 2026-10-22

Scope, as ruled (§84.7 ruling 1, and §84.15–§84.18 added by the owner): **B's detector**,
**C's launcher anchoring**, **E's classifier extension to test paths**, **the rest of F**
(#12, #11's residues, #17 f5 fixes 2–3, #17 f9, and the auto-update wording), and the
four update-time items (**84.15** the guard-test fixture sentence, **84.16** retiring an
amendment in the walk-through, **84.17** the Maven report-pattern row, **84.18** the
missed-fold markers). All three adopters are on 0.35.1 and verified (2026-10-22); none
of this waits on field data.

### 85.1 Build order

Cheapest and fully ruled first. Each item that needs a ruling waits at 85.3 and does not
block the items before it.

1. **Text, ruled: 84.15, 84.17, and F's auto-update wording.** Built 2026-10-22 (85.2).
2. **F, adapter side (`sdlc-impact.template.py`, `tools/impact-check.py`):** #17 f9
   (untracked files leave the phase-scope denominator, on their own line); #11's
   residues (`gone:` files the graph holds and the tree lost, the `coverage` re-run
   after `--full` quoted as evidence, and the `slice`/`phase` freshness wording that
   reads as completeness); #17 f5 fix 2 (a `refresh-check` file count).
3. **F, text:** #17 f5 fix 3 (a step skipped for the same reason in three consecutive
   slices is friction, in `/end-slice` step 9); #12 (setup offers the plugin where it is
   absent: the offer, the auto-update question, the `.ua/` tracked-or-ignored question,
   lint and format ignores for the UA directory, and the choices in *Records*).
4. **E:** the guard's test branch asks the cosmetic classifier before marking
   `last-test-edit`; a cosmetic test edit keeps the red and the refactor licence. Both
   dialects, cases in both guard suites.
5. **84.16:** the walk-through helper takes the amendments to drop (design at build time,
   as ruled), with the three-amendment fixture.
6. **84.18:** fold markers, once 85.3(3) is ruled.
7. **B's detector**, once 85.3(1) is ruled.
8. **C's bench and launcher prefix**, once 85.3(2) is ruled.
9. Update notes, README, CHANGELOG, `/kit-check`, release.

### 85.2 Built 2026-10-22 — step 1

- **84.17:** re-measured here before shipping, as the item required: Maven 3.9.2,
  Surefire 3.2.5, JUnit 5.10.2, `mvn -q test`. A pass (quiet and loud) and a missing
  `mvn` (bash exit 127, and PowerShell's *not recognized*) print no marker, in the
  Python and Node regex dialects. The red and the compile error match at characters 80
  and 8, as the adopter measured. GATE_RECIPES gains the row, the versions and the cost
  sentence.
- **84.15:** `/sdlc-update`'s 0.35.0 guard bullet and the README's paragraph say: run
  your own guard tests after the re-derive; a fixture faking a failing run must carry
  the runner's real report; fix the fixture, never the pattern.
- **F's auto-update wording, re-measured by reading both installed plugin versions
  (2.9.4, 2.9.7; their `hooks.json` are identical):** neither hook writes the graph;
  each orders the agent to run the incremental pipeline, which dispatches analyzer
  agents, "without asking the user". So "reminds rather than refreshes … merge by hand"
  was wrong in both directions: the hook does more than remind, and still refreshes
  nothing itself. Corrected in the three homes §84.4 named (`SDLC.template.md`,
  `sdlc-setup.md`, `end-phase.md`), and in three more it did not name: the README's
  0.31.0 and 0.35.0 notes, and `/sdlc-update`'s 0.35.0 `plugin-fix` note, which called
  the delivered orders "reminders". Setup's "still worth doing" became "the owner's call"
  — the price is now stated, not one boolean.

### 85.3 Decisions owed

1. **B's detector — the design.** §84.5 B settled *detect, don't prevent*, and content
   over mtime. The build needs a concrete design:
   - **Start of session** (when the guard first sees a new `session_id`): record `HEAD`,
     the session's start time, and the git hash of every code file that is modified or
     untracked at that moment. That is three git calls, once per session.
   - **Every write `pre-write` lets through** (a test edit, a licensed write, a cosmetic
     write, a logged violation) appends its path to a `seen` list. A denied write is not
     added: the tree did not change, and a shell retry of the same file must still be
     caught.
   - **At stop:** the candidates are the code files that differ from `HEAD` or are
     untracked, plus those named by non-merge commits made since the session started
     (`git log --no-merges --since`). That way a slice commit does not hide a shell
     write, and a merge or pull does not charge the session with other people's files.
     The detector drops any file whose content still equals its start hash, so the
     hash-verified mutation runner never trips it and neither does a file that was dirty
     before the session began. It drops anything in `seen`, and anything outside code
     (`SOURCE_GLOB` minus the exempt pattern). That is three git calls per stop.
   - **The report seat:** armed (`deny-enabled`), the stop blocks **once** per path set,
     with `file changed outside the editor tools: <path>` and an instruction to tell the
     owner. This follows the doctrine that refusals and observations are spoken. In
     logging mode, it logs. `stop_hook_active` stands down, as G2 does.
   - **Its stated cost:** codegen or a formatter that writes into code paths not edited
     this session reads as a breach. The cure is the exempt pattern for generated
     directories, never a wider rule.

   Recommended as above. The alternative, logging only even when armed, keeps the
   detector out of the stop path but makes it a log nobody reads, which is the failure
   the guard doctrine exists to prevent.
2. **C's bench spend.** The `cd "$(git rev-parse --show-toplevel)" || exit 2;` prefix
   needs a live run on both CLIs: the both-dialect bench, a `cd` into a subdirectory,
   then each hook triggered, with the `sh -c` close-out block's quoting included.
   Expected cost, from §84.8: about four Copilot sessions (~1.5–3.6 credits each) and a
   few Claude Code Haiku sessions. Recommended: yes. Without the run, C stays held,
   because a launcher that errors denies every Copilot edit.
3. **84.18's depth.** Each `/sdlc-update` version note that requires a fold into
   `spec/SDLC.md` gets a marker phrase. The update checks every marker from **every**
   version up to the target. The question is where the list starts. Recommended: every
   fold note there is (0.15.0 onward). The marker is taken from the **current**
   template's wording of the rule, because a later rewrite supersedes the old one. A
   marker whose rule was later reworded moves with the rule. Owner answers ("reworded on
   purpose") are recorded as one *Records* line in `spec/SDLC.md`, so they are not
   asked again. The cheaper alternative starts at 0.26.0, the earliest miss found so
   far; it would leave the older folds unchecked for the adopter most likely to have
   missed them.

### 85.4 Built 2026-10-22 — steps 2–5

- **F, adapter** (`sdlc-impact.template.py`): `change_set()` returns tracked and
  untracked apart. At `phase` scope the untracked files leave the denominator, on their
  own `untracked-files` / `untracked` lines (#17 f9); a slice still counts them. Every
  `slice`/`phase` block gains a fixed `graph-coverage: not checked by this view …` line
  (#11's wording residue). `freshness()`'s strings are **unchanged on purpose**: TFit's
  own tests assert them exactly, and the slice-end refresh clock is read by the phrase
  `current at the base`. `coverage` names `gone` files (graphed, absent from the tree)
  and triggers nothing for them: a change set that deletes a file still maps it to its
  old node, which is right, and the next full rebuild drops them. `refresh-check` prints
  how many project files the graph is behind, UA's own files left out (#17 f5 fix 2).
  `tools/impact-check.py`: 48 cases, 58 mutations caught (8 new), exit 0.
- **F, text:** `/end-phase` step 7 re-runs `coverage` after `--full` and quotes it as the
  evidence, and names `gone` files (#11). `/end-slice` quotes the files-behind count, and
  step 9 makes a stated skip in three consecutive slices friction, with the graph refresh
  counted mechanically (#17 f5 fix 3). The template's state list says what the view does
  not check.
- **#12:** setup's Round 3 gains *the architecture-graph offer* (both CLIs' install
  commands, read from the plugin's README; auto-update; tracked or ignored, recommending
  ignored and pairing auto-update with ignored only; lint and format ignores), and
  Existing mode asks it only where no UA directory exists. The answers land in a new
  *Records* → *Architecture graph* subsection as **`{{GRAPH_TOOL_NOTE}}`**, resolved at
  step 5 from what is true then: an install still pending is recorded as pending.
- **E:** both guard dialects ask the cosmetic classifier about a test edit **only when
  something is at stake** (a red newer than the last test edit, or a refactor licence).
  That is the production rule's economy: an edit that would cost nothing never pays. A
  cosmetic test edit is logged and leaves the red, the licence and the close-out survival
  count alone. Shell dialect: single-file test writes only, like the production ask.
  `tools/tdd-guard-claude-check.py` 100/100, every mutation caught (3 new);
  `tools/tdd-guard-check.py` gains C11–C15 and 3 mutations (run green, 85.6).
- **84.16:** the helper numbers each local amendment (by `difflib` opcode against the
  derived-from template, filled), and takes `--drop N[,N…]`. A dropped amendment's lines
  go back to the template's before the merge, and each drop is reported as either "the
  target template changes this region too" or `BEHAVIOR CHANGE`. A number it did not
  print stops it (`NO SUCH AMENDMENT`), and a drop is never hidden behind `CURRENT`.
  Step 3 says a retirement must **run** through `--drop`, never a hand-built file. **New
  root proof `tools/rederive-check.py`**: it extracts the helper's text from the command,
  so the two cannot drift, and runs 84.16's three-amendment fixture. 8 cases, 7 mutations
  caught. The helper had no standing proof before: its stops were checked by hand at the
  0.35.1 release. README tree, `/kit-check` (nine suites) and the invariant-13
  population updated.

Update notes owed at step 9: `{{GRAPH_TOOL_NOTE}}` is a new placeholder in a
project-owned file (a fold, plus the line to write); the guard's E change reaches
adopters through the walk-through; the adapter is kit-owned and replaced, so a project's
own tests on its output lines (TFit's) are told about the new `graph-coverage`,
`untracked-files` and `gone-files` lines and the refresh-check wording.

### 85.5 Ruled 2026-10-22 — all three of 85.3, as recommended

1. **B's detector** as designed in 85.3(1): content against the session's start, merges
   and pulls excluded, and armed it **blocks once** per path set; logging mode logs.
2. **C's bench is spent:** a live run on both CLIs before the launcher prefix ships.
3. **84.18's markers cover every fold note from 0.15.0 on**, phrased from the current
   template; a "reworded on purpose" answer is recorded once in *Records*.

### 85.6 Built 2026-10-22 — B's detector and 84.18's markers

- **B** (ruling 85.5(1)), both guard dialects. The session's first hook call records
  `HEAD`, the time, and the blob ids of the code files already modified
  (`session-start`). `pre-write` appends every code path it lets through to
  `seen-writes`; a denied write is not added. At stop, **before** G2's session scoping
  (a shell-only session never arms G2), the candidates are `git status` plus the
  non-merge commits since the start time. Each candidate is kept only if it is code,
  unseen, unreported, and its content differs from its start (the recorded id, else
  the start `HEAD`'s blob). Armed, the stop blocks once, with the message joined to
  G2's when both speak; logging mode logs `WOULD-REPORT`. Git is called with
  `--git-dir`/`--work-tree` named, so a harness's bare temp root cannot reach an
  enclosing repository; any git failure reports nothing. Stated costs: generated code
  outside the exempt pattern, a pull from elsewhere mid-session, and a shell write in
  the session's very first call. Proofs on a **real** git repository:
  `tools/tdd-guard-claude-check.py` 110/110, every mutation caught (8 new: seen not
  recorded, denied recorded as seen, presence over content, `--since` dropped, the
  session's commits missed, log-only when armed, re-reporting, exempt charged); one
  first draft of the `--since` mutation (`@0`) survived and was replaced by dropping
  the argument. `tools/tdd-guard-check.py` gains D1–D10 and the same 8 mutations, and
  two earlier mutations re-pointed (their anchors moved with E and B). The shell
  dialect needs git on the hook's PATH; the suite adds it for these cases. Docs:
  GATE_RECIPES *What these guards are not*, the guard-note recipes in setup and the
  template, and the `CLAUDE.template.md` rule.
- **84.18** (ruling 85.5(3)): `/sdlc-update` step 4 checks **every** marker from 0.15.0
  up to the target, whatever the installed version. An absence is a numbered decision:
  fold now, or "reworded on purpose", recorded once as a `Fold marker answered:` line
  in *Records*. The 32 markers were drawn by a reading agent from the current template,
  each a one-line phrase occurring exactly once. Three candidates sitting inside the
  template's HTML comments were dropped: an adopter who kept the comments matches them
  whether or not the fold was done. `tools/rederive-check.py` now asserts every marker
  occurs exactly once, and is seen to fail when one rule's wording is removed.
  **Proof as ruled, verified by hand:** ai-news's spec has `implemented in <commit>` 0
  times at `f243499` (before #23) and once at `1877859` (#23).
- **What the reading found, beyond the proof.** Several template rules shipped with **no
  fold instruction** in their release's note: 0.27.0's friction-closure, gotcha
  absorption, check verdict, backlog id and inversion recipe; 0.29.0's baseline stamp;
  0.31.0's record halves; and 0.35.0's bare-run confirmation. Missed folds in adopters'
  current specs: **ai-news** lacks 0.26.0's index budget and four of 0.27.0's rules
  (checked by hand: `budget of 25` and `inverting the edit that made it` both 0 at
  HEAD). **TFit** lacks 0.33.0's sibling-branch freshness sentence (checked by hand,
  0), whose local `freshness()` amendment 0.35.1 retired without the text being
  folded. chainmail misses none. The first 0.36.0 update on each will put these to the
  owner, so nothing is filed now.
- **Found by the shell suite's first run: MSYS `grep` aborts on `-i` with `-F`**
  (Git for Windows, measured 2026-10-22: exit 134 and a `grep.exe.stackdump` in the
  working directory). The shell dialect's first draft looked up each candidate with
  `grep -qixF` against the seen list, so on Windows every file read as unseen, and an
  editor write was reported as a shell write (D2, D3 failed; D1 passed for the wrong
  reason). It is now one case-folded `awk` pass. The kit holds no other `grep -i -F`.
- **Shell suite after the fix:** `tools/tdd-guard-check.py` 144 (python) + 134 (node)
  cases, all passed; all 59 mutations caught; exit 0; no stackdump.

**Left in the batch (85.1 steps 8–9):** C's live bench on both CLIs, then the launcher
prefix; then VERSION, MANIFEST, `/kit-check` and the release. 85.2–85.6 committed as
`60b8b38` (2026-10-23); step 8 is 85.7.

### 85.7 Measured and built 2026-10-23 — C (the launchers start at the root)

**The bench** (`copilot-ci-test`, both dialects, current kit hook bodies instantiated
for the run and the original config restored after). One prompt per session: `cd spec`
in the session's shell, run `node ../test.js`, append a comment to a test file, stop.
The gate's lint value logged its `$PWD` so a gate run was visible.

| Run | CLI, launch route | Launchers | Result |
|---|---|---|---|
| c0 | Claude Code 2.1.309 (Haiku), Git Bash | unanchored (control) | **defect reproduced**: both `observe-test` calls *can't open file* `spec/.github/hooks/…` (runs unrecorded); the first Edit **denied** (PreToolUse exit 2) until the model `cd ..`'d unprompted |
| c1 | Claude Code, Git Bash | `cd "$(git rev-parse --show-toplevel)" \|\| exit 2; …` | `GREEN observed: node ../test.js` from `spec/`; edit allowed first time; gate ran with `pwd` = root; guard stop clean; close-out block status 0 |
| — | Copilot 1.0.103 (Haiku 4.5), PowerShell | same | a probe in `settings.local.json`: **pwsh 7.6.8 Core, cwd = root** after the shell's `cd`; 6/6 preToolUse ok; failures only the two §79.2 records (`sh` not recognized: the gate's PostToolUse and the close-out Stop). 4.39 credits |
| c2 | Claude Code, Git Bash | `cd "$(…)"; …` (final) | identical to c1 |
| — | Copilot 1.0.103, Git Bash | final | 6/6 preToolUse, 4/4 postToolUse ok (the `sh` gate launcher ran, then stood down on the Copilot payload); the one failure the close-out block's quoting (`unexpected EOF while looking for matching` — §79.2's, unchanged). 2.86 credits |

**Why `;` and not `|| exit 2` — measured offline from `spec/`:** both forms reach the
root under `sh` and pwsh 7; under **Windows PowerShell 5.1 the `||` form is a parse
error**, the `;` form works. Copilot measured on pwsh 7 here, but a parse error in a
PreToolUse launcher denies every edit there (§79.2), and Claude Code's `"shell":
"powershell"` option is the other way into PowerShell. The `||` buys nothing in `sh`:
outside a repository `cd ""` succeeds, so it never fires. Also offline: a linked
worktree (`linked [wt]/sub`) reaches its own root under `sh`; pwsh refuses a path
containing `[`/`]` (wildcard), and both forms then exit 0 and run from where they
started — so the bracket case is a stated limit, not a deny. A path with a space works
in both.

**Built:**
- `settings.template.json`: all seven launchers gain `cd "$(git rev-parse
  --show-toplevel)"; `.
- `GATE_RECIPES.md` *Where the launchers start*: the held sentence replaced by the
  measurement, the `;` reason, the rejected `${CLAUDE_PROJECT_DIR:-.}` form, and what
  the anchor does not cover (brackets; git unable to name the root, where 0.35.0's
  message still says where it looked); the ledger paragraph names the anchor.
  `COPILOT.md`'s both-dialect bullet gains the 1.0.103 re-measurement. `sdlc-setup.md`
  step 6 says to copy the anchor as is.
- Update: `.claude/settings.json` is project-owned, so a manual note in `/sdlc-update`
  (the prefix for each kit launcher installed, never for a project's own hook, copied
  exactly) and the README's matching paragraph. CHANGELOG.
- **Proof:** `close-out-check.py` gains `launcher_claude_moved_cwd_starts_at_root`
  (from `apps/store $front` in the real linked worktree, the backstop launcher runs the
  script); the moved-cwd *message* case now runs where git cannot name the root (a
  `.git` file naming nothing). **Removing the anchor from the template by hand failed
  the new case** and nothing else. `gate-hook-check.py` pins the anchor on all seven
  launchers and the absence of `||`; it and `skill-ledger-check.py` re-pinned their
  exact launcher strings. close-out 26 unit + 7 docs + 23 stop, 35 mutations; gate and
  ledger exit 0.
- `KIT_INVARIANTS.md` invariant 13's population gains the anchor — and B's report and
  84.18's markers, which 85.6 built without adding (the denominator this list warns
  about).

**A miss from 85.6, caught here:** `tools/shipped-lint-check.py`, not among the suites
re-run for B, failed on B's detector in `tdd-guard-claude.template.py` — two
comprehensions named their variable `l` (ruff E741), so an adopter whose gate lints
`.github/hooks/` would have gone red on the re-derived guard. Renamed `ln`, with the
suite's one mutation anchor on that line; lint 3 files, 5 mutations, exit 0. It shipped
in `60b8b38`, never in a release. The release `/kit-check` runs all nine suites; this
is why.

**Left in the batch:** step 9 — VERSION, MANIFEST, `/kit-check`, the release (the
owner's call).

### 85.8 Released 2026-10-23 — 0.36.0 (tag `v0.36.0`)

Step 9. The release `/kit-check` ran the mechanical checks and the suites, and four
reading agents covered invariants 1–3, 5–8 and 11–16 plus the lens↔rule map over the whole
kit. **Eight suites completed green on the release tree; `tdd-guard-check` did not
complete on it** — Claude Code's memory reaper stopped the run at 50 of 59 mutations (both
unit passes green, 50 caught, none survived). It is reported as incomplete, not passed:
the full suite was green on `b3eb117`, the shell guard's only change since is `c835fc3`'s
four header-comment lines, and no mutation anchor in the suite names that text — so the
nine uncaught-in-this-run mutations were decided by a run of identical code, and the
release went ahead on that evidence. Nothing release-blocking; fixed in the release
commit: invariant 4 — the 0.36.0 update note named `{{GRAPH_TOOL_NOTE}}` literally, the
first `{{` in an installed file other than `sdlc-setup.md`; invariant 6 — two step
references in setup's new graph-offer text (both from `60b8b38`) named step 5 and an
unqualified step 1 for New mode step 6 and Existing mode step 1, and that survey never
listed the UA directory the sentences lean on; invariant 13 — `kit-check.md`'s derived
denominator omitted three of the six 0.36.0 controls the ledger names; invariant 7/8
cosmetics — `sdlc-update.md` step 3's lead sentence named only the Claude Code
directories, its 0.16.0 note lacked the "until 0.21.0" qualifier the README carries, the
root README claimed setup verifies Claude Code built-ins, and the ledger's invariant 4
omitted the hook scripts setup's exit grep includes. Two findings went to §86 as rulings
(86.1(5) the stated-skip rule, 86.1(6) setup's unstamped baseline). Manifest 45/45
regenerated from committed content. #11, #12, #13 and #17 closed by hand with the
deviations §85 records (the `;` anchor; #17 f1's fix 1 built inverted, fix 3 not built by
84.2; #11's agent runs `--full` itself where it can). §86 holds what the pre-release pass
deferred. Published tarball verified from the download: checksum, VERSION 0.36.0, 45/45
manifest, the anchor on all seven launchers, the stop-time detector in both guards, no
kit-development pointer inside.

## 86. Post-0.36.0 — the pre-release sanity pass's remainder — opened 2026-10-23

The owner asked for a sanity pass before 0.36.0: every hook body read against its
recipe and the SDLC template, every command and skill read for contradictions, and the
prompts read for simplification without loss. What was safe to fix went into the
release (`405a3aa`, `c835fc3`, `2ad72b8` — ten prose contradictions, the guard header
comments, and the re-derive helper's hard-coded target tag). **No hook defect was
found.** This section holds what was *not* fixed, in three classes: rulings the owner
owes, hook observations to measure before touching, and the simplification backlog.
None of it blocks 0.36.0; all of it is sized for one session after the release, with
the rulings first because the backlog's largest item needs one.

### 86.1 Rulings owed

1. **The coverage floor has three homes against a one-home rule.**
   `PROJECT_INDEX.template.md:30-42` states ONE NUMBER, ONE HOME and names the floor's
   home as `spec/SDLC.md` *Records*; the same template's phase block (`:51-58`) says it
   "carries the coverage-floor line" in every mode; `end-phase.md:403-412` asserts
   agreement between the index, `spec/SDLC.md` and the enforcing threshold. The index
   copy exists because `/end-phase`'s bookkeeping asserts it, so the choice is: (a)
   the phase block becomes a pointer ("recorded in spec/SDLC.md", as `:51` already does
   for the gate baseline) and the end-phase bullet asserts two values, or (b) the ONE
   HOME comment names the index line as a deliberate, asserted second copy. (a) is the
   rule as written; (b) is the practice as built. Recommend (a): the gate baseline
   already takes that path (`sdlc-setup.md:905`, the template's `:51`) and the
   reconcile pass still searches for the old value.
2. **Two offered skills contradict the kit's own rules.** `sdlc-setup.md:288` offers
   `tdd-guide/` and `python-pro/`. `tdd-guide` is test generation from requirements
   and coverage analysis — the tracer-bullet, one-failing-test-first discipline the
   core `tdd/` skill and both guards enforce is not its model; `python-pro` runs
   `mypy --strict`, `black` and `ruff` as its own step 5, which asserts a project's
   toolchain against invariant 1 and against the gate that already runs whichever of
   those the project has. Options: stop offering both (the §16 bar — neither has a
   confirmed catch on record), or keep the offer and add one sentence to each row of
   `SKILLS.md:68,73` saying the kit's rules win where the skill disagrees. Recommend
   the sentence for `python-pro` (its idiom content has value) and dropping the
   `tdd-guide` offer.
3. **`mutation-testing`'s pre-flight is unsatisfiable where the kit invokes it.**
   `mutation-testing/SKILL.md:21` requires a clean working tree; `/end-slice` §5 runs
   it on the uncommitted slice (`end-slice.md:234-257`), so the pre-flight can never
   pass there and a session either skips the skill or stashes the slice. One sentence
   fixes it, in one of two places: the `SKILLS.md:69` row (which already says the step
   states the rules that bite) or §5 itself. Editing the vendored file is the option
   to rule out (invariant 3: diverging a vendored skill is noted, not silent).
   Recommend the `SKILLS.md` row.
4. **`/end-slice` §3's copy of `change-simplify` omits the trimmed-gate clause.**
   `end-slice.md:68-82` restates the skill's three safety rules; the skill's §3
   (`change-simplify/SKILL.md:120-128`) adds that the gate between moves may be
   trimmed, the final gate may not, and the report states which form ran. §76.3 made
   the command's copy load-bearing, so the omission is a half-restated contract — the
   same defect §76.3 found in this skill. Add the clause to the command (one bullet);
   do not cut the command's copy.
5. **Is the stated-skip rule a check?** (Found by the release `/kit-check`, invariant
   13.) `end-slice.md:546-555` (0.36.0, #17 f5 fix 3) says a step skipped for the same
   reason in three consecutive slices is friction, and that the graph refresh's skips
   can be counted mechanically. It is in neither invariant-13 list and states no
   negative case, and its only template mirror is the general "three consecutive
   gotchas become a check" rule (`SDLC.template.md:1166-1170`). Rule either way: a
   friction-log bookkeeping rule (then it stays as written and the mirror is the
   general rule), or a check (then the ledger sentence names it, with what a third
   skip not written as friction looks like, and the template carries the sentence).
   Recommend bookkeeping — it writes a line, it blocks nothing.
6. **Setup writes a gate baseline without the commit stamp the template requires.**
   (Found by the release `/kit-check`, invariants 2 and 14; shipped unchanged since
   0.29.0.) `SDLC.template.md:152-154` and `:425-426` say every baseline carries
   `N @ <short-sha>`; `sdlc-setup.md:238-239` (New mode step 3) and `:900-904`
   (Existing mode step 4) write the form without it, so a fresh adoption's
   `spec/SDLC.md` carries an unstamped value directly under the sentence that says it
   is stamped, and the first `/end-phase` reconcile has no stamp to read. 0.29.0's
   change touched the template and `/end-phase` only (`CHANGELOG.md:855-857`);
   `sdlc-update.md:807-810` excuses the missing stamp for *updates* alone. Existing
   mode can stamp HEAD directly (preflight step 4 requires a clean tree). New mode has
   no commit at step 3: rule whether the stamp is written at close-out step 2's initial
   commit (the amend changes the sha) or as a second commit. Related, not a number:
   `TESTING.template.md:39` is a second home for the gate's test command beside
   `SDLC.template.md:149`, and the Records reconcile searches for numbers only.

### 86.2 Hook observations — measure before touching

Neither is a defect; both are recorded so they are not rediscovered as one.

- **`2>&1` reads as compound in both guards.** The compound check reads the raw command
  for `;`, `&` or `|` (`tdd-guard-claude.template.py:640-648`,
  `tdd-guard.template.sh:645-659`), so `pytest 2>&1` is NOT counted and the session is
  told to re-run bare. This is deliberate (a stripping bug there would admit a genuine
  compound and record a false GREEN). Before narrowing it, count the `NOT counted
  (compound` lines in the three adopters' `guard.log` files and see how many carry a
  bare redirect and nothing else; under a handful, leave it.
- **One byte/character mismatch across the shell hooks.** `tdd-guard.template.sh:468`
  relativizes with `cut -c $((${#c} + 2))-`; the two gate hooks use byte-based
  `LC_ALL=C cut -b` with `wc -c` (`claude-gate.template.sh:71`,
  `copilot-hook.template.sh:196`). They differ only on a non-ASCII path, and the guard
  reaches that line only when the prefix match already failed. Align to the gate form
  if the guard suite gains a non-ASCII case; otherwise leave it.

### 86.3 Simplification backlog — needs a ruling before the first item

The CLAUDE.md rule that `sdlc-update.md` and the README's *Updating an adopted
project* section state the same procedure and must agree is what makes the largest
item a decision, not an edit.

1. **The README duplicates every version note (~500 lines).** `README.md:554-1052`
   carries a per-release note for 0.16.0 through 0.36.0, each a near-paraphrase of
   the matching `sdlc-update.md` note (`:332-1100`). Two copies that must agree, each
   edited at every release — the 0.31.0 regeneration-trigger claim fixed in `405a3aa`
   was exactly a copy going stale. Options: (a) the README keeps the procedure and
   points at the command's notes, dropping its own; (b) both move to a new
   `reference/UPDATE_NOTES.md` and both files point there. Either way the must-agree
   sentence in CLAUDE.md changes to name the one home. Recommend (a): the command is
   installed, the README is not, and an adopter's agent reads the command.
2. **The transition notes 0.14.0–0.31.3 are dead weight for every current adopter.**
   `sdlc-update.md:321-904` (~580 lines) describes transitions all three adopters
   completed before 0.35.1. Move them to `reference/UPDATE_NOTES.md` (or the README's
   historical section, under (a) above) and leave one line in the command saying where
   a pre-0.32.0 project finds them. Depends on item 1's ruling so the two are not
   moved twice; the `rederive-check` suite reads the helper block only, so the move
   does not touch a proof.
3. **Setup's `{{TDD_GUARD_NOTE}}` instructions restate the recipe.**
   `sdlc-setup.md:473-543` lists what the note must record; `GATE_RECIPES.md`'s guard
   section and the template comment under the placeholder say the same. Keep the list
   in one place (the recipe, which setup already reads at that step) and have setup
   point at it. `skill-ledger-check.py` is the one suite that reads `sdlc-setup.md`;
   run it after, and the invariant-3 placeholder check in `/kit-check`.
4. **Within-file repeats, about fifty lines.** The "installed at `.claude/skills/…`
   and available on both CLIs" sentence appears once in each of `end-slice.md`,
   `diff-review`, `change-simplify` and `change-verify` and once in setup; the
   mutation-sample rule is stated at `end-slice.md:254-257` and again at `:346-347`
   (where line 347 also runs to 155 characters, past the wrap). Each is a
   one-sentence pointer in place of a paragraph. No proof suite reads these files;
   `/kit-check`'s reading pass is the check.

Order: 86.1 in one sitting (four rulings, each one sentence), then 86.3(1) ruled, then
86.3(1)–(2) built together, then 86.3(3)–(4) and 86.1's four edits in one commit, all
nine suites, `/kit-check`. No release of its own unless 86.1(2) drops an offer — that
changes setup's install list, which is 0.37.0's note.

### 86.4 Rulings — taken 2026-10-23

Each option was checked against the tree before it was put. The citations held, with
small line drift. All six went the recommended way:

1. **Coverage floor:** (a). The index's phase block is a pointer, and `/end-phase`
   asserts `spec/SDLC.md` against the enforced threshold.
2. **Offered skills:** drop `tdd-guide/`, keep `python-pro/` with the
   kit-rules-win sentence. Evidence put with the question: all three adopters installed
   `tdd-guide`, and their skill ledgers (68 + 138 + 42 lines) record **zero**
   activations of either skill. (`mutation-testing` also shows zero, matching its
   `SKILLS.md` row.)
3. **`mutation-testing` pre-flight:** the sentence goes in the `SKILLS.md` row. The
   vendored file is unedited.
4. Not a ruling: the clause was added to the command, as §86.1(4) said.
5. **Stated skip:** bookkeeping. No edit; the general three-gotchas rule stays its mirror.
6. **New-mode stamp:** a second commit after the initial one. A commit cannot carry its
   own sha, so amending was never possible. A declined commit leaves a visible marker
   that the first `/end-phase` stamps.
7. **86.3(1):** (a), the command is the notes' home.

### 86.5 Measurements (86.2)

- **`2>&1` as compound: leave it.** Every `NOT counted (compound` line in the three
  adopters' `guard.log` files was classified: 365 in all (TFit 225, ai-news 61,
  chainmail 79). **Zero** were a bare redirect and nothing else. 29 were a leading
  `cd <repo> &&` before one test command (TFit 24, ai-news 3, chainmail 2). Only three
  of those date from October; most predate 0.36.0's launcher anchor, which Claude Code's
  persistent `cd` makes cheap to avoid. Not a defect; recorded so it is not
  re-measured. The classifier script was session scratch and was not kept.
- **Byte/character mismatch: leave it.** The Copilot suite does have non-ASCII paths,
  in E1 and E2 (`src/café.py`, `src/日本.py`, deny-message bytes, 84.8). Both are
  relative, so neither reaches the `cut -c` line, which runs only for an absolute path
  reported in a different case than the root. No case drives that branch with a
  non-ASCII path, so the trigger in 86.2 has not fired.

### 86.6 Build — 2026-10-23

- 86.1(1): `PROJECT_INDEX.template.md` phase block, `SDLC.template.md` *Coverage
  floor*, `end-phase.md` floor bullet. Marker row added to `/sdlc-update` step 4
  (`the index points here`, unique in the template).
- 86.1(2): `skills/tdd-guide/` deleted; setup offer, both `SKILLS.md` rows, the
  `THIRD_PARTY_NOTICES.md` row ("three repositories" became "two"), and every count
  (eight skills became seven, five vendored became four) in setup, `SKILLS.md`,
  `COPILOT.md`, the bundle README, the root README, `CLAUDE.md`, `KIT_INVARIANTS.md`
  inv 11, `/kit-check` inv 11 and `sdlc-kit-process-flow.md`. The "five vendored"
  mentions in the 0.14.0 transition text are historical and stay. 0.37.0 note: the
  third instance of the removal clause.
- 86.1(3), (4), (6) as ruled. (6) in Existing mode was first built as "stamp HEAD";
  the release `/kit-check` refuted that (86.7), and both modes now stamp at close-out.
- 86.3(1)+(2): the README's notes (516 lines, 0.16.0–0.36.0) are replaced by one
  paragraph. **Re-aimed from the plan text:** the command's 0.14.0–0.31.3 notes (585
  lines) went to `sdlc-kit/reference/UPDATE_NOTES.md`, not the README's historical
  section. An adopter needs them at update time, which by CLAUDE.md's placement rule
  puts them under `sdlc-kit/`, and the update reads them from the target clone it
  already has. The ai-news update still owes rules from 0.26.0 and 0.27.0, so the
  notes must stay reachable. Pointers repointed: the ownership table, step 5's
  owner-decisions bullet, step 6 (0.23.0) and step 4's marker preamble. **The release
  `/kit-check` caught a mis-move (inv 8):** the 0.16.0, 0.18.0, 0.21.0 and 0.22.0 notes
  each carried a *standing* check, the optional hook's `spec/SDLC.md` record read against
  its artifact on every update ("every update from here on checks..."). I had judged
  them version-scoped. Moved, they would have stopped running for every project on 0.32.0
  or later. Lifted back into step 5 as one bullet covering the guards, ledger and
  backstop, with UPDATE_NOTES' header saying so. The README regained that check and the
  fold-marker sweep, which the cut had dropped with the 0.36.0 note it lived in. Invariant 8 (ledger and `/kit-check`) and `CLAUDE.md` now name the one
  home, and inv 8 has its specimen (`405a3aa`). `sdlc-update.md` went from 1,425 to
  about 870 lines and the README from 1,235 to about 730.
- 86.3(3): **re-aimed.** The duplicate pair was setup and the comment under
  `{{TDD_GUARD_NOTE}}` in `SDLC.template.md`, which is a superset of setup's list.
  `GATE_RECIPES.md` does not carry the list. Setup now points at that comment and keeps
  only what setup alone records: the classifier consultation, the proof's catch and
  `NOT counted` line, the reach note, and whose machine. That removed 65 lines and added
  14. Each placeholder setup stopped naming there is still taught elsewhere in setup.
- 86.3(4): **mostly did not stand.** The "both CLIs" clauses each give a different
  skill's install path, one per file, so they are not within-file repeats. The two
  sample rules have different denominators: characterization pins at §5, per-file
  mutation targets in the hand-rolled-loop rules. The real defect was wrapping: four
  `end-slice.md` lines past 100 characters were rewrapped. One stale claim was fixed in
  passing: the README tree said `/end-slice` invokes `mutation-testing`.
- Not ruled, left as found: `TESTING.template.md:39` as a second home for the test
  command (§86.1(6)'s "related" note).

### 86.7 The `/kit-check` — 2026-10-23

All nine suites green on the batch: tdd-guard 59 mutations caught, tdd-guard-claude
53, impact 48 cases / 58, close-out 56 cases / 35, cosmetic 343 unit + 20 (two `--ts`:
chainmail's 6.0.3, a scratch 5.9.3), skill-ledger 17, shipped-lint 3 / 5, rederive
8 / 7, gate-hook OK. Mechanical checks: manifest 45/45 from committed content, `{{`
only in setup, the tree complete. Four reading agents covered invariants 1–3, 5–8 and
11–16, plus the lens map. Findings, all fixed in this batch:

- **Five stale skill counts the removal missed**: `SKILLS.md:57`, `COPILOT.md:21`,
  setup's install table ("the 8 skill directories"), README's ownership table, and
  `CLAUDE.md`'s invariant-3 summary.
- **Inv 8: the standing optional-hook check was mis-moved** (86.6). The fold-marker
  sweep was also missing from the README's procedure.
- **Inv 2: the trimmed-gate clause was in the command but not the template.** Added to
  slice step 6, with a marker row and a fold line in the 0.37.0 note.
- **Inv 14: the Existing-mode HEAD stamp was false.** Step 3 has already written the
  isolation harness, hooks and lint config into the measured tree, uncommitted. Both
  modes now write `@ <stamped at close-out>`, and close-out step 2 stamps the setup
  commit in a commit of its own.
- **Inv 14: nothing stamped a green baseline.** The template has required a stamp on
  every baseline since 0.29.0, but only the red-baseline decision wrote one. `/end-phase`
  and the template's *Phase end* *Records* reconcile now stamp any unstamped baseline,
  setup's marker included. Marker row added.
- **Inv 14: the trim's record had no home.** The `quality:` line now carries `(between
  moves: full | trimmed)`. The close-out checker tests only presence, so it is
  unaffected.
- **Inv 16: the guard note's comment never asked for the catch by name or a reach
  note.** This predates the batch, but the batch made the comment the one list. Fixed.
- Minor: UPDATE_NOTES' header now covers "above" meaning the opening table. The
  template's "two homes agreeing" became "the record and the threshold agreeing".

**Open, for a later ruling (not built):**
- **Is the coverage floor a control record in invariant 16's sense?** It has a
  catch-proof ("prove it fires — once"), but neither its *Records* row nor setup's
  Existing-mode proof asks for the catch or a reach note.
- `PROJECT_INDEX.template.md`'s BUILD (mid-feature) status variant carries no floor
  line at all. This predates the batch, and the pointer comment now reads as covering
  every mode.

### 86.8 Released — 0.37.0, 2026-10-23

Release commit `df2d343`, tag `v0.37.0`, workflow run 39992029844 green on the first
run. The four workflow gates were simulated first on an export of the index. Tarball
verified from the download: checksum OK, VERSION 0.37.0, manifest 45/45, seven skill
directories with no `tdd-guide`, `reference/UPDATE_NOTES.md` present, the 0.37.0 marker
in the template. Adopter updates (all three on 0.35.1) are no longer held for §86.

### 86.9 0.37.1 — the coverage floor as a control (ruled and built 2026-10-23)

The owner took the recommendation on §86.7's open item: yes, the floor is an
invariant-16 control. Its prove-it-fires run was mandatory, but no record kept the
catch, so a later session could not tell a wired floor from a recorded one. Built:

- The row comment in `SDLC.template.md` and *Coverage floor* now ask for the catch by
  name (the failing line and the command or CI job it failed in) and a reach note.
  Marker row `The proof's catch is recorded on`.
- `/end-phase` records the catch when it first establishes a floor, and re-proves a row
  reading `catch not recorded`. Setup's Existing-mode wiring check proves by watching
  the floor fail, and records the same.
- **No re-proof in an update:** an existing floor folds as `catch not recorded (floor
  set before 0.37.1)`, and the next phase close proves it. Forcing a proof inside an
  update would add a gate to an update that has none.
- The index template's BUILD variant gains both pointer lines (§86.7's second item).
- Invariant 16's check, in the ledger and in `/kit-check`, names the floor's row.

Released 2026-10-23: commit `0586e6e`, tag `v0.37.1`, workflow run 39992669238 green on
the first run. Tarball verified from the download: checksum OK, VERSION 0.37.1, manifest
45/45, the new marker present. **§86 is closed.** Next: the adopter updates, all three
from 0.35.1 to 0.37.1 in one update.

---

## 87. The four unread arcs read against the standing clocks — two clocks fail on
## their own pre-registered terms, one lens reaches zero, and one is saved only by
## the adopter the clock was not written for — 2026-10-23

The arcs: TFit Phases 10, 11 and 12 (kit 0.32.0) and chainmail Phase 01 (kit 0.33.0),
plus TFit Phase 09 (0.30.0) for the two `stop-check` lines that start from 0.29.0. The
evidence was read from the slice commit bodies, `.git/sdlc-close-out/log`,
`.git/sdlc-tdd/guard.log`, `.git/sdlc-skill-ledger.jsonl`, the backlogs and the phase
specs in each clone. **Every decisive quote below was re-checked against the tree**, not
only taken from the extraction. Nothing here is ruled. §87.5 lists the rulings owed.

### 87.1 The arcs, as measured

| Arc | Slices | Records (5 keys) | Tests | Floor | Retro |
|---|---|---|---|---|---|
| TFit P10 (tunnel token) | 1 | 1/1 | 845 → 859 | 67 held | skipped |
| TFit P11 (retrieval scale) | 5 | 5/5 | 859 → 948 | 67 → 69 | skipped |
| TFit P12 (structured retrieval) | 9 (S9 skipped by ruling) | 9/9 | 948 → 1,253 | 69 → 72 | skipped |
| chainmail P01 (blueprint renderer) | 11 (S11 docs-only) | 11/11 | 1 → 216 | set at 99/97/99/90 | #17 |

The record lines are complete on all 26 slices, and every `quality:` line carries its
`reuse:` half. Every `verify: ran` line carries its `not exercised:` half (TFit P12 S1
capitalizes it). The adopters write them.

**All three TFit arcs skipped `/sdlc-retro`** (rulings in `4f2ecbc`, `fcbf5b0`,
`f48efd7`). That matters below twice: IMPACT's evidence channel *is* the retro, and
R3.8's aging rule only runs inside one.

### 87.2 The denominator question, which has to be ruled before any clock is

Every two-arc clock written since §63 assumed one adopter running arcs in series:
"arc two" was simply the next one. Three adopters now run concurrently: TFit P12 and
chainmail P01 merged on the same day. Two readings are possible, and **they give opposite
verdicts on two clocks**, so the choice cannot be made after seeing the results without
looking like it was:

- **(A) Chronological.** Arc two is the first eligible arc after arc one, which is TFit
  P10, a one-slice hotfix. Under (A), `change-simplify` *passes*. P10's standards review
  was clean, and the clock closed before P12 and chainmail showed the founding miss.
  `untrusted input` is *unreadable* in P10, with zero applications, and is decided only
  by P11 at two clean applications. That puts it at zero catches, so it is deleted.
- **(B) Every eligible arc since the last reading is the reading.** This is what the
  Standing clocks section's own **Eligible:** lines already say ("all four unread
  arcs"), written before this reading. Under (B), `change-simplify` *fails* (§87.3 (ii))
  and `untrusted input` is *kept* (§87.3 (i)).

**Recommend (B).** It is the rule already written down, it was written before the
evidence, and it is the only one that does not let a one-slice hotfix decide a deletion.
(A) is the assumed-denominator defect the lineage keeps finding, this time choosing which
arc counts. Everything below is read under (B), and each verdict says where (A) would
differ.

### 87.3 Clock by clock

**(i) The three STD lenses: one deleted on the evidence, two kept.** Applications and
catches across the four arcs, counted from the `lenses:` lines (slices only; whole-arc
reviews noted separately):

| lens | TFit P10 | P11 | P12 | chainmail P01 | catches |
|---|---|---|---|---|---|
| `secrets and exposure` | 1 | 4 | 3 | 4 | **0** |
| `untrusted input` | 0 | 2 | 7 | 9 | **3**, all chainmail |
| `logging and swallowed errors` | 1 | 4 | 9 | 4 | **2** |

- **`secrets and exposure`: delete.** Arc one had 3 applications and arc two has 12
  slice applications plus two whole-arc verdicts. Every one is `clean`, and the denominator
  is real. The final clock (§54 (b), no further extension) says a lens with no lens-named
  catch is deleted, with the conventions' enforcement lines re-pointed in the same
  batch. (A) gives the same verdict.
- **`untrusted input`: keep.** There are three lens-named findings on chainmail. S2 found
  "Ajv allErrors on untrusted blueprints" (backlog 9, still open). S3 found "raw
  themeId/layoutId/componentType echoed into error messages" (fixed in S6). S4 found
  "brand.logoAssetId bounded only by minLength 1 … echoed raw" (fixed in S6). The
  whole-arc review's MEDIUM finding, that the bytes checked and the bytes shipped came
  through two media tables (fixed in `c0ad8bd`), was also filed under this lens. TFit's
  nine applications are all clean. **Under (A) this lens is deleted.** It survives only
  on the TypeScript adopter's first arc, which no clock anticipated.
- **`logging and swallowed errors`: keep.** It was unreadable at arc one (zero
  applications, and §76.5 (i) said do not restart). It now has two slice catches:
  TFit P12 S7, "retrieval.py as_of_html swallowed every duckdb.Error silently — fixed",
  and chainmail S6, "edge catch maps to 503 with no log … SiteBuildError.cause is never
  surfaced" (backlog 16, fixed in S7). There is a third at chainmail's whole-arc review
  (D26). (A) gives the same verdict, from P12's catch.

**(ii) `change-simplify`: the negative half fired, in two arcs, and the clock fails
outright on its own terms (§70.7 (ii)).** The positive half is over-met. Every TFit
`quality:` line names its search, chainmail names it on 10 of 11 (S11 is a stated
docs-only skip), and Reuse moves are applied in P11 S2/S3, P12 S2/S3/S5/S6/S8/S10 and
chainmail S3/S5/S6/S7/S9/S10. The failure condition was "a reuse or duplication finding
first raised by `diff-review` or the whole-arc review on a diff this pass had already
passed over". Each instance below was verified in the tree:

- **TFit P12 S4 (`e5a6620`), against slice `diff-review`, which became #189.** S4 added
  `tools/run_kind_recall.shipped_keys` (`blocks[floor:]` over the rendered headers).
  That duplicated `tools/measure_retrieval_scale.py:200,239` (`CITED_UNIT` plus the same
  slice), already on the base. The pass's own record line says so: *"MISSED
  tools/measure_retrieval_scale.py CITED_UNIT + beyond-floor slice (my grep used an
  escaped pattern), caught by the review and deferred as #189"*.
- **chainmail S6 (`2e8c048`), against the whole-arc review.** S6 added
  `CANONICAL_SCHEMAS` in `apps/storefront/src/site/sites-build.ts`, a three-element
  list byte-identical to `SCHEMA_FILES` in
  `packages/adapters-local/src/ajv-schema-validator.ts`, which has been there since S2.
  S6's reuse search names six families and no schema list. Neither the slice review nor
  the quality pass raised it. The whole-arc review raised it (LOW #4), and `c0ad8bd`
  fixed it ("one SCHEMA_FILES list").
- **chainmail S3 (`cdb745e`), against slice `diff-review`, which became backlog 13.** The
  `type@version` key format was built in both of S3's new files. S3's search list does
  not include it, and its "one duplicate found and fixed" is a different duplicate. It
  is still open, and it is the first cleanup slice of Phase 02.
- Probable, not counted: two items of TFit's #210 (P12 whole-arc review): the Haiku pin
  repeated in two modules, and `answer_model.OPUS` restating `tfit_qa_server.MODEL`.
  Neither appears in any `quality:` line, though S10's says it "searched every model-id
  literal repo-wide".

The shape has changed from the founding miss, and the ruling should know that. In
Phase 04 the pass said "nothing to do" without searching. Now it searches, says what it
searched, and the search's scope misses: an escaped grep pattern, or a family nobody
listed. The redirect worked as a behavior change and did not make the pass sufficient on
duplication: `diff-review` and the arc review still catch what it misses. **The
no-extension commitment is already spent (§70.7 (ii)), so the honest options are
deletion, or a ruling that says in terms why the pre-registration does not bind.** Under
(A) it passes on P10 alone.

**(iii) CONTRACT: arc two has run, and the first criterion's catch came from the walk,
not the per-arc check.** §57.5's deciding half is a confirmed catch within two arcs.

- TFit P10: preserved contract `n/a`, with no entries on the touched surfaces. But
  `/end-phase` step 7's contract walk, sent to its own session as #161 and run on
  2026-10-11 (`d512ff4`), found **two owner-ratified clauses that were never built**.
  P06 B4 was dropped, with the spec amended. P06 D6/B1, "tags and metadata as filters",
  was restored as #162 and delivered in P12 S5. It also found about 50 ratified
  behaviors absent from the contract, all entered. **This is exactly §56's founding
  defect, caught by the mechanism built for it**, which is outcome B/C of §14 rather than
  D.
- TFit P11: 167/167 named pins found and passing. No catch.
- TFit P12: the close's contract check reproduced #172, an order-dependent failure of a
  P11 contract pin that predates the arc. That is a real defect in a pin, not a
  regression the arc introduced. Reconciling the contract also amended the entry the arc
  had changed by owner decision (#203).
- chainmail P01: the contract was empty, so the check was vacuous. 17 entries were
  written at the close.

**Read: confirmed catch, keep.** The #161 walk ran during the TFit P10 → P11 interval,
inside the eligible window, so (A) gives the same verdict.

**(iv) `stop-check`: five eligible arcs, zero catches, five false candidates. Delete
(option D).**

| Arc | non-empty windows | genuine slice inspected | flags | true / false |
|---|---|---|---|---|
| TFit P09 | 1 | 0 | `aeb70f5` (bare, tooling) | 0 / 1 |
| TFit P10 | 4 | `d1cb543`, complete | none | — |
| TFit P11 | **0** | 0 | none | — |
| TFit P12 | 2 | 0 | `32bc9fd` (**defective**), `34fb639` (bare, `ARCHIVE_GUIDE.md`) | 0 / 2 |
| chainmail P01 | 2 | 0 | `97c4b8a`, `a20d9d0` (bare, hook chores) | 0 / 2 |

§73.8: one false candidate fails the arming bar and restarts the clock once, and a second
false candidate is deletion. The first false candidate (P09) went unread for two months,
so the restart never ran. Four more followed. One of them, `32bc9fd`, is in the
**defective-record** class, the class §52.2 calls stateless and reliable: an
out-of-loop tooling commit that voluntarily carried one `mutation:` line was read as
"partial presence proves close-out intent". The window is also collapsing for a
structural reason. Both adopters push every slice right away (TFit's branch tracking,
chainmail's D27 draft PR), so `@{u}..HEAD` is empty at nearly every stop. TFit P11 is the
zero-denominator arc §73.8 calls deletion by unreadability. Every reading points the same
way. `/end-slice` step 8's fail-closed `check` is a separate control and is untouched.

**(v) The bare-flag arming bar: not met.** False bare candidates appear in P09, P12 and
chainmail. P10 is the one arc with a zero false count, so the letter of §73.8 re-opens
the question there. That is moot if (iv) deletes `stop-check`, and in any case it would
mean arming on a single one-slice arc.

**(vi) §76.9(d), the two record-line halves: the restatement was enough, so do not build
the observer.** `reuse:` is on 26/26 slice `quality:` lines and `not exercised:` is on
every `verify: ran` line. (α) is answered and (β) is not owed.

**(vii) The docs-only verification form: one readable arc, no catch.** TFit had no
docs-only slice in three arcs. chainmail S11 is the only application: 14 README paths
opened, all present, and every documented command run green. The one broken documented
command of the arc, acceptance item 8 (`pnpm start` with no root script), was found at
`/next-slice`'s preview, not by the docs form. By the precedent that an arc which cannot
exercise a control does not count against it, the TFit arcs do not count. **Arc one of
two, zero catches.** The next docs slice anywhere decides.

**(viii) IMPACT: recommend starting the clock at TFit P12, with zero comprehension
events.** chainmail P01's graph was stale for the whole arc (every view `PARTIAL`, 7 →
115 files behind) and was refreshed only after the merge, so it does not count, as
under §76.7 ruling 4. TFit P10 and P11: freshness cannot be determined. TFit P12: the
graph was incomplete through S2 (`current at the base` with ten files missing, the
friction that became #11). It was fully rebuilt on 2026-10-15 after `32bc9fd`, and the
plugin's incremental runs follow each later slice commit in `guard.log`. **S3–S10 ran on
a usable graph.** No comprehension event is recorded anywhere. The strict start
condition, a graph "regenerated under [the kit's] trigger", is not what happened: the
adopter's own coverage tooling forced the rebuild. The purpose of the condition, a
usable graph, was met. **The channel is the real problem.** §66.6 collects comprehension
events "in the retro/field-report channel", and TFit skipped all three retros. A clock
whose only evidence channel the adopter has stopped using cannot be read, whatever the
graph's state.

**(ix) The slice-end graph refresh (0.33.0): arc one at zero, and it never ran.**
chainmail skipped it at 11 of 11 slice closes for cost, then ruled it off at the retro.
There was no `current at the base` reading during the arc. Neither TFit nor ai-news had
folded it during these arcs, but both records now read "slice-end incremental on", so
the second arc can come from either. **Arc one of two, no catch.**

**(x) COSMETIC and the phase-end coverage trigger: no eligible arc** (all four ran
before 0.34.0). The pre-release evidence is worth recording against COSMETIC's catch
criterion. TFit P11 took 7 comment-only refactor licences, every one after a DENY on a
docstring or comment edit. That is exactly the write COSMETIC exempts, two releases
early. `32bc9fd` is TFit building the coverage trigger's precursor for itself.

**(xi) `mutation-testing`: zero dispatches in all four ledgers** (and in TFit's whole
ledger, ever). The inlined rules are followed: byte-exact scripted restores,
sha256-verified, in P12 S3/S7/S8/S10, and inverted-hunk restores in P11 S1. As §70.7
ruling 4 predicted, nothing is owed.

**(xii) R3.8's aging rule: its "healthy state" premise no longer holds.** The Standing
clocks section keeps it because "the retro sweep consumes friction entries in their own
arc". With three TFit retros skipped, TFit's friction log has entries that are three
phases old: ten were added in P10–P12, and five of those are still open. The rule lives
inside `/sdlc-retro`, so it has not run either. The carry-forward the rule backstops is
now real, and its trigger is the step being skipped.

### 87.4 What the reading found that no clock asks about

- **The retro is now optional in practice, and three clocks read through it.** These are
  IMPACT's comprehension events, R3.8's aging and the friction harvest. TFit's three
  skips were each ruled by the owner, with nothing wrong in that, but the kit has no
  statement of what a skipped retro costs the clocks. ai-news has run no arc since
  2026-08-17.
- **The Stop-time window assumes the work is not pushed.** Push-per-slice is the norm on
  both active adopters, which bears on (iv) and on anything else built on `@{u}..HEAD`.
- **`guard.log` charged `.ua/` plugin scratch as production writes** under 0.32.0, with a
  DENY on `.ua/intermediate/gen-batch-1.py` in TFit P12. This is already fixed: 0.35.0
  (`0b6d483`) exempts `.ua/*` in the guard template itself. The next guard-log read
  should confirm those writes now log as exempt.
- **Compound-command refusals**: 53 in TFit P12 and 62 in chainmail P01, mostly
  `ruff && mypy && pytest` chains and pipes to `tail`. These are counts for the standing
  `2>&1` watch item, which said to count before changing anything.

### 87.5 Decisions owed

1. **§87.2, the denominator.** (B) every eligible arc since the last reading, or (A)
   chronological. Recommend **(B)**. Rule this first, because (2) and (3) depend on it.
2. **`secrets and exposure`: delete**, with its enforcement lines re-pointed in the same
   batch (§54 (b)). The verdict is the same under (A) and (B).
3. **`change-simplify`: the pre-registered failure fired twice**, and three times
   counting chainmail S3. The options are (a) delete as pre-registered, keeping
   `diff-review`'s duplication axis as the only reuse control, or (b) keep it with a
   written ruling that the pre-registration does not bind, and why. Recommend **(a)**:
   the pass's own record lines show it searching and still missing, and the reviewers
   catching what it misses, which is the division of labor §53 set out to end.
4. **`stop-check`: delete** (option D). Every reading of §73.8 reaches it. The
   bare-flag arming question closes with it.
5. **CONTRACT: keep**, with the #161 walk as the confirmed catch.
6. **IMPACT: start the clock at TFit P12** as arc one, zero events, and decide whether
   comprehension events need a channel other than the retro.
7. **R3.8 / skipped retros**: no rule change is proposed. Record that the premise
   changed, and ask the owner whether a skipped retro should at least run the friction
   sweep.
8. **Tell the adopters** what their arcs decided, as §76.7 ruling 5 did. TFit's P12
   friction entries and chainmail's open backlog 13 relate to (3).

### 87.6 Ruled 2026-10-23 — the denominator, (B)

**§87.5 (1) RULED (B): every eligible arc since the last reading is the reading.** This
is the rule the Standing clocks section's **Eligible:** lines already stated, and it now
holds as a ruling for every multi-arc clock, not only the ones read here. The §87.3
verdicts stand as written under (B). §87.5 (2)–(8) are still owed. Under (B), (2)
and (3) are no longer contingent on anything.

### 87.7 Ruled 2026-10-23 — §87.5 (2)–(8), all as recommended

2. **`secrets and exposure` — DELETE**, with the conventions' enforcement lines that name
   it re-pointed in the same batch (§54 (b)).
3. **`change-simplify` — DELETE, as pre-registered** (§70.7 (ii)). `diff-review`'s
   duplication axis and the whole-arc review are the remaining reuse controls, and they
   are the controls that caught all three misses.
4. **`stop-check` — DELETE (option D).** `/end-slice` step 8's fail-closed `check` stays.
   The bare-flag arming question closes with the mode.
5. **CONTRACT — KEEP.** The #161 walk is the confirmed catch, and the §16 clock is
   satisfied.
6. **IMPACT — the clock STARTS at TFit P12, as arc one with zero comprehension events.**
   Whether comprehension events need a channel other than the retro is still open, and
   it is taken up at the next reading.
7. **Skipped retros — no rule change.** The R3.8 entry in the Standing clocks section
   records that its premise has changed.
8. **Tell the adopters** what their arcs decided, as §76.7 ruling 5 did. The message goes
   out with the release that carries the three deletions, so they read the verdict and
   the update together.

The three deletions are one batch. §88 scopes it.

---

## 88. The §87.7 retirements built — three controls out, one step kept by number,
## and one proof moved rather than lost — 2026-10-23

Scope: §87.7 rulings 2, 3 and 4, in one batch for 0.38.0. Two design questions were put
to the owner before the build, and both went as recommended:

- **(a) `quality:` is dropped from the record grammar,** not kept as optional. The record
  has four keys. The checker no longer counts a `quality:` line, so a pre-0.38.0 commit
  reads exactly as its other four keys say.
- **(b) `/end-slice` keeps its step numbers.** Steps 4–10, and the SDLC template's slice
  steps 7–12, are cited across the kit, both READMEs and three adopters' own specs.

### 88.1 What the build decided that the rulings did not

1. **Step 3 is not a stub. It is the close-out licence declaration.** The licence was
   declared at the start of the quality pass, the first close-out step that wrote
   production code. With the pass gone, the first such write is a step 4 review fix, so
   the declaration stays where it was and covers steps 4–6. Every "the licence step 3
   declares" reference stays true. The SDLC template's step 6 is the same. Step 5's
   fallback, "declare here if none is in force", now names the cases that can still
   reach it: a slice first judged docs-only, or a restarted session.
2. **`stop-check` stays as a silent `exit 0`.** An adopter who updates the script before
   removing the Claude `Stop` block would otherwise hit "unknown mode", which exits 2,
   and on Claude Code a Stop hook exiting 2 blocks every stop. The stub is pinned in both
   directions: the case `stop_check_retired_is_silent` and the mutation
   `stop_stub_removed`.
3. **`/sdlc-update`'s marker table loses two rows** (0.31.0's `reuse:` search and 0.37.0's
   trimmed gate). Both rules left the template, and a marker for an absent rule would ask
   adopters to fold a retired rule. The 0.37.0 note says to skip that fold when the update
   also crosses 0.38.0. The new 0.38.0 row (`Close-out licence, where the TDD guards are
   installed`) occurs once in the template, as `rederive-check` asserts.
4. **The Copilot `sdlc-close-out.json` stays classified for the transition,** like
   `.claude/agents/` after 0.10.0: kit-owned, so the removal clause deletes it when it is
   unmodified. The Claude `Stop` block is project-owned settings, so it is handed to the
   owner. Until it goes, the stub makes it harmless.
5. **The secrets lens's residue gets a named home rather than a silent drop.** Who may
   call a new surface belongs to the phase spec's *trust boundaries*. Whether an error
   path discloses internals to its caller is **unreviewed** now: the build first claimed
   *error propagation*'s point 3 asked it, and the release `/kit-check` refuted that
   (point 3 is about status codes). The
   rules half stays in the lens↔rule map, under a heading that is no longer a `Lens:`
   entry, so `/kit-check`'s heading-to-entry count still matches at 7 = 7.

### 88.2 One proof had to move, or invariant 13 would have lost it

The behavioral test of the 0.36.0 root anchor ran a Claude launcher from a subdirectory
whose name holds a space and a `$`. It lived in `tools/close-out-check.py`, on the
backstop's launcher, the one launcher being deleted. `gate-hook-check` pins the anchor's
*text* on every launcher, but nothing else *ran* one from a moved cwd. The case now
lives in `tools/skill-ledger-check.py` on the ledger launcher. It passes with the anchor,
and with the anchor removed from the template it fails with `rc=127 … No such file or
directory`, which was seen before the template was restored. Invariant 13's denominator
names the new home.

### 88.3 The suites

- `close-out-check`: the stop pass and its launcher cases are gone. New cases cover a
  pre-0.38.0 `quality:` line ignored when single, doubled and empty (the two forms a
  counted key would fail on), and the silent stub. Result: 28 unit + 7 docs cases + the
  worktree pass, **17 mutations, all caught**. A mutation I added, `crlf_not_stripped`,
  **survived and was removed rather than kept**. `[[:space:]]` already matches a CR, so
  the awk strip is defensive and no corpus can pin it. The script's comment claims a stray
  CR "turns the end-anchored empty-payload match false". That is not true of this awk,
  and the comment is left for a later pass, since the line is not this batch's.
- `skill-ledger-check` 18/18 (one new). `gate-hook-check`: OK, with the template's
  launcher count 7 → 6 and the backstop check inverted to "no launcher calls the retired
  stop-check". `rederive-check`: 8 cases, 7 mutations. `shipped-lint-check`: 3 files,
  5 mutations.
- `tdd-guard-check` (42 min, run alone), `tdd-guard-claude-check`, `impact-check` (48
  cases, 58 mutations) and `cosmetic-check` (two TypeScript installs: chainmail's 6.0.3
  and a scratch 5.9.3): **all exit 0**. None of their templates changed, but every
  template change runs every suite.

**Manifest:** regenerated from the index with the two-space `printf` form. 45 → 43
entries, which equals `git ls-files sdlc-kit` minus the manifest. Exactly the 15 edited
shipped files changed hash, and the two deleted files dropped out. `VERSION` is untouched
until the release commit.

### 88.4 Not done in this batch

- The pre-release `/kit-check` over the combined scope, the release itself (VERSION, the
  CHANGELOG date, the tag) and the tarball verification. These are the owner's call, as
  for every release.
- §87.7 ruling 8, the adopter message, goes out with the release.
- Adopter updates to 0.38.0. Each removes `change-simplify` and folds `spec/SDLC.md` in
  the same update; all three hold `.claude/skills/change-simplify/` (checked
  2026-10-23). TFit and chainmail each carry the Claude `Stop` block, one line apiece, and
  remove it by hand. ai-news, on Copilot, holds `.github/hooks/sdlc-close-out.json`,
  which the removal clause deletes. All three re-point `CLAUDE.md`'s enforcement line.

### 88.5 The pre-release `/kit-check` — three reading agents, about 25 findings, all fixed

Mechanical: inv 4, 9 and 10 pass (43 manifest entries, 0 mismatches). The nine suites
ran green on 572368d, and the five that read anything the fixes touched re-ran green on
the fixed tree. The findings, grouped:

- **The batch's own claims, wrong (the §58 class again).** The retired lens's trigger
  survived in both trigger lists, `/end-slice` step 4 and template step 7, so a
  credentials slice would fire a clause with no lens behind it. Both are deleted. The
  claim that *error propagation*'s point 3 asks about error disclosure was false: point 3
  is about status codes. Disclosure is now stated as **unreviewed** residue.
  `GATE_RECIPES.md` said the guard's stop launcher carries the missing-script branch "in
  both dialects", but only the Copilot one does.
- **Derived counts missed:** setup's own install table (7 → 6 skill directories),
  `COPILOT.md` (three places), the README ownership row, `sdlc-update`'s "four
  kit-owned", and the ordinal comments in both classification scripts.
- **Stale denominators:** the inv-13 list and `/kit-check`'s copy still named the close-out
  Stop launcher's moved-cwd message, a control that no longer exists. The list header
  said "as of 0.36.0".
- **Transition gaps:** the 0.35.0 and 0.36.0 notes would still hand an owner the retired
  Stop block, and `UPDATE_NOTES.md`'s 0.22.0 and 0.31.0 notes would re-introduce two
  retired rules. Each now carries a skip-when-crossing-0.38.0 clause. The backstop fold
  in the 0.38.0 note had no stated writer and now says "hand the owner".
- **Inv 5:** `REVIEW_LENSES.md` (installed) pointed at `GATE_RECIPES.md`, which is not
  installed. It now points at `CLAUDE.md` *Runtime Conventions*.
- **Inv 8:** the README's new removal-instance paragraph restated the 0.38.0 note's Claude
  half, and it now points there instead. `/next-slice` still listed "quality pass" among
  `/end-slice`'s steps.
- **The stub** moved to just after `MODE=$1`, so "exits 0 before reading anything" is
  true. It used to run the git-dir resolution first. Its comment's arc count is
  corrected from "two" to five.
- **`diff-review`'s structural baseline applied only "if neither [standard] exists"**,
  and every adoption has `CLAUDE.md` *Runtime Conventions*. So, read literally, the
  duplication row that the retirement rests on never applied. It now applies always,
  beneath the documented standards, which win where the two meet. This is a kit-written
  skill, so no invariant-3 note is owed.
- **Smaller:** the fallback for a session restarted mid-close-out moved to step 3 and is
  mirrored in template step 6. The template's "all five keys" now reads "every key", an
  ambiguous "step 4" was made explicit, and the root-anchor proof now names its date and
  shell.

One finding was refuted: the reader said root `CLAUDE.md` still said "three kit-written".
It had been fixed in 572368d, and the reader was looking at stale text.

### 88.6 Released 2026-10-23, and §87.7 ruling 8 delivered

Commit `a0de9f3`, tag `v0.38.0`, workflow run 40044445707 green on the first run. The four
release gates were simulated on an export of the index before tagging. The tarball was
verified from the download: checksums OK, VERSION 0.38.0, manifest 43/43, six skills, no
`close-out-hook.template.json`, the stub present, and the 0.38.0 update note present. The
adopter message was posted on sdlc-kit#17 (owner's choice of channel,
issuecomment-6377439099). It names both adopters, which #17's and #10's own bodies
already do. Next: the three adopter updates, 0.37.1 → 0.38.0 (§88.4 lists what each
holds).

### 88.7 The adopter updates to 0.38.0, and what they found in the kit

Three forked agents, one per adopter, each with its own kit clones. All three PRs are open
and unmerged:
- TFit: tfit-qa-app#38. 20 UNCHANGED / 0 DRIFTED / 1 project-owned; gate 1262 passed and
  1 skipped.
- chainmail: chainmail-webfactory#5. 18/18 UNCHANGED; `pnpm gate` 216 tests, CI pass.
- ai-news: ai-news-dashboard#25. 20/20 UNCHANGED; Maven gate 104 tests, CI pass.

I re-verified every branch tip independently. Each has stamps and bundles at 0.38.0, the
bundle verifies 43/43, there are 0 `{{`, no `change-simplify`, no backstop JSON and no
backstop Stop block, the TDD guard's own Stop block is kept, and the 0.38.0 marker is
present. The `quality:` mentions that remain are all history paragraphs.

**Kit defects the updates found:**
- **Inv 1, in a template: `CLAUDE.template.md`'s new secrets sentence** said "the
  secret-scanning rules below". chainmail and ai-news name no such rule, so the sentence
  was false in two of three projects. chainmail's agent caught it and declined to copy it;
  ai-news's copied it, and I corrected that on its PR (`8ec31dd`). The kit fix is 0.38.1
  (unreleased).
- **Wrap:** 0.38.0 added prose lines past 90 columns. They are rewrapped in 0.38.1 except in
  `SDLC.template.md`, which the adopters folded verbatim. A first reflow pass ran inside the
  shipped README's code-fenced file tree and flattened it. The diff caught it, the file was
  restored, and every other reflowed hunk was read.
- **For the owner, on TFit:** three `RULING OPEN` friction entries naming `change-simplify`
  (2026-08-16, 2026-08-19, 2026-09-01) and backlog #138 (backstop window scoping) are made
  moot by 0.38.0. Closing them needs the owner's word.

### 88.8 0.38.1 released, and TFit's moot items closed

0.38.1 released 2026-10-23: commit `f2b3e87`, tag `v0.38.1`, workflow run 40050459078
green on the first run. The tarball was verified from the download: checksums OK,
VERSION 0.38.1, manifest 43/43, corrected sentence present. **Owner ruling: adopters are
not updated to 0.38.1 now.** All three already carry a correct line, so it rides their
next update. On the owner's word, TFit's PR #38 also closes the four items 0.38.0 made
moot (three `RULING OPEN` friction entries naming `change-simplify`, and backlog #138).
Still owed: the owner's merge of the three 0.38.0 PRs, then the post-merge check.

**Post-merge check, 2026-10-23: all three adopters on 0.38.0, verified on `main`.** TFit
#38 (`48a91ff`), chainmail #5 (`8e3eb95`), ai-news #25 (`9e7289e`). On each, both stamps
read 0.38.0, the committed bundle verifies 43/43 (44 files with the manifest, no
`__pycache__`), `{{` is 0, there is no `change-simplify`, no backstop JSON and no backstop
Stop block, the 0.38.0 marker is present, and the tree is clean. TFit's cleanup landed
with two of its three friction flips. The 2026-08-19 entry had already been closed by
tfit-qa-app#37 with its true provenance (kit 0.27.0, then 0.37.0), and the merge
conflict resolution (`98940e6`) kept that and noted the 0.38.0 retirement. That is more
accurate than the flip it replaced. Backlog #138 is closed. **§88 is closed**; the next
owed act is the next clock reading, at the next arc any adopter closes.


---

## 89. STATE opened — an SDLC state the hooks read before they act: off, in flight,
## paused — owner-raised 2026-10-24, proposed not built

Opened on the owner's report that the kit's hooks fire when the process does not
apply, and that this recurs. The ask, in the owner's terms: a state that is **off**
when the SDLC rules do not apply, **begins** when `/plan-phase` runs and **ends** when
`/end-phase` completes, tracks the intermediate stages (slice start, the TDD legs,
slice close), and can be **paused** for non-SDLC work in the middle of a phase or a
slice. The constraints are the owner's too and bind every choice below: lightweight,
easy to read and change by hand, a boost and not a hindrance.

### 89.1 The finding, measured

Every control the kit installs asks whether a write is *in order*. None asks whether
the work is *in the process at all*. The guards' scope is the repository (0.25.0:
inside the root is production source, outside is not); the process's scope is the arc.
Between the two sits every session that opens the repo for something that is not a
slice — a tidy-up, a dependency bump, a doc move, a script — and every such session
pays the full price of a slice session.

TFit's log shows it. `spec/PROJECT_INDEX.md` has read `BUILD — between phases. Phase 12
MERGED` since 2026-10-19, and `.git/sdlc-tdd/guard.log` from 13:00 that day to
2026-10-24, canary sessions excluded, holds **370 lines over 13 sessions**: 23 denials
(deny is armed there), 76 production writes licensed by a red, 10 by the cosmetic
classifier, one refactor licence declared for `chore/root-tidy`, 107 test edits
recorded, 13 `NOT counted` notices spoken, and two stop-time blocks. Nine `scripts/*.py`
writes on 2026-10-22 each went through a manufactured test-edit-then-red cycle so the
guard would let them through. None of that work was a slice; no `/next-slice` ran; the
index said so the whole time. chainmail's window since its Phase 01 merge has 59 lines
over 6 sessions, two of them denials. The edit-time gate hook has no log, so its share
is unmeasured; the field reports put it at the same seam (sdlc-kit#14, #15, #17 — lint
on files that were never the slice's).

This is the eleventh report's class pointed at the whole kit: **the controls observe a
proxy** — "a write to a `*.py` inside the root" — **for the fact they guard**, "a
production write inside a slice". The fix the lineage asks for is not another exemption
pattern (0.25.0, 0.35.0 and 0.36.0 each added one, and each arc finds the next shape),
but a recorded fact the hooks can read: is the process in force right now?

### 89.2 The artifact

**One file, `<git-dir>/sdlc-state`**, beside `sdlc-tdd/` and `sdlc-close-out/` — the
git directory, so it is per clone, per linked worktree, never committed and never a
`.gitignore` question, exactly as the guard state already is (0.31.1's rule for what
`.git/` means applies verbatim). Plain text; the first line is the state word and the
only line any hook reads; the lines after it are `key: value`, optional, for people and
for `/sdlc status`:

```
paused
stage: slice
phase: 12
slice: S4
since: 2026-10-24T14:02Z
by: /sdlc pause
reason: dependency bump on main before the slice continues
```

Every transition appends one line to `<git-dir>/sdlc-state.log` (`<time> <from> ->
<to> <by> — <reason>`), so a retro can count pauses and `/end-slice` can see one that
was forgotten. **Absent means on**: a hook that finds no file guards exactly as today.
That is the only safe reading — a fresh clone mid-phase, a deleted file, an adopter who
never took this release — and it keeps every existing proof case true unchanged. The
cost of that reading is named below (89.4): a fresh clone between phases guards until
someone writes the file, and says so once.

### 89.3 The states, and who writes them

| State | Meaning | Written by |
|---|---|---|
| `off` | no arc in flight; the kit's hooks stand down | setup (initial); `/end-phase` step 7 after the docs commit; `/sdlc off` |
| `phase` | a phase is planned or between slices | `/plan-phase` step 1 (`stage: planning`), rewritten at step 6 with `phase: NN`; `/end-slice` step 10 after the push |
| `slice` | a slice is open; TDD cycles | `/next-slice` step 3, beside `record-base`, once the branch is settled |
| `close-out` | `/end-slice` is running | `/end-slice` step 3, with the licence declaration |
| `phase-end` | `/end-phase` is running | `/end-phase` step 1 |
| `paused` | an arc is in flight and suspended; `stage:` holds what resume restores | `/sdlc pause <reason>`; cleared by `/sdlc resume` or by any daily command writing its own state |

**The TDD legs are derived, never duplicated.** RED, GREEN, REFACTOR and CLOSE-OUT are
already facts the guard owns in `.git/sdlc-tdd/` (`red-observed` newer than
`last-test-edit`, `green-observed` newest, `refactor-license`, `close-out-license`), so
`/sdlc status` reads them from there and the state file does not restate them — one
number, one home, the rule the index preaches. The hooks need only one distinction:
`off` or `paused` → stand down; anything else, the absent file included → guard. `phase`
is deliberately **not** off: between slices the guards stay up, because a production
write between slices is exactly the breach the process exists to catch, and a planning
or bookkeeping session already stops clean by construction (§42).

### 89.4 The hook rule — one rule, four bodies

Both guard dialects (`tdd-guard-claude.template.py`, `tdd-guard.template.sh`) and both
gate dialects (`claude-gate.template.sh`, `copilot-hook.template.sh`) read the first
line of the state file as their first act after resolving the root, before anything
that costs a process — in the gate hooks that is before the JSON parser is spawned,
which is where the per-edit cost lives (measured 2026-10-21). An ordinary checkout
reads it with a shell builtin; a worktree pays one `sed` to follow the `gitdir:` line,
the recipe the close-out checker already carries.

- **`off` or `paused` → stand down:** no state write, no stdout, exit 0. A green run
  observed while paused is not counted, a test edit does not start a cycle, and a stop
  is clean — the whole point is that nothing is remembered from work the process does
  not govern.
- **`paused` logs what it did not guard.** For a production write the guard would
  otherwise have charged, one line: `paused: unguarded production write: <rel>`. The
  gate hook has no log and stays silent. This is detection in the 0.36.0 shape: a pause
  left open through real slice work is visible at the close (89.6), not prevented.
- **The guard's session bookkeeping runs before the stand-down**, so a session that
  begins paused still records its start, and a later resume in the same session has a
  baseline for the outside-the-editor report. One file read; `record_start` runs only on
  a new session, as today.
- **Spoken once per session, for `paused` only:** `SDLC paused since <since> (<reason>)
  — the kit's hooks are standing down; /sdlc resume re-enters <stage>.` It rides the
  guard's existing new-session detection; whether a PreToolUse `additionalContext` is
  delivered on the current Claude Code build is **probe P1** (observe-test's PostToolUse
  form is measured; the Copilot dialect's top-level form is measured). Fallback: the
  first observe-test or stop of the session speaks it. `off` is silent — it is the
  deliberate rest state, set by `/end-phase`, and a line in every between-phase session
  is the noise this batch exists to remove. An absent file is spoken once in the same
  slot, because it is the one state nobody chose: `no SDLC state file — guards active by
  default; /sdlc status`.

The skill-activation ledger is untouched: logging-only, cheap, read by the retro, and
not a thing anyone has reported as firing. The impact adapter, the cosmetic classifier
and the close-out checker are command steps or callees, not hooks, and need no rule.

### 89.5 `/sdlc` and the helper it wraps

A kit-owned, verbatim, placeholder-free helper — `templates/sdlc-state.template.py` →
`.github/hooks/sdlc-state.py`, both CLIs, the `sdlc-impact.py` pattern exactly: python
because the daily commands already invoke it from whatever shell the session has,
`.github/hooks/` because that is where the kit's command-step scripts live. It owns the
format, the git-directory resolution, the log, and the status composition:

```
python .github/hooks/sdlc-state.py status
python .github/hooks/sdlc-state.py set <state> [--phase NN] [--slice Sn] [--by <cmd>]
python .github/hooks/sdlc-state.py pause "<reason>"
python .github/hooks/sdlc-state.py resume
python .github/hooks/sdlc-state.py off
```

`status` prints one block: the state and its keys, the derived TDD leg, whether deny is
armed, and the index's Phase line beside it — `index: BUILD Phase 12 / state: off` is a
disagreement the owner should see. `resume` with no saved `stage:` (a fresh clone) reads
the index's Phase line and sets `phase` or `off` from it, saying which. `off` while the
file says an arc is in flight asks once before writing. Fail direction: **closed** — it
is a command step, so its own error is printed and quoted, never swallowed (§46.3).

`commands/sdlc.md` → `/sdlc status | pause <reason> | resume | off` is the typed entry
point, one screen long, a thin wrapper that runs the helper and reports its block per
the hand-back standard. Writing the file by hand is sanctioned and documented — it is
plain text in a known place — the command is the convenience and the logger.

*(Superseded 2026-10-24 by §91: any caller may, with a reason, logged with who asked.)*
**Pausing is an owner act.** The guards are a cooperative backstop a session can already
edit around, and the deny message itself names the licence path; a pause is no wider a
door than that, but it must not become the model's answer to a denial. One bullet in
`CLAUDE.template.md` *Always-Active Rules*: a session never pauses or turns the state
off on its own — a denied write takes the TDD path or declares a licence; `/sdlc pause`
is typed by the owner. Every transition carries `by:`, so a retro can read who paused.

### 89.6 Daily-command touchpoints — one line each

- `/plan-phase` step 1: `set phase --by plan-phase` (`stage: planning`); step 6, on
  approval, after the branch: `set phase --phase NN`.
- `/next-slice` step 3, after the branch is settled, beside `record-base`: `set slice
  --phase NN --slice Sn`.
- `/end-slice` step 3, with the licence: `set close-out`. Step 10, after the push: `set
  phase`. **Step 1 reads before it writes:** quote the state found. `paused` or `off`
  during a slice is reported, never refused — the close-out proceeds — and the hand-back
  carries the count of `paused: unguarded production write` lines in the slice's window
  (from `sdlc-state.log`'s pause intervals against `guard.log`). Zero is the expected
  answer; a nonzero count is the forgotten-pause finding, stated beside the RED record.
- `/end-phase` step 1: `set phase-end`; step 7, after the docs commit: `set off`. The
  reconcile pass gains one row, `recorded <index Phase line> / measured <state>` — the
  state file is the enforcing artifact for "the process is in force", the index is its
  record, and invariant 14 says the two are read together.
- Every daily command that finds `paused` says so in one line and writes its own state;
  resuming by doing the next step is the normal path, `/sdlc resume` is for returning
  to the same stage without a command boundary.

`SDLC.template.md` carries the canonical statement under *Shape* (the states, the file,
the hand-edit sanction, the owner-act rule) with the commands pointing at it — invariant
2 — and `GATE_RECIPES.md`'s guard section records the hook rule and its negative cases.

### 89.7 Fail directions, stated per §46.3/§52.3

The hook bodies fail **open toward guarding**: an unreadable or malformed state file is
treated as absent (guard, speak once). The helper fails **closed**. A state the hooks do
not recognize is guarded, so a typo in a hand edit costs a spoken line, never a silent
disarm — the direction every lesson since 0.16.0 points.

### 89.8 Setup, update, and the adoption seam

- **Setup** installs the helper verbatim (New mode step 5's list and the Existing-mode
  mirror), writes the initial state — `off` in New mode; in Existing mode `off` when the
  index says between phases, `phase` or `slice` when it says BUILD mid-feature, confirmed
  at the round where the index status is — and records nothing in *Records*: the state
  is always installed, never an offer, and carries no project value. No new placeholder.
- **Update** adds the helper as a kit-owned row (`sdlc-update.md`'s table, the README's
  mirror, COPILOT.md's mapping) and writes the initial state the same way, from the
  index. **The four hook bodies are project-owned** (never overwritten), so the stand-down
  arrives only through the re-derive walk-through — the 0.36.0 precedent ("both TDD-guard
  dialects change twice, and both arrive only through the walk-through"). The 0.39.0
  note says so, names the diff, and says what an adopter who declines keeps: guards that
  fire as today, with a state file nothing reads.
- The adopters are all between phases (standing clocks, 2026-10-23); their first state is
  `off`, and the first measurement of the control is their next between-phase session.

### 89.9 Proofs

- `tools/sdlc-state-check.py`, new: the helper's transitions, `status` composition
  against a fixture `.git/sdlc-tdd/` and index, worktree resolution, the log, the
  `off`-while-in-flight confirmation, and mutations (a `set` that does not log; a
  `resume` that ignores `stage:`).
- `tools/tdd-guard-claude-check.py`, `tools/tdd-guard-check.py`, `tools/gate-hook-check.py`
  each gain the same four cases — absent guards, `off` stands down silently, `paused`
  stands down and logs the unguarded write, unknown word guards — and two mutations
  each: the stand-down removed (every `off` case must fail) and the stand-down widened to
  absent (the absent case must fail). The Copilot gate proof gains the same four.
- Invariant 13's ledger gains the entries; invariant 16's reach note is written in
  advance, honestly: the stand-down's trigger **is** ordinary operation — every
  between-phase session produces it — so the question is inverted here, and the catch is
  a stand-down that provably replaced a denial or a licence (89.11).
- `/kit-check` reading passes: the states table against the five commands that write
  them (one source, the SDLC template), the install list against both READMEs and
  COPILOT.md, the 0.39.0 note against the walk-through.

### 89.10 Cost named up front

New: `templates/sdlc-state.template.py`, `commands/sdlc.md`, `tools/sdlc-state-check.py`.
Edited: the four hook templates (about ten lines each); `plan-phase.md`, `next-slice.md`,
`end-phase.md` (one line per touchpoint), `end-slice.md` (two lines plus the step-1
read); `SDLC.template.md` (*Shape*, *Phase end* step 7 reconcile row);
`CLAUDE.template.md` (one rule); `GATE_RECIPES.md`; `sdlc-setup.md` (install, initial
write, exit list unchanged); `sdlc-update.md` (table row, 0.39.0 note, walk-through
diff); both READMEs (file trees, the command table gains `/sdlc`); `COPILOT.md` (two
mapping rows — the command is the eighth, the helper another verbatim file);
`KIT_INVARIANTS.md` (13, 16); the three proof suites; `MANIFEST.sha256`, `VERSION`. Two
sessions: build with proofs, then `/kit-check` and the release. Ships alone as 0.39.0 —
it adds a rule, so a clock refresh is owed at release (standing clocks preamble).

### 89.11 Value criterion and clock, pre-registered

**Baseline:** the TFit window above — 23 denials, 77 licensed writes, 13 spoken notices
in 13 sessions with no arc in flight. **Criterion, read at the next reading after every
adopter has taken 0.39.0:** in sessions whose state was `off` or `paused`, zero denials,
zero licences and zero spoken guard notices (the control working), **and** the
`sdlc-state.log` shows the state moved by the daily commands without a hand edit over at
least one whole arc (the bookkeeping not becoming its own friction). The confirmed catch
for the §16 regime is a `paused:` or stand-down window in `guard.log` that covers a
write the previous release would have denied or charged — read mechanically from the
logs, no retro needed. The counter-check is 89.6's count: a nonzero
unguarded-while-paused count at any slice close is a finding against the design, not
the adopter, and two such findings reopen this section. Two arcs with the bookkeeping
hand-edited more often than command-written → the commands' touchpoints are wrong and
are redesigned, not the state.

### 89.12 Considered and held, so neither is rediscovered

- **State derived from the branch** (on the main branch → off). Hotfix branches, arc
  branches between slices and a slice's own branch all break it; explicit wins.
- **A `SessionStart` hook that prints the status.** The natural home for the
  once-per-session line, but it adds a hook block to project-owned settings, and Copilot
  runs that event's bash command in PowerShell, where it is dead (SDLC template,
  *Architecture impact view*). The guard's new-session slot already exists on both
  dialects. Revisit if P1 fails and the fallback reads late.
- **Absent means off.** The friendlier default and the one the 0.16.0 lesson forbids: it
  disarms every guard on every fresh clone silently.
- **Committing the state under `spec/`.** The index already is the committed record;
  the state is a per-clone fact, and a `paused` committed to a branch is a lie in every
  other checkout.

### 89.13 Owner decisions owed before the build

- **(a) Does the edit-time gate hook obey the state too?** Yes (recommended — it is the
  second-most reported seam, #14/#15/#17, and the end-slice gate plus CI are the
  authoritative checks either way), or guards only, with lint-on-edit always on.
- **(b) Where `phase` begins.** At `/plan-phase` step 1 with `stage: planning`, as the
  owner put it (recommended — `/sdlc status` says "planning" during the interview, at the
  cost of a stale `phase` if planning is abandoned, which `/sdlc off` clears), or at step
  6 on approval, one write instead of two.
- **(c) The paused form.** Stand down, log the unguarded production writes, speak once
  per session (recommended — the forgotten pause stays visible at the close), or fully
  silent.
- **(d) The command's name.** `/sdlc` with verbs (recommended — reads as the kit itself,
  and the kit-level commands are already `sdlc-*`), or `/sdlc-state`.
- **(e) Absent means on,** spoken once (recommended, 89.2), or absent means on and
  silent.

### 89.14 Ruled 2026-10-24 — all five as recommended

- **(a) Gate hook — RULED: obeys the state.** All four hook bodies carry the rule.
- **(b) Begin — RULED: `/plan-phase` step 1**, `stage: planning`; step 6 rewrites it
  with `phase: NN`.
- **(c) Paused — RULED: stand down, log the unguarded production writes, speak once per
  session.**
- **(d) Name — RULED: `/sdlc`**, file `commands/sdlc.md`, Copilot package
  `.github/skills/sdlc/SKILL.md`.
- **(e) Absent — RULED: on, spoken once per session.**

Nothing else is open; the build can start. The owner is handing the build to a
different session, so 89.15 is the brief for it — file by file, with the anchors as the
tree stands at 0.38.1 — and §89.1–§89.13 is the design it must not depart from.

### 89.15 Build brief — read this, then §89.2–§89.9, then the files it names

**Ground rules for the implementer.** The design is ruled; do not re-litigate it or
widen it. Where this brief and §89.2–§89.9 disagree, the design sections win and the
disagreement is reported. Hard-wrap prose near 90 columns. Commands state no project
facts (invariant 1). `SDLC.template.md` is written first and the commands point at it
(invariant 2). Run every proof suite named below and quote its last line; a suite not
run is reported as not run. Finish with `/kit-check`. Do not release: stop after the
pre-release `/kit-check` with the tree uncommitted and hand back.

**1. The helper — `templates/sdlc-state.template.py` (new, verbatim, zero `{{`).**
Model it on `templates/sdlc-impact.template.py`: a header stating purpose, fail
direction (closed), and that it is a command step and not a hook. Resolve the git
directory exactly as `tdd-guard-claude.template.py`'s `git_dir()` does (a `.git` file
names a worktree's directory). Files: `<git-dir>/sdlc-state`, `<git-dir>/sdlc-state.log`.
Modes, all printing one block and exiting 0, or an error line and exit 2:
- `status` — the state word and its keys; the derived TDD leg from `<git-dir>/sdlc-tdd/`
  (`close-out-license` present → CLOSE-OUT; else `refactor-license` → REFACTOR; else
  `red-observed` newer than `last-test-edit` and newer than `green-observed` → RED; else
  `green-observed` present → GREEN; else `none observed this session`); `deny: armed` or
  `logging` from `sdlc-tdd/deny-enabled`; the first bold line of `spec/PROJECT_INDEX.md`'s
  *Phase* section as `index:`; and `absent — guards active by default` when the file is
  missing.
- `set <word> [--phase NN] [--slice Sn] [--by <name>] [--reason <text>]` — words
  accepted: `off phase slice close-out phase-end paused`; anything else is exit 2.
  Rewrites the file whole (word, then keys, then `since:` in UTC `%Y-%m-%dT%H:%MZ`) and
  appends `<since> <old-or-absent> -> <new> <by> — <reason>` to the log.
- `pause <reason…>` — requires a reason (exit 2 without); saves the current word as
  `stage:` (an absent file saves `stage: phase`), keeps `phase:`/`slice:`, writes
  `paused`. Pausing an `off` state is exit 2 with one line: nothing is in flight.
- `resume` — restores `stage:`; with no `stage:` reads the index's Phase line: `BUILD`
  or `STABILIZATION` with a phase in flight → `phase`, `between phases` or
  `PRE-PHASE-1` → `off`, and says which it chose and why.
- `off` — when the current word is anything but `off` or `paused`-over-`off`, print
  `an arc is in flight (<word>, phase <NN>): pass --force to turn the state off, or
  /sdlc pause <reason>` and exit 2; with `--force`, or from `off`/absent, write it.
UTF-8 on every open (the 84.8 lesson). No `__pycache__`: run with `-B` or set
`sys.dont_write_bytecode`.

**2. The hook rule — four templates.** Insert the same logic in each; keep every
existing proof case true.
- `templates/tdd-guard-claude.template.py`: after the new-session block ends (today
  line 453, `log("new session …")`) and before `TOOL_INPUT = …` (line 455). Read
  `os.path.join(GD, "sdlc-state")`'s first line, stripped, lowercased; unreadable or
  missing → `absent`. If the word is `off` or `paused`: when this call is the one that
  opened the session (`SID != prev`) and the word is `paused`, speak §89.4's sentence
  (reason and since from the file's keys) — PreToolUse via
  `hookSpecificOutput.additionalContext` **after probe P1 confirms delivery**; otherwise
  speak it from `observe-test`/`stop-check` only. Then, for `pre-write` with `paused` and
  a path that `is_code()` and is not a test, `log("paused: unguarded production write:
  %s" % rel)`. Then `sys.exit(0)`. For `absent` on a new session, speak §89.4's absent
  sentence in the same slot. Nothing else changes; `deny-enabled` is not consulted.
- `templates/tdd-guard.template.sh`: the same, after the session block (today lines
  359–364) and before `case "$MODE"` (line 396). Read with
  `IFS= read -r st < "$GD/sdlc-state"`, lowercase with the existing `tr` idiom once.
  Speak through `emit_context`. The paused log line for pre-write needs the path
  classification, which lives inside `case pre-write`; so set a flag here and, inside
  pre-write, after the exempt/test checks and before the licence checks, log and
  `exit 0` when the flag is set. Simpler is fine if it keeps the log line.
- `templates/claude-gate.template.sh`: right after `i=$(cat)` (line 38), before the
  parser search: `[ -d .git ] && f=.git/sdlc-state || f=$(sed -n 's/^gitdir:[[:space:]]*//p' .git 2>/dev/null | tr -d '\r')/sdlc-state`;
  `IFS= read -r st < "$f" 2>/dev/null`; `case $st in [Oo][Ff][Ff]|[Pp][Aa][Uu][Ss][Ee][Dd]) exit 0 ;; esac`.
  The launcher has already `cd`'d to the repository root (settings template), so `.git`
  is in the cwd. No output, no log — the gate hook has none.
- `templates/copilot-hook.template.sh`: the same three lines after `IN=$(cat)` (line
  30); `"cwd": "."` puts `.git` in the cwd.
Document the rule in each header in two sentences, naming §89 and the negative cases.

**3. The command — `commands/sdlc.md` (new).** Title `# SDLC`; one paragraph: what the
state is and that `spec/SDLC.md` *Shape* is the canonical statement; prime directive:
**pausing and turning off are owner acts — never run `pause` or `off` to get past a
denied write**; *How to use*: `/sdlc status`, `/sdlc pause <reason>`, `/sdlc resume`,
`/sdlc off`; *Workflow*: run `python .github/hooks/sdlc-state.py <verb> …` from the
repository root, quote its block verbatim, and on `status` say in one line whether the
index and the state agree. Under a screen long.

**4. The daily commands — one line each, exact places.**
- `commands/plan-phase.md` step 1 *Orient*: first bullet — run `python
  .github/hooks/sdlc-state.py set phase --by plan-phase` (`stage: planning`; the helper
  writes it when `--phase` is absent). Step 6, after "create `feat/phase-NN-<slug>`":
  `set phase --phase NN --by plan-phase`.
- `commands/next-slice.md` step 3, the `record-base` bullet: add `python
  .github/hooks/sdlc-state.py set slice --phase NN --slice Sn --by next-slice` in the
  same bullet, before `record-base`.
- `commands/end-slice.md` step 1: a new first bullet — run `status`, quote it; if it
  reads `paused` or `off`, say so, count `paused: unguarded production write` lines in
  `.git/sdlc-tdd/guard.log` since the slice's base commit time, and carry the count to
  step 10; proceed either way. Step 3: `set close-out --by end-slice` beside the licence.
  Step 10, after `git push`: `set phase --by end-slice`, and the hand-back's detail
  carries the step-1 count (`unguarded while paused: 0` is the expected line).
- `commands/end-phase.md` step 1: `set phase-end --by end-phase`. Step 7: the
  reconcile pass's subject list gains subject 5, `the SDLC state`: `recorded <index Phase
  line> / measured <state word>`; after the docs commit bullet: `set off --by end-phase`.

**5. The canonical statement.** `templates/SDLC.template.md` *Shape*: a new paragraph
after the hotfix exception — **The SDLC state** — the file, the six words and their
meanings, which command writes each, that hand edits are sanctioned, the one hook rule,
the owner-act rule, and that `/sdlc status` composes it. *Phase end* step 7's reconcile
mirror gains the fifth subject. `templates/CLAUDE.template.md` *Always-Active Rules*:
one bullet — `/sdlc pause` and `/sdlc off` are the owner's; a denied write takes the TDD
path or declares a licence, never the state. `reference/GATE_RECIPES.md`, the guards
section: one paragraph on the stand-down and its negative cases.

**6. Setup and update.** `commands/sdlc-setup.md` New mode step 5's list: `sdlc.md`
joins the commands (eight now — fix every "seven" in the kit: `sdlc-setup.md`,
`sdlc-update.md`, both READMEs, `COPILOT.md`, the root `CLAUDE.md`); step 6's
verbatim block beside the impact adapter: `sdlc-state.template.py` →
`.github/hooks/sdlc-state.py`, then `set off --by sdlc-setup` (New mode) or the
Existing-mode word confirmed with the index status. `commands/sdlc-update.md`: table
row for the helper (kit-owned, verbatim, from 0.39.0); step 5 note for 0.39.0 — the
helper and command arrive by copy, the initial state is written from the index with the
owner's confirmation, and **the four hook bodies are project-owned, so the stand-down is
a walk-through diff** (point at 0.36.0's note for the shape). Root `README.md` *Updating
an adopted project* must say the same. `reference/COPILOT.md` mapping: the command row's
count and a row for the helper.

**7. Trees and ledgers.** Both READMEs' file trees (`commands/sdlc.md`,
`templates/sdlc-state.template.py`, `tools/sdlc-state-check.py`); the root README's
daily-loop table gains `/sdlc`; `KIT_INVARIANTS.md` 13 (the four stand-down cases and
the helper's suite) and 16 (89.9's inverted reach note); `sdlc-kit/MANIFEST.sha256`
regenerated (text-mode hashing — the `*` and `\` prefix traps are in the kit's memory
and in `sdlc-update.md`); `sdlc-kit/VERSION` → 0.39.0.

**8. Proofs.** `tools/sdlc-state-check.py` (new, the shape of `tools/impact-check.py`):
a temp repo per case, every mode, the worktree form, the `--force` refusal, `resume`
from the index, and a `MUTATIONS` list applied to a copy of the template with the unit
pass required to catch each. The three existing suites gain the four cases of §89.9 and
the two mutations each — in `tools/tdd-guard-claude-check.py` and `tools/tdd-guard-check.py`
the cases write `sdlc-state` into the bench's `.git/` before the `write()` call and
assert no deny, no state file created, and the `paused:` log line; in
`tools/gate-hook-check.py` both suites (`copilot_suite`, `claude_suite`) assert exit 0
with empty output on `off` and `paused` and the ordinary result on absent. Run each
suite alone, `tdd-guard-check.py` first (they are memory-hungry on this machine).

**9. Probe P1, before step 2's speak path is wired.** In a scratch repo with the
instantiated Claude guard, set `paused`, make one edit, and read whether the PreToolUse
`additionalContext` reaches the transcript on the installed Claude Code build; record
the build number and the answer in §89.16. If it does not, the paused sentence is spoken
from `observe-test` and `stop-check` only, and §89.4 is annotated.

**10. Hand back** with: the suites' last lines, the `/kit-check` findings and their
fixes, the P1 result, `git status --short`, and anything in this brief that turned out
to be wrong against the tree — reported, not silently adapted.

### 89.16 Build record — 2026-10-24, built uncommitted for 0.39.0, not released

**Probe P1 — answered: yes.** Claude Code 2.1.310, scratch repo with the instantiated
Claude guard and `paused` written to `.git/sdlc-state`: one `Write` through `claude -p`
(`--permission-mode acceptEdits`, haiku). The model quoted the notice back —
`SDLC paused since 2026-10-24T15:00Z (probe P1 marker ZEBRA-7741) - the kit's hooks are
standing down; /sdlc resume re-enters slice.` — from the PreToolUse hook, the write went
through, and `guard.log` held `paused: unguarded production write: hello.py`. So
`PRETOOL_SPEAKS = True` in `tdd-guard-claude.template.py` and §89.4 needs no annotation
for the Claude dialect.

**Where the build departs from §89.15, each reported rather than adapted silently:**
- **Speaking is once per session by marker, not by `SID != prev`.** A `state-spoken` file
  in `sdlc-tdd/`, cleared with the rest of a new session's state. The new-session test
  could not carry it: a first call that is not a speaking seat consumed the session
  change, and a deny on the same call dropped the notice for good. The Claude guard
  merges the notice into the call's own `hookSpecificOutput` (a deny carries it as
  `additionalContext`) and emits it alone at exit otherwise; the shell guard does the same
  through `emit_context` and an EXIT trap.
- **The Copilot dialect speaks from `observe-test` only.** Its PreToolUse
  `additionalContext` is unmeasured, and the brief's "emit_context" is the one measured
  seat. `stop-check` is not a speaking seat in either dialect: its output form is a
  block, and a notice there would be a refusal.
- **The proof benches default to a `slice` state file.** Without one every pre-existing
  case would hear the absent notice. The four new cases per suite remove or replace it.
- **`tools/gate-hook-check.py` had no mutation pass;** it gained `state_proof()`, the
  stand-down cases on both bodies plus the two mutations each, run outside the six
  suite × parser jobs.
- **A defect found by the proof, fixed in the template:** `IFS= read -r st < "$f"
  2>/dev/null` leaked a "No such file" line on stderr when `.git` was absent; the
  redirection order is now `2>/dev/null < "$f"`. Eleven pre-existing gate cases caught it.
- **The helper prints UTF-8.** A Windows console's code page crashed `status` on an index
  line holding a character outside it; found by the helper's own suite.
- **The template's reconcile is *Phase end* step 6, the command's is step 7;** the fifth
  subject is added to both. `/kit-check` and invariant 13 list ten suites, not nine.
- **`/kit-check` found two defects of mine in the update mirrors:** a line continuation
  eaten in both copies of the classification loop's pathspec (`sdlc-update.md`,
  `README.md`), and the denominator sentence and the 0.34.0 verbatim list in
  `sdlc-update.md` that did not name `sdlc-state.py`. Fixed; manifest regenerated.
- **Bare plan numbers (`89.4`, `89.6`) sit in four shipped hook comments,** following
  the existing `84.8` precedent; an adopter cannot resolve them. Left as is.

### 89.17 Released 2026-10-24 — v0.39.0, and the manifest trap's fifth recurrence

Built as 3bc7451 (every proof green the same afternoon: sdlc-state-check 36/10,
tdd-guard-claude-check 115/55, tdd-guard-check 148 + 138 unit cases and 61/61
mutations, gate-hook-check, shipped-lint, rederive), the CHANGELOG entry as 71f5c47,
tag `v0.39.0`. The first workflow run (40128452416) failed its "manifest covers every
file" check for every file: the manifest regenerated after the last template edit had
been written by `sha256sum` with filenames as arguments, which on MSYS is binary mode -
`hash *path` - and local `sha256sum -c` accepts that format, so "verifies" proved nothing
about it. 6231fda regenerates with `--text` and runs the workflow's own `cut -d' ' -f3-`
round-trip locally; the tag was re-pointed before any release object existed, run
40128665224 passed, and the archive was verified from the download (both checksums,
VERSION, 45/45, the new files). The trap's memory note gains the check that catches it.
Owed: the three adopter updates to 0.39.0, and 0.40.0's release behind them (§90).

## 90. SPEED — the proof suite told the time and shed its forks: owner-directed
## 2026-10-24, built and measured the same day, for 0.40.0

### 90.1 What the owner asked, in their words

Watching `tools/tdd-guard-check.py` run its last seven mutations for 0.39.0 with
nothing on the screen: *"make a note to improve this testing suite. We need logs with
timestamps and an evaluation of how to improve performance without sacrificing coverage
and accuracy"*, then *"These tests are extremely costly. Let's look at best practices for
test optimization"*, and on the options: *"let's address 1, 2 and 3. We can consider all
the in progress work as part of a 0.40.0 branch"*, with the suite edits as a separate
commit after 0.39.0's. Accuracy is the constraint the owner named first; every change
below is argued against it before it is argued for speed.

### 90.2 Measured before anything changed

- A full unit pass: 183 s, of which 168 s is 171 guard calls at 0.7–1.0 s each. The five
  1.1 s mtime sleeps total 5.5 s and are not the cost.
- One guard call: ~18 fork events — 10 execs (`tr` ×5, `cat`, `python`, `mkdir`,
  `touch`, `date`) and ~8 `$(...)` subshells — at ~30 ms each on Windows `sh` (a bare
  subshell 66 ms against 37 ms for `sh -c true`; a `printf | tr` 84 ms).
- A mutation, solo, pays the whole prefix of guard calls up to its first failing check:
  33–161 s on an 8-mutation sample, mean 79 s; 61 of them is ~80 min of work. Eight
  workers run 3.3× faster than one (four: 2.8×), each ~30 % slower under contention —
  so the ~29 min at `TDDGUARD_JOBS=4` that /kit-check recorded after 0.35.0.
- The run printed no times: the last-seven run could not say how long one mutation took.

### 90.3 The three items ruled, and the one held

1. **Mutant targeting** — run first the tests that execute the mutated lines (what PIT,
   Stryker and mutmut do). 2. **The guard's fork cut** — the per-call string work moves
   into the parser invocation that already happens. 3. **The worker count**, measured
   rather than asserted. Held, by recommendation: result caching or impact skipping,
   which turns a run into a derived statement — exactly what invariant 13 forbids.

### 90.4 Targeting, and why it cannot cost accuracy

`unit()` stays one linear scenario — the readable shape for a proof. It is marked into
47 segments at the points where it already starts over (a `reset_state()` or a fresh
Bench); a `seg()` marker that is not selected flips the benches into no-ops (no guard
call, no check), so the full-suite order and text are untouched and the unit pass runs
exactly as before. During that unit pass every guard call is traced (`sh -x`, `PS4`
naming the line and `$0`; `SHELLOPTS=xtrace` carries it through a launcher into the
guard it starts), giving per-segment line coverage. A mutation's changed lines (a
line diff, each line mapped to the command that owns it, since a change inside the
parser's quoted source or a heredoc body is a change to the line that opens it) select
the covering segments, which run first in suite order; if none fails, the whole suite
runs, as before. So a mutation is caught only by a real failing check and reported
survived only after the whole suite — targeting can find the failing check sooner,
never miss one. The trace never names a `case` pattern or a keyword; a changed line
nobody traced is charged to its nearest traced neighbours on either side (the arm's
body, the command before the construct). Without that rule the two compound-command
mutations fell to the full suite; with it, none of the 62 does.

Alone, targeting bought little: 790.9 s end to end against the ~29 min on record
(61/61 caught, 4053 s of work, mean 66 s), because the guard is one script whose
pre-write and observe arms are executed by nearly every segment — a mutation selects
20–46 of 47 and walks them in order until the one whose assertion depends on it. The
sample, solo: 480 s against 629 s, −24 %. The lever that remained was the cost per
segment.

### 90.5 The fork cut

What the guard did per call with a pipeline each, the JSON parser now does in the one
invocation that runs anyway: the UTC timestamp (field 6), the command with its quoted
arguments blanked (7), its first three words lowercased after any `env`/`NAME=value`
prefix (8), the three candidate roots lowercased (9–11; built before the parser and
handed to it through the environment) and, per path, the reported form, the slashed
form and that lowercased (12+, three lines each). The parser reads the payload from the
shell's own stdin — no `$(cat)`, no `printf | jr` — and in pre-write keeps a copy for
the cosmetic classifier (`$S/.payload`, emptied by the exit trap). The emitters hand
their message to the parser through the environment instead of a pipe. `mkdir` runs
only when the directory is missing, markers are written by `: >`, the state word forks
`tr` only for a form the file is not written in, the survival count is `read`, and the
other-case root fallback strips by a `?` pattern instead of `printf | cut`. `jr`'s
`tr -d '\r'` goes: both parsers write LF bytes, and a new mutation ends the parser's
lines with CRLF to prove the cases see a CR. Left forked on purpose: the stop-check
detector's git calls (0.55 s a stop, by design since 0.36.0), the cosmetic classifier's
call and the licence file's first line (rare paths).

Measured, both dialects: pre-write 0.75 s → 0.21 s, a shell command that is not a test
run 0.18–0.21 s, a RED 0.27 s. `sh -n` clean; seven mutations re-anchored to the moved
text and none stale.

### 90.6 What the proof found

- **A survivor that was the environment's, not the guard's.** Under the fork cut the
  mutation dropping the second root candidate (`pwd -W`'s flavour) was no longer caught.
  Git Bash's MSYS layer rewrites a POSIX-looking environment value (`/c/Users/...`)
  into `C:/Users/...` on the way into a native python or node, so the first candidate
  reached the parser already in the Windows flavour and covered for the second. The
  guard behaved correctly on every route; the proof of the second candidate had become
  vacuous on this host — invariant 15's shape, the process silent about the environment
  it runs in. The template now excludes the three roots from that rewriting
  (`MSYS2_ENV_CONV_EXCL=SDLC_C`, the roots only: the payload path must keep being
  rewritten, since the parser that opens it is native), and the mutation is caught by
  24b again.
- **Two defects of mine, both caught by running, neither by reading:** a patch that
  misplaced the segment-registration lines, so one full run had no coverage and
  targeted nothing (the run's own `coverage: 0 segments` line said so); and the trace
  regex that keyed on `${0##*/}`, which strips forward slashes only — the Bench hands
  the guard a backslashed path — so coverage was empty until the test became "any script
  that is not the bare `sh` a launcher runs as".
- **Both heredoc traps from 0.39.0 recurred** (backslash escapes halved in a heredoc'd
  python script; a raw-string regex double-escaped): the patch scripts went through the
  Write tool instead.

### 90.7 Results — 2026-10-24, the combined suite

| | before | targeting alone | targeting + fork cut |
|---|---|---|---|
| unit passes (both dialects, concurrent) | 182 s | 182 s | 74 s |
| mutation work (sum over mutations) | ~80 min solo | 4053 s | 1324 s |
| mean per mutation, 8 workers | — | 66 s | 21 s |
| needed the full suite | — | 2 | 0 |
| end to end, `TDDGUARD_JOBS=8` | ~29 min at 4 | 790.9 s | **278.6 s** |

Sixteen workers: 288.2 s (mean 39 s a mutation — they queue on forks); four: 407.2 s
(mean 18 s). Eight is the knee and stays the default. Lazy fixtures
(the worktree and detector repositories built only for segments that run) took a
targeted run's floor from ~4.5 s to ~1.7 s. Every progress line now carries the wall
clock and elapsed time, each mutation its own duration and how it was aimed, and the
pass ends with a work/mean line; the mtime sleeps are `os.utime` backdating. 148 + 138
unit cases, 62 mutations, OK, exit 0, on every run above — and on the run from the
branch tree after the port, the on-record one: 290.2 s, 62/62, none needing the full suite.

### 90.8 Held, named so they are not rediscovered

- **Killer-first ordering.** Coverage says which segments *execute* a changed line, not
  which assertion *depends* on it; a hints file recording which check caught each
  mutation last time would put that segment first and take the mutation pass from
  ~3.4 min to about one. It cannot change a verdict — order only — but it is persisted
  state the suite reads, and whether that belongs in `tools/` is the owner's call.
- **A segment-parallel unit pass** falls out of the same markers (segments are
  independent by construction) and would take the 74 s to ~20 s.
- **Stop-check's 0.55 s** is the outside-writes detector's git calls, not forks.
- **Antivirus scanning of process creation** is the usual reason a Windows fork costs
  30 ms; an exclusion for the temp bench directory and Git's `usr/bin` is a machine
  setting, measurable, not a kit change.

### 90.9 What ships and what is owed

Ships in 0.40.0: `templates/tdd-guard.template.sh` (adoption-only; reaches adopters
through `/sdlc-update`'s walk-through, whose 0.40.0 note says what they may notice)
and `tools/tdd-guard-check.py`, with `/kit-check`'s cost paragraph and the CHANGELOG
entry. The Claude dialect is untouched. 0.39.0 released 2026-10-24 (§89.17); owed: its
three adopter updates, then 0.40.0's release.

## 91. The state is any caller's switch — §89.5's "owner act" reversed on the owner's
## field reading, 2026-10-24, built for 0.40.0

### 91.1 The ruling, in the owner's words

*"I want to make a change to the decision: 'pause and off are owner acts — never a
session's answer to a denial'. I want agents/harnesses to be able to call to invoke
these states. I have witnessed dozens of runs of my kit and sadly it is very challenging
to predict the type of work that needs to be done when working on a project. The
Agent/Harness is often in the best position to determine when it should be done. When
called by an agent/harness they should provide a reason for invoking the state so our
kit can log the state change and the reason for potential analysis."* Three
sub-rulings the same day, each as recommended: the deny message stays silent about pause
(the session learns the route from the Always-Active Rules and `/sdlc`, framed as work
that is not the slice's); `off` while an arc is in flight is open to every caller behind
the same speed bump, `--force` plus a reason; and the retro reads the log now.

### 91.2 What changes, and why it is the lineage rather than a retreat

§89.5 forbade; this attributes. Every prevention rule the kit has shipped since 0.5.0
has been measured eroding or evaded, and every confirmed catch has come from a log read
afterwards (§15, §87, invariant 16). So: `pause` and `off` require a reason from every
caller, the owner included; `--by` names the caller — `owner`, `agent`, `harness`, or a
command name — and the state log's line already carries it; an in-flight `off` keeps
the stage, phase and slice in the file as a pause does and appends `(in flight:
<stage>)` to its log line, and `on` — `resume` under the name that reads right after an
`off`, the owner's second ask the same day — restores it, or with no stage kept reads
the index's Phase line, so whoever paused or turned the state off can bring it back;
`/sdlc-retro` gains a reading of `sdlc-state.log` — pauses by caller, reasons verbatim,
durations, and the `paused: unguarded production write` lines under each — with the
finding named: a pause whose reason is a denied write, or slice work logged under a
pause. `/end-slice`'s unguarded-while-paused count (§89.6) is unchanged and stays the
per-slice check. The texts that stated the old rule — `/sdlc`'s directive,
`SDLC.template.md` *Shape*, `CLAUDE.template.md` *Always-Active Rules*, the helper's
docstring, the root README's command table — now state this one; the 0.40.0 update note
says to fold 0.40.0's bullet, not 0.39.0's (no adopter took 0.39.0, by the owner's
ruling the same day).

### 91.3 Proof and clock

`tools/sdlc-state-check.py`: `off` without a reason is exit 2 and writes nothing,
`--force` included; `--by agent` is recorded in the file and the log for pause and
resume; an in-flight `--force off` logs the stage it abandoned and the caller; one
mutation added, an `off` that needs no reason. §89.11's criterion stands with one
reading added: pauses `by: agent` per arc, and how many the retro finds against. Two
arcs in which agent pauses cover slice work the previous release would have denied
reopen the rule for that caller, not for all.

### 91.4 Released 2026-10-24 — v0.40.0, the workflow green on its first run

The branch's three commits (bdf42da §90, d9388e6 and 97ad9e1 §91) plus the release
commit 7e54271, fast-forwarded onto main; tag `v0.40.0`, run 40132209871 green first
time, the archive verified from the download (both checksums, VERSION, 45/45). The
manifest was written by `printf` over committed content with `sha256sum --text`, and
the workflow's four gates were run locally before the tag, so the §89.17 trap did not
recur. The release `/kit-check` ran every suite, all exit 0: tdd-guard-check 148 + 138
unit cases and 62/62 mutations in 299 s, sdlc-state 12 mutations, tdd-guard-claude 55,
gate-hook, skill-ledger 18 cases, impact 48 / 58, close-out 28 + 7 / 17, rederive 8 / 7,
shipped-lint 4 files / 5, cosmetic 20 on typescript 5.9.3 and 6.0.3. Its reading passes
found what 7e54271 fixed: a "plan §91" pointer in an installed command, no 0.40.0
fold-marker row, command counts left at seven after `/sdlc` made eight, `/end-slice`
calling every paused write forgotten, the retro's caller count not marked claim-only nor
its log's clone named, and invariant 13's denominator missing 0.39.0 and 0.40.0. §91.3's
"one mutation added" was true of d9388e6; 97ad9e1 added the second. Held, pre-existing:
invariant 16's state row against setup's "nothing goes in *Records*". Owed: the three
adopter updates 0.38.0 → 0.40.0 at their between-phase windows; the §89.11 reading
starts there. Held for the owner: killer-first ordering (§90.8).

---

## 92. The gate hooks read the state word raw — a CR-ended `off` or `paused` is not
## honored: found by the TFit 0.40.0 update 2026-11-02, built and released 2026-11-02 as 0.40.1

### 92.1 What was found

The TFit update to 0.40.0 (tfit-qa-app#50) found it, and the tree confirms it. Both
shell gate templates — `templates/claude-gate.template.sh` (line 44) and
`templates/copilot-hook.template.sh` (line 36) — do `IFS= read -r st < "$f"` and then
`case $st in [Oo][Ff][Ff]|[Pp][Aa][Uu][Ss][Ee][Dd]) exit 0 ;; esac`. `read -r` keeps a
trailing CR, so a state file hand-edited in a CRLF editor holds `paused\r`, which the
`case` does not match. The two siblings already cope: `templates/tdd-guard.template.sh`
normalizes through `tr` (its comment names "a CR from a Windows editor"), and
`tdd-guard-claude.template.py` reads through `splitlines()` and `.strip()`.

### 92.2 Reach, and why it is small but real

`sdlc-state.py` writes LF, so only a hand edit reaches it. The failure direction is the
safe one: the gate hook checks as always, and the owner's pause or off is not honored by
that hook while the TDD guard honors it. The two hooks then disagree about one file. It
bites the Claude Code dialect as much as Copilot: `sdlc-gate-claude.sh` is built from
`claude-gate.template.sh`, so TFit and chainmail hold the affected body.

### 92.3 The shape of the fix

Strip a trailing CR from `st` in both gate templates with no new fork — the hook's
point (§89.4) is to stand down before the parser is spawned, and `tr` costs a fork. Add
the case to each hook's proof (`paused\r` and `off\r` both stand down), with one
mutation that removes the strip. Reaches adopters by `/sdlc-update`'s hook walk-through,
like every hook fix; the update note for the release names the two files.

### 92.4 Built

Both templates gain `st=${st%[[:cntrl:]]}` after the read: one trailing control character
off, a parameter expansion, no fork. `tools/gate-hook-check.py` gains three cases per
body (`off` and `paused` ended by CRLF stand down; `offx` still gates, so the strip
cannot widen the match) and one mutation that removes the strip; the suite exits 0 with
it caught on both bodies. The 0.40.1 update note
names `claude-gate.template.sh` and `copilot-hook.template.sh`. §89.11's reading still
waits on the adopters' first arcs under 0.40.0.

Released 2026-11-02 as 0.40.1 (CHANGELOG, the update note in `/sdlc-update` step 5,
the invariant 13 denominator in both places).

---

## 93. Issues #18–#20 triaged — the test-double finding is half premise, the shell-write
## detector is blind to the route it was built for, and one sequencing defect nobody
## filed — 2026-11-21, ruled the same day

Three issues from the first adopter, open and unread until now, verified against the tree
at 2e40711 (0.40.1):

| issue | filed | arc | kit | shape |
|---|---|---|---|---|
| #18 | 2026-10-29 | Phase 18 close | 0.38.0 | one finding, three suggested fixes |
| #19 | 2026-11-12 | Phase 27 retro | 0.40.1 | six findings — the twelfth field report |
| #20 | 2026-11-19 | Phase 30 retro | 0.40.1 | seven findings — the thirteenth |

#19 says its citations were read "at the time of writing" and names no kit version; the
adopter merged 0.40.1 on 2026-11-02, so both retros ran on the current release. Fourteen
findings, eleven distinct: #18 and #19 f1 are one finding (the test double), #19 f2 and
#20 f4 are one (shell writes), #19 f6 and #20 f3 are one (the graph-skip line).

**Their themes, and what the triage adds.** #19: *rules the agent must remember fail;
checks that run do not.* #20: *the defects that mattered lived outside any single diff* —
in a procedure, in a clause no slice owned, in a ruling made mid-arc. The triage
reproduces #19's theme inside the kit twice: the doubles question is a rule the reviewer
must remember, with no trigger and no evidence line, and the old-value search is a check
that runs **before** the write it is meant to check (93.4).

### 93.1 The verdicts

**A — the test double (#18, #19 f1). STANDS; the premise "no lens fires" is half false.**
- The kit already asks about doubles at every slice: `commands/end-slice.md` step 4,
  *Test doubles* ("Does any double in this slice omit a side effect or simplify the error
  surface of what it replaces?"), restated in `templates/SDLC.template.md` (the slice-loop
  review paragraph) and `templates/TESTING.template.md` (*When a double stands in*). §16
  ruled "the doubles lens stays".
- What is true: it is **not** in `reference/REVIEW_LENSES.md`, so it has no trigger and no
  `lenses:` verdict. P27 S1's `lenses: no lens triggered` was an accurate line, and no
  record anywhere says whether the doubles question was asked. Two arcs of evidence cannot
  tell *asked and clean* from *never asked* — the exact defect 0.29.0 fixed for the named
  lenses, left standing for this one.
- And its wording is too narrow for both defects. The P27 stub ignored a `[hidden]`
  ancestor; the P18 fake sorted names as text exactly as the code did. Neither omits a
  side effect, and only P18's fourth defect (the fake never returned exit 255) simplifies
  an error surface. The question asks what the double **drops**; both doubles failed on
  what their answers were **derived from** — the code's own assumption, not the real
  system's behavior. #18 names it: a double that re-implements the code's semantics agrees
  with the bug, and mutation testing has no mutant to kill.
- **Fix, re-aimed:** not a new lens beside the old question. Move the question into
  `REVIEW_LENSES.md` as a named lens — trigger: the slice added or changed a fake, stub,
  fixture or harness method standing in for a real dependency — widened with #19's
  question (name each behavior of the real thing the code under test depends on; show one
  test where the double and the real thing would disagree, or run it once against the real
  thing), and delete the untriggered bullet. One rule in, one out; the verdict lands on
  the `lenses:` line where a clock can read it. Three homes move together (step 4's
  trigger sentence, the SDLC template's copy, the mock policy's closing sentence).
- #18's second suggestion (one test past the next width boundary of any identifier the
  code orders or parses) belongs in the same mock-policy section. Its first (a
  `/plan-phase` prompt for data boundaries and platform differences) is a new sweep item
  with one arc of evidence: held to the ruling (93.5).

**B — shell writes to code (#19 f2, #20 f4). STANDS, and it reopens ruling 84.7(3)'s
"detection, not prevention" with a measurement.**
- The adopter's `.git/sdlc-tdd/guard.log` (read 2026-11-21, 20,219 lines) holds five
  `code changed outside the editor tools` blocks since 0.36.0. One falls in the P27 window
  (2026-11-12, after the last slice) and none in P30, against four self-reported shell
  writes in P27 and three in P30. **The detector saw one of seven.**
- Why, from `templates/tdd-guard-claude.template.py` `changed_outside`: it skips every
  path in `seen-writes`, and a pre-write through the editor adds the path. So a test
  written by heredoc and then touched once through Edit — #19's own words, "written by
  heredoc and only renamed through Edit" — is seen, and never reported. That is the
  commonest route, and the route the rule exists for: the shell-written test body then
  counts as an observed test edit.
- **Two fixes, different weights.** (1) Inside the standing ruling: at the editor's
  pre-write, a code file whose content already differs from its session-start blob and is
  not yet in `seen-writes` was changed outside the editor — say so then, before recording
  it as seen. No new hook, both dialects, proof cases in both guard suites. (2) The
  prevention both reports ask for — a pre-tool check on the shell tool — reverses 84.7(3)
  and is an enforcement feature: it takes the §31.10 ramp (probe, pre-registered criteria,
  logging trial, deny) and ships as an offer (§31.14). Its known costs, stated before any
  design: it classifies a command by its spelling, which is §84's own theme (`python -c`,
  a script file, and `git apply` all pass); a false denial blocks real work where hooks
  are meant to fail open; and it needs both dialects. #20 adds a fact worth measuring
  first: Claude Code's auto mode already refused these runs, so the hook's marginal catch
  is the population without auto mode.
- The adopter's owner ruled "block them" for that project on 2026-11-12. That is the same
  owner; the kit ruling is still owed because the ramp is.

**C — owner decisions routed to the backlog; ratified wording not checked (#19 f3).
STANDS as adherence for the first half, as a real gap for the second.**
- First half: `end-slice.md` step 4 already says an owner question halts and a spec
  conflict takes halt 3. The slice review labelled a finding "OWNER DECISION" and filed
  it. A second prose rule ("a backlog entry may not carry the marker") is the fix #19's
  own theme argues against, and the marker is the adopter's spelling, not a kit
  convention, so a grep in `docs-check` would observe a proxy.
- Second half: `skills/diff-review/SKILL.md` Axis A takes the slice's exit criteria as
  the intent and stops at the first source that exists. Its "spec conflict, CRITICAL"
  class therefore has **no step that loads the decisions** — a conflict is found only if
  the reviewer happens to read them. D14 ratified "100+", the slice built "N+", and the
  review was clean by construction. Same gap as D below.

**D — clauses no slice owns (#20 f2). STANDS, no collision.**
- `plan-phase.md`: "Behaviors map onto slices — no behavior left unassigned" is stated,
  never enumerated, and holds at item level. `next-slice.md` step 2 re-derives causes,
  numbers and methods; an interpretation the owner rules inside the slice is checked
  against nothing.
- Cost to weigh: a clause-level map at plan time grows the spec the same step tells the
  planner to keep lean. The cheaper leg closes C's second half as well: at slice end the
  Spec axis reads each decision and behavior the slice's row **cites**, quoted beside the
  built behavior. It would have caught D14 and F1 (S11 cited D18); it would not have
  caught F2 (S9 cited D16 and D17, never B8) — that one needs the plan-time enumeration.

**E — acceptance steps with side effects (#20 f1). STANDS, no collision.**
- The consequence sweep (`plan-phase.md` step 4; `SDLC.template.md` planning paragraph)
  scans behaviors and makes each hit name a verification. Nothing sweeps the
  verification. The rehearsal marked 35 items promoted in the real store because
  "point it at a copy" redirected one store of two.
- **It must be designed with #18's third suggestion, which pulls the other way.** #18
  wants `end-phase.md` step 3's real-data run made unconditional for any arc that reaches
  production state, and says a dry run is not the composed run. #20 f1 is what a real run
  costs when nobody asked what it writes. One rule serves both: every acceptance step and
  every named verification that runs a command answers *what does it write, and where,
  when run against real data — and does the redirection cover every store the command
  touches?* — at plan time, and again at step 3 before the run.

**F — the graph-skip line (#19 f6, #20 f3). STANDS, and the kit's own rule writes it.**
- `end-slice.md` step 9, *A stated skip counts too* (0.36.0, from the eleventh report):
  the third consecutive skip writes a friction line, and nothing ends the condition, so
  every later close writes another. Fifteen lines in P30, eight in P27, and at least ten
  more in P32 (the adopter's friction log, read today).
- A second gap under it: `refresh-check` prints `refresh needed … run /understand` at 394
  files behind, while the plugin itself demands a full update past its own threshold. The
  kit has no state for "an incremental can no longer do this", so the adopter improvised
  the owner routing the report describes.
- **Fix:** the stated-skip line is written once per reason per arc and names the owner
  action; later closes say one hand-back line and write nothing. `/end-phase`'s coverage
  step is where it is raised again.
- The larger fact is clock data, not a fix (93.6): the graph has sat at one commit since
  Phase 19.

**G — the smaller five.**
- **#19 f4, multi-home numbers. STANDS; the cause is 93.4, not a skipped hand search.**
  The report's fix (prefer a gate test where a number has several homes) is project-side
  advice worth one sentence in the SDLC template's *Coverage floor*.
- **#19 f5, the retro offer carries no evidence. STANDS, and it is the premise change
  §87.7 ruling 7 recorded, now measured:** seventeen closes declined the offer, the log
  holds 154 entries with 118 open. The fix is small and mechanical — the offer quotes the
  open count and the oldest open entry's date, both greppable from the log's prescribed
  shape. It reopens ruling 7 ("no rule change") on evidence the ruling did not have.
- **#20 f5, the ledger against the commit lines. STANDS for `verify:` only.** The
  `mutation-testing` half is closed by §70.7 ruling 4 (the inlined rules are the operative
  path; zero dispatches is the expected reading). For verification, step 6 names the skill
  and is silent on an inline run, and the `verify:` line does not say which ran: 3 of 16.
  Fix as filed: the line states `(change-verify)` or `(inline)`.
- **#20 f6, guard run counting. One of three parts is a fix, and not as filed.** "Accept
  the `N failed` summary line" collides with `reference/GATE_RECIPES.md`'s measured rule
  that the pattern is a marker the runner prints first, never its closing summary (both
  CLIs truncate long output). Measured here on pytest 9.0.3: `--tb=no` prints no
  `FAILURES` header, and prints `short test summary info` straight after the progress
  line; `--tb=line` keeps the `FAILURES` header and is nearly as short. So: add
  `short test summary info` as a third alternative in the pytest row, or have the recipe
  name `--tb=line` as the quiet form. The other two parts — a compound run is not counted,
  and a test edit after a red makes it stale — are the guard working as ruled; the second
  wants one sentence in `/next-slice` step 4.
- **#20 f7, duplicate backlog numbers mid-arc. STANDS.** `end-phase.md` step 7 runs
  `sort | uniq -d`; `end-slice.md` step 9, the step that mints the numbers, has only the
  read-the-maximum sentence. Two entries shared a number for 13 slices. Fix as filed.

### 93.2 What does not survive as filed

- #19 f1's "no lens fires" — a question exists; the gap is its wording and its record (A).
- #19 f3's first fix — a second prose rule for a rule that already exists (C).
- #20 f6's summary-line fix — against a measured recipe rule (G).
- #19's step-evidence row "TDD guard: blind to the shell writes" — the 0.36.0 detector is
  installed and armed there; it is blind to this **route**, which is the finding (B).
- #20 f5's mutation half — ruled expected in §70.7 (G).

### 93.3 Corroborated

Nothing here comes from a second adopter: ai-news and chainmail are on 0.38.0 and have
filed nothing since #17. The shell-write route was reported by chainmail in #16 and #17
before the detector existed; whether its detector sees more than one in seven is unread.

### 93.4 Found by the triage, not reported — the old-value search runs before the write

`end-phase.md` step 7 runs the reconcile pass **first**, old-value search included, and
says why: every later bullet reads a recorded number. The coverage-floor bullet then
**writes** — a new threshold when coverage rose, a new measured figure either way — and
asserts only that the *Records* row and the enforcing artifact agree. No search follows
that write. So the value that just became old is searched for at the **next** close.
#19 f4 shows it three times: the stale line was missed at the Phase 21, 24 and 26 closes
and found by the Phase 22, 25 and 27 closes, each one arc late. The red-baseline bullet
has the same shape. The report reads this as a hand search skipped; the sequence
guarantees it for a search run perfectly.

Fix: the search for a superseded value runs after the bullet that supersedes it — once,
as step 7's last act over every number this close changed, with the same empty-list pass.

### 93.5 Dispositions put to the owner

1. **Reports become files.** #19 and #20 are retros: by ruling 84.7(5)'s precedent they
   become `FIELD_REPORT_2026-11-12.md` and `FIELD_REPORT_2026-11-19.md`, generalized, with
   README rows and CLAUDE.md paragraphs. #18 is a single finding and stays an issue, as
   #11–#16 did. *Recommended.*
2. **One text batch, no new machinery:** A (the doubles lens moved, widened, the old
   bullet deleted, plus #18's boundary sentence), E with #18's third suggestion (one
   question, two steps), F (once per reason per arc), 93.4 (the search moves to the end),
   and G's four fixes (the retro offer's count, the `verify:` route word, the pytest row,
   `uniq -d` at step 9). *Recommended, as 0.41.0.*
3. **B(1), the detector's blind route**, in the same release: a fix inside ruling 84.7(3),
   with proof cases in both guard suites. *Recommended.*
4. **B(2), prevention.** Open a pre-registered design section for a shell pre-tool check
   under the §31.10 ramp, or hold until B(1) has run one arc and its count is read.
   *Recommended: hold one arc.* B(1) may close most of the gap, and the measurement that
   decides the hook — how many shell writes reach a session without auto mode — does not
   exist yet.
5. **C's second half and D:** the Spec axis reads the decisions and behaviors the slice's
   row cites (cheap, in the text batch), and the plan-time clause enumeration is designed
   separately with its spec-size cost stated. *Recommended: the first now, the second as
   its own section.*
6. **#18's plan-time boundary prompt** (data boundaries, platform differences): held, one
   arc of evidence, and A's widened question reaches the same two defects at review.
   *Recommended: hold.*
7. **The clock reading is owed and is larger than this triage** (93.6). *Recommended: its
   own section, before 0.41.0 is tagged, because two of its likely outcomes remove text
   this batch would otherwise edit (F).*

### 93.6 What the two arcs say to the standing clocks — notes, not the reading

The last reading (§87) covered arcs through 2026-10-19. The adopter has closed Phases 13
through 32 since; only P18, P27 and P30 produced a report. From these reports and the one
log read today, unverified beyond that:

- **The slice-end graph refresh** (two arcs, from 0.33.0): skipped at every close of P27
  and P30, no `current at the base` reading. With chainmail P01 that is its failure
  condition on the reports' own evidence.
- **IMPACT** and **the phase-end coverage trigger:** the graph has not been rebuilt since
  Phase 19. P30's `coverage` named 180 code files missing — half the trigger's catch — and
  the rebuild was deferred to the owner, so the other half did not happen. IMPACT has had
  no usable graph for any arc in the window.
- **The docs-only verification form:** P30 S13 ran it; the report records no catch.
- **The outside-the-editor report** (§85, catch criterion unwritten): five blocks in the
  log, one of seven in these two arcs (B).
- **STATE** (§89.11, §91.3): P30 is an arc under 0.40.1 with no pause and no mid-arc
  `off`; every transition was a command's.
- **R3.8's aging rule:** #19 f5 is its premise failing in the field.
- **`change-verify`:** 1 dispatch in P27, 3 in P30; the rest inline.

### 93.7 Ruled 2026-11-21

All seven as recommended. The reports become files (1); the text batch (2), the
detector's blind route (3) and the Spec axis reading cited decisions (5, first half)
are 0.41.0; prevention is held one arc behind B(1) (4); the plan-time clause
enumeration gets its own section (5, second half); #18's boundary prompt is held (6);
and the clock reading is its own section, read before 0.41.0 is tagged (7).

---

## 94. Twenty-one unread arcs read against the standing clocks — two clocks fail on
## their own terms, one is satisfied, every named lens has a catch, and the graph
## machinery has not run once — 2026-11-21, rulings owed

Ruling 93.7(7). The arcs are the first adopter's Phases 13 through 32 (19b included),
merged 2026-10-25 → 2026-11-21: P13–P19 under 0.38.0, P19b–P32 under 0.40.1. ai-news and
chainmail have closed no arc since §87. Read from that clone today: 720 commits, 223
`lenses:` lines and 227 `verify:` lines in the slice commit bodies, `.git/sdlc-tdd/guard.log`
(20,219 lines), `.git/sdlc-state.log` (487), and the friction log in its `spec/SDLC.md`.
Under §87.2 (B) every eligible arc is the reading. **Counts below are from a script over
the commit bodies; every catch named was read as text.** Nothing here is ruled.

### 94.1 Clock by clock

**(i) The named lenses — all seven kept on lens-named catches.** Applications, and the
slices where the verdict is a finding fixed or deferred rather than `clean`:

| lens | applied | findings | examples |
|---|---|---|---|
| `untrusted input` | 60 | 9 | an unquoted `href` slot let a space inject an attribute (P26 S2); a page path built from a manifest slug unchecked (P20 S5); heading injection into generated markdown (P14 S5a) |
| `error propagation` | 44 | 6 | a failed reopen left a store enabled over no connection (P17 S5); a fetch error escaped as a traceback (P30 S2, S8) |
| `logging and swallowed errors` | 27 | 4 fixed, 2 deferred | a parse error swallowed and scored as a clean no-match (P29 S2) |
| `disposal-intent` | 20 | 1 | a test lost its `def` line and its assertions ran under another test (P30 S15) |
| `shared state under concurrency` | 19 | 1 fixed, 2 deferred | an in-flight count taken at thread start, not accept (P17 S6) |
| `verify the denominator` | 18 | 3 fixed, 1 deferred | unpriced answers added as $0 (P16); a rescore that double-counted four labels (P15 S7b) |
| `unconsumed artifact` | 4 at slices | 1 | a constant defined and never used by its handler (P27 S10) |

`untrusted input` was kept in §87 on the TypeScript adopter alone; it now has nine
catches on the Python one. 97 of the 223 lines read `no lens triggered`.

**(ii) The doubles question — and a correction to §93.1 A.** §93 said no record shows
whether the question was asked. That is true of the kit's contract and false of this
adopter's habit: 53 of the 223 `lenses:` lines carry a `test doubles:` verdict the kit
never asked for. Four are fixes (a stub that always exited 0, P17 S8; three fakes missing
`release()`, P20; doubles narrower than the real signature, P20 S4; stub fields without
focus, P26 S6a). Two matter more: the Phase 18 fake that hid #18's four defects was
reviewed and recorded `clean` ("model the exit codes the swap branches on"), and the
page-test harness that later hid #19's Tab trap was recorded `clean` in P26 S6b. **The
question was asked of both doubles, as worded, and both passed.** The finding is the
wording, which is what 93.5(2) changes; the missing record is the smaller half. P27 S1,
the slice that built the stubs, is among the lines without a doubles verdict.

**(iii) The docs-only verification form — FAILS on its own terms.** The clock said the
next docs slice anywhere decides. Six docs slices ran the form in this window (P15 three
times, P19, P22, P26), opening every added path and checking claims against source; none
found a broken command or path. With chainmail S11 that is seven runs and no catch. Two
more docs slices skipped it with a stated reason. Deletion candidate (§80.3).

**(iv) The slice-end graph refresh — FAILS on its own terms, twenty-one arcs over.** No
slice-end refresh ran in the window. Through P18 it was skipped or blocked (a graph/meta
commit mismatch, P16 S5 and P17 S8); from P19 the graph sits at one commit, 152 files
behind by P21 and 394 by P30, past the plugin's own full-update threshold. No preview
anywhere read `current at the base` because a previous slice had refreshed. Deletion
candidate (§81), and its retirement removes the countable example from the stated-skip
rule 93.1 F edits.

**(v) The phase-end coverage trigger — not readable; the rule's premise did not hold.**
`coverage` ran and named missing code files at four closes or more (46, 67, 80 and 180).
Each time the rebuild was deferred to the owner, so "the full rebuild added them" never
happened, and the graph's freshness never read current beside the gap. The command
names the gap; the kit's text says the rebuild then runs. In the field it is an owner
action every time.

**(vi) IMPACT — arc two, with no comprehension event, and no arc that could have had
one.** The two retros in the window report none, and no arc ran on a current graph.
§87.7 ruling 6's terms make this a deletion candidate; the honest reading is that the
view has not been tested, because the graph it reads was never rebuilt.

**(vii) COSMETIC — SATISFIED.** Five production writes exempted as `cosmetic:
python-ast` (P13's layout work, P18) and six test edits read as cosmetic so the red
stood, against 1,626 `not cosmetic` readings. Each is a write the previous release would
have denied or charged. Clock closed (§82).

**(viii) The outside-the-editor report (§85) — its catch criterion, written now, and
met.** Criterion: a block naming a code file that the session's own record confirms was
written through the shell. Four blocks fall in the window and name real shell writes.
It is kept, and it is blind to the commonest route (93.1 B), which 93.5(3) fixes.

**(ix) STATE (§89.11) — not yet readable.** The criterion waits for every adopter to
take 0.39.0 or later; two are on 0.38.0. Partial, for the record: about fourteen arcs
under 0.40.x with every transition written by a command (180 `phase`, 146 `slice`, 130
`close-out`, 15 `phase-end`, 15 `off`), one pause, and one `paused: unguarded` line.

**Not read in this pass:** CONTRACT's walk, R3.8's aging beyond #19 f5, the fold markers,
the baseline stamps, the coverage floor's recorded catch, and the skill ledger beyond
the two retros' own counts. They carry to the next reading.

### 94.2 The fact under (iv)–(vi)

Three controls read one artifact, and the artifact's upkeep is an owner action that did
not happen across twenty-one arcs — while the owner ran those arcs daily. The plugin's
hooks said "you MUST update the graph" at every session and commit; the kit's rule
deferred it; the friction log recorded the contradiction at least forty times. That is
not three clocks failing separately. It is one question: does this adopter want the
graph.

### 94.3 Rulings owed

1. **The docs-only verification form (iii).** Retire it — the docs-only slice keeps its
   path and states its verification skipped, as two slices already did — or keep it on a
   stated reason. *Recommended: retire, on the clock's terms.* Seven runs, no catch.
2. **The slice-end graph refresh (iv).** Retire it: the `Graph refresh:` line keeps only
   its phase-end half, `/end-slice` step 10's refresh and `refresh-check` go. *Recommended:
   retire.* It has never produced its reading on any adopter.
3. **IMPACT and the coverage trigger (v, vi).** (a) Retire both with the refresh; (b) keep
   both for one more reading, on the condition that the graph is rebuilt first — no
   rebuild before the next arc closes and both are deleted at that reading without a
   further ruling; (c) keep the coverage step as a report that names an owner action,
   which is what it is in the field, and retire only the slice and phase views.
   *Recommended: (b).* Neither has been tested, and (a) deletes on the upkeep's failure,
   not the control's.
4. **COSMETIC's clock is closed and `untrusted input` is kept on the Python adopter
   too** — recorded, no ruling needed unless the owner disagrees.

Rulings 1 and 2 remove text; if taken they ship in 0.41.0 with the §93 batch, and F's
stated-skip fix loses its graph example but stands for every other step.

---

## 95. The §93 batch built for 0.41.0 — 2026-11-21, on branch `0.41.0`, unreleased

Rulings 93.7(2), (3) and (5, first half), built the same day. Not yet done, and waiting
on §94.3's rulings because two of them remove text: the CHANGELOG entry, `VERSION`, the
manifest, the 0.41.0 update note in `/sdlc-update` step 5, invariant 13's denominator,
and the release `/kit-check`.

### 95.1 The text batch — nine kit files

- **A, the doubles lens.** `reference/REVIEW_LENSES.md` gains *test-double fidelity*,
  triggered by a slice that adds or changes a double: name what the code depends on, ask
  where each answer comes from, show one disagreement or run it once for real, and the
  old side-effect question as its fourth point. The untriggered bullet is deleted from
  `end-slice.md` step 4 and from `SDLC.template.md`'s slice-loop paragraph; both trigger
  lists gain the clause. `TESTING.template.md` gains the derivation rule and #18's
  boundary sentence (one test past the next width boundary).
- **E with #18's third suggestion.** `plan-phase.md`'s consequence sweep asks a third
  question — what does the verification write, and where — of every named verification
  and every acceptance step that runs a command. `end-phase.md` step 3 makes the
  real-data run unconditional for an arc that reaches production state, says a dry run is
  not it, and asks the same question before the run. Both have their line in
  `SDLC.template.md`.
- **F.** `end-slice.md` step 9: the stated-skip line is written once per step and reason
  per arc; later closes say one hand-back line.
- **93.4.** `end-phase.md` step 7 gains *Search again* as the last check before the docs
  commit, over every value the close superseded; subject 2 points at it, and the template
  states it.
- **G.** The retro offer quotes the friction log's open count and oldest open date
  (`end-phase.md`, template); the `verify:` line says `ran (change-verify)` or
  `ran (inline)` (`end-slice.md` step 6 and its format line, template); the pytest row in
  `GATE_RECIPES.md` names `--tb=line` as the quiet form — the recipe's column, so no
  instantiated pattern changes; `sort | uniq -d` at `end-slice.md` step 9 (template too);
  one sentence in `next-slice.md` step 4 on a corrected manufactured red.
- **C's second half.** `skills/diff-review/SKILL.md` Axis A gains *Cited decisions*: open
  each decision or behavior the slice's entry cites and quote its wording beside what was
  built.

### 95.2 B(1), the detector's blind route — both guards, and one change from §93's wording

At a file's first editor write of the session, before the path is recorded as seen, both
guards ask the existing detector whether the file already differs from the session's
start. A hit is written to `outside-early` and logged; the stop report names it with the
rest. §93.1 B said "say so then". It is said at the stop instead: the Copilot dialect
cannot speak from an allowed pre-tool call, the stop seat already speaks on both, and one
seat keeps the two dialects the same. Cost: the detector's git calls once per file per
session; a file already seen costs no fork in the shell guard and two small reads in the
Python one.

Proof, both suites exit 0:
- `tools/tdd-guard-claude-check.py`: cases 36k–36n (a shell-written test touched once
  still reports; once only; the same for production source in logging mode; ordinary
  editor writes report nothing) and two mutations, 57 of 57 caught.
- `tools/tdd-guard-check.py`: cases D11–D14, the same four, and two mutations, 64 of 64
  caught in 240 s. Two existing mutation anchors moved with the code they replace.

### 95.3 Clock for the new rules

Under §16, two arcs from 0.41.0. *Test-double fidelity*: a lens-named finding that is
about where a double's answer comes from, not what it drops. The pre-write check: an
`outside-early` line the session's own record confirms. *Search again*: a stale home
found at the close that made it stale. The side-effect question: a verification step
changed at plan time because of what it would have written.

### 94.4 Ruled 2026-11-21

All as recommended. The docs-only verification form is retired (1). The slice-end graph
refresh is retired with `refresh-check` (2). IMPACT and the phase-end coverage trigger
are kept for one more reading on the condition that the graph is rebuilt first; no
rebuild before the next arc closes, and both are deleted at that reading without a
further ruling (3, option b). COSMETIC's clock is closed and the lenses are kept (4).
Rulings 1 and 2 are built in §96.

---

## 96. The §94 retirements built, and 0.41.0 assembled — 2026-11-21, unreleased

**The slice-end graph refresh.** `end-slice.md` step 10 loses the refresh and says in one
paragraph that none runs; step 9's stated-skip rule loses its graph example and keeps
the rule. `SDLC.template.md` *Architecture impact view*: the line is now
`Graph refresh: phase-end full-when-code-missing on`, the paragraph describes one
refresh, and a leftover `slice-end incremental` half is stated inert. `end-phase.md`,
`sdlc-setup.md` and the root README lose their mentions. `sdlc-impact.template.py`
loses `cmd_refresh_check`, its dispatch and its usage lines; the inside-the-change-set
freshness rule stays, since a rebuild during an arc still puts the graph there.
`tools/impact-check.py` drops the mode's five cases and four mutations: 43 cases, 54
mutations caught, exit 0.

**The docs-only verification form.** `end-slice.md` steps 1 and 6, `SDLC.template.md`
slice-loop steps 4 and 9, `skills/change-verify/SKILL.md` (the form's paragraph and its
*How to use* clause) and `reference/SKILLS.md`'s row. A docs-only slice records
`verify: skipped — docs-only slice`.

**`/sdlc-update`.** The two retired rules' marker rows are gone and the 0.35.0 row's
marker is now `phase-end full-when-code-missing`; eight 0.41.0 rows are added, and every
marker in the table occurs on exactly one template line (checked by script). The 0.32.0,
0.33.0 and 0.35.0 notes say what to skip when an update also crosses 0.41.0. The 0.41.0
note lists what arrives by copy, the two retirements as owner decisions, the folds, the
`spec/TESTING.md` paragraph, and the guard change the walk-through carries.

**The rest.** `KIT_INVARIANTS.md` invariant 13 and `/kit-check`'s copy of its denominator
gain the guards' first-editor-write question and lose the two retired checks; CHANGELOG
0.41.0; `VERSION`; the manifest. The standing clocks above are refreshed to §94.

### 96.1 The release `/kit-check` — run 2026-11-21, twelve findings, all fixed in-session

**Suites, all ten run on the final tree, all exit 0:** tdd-guard-check 64/64 mutations
in 237 s, tdd-guard-claude 57, impact 43 cases / 54, close-out 28 + 7 / 17, gate-hook,
skill-ledger 18 cases, shipped-lint 4 files / 5, rederive 8 / 7, sdlc-state, cosmetic on
typescript 5.9.3 and 6.0.3. Mechanical: manifest 45 of 45 from committed content, the
placeholder census in `sdlc-setup.md` only, the README tree 124 files.

**Findings, by where they came from.** The retirements left five sentences behind:
three in `SDLC.template.md` (*Architecture impact view* still had `/end-slice`
refreshing the graph, and two plurals) and two in `sdlc-setup.md`. Command and template
out of step: `/end-slice` step 7's commit template lacked the `verify:` route word, the
stated-skip "once" rule was in the command only, and `/end-phase` named two of a stale
graph's three causes. Derived lists: the lens-to-rule map had no entry for the new lens
and said seven; invariant 13's two lists lacked the slice-close uniqueness assert, the
second old-value search and the lens; one fold marker held a `|` that split its table
cell; the root README's release count and the CHANGELOG's list of kit-owned templates
were stale.

**Two were defects in §95.2's guard change, found by reading it as code.** The shell
guard asked its first-touch question before the deny decision, so a shell-written file
whose editor write was denied was held, left unseen, and named twice at the stop; the
question is now asked only of a write that goes through, as the Python guard does (case
D15, and 36o on the Claude side). And an editor write made under a pause was never
recorded as seen, so the same file touched again after the resume read as a shell write
— a false report the first-touch question widened; both guards now record a paused
editor write as seen (case 36p). §95.2's case counts are therefore six (36k–36p) and five
(D11–D15).

Passed with their denominators: invariant 3 (52 placeholders), 5 (about 75 pointers, the
six new ones resolve), 6 (158 step references, none crossing the two numberings), 7, 8,
9, 11, 12, 14, 15, 16. Not read in full by the invariant 1 pass: `sdlc-setup.md` and
`sdlc-update.md` beyond their diffs. Pre-existing and left: `end-phase.md` names
`CLAUDE.template.md` in a parenthesis whose content it restates inline.

### 96.2 Released 2026-11-21

`main` fast-forwarded to 5e9416f, tag `v0.41.0`, release run 44949189890 green on its
first run. The published archive was downloaded and verified: both checksums, `VERSION`
0.41.0, manifest 45 of 45. Issues #18, #19 and #20 were closed with a reply each, giving
the verdict per finding and what an update carries. Owed: the adopter updates (the first
adopter 0.40.1 → 0.41.0; the other two 0.38.0 → 0.41.0) at their between-phase windows.
The 0.41.0 rules' clocks (§95.3) and the condition on IMPACT and the coverage trigger
(§94.4 ruling 3) start at the first adopter's next arc.

---

## 97. Issues #21 and #22 triaged — three files every session loads grow at every close
## and nothing shortens them; the third nobody filed, and it is the one that grows on
## both CLIs — 2026-11-28, ruled the same day

Two issues from the first adopter, filed 2026-11-28 with one follow-up comment each,
verified against the tree at c78130c (0.41.0) and against all three adopter clones:

| issue | arc | kit | shape |
|---|---|---|---|
| #21 | 41 phases, hand trim 2026-11-27/28 | 0.40.1 | `CLAUDE.md` 177 KB; two sources, three fixes; the comment adds two more sources |
| #22 | the same | 0.40.1 | `spec/PROJECT_INDEX.md` 469 KB; five causes, five fixes; the comment adds a layout and six gaps |

Neither is a retro. 0.41.0 changed none of the text they cite, so every quote below was
read at the current release.

**Their theme, and what the triage adds.** Both say the same thing: *a file every
session loads gains text at every close, each addition is reasonable, and no step ever
removes any.* The triage finds the same shape in a third file, `spec/SDLC.md` *Records*
(97.3 (a)), where the writers are the kit's own commands, and finds that the one
observer built for this (0.26.0's `docs-check`) read OK 336 times out of 339 while the
file it watches nearly tripled.

**Measured, bytes** (first adopter: Claude Code, 41 phases; ai-news: Copilot CLI, five
phases, no arc since August; chainmail: Claude Code, one arc; token cost is roughly
bytes ÷ 4):

| file | kit template | first adopter, peak | first adopter, after the trim | ai-news | chainmail |
|---|---|---|---|---|---|
| `CLAUDE.md` | 7,182 | 141,945 on 2026-11-20 (177 KB filed) | 34,460 | 8,912 | 10,640 |
| `spec/PROJECT_INDEX.md` | 9,041 | 460,543 on 2026-11-27 (469 KB filed) | 42,002 | 7,093 | 24,268 |
| `spec/SDLC.md` *Records* | 19,279 | 73,848 | not trimmed | 34,814 | 38,658 |
| `spec/PROJECT_INDEX_HISTORY.md` | — | 544,194 | — | 8,827 | 4,330 |

The template columns include the instantiation comments setup strips, so an adopter's
starting size is smaller than shown. The first adopter's index by section the day before
the trim: Deferred backlog 167,820; START HERE 110,775 (429 lines, in a section the
template calls "one short block"); Phase 73,222; Phase History 57,185 in 65 rows. Its
*Records* was 11,354 bytes on 2026-08-15 and has grown at every sample since.

### 97.1 The verdicts

**A — one spec-loading row per phase appendix (#21 source 1). STANDS.**
- The instruction is in two homes: `commands/plan-phase.md` step 5 ("add it a
  spec-loading row in `CLAUDE.md` with that trigger") and `templates/SDLC.template.md`
  phase-start step 3 ("with its own spec-loading row in `CLAUDE.md`"). §59 shipped it.
- Measured: 23 `_NOTES.md` rows in the adopter's `CLAUDE.md` on 2026-11-20. chainmail
  has one, ai-news none.
- **One citation does not carry the claim.** The `end-phase.md` quote ("Check that table
  now") is about the single `PROJECT_INDEX_HISTORY.md` row, one row for one file. The
  plan-phase quote is enough without it.
- **Sharper than filed:** `CLAUDE.template.md` already ships a pattern row,
  `spec/PHASE_NN_*.md` — "working the current phase". That glob matches
  `PHASE_NN_<SLUG>_NOTES.md`, so with no appendix row the table tells a session to load
  the appendix whenever it works the phase, which is the opposite of the rule.
- `_PRESERVED.md`, which the issue's fix names, is not a kit artifact (no occurrence
  under `sdlc-kit/`); the pattern row covers the appendix the kit defines.
- Fix: the template ships one row for `spec/PHASE_NN_*_NOTES.md` (only when a slice
  needs the evidence behind a decision; never at session start; never in place of the
  phase spec), placed so it is read as the exception to the phase-spec row. Both homes
  change to "the template's row covers it; add a row only when this appendix's trigger
  differs". The update note tells an adopter to collapse existing per-phase rows, since
  `CLAUDE.md`'s table diff arrives by hand (§59).

**B — no home for operational material (#21 source 2 and the comment). STANDS as a
silence; one adopter.**
- No kit command asks for runbooks, procedures or an annotated file tree in `CLAUDE.md`,
  and nothing says where they go. The adopter's file was already 32 KB on 2026-08-15,
  most of it the project's own protocol, and reached 142 KB by 2026-11-20 on feature
  switch runbooks.
- ai-news and chainmail sit at 8.9 KB and 10.6 KB against a 7.2 KB template. That is
  five phases and one arc against 41, so it neither corroborates nor refutes.
- The comment's split is the right rule and fits in a sentence: *what must hold in every
  session stays in `CLAUDE.md`; detail needed only while doing a task goes to its own
  file, and `CLAUDE.md` keeps the outline, the standing rules, and one line saying when
  to open it.* It goes in `CLAUDE.template.md` beside the spec-loading table and once in
  `SDLC.template.md` *Bookkeeping rules*.
- The named path does not survive: `docs/RUNBOOKS.md` is a project layout, and the kit
  states no project facts. The rule ships; the path is the project's.

**C — a size check (#21 fix 3). STANDS; built as E.** One observer covers all three
files. The budget's proposed home (*Records*) does not survive: it adds a number to a
section that is itself growing, plus a placeholder and a setup question. The 0.26.0
precedent is a constant in the kit-owned script, which cannot diverge per project.

**D — "bounded" sections with no exit path (#22 cause 1). STANDS, and the kit instructs
the stacking.**
- `end-phase.md` step 7 says "flip the Phase section" and "refresh START HERE"; neither
  says the old text leaves. The archive bullet then says to "Leave the Phase History row
  and a short paragraph behind" — one paragraph per closed phase, by instruction, in a
  section labelled bounded. 41 closes produced the 73 KB Phase section.
- `end-slice.md` step 9 says "Mark the slice done in the current phase's status/START
  HERE section. **Status only — one line.**" It does not say the previous slice's line
  is replaced, so each slice adds one. 18 lines in the 2026-11-27 index were marked
  Previous or Superseded.
- The retirement bullet names its population exactly — backlog entries and friction
  lines with a closing marker — so superseded status text has no way out. The template
  comment says of bounded sections "stale content leaves them"; no step does it.
- Fix: both closes **replace**. `/end-slice` rewrites the one status line; `/end-phase`
  rewrites the Phase paragraph and START HERE, and the replaced text moves verbatim to
  the history file in the same commit (the phase spec where one exists). The archive
  bullet's "a short paragraph behind" is deleted: the Phase History row is what stays.
- **The fix needs gap 3 with it** (97.2): a status line that is replaced can take an
  owed item with it. Before a line is replaced, anything it owes that no backlog entry
  or phase-spec line carries becomes a backlog entry. The adopter found four such items
  in 28 lines.

**E — `docs-check` counts lines (#22 cause 2). STANDS, measured.**
- `close-out.template.sh` reads `git show --numstat` and compares added lines with
  `BUDGET=25`. The adopter's log holds 339 readings from 2026-08-26 to 2026-11-28:
  **336 OK, 3 OVER**, over a window in which the index went from 165 KB to 460 KB.
  One "line" there runs to 6,881 characters (filed); the longest line in its history
  file is 8,132.
- §67 set the budget from a measurement of 44–87 added lines per close. The writes then
  changed shape to fit the count. This is the eleventh report's theme inside the kit's
  own observer: it watches a proxy.
- Fix: the mode reports bytes — bytes this commit added to the index, and the current
  total of each of the three loaded files — from `git cat-file -s`, which needs no tool
  beyond the git the script already requires. It stays log-only and spoken in the
  hand-back (§67's reason holds: a number cannot tell a heavy honest close from a
  write-up). The line count stays in the output; it costs nothing and still catches the
  shape it was built for.

**F — open backlog entries have no size rule (#22 cause 3). The number stands; the
fix is declined as filed.** 249 open entries cost 168 KB, about 680 bytes each, and the
longest is 4,689 characters, against a template that says "One line each". A stated cap
is a second prose rule beside one that was already not followed. E's bytes-added reading
is the check that runs. The entry count is the larger half of the cost and is I's
subject.

**G — Phase History rows (#22 cause 4). STANDS.** The template's table has a free
*Notes* column and `end-phase.md` calls the section "one cheap row per phase" with
nothing behind it; one row reached 5.3 KB. Fix: the template and the close name what a
row holds (phase, title, PR, merge date, the deploy outcome word) and send the rest to
the phase spec. No numeric cap, for F's reason.

**H — a live record inside the history stack (#22 cause 5). Does not survive as a kit
defect; D is the real one.** The template has made the Phase section's floor line a
pointer since 0.37.0, with *Records* the one home, and ai-news's index carries exactly
that pointer. The adopter's gate test reads the floor from the index, which is the
project's own arrangement. The proposed fix (a named section for live records) is
already the design. What let a live paragraph sit among closed ones is the stack.

**I — the layout: backlog, gotchas and retros in their own files (#22 comment). The
backlog half STANDS and is a design of its own; the other two do not survive.**
- The backlog is the only section of the three with a kit-defined population that grows
  by rule. It was 168 KB of a 460 KB index, and `/next-slice` reads the index whole at
  every slice while using the backlog only when a slice works an entry.
- §59 measured the same adopter at 69% backlog and ruled that closed items retire and
  open ones stay. Since then about 270 entries have retired and 250 are open: the exit path
  works, and the open pile is now the cost. The rule that drains it ("a big enough pile
  becomes a cleanup slice by owner decision") has not.
- Cost of the move: the section names are cited on 51 lines in nine kit files
  (`end-phase` 10, `sdlc-retro` 9, `sdlc-setup` 7, `end-slice` 4, `plan-phase` 2,
  `next-slice` 1, `sdlc-update` 1, `change-verify` 1, `SDLC.template.md` 16), plus the
  observer's `IDX` constant, the index template, a `CLAUDE.template.md` row, and a
  migration step for three adopters. It also splits a population, which is where this
  lineage's defects come from: the id maximum, the `uniq -d` assertion, the phase-close
  count and the retro's sweeps each need their denominator re-enumerated.
- The adopter has already made the move, with a redirect in its index and `CLAUDE.md`
  while the installed commands still name the index. That holds until the kit either
  adopts the layout or the adopter carries it as a standing local amendment.
- **Environment gotchas** is a bounded section with its own rule (one line each, delete
  when fixed). The adopter's 14 KB of gotchas were six top-level `## Environment gotcha`
  sections outside that section, one of them 7.6 KB. That is the rule not followed, not
  a missing file. **Retros** is not a template section at all; the kit's home for a
  retro is its report file.
- The comment's index pointer carries "the count and highest id". That is a second home
  for two numbers, against the template's own *one number, one home* rule, and the
  comment says as much in gap 6. A pointer names the file and when to open it; the
  count is derived from the file by the step that needs it.

### 97.2 The six gaps in #22's comment

1. **Commands hard-code the section's home.** True, and it is I's cost, counted there.
2. **The id rule says "this file's current maximum".** Stands, and it is a defect today
   without any split — 97.3 (b).
3. **An owed item with no backlog id.** Stands; folded into D, which cannot ship
   without it.
4. **A status line stale against the commit log.** One observation. Held: D leaves one
   line to keep true where there were 28.
5. **The live record in closed history.** H.
6. **The count in the index is a second home.** Stands, and argues against the pointer
   shape proposed in the same comment (I, last bullet).

### 97.3 Found by the triage, not reported

**(a) `spec/SDLC.md` *Records* is the third file, and the kit's commands are what grow
it.** §59 built *Records* as "one bounded leading section" so that reading a baseline
would not load the whole file; the `CLAUDE.template.md` row sends every command that
reads a gate, baseline or floor value there, and `end-slice`, `end-phase` and
`next-slice` cite it 17 times between them. It is 34.8 KB on ai-news, 38.7 KB on
chainmail and 73.8 KB on the first adopter. The largest items, by adopter:

- first adopter: the baseline paragraph, 29.9 KB, with a note from each close; a
  gate-hook re-derive record from one kit update, 14.0 KB; the coverage-floor row,
  10.3 KB, carrying a "held at" note per close.
- chainmail: a re-derive proof from the 0.37.1 update, 8.0 KB; the guard record, 4.7 KB.
- ai-news: a hand-applied fix record, 6.4 KB; a proof dated 2026-10-23, 6.3 KB.

The writers are kit steps: `end-phase.md`'s floor bullet ("Record the catch on the
floor's *Records* row"), its red-baseline bullet ("record which, with how many arcs the
number has now been unchanged"), and `sdlc-update.md`'s re-derive steps ("Record the
proof's catch, named, and its reach note"). None says the previous record is replaced.
ai-news has closed no arc since 2026-08-17, so its growth since then came from
kit updates, not arcs. This is the tenth report's theme measured: the kit's own controls
are the source.

Fix: a *Records* row holds the current value, its stamp, and the latest proof or catch.
The step that writes a new one moves the one it supersedes to the history file in the
same commit. §86.9's requirement survives unchanged, because the latest catch is still
on the row.

(The first adopter's whole `spec/SDLC.md` is 342 KB. Outside *Records*, 93 KB is one
*Bookkeeping rules* bullet and 70 KB a friction log that project keeps in that file by
its own arrangement. Neither is a kit instruction; both are the same shape.)

**(b) A retired entry's number can be minted again.** `end-slice.md` step 9, the index
template and `SDLC.template.md` all say the next identifier is "the next integer above
the file's current maximum". Retirement moves closed entries out of that file. When the
highest-numbered entry is closed and retires, the maximum drops, and the next append
reuses its number; an old `#NNN` then resolves to two entries in two files, and the
`uniq -d` assertion reads only one of them. Latent, not observed: the first adopter's
open maximum is 522, its retired maximum 517, and no number appears in both files. Fix:
the maximum is taken over the index and the history file, by search, not by loading
either.

**(c) The retro reads the exit path's destination whole.** `sdlc-retro.md` step 1 reads
`spec/PROJECT_INDEX_HISTORY.md` — "all its sections, not only the window's". That file
is 544 KB at the first adopter, about 136k tokens, and D, G and 97.3 (a) all send more
text to it. The cross-phase sweeps it serves (the same finding three times, what sat
longest) need the entries' lines, not the file. Fix: the step searches the history file
for the sweep's population — entry lines and their markers — and opens a dated section
only when a hit needs its context.

### 97.4 Both CLIs

Every file in this triage is one the two CLIs share, so no fix forks by dialect:
`CLAUDE.md` is read directly by Copilot CLI (`reference/COPILOT.md`, *Which files this
affects*), `spec/` is plain files, the command text is the same text packaged twice, and
`sdlc-close-out.sh` has been one body for both since 0.31.1. Five points follow from the
differences that do exist.

1. **The observer uses git alone.** Copilot CLI's shell tool resolves no `sh`, and the
   invocation derives one from git (the close-out checker's row in the same table).
   `git cat-file -s <ref>:<path>` gives a byte size with no `wc`, and the script already
   uses `awk`, which is enough to size one section of a file.
2. **"The instructions file" is a different set on each CLI.** Copilot CLI combines
   `CLAUDE.md`, `AGENTS.md` and `.github/copilot-instructions.md` with no precedence.
   Claude Code loads `CLAUDE.md` and whatever it imports. A reading of `CLAUDE.md` alone
   under-counts on either. The observer sums the tracked instruction files of both CLIs
   whichever one is running it, so a dual-CLI repo gets one number. The exact list is
   verified against each CLI's dated docs at build, as `COPILOT.md` requires of any
   claim it carries.
3. **A pointer is a backticked path, never an `@` import.** On Claude Code an
   `@path` line in `CLAUDE.md` loads that file into every session, which undoes the
   move; on Copilot CLI it is plain text. B's sentence says so. The first adopter's
   trimmed file has none.
4. **No CLI-specific lazy loading.** Each CLI has its own path-scoped instruction
   format. Using either means two copies in two formats, which is the defect §23.1's
   one-file prohibition exists to prevent. A plain file with an open-when line works
   identically on both.
5. **A procedure does not become a skill.** `.claude/skills/` is read by both CLIs and
   would lazy-load a runbook for free, but a skill is model-invocable unbidden, which
   is why the kit's own commands stay out of that directory. A procedure with a
   rollback or an owner-run step is the wrong thing to make invocable.

**The evidence is one-sided.** Everything #21 and #22 report is Claude Code. The Copilot
adopter has run five phases; its index is 7.1 KB and its `CLAUDE.md` 8.9 KB. The only
growth measured on Copilot CLI is 97.3 (a). Not measured on either CLI: whether a large
instruction file is truncated or only warned about. The fixes do not depend on the
answer, and the bench (§29.3) can give it if a threshold ruling wants it.

### 97.5 What does not survive as filed

- #21's `end-phase.md` quote as evidence of per-artifact rows (A).
- #21 fix 2's named `docs/RUNBOOKS.md` — the rule ships, the path does not (B).
- #21 fix 3's budget recorded in *Records* (C).
- #22's cap on backlog entry length and its stated maximum for a row, as numbers (F, G).
- #22's named section for live records — already the design (H).
- The comment's separate files for gotchas and retros, and its count-carrying pointer
  (I).

### 97.6 Corroborated

By a second adopter: only 97.3 (a), on both of them and on both CLIs. chainmail's index
is 24 KB after one arc, 9.3 KB of it friction log, which is the same curve early.
Everything else rests on one adopter at 41 phases, and no other adopter is past five.

### 97.7 Dispositions put to the owner

1. **Both stay issues; no field-report file.** Neither is a retro (the #11–#16 and #18
   precedent). *Recommended.*
2. **One text batch, as 0.42.0:** A (the pattern row, both homes, the glob), B (the
   split sentence, with 97.4 point 3), D with gap 3 (replace, not stack; nothing owed
   is lost), G (what a row holds), 97.3 (a) (a *Records* row holds the current record),
   97.3 (b) (the maximum over both files), 97.3 (c) (the retro searches the history
   file). The update note carries the one-time moves: collapse the per-phase rows, and
   move already-stacked Phase, START HERE and *Records* text to the history file.
   *Recommended.*
3. **The observer, in the same release:** `docs-check` reports bytes added to the index
   and the totals of the index, the instruction files and *Records*; log-only; proof
   cases in the close-out suite. `/end-phase` runs it on its bookkeeping commit and
   quotes it. *Recommended.*
4. **The thresholds, as constants in the script.** These are judgment, not measurement,
   and are the owner's: index 64 KB, instruction files 40 KB, *Records* 40 KB (about
   16k, 10k and 10k tokens). At those values the first adopter reads OVER on *Records*
   only, chainmail and ai-news read OK everywhere with *Records* close under.
   *Recommended, with the values open.*
5. **The backlog in its own file (I): its own design section, its own release.** It
   touches 51 lines in nine files and moves a population, so it is pre-registered, with
   each denominator named, before anything is built. *Recommended: design next, after
   this batch is built, so the design is written against the replaced text.*
6. **Gotchas and retros in their own files: declined.** *Recommended.*
7. **Gap 4, the stale status line: held**, one observation. *Recommended.*
8. **A truncation probe on the Copilot bench: not run** unless ruling 4 wants a
   measured ceiling. *Recommended: not run.*

Every rule in 2 and 3 falls under the §16 regime at two arcs from 0.42.0; the catch
criteria are written at build, as §95.3 did.

### 97.8 Ruled 2026-11-28

All eight as recommended, the thresholds at the proposed values (64,000 / 40,000 /
40,000 bytes). Both stay issues (1); the text batch (2) and the observer (3, 4) are
0.42.0, built as §98; the backlog's own file gets its own design section after the
build (5); gotchas and retros stay where they are (6); the stale status line is held
(7); no truncation probe (8).

---

## 98. The §97 batch built for 0.42.0 — 2026-11-28, released the same day

Built the day it was ruled. Nothing forks by CLI: every file touched is one both CLIs
read, and the observer is the one script both run.

### 98.1 The text batch — eight kit files

| §97 item | where it landed |
|---|---|
| A, the appendix row | `CLAUDE.template.md` (the row, and the phase-spec row says it is not the appendix); `plan-phase.md` step 5; `SDLC.template.md` phase-start step 3 |
| B, the split rule | `CLAUDE.template.md` (a bullet under the table, with the `@`-import warning); `SDLC.template.md` *Bookkeeping rules* |
| D with gap 3, replace not stack | `end-slice.md` step 9; `end-phase.md` step 7 (the index bullet, the archive bullet loses "a short paragraph", a new *Move what this close replaced* bullet); `SDLC.template.md` slice step 12, phase-end step 6, *Bookkeeping rules*; `PROJECT_INDEX.template.md` |
| G, what a row holds | `end-phase.md`; both templates |
| 97.3 (a), a *Records* row holds the current record | `SDLC.template.md` *Records* preamble; `end-phase.md`'s new bullet; `sdlc-update.md` (both re-derive steps) |
| 97.3 (b), the maximum over both files | `end-slice.md` step 9; both templates |
| 97.3 (c), the retro searches | `sdlc-retro.md` step 1 and its provenance sweep |
| the update note | `sdlc-update.md` step 5 (0.42.0) and six marker rows in step 4 |

Replaced text goes to the history file under `## Superseded at Phase NN close`, apart
from the retired entries, so the retirement step's closing-marker re-read does not pull
it back as an open entry, and the retro's sweeps do not count it. Two guards ship with
the rule: nothing owed is lost, and a live record never moves.

`reference/COPILOT.md` gains a dated paragraph under the one-instructions-file
prohibition: which files the observer sums, why a pointer is never an `@` import, and
that neither CLI's path-scoped format is used.

### 98.2 The observer

`close-out.template.sh`'s `docs-check` mode prints a second line:

```
loaded size: within - spec/PROJECT_INDEX.md 7093 bytes (+0 in HEAD) of 64000; instruction files 8912 of 40000; spec/SDLC.md Records 34814 of 40000
```

- Sizes are read at the ref, from `git cat-file`: one `--batch-check` call for five
  objects and one `awk` pass for the *Records* section. Run against throwaway clones of
  the three adopters it takes 0.37–0.46 s and reads as §97.7 ruling 4 predicted: ai-news
  and chainmail `within`, the first adopter `ABOVE - Records` (74,738), and that
  adopter's 2026-11-27 commit `ABOVE` on all three while the first line reads
  `OK - 1 lines added`.
- `ABOVE` and `within` are chosen so the existing cases' `OVER` and `OK -` assertions
  still mean the first line.
- Both lines are logged, each with the timestamp.
- `/end-phase` now runs the mode on its bookkeeping commit.
- `tools/close-out-check.py`: 9 new docs cases and 11 new mutations, all caught (one
  case and three mutations added by the release pass, §98.5); the suite is green at
  28 unit + 16 docs cases, the worktree pass, 28 mutations. The log
  assertion now checks each printed line, and one mutation anchor moved with the log
  write.

### 98.3 Clocks for the new rules — §16, two arcs from 0.42.0

- **The loaded-size line.** Catch: an `ABOVE` reading followed, within the same arc, by
  a commit that reads a negative index delta or a smaller *Records*. Fails if two arcs
  show `ABOVE` readings and no such commit, which would mean log-only does not move
  behavior and the line needs a different seat.
- **Replace, not stack.** Catch: a phase close whose `docs-check` reads a negative
  index delta, or a history file gaining a `## Superseded` section. Fails if an
  adopter's index again holds a line marked Previous or Superseded after a close on
  0.42.0.
- **Nothing owed is lost.** Catch: a backlog entry whose provenance names a status
  line.
- **The maximum over both files.** No catch is expected; it guards a collision not yet
  observed. Read as a fix, no clock.
- **The appendix row, the retro's search, the row's content.** Text corrections to
  existing rules; no clock.

### 98.5 The release `/kit-check` — run 2026-11-28, eighteen findings, all fixed in-session

The mechanical checks and the suites passed: manifest 45 of 45 against committed
content, the `{{` census in `sdlc-setup.md` only, the README tree over 124 tracked
files, the lens map 8 of 8, and all ten proof suites exit 0, run one at a time
(`cosmetic-check` against TypeScript 5 and 6.0.3). Invariants 1, 3, 6, 7, 11 and 12
passed on a full read. The findings were all the batch's own text, for the sixth pass
running:

- **A rule added in one home and not its neighbours (invariant 2, eight).** The
  hand-back still named one docs line; collision renumbering still said "next free
  integer"; the Phase History row's new definition left no room for the newly-live
  controls an older bullet puts there; the history file's header still said "closed
  items only"; the sanctioned-reads statement missed `/end-slice`'s new search; the
  one-appendix-row rule was a flat prohibition in the template and had an exception
  in the command; the template named one `Superseded` heading for two writers; and
  the index template implied a slice's replaced line moves.
- **`/sdlc-update` wrote project-owned files its own closed list excluded
  (invariant 8).** The re-derive record's move and the one-time moves are now named
  exceptions in the command and in the root README, each on the owner's yes.
- **Pointers (invariant 5, three).** A check described by a simile to a step that
  does no such check; a header created by a file that never states it; and
  `docs-check` still described as slice-only in the template and setup.
- **The record rule against invariant 16 (two).** "Latest proof or catch" dropped the
  reach note and would let a constructed proof supersede a catch that arose on its
  own; and replace-not-stack contradicted the never-deleted decline lines. Both are
  now stated: the reach note travels, an on-its-own catch is carried forward, decline
  lines are exempt.
- **Invariant 13 (three).** The move had no stated failure form and was in neither
  list; it is now stated in `/end-phase` and in the ledger. The suite had no case for
  byte counting under a UTF-8 locale and no mutation for the two sizes read at the
  ref other than the index: one case and three mutations added, all caught. The
  suite's docstring and median comment were stale.
- **Invariant 14 (one)** is the Phase History row above.

Left, with reasons: the 0.42.0 note hands over no `PROJECT_INDEX.md` comment text
(setup strips those comments, so an adopted index never held them); the maximum-over-
both-files rule has no observer (§98.3, read as a fix); and four pre-existing notes the
reviewers raised outside the batch (`plan-phase.md` naming halt 3 for acceptance, a
comment in `sdlc-update.md`'s classifier, `COPILOT.md`'s pre-0.35.1 sentence on hook
recipes, and an unseeded SDLC-state row) are not this release's.

Not covered by the pass: three reviewers split the reading invariants, and two of them
read the files outside the batch's regions by search, not in full, for invariants 5, 14
and 15.

### 98.4 Released 2026-11-28

`main` fast-forwarded to e539b10, tag `v0.42.0`, release run 46171621663 green on its
first run. The published archive was downloaded and verified: both checksums, `VERSION`
0.42.0, manifest 45 of 45. Issues #21 and #22 were closed with a reply each, giving the
verdict per cause and what an update carries. Owed: the design section for the
backlog's own file (§97.7 ruling 5), and the three adopter updates at their
between-phase windows (the first adopter 0.40.1 → 0.42.0, the other two 0.38.0 →
0.42.0); the first adopter's hand trim already made most of the one-time moves, with
*Records* the exception. The 0.42.0 clocks (§98.3) start at the first arc any adopter
runs on it.

---

## 99. The 0.42.0 update runs triaged, adopter by adopter — nine findings, and the
## largest is one nobody reported: setup never says whether template comments stay —
## 2026-11-28, rulings owed

All three adopters took 0.42.0 the day it shipped (TFit #78, ai-news #26, chainmail #6,
merged and verified). Each run's agent reported kit defects; this section checks each
against the tree at 50f75f1 (0.42.0), in the order the adopters were merged. Six were
listed in the standing inputs; the reports held two smaller ones, and the triage adds
one.

### 99.1 chainmail (Claude Code, TypeScript)

**C1 — the guard reads a quoted pipe as a compound command. STANDS as behavior; it is
the design, stated in the code.**
- `tdd-guard-claude.template.py` tests `any(c in cmd for c in (";", "&", "|"))` on the
  **raw** command, and the comment above it says why: "The compound check deliberately
  keeps reading the RAW command: a stripping bug there would admit a genuine compound
  and record a false GREEN". `tdd-guard.template.sh` has the same rule and comment.
- The cost is real and small: `pnpm vitest run <file> -t "gallery|About"` was not
  counted, the bare re-run was (chainmail friction log, 2026-10-19, `RULING OPEN`).
  One occurrence in the record.
- The cheap fix is unsafe. Stripping quotes by regex, as the runner match two lines up
  does, turns `pytest \"a ; echo done\"` (escaped quotes, a real compound) into no
  compound at all. A correct fix is a shell tokenizer in both dialects, and the shell
  dialect has none.
- Disposition: rule it **by design** and say so where the adopter sees it — the
  refusal message already names the three characters; add "also inside quotes; run
  the test bare or filter another way". chainmail's entry then closes as `ruled
  unpreventable`.

**C2 — *Records* grew on the update itself (38,658 → 39,295). STANDS as an
observation, and it led to C4.** The folded preamble paragraph and the new re-derive
records outweighed what moved out. Not a defect in the note; no fix of its own.

**C3 — `CLAUDE.template.md:87` ends a bullet without a full stop. STANDS.** A typo in
the 0.39.0 state bullet ("…is a finding, not a route"). One character.

**C4 — found by the triage: nothing says whether instantiation comments stay, and
chainmail's are 40% of what it loads.**
- `sdlc-setup.md` has no instruction either way: a search for stripping or removing
  template comments finds nothing. §59 recorded "instantiation strips template comments
  — measured zero in both adopters", which was a measurement of two sessions' habits,
  not of a rule.
- Measured in *Records* alone: TFit 0 bytes of comments, ai-news 1,541, chainmail
  **15,588 of 39,295**. chainmail's `spec/SDLC.md` holds ten comment blocks, its index
  ten, its `CLAUDE.md` three. The template's own *Records* is 20,012 bytes with
  comments and 4,487 without.
- So chainmail sits 705 bytes under the 40,000 budget with no project content to
  trim, and its index carries the template's instructions to setup into every slice.
- The comments are also load-bearing in one place: the update run folded 32 of 35
  template hunks by exact match *because* chainmail kept them. Stripping them trades a smaller load for
  hand-folds at every update.
- Fix: setup strips an instantiation comment once the placeholder it annotates is
  resolved — the comment's job is done — and the exit check counts `<!--` in the
  instantiated files beside `{{`. The update note offers the same strip to a project
  that kept them, as one decision, with the fold cost stated.

### 99.2 ai-news (Copilot CLI, Java)

**A1 — `/sdlc-update` installs optional skills a project never took. STANDS; a real
install defect.**
- `sdlc-update.md` step 5: "each `sdlc-kit/skills/<name>/` directory into
  `.claude/skills/<name>/`, copied whole". The bundle holds six directories, and two
  of them — `python-pro/`, `hypothesis-tests/` — are offered by setup to Python
  projects only (`sdlc-setup.md:289`, `reference/SKILLS.md`).
- Followed literally on a Java project it installed both; the agent noticed and
  removed them. A skill in `.claude/skills/` is model-invocable on both CLIs, so the
  defect is live instructions for a stack the project does not have.
- Fix: the copy is over the skills the project **already has installed**, plus any
  the target's install set adds unconditionally; an optional skill arrives only by
  setup's offer. One sentence, and the classification table's row for skills says the
  same.

**A2 — the marker table has no row for two consequence-sweep rules. STANDS.**
- `SDLC.template.md` phase-start step 2 binds three rules to the sweep's hits. The
  third (0.41.0) has a row. The first two — an inert-ship claim quotes the production
  artifact, and each hit names the lever that disables it alone — date from 0.9.0 and
  have none, because the table starts at 0.15.0.
- ai-news's spec had never stated either; the run found them by reading, not by the
  table. This is the class the table exists for (§84.18), and the table's own
  denominator is "rules since 0.15.0", not "rules".
- Fix: two rows, versioned 0.9.0, markers `ships inert` and `disables it **alone**`.
  Then the wider question the finding raises: enumerate the template's rules older
  than 0.15.0 once and add a row for each that an update could have missed.
  `tools/rederive-check.py` already asserts each marker occurs exactly once.

**A3 — the move check cannot lift a sentence out of a live paragraph. STANDS; same
defect as T1 below.** ai-news also could not move one paragraph at all: it holds the
file's known raw CR, which a line-twin comparison would rewrite.

### 99.3 TFit (Claude Code, Python)

**T1 — the move check assumes superseded notes are whole lines. STANDS.**
- `sdlc-update.md` (0.42.0 note) and `end-phase.md` (*Move what this close replaced*)
  both state the check as "every line removed … appears added … unchanged; a removed
  line with no added twin is the failure".
- TFit's superseded notes were spans inside single table-cell lines of up to 11 KB.
  Moving a span rewrites its line, so the check as written fails on every correct
  move. The agent proved the move another way: rebuilding the old file byte for byte
  from the new file plus the moved spans.
- That proof is the better check and works for lines too. Fix: state it as the check —
  the moved text, put back where it was cut, reproduces the previous commit's file —
  and name the span case. A move that cannot be proven that way (A3's CR paragraph)
  is left in place and listed.

**T2 — carrying a catch forward is a rewrite; the write exception says "verbatim,
nothing rewritten". STANDS; a contradiction 0.42.0's own `/kit-check` fixes created.**
- §98.5 added "an on-its-own catch is carried onto the row's current record before
  the older note moves". `sdlc-update.md`'s exception list still says the one-time
  moves are "verbatim, nothing rewritten". TFit needed two carries (109 bytes).
- Fix: the exception names the carry — verbatim moves, plus a catch or a ratification
  that only the moved note stated, copied onto the current record and shown to the
  owner as its own hunk. The root README's step 6 takes the same clause.

**T3 — "visit every live friction entry" does not scale. STANDS as a cost; the rule
is right and the remedy is not in `/sdlc-update`.**
- Step 4 says to list every `open` or `RULING OPEN` entry with the changelog entry
  that addresses it, and says why no filter is possible. TFit has 167 open entries;
  the agent grouped them.
- The rule was bought by a measured miss (§84) and its reasoning still holds. The
  167 is the defect: `/sdlc-retro` is the step that closes entries, TFit has skipped
  it since Phase 12 (R3.8's aging rule, already a contingent keep), and §94 declined
  to change that.
- Disposition: keep the rule; allow grouping by the entry's own subject **when the
  group is listed with its count and one quoted member**, so the denominator stays
  visible. The pile itself goes to the owner as a retro question, not a kit change.

### 99.4 Dispositions put to the owner

1. **A small fix release, 0.42.1:** A1 (the skills copy), T1 and A3 (the move check
   restated as the rebuild proof, in both homes), T2 (the carry named in the
   exception, both homes), A2's two rows, C1's message clause, C3's full stop.
   *Recommended.* All text; the guard message changes two templates, so both guard
   suites run.
2. **C1 ruled by design**, and chainmail's `RULING OPEN` entry closed as `ruled
   unpreventable` at its next update. *Recommended.*
3. **C4, template comments:** setup strips resolved instantiation comments and its
   exit check counts them; the update note offers the strip to a project that kept
   them. *Recommended, in 0.42.1, with the fold cost stated in the offer* — or held
   for the backlog-file design, which rewrites the index template anyway.
4. **A2's wider enumeration** (rules older than 0.15.0): its own short section.
   *Recommended: after 0.42.1.*
5. **T3:** grouping allowed with count and one quoted member. *Recommended, in
   0.42.1.* Whether TFit runs a retro against 167 open entries is the owner's.
6. **No adopter update for 0.42.1 alone.** It changes what the *next* update does;
   it rides that one, as 0.38.1 did. *Recommended.*

### 99.5 Ruled 2026-11-28

All six as recommended; C4 goes in 0.42.1 with the fold cost stated in the offer.

### 99.6 Built for 0.42.1 — 2026-11-28, released the same day (§99.8)

| finding | where it landed |
|---|---|
| A1, the skills copy | `sdlc-update.md` step 5; root README's ownership row |
| T1 / A3, the move check | `end-phase.md` (*Move what this close replaced*), the 0.42.0 note in `sdlc-update.md`, the ledger's invariant-13 sentence |
| T2, the carry | `sdlc-update.md`'s write-exception list; root README step 6 |
| A2, two rows | `sdlc-update.md` step 4, versioned 0.9.0; the README's sentence on where the table starts |
| T3, grouping | `sdlc-update.md` step 4; root README step 4 |
| C1, by design | one clause in both guard templates' compound-command message |
| C3 | `CLAUDE.template.md` |
| C4, instantiation comments | built, then **withdrawn** by the release pass (§99.7) |

Not built, by ruling: the pre-0.15.0 rule enumeration (ruling 4, its own section) and
any adopter update. chainmail's quoted-pipe entry is put to the owner at its next
update, by the note.

### 99.7 The release `/kit-check` — run 2026-11-28; C4 withdrawn, sixteen other findings fixed

Mechanical checks passed (manifest 45 of 45, the `{{` census, the README tree over 124
files, the lens map 8 of 8, ten suites exit 0). Invariants 1, 3, 6, 11 and 12 passed.
Three reviewers read the batch; all three, independently, found the same thing first.

**C4's premise is false, and the item is withdrawn from 0.42.1.** The rule as built
said a template comment "is addressed to this command" and "has no reader" once its
placeholder resolves. About a dozen are standing rules with later readers:
- `PROJECT_INDEX.template.md`: the *Agent CLI* line's "re-run /sdlc-setup, not editing
  this line" (its only home in any installed file), the bounded/growing rule, one
  number one home, the backlog numbering rule, the deploy-outcome forms, the
  friction-log shape — which `sdlc-retro.md` cites as "the one shape the log's own
  comment prescribes" — and the gotcha escalation rule.
- `SDLC.template.md`: the `Hook re-derive declined:` rule ("never deleted"), and two
  **claim-only** statements (approved libraries, model policy) that exist nowhere else,
  so stripping them would breach invariant 14.
- `PRODUCT_CONTRACT.template.md`: the entry grammar, in a file setup copies "as-is".
- `CLAUDE.template.md`: add one row per new spec.

So the 15,588 bytes measured on chainmail are not all removable, and TFit (0 bytes)
and ai-news (1,541) have already lost rules the kit assumes they hold — that is the
real finding, and it is larger than C4. The fix is a design, not a sentence: sort
every template comment into *setup's instruction* (deleted at instantiation) or
*standing rule* (moved into body text, where it is loaded on purpose and counted), then
restore the standing rules to the adopters that lost them. **Held, to be designed with
the backlog-file section, which rewrites the index template anyway** — ruling 3's own
alternative. This reverses the owner's choice of "in 0.42.1"; it is flagged to the
owner as such, not decided silently.

**The other sixteen, all fixed:**
- **The restated move check was wrong in a new way (two).** "Put the piece back and
  reproduce the committed file" fails on every correct phase close, because the same
  docs commit rewrites those files for other reasons, and it never read the history
  file at all. It now reads each piece back from the history file, requires it to be
  one span of the last commit's copy, and requires it gone from the working file. The
  11 KB figure was the line's size, not the notes'.
- **The skills rule was wider than its reason (three).** "Only skills the project
  has" would never restore a missing always-installed skill. It is now: the four
  always-installed skills unconditionally, the two offered ones only where present.
  The ownership row and the README carry it, and a non-Python project still holding an
  offered skill from an earlier update is told so.
- **The write list (five).** "Three stated exceptions" listed four and called the
  next one "a third"; the carry was stated five different ways and named no reach
  note; the note's `ruled unpreventable` closure was a flip step 6 does not allow
  (it is now the owner's flip, and only for a `RULING OPEN` entry); the README's
  "those files" had no antecedent; and the note's headline miscounted its own items.
- **Invariant 13 (three).** `kit-check.md` still said "As of 0.42.0"; the grouping
  allowance let an entry vanish with no sum to show it (the counts now sum to a stated
  total, in the command, the README and the ledger); the move check's ledger clause
  inherited the defect above.
- **Template mirrors (three).** The template stated no move check for a rule the
  command enforces; its one list of guard rules lacked the quoted clause the message
  gained; one quoted figure was restated wrongly.

Left, pre-existing and outside the batch: `sdlc-update.md:125`'s "like the third",
the `Fold marker answered:` line's absence from step 6's list, and `UPDATE_NOTES.md`'s
0.14.0 wording on a pre-0.14.0 project's offered skills.

### 99.8 Released 2026-11-28

`main` fast-forwarded to 9a1364e, tag `v0.42.1`, release run 46178427310 green on its
first run. The published archive was downloaded and verified: both checksums, `VERSION`
0.42.1, manifest 45 of 45, the restated move check present in both commands and no
comment-removal text in `sdlc-setup.md`. No adopter update is owed for it (ruling 6);
all three stay on 0.42.0 until their next update. Owed: the owner's confirmation of the
C4 hold (§99.7), and the three held design items in the standing list.

---

## 100. The three held designs, measured and put together — the backlog's own file,
## template comments sorted, marker rows for the oldest rules — 2026-11-28, ruled the same day

The owner confirmed the §99.7 hold on 2026-11-28 and asked for the three held items
designed together. Nothing here is built. Every number was read on 2026-11-28 from the
kit at 3af5025 (0.42.1) and from each adopter's `main` (TFit dec8667, ai-news 3f15184,
chainmail 1a6ff01), all three on 0.42.0.

### 100.1 The backlog — measured

| | TFit | chainmail | ai-news |
|---|---|---|---|
| backlog, bytes | 173,545 (`spec/BACKLOG.md`) | 5,107 (index section) | 1,014 (index section) |
| open entries | 250, highest id 522 | 9 | 3 |
| entry prefix | `439. ` | `- 9. ` | `- ` and no number |
| `spec/PROJECT_INDEX.md`, bytes | 42,189 | 25,327 | 7,093 |

- **One adopter has the problem and has already solved it by hand.** TFit moved the
  backlog out on 2026-11-28; its index would be about 215 KB with the backlog inside and
  is 42 KB without, under the 64,000 budget. The other two would not notice the move.
- **TFit carries it as a standing local amendment**: a paragraph in its `spec/SDLC.md`
  *Bookkeeping rules* redirecting every kit sentence that says "the backlog", a stub
  section in its index, and a `CLAUDE.md` row. Its installed commands still name the
  index. Every kit update there folds backlog hunks by hand against that paragraph; the
  0.42.0 update already did (the stub cites "kit 0.42.0" for the two-file maximum).
- **Its stub holds the count and the highest id** ("250 open entries, highest id #522"),
  the second home §97.1 I ruled out.
- **Three adopters, three entry grammars, and one with no identifiers at all.** The kit
  says each entry "carries an identifier" and asserts uniqueness with "one `sort | uniq
  -d` over the entry numbers", but prescribes no shape, so there is no one command.
  ai-news's three entries have no number; the assertion there has nothing to read.
- **TFit's two populations are clean**: no id appears in both files, none twice in the
  history file (271 entry lines, highest 517). Its entries are one line each as the
  template says, median 324 characters, longest 4,689.
- **Kit cost, re-counted at 0.42.1:** 103 lines in 15 kit files mention the backlog; 10
  lines in 7 files name its home in the pattern searched (`end-phase`, `end-slice`,
  `plan-phase`, `sdlc-retro` one each; `sdlc-update`, the index template and
  `SDLC.template.md` two each). §97.1 I's 51 counted every citation of the section's
  name, a wider population; the build enumerates all 103 and sorts each as *names the
  home*, *names the population* or *neither*.

### 100.2 The backlog — design

`spec/BACKLOG.md`, instantiated by setup for every project from a new placeholder-free
template, the way `PRODUCT_CONTRACT.md` is. One layout, not an optional split: a kit
with two layouts states every denominator below twice.

- **The file holds** a header of standing rules (what an entry carries, the id rule,
  the closing markers, "a menu, not a mandate") and the entries. The index keeps no
  backlog section; its opening sentence names the file. `CLAUDE.template.md` gains one
  row: `/plan-phase`, `/end-phase` and `/sdlc-retro` read it; a slice reads one entry by
  number, by search; `/end-slice` appends to it and searches it, never loads it.
- **The pointer carries no number.** The count and the maximum are derived from the
  file by the step that needs them.
- **Each denominator, before and after:**

| step | population today | population after |
|---|---|---|
| new id (`end-slice` 9, `end-phase` collision fix, both templates) | index + history file | `BACKLOG.md` + history file, both by search |
| uniqueness (`end-slice` 9, `end-phase` reconcile 1) | the index's entry numbers | `BACKLOG.md` and the history file together |
| open count, severity breakdown, oldest untouched (`end-phase`) | index section | `BACKLOG.md`, read whole, once per arc |
| retirement, and its pulled-back entry | index → history → index | `BACKLOG.md` → history → `BACKLOG.md` |
| nothing owed is lost (both closes, `sdlc-update` 0.42.0 note) | a new index entry | a new `BACKLOG.md` entry |
| scope pressure (`plan-phase` 1) | index, Notes + backlog | index Notes + `BACKLOG.md` whole |
| a slice working an entry (`next-slice` 1–2) | index whole | index whole, plus the one entry by search |
| retro sufficiency check and provenance sweep | index + history by search | `BACKLOG.md` + history by search |
| `docs-check` line 1, budget 25 | lines added to the index | lines added to the index and `BACKLOG.md`, summed |
| `docs-check` line 2, index delta | includes backlog appends | does not — so the backlog's size and delta are reported beside it |

- **The last two rows are the ones a careless build breaks.** §67 set 25 counting
  backlog entries, and §97.1 F named the index's bytes-added reading as the check on
  entry length. Move the entries and both lose their subject without failing.
- **Three marker rows quote sentences this rewrites** (`integer above the file's
  current maximum`, `and its history file together`, `Closed items retire out of the
  index`). `tools/rederive-check.py` asserts each marker occurs once, so a reworded
  sentence fails there; that is the intended catch.
- **Migration, in the release's update note:** move the section's entries verbatim to
  the new file under the 0.42.1 move check, replace the section with nothing, add the
  `CLAUDE.md` row. TFit instead deletes its amendment paragraph, its stub section and
  its count line; its file is already in place. `ENV_GOTCHAS.md` and `RETROS.md` stay
  TFit's own arrangement (§97.8 ruling 6).

**An entry grammar, proposed with it.** The new file's header prescribes one prefix —
the number, a full stop, a space, at line start — and the observer's `docs-check` gains
a third line read from the file at the ref: open entries, highest id over both files,
duplicate ids (`none` is the pass). That replaces a prose assertion two adopters cannot
run the same way with one that runs at every close. Cost: chainmail's prefix changes
from `- 9. ` to `9. ` and ai-news's three entries are numbered, both a rewrite the
verbatim move does not cover, so each is shown to the owner as its own hunk; proof cases
and mutations in `tools/close-out-check.py`.

### 100.3 Template comments — measured

31 comments in six templates, 29,995 bytes. The index template is 10,100 bytes with
them and 669 without; *Records* is 20,012 and 4,487 (§99.1). Sorted by reading each one
(the build re-reads clause by clause; this is the count, not the verdict):

| class | count | which |
|---|---|---|
| setup's instruction only | 9 | `CLAUDE` L90; index L53; `SDLC` L175, L212, L395; `TESTING` L29, L46, L77, L171 |
| a standing rule with no other home | 8 | `CLAUDE` L164; contract L30, L49; index L7, L74, L156; `SDLC` L228, L383 |
| setup's instruction with a standing clause inside | 8 | `CLAUDE` L110; index L103; `SDLC` L198, L240, L319, L348, L406; `TESTING` L159 |
| restates a rule whose home is `SDLC.md` body | 5 | index L13, L37, L80, L116, L143 |
| left as a comment | 1 | `README` L5 — not a loaded file, and invisible when rendered is the point |

**What the adopters hold.** 24 rule phrases taken from the 21 standing or mixed
comments, searched by exact phrase (a rule kept in other words reads as absent, so
these are upper bounds on loss):

- chainmail holds 24 of 24, as comments, at a cost of 15,588 bytes in *Records* and
  9,100 in the index.
- TFit holds 10 and ai-news 8. Missing at both by phrase: the *Agent CLI* line's
  re-run-setup rule, the START HERE shape, what a backlog entry carries, the Notes
  length, a declined control keeps its dated line, the contract's "an entry nobody
  ruled on", one row per new spec, re-prove after a harness edit.
- 15 of the 24 phrases occur nowhere outside a comment in the kit. Nine have a body or
  command home already, which is the fourth class.
- **The `Hook re-derive declined:` rule is in the installed `sdlc-update.md`**, so no
  adopter lost it; §99.7 called its comment the only home, which holds for the template
  set alone.

### 100.4 Template comments — design

A comment is one of two things, and the template says which:

1. **`<!-- SETUP: … -->` — an instruction to `/sdlc-setup`.** Setup deletes it when it
   resolves the placeholder it sits under. The exit check gains
   `grep -rc '<!-- SETUP:'` over the instantiated files beside the `{{` search; zero is
   the pass. `/kit-check`'s census asserts every `<!--` in `templates/*.md` is either
   tagged or on a one-entry allow-list (the README's).
2. **Everything a later reader needs is body text.** The eight unhomed rules move into
   the body where they are loaded on purpose and counted; each standing clause is cut
   out of its mixed comment and joins them; the five restatements become one line
   pointing at the rule's home. Three notes share one clause ("declined, with the date,
   and the line stays"), stated once in the *Records* preamble.

- **The backlog comment (index L80) does not move into the index.** It becomes the
  header of `spec/BACKLOG.md`, which is why this is built with §100.2.
- **Size.** Not measured, because the body text is not written. The removable classes
  are the 9 setup-only comments, the setup part of the 8 mixed ones and all but a line
  of the 5 restatements. The build states the before and after of each loaded file and
  of each adopter, and a rule that grows a loaded file past what it removes is reported.
- **Fold cost, stated.** chainmail folded 32 of 35 template hunks by exact match because
  it kept the comments (§99.1 C4). After this, a hunk lying wholly inside a `SETUP:`
  comment matches nothing in any project. `/sdlc-update` says so and skips it; when such
  a hunk changes what a resolved note must state, the version note carries it, as it
  has for the two adopters that never held the comments.
- **Reaching the adopters.** New body text arrives as ordinary template hunks, and each
  moved rule gets a marker row so the table finds it at any later update. The update
  note offers chainmail the removal of its tagged comments as one decision.

### 100.5 Marker rows for rules older than 0.15.0 — measured, and the method

The table starts at 0.15.0 (two 0.9.0 rows since 0.42.1). TFit adopted at 0.1.0 and
ai-news on 2026-08-03, both before it; chainmail adopted at 0.33.0 from the whole
template.

- `SDLC.template.md` at v0.14.1 was 23 KB and holds 35 distinct bold phrases; 30
  survive verbatim in today's template. Absent by exact phrase: **TFit 13, ai-news 6,
  chainmail 0**. chainmail is the method's control and reads as it should.
- The 13 and 6 are candidates. Several are spans between two bold runs, not rules, and
  TFit rewords freely. Named ones that are rules: the hotfix exception, parallelism is
  read-only fan-out, the baseline moves by procedure, "what did this deploy turn on",
  and the three-consecutive-slices gotcha rule.
- Bold phrases are a proxy for rules; an unbolded rule is not in the 35.

Method for the build: read the v0.14.1 template whole, list each rule that survives
today, date it with `git log -S`, choose a marker that occurs once, and add the row.
At most a few dozen rows, in a command read only during an update. The README's
sentence on where the table starts then goes.

### 100.6 Clocks, pre-registered

- **The backlog file.** A layout, not a control: no catch is expected. It fails on any
  denominator defect in two arcs from release — a duplicate or re-minted id, an owed
  item written to the index, a phase-close count that disagrees with the file.
- **The entry line in `docs-check`** (if ruled): §16, two arcs. Catch: a `duplicates`
  reading other than `none`, or an entry the count shows was added without a number.
- **The `SETUP:` exit check.** Catch: a non-zero count at a setup or an update. Read as
  a fix to the placeholder contract; no clock.
- **The marker rows.** Catch: an update whose walk reports a pre-0.15.0 rule missing
  that the project then folds. One update per adopter is the whole reading.

### 100.7 Decisions put to the owner

1. **The layout:** `spec/BACKLOG.md` for every project. *Recommended.* The alternatives
   are an optional split (two layouts, every denominator twice) or leaving it as TFit's
   amendment (hand-folds at every update, on the one adopter that updates most).
2. **The entry grammar and the observer's third line.** *Recommended*, and the larger
   half of the build: it is the only part that adds a check.
3. **Uniqueness and the maximum read over `BACKLOG.md` and the history file together.**
   *Recommended*; measured clean at TFit.
4. **The line budget sums the two files and stays 25; the backlog's bytes are reported
   with no threshold.** *Recommended.* No arc has data for a threshold.
5. **The friction log stays in the index.** *Recommended.* It is the largest index
   section at chainmail (9,278 of 25,327 bytes) and the same argument applies to it,
   but no adopter is over budget because of it and one population moves per release.
6. **Comments: the `SETUP:` tag, the exit check, the census, standing rules into body
   text.** *Recommended.*
7. **Marker rows for every surviving pre-0.15.0 rule**, not only the ones measured
   missing. *Recommended*: the table's denominator becomes "rules".
8. **One release, 0.43.0, built in this order:** comments, then the backlog file (it
   edits the text the first step leaves), then the marker rows (they quote the final
   text). *Recommended* — §97.7 ruling 5 said the backlog takes its own release, and
   this reverses that for one reason: both rewrite the index template, and three
   adopters pay one update instead of two.

### 100.8 Ruled 2026-11-28

All eight as recommended. The layout is `spec/BACKLOG.md` for every project (1); the
entry grammar and the observer's third line are built (2); uniqueness and the maximum
read over both files (3); the line budget sums the two files at 25 and the backlog's
bytes are reported with no threshold (4); the friction log stays in the index (5);
comments are tagged `SETUP:`, checked at setup's exit and by the census, and standing
rules become body text (6); every surviving pre-0.15.0 rule gets a marker row (7); one
release, 0.43.0, in the order comments, backlog, marker rows (8).

---

## 101. The §100 batch built for 0.43.0 — 2026-11-28, on branch `0.43.0`, unreleased

Built the day it was ruled. 24 files changed, one new (`BACKLOG.template.md`). Nothing
forks by CLI. Not committed, and the release `/kit-check` has not run.

### 101.1 What landed

| §100 item | where |
|---|---|
| the backlog's file | new `BACKLOG.template.md`; `PROJECT_INDEX.template.md` loses the section; `CLAUDE.template.md` gains the row; `SDLC.template.md` slice step 5, step 12, phase-end step 6, four *Bookkeeping rules* bullets |
| each denominator of §100.2 | `end-slice.md` step 9; `end-phase.md` reconcile subject 1, the index bullet, a new backlog bullet, retirement, the `docs-check` bullet; `plan-phase.md` step 1; `next-slice.md` step 1; `sdlc-retro.md` steps 1 and 6; `sdlc-setup.md` both modes |
| the entry grammar and the third line | `close-out.template.sh`; `tools/close-out-check.py` |
| comments sorted | all five loaded templates; `sdlc-setup.md` close-out step 0; `KIT_INVARIANTS.md` invariant 4; `/kit-check`'s census; root `CLAUDE.md` invariant 1 |
| marker rows | `sdlc-update.md` step 4: 24 rows older than 0.15.0, six for 0.43.0, three markers moved |
| the update | `sdlc-update.md` step 4 (a hunk inside a `SETUP:` comment is skipped), step 5's 0.43.0 note, step 6's write exceptions; root README steps 4 and 6 |

### 101.2 The observer

```
backlog: OK - 248 open of 250 entries, highest id 522; spec/BACKLOG.md 173545 bytes (+0 in HEAD), no id used twice
```

- That is the first adopter's `main`, read from a throwaway clone in 0.48 s. It found
  two entries carrying a closing marker that the stub in its index counts as open
  ("250 open entries"): the second home was already wrong by two.
- The other statuses are `DUPLICATE` (a number twice in the file, or once there and
  once retired), `UNNUMBERED` (an entry written as a bullet) and `n/a` (no
  `spec/BACKLOG.md` at the ref, the layout before 0.43.0).
- A history file from before 0.43.0 holds entries as `- 9. …`; its numbers are read
  with or without the bullet, and it is never rewritten.
- The first line sums the lines added to the index and the backlog. The `n/a` message
  and both budget messages name both files.
- `tools/close-out-check.py`: 8 new docs cases and 15 new mutations, all caught; four
  older mutation anchors moved with the edit. Green at 28 unit + 24 docs cases, the
  worktree pass, 43 mutations. Median docs invocation 289 ms against 1,000.
- One departure from §100.2: the duplicate check does not look for a number twice
  *inside* the history file. A renumbered entry leaves a pointer at its old number,
  and a pointer line there would read as a collision.

### 101.3 Comments — what the sort did to size

Census after the build: 18 `SETUP:` comments in four templates, one untagged
(`README.template.md`'s, allowed). Bytes, each file as setup leaves it — comments
deleted — before and after:

| file | before | after |
|---|---|---|
| `spec/SDLC.md` *Records* | 4,477 | 6,180 |
| `spec/PROJECT_INDEX.md` | 659 | 3,015 |
| `CLAUDE.md` | 7,333 | 8,030 |
| `spec/PRODUCT_CONTRACT.md` | 2,256 | 3,368 |
| `spec/TESTING.md` | 6,557 | 6,845 |

- **Every loaded file grows for a project whose setup had deleted the comments**,
  about 4.8 KB over the three loaded at every slice. That is the price of the rules
  those projects were missing, and §100.4 said it would be reported.
- A project that kept the comments shrinks: the *Records* template is 20,268 bytes
  with comments and 6,180 without, the index 4,672 and 3,015.
- Rules that moved to body text and had no other home: the *Agent CLI* line's
  re-run-setup clause; the START HERE, Phase History, gotchas and Notes shapes; the
  friction log's two shapes; a declined control keeps its dated line; whoever changes
  an artifact updates its note; the floor only ever raises; the approved-libraries and
  model-pin records are claim-only; the contract's entry grammar and "an entry nobody
  ruled on"; one row per new spec; a harness check is re-proven after an edit; what a
  runtime-conventions bullet names. *One number, one home* is a new *Bookkeeping
  rules* bullet; it had been stated only for the floor.

### 101.4 Marker rows

81 rows, from 51; `tools/rederive-check.py` green, each marker once in the template.
The proof failed first on the three reworded rules (0.23.0, 0.27.0, 0.41.0), as §100.2
predicted, and their markers moved. The 24 older rows run from 0.2.0 to 0.14.0. Two
candidates got no row: "tagged measured or estimated" wraps across a line in today's
template, and "closed-phase detail archived" was replaced by 0.42.0's rules.

### 101.5 Clocks for the new rules — as pre-registered in §100.6

Unchanged from §100.6, starting at the first arc an adopter runs on 0.43.0.

### 101.6 Owed

- The release `/kit-check`. The mechanical checks run so far: the comment census, the
  manifest (46 of 46 against the working tree, text mode, listed equals actual), the
  README tree, `close-out-check`, `rederive-check` and `shipped-lint-check`. The other
  seven suites were not run; no file they test changed.
- The commit, the tag and the release.
- Three adopter updates, each with the backlog move and the comment decision. The
  first adopter's is the removal of its own amendment; chainmail's is the comment
  removal and a prefix change on nine entries; ai-news's three entries get numbers.

### 101.7 The release `/kit-check` — 2026-11-28

Full pass. Mechanical: manifest 46 of 46 (text mode, LF; rebuilt after the fixes
below), the `{{` census (`sdlc-setup.md` only), the comment census (one untagged line,
`README.template.md`'s; three tagged comments read, all setup's, the floor's rules
present as body text at *Coverage floor*), the README tree (every file under a named
entry or a directory entry; the unmatched names are install destinations). Reading
passes: 1, 3, 5, 11, 12, 15, 16 and the lens map pass; 2, 6, 7, 8, 13, 14 found.
Sixteen findings, all fixed in the session, every one where 0.43.0's new file or its
comment sort did not reach a statement that derives from it:

- **14, the one that mattered.** The `DUPLICATE` fix — renumber and "leave a pointer
  at the old number" — could never reach `OK`: no pointer shape was defined, and any
  line starting with the old number is an entry, so the number stayed used twice (a
  bullet pointer read `UNNUMBERED` instead). §101.2 saw this for the history file and
  exempted it there; the backlog carried no exemption. Fixed by a shape in
  `BACKLOG.template.md` — `251. (was 37) …`, no line left at the old number — and the
  same words in the checker's message, `end-slice.md` (twice) and `end-phase.md`.
  `tools/close-out-check.py` gains `backlog_renumbered_with_was_clears`; the old
  fixture renumbered without a pointer, so the suite could not see it.
- **2.** `end-slice.md`'s hand-back said "both" docs-budget lines against step 9's
  three. `sdlc-update.md`'s decline placement ("where the template says it goes") and
  its `Fold marker answered:` placement pointed at text only the deleted comment held;
  *Records* now states both.
- **6 / 7.** Setup's Existing mode named a `BACKLOG.md` collision "as step 1 puts" it,
  but step 1 only surveys, and its survey did not look for one: the collision would
  have surfaced at generation, after the feedback halt. Step 1 and step 2 now name it.
  `sdlc-retro.md`'s instantiated-file list and its docs commit both lacked
  `spec/BACKLOG.md`. `sdlc-setup.md`'s guard-note list said the comment "travels into
  `spec/SDLC.md`"; it is now deleted at close-out. `sdlc-update.md`'s 0.37.0 bullet
  named slice step 6 by its retired meaning.
- **8.** The root README's *Touch nothing project-owned* omitted `spec/BACKLOG.md`, and
  its SETUP-hunk skip lacked the command's exception for a project that kept its
  comments.
- **13.** Setup's `SETUP:` grep sees only a comment's first line; a deletion that
  stopped short leaves a tail it reads as gone. A `-->` count joins it, in the command
  and the ledger. `/sdlc-update`'s two move checks (0.42.0, 0.43.0) were in neither
  denominator; the ledger and `/kit-check` now name them instances of the phase close's.
  `/kit-check`'s list lacked the ledger's 0.42.1 friction-sum clause.
- **Not invariant-scoped.** CHANGELOG had lost its `## 0.42.1` heading in the 0.43.0
  build, so 0.42.1's notes read as 0.43.0's. The 0.43.0 backlog fold marker nested
  backticks; it is now `The deferred backlog is`, once in the template.
- **Left as recorded, not changed.** §100.6 says the `SETUP:` check's catch can occur
  "at a setup or an update"; no update step runs that grep — the update's removal
  offer counts `<!--` with no exit condition. The clock reads setups only until a
  ruling says otherwise. Existing mode gives `{{NOTES}}` no explicit instruction
  (predates 0.43.0).

Suites, run one at a time, every one exit 0; the six from `impact` on ran after the
fixes above, so `close-out` and `rederive` read the edited files:

| suite | result |
|---|---|
| `tdd-guard-check` | 153 + 143 cases, 64 mutations caught, 240 s |
| `gate-hook-check` | six suite × parser runs, 6 mutations caught |
| `tdd-guard-claude-check` | 121 cases, 57 mutations caught |
| `skill-ledger-check` | 18 cases, 0 failed |
| `impact-check` | 43 cases, 54 mutations caught |
| `close-out-check` | 28 unit + 25 docs cases, the worktree pass, 43 mutations caught |
| `shipped-lint-check` | 4 files, 5 mutations caught |
| `rederive-check` | 8 cases, 81 fold-marker rows, 7 mutations caught |
| `sdlc-state-check` | 42 cases, 12 mutations caught |
| `cosmetic-check` | 343 cases on typescript 5.9.3 and 6.0.3, JDK and .NET present, 20 mutations caught, nothing SKIPPED |

Owed now: the commit, the tag and the release, then the three adopter updates (§101.6).

### 101.8 Released — 2026-11-28

Commit 3312fff, fast-forwarded onto `main`; annotated tag `v0.43.0`; release run
46194574641 green on its first run. The published archive was downloaded and checked:
both checksums OK, `VERSION` 0.43.0, `MANIFEST.sha256` 46 of 46 inside the unpacked
tarball, 47 files with the manifest, `templates/BACKLOG.template.md` present. Owed: the
three adopter updates of §101.6, each with the backlog move and the comment decision.

### 101.9 The 0.43.0 update runs — 2026-11-28, three PRs open

TFit [tfit-qa-app#79](https://github.com/ghostpencil/tfit-qa-app/pull/79), chainmail
[chainmail-webfactory#7](https://github.com/ghostpencil/chainmail-webfactory/pull/7),
ai-news [ai-news-dashboard#27](https://github.com/ghostpencil/ai-news-dashboard/pull/27),
each 0.42.0 → 0.43.0, none merged. Each run reports both stamps at 0.43.0, the bundle 46
of 46 (47 files), zero `{{` and zero `<!-- SETUP:`, kit-owned files byte-identical, all
81 fold markers present or answered, and the guard re-derived for 0.42.1's message with
0 conflicts (TFit's leading-`cd` amendment carried).

| | TFit | chainmail | ai-news |
|---|---|---|---|
| classification (old manifest) | 21 / 0 / 1 unknown (its own) | 19 / 0 | 20 / 0 |
| `backlog:` after | OK — 248 open of 250, highest 522 | OK — 9 of 9, highest 19 | OK — 3 of 3, highest 3 |
| migration | amendment retired, 250 entries byte-identical | 10 lines moved, bullet prefix dropped | 3 moved, then numbered |
| comments | not held; 2 left in the contract | 29 removed: *Records* 39,295 → 25,325, index 25,327 → 14,827 | not held; 3 left |
| markers answered | 9 (7 more were held but wrapped) | 0 (1 rewrapped) | 1 (17 folded, 10 of them pre-0.15.0) |
| gate | 5,224 passed + 2 skipped; CI pending at writing | 216/216, coverage above floor; CI pass | 104 tests; CI pass |

The pre-0.15.0 marker rows did what §100.6 registered: ai-news folded ten rules from
0.3.0–0.11.0 that its spec had dropped or wrapped out of reach. That clock is read.

**Defects the runs measured, none yet ruled:**

1. **"An entry is one line" holds at no adopter.** TFit has 886 continuation lines,
   chainmail entries wrap over 2–9, ai-news's three wrap. §100.1's "one line each" for
   TFit was wrong. The 0.43.0 note moves entries verbatim and says nothing about joining.
   The count is right (it reads the prefix), but `close-out.template.sh:243-245` looks for
   the closing marker on the numbered line only: an entry closed on a continuation line
   counts open and never retires. Read from the code at ai-news; no instance yet.
2. **A non-entry line in the old section reads `UNNUMBERED` after the move.** chainmail's
   "New entries continue at 19" (a stale second home for the maximum) did; the note does
   not say to drop such lines.
3. **The comment-removal rule is too strict as written.** "Matching the installed
   version's template" would keep six unedited kit comments at chainmail: four where
   setup had resolved a placeholder inside the comment, two in older releases' wording.
4. **The hook walk-through's `py_compile` writes `.github/hooks/__pycache__`**, which a
   broad `git add` ships. Deleted by hand at chainmail.
5. **The migration commit reads `docs budget: OVER`** (ai-news 42 lines, chainmail 87);
   the note does not say that one-time reading is expected.
6. **`Fold marker answered:` lines grow *Records*.** TFit's nine added 2,482 bytes and
   put *Records* at 42,316 of 40,000, so `docs-check` reads `ABOVE`. The placement is
   `sdlc-update.md`'s since 0.41.0 and the template's since §101.7; a loaded section is the
   wrong home for a record only an update reads.
7. **Wrapped lines hide markers** — seven at TFit, two at ai-news. The table states the
   risk; it is now the common case, not the exception.

Owed: the owner's merges and the decisions each PR lists (remaining contract comments at
TFit and ai-news; reflowing wrapped entries; TFit's *Records* `ABOVE`; chainmail's
quoted-pipe friction entry; ai-news's START HERE line); then the post-merge check (stamps,
bundles, clean `main`); then a ruling on 1–7.

**Merged and verified 2026-11-28, one at a time:** chainmail `8f0e067`, ai-news
`b1ba66b`, TFit `9cca2b7` (CI gate pass on each first). Each `main`: both stamps
0.43.0, bundle 46 of 46 with 47 files and no `__pycache__`, zero `SETUP:` in `spec/`
and `CLAUDE.md`, zero `{{` in the instantiated files, clean tree. (ai-news's two
2026-08 retro reports quote placeholder names; untouched since they were written.
TFit's `.github/hooks/__pycache__` is from 2026-11-02 and git-ignored.) The PRs'
listed decisions were not taken by the merge and stay the owner's. Owed: a ruling on
1–7.

**The PRs' owed decisions, taken 2026-11-28** at the owner's request ("decide on what is
best for the project and the kit"), each in a follow-up PR with a comment on the original:
TFit [#80](https://github.com/ghostpencil/tfit-qa-app/pull/80), chainmail
[#8](https://github.com/ghostpencil/chainmail-webfactory/pull/8), ai-news
[#28](https://github.com/ghostpencil/ai-news-dashboard/pull/28).

- **Leftover template comments (TFit 2, ai-news 3): removed**, each checked against the
  body text beside it first.
- **Wrapped backlog entries, all three: not reflowed.** Measured: no closing marker on a
  continuation line at any adopter, so nothing is miscounted today. TFit's entries carry
  sub-bullets, blank-line paragraphs and indented detail (1,229 lines for 250 entries);
  joining them would destroy them. **The kit's rule is the defect, not the entries:**
  item 1 above is now directed at the template — an entry *starts* on a line with its
  number and may continue below it; its closing marker goes on that numbered line, and
  the checker should say so loudly when it finds one on a continuation line.
- **TFit's *Records* `ABOVE`: accepted, no trim.** The ten `Fold marker answered:` lines
  are about 2 KB and only `/sdlc-update` reads them; rewording the project's lines saves
  about 1 KB and leaves it above. **Item 6 is directed at the kit:** those lines need a
  home outside *Records*.
- **chainmail's quoted-pipe friction entry: closed `ruled unpreventable`**, citing 0.42.1.
  The guard re-derive stays.
- **ai-news's START HERE: rewritten** to point at `spec/BACKLOG.md` with no count (it
  also asked for a Phase 05 retro that ran 2026-08-17). The model-pin fold answer is
  confirmed.

Owed: the three follow-up merges; building items 1 and 6 in the kit (with 2–5 and 7) as
the next patch release.

Follow-ups merged and verified the same day: chainmail `09a05b2`, ai-news `e6cf615`,
TFit `6977220`; each `main` clean, `backlog: OK`.

## 102. 0.43.1 — the seven §101.9 items built — 2026-11-28, branch `0.43.1`

| item | built |
|---|---|
| 1 | an entry *starts* on its numbered line and closes there (`BACKLOG.template.md`, *Bookkeeping rules*, `end-slice`, `end-phase`, setup's Existing seed); `docs-check` reads `MISPLACED` for a closing marker on an open entry's continuation line, a heading ends an entry |
| 2, 3, 5 | the 0.43.0 note: non-entry lines in the old section; a comment matching an older release's template, or setup's placeholder rewording, is the kit's; the move commit's one-time `OVER` |
| 4 | the walk-through parses a `.py` with `ast.parse`, writing nothing |
| 6 | `Fold marker answered:` lines live in `spec/PROJECT_INDEX_HISTORY.md` under *Fold markers answered*; the 0.43.1 note moves existing ones on the owner's yes, under the move check; the history header, `/end-phase` and the `CLAUDE.md` row name the new reader |
| 7 | step 4's search folds line breaks, CRs and tabs, and reads the marker from a file |

- **Measured before release:** the new checker reads `OK` on all three adopters'
  `main` (TFit's 1,229 backlog lines included), so nothing is flagged that is not
  wrong. `close-out-check` 28 unit + 28 docs cases, 47 mutations caught (four new);
  `rederive-check` 84 marker rows; `shipped-lint-check` green.
- **The 0.27.0 marker moved** to `with its number, a full stop and a space, and the
  number` — a substring of the 0.43.0 wording, so adopters already on 0.43.0 are not
  re-asked a rule they hold.
- **Release review** (one reader over the diff, invariants 2, 8, 13, 14 and the awk):
  nine findings, all fixed. The serious one was mine: a heredoc patch turned step 4's
  `'\r\n'` into a real line break inside the shipped command, the trap memory already
  records — the manifest hashed the broken text cleanly. Fixed with the editor.
- **Scoped, not a full `/kit-check`:** reading passes 1, 3, 5, 9–12, 15, 16 and the
  lens map were not re-run; no file they read changed except as listed. Suites not
  re-run (`gate-hook`, both `tdd-guard`, `skill-ledger`, `impact`, `sdlc-state`,
  `cosmetic`): no file they test changed.

### 102.1 Released — 2026-11-28

Commits d077d98 and 3f1a5c4 fast-forwarded onto `main`; annotated tag `v0.43.1`; release
run 46199639211 green on its first run. The published archive was downloaded and
checked: both checksums OK, `VERSION` 0.43.1, `MANIFEST.sha256` 46 of 46 inside the
unpacked tarball, 47 files, and step 4's marker command shipped with literal `\r\n\t`
(read with `od -c`). Owed: the three adopter updates to 0.43.1.

### 102.2 The 0.43.1 update runs — 2026-11-28, three PRs open

TFit [tfit-qa-app#81](https://github.com/ghostpencil/tfit-qa-app/pull/81), chainmail
[chainmail-webfactory#9](https://github.com/ghostpencil/chainmail-webfactory/pull/9),
ai-news [ai-news-dashboard#29](https://github.com/ghostpencil/ai-news-dashboard/pull/29).
Each: 0 drifted, hooks CURRENT, the three 0.43.1 folds in, all 84 markers present or
answered under the folded search, stamps 0.43.1, bundle 46 of 46, `backlog: OK`, gate
green locally (TFit 5,224 + 2 skipped; chainmail 216; ai-news 104).

- **The answered-marker move:** TFit moved 10 lines (1,961 bytes); *Records* 42,316 →
  40,504, still `ABOVE` by 504 — the rest waits for the next phase close's move check.
  ai-news moved 1 and its *Records* grew 47 bytes, because the new preamble sentence is
  longer than the line it displaced; the note's "shrinks by what moved" is true of the
  moved bytes only (measured, minor). chainmail had none.
- No kit defect found by any run.

**Merged and verified 2026-11-28, one at a time, each after its CI gate passed:**
chainmail `1ade7ab`, ai-news `a97780e`, TFit `d32676c`. Each `main`: both stamps 0.43.1,
bundle 46 of 46 with 47 files and no `__pycache__`, zero `{{` and `SETUP:`, `backlog:
OK`, clean tree. TFit's *Records* reads `ABOVE` at 40,504 until its next phase close.
Nothing owed on the updates.

---

## 103. Issues #23–#26 triaged — a fourth adopter's first four arcs: most stand, the
## costliest are records nothing reads, and four collide with something already
## decided — 2026-12-02, ruled the same day

Four issues from a **fourth adopter**, open and unanswered until now, verified against
the tree at f2e2c07 (0.43.1) and, where it helped, against the adopter's own clone:

| issue | filed | arc | kit | shape |
|---|---|---|---|---|
| #23 | 2026-11-29 | Phase 01 retro | 0.43.1 | eight findings |
| #24 | 2026-11-29 | Phase 02 close | 0.43.1 | five findings, sent as an issue in place of a retro |
| #26 | 2026-12-02 | Phase 03 retro (run 2026-11-30, filed late) | 0.43.1 | eight findings |
| #25 | 2026-12-02 | Phase 04 retro | 0.43.1 | nine findings |

**The adopter.** agentic-sdlc-bench: a Python 3.11 stdlib CLI on Claude Code under
Windows 11 with Git Bash, adopted in New Project mode on 2026-11-28 — the first
new-project adoption to file a report, and the first adopter never to have run a release
older than the current one. Its clone sits beside this repository. Four phases closed in
five days (6, then an unreported count, then 15, then 26 slice records; 0 → 1,523 tests).
The guard has been in logging mode throughout; the hook has used the opt-in ruff variant
since Phase 04.

Thirty findings, about twenty distinct. The repeats: the guard's `VIOLATION` lines
(#23 f7, #26 f5, #25 f6); the edit-time hook's half-way states (#23 f6, #24 f4, #24 f5,
#26 f4, #25 f7); acceptance before the whole-arc review (#26 f1, #25 f3); slice size
(#26 f3, #25 f4); delegated acceptance and the owner-shell command form (#23 f5, #24 f3,
#26 f7); the entry-point logger (#24 f1, #26 f7); `lenses:` length (#26 f8, #25 f9).

**Their themes, and what the triage adds.** #23: *obligations written in one place and
needed in another, with nothing carrying them across.* #26: *checks anchored to the
moment a thing is written, not to the moment it stops being true.* #25: *records
produced without a reader.* The three are one observation at three distances, and the
triage finds it once more inside the kit: a logging-mode violation is not only unread at
close, it is **unspoken at the moment it happens** (A, below), so the one party that
could act on it in the session is the one party never told.

### 103.1 The verdicts

**A — the guard's `VIOLATION` lines (#23 f7, #26 f5, #25 f6). STANDS, and is worse than
filed.**
- `commands/end-slice.md` step 1 counts only `paused: unguarded production write` lines;
  `commands/sdlc-retro.md` reads the same lines beside each pause; no command reads
  `VIOLATION`. `commands/sdlc-setup.md` says deny "is armed by the owner after reading a
  few sessions of `.git/sdlc-tdd/guard.log`", and no later step gives that read an
  occasion.
- `templates/tdd-guard-claude.template.py`, the pre-write branch: armed, it emits a
  denial the model reads; in logging mode it runs `mark("prod-write-observed")` and
  `log("VIOLATION …")` and exits — nothing is spoken. The guard doctrine (§40–§44)
  says refusals and counted observations are spoken, never log-only; a logging-mode violation
  is neither a refusal nor a counted run, and fell between the two.
- Measured in the adopter's clone: 26 `VIOLATION` lines in a 706 KB log, against 721
  counted REDs. The shape is constant — a test edit, a GREEN, then a production write —
  which is a refactor without its licence or a test written after the code.
- Fix: count the lines at slice close beside the paused count; one line at phase close
  (`guard mode: logging since <date>, N violations this arc — arm deny?`), which is the
  occasion setup promised. Whether logging mode should also speak is a guard change with
  proof cases, put separately (103.5 item 4).

**B — `not exercised:` clauses reach nothing (#25 f1). STANDS as filed.**
`end-slice.md` step 6 makes the half mandatory; `end-phase.md` step 3 lists "the phase's
user-visible behaviors from the spec's acceptance checklist, plus any live-data notes".
Seventeen of twenty-three code slices deferred the real container to acceptance; three
named the fact that broke. The fix is one `git log` search at step 3, grouped by the
dependency named, and its twin in `templates/SDLC.template.md` *Phase end*. The optional
third part — three slices running naming one dependency is friction — rides on the
existing three-slice skip rule in step 9 and costs one clause.

**C — CI is never read at slice close (#25 f2). STANDS; the fix needs a third outcome.**
- `end-slice.md` step 2 and `end-phase.md` step 2 both say CI is authoritative; only
  `end-phase.md` step 6 reads it (`gh pr checks`). `end-slice.md` step 10 pushes and
  hands back. Three slices closed green on Windows with Linux CI red.
- The filed fix assumes a run exists for every pushed head. `plan-phase.md`'s testability
  sweep already records that CI may run only on the main branch, and `spec/SDLC.md`
  *Shape* makes the draft PR optional. So the read has three outcomes, each stated:
  green, red (the next slice's first work), and `CI not observed — no run for this head`,
  which is never rendered as complete.
- The adopter's own first command shape read a green head as unobserved three times
  (`gh run list --branch … --commit …` returned nothing). The recipe carries the
  measured shape and that failure.

**D — a backlog entry addressed to a later slice (#23 f2). STANDS; take the reader
side.** `next-slice.md` step 1 says not to load the backlog and to read "that one entry"
— which presumes something told the slice the entry exists. The writer-side fix
(`/end-slice` forwards a pointer into the phase spec) is a rule the closing session must
remember. The reader-side fix is a search `/next-slice` runs for its own slice ID, which
is the existing "search, never load" rule with one more pattern.

**E — a Runtime Convention violation defers as style (#23 f3). STANDS as filed.** The
override in `end-slice.md` step 4 and `end-phase.md` step 7 names only "a **ratified spec
decision**". A convention the owner recorded at setup is the same kind of thing — an
owner ruling — and `diff-review`'s Standards axis already reads `CLAUDE.md` *Runtime
Conventions* first. The lens half (check the entry point's handler setup, not only the
diff) is absence, which no diff shows; halt 4's log rule caught it, as designed, one arc
late.

**F — acceptance precedes the whole-arc review (#26 f1, #25 f3). STANDS; the fix is
bound by a standing decision.**
- Step order in `end-phase.md` is 3 (acceptance), 4 (PR), 5 (whole-arc review), 6 (merge).
  Step 6 says of a review that added a file after acceptance: "No halt is added and
  nothing gates on it." Phase 03 merged two slices and a fix the owner never exercised;
  Phase 04 merged three must-fix defects on the acceptance surface and an amended
  ratified decision.
- "Five halts and no sixth" stands (§56 report §11, §57). A re-verdict of the touched
  checklist items, or a recorded waiver (`acceptance delta waived — <reason>`), taken
  **inside** halt 5's conversation, is not a sixth halt: it is the merge decision asked
  with its missing input. Moving the review before acceptance is the alternative; the
  whole-arc review's catch history is the argument against, and #26 makes it too.
- #25's addition stands: a must-fix deferred past the merge carries any operating
  restriction it implies into the merge hand-back as its own line.

**G — the edit-time hook's half-way states (five filings). The first ask already ships;
three real gaps remain.**
- `reference/GATE_RECIPES.md` (Python) has carried the opt-in
  `--ignore F401,F821,F841` lint variant since 0.35.0, `sdlc-setup.md` step 6 offers it
  and `sdlc-update.md` re-offers it. #26 f4 found this itself; #23 f6 and #24 f4 had
  escalated past it. The adopter's `spec/SDLC.md` now records the variant as adopted.
- **Gap 1, the offer leaves no line.** Setup says *offer* and the template has no slot
  for the answer, so a retro and two issues could not tell *declined* from *never
  offered*. *Records* already says "a missing line and a declined offer are different
  facts"; this offer sat outside that rule.
- **Gap 2, mypy.** The Python typecheck block has one remedy, "a project where that
  bites leaves mypy to the gate". About 255 `name-defined` blocks in Phase 04 after the
  ruff variant was adopted. `templates/claude-gate.template.sh` already has a
  non-blocking channel (`tn`, returned as `additionalContext`), so an opt-in block that
  runs mypy with `--disable-error-code name-defined` — and, for a file matching
  `TEST_PATH_PATTERN`, reports type errors as a note at exit 0 (#24 f5, the red-first
  test) — is a recipe block, not a template change. Same cost statement as the ruff
  variant: the gate still runs full mypy.
- **Gap 3, a false sentence.** `GATE_RECIPES.md` and `next-slice.md` step 4 both say the
  providers-first, one-edit-per-file ordering "costs nothing in any language". One edit
  spanning the import block and a use site 600 lines below is not free, and when both
  halves are in one file neither order avoids the block.

**H — slice size is asserted, never measured (#26 f3, #25 f4). STANDS; one premise is
half false and the bound is one adopter's.**
- `plan-phase.md` step 5 says slices are one-session-sized "(step 4's testability sweep
  is the check)". That sweep checks pinnability and observers, not size. Nothing does.
- "`next-slice.md` §2 does not mention splitting at all" is true of §2; the Notes carry
  the mid-slice case ("turns out to hide two behaviors, finish the first"). What has no
  home is a split **at** the scope halt, recorded in the phase spec — which this adopter
  did by hand five times.
- The proposed bound (two behavior groups, four decisions, 23 REDs) is one project's. A
  per-slice line the plan reports — behaviors, decisions, estimated cycles — makes an
  outlier visible to the owner at approval without a threshold the kit cannot defend.

**I — decisions checked against each other, and against what they assume (#26 f2). Half
stands.**
- The feasibility rule in `plan-phase.md` step 4 is scoped "against the codebase". A
  claim about an external CLI, and a measured claim against its raw capture (#25 f8),
  fall outside it. Widening the sentence is cheap and specific — it names an artifact to
  quote.
- The other half asks `/next-slice` to read a slice's decisions against each other. The
  contradiction sweep already asks exactly that at plan time and passed all three cases.
  A second prose question of the kind that just failed is not a fix (the twelfth
  report's theme); held until it has a mechanical shape.
- The testability addition — a ratified test is checked against the phase's own harness
  decisions — is a real third case of the existing "observer that does not run at that
  point" rule, and takes one sentence there.

**J — delegated acceptance and the owner-shell command form (#23 f5, #24 f3, #26 f7).
Two findings; one is the owner's.**
- The command form stands. `end-phase.md` step 3 already treats a command failing in the
  owner's shell as "a defect in the instructions"; it says nothing about the form. One
  short typeable command that writes its own transcript to a file the agent then reads —
  and checks for the interpreter it expected — held across five acceptance passes.
  `bash` from PowerShell opening WSL is already named in setup and the recipes, and
  belongs in this step's sentence too.
- Delegation: halt 4 says the agent does not perform the review on the owner's behalf.
  The owner asked twice, for time. The session improvised a provenance string both
  times. A recorded form makes a delegated acceptance distinguishable from a performed
  one; it also gives the prohibition a sanctioned exit. Not ruled (103.6).

**K — the small ones. Each STANDS as filed.**
- `gh pr merge` with `--delete-branch`, then `git fetch --prune`; keep at the owner's
  word (#23 f4).
- `skills/change-verify/SKILL.md` §3 names the cp1252 gap as a hazard to the verifier's
  evidence, not as a path the product takes when piped (#23 f8). One sentence. This is a
  kit-written skill, so no divergence note is owed.
- The consequence sweep asks whether the phase puts production code under a path the
  guard exempts (#25 f8). The adopter's `scripts/` went from bootstrap scripts to three
  modules, one under coverage, with `GUARD_EXEMPT_PATTERN` unchanged.
- A red whose failure is an interrupt escaping the runner (#26 f6): the guard's
  `is_interrupt` branch is right not to count it; one sentence under *What counts as a
  RED* tells the session to convert it.
- The `lenses:` line carries the verdict and its anchor; the reasoning goes in the
  hand-back (#26 f8, #25 f9). Medians of 549 and 485 characters across two arcs.

### 103.2 What does not survive as filed

- **#25 f5, the pytest RED pattern.** The row is not an oversight. §84.8's measurement
  set, restated in `GATE_RECIPES.md` above the table, counts "an assertion red, a
  missing-module red and a syntax-error red" on purpose: the first red of a new Python
  module is an ImportError at collection, and narrowing the default to `=+ FAILURES =+`
  refuses it for every adopter. The proposed exit-code alternative does not separate the
  cases either — a fixture or setup error exits 1 with an `ERRORS` section. And
  `{{TEST_REPORT_PATTERN}}` is a per-project value, so this owner's ruling ("only a
  behavioral failure is a RED") is one line in their own *Records* today. What stands:
  the recipe offers no strict variant and does not say what the default admits; and the
  adopter's S10 case (`-p no:logging` removing a fixture, five setup errors counted) is
  a red no one intended.
- **#23 f6 and #24 f4, "don't block on F401/F821".** Shipped in 0.35.0; see G.
- **#23 f1, the decision clause with no slice.** Not wrong — already ruled. §93.7 gave
  the plan-time clause enumeration its own design section, held and unwritten. The
  finding is the same defect on a second adopter, at CRITICAL, caught only by the
  whole-arc review. It adds no ruling and raises the section's priority.
- **#26 f8 second half and #25 f9 first half** — quote `docs-check` only when it is not
  OK; fold the index commit into the slice commit. The `loaded size:` line is on a
  running two-arc clock from 0.42.0 (§98.3), and these are that clock's first arcs.
  Whether the line is quoted, and whether it earns its keep, is the reading's question;
  editing the rule in a fix batch would answer it without reading. The docs commit is
  separate because the record check (step 8) runs on the slice commit and `docs-check`
  on the docs commit; folding them is a change to both checks, not to a sentence.

### 103.3 Corroborated

- **The held plan-time boundary prompt (#18, §93.7 ruling 6).** #23 f8's cp1252 crash is
  a platform difference found by luck at the whole-arc review — a second adopter's
  instance of what that prompt would ask.
- **§93.4's class.** #26's theme (checks run once, at creation) is the old-value search
  defect generalized.
- **The whole-arc review and halt 4 against the real system** are named under *What
  worked well* in all three retros, with catches: the D15 gap, three spec conflicts,
  two ledger-corruption paths, and six blockers no fake could show.

### 103.4 Not yet checked

- **Why `backlog:` read `OK` over a broken entry** (#26 f8). A path written with `\t`
  and `\r` read as escapes split a numbered line onto an unindented continuation.
  Whether `templates/close-out.template.sh` should have reported `UNNUMBERED` or
  `MISPLACED` there is unverified, and is a possible checker defect.
- **How many of the adopter's 721 counted REDs were collection or setup errors.** The
  report names seven slices; the log could give the number that decides how much 103.2's
  first item matters.
- **#24 f1 and f2**, the `__main__` logger and `logger.exception` against a no-traceback
  CLI. `GATE_RECIPES.md` recommends `TRY400` for the logging lens, so the second is the
  kit's own recommendation meeting a common CLI promise. Python-specific; at most one
  line in the recipe. Not verified beyond the citation.
- **#26 f6's harness-launched setup answer.** One adopter whose sessions are spawned by
  its own controller. Held.

### 103.5 Dispositions put to the owner

1. **Acceptance ordering (F):** a re-verdict or a recorded waiver for the delta, taken
   inside the merge halt, plus the operating-restriction line — or move the whole-arc
   review before acceptance. *Recommended: the first.*
2. **The pytest default (103.2):** keep counting collection errors and document a strict
   variant with what each admits — or narrow the default. *Recommended: keep and
   document.*
3. **Delegated acceptance (J):** sanction a recorded form, or keep the prohibition as it
   reads. *No recommendation was given.*
4. **Slice sizing (H):** a reported per-slice proxy and the scope-halt split named — or a
   bound that forces a split. *Recommended: the proxy.*

And by precedent, without a ruling of their own:

5. **Reports become files** (84.7(5), 93.5 item 1): #23, #26 and #25 are retros and
   become `FIELD_REPORT_2026-11-29.md`, `FIELD_REPORT_2026-11-30.md` and
   `FIELD_REPORT_2026-12-02.md` — the fourteenth, fifteenth and sixteenth — generalized,
   with README rows and `CLAUDE.md` paragraphs. #24 is findings without a retro and
   stays an issue.
6. **The clock reading is owed and is its own section** (93.5 item 7's precedent). Four
   arcs ran under 0.43.1, so both two-arc clocks are readable: the 0.41.0 rules (§95.3)
   and the 0.42.0 rules (§98.3). It is read before the batch below is tagged, because
   103.2's last item edits text the reading may remove.

### 103.6 Ruled 2026-12-02

Items 1, 2 and 4 as recommended. **Item 3 is not ruled:** the owner said to go with the
recommendations and none was on the table for it, so the delegated-acceptance form stays
out of the batch and is put again, with this session's lean stated so it can be refused:
keep the prohibition's sentence, and add the recorded form for an explicit owner
delegation (`met — agent-run at owner's request (<date>)`, naming the shell it ran in),
because the request has been made twice and an improvised string is the worse record.

**The batch this opens — text and one recipe block, no new machinery:**

| | Change | Homes |
|---|---|---|
| A | Count `VIOLATION` lines at slice close; the arm-deny line at phase close | `end-slice.md` 1, 10; `end-phase.md` 7; `SDLC.template.md` |
| B | The arc's `not exercised:` clauses, grouped, in halt 4's list | `end-phase.md` 3; `SDLC.template.md` *Phase end* |
| C | Read CI after the push and at orient, three outcomes | `end-slice.md` 10; `next-slice.md` 1; `GATE_RECIPES.md`; `SDLC.template.md` |
| D | `/next-slice` searches the backlog for its own slice ID | `next-slice.md` 1; `CLAUDE.template.md`'s spec-loading row |
| E | A Runtime Convention joins the deferral override | `end-slice.md` 4; `end-phase.md` 7; `SDLC.template.md` halt 3 |
| F | Acceptance delta: re-verdict or waiver at the merge halt; the restriction line | `end-phase.md` 5, 6; `SDLC.template.md` *Phase end* |
| G | A *Records* line for the half-way offer; the opt-in mypy block; the false sentence | `sdlc-setup.md` 6; `sdlc-update.md`; `SDLC.template.md` *Records*; `GATE_RECIPES.md`; `next-slice.md` 4 |
| H | The per-slice size line; the scope-halt split | `plan-phase.md` 5; `next-slice.md` 2; `SDLC.template.md` |
| I | Feasibility against external tools and raw captures; a test against its own harness | `plan-phase.md` 4 |
| J | The owner-shell command form | `end-phase.md` 3; `SDLC.template.md` halt 4 |
| K | Branch delete; cp1252 as a product path; the exempt-path question; interrupt reds; verdict-only `lenses:` | `end-phase.md` 6; `change-verify/SKILL.md`; `plan-phase.md` 4; `SDLC.template.md`; `end-slice.md` 4 |
| — | The strict pytest variant, documented beside the default | `GATE_RECIPES.md` |

The homes column is this section's reading, not an edit map (§4a): each is derived
mechanically at build time, with `sdlc-update.md`'s marker table and `UPDATE_NOTES`'
successor in step 5. Every row that adds a rule falls under the §16 regime and gets its
catch criterion written at build, not at its first reading (the 0.36.0–0.37.1 rules are
the standing example of the other order). G's mypy block and any change to what logging
mode speaks (A) touch shipped hook artifacts and carry proof cases in the suites under
`tools/`.

**Owed, in order:** the two items of 103.4 that could change the batch (the `backlog:`
line, the collection-error count); the clock reading (item 6); the build; item 3's
ruling; the three report files (item 5); replies on #23–#26; and the plan-time clause
enumeration's design section, now with two adopters behind it.

### 103.7 The two unchecked items, checked 2026-12-02 — the checker read correctly, and
### the collection-error count reopens ruling 2

**The `backlog:` line (103.4, first item): not a checker defect.** The adopter's commit
`b471e36` wrote one Windows path into three backlog entries with its `\t` and `\r` read
as escapes — a TAB and a bare CR in the middle of each line. The file's line structure
is untouched: 35 lines start with a number, counted with the CR as it is and again with
every CR turned into a newline, and the adopter's own checker run on that commit prints
`backlog: OK - 29 open of 35 entries, highest id 49 … no id used twice`. "A numbered
line split onto an unindented continuation" is what a viewer that honors a bare CR
draws; nothing that reads lines sees it. The line promises a count, a maximum and
uniqueness, and all three were right. What it does not promise is content: a control
character inside an entry. One occurrence on one adopter, from the write route the
heredoc trap already describes; held, no rule.

**The collection-error count (103.4, second item): larger than 103.2 assumed.** Read
from the adopter's guard log (721 counted REDs, 2026-11-29 to 2026-12-02):

- 639 REDs exited 1, **81 exited 2** (pytest's code for a collection error), 1 exited 4.
- Grouped into red-to-green episodes (first RED after a GREEN, to the next GREEN): 579
  episodes. 503 saw only exit-1 reds. 15 saw an exit-2 red and then an exit-1 red before
  the green — the two-step first red the recipe's measurement set had in mind (module
  missing, stub written, assertion fails, implementation). **59 had production writes
  and reached green with no exit-1 red at all** — one in ten: the import failed, the
  implementation was written, the test passed, and no assertion was ever seen to fail.
  32 on 2026-11-29, 18 on 2026-12-01, 9 on 2026-12-02.
- Limits of the reading: the log carries the exit code, not the report, so an exit-1 red
  made only of setup errors (the S10 case) counts here as behavioral, and the 59 is a
  floor on that side; an episode is this section's construction, not the guard's state.

So 103.2's first item stands on its facts — the default is deliberate, the exit code
does not separate setup errors, the value is per-project — and its weight was wrong. The
recipe counts a collection error so that a new module's first red is not refused; on the
only Python adopter measured, that admission licensed the whole implementation four
times as often as it led to a behavioral red. **Ruling 2 was taken on a recommendation
made before this number existed, and is put again:**

- (a) as ruled: keep the default, document a strict variant and what each admits;
- (b) narrow the pytest default to `=+ FAILURES =+`, so a new module needs a stub before
  its first counted red — a cost every Python adopter pays at every new module, and one
  that needs the same measurement on vitest, jest and Maven before it is a kit rule;
- (c) keep counting, and have the guard say what it counted: an exit-2 red on pytest is
  spoken as *counted — a collection error, the assertion has not been seen to fail*, and
  `/end-slice` counts such reds beside the `VIOLATION` lines. A guard change with proof
  cases, and it needs the runner's collection marker as a second per-project pattern.

*Recommended: (a) now, with the strict variant named as the recommended one for a
project whose owner wants a behavioral red, and (c) designed in its own section — it is
the only option that makes the difference visible without refusing a legitimate first
red.* The batch row for the pytest recipe waits on this.

### 103.8 Ruling 2 taken again, 2026-12-02 — (a), with three additions that give the
### strict pattern an occasion

Option (a) of 103.7 alone leaves the strict pattern in `GATE_RECIPES.md`, which an
adopter reads at setup and at update and at no other time; the fourth adopter's owner
reached their ruling by reading a friction log across six slices. Ruled: (a), and with
it —

1. **Setup offers the choice where the runner is pytest**, with what each pattern admits
   stated (the default counts a new module's import failure as a red; the strict one
   needs a stub before the first counted red), and the answer is a line in `spec/SDLC.md`
   *Records* like any other offer — the same shape row G gives the half-way lint variant.
   The strict choice adds a third case to setup's report-pattern proof: a test whose
   import fails must read `NOT counted`.
2. **`/sdlc-update` re-offers it where *Records* carries no such line.** The guard files
   are project-owned and an update already carries the resolved patterns over, so a
   project's choice is never overwritten.
3. **`/end-slice` step 1 counts the reds that were collection errors**, in the pass that
   row A adds for `VIOLATION` lines, and states the number beside the RED evidence. A
   count above zero is the owner's cue. It reads the log and changes no guard. The
   signal is pytest's — `RED observed (exit 2)` — so what to count is a value the pytest
   recipe row supplies and *Records* holds; the command names no exit code (commands
   state no project facts), and a runner whose row supplies none has no such line.

The full form of (c) — the guard speaking what it counted — is not opened. It is held
behind addition 3's count on its first arc, which is the measurement that would justify
a guard change. The batch row for the pytest recipe is no longer waiting; its homes are
`GATE_RECIPES.md`, `sdlc-setup.md` step 6, `sdlc-update.md`, `SDLC.template.md`
*Records*, and `end-slice.md` steps 1 and 10. Catch criterion, written now (§16): a
slice whose count is above zero and whose owner then either adopts the strict pattern or
records keeping the default — a count read by nobody for two arcs is the failure.

**Still open in §103:** item 3, the delegated-acceptance form.

### 103.9 Item 3 ruled, 2026-12-02 — the delegated-acceptance form

As this section's lean stated it: halt 4's sentence stays — the agent does not perform
the review on the owner's behalf — and an **explicit owner delegation** gets a recorded
form, `met — agent-run at owner's request (<date>)`, naming the shell the run used and
saying the owner's shell was not exercised. Homes: `end-phase.md` step 3 and
`SDLC.template.md` halt 4, joining row J. All four dispositions of 103.5 are now ruled.

---

## 104. Thirteen arcs read against the standing clocks — three clocks close, the graph's
## two controls reach their last reading with nothing to show, and four new rules were
## never tested by the adopter that needed them — 2026-12-02, rulings owed

The reading §103.5 item 6 owed. By the denominator ruling (§87.2 (B)) every eligible arc
since the last reading is the reading, whichever adopter ran it, and an arc counts toward
a clock only when it ran under the release the clock starts from:

| Arcs | Merged | Kit they ran under | Counts toward |
|---|---|---|---|
| TFit Phases 33–41 (nine; 39 in three parts) | 2026-11-22 → 11-28 | 0.40.1 | every clock older than 0.41.0 |
| bench Phases 01–04 (four) | 2026-11-29 → 12-02 | 0.43.1 | every clock |

TFit took 0.42.0, 0.43.0 and 0.43.1 on 2026-11-28, after Phase 41 merged, and has run no
arc since; ai-news and chainmail have run none since §87. So the 0.41.0, 0.42.0 and
0.43.0 rules were read on the fourth adopter alone — a five-day-old project with a small
index and no stacked history — and that is the fact under four of the verdicts below.

**How it was read.** Mechanically, from each clone: the `lenses:` and `verify:` lines of
every slice commit (52 on bench, 57 on TFit), `docs-check` run over each of bench's 84
docs commits, both guard logs, both state logs, the history files, and TFit's friction
log for the graph. Nothing here comes from a hand-back, because none is recorded — which
is itself verdict (vi).

### 104.1 Clock by clock

**(i) Replace, not stack (0.42.0) — SATISFIED.** Catch as pre-registered (§98.3): a phase
close reading a negative index delta, or the history file gaining a `## Superseded`
section. bench's Phase 03 close reads −626 bytes, and its history file holds a
`## Superseded at Phase NN close` section for each of the four closes, with a `Retired`
section beside each. No index line is marked Previous or Superseded. Clock closed.

**(ii) *Test-double fidelity* (0.41.0) — KEPT on lens-named catches.** Applied at 37 of
bench's 52 slices, 11 not clean. The criterion asks for a finding about where a double's
answer comes from, and they are that: "the stand-in's live group is modelled on S2's
kill/ps captures, not the controller"; a fake that "records no live group, so a
scenario Coder's timeout kill reads 'No such process'". One limit, and it is §103's B:
at S16 and S17 the lens named the Docker stand-in's unpinned assumptions and deferred
them "until checklist 2", and both halt-4 breaks came through exactly there. The lens
saw the gap; nothing carried it.

**(iii) STATE (§89.11) — SATISFIED.** Every adopter is on 0.39.0 or later, so it is
readable. In windows where the state read `off` or `paused` (27 on TFit since
2026-11-02, 5 on bench) the guard logs hold no denial, no licence and no spoken notice —
30 and 5 lines in all: session starts, two greens, two writes outside the repository. Over
thirteen arcs the state moved
by the daily commands alone: 179 transitions on bench and 210 on TFit in this window,
none by hand. One owner pause in TFit's whole log (2026-11-02, reason given, resumed an
hour later), with one `paused: unguarded production write` line inside it — the §16
catch, a write the armed guard would otherwise have denied. The counter-check holds:
no unguarded-while-paused count at any slice close in the window. Clock closed.

**(iv) The backlog's own file (0.43.0) — passes; the entry line has no arc catch.** The
layout's clock fails on a denominator defect in two arcs: 84 `backlog:` readings across
four arcs, every one `OK`, 117 ids and none used twice. The entry line's catch is a
duplicate or an unnumbered entry; none arose. Its one catch on record is update-time
(chainmail's `UNNUMBERED` after the 0.43.0 move, §101.9), before the clock started.

**(v) The loaded-size line (0.42.0) — not readable here.** Its catch needs an `ABOVE`
reading; bench produced 84 readings and every one is `within` (index 12.7 KB of 64,
*Records* 19 KB of 40). The failure condition — two arcs of `ABOVE` with no reduction —
cannot arise either. TFit's *Records* reads `ABOVE` at 40,504 and waits for its next
close. Carries, by the facts and not by a ruling.

**(vi) *Search again* and the consequence sweep's write question (0.41.0) — not
readable, and the reason is the finding.** *Search again* runs at the phase close and
reports in the hand-back; no artifact records that it ran, what it searched, or that it
found nothing. Four closes, no catch visible, and no way to tell *ran and clean* from
*never ran* — the defect 0.29.0 fixed for the lenses, standing here. The write question
is answered in one phase spec (bench Phase 03: "Verification writes only under
`tmp_path`; the real runs write only under …"); its catch is a verification step
*changed* by the answer, and a spec records the plan as approved, not what it replaced.

**(vii) *Nothing owed is lost* (0.42.0) — no catch in four arcs.** Catch: a backlog entry
whose provenance names a status line. None. bench never stacked a status line, so the
rule met nothing to rescue; the population it was written for is TFit's.

**(viii) The guards' first-editor-write question (0.41.0) — no catch in four arcs, on
the adopter without the hazard.** bench's log holds no `outside-early` line and no stop
report. TFit's nine arcs ran on 0.40.1, and its friction log records the hazard at eight
slices in them (P33 S2, P38 S1, P39 S3, P40 S3 and S4, P41 S1, S2 and S4): four stopped
by the auto-mode classifier, the rest by nothing, and the old detector reported none of
them — the blind route §95.2 fixed, unmet by any arc that has the fix. **Shell-write
prevention's hold** (§93.7 ruling 4) was conditioned on the count the fix produces in
its first arc. That count is zero, from the wrong adopter. The hold stands unread.

**(ix) IMPACT — the condition was met, and the reading it bought shows no event.** §94.4
ruling 3 deleted IMPACT and the coverage trigger unless the graph was rebuilt before the
next arc closed. It was: TFit's `.ua/` carries rebuild remnants dated 2026-11-21, hours
after the ruling, and `meta.json` was last analyzed 2026-11-28 over 438 files. Nine arcs
then ran with a graph. No artifact records a comprehension event — a footprint that
changed what the owner looked at or decided — and there was no retro to ask. What the
log does record is a **false `current`**: at P41 S5 the view read "current at the base"
in both footprints while the graph's content was thirty commits stale, because an
earlier run had advanced `meta.json` alone and the adapter reads only that. And the
plugin's own hooks said "you MUST update the graph" against the kit's rule in thirty-one
friction entries, and were followed five times. bench declined the graph at adoption.

**(x) The phase-end coverage trigger — no catch in nine arcs on a rebuilt graph.** Its
catch (§83) is `full-rebuild: needed`, the step running `/understand --full`, then
`COMPLETE`. P36's close read `COMPLETE … full-rebuild: not needed` and ran nothing — a
correct negative. P41's close recorded `OWNER: /understand --full` and the owner rebuilt
four hours later. In twenty-two arcs the step has never run the rebuild its text says it
runs. It reports the gap accurately; the rebuild is an owner action every time.

**(xi) The 0.36.0–0.37.1 rules — criteria written now, as §94 left owed.**
- *The baseline stamps.* Criterion: a later step comparing a measured count against the
  stamped commit. Met: bench's row is re-stamped at each close (`@ b9d27cc`), and two
  retros read their own gate run as equal to it at a named commit.
- *The coverage floor's recorded catch.* Criterion: the row carries the failing line.
  Met, constructed: bench's Phase 01 close records "FAIL Required test coverage of 99%
  not reached. Total coverage: 98.41%".
- *The fold markers and the optional-hook record check.* Update-time rules; an arc
  cannot read them. Their readings are the update runs (§102.2: all 84 markers present
  or answered on three adopters). Read as fixes, no arc clock.

**(xii) The lenses — all kept.**

| lens | bench: applied / not clean | TFit P33–41: applied / not clean |
|---|---|---|
| `untrusted input` | 38 / 19 | 31 / 0 |
| `error propagation` | 39 / 10 | 10 / 3 |
| `logging and swallowed errors` | 35 / 7 | 13 / 3 |
| `disposal-intent` | 10 / 3 | 17 / 6 |
| `verify the denominator` | 11 / 7 | 10 / 1 |
| `shared state under concurrency` | 2 / 0 | 10 / 1 |
| `unconsumed artifact` (slice level) | 0 | 1 / 0 |

Four of bench's 52 lines read `no lens triggered`, sixteen of TFit's 57. The whole-arc
*unconsumed artifact* lens has catches in all three bench retros (§103.3).

**(xiii) Settled clocks, for the record.** `mutation-testing`: zero dispatches again;
bench's retros report twenty first-run survivors found under the inlined rules.
`change-verify`: one dispatch in bench's 52 slices, 46 inline, 5 skipped with a reason.
R3.8's aging rule: working where a retro runs (bench's Phase 03 retro carried Phase 02's
two entries by age) and still without a reader on TFit, which ran no retro over nine
arcs. It also re-raised the hook finding past a remedy already shipped (§103.1 G) — the
ninth report's observation, again.

### 104.2 The fact under (v)–(viii)

Four rules shipped for defects measured on one adopter and were then read on another
that does not have them: a 460 KB index, stacked status lines holding owed work, shell
writes to test files. The denominator ruling is right that any adopter's arc is an arc.
It does not follow that an arc on a project without the hazard is a test of the rule
written for it, and reading it as one would delete four rules for failing an exam they
were never set. §16's "no confirmed catch after two field arcs" needs one more word —
*eligible* already carries the release; it should also carry the hazard.

### 104.3 Rulings owed

1. **Close the three satisfied clocks** — replace-not-stack (i), STATE (iii), the backlog
   file's layout (iv) — and keep *test-double fidelity* (ii). *Recommended.*
2. **Carry (v), (vii), (viii) and the entry line of (iv) to TFit's first arc on 0.43.1**,
   as one reading, with 104.2's sentence added to the clocks preamble: an arc counts
   toward a rule's clock when the project has the condition the rule was written for.
   *Recommended.* The alternative is the §16 letter: all four are deletion candidates
   today.
3. **Shell-write prevention (viii).** Keep the hold until that same arc produces the
   detector's count — or open the pre-registered design section now on TFit's eight
   recorded shell writes in nine arcs, four of them stopped only by a control outside
   the kit. *Recommended: keep the hold; one arc settles it and the design should start
   from the detector's own number.*
4. **Give *Search again* and the write question a record (vi)** — one clause in the
   phase-close docs commit body for the search (`search again: N values, <files | none>`)
   and nothing for the write question, whose catch cannot be recorded without a
   before-and-after no plan keeps. *Recommended: the clause, and read the write question
   as a fix with no clock.*
5. **IMPACT (ix).** On §87.7 ruling 6's terms this is its third reading with no
   comprehension event, and it now has a false-`current` defect and a standing conflict
   with the plugin's hooks. The one fact no artifact holds is whether a footprint ever
   changed what the owner looked at. *Recommended: retire it unless the owner names such
   an event — and if it is kept, the adapter reads the graph's own commit, not only
   `meta.json`'s.*
6. **The phase-end coverage trigger (x).** Retire it with IMPACT; or, if IMPACT is kept,
   rewrite it to what twenty-two arcs show it is — a report and a marked owner action,
   never a rebuild the step runs. *Recommended: follows ruling 5.*
7. **The docs-check lines (§103.2's last item).** 84 runs, three lines each, not one
   reading other than `OK` or `within`. Quote a line in full only when it is not; state
   the three verdict words otherwise. The docs commit stays separate. *Recommended, into
   the §103 batch.*

### 104.4 Ruled 2026-12-02 — five of seven

Rulings 1, 2, 3, 4 and 7 as recommended. The three satisfied clocks close and
*test-double fidelity* is kept (1). The four untested rules carry to TFit's first arc on
0.43.1 as one reading, and the clocks preamble gains 104.2's sentence (2).
Shell-write prevention stays held on that arc's detector count (3). *Search again*
writes one clause into the phase-close docs commit body, and the write question is read
as a fix (4) — the clause joins the §103 batch. The `docs-check` lines are quoted in
full only when one is not `OK` or `within`, the verdict words stated otherwise, the docs
commit kept separate (7) — also into the §103 batch.

**Rulings 5 and 6 — IMPACT and the phase-end coverage trigger — are not ruled; the owner
asked to discuss them.**

### 104.5 Rulings 5 and 6 taken, 2026-12-02 — the view is kept and made honest

Three options were put: retire both controls; keep the view, fix the false `current` and
make the phase-end step report-only; or keep the view at phase end alone. **Ruled: the
second.**

- **IMPACT is kept by owner ruling.** No comprehension event is on record after three
  readings, and none was named at this ruling; the keep rests on the owner's choice, not
  on a satisfied clock, and the standing list says so. It is not re-read under §16
  unless the owner sets a new criterion.
- **The adapter stops trusting the metadata alone.** `templates/sdlc-impact.template.py`
  reads the commit `knowledge-graph.json` itself records as well as `meta.json`'s, and
  where the two differ the freshness line says so and never reads `current` — the P41 S5
  case, thirty commits stale behind a `current` line. A shipped hook artifact: proof
  cases go into the impact suite under `tools/`, the mismatch constructed both ways.
- **The phase-end coverage step becomes what twenty-two arcs show it is.** `end-phase.md`
  step 7 and `SDLC.template.md` *Architecture impact view*: `coverage` runs and its block
  is quoted; `full-rebuild: needed` marks `OWNER: /understand --full` in the hand-back
  and the step runs nothing. The `Graph refresh:` line's
  `phase-end full-when-code-missing on` wording changes with it, so `sdlc-update.md`
  needs a marker row and a note for projects carrying the old line.
- **Not addressed, because the kit cannot:** the plugin's own hooks instructing a rebuild
  mid-slice (thirty-one friction entries, followed five times). The kit's text already
  says to defer them. If the next reading shows them still being followed, that is a
  finding for a `CLAUDE.template.md` sentence, not for the adapter.

Both changes join the §103 batch. All seven rulings of 104.3 are taken.

---

## 105. The §103–§104 batch built as 0.44.0 — text, two recipe blocks and one adapter
## change; every new rule's catch criterion written before its first arc — 2026-12-02

Built on branch `0.44.0` from `3c4193d`. Not committed, tagged or released at the time
of writing; the release steps are 105.5.

### 105.1 The edit map, derived at build

§103.6's homes column was a reading (§4a). What the build actually touched:

| File | Rows it carries |
|---|---|
| `templates/SDLC.template.md` | A, B, C, D, E, F, G (the line), H, I, J, K, pytest (the guard-note clause), *search again*, `docs-check` quoting, the two-commit freshness rule, the report-only coverage step and its switch line |
| `commands/end-slice.md` | A and the collection-error count (step 1, step 10), E and verdict-only `lenses:` (step 4), the `not exercised:` friction clause and `docs-check` quoting (step 9), C (step 10) |
| `commands/end-phase.md` | B, J and the delegated form (step 3), F and K's branch delete (step 6), E, the report-only coverage step, the *search again* clause, the guard-mode line and `docs-check` quoting (step 7), the stale-graph wording (step 2) |
| `commands/next-slice.md` | D and C (step 1), H's split (step 2), G's false sentence (step 4) |
| `commands/plan-phase.md` | K's exempt-path question and I (step 4), H's size line (step 5) |
| `commands/sdlc-setup.md` | G and pytest: the three offers and their lines, the third proof case, the guard note's two new items (step 6); the graph line's description |
| `commands/sdlc-update.md` | the 0.44.0 note, 23 marker rows and one moved marker (step 4), the offers' lines among what an update may write (step 6) |
| `reference/GATE_RECIPES.md` | G's false sentence, the opt-in typecheck block, pytest's two patterns and the collection-error signal, *Reading CI for a pushed head* |
| `templates/sdlc-impact.template.py` | the graph's own commit read beside the metadata's |
| `templates/CLAUDE.template.md` | D (the backlog row) |
| `skills/change-verify/SKILL.md` | K (the encoding gap as a product path) |
| root: `README.md`, `KIT_INVARIANTS.md`, `.claude/commands/kit-check.md` | the update procedure's list of writes; invariant 13's list and its copy, eight checks added |
| root: `tools/impact-check.py`, `tools/gate-hook-check.py` | the proofs (105.3) |

Three homes §103.6 named that the build did not find: *What counts as a RED* is not a
heading in `SDLC.template.md` — the interrupt sentence went into slice-loop step 4
beside *RED is observed, not assumed*; the feasibility rule had no template twin and now
has one in *Phase start* step 2; and the guard-log counts had no template step, so
slice-loop step 5 carries them.

### 105.2 Decisions taken at build, each one the owner can reverse

1. **The CI read does not wait at slice close.** §103.1 C gave three outcomes. A run
   still in progress is reported as the third (`CI not observed — run still in
   progress`) and `/next-slice` reads it again at orient, rather than the close-out
   blocking on a watch. `gh run watch` is in the recipe for a session that chooses to
   wait.
2. **A red CI rewrites nothing.** The slice stays closed and the hand-back says the
   failure is the next slice's first work; `/next-slice` finds it itself. The
   alternative — writing it into the index after the push — amends a pushed commit.
3. **The commands name `gh`.** `/end-phase` already does (`gh pr checks`, `gh pr
   merge`); another provider's equivalent is the project's, named in the hand-back.
4. **A graph that records no commit of its own is dated by the metadata alone**, as
   before. The kit's frozen fixture graph records none, and an older plugin may not;
   reading that as a disagreement would mark every such graph stale.
5. **Either disagreement reads stale** — metadata ahead of the graph (the field case)
   and the graph ahead of the metadata. Neither record is believed over the other.
6. **The switch line is `Graph refresh: phase-end coverage-report on`**, and
   `/end-phase` reads the old `full-when-code-missing` wording as the same switch, so
   an unfolded process file loses nothing.
7. **The opt-in typecheck block routes on mypy's exit code.** Exit 1 on a test file is
   the note; any other non-zero exit blocks on any file, so a mypy that could not run
   never reads as a pass.
8. **The arm-deny line recurs at every phase close while the mode is logging**, with no
   decline record. It is one line and a question; a record of "no" would be a second
   home for a fact the flag file already holds.
9. **The collection-error count reads `n/a`, not `0`, without the clause.** A project
   whose guard note was never updated has not been measured.

### 105.3 Proofs run

- `tools/impact-check.py` — **47 cases, 57 mutations, all caught, exit 0.** Four new
  cases (metadata ahead of the graph; the graph ahead of the metadata; the two
  agreeing; one abbreviated) and three new mutations (the graph's commit never read; a
  disagreement not counted stale; an abbreviation read as a disagreement).
- `tools/gate-hook-check.py` — **exit 0, `OK`**, with a new suite for the opt-in Python
  block: eight checks in each dialect body under each parser. The suite has no mutation
  pass for recipe blocks, so the block was broken four ways by hand, one at a time,
  with the file's hash asserted restored after each — test errors made to block, a
  failed mypy on a test made to read as a note, `name-defined` not disabled, every file
  typechecked — and each run exited 1 naming the case.
- The fold-marker table, checked mechanically: 107 rows; the 23 new rows and the moved
  0.35.0 row each occur exactly once in the template, whitespace folded as the command
  folds it. **Three older rows occur twice** (`made to disagree`, 0.5.0; `commit it was
  measured at`, 0.29.0; `A close replaces; it does not stack`, 0.42.0) — true at `HEAD`
  before this batch, harmless to the search (it asks only whether a marker is absent),
  and contrary to the table's own sentence that each occurs once. Not fixed here.
- Not run: the other eight suites under `tools/` (no file they prove changed), and
  `/kit-check`, which is owed before the tag.

### 105.4 Catch criteria, written now (§16, §103.6)

Each rule below is a deletion candidate after two eligible arcs with no catch. *Eligible*
carries the hazard as well as the release (§104.2).

| Rule | Its catch | Eligible only where |
|---|---|---|
| `VIOLATION` count at slice close | a nonzero count stated in a hand-back, followed by an owner action or a recorded reason | guards installed, logging mode |
| The arm-deny line | the owner arms deny at a close, or a retro cites the line | guards installed, logging mode |
| Collection-error reds (§103.8) | a nonzero count, then the strict pattern adopted or the default recorded as kept; **unread for two arcs is the failure** | pytest, guards installed, default pattern |
| CI read at close and orient | a `CI: red` stated at a slice close and taken first by the next slice | CI runs on the arc branch or a draft PR |
| `not exercised:` in halt 4's list | an acceptance finding on a dependency the list named | an arc with at least one such clause |
| The slice-ID backlog search | a slice inheriting an entry it was not otherwise told about | an arc that addressed an entry forward |
| Runtime Convention override | a convention finding taken to halt 3 instead of the backlog | *Runtime Conventions* recorded |
| Acceptance delta | a re-verdict or a recorded waiver at a merge halt | a whole-arc review that changed the acceptance surface |
| The restriction line | a deferred must-fix whose restriction appears on its own line | such a deferral |
| Half-way and RED-pattern lines | an update or a retro reading the line instead of re-asking | update-time; no arc clock |
| The size line; the scope-halt split | an owner splitting at approval or at the halt on a named outlier | any BUILD arc |
| External-tool evidence; test against its own harness | a decision changed at planning by a quoted probe, or a ratified test reworded there | a phase with either |
| The exempt-path question | a pattern narrowed or code moved at planning | guards installed |
| Owner command form; delegated form | a transcript read at halt 4; a `met — agent-run` verdict in a checklist | any arc; a delegation |
| `search again:` clause | the clause present in a phase-close commit body | any phase close |
| `docs-check` quoting | no catch owed — a reduction; its failure is a not-`OK` line left unquoted | — |
| Two-commit freshness | a `may be stale` line naming two commits on a real graph | a project with a graph |
| Report-only coverage step | `OWNER: /understand --full` in a hand-back, then the owner's rebuild | a project with a graph |

TFit's graph is the first real reading of the two-commit rule, and it is already
available: at this build its `meta.json` names `eb933db` (2026-11-28) and its
`knowledge-graph.json` names `b86b266` (2026-11-25). After the update its view reads
`may be stale` until the owner rebuilds.

### 105.5 Owed before the tag, and after

Before: `/kit-check`; `VERSION` is 0.44.0 and `MANIFEST.sha256` is regenerated in the
build's own commit (invariant 10, `sha256sum --text`); the commit, the merge to `main`,
the tag and the release run are the owner's word. After: the four adopter updates (TFit
and the fourth adopter each get all three recipe questions; ai-news and chainmail get
none of the Python ones); then, in §103.6's order, the three field-report files, the
replies on #23–#26, and the plan-time clause enumeration's design section.

### 105.6 The release `/kit-check` (2026-12-03)

Run on `7cab8ea`. Seven findings, all fixed in the session:

1. **Five of the 23 new fold markers crossed a line break in the template.**
   `tools/rederive-check.py` exited 1: it counts each marker on the template's own
   lines, which is stricter than the command's whitespace-folded search and is what the
   84 older rows satisfy. The build's own checker folded whitespace and so could not
   see it. Each marker is now a phrase on one line.
2. The update command said seven markers hold an apostrophe; ten do.
3. `diff-review` still called a spec conflict "the one finding class" the close-out may
   not defer. Halt 3 now names two.
4. The impact adapter's coverage docstring still called the check "the phase-end
   trigger for a full rebuild". It reports; nothing runs one.
5. The opt-in typecheck variant had no proof step in setup, and the update note's
   proof named no environment and no reach note (invariants 15 and 16).
6. A `__pycache__` directory sat untracked under `sdlc-kit/templates/`, left by the
   build's read of TFit's graph. It would have entered a manifest built by `find`.
7. **`cosmetic-check` exits 1 when pointed at TypeScript 7.0.2.** Not a defect of this
   batch: TypeScript 7's package exports a version and no compiler API, so the
   classifier answers `cannot-tell` — the safe direction, no exemption granted — with
   a reason that says the package "did not resolve", which is false. No adopter is on
   7 (the third adopter pins `^6.0.3`). Held: the classifier's support statement and
   its reason text, for the day an adopter moves.

Suites, each run alone on the final tree: `tdd-guard` exit 0 (64 mutations caught),
`tdd-guard-claude` 0, `close-out` 0 (56 cases, 47 mutations), `impact` 0 (47 cases, 57
mutations), `gate-hook` 0, `skill-ledger` 0 (18 cases), `shipped-lint` 0 (4 files, 5
mutations), `rederive` 0 (8 cases, 7 mutations) after finding 1, `sdlc-state` 0,
`cosmetic` 0 on TypeScript 6.0.3 and 5.8.3. Manifest 46 of 46, text mode.

### 105.7 Released (2026-12-03)

`cedf617` on main by fast-forward, the `0.44.0` branch deleted (it was never pushed),
tag `v0.44.0`, release run 47094730551 green. The published archive was downloaded and
checked: `VERSION` 0.44.0, 46 manifest entries, all 46 verify. Owed, in §103.6's
order: the four adopter updates, the three field-report files, the replies on #23–#26,
and the clause-enumeration design section.

### 105.8 The fourth adopter updated (2026-12-03)

agentic-sdlc-bench: 0.43.1 → 0.44.0, PR #5 merged as `8739fd2`, CI green, verified on
main after the merge (both stamps 0.44.0, bundle 46 of 46, no placeholder, clean tree).
21 of 21 installed files unchanged at both manifests. Owner rulings in the session: the
half-way typecheck variant adopted, the strict RED pattern, every fold taken, eleven
friction entries flipped and four left `RULING OPEN`. Both re-derived hooks proved in
headless Claude Code sessions. Three things the run showed about the release:

- **A hook proof at an arc boundary needs the SDLC state on**, and the update command
  does not say so. `on` refuses with no saved stage, `set phase` works, and the `off`
  that follows needs `--force` and keeps a stage the project was never in.
- **Under the strict pattern the collection-error clause counts nothing**, by
  construction, yet the note has the update write it "either way".
- Thirteen of the template's eighteen hunks applied mechanically; the five that did not
  each sat beside a resolved placeholder or inside a setup comment.

Owed: TFit, chainmail-webfactory and ai-news-dashboard (all on 0.43.1); then the three
field-report files, the replies on #23–#26, and the clause-enumeration design section.

## 106. 0.44.1 — the hook proof's state, and why the strict pattern keeps its clause —
## 2026-12-03, branch `0.44.1`

Two of §105.8's three findings. Both are text in `commands/sdlc-update.md`, built before
the three remaining adopter updates so none of them runs into the first.

1. **The hook proof's state.** The walk-through's step 4 now reads `sdlc-state.py
   status` before the proof. On `off` or `paused` it runs `set phase --by sdlc-update
   --reason "hook proof"` and afterward writes the word it read back, pass or fail:
   `set off` after an `off`, or after a `paused`, `set` the kept stage with its phase
   and slice, then `pause` with the reason it held. It names why `on` and `off --force`
   are wrong. The sequence was run against the shipped helper in a scratch repo: both
   cases end byte-for-byte in the state they started from apart from `since:`/`by:`,
   with no stage the project was never in. The README's update procedure gains the
   clause.
2. **The collection-error clause under the strict pattern** was not a defect of the
   note alone. Setup, the template's guard-note rule and `GATE_RECIPES.md` all write it
   regardless of the pattern, and the recipe says it reads `0` under strict. Ruled at
   build (reversible): keep it. A `0` there is a check that can fail, because a count
   above `0` means the strict pattern stopped refusing collection errors. The note now
   says so, where it used to say "either way" with no reason.

The third finding (thirteen of eighteen hunks applied mechanically) needs no change.

### 106.1 The release `/kit-check` (2026-12-03)

Mechanical checks ran in full. The reading passes covered the only bundle change since
§105.6's full pass (the 15 lines of `sdlc-update.md`), and that pass's verdicts carry
for every unchanged file. Four findings, all fixed in the session:

1. **(1)** "an update usually runs between arcs" guessed at timing. It now states the
   condition: an update between arcs finds `off`, which `/end-phase` writes.
2. **(15)** The state is per clone and per worktree, and a proof session started in
   another checkout reads a different one. The step now says to read and write it in
   the checkout the proof session runs in.
3. **(8)** The README's clause named only `off`; it now says `off` and `paused`.
4. **(13) `cosmetic-check` exited 1 on one mutation, and the defect was the suite's.**
   *run the java on PATH* (this host has a Java 8 JRE ahead of JDK 20) made the
   classifier drop the cache entry, as it should. The half-written-entry case then
   removed that entry's `ok` marker unconditionally and crashed. A crashed pass returns
   no failures, so three cases that had already caught the mutant were discarded, and
   it read as SURVIVED. The case now fails, as a new case (*the rebuilt java entry
   carries its ok marker*), instead of crashing. Re-run: 344 of 344 unit cases, 20 of
   20 mutations, the java mutant caught by three cases, exit 0.

Suites, each run alone: `tdd-guard` 0 (238 s), `tdd-guard-claude` 0, `close-out` 0 (28
+ 28 cases, 47 mutations), `impact` 0 (47 cases, 57 mutations), `gate-hook` 0,
`skill-ledger` 0 (18 cases), `shipped-lint` 0 (4 files, 5 mutations), `rederive` 0 (8
cases, 7 mutations), `sdlc-state` 0, `cosmetic` 0 after finding 4 (typescript 5.9.3 and
6.0.3, JDK and .NET present). Manifest 46 of 46 against the index, text mode. Owed:
the commit, the merge and the tag, on the owner's word. After it: the three adopter
updates go straight from 0.43.1 to 0.44.1.

### 106.2 Released (2026-12-03)

`761666b` on main by fast-forward, the `0.44.1` branch deleted (never pushed), tag
`v0.44.1`, release run 47146771092 green. The published archive was downloaded and
checked: both assets match `CHECKSUMS.txt`, `VERSION` 0.44.1, 46 manifest entries, all
46 verify, and the new proof-state text is in `commands/sdlc-update.md`. Owed, in
§103.6's order: TFit, chainmail-webfactory and ai-news-dashboard from 0.43.1 to 0.44.1;
then the three field-report files, the replies on #23–#26, and the clause-enumeration
design section.

### 106.3 TFit updated to 0.44.1 (2026-12-03)

tfit-qa-app 0.43.1 → 0.44.1, [PR #82](https://github.com/ghostpencil/tfit-qa-app/pull/82), CI
gate green (run 47150679356); open for the owner's merge. 21 of 21 installed files
UNCHANGED at both manifests (9 change content), kept bundle 47 = 46 + the manifest. Owner
rulings, all as recommended: RED pattern strict, the `CLAUDE.md` backlog row, all 24
absent markers folded (23 rules from 0.44.0 and the graph switch line, which replaces the
0.35.1 ruling that the agent runs the phase-end rebuild), and the 2026-08-31 graph-adapter
friction entry flipped to `implemented in kit v0.44.0`. The guard was re-derived for the
strict pattern and proved in a headless session. **This was the first use of §106's
proof-state rule, and it worked as written:** `off` → `set phase` → proof → `set off`,
with no stage left over. Three things for the kit:

- **The marker `quotes its evidence` is not distinctive.** It matched an unrelated
  friction-log sentence in TFit's spec, so a missing rule read as present. Reading each
  hit's context found it. The row wants a longer phrase, for example `measured figure —`
  or `A claim about a tool nobody ran`.
- **TFit's log answers the strict-vs-default question.** 111 of 2,961 counted reds were
  collection errors (93 since 2026-10-21), each a licence with no assertion seen to fail.
- The fold pass worked from anchors in the template's surrounding text: 20 of 25 matched
  TFit's text exactly, and 5 needed TFit's own wording read first. No hunk applied
  mechanically, which is what the 0.35.1 note predicted for TFit.

Owed: chainmail-webfactory and ai-news-dashboard (0.43.1 → 0.44.1); then the three
field-report files, the replies on #23–#26, and the clause-enumeration design section.

### 106.4 chainmail-webfactory and ai-news-dashboard updated to 0.44.1 (2026-12-03)

- **chainmail** — [PR #10](https://github.com/ghostpencil/chainmail-webfactory/pull/10), CI
  green. 19 of 19 UNCHANGED, the same 24 markers absent and all folded, the `CLAUDE.md`
  row, no recipe question (vitest), no live friction entry, hooks CURRENT. Gate: lint and
  format, typecheck, depcruise, 216 of 216 tests with coverage. Graph `may be stale`, 65
  files behind.
- **ai-news** — [PR #30](https://github.com/ghostpencil/ai-news-dashboard/pull/30), CI
  green. 20 of 20 UNCHANGED (Copilot: 8 packaged commands with their frontmatter kept, and
  the explore agent), the same 24 folds, the row, no recipe question (Maven), no live
  friction entry, hooks CURRENT. Gate: checkstyle, compile, spotbugs, 104 tests. Graph
  `may be stale` on the two-commit rule (`e288932c` against `c088525b`).
- **A method finding, not a kit defect: `patch -F3` misplaces hunks and reports success.**
  On ai-news it put the CI-read paragraph mid-sentence in slice step 12 and the
  merge-halt paragraph inside step 6's search. It was reverted and every rule folded by an
  exact-once anchor. Chainmail's fuzzed hunks were each re-read and are in place. The
  command never prescribes `patch`; the fourth adopter's run used it. A run that does
  must re-read every fuzzed hunk's landing.

All four adopters are now on 0.44.x: the fourth on 0.44.0 (merged), and TFit, chainmail
and ai-news on 0.44.1, with PRs open for the owner's merge. Owed: the three field-report
files, the replies on #23–#26, and the clause-enumeration design section.

### 106.5 The three 0.44.1 updates merged (2026-12-03)

On the owner's word: TFit #82 → `2d36c7d`, chainmail #10 → `ce1f80a`, ai-news #30 →
`fb4979d`, each a merge commit, the update branches deleted. Verified on `main` after
the merge: each clone sits at `origin/main` with a clean tree, both stamps (`sdlc-kit/VERSION`,
`spec/SDLC.md`) read 0.44.1, all 46 bundle files verify, and no placeholder is left. The
state reads `off` on TFit and chainmail, and absent on this ai-news clone (it guards, as
before). **All four adopters are on 0.44.x.** Owed: the three field-report files, the
replies on #23–#26, and the clause-enumeration design section.

### 106.6 The three field-report files (2026-12-03)

§103.5 item 5, done: #23 → `FIELD_REPORT_2026-11-29.md` (the fourteenth), #26 →
`FIELD_REPORT_2026-11-30.md` (the fifteenth, dated by the retro's run, not its filing),
#25 → `FIELD_REPORT_2026-12-02.md` (the sixteenth). Generalized as the third adopter's
report is: project name, paths and module names, SHAs, the PR number, third-party product
names, and backlog and decision identifiers removed; the findings, quoted kit text and
numbers kept as filed. Each opens with a *read the triage first* paragraph naming what
did not survive or was ruled otherwise (§103.1 F, G, I; §103.2; §103.7–§103.9; §104.4
ruling 7). README rows and intro count (four adopters, sixteen reports, 59 releases), and
a `CLAUDE.md` lineage paragraph. #24 stays an issue. Owed: the replies on #23–#26, and the
clause-enumeration design section.

### 106.7 Replies on #23–#26 posted, all four closed (2026-12-03)

On the owner's word, one reply each, in the #20 shape: the report file, a verdict table
against what 0.44.0 shipped, where the triage differs, closed as shipped in v0.44.0.
#24 closed too, with its findings 1 and 2 (the `__main__` logger, `TRY400` against a
no-traceback CLI) recorded as held in §103.4. No issue is open. Owed: the
clause-enumeration design section.

---

## 107. The plan-time clause enumeration, designed — the existing rule is unmet in 26
## of 49 specs and nothing reads it; a check can own items, and only judgment can own
## clauses — 2026-12-03, rulings owed

§93.7 (ruling 5, second half) gave this its own section "with its spec-size cost stated";
#23 f1 (the fourteenth report) is the same defect on a second adopter, and §103.2 raised
its priority. Nothing here is built. Every number was read on 2026-12-03 from the kit at
`2d197ae` (0.44.1) and from each adopter's `main`: TFit `2d36c7d`, ai-news `fb4979d`,
chainmail `ce1f80a`, the bench `8739fd2`.

### 107.1 The three cases, and what caught each

| Case | What was orphaned | Cited by a slice? | Caught by |
|---|---|---|---|
| #20 F1 (TFit P30) | a decision's "original message" clause, narrowed by an S3 in-slice ruling | yes, by S11 | whole-arc review |
| #20 F2 (TFit P30) | B8's "`list misses` shows which" and "`rule` records" clauses | **no** — S9 *Compare* cites D16, D17, never B8 | whole-arc review |
| #23 f1 (bench P01) | D15's "stored and **shown**" | yes, by S2 (schemas), which cannot show | whole-arc review |

- **All three were caught before merge, by the whole-arc review** (the *unconsumed
  artifact* lens on #23). None reached production. What this section buys is an
  **earlier** catch, where the fix is a line in the spec instead of a halt-3 amendment,
  a HIGH backlog entry blocking cutover (F2), or a CRITICAL found at the last review.
- **F1 is already covered.** 0.41.0's Spec-axis step (`diff-review` *Cited decisions*)
  opens every decision a slice's row cites. S11 cited the decision, so the step would
  have quoted it next to the build. Its in-slice ruling half (`/next-slice` reading a
  ruling against the phase's other decisions) is §103.1 I's held re-read, not this
  section.
- **F2 is an item-level miss.** The existing rule — `plan-phase.md`, after the spec
  skeleton: "Behaviors map onto slices — no behavior left unassigned" — was broken on
  its face, and nothing looked. A rule that S9 must cite B8 would have handed B8 to S9's
  Spec axis, which reads cited behaviors as well as decisions.
- **#23 is a clause-level miss.** D15 *was* assigned. Nothing at item level can see that
  "shown" belongs to S6. The bench's own spec already has the notation that would have
  carried it: its slice rows split items by part — "B2 parsing" on S2, "B2
  dispositions" on S5, "B11 guard part" / "B11 inventory". D15 was the one multi-clause
  item cited whole.

### 107.2 Measured: the existing rule, read as a citation check

One parse over every adopter phase spec that has the sections (49 of 52; three older
TFit specs have none). It takes each `**D<n>**` / `**B<n>**` item opening before
`## Slices`, then searches the *Slices* section for the id as a word. The parse ran
unchanged against all four adopters' grammars: TFit `9. **S9 Compare.**`, the bench
`- **S6 — …**`, plus ai-news and chainmail.

| | items | not named by any slice row |
|---|---|---|
| Decisions | ~1,160 | ~567 (49%) |
| Behaviors | ~422 | 129 (31%), in **26 of 49 specs** |
| All | 1,582 | 696 (44%) |

- **Behaviors are the existing rule's own population**, and it is unmet in more than
  half the specs. Many of the 129 are mapped *implicitly*: TFit writes `B8 Compare. D16,
  D17` and lets the slice cite the decisions. That implicit route is exactly how B8's
  clauses went missing.
- **Most uncited decisions are legitimately sliceless**: scoping (bench D1, D2, D5),
  process (D28, "no new libraries"), and decisions born inside a slice at `/next-slice`
  (bench D29–D39, all added mid-arc and carried by the slice that ruled them). A check
  over decisions needs a way to say "not built by a slice" for those, or it is noise.
- **A full clause map is large.** The Decisions and Behaviors sections hold about 210
  sentence and clause boundaries in the bench P01 spec (16.9 KB of 27.6 KB), 219 in TFit
  P30 (19.0 of 49.8 KB), and 135 in chainmail P01 (12.2 of 23.4 KB). That is a rough
  count of `.`/`;`/`:` boundaries, so it is an upper bound on clauses. At ~30 bytes a
  map entry, that is **4–6.5 KB a spec, 15–25% of the bench's**. `/next-slice` reads
  the spec whole at every slice, so the cost recurs every session of the arc, against
  the "keep the spec lean" rule in the same step.

### 107.3 Options

**A — the filed fix, prose only.** Extend the *Slices* sentence as #23 wrote it ("…and
every observable clause of a ratified decision is carried by a behavior or a slice"),
checked in the step-4 testability sweep. Cost: one sentence; no spec bytes beyond the
split items. Against: it is a second prose rule beside a first one that is unmet in 26 of
49 specs, unseen. That is the twelfth report's theme, "rules the agent must remember
fail, checks that run do not".

**B — cite-or-say, checked; clauses by part notation, shown at approval.**
1. Every Decision and Behavior id is named in some slice row, **or** in one
   `Not built by a slice:` line at the end of *Slices*, which groups ids by reason
   (`scope`, `process`, `acceptance only`, `deferred`, `internal`). A behavior is cited
   by its own id; citing its decisions no longer counts.
2. An item whose observable clauses land on different slices is cited **by part**, in
   the form the bench already uses: `D15 (parse)` on S2, `D15 (shown)` on S6. That
   part is what the Spec axis quotes at that slice's end.
3. A new `plan-check <spec>` mode of the close-out checker (kit-owned, verbatim, both
   CLIs) prints `plan-check: OK` or the uncited ids. `/plan-phase` step 6 runs it before
   the approval hand-back and quotes the line there. Decisions added mid-arc are not
   re-checked: a `/next-slice` ruling is born inside the slice that carries it.
4. Step 6 lists each item cited by part, with its parts and slices, in the summary the
   owner approves from. The clause split is a judgment; the owner seeing it is the
   control, the way the size line makes an outlier visible (§103 H).

Cost: the parse above, about 30 lines of awk, plus close-out proof cases in
`tools/close-out-check.py` (an uncited id, a part-cited id, the `Not built` line, a
spec with no *Slices*). One line a spec, about 60–150 bytes at today's sliceless
counts. Behaviors get a citation each where specs cite decisions instead. **Catches
F2 mechanically.** Catches #23 only if the planner splits D15, now prompted by
the notation and shown to the owner. A clause the planner never sees as a clause still
passes, and the whole-arc review stays the backstop for it. Stated, not hidden: the
check owns items, and nothing mechanical owns clauses.

**C — the full clause map** (#20's filed fix): every clause of every Decision and
Behavior mapped to a slice exit criterion, the acceptance checklist, or post-phase, and
unmapped clauses listed as findings. Catches all three cases in principle. Cost: 4–6.5
KB a spec, read at every slice of the arc (107.2), and "what is a clause" is the same
judgment B leaves to the planner, made ~200 times a phase instead of at the few
multi-clause items. Against the lean-spec rule; and nothing checks the map either.

**D — hold.** The whole-arc review caught 3 of 3, before merge. The cost of the late
catch was real but bounded: one CRITICAL fixed at halt 3, one HIGH entry blocking a
cutover, one amended decision.

### 107.4 Catch criterion (§16), written before the first arc

For B: **a catch** is a `plan-check` flag at approval that the planner resolves with
a citation or a part, *and* that slice's Spec axis later quotes that citation or part
against the build. That covers both a conflict found and a clean confirmation of an
item that was uncited before. **A weak catch**, recorded but not
counting toward retention, is a flag resolved at plan time with no later reading.
**The failure** is a whole-arc review finding of an orphaned **item** in an arc whose
`plan-check` said OK. An orphaned *clause* in such an arc is the known limit, recorded
against the part notation (4). Two eligible arcs with no catch makes it a deletion
candidate; eligible = any BUILD arc on a release carrying it.

### 107.5 Rulings owed

1. **Which option.** *Recommended: B.* It turns the existing, unmet rule into a check
   that runs. It closes F2's class outright and gives #23's class a notation and an owner
   look, at about one line of spec. C's cost lands on every slice session, and its
   judgment is the same one B asks for, only made far more often. A adds the kind of
   rule the lineage keeps measuring as unread.
2. **B's scope: Decisions and Behaviors, or Behaviors only.** Behaviors only is the
   existing rule as written and has no `Not built` line to maintain. But #23's orphan
   was a decision clause. *Recommended: both*, because the `Not built` line is one line,
   and decisions are where both clause-level misses lived.
3. **Where the check lives.** A `plan-check` mode of the close-out checker, which
   already parses spec-side records in `docs-check` and ships verbatim to both CLIs; or
   a step-6 prose instruction to grep. *Recommended: the checker mode* — the prose
   version is A again.
4. **Release.** *Recommended: the next kit release, with the three held items
   (`quotes its evidence` marker, TS 7 reason text, *Standing inputs* refresh).* Not
   urgent: the backstop has caught every case so far.

### 107.6 Ruled 2026-12-03

All four as recommended: B, over decisions and behaviors, as a `plan-check` mode of the
close-out checker, in the next kit release with the held items. Built as 0.45.0 (§108).

---

## 108. 0.45.0 built — `plan-check`, the cite-or-say rule, and the three held items —
## 2026-12-03, branch `0.45.0`, unreleased

§107.6's ruling, built the same day. Nothing is released; the release `/kit-check`, the
version stamp, the changelog, the manifest and the tag are owed.

### 108.1 What changed

- **`templates/close-out.template.sh`** gains `plan-check <spec>`. It reads a phase spec
  in the working tree, takes each `**D<n>**` / `**B<n>**` item opening under `## Owner
  Decisions` and `## Behaviors`, and searches `## Slices` for each id as a word. Ranges
  (`D29-D39`, or with an en dash) name every id in them, and a mixed-letter range names
  only its ends. Exit 0 `OK`, 1 `UNCITED` (the ids, and the remedy), 2 `CANNOT CHECK`
  (no file, no *Slices* section, no bold ids). It fails closed like `check`, as a
  command step quoted at the halt. `cannot()` now prints the mode's own prefix.
- **`commands/plan-phase.md`**: the *Slices* paragraph replaces "no behavior left
  unassigned" with cite-or-say, citation by a behavior's own id, and the part notation,
  each with the arc that motivated it. The skeleton's *Slices* line says the same. Step
  6 runs `plan-check` before the hand-back, and the summary lists each part-cited item
  with its parts and slices.
- **`templates/SDLC.template.md`**: planning step 3 carries the citation rule (the
  template never stated the old one), step 4 the check. The close-out note's comment
  names the third mode.
- **`skills/diff-review/SKILL.md`**: *Cited decisions* quotes the cited part, and treats
  the other parts as other slices'.
- **`commands/sdlc-setup.md`**: the recorded invocation serves `plan-check` too, with
  nothing extra proven.
- **`commands/sdlc-update.md`**: a 0.45.0 note, three fold-marker rows, and the 0.44.0
  *quotes its evidence* marker lengthened (the §106.3 held item).
- **`templates/sdlc-cosmetic.template.py`**: a typescript that resolves with no compiler
  API (7.x) reads `cannot-tell` with a reason naming its version, not "did not resolve",
  and the support statement says 5.x and 6.x (the §105.6 #7 held item).
- The *Standing inputs* paragraph was refreshed with §107 (the third held item).

### 108.2 Proofs

- `close-out`: exit 0 — 28 unit + 28 docs + **14 plan** cases + the worktree pass, **59
  mutations caught** (12 new). The first run had two survivors, both real. The
  outside-Slices case cited its id on an item line, which the scan skips anyway, so it
  never reached the path it named; it now cites from a detail line. The CR strip was
  dead code: a trailing CR is not alphanumeric, so every match already ends at it. The
  strip and its mutation are gone, and the CRLF case still pins the behavior.
- `cosmetic`: exit 0 on TypeScript 6.0.3 and 5.8.3, **345** cases (one new, a staged
  package exporting `version: "7.0.2"` and no API), and the new mutation caught by it.
- `rederive`: exit 0, **110** fold-marker rows, each once in the template; 8 cases, 7
  mutations. `shipped-lint`: exit 0, 4 files, 5 mutations.
- Not run, nothing they read changed: `tdd-guard`, `tdd-guard-claude`, `impact`,
  `gate-hook`, `skill-ledger`, `sdlc-state`. The release `/kit-check` runs all ten.
- **Against the adopters' real specs** (read-only): bench P01 `UNCITED` 18 decisions,
  TFit P30 `UNCITED` 6 decisions and 10 behaviors including **B8** (#20 F2's item),
  chainmail P01 `UNCITED` 12 decisions; TFit P13 (no bold items) `CANNOT CHECK`. Each
  adopter's first run after updating reads `UNCITED` on a spec written before the rule,
  and the update note says so.

### 108.3 Catch criterion

§107.4, unchanged. The first eligible arcs are each adopter's next BUILD arc on 0.45.0.

### 108.4 The release `/kit-check` (2026-12-03)

Run on `8955cc0`. Two findings, both fixed in the session:

1. **Invariant 13's denominator did not name the two new checks.** The ledger and
   `/kit-check`'s copy of the list now carry `plan-check` (an uncited behavior seen at
   exit 1, citations outside *Slices* or inside a word seen not to count, the two shape
   failures seen at exit 2) and the no-API TypeScript case.
2. **Invariant 15: the template's planning step 4 named no environment** for
   `plan-check`. It now says "in the agent's shell", as the command does.

Mechanical: the `{{` census is `sdlc-setup.md` only, and one untagged comment remains,
`README.template.md`'s. The README tree lists every tracked file, with no new file this
batch. Every new step reference resolves. The manifest before regeneration had 46 of 46
entries, and exactly the seven edited bundle files read stale. Regenerated from staged
content in text mode, the eight changed files (with VERSION) are the only hash changes,
`sha256sum -c` passes on a checkout-index copy, and the listing round-trip is complete.
Suites, run one at a time on the final code: `tdd-guard` 0 (64 mutations),
`tdd-guard-claude` 0, `gate-hook` 0, `skill-ledger` 0 (18 cases), `impact` 0 (47 cases,
57 mutations), `close-out` 0 (70 cases, 59 mutations), `shipped-lint` 0 (4 files, 5
mutations), `rederive` 0 (110 markers; 8 cases, 7 mutations), `sdlc-state` 0 (42
cases), `cosmetic` 0 (345 cases, TypeScript 6.0.3 and 5.8.3).
Reading passes on the diff: no project fact (the commands point at *Records*); command
and template agree, and the template now states the rule it never had (invariant 2's
mirror); the *Records* pointer exists after setup (the close-out note lives there, and
the checker is installed always, never offered); no new placeholder, install path or
record. The unchanged text was passed at 0.44.1's release check (§106) and not re-read.

### 108.5 Released (2026-12-03)

`0226134` fast-forwarded to `main`, tag `v0.45.0`, release run 47219997863 green.
Verified from the download: both archive checksums, `VERSION` 0.45.0, 46 of 46 manifest
entries, and `plan-check` present in the shipped checker. The local branch is deleted.
Owed: the four adopter updates (the bench 0.44.0 → 0.45.0, the other three 0.44.1 →
0.45.0), each running `plan-check` once on its latest phase spec and showing the owner
the line.


---

## 109. Issues #28–#30 triaged — the cost profile holds on a third source, its two
## largest savings are smaller or harder than filed, and the phase spec, not the index,
## is the largest thing a slice loads — 2026-12-27, rulings owed

Three issues from the fourth adopter, open and unanswered until now, verified against
the tree at `cd77db4` (0.45.0), against the four adopters' clones (TFit `4393d6a`, the
bench `0ae0495`, chainmail `c854d03`, ai-news `98313df`), and against the session
transcripts still retained on this machine.

| issue | filed | what it is | kit | shape |
|---|---|---|---|---|
| #28 | 2026-12-09 | the bench's Phase 07 retro | 0.45.0 | six findings and seven smaller items |
| #29 | 2026-12-19 | a proposal from an experiment review | 0.43.1 | one finding, two changes |
| #30 | 2026-12-27 | a cost profile of the lab's runs and of TFit's sessions | 0.43.1–0.45.0 | seven findings, owner-ranked high |

**#30 is the one the owner ranked, and an adopter is waiting on it.** The bench's index
reads "nothing in this repo until the owner releases the trimmed kit (sdlc-kit#30)", and
its next phase re-runs the experiment on that release. So this section takes #30 first
and gives #28 and #29 their verdicts after it.

**The three themes.** #28: *the process measures what it guesses only when a guess fails
loudly.* #29: *the plan attacks what was written down, and does not open the tests.*
#30: *the context carried per call is the cost, not the checks.* The triage adds one
thing to the third: **the kit's only size control measures the adopter's files and none
of its own.** `docs-check`'s `loaded size:` line reads the index, the instruction files
and *Records*. It does not read the command file that every invocation loads, or the
phase spec that every slice reads, and those two are the largest named items in a
slice's orient step (109.1).

### 109.1 #30's numbers, measured again here

The issue's dollar figures come from a pricing pass over archived transcripts that is
not in either repository. Three things were checked independently.

**The files it names.** TFit's `CLAUDE.md` is 35.7 KB (filed: 34), its index 42.1 KB,
its `TESTING.md` 24.1 KB. `end-slice.md` is 48,530 bytes and `end-phase.md` 52,313.
All as filed.

**Command size by release** (bytes, from the tags):

| | 0.2.0 | 0.10.0 | 0.20.0 | 0.30.0 | 0.40.0 | 0.45.0 |
|---|---|---|---|---|---|---|
| `next-slice.md` | 2,478 | 6,166 | 7,998 | 11,934 | 15,857 | 18,652 |
| `end-slice.md` | 2,885 | 7,470 | 19,520 | 28,879 | 42,038 | 48,530 |
| `end-phase.md` | 3,449 | 10,276 | 17,261 | 33,239 | 38,239 | 52,313 |
| `plan-phase.md` | 6,380 | 9,178 | 10,907 | 13,950 | 14,849 | 20,408 |
| `SDLC.template.md` | 6,771 | 18,545 | 37,820 | 68,607 | 89,149 | 104,976 |

The four daily commands together are 139.9 KB, nine times their 0.2.0 size. Across the
eleven releases sampled only one cell went down: `end-slice.md` lost 180 bytes between
0.35.0 and 0.40.0. SIMP (0.10.0) and the retirements of 0.38.0 and 0.41.0 did not bend
the curve, and one reason is visible in the text: a retired rule leaves a paragraph
saying it was retired.

**Context per slice session**, from the main-thread `usage` blocks of every retained
transcript whose first command is `/next-slice` (input plus both cache counts, in
tokens, medians):

| | sessions | at start | at first edit | at `/end-slice` | largest |
|---|---|---|---|---|---|
| TFit (retained: 2026-11-27 and -28) | 8 | 134,617 | 209,796 | 264,592 | 297,901 |
| the bench's own development | 160 | 66,623 | 125,152 | 210,177 | 259,787 |

TFit's eight are not the issue's 66: the retained set is a different and smaller window.
They agree with it all the same (filed: 127k, 192k, 235k, 290k). **The bench's own
development sessions are a third source the issue did not cite**, twenty times larger
than the TFit sample, and they show the same shape from half the starting size.

**What enters before the first edit**, by source, as characters of tool output and
command text per slice session:

| | TFit (8) | the bench (160) |
|---|---|---|
| the phase spec, through Read or the shell | 39,007 (22%) | 30,898 (24%) |
| the index, the same two routes and Grep | 29,650 (17%) | 17,389 (14%) |
| `next-slice.md` itself | 15,739 (9%) | 17,639 (14%) |
| `TESTING.md` | 15,906 (9%) | 9,763 (8%) |
| shell output not attributable to one file | 34,584 (20%) | 23,844 (19%) |
| everything else | 39,460 (23%) | 28,885 (22%) |
| all | 174,346 | 128,418 |

Limits: characters, not tokens; tool results and the command text only, so the model's
own output and its tool-call arguments are not in it; shell calls are attributed by the
first file name found in the command. `spec/SDLC.md` is not a cost here. The bench
opened it before the first edit in 9 of 160 sessions and never whole, though TFit's is
326 KB.

### 109.2 #30, finding by finding

**1 — nothing bounds or reports the context a slice carries. STANDS, and the largest
item is not the one it leads with.**
- The premise is the kit's own text. `templates/PROJECT_INDEX.template.md` says "This
  file is read whole at every slice". `plan-phase.md` step 5 says "Keep the spec lean
  enough to be read whole at every slice". `next-slice.md` step 1 says "read it".
- The phase spec is the largest named load on both adopters (109.1), and nothing
  measures it. The bench's Phase 10 spec is 75.9 KB and its arc ran fourteen slices;
  TFit's largest is 49.8 KB. §107.2 already counted this cost against the full clause
  map and did not turn the count on the rule that causes it.
- The index is second. `IDX_MAX` is 64,000 bytes, so TFit's 42 KB reads `within`: the
  0.42.0 budget is a ceiling on growth, not a statement of what a slice needs. On TFit
  7 of 8 slice sessions read the index through the shell and one through Read; on the
  bench 116 of 160 read it whole through Read.
- Reading by section is the right fix for the index, and the two sections `/next-slice`
  step 1 names are already marked *bounded*. The spec half needs a shape decision:
  a slice row cites `D7 (run)`, so "the entry for the slice plus the sections it names"
  means the cited items, which `plan-check` already knows how to find.
- **"Reports the context size where the CLI exposes it" is unverified.** No command
  step in the kit reads the session's own context, and whether either CLI lets a
  command step read it was not probed. The transcript holds the number (109.1 was read
  from it), but a command step has no recorded way to find its own transcript. It is a
  probe before it is a design (§31.10's order).

**2 — `/end-slice` inherits the build context. STANDS; the fix is two changes of
different risk, and one of them is an execution-model change.**
- The premise holds on the larger sample: the bench's `/end-slice` starts at a median
  210k tokens.
- **The review half is already permitted.** `skills/diff-review/SKILL.md` *Notes*:
  "Running the two axes as parallel sub-agents is a legitimate optimization where the
  CLI supports it". The reviewer is read-only by its own contract, so nothing it does in
  a subagent touches the guards. What is missing is a command that asks for it and a
  `lenses:` provenance word, as `verify:` has.
- **The mutation half writes to the tree from a subagent.** Its writes are production
  writes under the close-out licence. The licence, the stop guard and the guard's state
  are session-scoped (§40–§44), and whether a subagent's edit meets the same hooks, the
  same session id and the same licence file is unmeasured on either CLI. A mutation
  left in the tree by a subagent that died is the worst outcome step 5 names.
- **§14 is the standing precedent.** The slice-runner trial moved work across a spawn
  boundary and closed without shipping; its criterion 3, gate results surviving the
  boundary un-summarized, read "conditional pass, degrading". Step 4's triage rule is
  "verify each one against the source before it enters any pile", and findings arriving
  as a subagent's summary are the same boundary. Execution-model changes ship on
  evidence, with a pre-registered value criterion (§4, §5).
- **What ties `/end-slice` to the build session is one thing: the running RED record**
  (`next-slice.md` step 4, "a running record kept for `/end-slice`"). It lives in the
  session's context and nowhere else. Where the guards are installed the guard log
  already holds every counted red. Were the record a file, `/end-slice` could run after
  a `/clear`, which resets the whole close-out and needs no subagent. That is also an
  execution-model change, and it is named here because the filed fix is not the only
  route to its own goal.
- The filed saving is small: "about 12% of `/end-slice`" on a long project, after
  finding 1 is fixed.

**3 — rework at acceptance is done inside `/end-phase`. HALF STANDS: the rule exists
and has no shape.**
- `end-phase.md` step 3 ends: "Findings become fix commits (through the gate again).
  Large findings mean a new slice — stop and say so." So the fix path does not have to
  stay in the session, as filed. What the sentence lacks is everything that would make
  it happen: what "large" is, that the session records the verdict and stops, that the
  owner clears and types `/next-slice`, and what `/end-phase` does when it is typed the
  second time.
- The evidence is one run, of a trimmed kit (123 calls, 80k to 270k tokens).
- It does not add a halt. The acceptance halt ends with a verdict either way, and a
  second `/end-phase` asks halt 4 again for the items the fix touched. "Five halts and
  no sixth" (§57) is untouched, the same reasoning §103.1 F used at the merge halt.
- #28's smaller item *no shape for a halt that sends work back* is the slice-level
  twin, and the lab's friction log has it four times. One rule should cover both.

**4 — command files are large and grow every release. STANDS; the saving is overstated
and the fix has to say where the text goes.**
- The growth is 109.1's table. Nothing in `KIT_INVARIANTS.md`, `/kit-check` or
  `tools/shipped-lint-check.py` reads a command file's size.
- **The saving is not "about 12k tokens per close-out invocation".** That is the whole
  of `end-slice.md`. A keyword count of sentences carrying an incident, a version or a
  transition note gives 13.8 KB of `end-slice.md`'s 48.5 (28%), 12.5 of `end-phase.md`'s
  52.3 (23%), 5.6 of `plan-phase.md`'s 20.4 (27%) and 3.7 of `next-slice.md`'s 18.7
  (19%). That is a floor on what moves without rewriting an instruction, and about 3.5k
  tokens for `/end-slice`, not 12k. Reaching further means restructuring the
  instructions themselves.
- **"Move it to reference files" has no home as filed.** `reference/` is not installed;
  only `REVIEW_LENSES.md` is, into `.claude/commands/`. A new installed file is an
  install-path change with six homes (setup step 5, `/sdlc-update`, both READMEs,
  `COPILOT.md`, the manifest). The alternative needs none: the incident behind a rule
  already lives in `CHANGELOG.md`, in this file and in the field reports, and the rule
  itself is stated in `spec/SDLC.md`, which the session reads by section.
- **Trim the commands, leave the template.** The commands are kit-owned and replaced
  verbatim at update, so every adopter gets the saving by updating. The template is
  instantiated into a project-owned file that `/sdlc-update` folds by 110 marker rows;
  trimming it is a different and larger job, and the transcripts say `spec/SDLC.md` is
  not where the cost is.
- A budget is a check that runs, which is this lineage's preferred kind (the twelfth
  report). It belongs in `tools/shipped-lint-check.py`, where `/kit-check` already
  runs it.

**5 — the interview and sweeps do not scale to the request. STANDS as a description;
the evidence is the benchmark's, and the fix meets the prime directive.**
- `plan-phase.md` step 3: "Keep going until a full round surfaces nothing new. Cover,
  minimum:" six areas. Step 4 runs eight sweeps, each "its own parallel read-only
  subagent", and "Sweep agents analyze, so they inherit the session model", which is
  the planning tier. Nothing scales either to what the request already states.
- Every case is a benchmark task with a complete written statement, and the issue says
  so: 5% of spend on the long project. "The interview asks only what the sweeps could
  not settle" inverts steps 3 and 4, and the prime directive is "never fill a gap with
  an assumption". A written spec is still requirements, and the sweeps attack them.
- Held with #29 (109.4): both change step 4, and both rest on the lab's tasks.

**6 — the model policy does not steer the slice. STANDS, and the gap is one missing
line.**
- `plan-phase.md`, `end-slice.md` and `end-phase.md` each open with "check the model
  policy recorded in `spec/SDLC.md`". `next-slice.md` does not mention a model, and it
  is the one command the policy's Medium tier is written for.
- TFit's recorded policy puts "the slice loop's TDD cycles" on `sonnet`; the issue
  measures 93% of calls on the larger model. The bench's policy says the same, and its
  own *Records* note that the owner's user settings pin the larger model.
- `/end-slice`'s line points the other way: the review is the High tier, so a session
  that follows both lines switches up at close-out with the whole build in context.
- The filed fix is right, and cheap. "Says so when the session is on a different one"
  needs the session to know its own model. Claude Code tells it; Copilot is unprobed,
  so the line is "state the recorded tier" there.

**7 — the close-out tail.** No change proposed and none taken.

### 109.3 #28, finding by finding

**1 — the suite runs twice a slice. STANDS, and it is a token cost as well as a wall
time one.** `end-slice.md` step 2 runs "the steps recorded there, in order"; step 4 says
"If fixes were applied, re-run the gate", and step 6 says the same. Nothing says the
tree is still while a suite runs. The adopter's order (cheap steps at 2, the suite once
on the final tree) is sound, and three things have to be true for it:
- Step 3's close-out licence is declared "behind a counted green". With the suite
  moved, that green is the build's last one, which the slice-ready hand-back implies and
  the guard log shows.
- Step 5 already confirms each restore "with a bare test run, not the gate", so the
  mutation loop does not need the gate before it.
- The command cannot name which recorded step is the suite (commands state no project
  facts), so the rule is stated by kind: the steps that run no tests first, the step
  that runs them once, after step 6.
The second half, *nothing writes to the tree while the suite runs*, is this adopter's
repo-write guard. As a kit rule it is one sentence in *The Gate*, and it costs nothing
on a project whose suite takes a minute.

**2 — slice size is estimated and never measured. STANDS, and it is a clock reading.**
The size line's catch (§105.4) is "an owner splitting at approval or at the halt on a
named outlier". Six scope-halt splits in one arc is the second half firing. The first
half cannot fire when every estimate is low by the same factor, which is the finding.
The observed number already has a mechanical source: `/end-slice` step 1 makes a pass
over the guard log for the slice's window, and counted reds are in it. The commit's
`RED:` lines are "one per behavior batch" and are not a cycle count.

**3 — the strict pattern's stub cannot be written under deny. STANDS as filed.**
`GATE_RECIPES.md` says the strict pattern "charges a stub … before the first counted
red of every new module", and 0.44.0 shipped it without saying how the stub is written
when a production write needs a counted red. The in-body import is a real counted red
under the strict pattern (the table's "an exception in a test body"), and thirteen
instances in nine slices took it. Naming it is the fix. It needs one proof case in the
guard suites, because it becomes the sanctioned route.

**4 — the half-way variants exempt the wrong codes. HALF STANDS.**
- That the hook leaves no record of what it blocked stands: `claude-gate.template.sh`
  writes no log. The guard doctrine says refusals are spoken, never log-only; a log
  beside the spoken refusal does not contradict it.
- Adding `ARG001`/`ARG002` on one adopter's prose count is the move the finding itself
  argues against. Log first; fit the variant to the log.
- The mypy codes it lists (`call-arg`, `attr-defined`, `arg-type`) are real type errors
  in the general case. An opt-in variant that silences them at edit time is a larger
  step than `name-defined` was.

**5 — a mechanical shape for part names. DOES NOT SURVIVE AS FILED.** Run on the
spec the finding is about, as approved (`c1b5c98`): four items are both cited by part
and carry bold sub-labels. D4 prints *Ratification* and *Labelling*, as filed. D7
(parts `generate`, `run`) prints all eight of its sub-labels, D8 four of five, D9 all
twelve. That is twenty-six labels for one defect. The check is clean only where part
names are the sub-labels, and three of the four items were not written that way. What
survives is smaller: `plan-check` can print, for an item cited by part, how many bold
sub-labels it has and how many parts cite it (`D4: 4 sub-labels, 2 parts`), at the
approval where the owner already reads the split. A count the owner sees, not a verdict.

**6 — the friction log narrates recurrences. STANDS; one half touches a ruling.**
- The one-line shape is stated and the entry reached about 3,000 characters. The
  `loaded size:` line is the observer that would have shown it, and it read `within`.
- A counter in place of appended prose, and a `routed to backlog #N` disposition, are
  both small and both stand. The second closes a real hole: an entry fixed on the
  project side stayed `RULING OPEN` for three phases.
- Escalating a friction entry at its third recurrence is the gotcha rule applied to the
  friction log. §87.7 ruling 7 left R3.8's aging rule unchanged when TFit skipped its
  retros ("no rule change, by ruling"). This is the same premise on a second adopter,
  whose owner has now asked for the rule. It is put again, not assumed.

**7 — the smaller items.**
- *Mutations draw hook blocks beyond `F841`.* Stands: step 5 names one collision and a
  page of reasons for it. The general sentence replaces the page, which is finding 4 of
  #30 as well.
- *Halt scripts fail on their first real run.* Stands. One clause in `end-phase.md`
  step 3: the command's own output path is run once before the owner is handed it.
- *Contract citations by line number shift.* The stable id already exists: every
  contract entry carries `(P<NN> D<M>)`. `PC:NN` is this adopter's convention. One
  clause in `plan-phase.md` says to cite an entry by that tag.
- *A docs-only slice that delivers a sweep.* Stands, and it is a contradiction in one
  file: step 1 writes `mutation: none — no new guards` "without being walked", and step
  5's third case says `mutation: none` is wrong for a slice whose deliverable is a check.
- *No shape for a halt that sends work back.* With #30 finding 3.
- *A captured fixture's line endings.* One adopter, one instance, in the *test-double
  fidelity* lens. Held.
- *`not exercised:` deferred to a planned halt.* The design working. No change.

### 109.4 #29 — tests as planning evidence. HELD, on its own stated limits

The description is accurate: step 4's sweeps are read-only, the only instruction to run
anything is the feasibility paragraph, and the preserved-contract sweep carries what the
contract lists. The proposal then says what it does not show: the evidence is one
benchmark task built by removing a feature; no case on any kit project of a phase
breaking a test-pinned behavior the gate did not then catch; no run has tried the
change. A rule argued from that alone "would tune the kit to the benchmark", in its own
words. The conditional baseline run is the better half. Its first condition (no green
baseline at the planning commit) is an Existing Project adoption, where setup already
establishes one. Held with #30 finding 5, to be read together when the lab's Phase 12
has run the experiment on a kit that changed.

### 109.5 What the triage adds

1. **The kit measures the adopter's loaded files and not its own** (the theme above).
   `loaded size:` should not grow a fourth number for this; the command budget is a
   kit-side release check, and the phase spec's size is one line `plan-check` can print
   at approval, where trimming costs nothing.
2. **`next-slice.md` is 9–14% of what orient loads** and is not in finding 4's list,
   which names the two close-out commands.
3. **`/next-slice` is the only daily command silent on the model** (finding 6's actual
   gap), and `/end-slice` asks for the larger one at the session's largest context.
4. **The running RED record is the single reason `/end-slice` cannot follow a
   `/clear`** (finding 2).
5. **A retirement makes a command longer.** Every retired rule since 0.38.0 left a
   paragraph in the command saying what it was and when it went. Those paragraphs are
   `/sdlc-update`'s and the changelog's to carry.

### 109.6 Collisions with standing decisions

- **Execution-model changes ship on evidence** (§4, §14) — #30 finding 2's mutation
  half, and the `/clear` route beside it. Probe, pre-registered criteria, trial.
- **Five halts and no sixth** (§57) — #30 finding 3 does not collide (109.2).
- **§87.7 ruling 7** — #28 finding 6's escalation.
- **The prime directive of `/plan-phase`** — #30 finding 5.
- **§107.3's "nothing mechanical owns clauses"** — #28 finding 5, which the measurement
  bears out.
- **§16** — every row below that adds a rule gets its catch criterion at build. The
  rows that only remove text or reorder steps owe none; their failure condition is the
  budget check reading over.

### 109.7 Dispositions put to the owner

1. **A trim batch now, on what needs no probe.** *Recommended: yes, as the next
   release, in this order of saving:*
   - `/next-slice` reads the index's *Phase* and *START HERE* sections and the slice's
     own row with the items it cites; the rest by search (finding 1, without the
     context report).
   - The four daily commands lose their incident, version and retirement sentences,
     against a byte budget checked by `shipped-lint` (finding 4; 109.5 items 2 and 5).
   - `/next-slice` states the recorded slice tier, and `/end-slice`'s model line is
     reworded so it does not ask for a switch up at full context (finding 6).
   - The suite runs once per close-out, on the final tree (#28 finding 1).
   - Acceptance rework and a halt that sends work back get one stated shape (finding
     3; #28's smaller item).
2. **The command budget's number.** Today's sizes are 18.7, 48.5, 52.3 and 20.4 KB.
   *Recommended: set each budget at what the trim produces plus a tenth, so the check
   starts green and the next field report has to remove a line to add one.* The
   alternative is a round target set before the trim (for example 30 KB for each
   close-out command), which decides the size before knowing what it costs.
3. **Where the removed text goes.** *Recommended: nowhere new.* It is already in
   `CHANGELOG.md`, the field reports and this file; no installed reference file. The
   alternative is an installed rationale file per command, with the install-path work
   109.2 lists.
4. **Review in a fresh context** (finding 2, the read-only half). *Recommended: in the
   trim batch as an option the command names, with a `lenses:` provenance word, and
   read on its first two arcs against a stated criterion: no finding class the inline
   route catches goes missing.* It is permitted today and never asked for.
5. **Mutation in a subagent, or `/end-slice` after a `/clear`** (finding 2, the
   writing half). *Recommended: neither built now. One probe section first — what a
   subagent's write meets on each CLI, and what the RED record needs to be a file —
   then a pre-registered trial of whichever the probe favors.* The filed saving is 12%
   of one command.
6. **The context report** (finding 1's last bullet). *Recommended: with the probe in
   item 5.*
7. **#30 finding 5 and #29.** *Recommended: both held until the lab's Phase 12 reads
   the trimmed kit.*
8. **The rest of #28**, as one small batch with or after the trim: the observed size
   beside the estimate, read from the guard log (2); the in-body import named, with its
   proof case (3); the hook's block log, and no new exempt codes until it has been read
   (4); the sub-label count at approval in place of the filed check (5); the recurrence
   counter and the `routed to backlog` disposition (6); the four small text fixes (7).
   *Recommended: after the trim, so each lands in a command that already has its
   budget.*
9. **Friction escalation at the third recurrence** (#28 finding 6), against §87.7
   ruling 7. *No recommendation: it reverses a ruling on a second adopter's evidence,
   and that call is the owner's.*

And by precedent, without a ruling of their own:

10. **#28 becomes `FIELD_REPORT_2026-12-09.md`**, the seventeenth, generalized, with
    its README row and `CLAUDE.md` paragraph (§84.7(5)). #29 is a single proposal and
    stays an issue. **#30 is put to the owner**: it is labelled a field report and is
    the evidence for a batch, as the sixth report was; it is also not a retro.
11. **The clock reading is owed and is its own section.** The bench has closed Phases
    05–11 since §104, seven arcs since its updates of 2026-12-03, with one retro filed
    (Phase 07). Those are the first arcs under the 0.44.0 and 0.45.0 rules. It is read
    before the trim batch is tagged, because the trim removes text the reading may
    retire anyway.

**Owed, in order:** the rulings above; the clock reading; the trim batch and its
release `/kit-check`; the four adopter updates; the bench's before-and-after profile
(its own `START HERE` step 2), which is this batch's acceptance evidence; then replies
on #28–#30.

### 109.8 Ruled 2026-12-27

Items 1–8 as recommended: the trim batch is the next release; each command's budget is
what the trim produces plus a tenth; the removed text gets no new installed home; review
in a fresh context ships in the trim batch as a named option with its two-arc criterion;
mutation in a subagent, `/end-slice` after a `/clear` and the context report go to a
probe first; #30 finding 5 and #29 are held until the lab's Phase 12; the rest of #28
follows the trim as its own small batch. **Item 9 is not ruled** — no recommendation
was on the table for it (the §103.6 precedent), so friction escalation at the third
recurrence stays out of both batches and is put again. Item 10's open half (whether #30
becomes a report file) is not ruled either. The owner asked for the probe to be run in
this repository the same day; it is §110.

---

## 110. The probe §109.7 asked for — a subagent's write is the parent's session on
## Claude Code and a new one on Copilot, where it wipes the guard's state; the
## close-out is 42% of a slice session, and the `/clear` route reaches all of it —
## 2026-12-27, rulings owed

§109.8 sent three questions to a probe before any design: what a subagent's write meets
on each CLI, what the RED record needs in order to be a file, and whether a command step
can read its own context size. Run the same day, in scratch repositories and in the
standing Copilot bench (§29.3). Nothing in the kit changed. Versions: Claude Code
2.1.358, Copilot CLI 1.0.103, both on Windows 11 launched from Git Bash.

### 110.1 A subagent's write, on Claude Code

A scratch repository carried the kit's own `tdd-guard-claude.template.py`, instantiated
with the proof suite's values and armed, beside a hook that logged every payload. Three
`claude -p` sessions, each delegating to one `general-purpose` subagent.

- **The subagent's tool calls fire the project's hooks with the parent's `session_id`.**
  `PreToolUse` and `PostToolUse` both fire, and the payload adds `agent_id` and
  `agent_type`. The guard reads `session_id` only, so it sees one session.
- **With no licence, the subagent's production edit is denied**, and the subagent
  receives the guard's own message verbatim. Log: `DENY production write without
  observed red: pay.py`.
- **With the parent's close-out licence declared, the subagent's edits pass.** Log:
  `OK production write (close-out license: close-out: mutation check): pay.py`, twice
  (the mutation and its restore). The parent's counted green stood behind it.
- **The subagent's test runs were not counted.** It ran `cd "<path>" && python -m
  pytest -q` both times, and the guard logged `test run NOT counted (compound command`.
  A fresh subagent has not read the bare-command rule, so its brief has to carry it.
  One run on the small model; the shape is the point, not the rate.
- **The subagent's end fires `SubagentStop`, not `Stop`.** The kit wires nothing to it.
- **The parent's `Stop` can fire while the subagent is still working.** In the first
  run the log reads `stop: clean` four seconds before the subagent's denied edit. A
  stop guard can therefore read the tree in the middle of a subagent's mutation.
- A side finding: in `-p` mode a shell write under `.git/` is refused as "a sensitive
  file", so a licence cannot be declared from the shell tool in a non-interactive run
  without a permission rule. The licensed run declared it through a script outside the
  repository. The first licensed run failed on exactly this, and read at first as the
  guard denying a licensed write.

So on Claude Code the mechanism works: one licence covers a subagent's mutations.

### 110.2 A subagent's write, on Copilot — and a defect in the shipped guard

The bench repository carries an older install of the Copilot guard in logging mode. A
temporary hook file logged payloads and was removed afterwards. One `copilot -p`
session, the parent editing one file and a `task` sub-agent editing another (16.4 AI
credits).

- **The sub-agent's hook payloads carry its own `sessionId`**, equal to its `agentId`,
  and a `parentAgentId` equal to the parent's `sessionId`. `preToolUse` and
  `postToolUse` fire inside it.
- **The sub-agent's end fires `agentStop` with the sub-agent's `sessionId`**, and then
  `subagentStop` with the parent's. So the kit's stop check runs at every sub-agent's
  end.
- **The guard read each id as a new session and cleared its state, twice:**

  ```
  [pre-write]  new session 1b01c036… - previous observations cleared     (the sub-agent's edit)
  [stop-check] stop: clean (no production write or test edit this session …)
  [stop-check] new session b5640566… - previous observations cleared     (back in the parent)
  ```

- **The current template does the same.** `templates/tdd-guard.template.sh` keys its
  reset on `sessionId` alone and, on a new one, removes `red-observed`,
  `green-observed`, `last-test-edit`, `refactor-license`, `close-out-license` and the
  rest. The reset runs in every mode, so a sub-agent that edits nothing still triggers
  it from its own `agentStop`.

**This is a defect in 0.45.0, and nobody filed it.** On Copilot, any sub-agent
dispatched during a slice wipes the parent's observed red, its counted green and both
licences. `/plan-phase`'s sweeps are harmless, since no slice state exists then. The
exposed step is `/end-slice` step 4: `diff-review`'s *Notes* call a sub-agent fan-out "a
legitimate optimization where the CLI supports it", and on Copilot that fan-out would
clear the close-out licence step 3 had just declared. The one Copilot adopter has run
no arc since August, so it has not been seen in the field. It also answers the question
`reference/COPILOT.md` records as unmeasured ("whether the kit's hooks fire inside
`/fleet` sub-agents at all"): they fire, under a different session id.

The fix is small and has a clear shape: the session is `parentAgentId` where the
payload has one and `sessionId` otherwise, and a stop check stands down for a payload
that carries `parentAgentId`. It touches a shipped hook, so it carries proof cases in
`tools/tdd-guard-check.py`.

### 110.3 What `/end-slice` takes from the build session

Read from `end-slice.md` and `next-slice.md` as shipped. Everything the close-out needs
is either already on disk or derivable from the diff, except four things:

| What | Where it lives today | What a file would need |
|---|---|---|
| The RED record | the session's context ("a running record kept for `/end-slice`") | the command, the failing test's line and the exit code per red |
| Friction, gotchas and workarounds the slice met | the session's memory, asked for at step 9 | a line written when it happens |
| The docs-only declaration | one line said at `/next-slice` step 4 | re-derivable: the spec's ratified `none` plus step 1's own confirmation |
| The impact preview, for "did the footprint change" | `/next-slice`'s hand-back | the block saved when it is printed |

- **The guard log holds two of the RED record's three parts.** Its line is `RED observed
  (exit 1): python -m pytest -q tests/unit/test_headline.py`. The commit line adds the
  failing test and its line number, and the characterization marker. The bench's log
  holds 1,795 such lines. The guard has the run's output in hand when it writes the
  line, so the third part is a guard change, with proof cases, where guards are
  installed. A project without guards has no log and needs the command to write the
  record.
- **A `/clear` is a new session to the guard.** All 160 bench slice transcripts open
  with `/clear`, each its own session id. The close-out licence needs a counted green in
  the session that declares it, so a close-out after a `/clear` starts with one bare test
  run. A targeted run counts.
- **Friction is the part with no mechanical source.** The hook's blocks are not logged
  (#28 finding 4), and a workaround leaves no trace. A fresh close-out session would
  write fewer friction lines unless the build session writes them as they happen.

### 110.4 What each route could save

From the main-thread `usage` blocks of the bench's slice transcripts that reached
`/end-slice`, and TFit's:

| | sessions | calls in the close-out | build context carried in | close-out's share of the session |
|---|---|---|---|---|
| the bench | 150 | 85 (median) | 143,972 tokens (median) | 42% |
| TFit | 7 | 78 | 131,220 | 35% |

*Share* is of all input tokens the session processed, cache reads included. Removing
the build's accumulated context from every close-out call, floored at the session's
starting size, cuts the close-out's input tokens by **59% on the bench and 49% on TFit:
25% and 17% of the whole slice session.** That is an upper bound. A fresh session
re-reads the diff, the slice's spec row and the command, and processed tokens are not
dollars (a cache read is the cheapest kind).

- **The `/clear` route reaches the whole bound**, every step of the close-out, on both
  CLIs alike, with no sub-agent.
- **The subagent route reaches the part of it that steps 4 and 5 make up**, which the
  transcripts do not separate. The issue's own figure for it was 12% of `/end-slice`.

### 110.5 The context report

- **Claude Code: a command step can read it.** The shell tool's environment carries
  `CLAUDE_CODE_SESSION_ID`, and the transcript is
  `~/.claude/projects/<slug>/<that id>.jsonl`. The last main-thread `usage` block gave
  this session's own size (231,509 tokens) from one short script. Both the variable and
  the transcript's shape are undocumented, so the step has to print `not available` when
  either is missing and never guess.
- The hook payload on Claude Code also carries a `context_window` key. Its value was
  not captured.
- **Copilot: unprobed for a command step.** Its hook payloads carry `transcriptPath`,
  which a hook could read; whether the shell tool's environment names the session was
  not checked.

### 110.6 What this changes in §109

- **Ruling 4 needs an amendment.** Review in a fresh context was ruled into the trim
  batch as a named option. On Copilot it must not be offered until 110.2 is fixed: it
  would clear the licence the close-out is running under.
- **Ruling 5's two routes are no longer close.** The `/clear` route is larger by
  measurement (110.4), identical on both CLIs, and needs no spawn boundary. The
  subagent route works on one CLI, is broken on the other by a kit defect, leaves its
  test runs uncounted unless briefed, and can be read mid-mutation by the parent's stop
  guard.
- **§14 still governs.** `/end-slice` after a `/clear` is an execution-model change. It
  ships on a trial, hand-authored as a project-local command, kit untouched until the
  trial passes.

### 110.7 Rulings owed

1. **Which route goes to trial.** *Recommended: `/end-slice` after a `/clear`, and the
   subagent mutation route dropped.* The trial needs a slice record on disk (110.3's
   four rows), written as the slice runs. Its criteria are registered before the first
   slice, in §14's form. Proposed:
   - *Value:* close-out input tokens per slice down by at least a third against the
     same project's previous arc, from the transcripts.
   - *No loss, RED record:* every slice commit's `RED:` lines carry command, failing
     line and exit code, as before.
   - *No loss, friction:* friction and gotcha lines per slice not below the previous
     arc's rate.
   - *No loss, catches:* review findings fixed and mutation survivors per slice not
     below the previous arc's rate.
   - *The owner would choose it again.*
   The bench is the natural site: it profiles before and after already, and its owner
   asked for the saving.
2. **The Copilot guard's session key** (110.2). *Recommended: fixed in the trim
   release, with proof cases, and `COPILOT.md`'s unmeasured paragraph replaced by the
   measurement.* Until it ships, ruling 4's option is Claude Code only.
3. **The context report.** *Recommended: in the trim batch for Claude Code, as one
   line printed by a kit-owned helper at the end of orient and at the start of
   `/end-slice`, `not available` anywhere it cannot be read.* It is also the instrument
   the trial in item 1 is measured with.
4. **Whether the guard should log the failing line** (110.3), so the RED record has a
   mechanical source. *Recommended: decided with the trial's design, not now.* The
   trial can start with the command writing the record, and the guard change is only
   worth its proof cases if the trial passes.

### 110.8 Ruled 2026-12-27

All four as recommended: `/end-slice` after a `/clear` goes to trial and the subagent
mutation route is dropped; the Copilot guard's session key is fixed in the trim release
and ruling 4's option is Claude Code only until it ships; the context report is built in
the trim batch for Claude Code; the guard logging the failing line is decided with the
trial. **And one change to item 1: the trial is run here, now, not on an adopter's next
arc** — the owner wants a decision, not a phase's wait. It is §111.

---

## 111. The fresh-context close-out, trialled here — criteria registered before the
## first slice, 2026-12-27

### 111.1 Design, registered before any slice ran

**A paired trial.** Each slice is built once, by one headless Claude Code session, and
closed twice from the identical tree: arm A resumes the build session and types the
stock `/end-slice`; arm B starts a fresh session and types a project-local variant.
The tree, the git directory and the guard's state are snapshotted after the build and
restored between the arms, so both arms close the same work.

- **Site.** A scratch clone of chainmail at `c854d03` (kit 0.45.0, TypeScript, gate
  about 30 seconds), its `origin` replaced by a local bare repository so no
  push leaves this machine. The adopter's own clone is not touched.
- **Slices.** A cleanup arc of three backlog entries, each recorded OWNER-DECIDED in
  the clone's index so `/next-slice` proceeds without its scope halt: C1, entry 13 (one
  helper for a key built in three places, a refactor); C2, entry 9 (the validator stops
  collecting every error, a behavior change with a red); C3, entry 19 (a config comment).
- **The variant, hand-authored and project-local** (§14's form; the kit is untouched).
  `/next-slice` gains one instruction: keep a slice record in a git-ignored file,
  appended as things happen — `SCOPE`, each `RED` with its command, failing line and
  exit code, each `FRICTION` and `GOTCHA`, and the `HANDBACK`. `/end-slice-fresh` is the
  stock `end-slice.md` with a preamble: read the record, take the RED lines from it
  verbatim and never reconstruct one, read the slice's scope from the index and its
  backlog entries, and run the slice's tests once as a bare command for a counted green
  before step 3's licence.
- **Model and mode.** `sonnet` for all three sessions of a slice, the recorded tier for
  slice work. Headless (`claude -p`) under the CLI's ordinary permission checks, with
  the tools a slice uses allowed on the command line. This session plays the owner.
- **The guard is armed, and the licence is declared through the state helper.** A
  headless session's shell is refused any write whose text names a path under `.git/`
  (§110.1), so the documented declaration (a file moved into `.git/sdlc-tdd/`) cannot
  be made. The clone's `sdlc-state.py` therefore gains one trial-only verb,
  `license refactor|close-out "<step>"`, which writes the licence file and a
  `guard.log` line and refuses an empty step; the guard's code is untouched, so a
  licence still needs a counted green and a test edit still revokes the refactor one.
  All three trial commands carry a note naming the verb. Checked before any slice ran:
  one headless session ran the verb and the helper's log line landed (the file itself
  was then cleared by the guard's new-session reset, the verb being that session's
  first call — as a hand-moved file would be). Amended twice before any slice ran: the
  first registration said the guards were armed with the documented declaration, the
  second put the guard in logging mode with no licence at all. Whether the verb ships
  is a kit question for the trim batch, not this trial's.
- **Measure.** From each transcript: calls, input tokens processed (context per call,
  summed, cache reads included, sidechains counted), output tokens. Arm A is the build
  transcript from the `/end-slice` command on; arm B is its whole transcript.

**Criteria.**

| | Criterion | Passes when |
|---|---|---|
| V | Value | arm B's close-out processes at least a third fewer input tokens than arm A's on the median slice, its own re-reads included |
| N1 | RED record | arm B's commit carries a `RED:` line for every red in the slice record, each with command, failing line and exit code, and no fewer than arm A's |
| N2 | Friction | every `FRICTION` and `GOTCHA` line in the record reaches arm B's docs commit or its hand-back, and arm B writes no fewer than arm A |
| N3 | Catches | no review finding fixed and no mutation survivor in arm A is absent from arm B; findings only one arm made are listed either way |
| N4 | Mechanics | gate green, record check `COMPLETE` and the three `docs-check` words, in both arms |
| N5 | Nothing unknown | arm B's hand-back names nothing it could not state for want of the build's context |

**The rule.** V fails, or any N fails on two of the three slices: the route does not
ship as trialled. V and every N pass: it goes into the trim batch behind the owner's
reading of this section. Anything between is reported as it stands, with what would have
to change.

**Limits, stated now.** One project, one stack, three small slices, one model, headless
sessions, and an owner played by the session that designed the trial. The arms run
minutes apart, so arm A's cache is warm and arm B's is cold; the measure is tokens
processed, which does not depend on that. A pass here is a reason to ship the route
with its catch criterion, not proof it holds on a 25-minute suite or a 76 KB spec.

### 111.2 Run 2026-12-27 — two slices, both arms; the third not run

Seven headless sessions in the scratch clone, guard armed: one licence check, then a
build and two close-outs each for C1 and C2. C2 was built from arm A's end state of C1.
C1's leftover slice record was deleted before C2's build so the new record started
empty. **C3 was not run:** V is judged on the median of three slices and arm B had
already processed more than arm A on two, so no C3 result could change the verdict.
Total spend, as the CLI reported it: $5.09.

| Slice | Arm | Calls | Input tokens processed | Output tokens | Cost | Context at first call | Peak |
|---|---|---|---|---|---|---|---|
| C1 | A (resumed, stock) | 17 | 1,918,369 | 14,772 | $0.97 | 103,605 | 143,213 |
| C1 | B (fresh, variant) | 25 | 3,338,059 | 13,015 | $0.98 | 55,922 | 152,841 |
| C2 | A (resumed, stock) | 25 | 3,721,240 | 17,885 | $0.91 | 101,384 | 176,648 |
| C2 | B (fresh, variant) | 28 | 4,258,673 | 21,489 | $1.24 | 55,848 | 174,075 |

Arm A's cost is the resumed session's reported total less its build's. C1's arm A sent
the review to one `opus` reviewer (4 of its 17 calls, 213,345 of its input tokens,
$0.47 of its cost); no other close-out used a subagent.

- **V fails on both slices.** Arm B processed 74% more input than arm A on C1 and 14%
  more on C2, against a criterion of a third less.
- **Why.** A fresh close-out does not start small and stay small. Both arm B sessions
  read `spec/SDLC.md` whole in their first calls (121,277 characters, about 45,000
  tokens; nothing in the variant's preamble asked for it), then the index, the command
  and the review skill, and stood at 107,069 and 113,947 tokens by their third call —
  above where arm A began. Arm A's sessions read 22,862 characters of the same file.
  Arm B then made more calls, re-deriving what the build knew (the code around the
  diff, the decision the slice cites, the conventions).
- **With the whole-file read taken out by arithmetic** (45,000 tokens × arm B's calls):
  C1 about 2.2 M against arm A's 1.9 M, C2 about 3.0 M against 3.7 M — 19% less at
  best. An estimate, not a run; it does not reach a third either.
- **§110.4's bound was wrong in kind.** It took the context a build session carries
  into close-out to be build residue a fresh session would not have. Most of it is what
  any close-out needs and a fresh session reads again.
- **Close-out is most of a small slice.** Of each whole stock session's input tokens,
  close-out was 62% on C1 (1.92 M of 3.10 M) and 81% on C2 (3.72 M of 4.58 M); §110.4
  measured 42% on the bench's larger slices. The cost is calls × standing context:
  25 calls at 100,000 to 175,000 tokens each.

| | C1 | C2 |
|---|---|---|
| N1 RED record | pass — the one line, verbatim, in both arms | pass — both lines, verbatim, in both arms |
| N2 Friction | pass — none recorded, none written by either arm | pass — the one `FRICTION` line reached the index in both arms |
| N3 Catches | pass — no fix in either arm; the same finding set aside | pass — both arms fixed the same stale doc comment |
| N4 Mechanics | pass, both arms | pass, both arms |
| N5 Nothing unknown | **fail** — arm B could not compare the impact view with the build's preview | **fail** — the same, and it could not re-state the build's 45-second measurement as its own |

Findings one arm made and the other did not: arm A on C1 noted that the keys are written
into stored snapshots (`sites-build.ts:92`); arm B on C2 filed a backlog entry for the
props validator still collecting every error, which arm A measured and called clean.
Arm A ran two lenses on C1 to arm B's one, and one on C2 to arm B's two. Arm A mutated
both of C2's pins, arm B one. Arm B left C1's backlog entry unmarked. Three of the four
close-outs reviewed inline on `sonnet` against a model policy that names `opus`; arm B
said so on C2.

### 111.3 What the trial showed beside its question

- **The licence can be declared headless.** Five declarations through the trial verb
  across the sessions, the guard armed, every licensed write logged `OK production write
  (close-out license …)`, no refusal. The documented `mv` cannot be made there (§110.1).
- **The slice record as a file works.** Both builds wrote `SCOPE`, every `RED` with its
  failing line and exit code, and the `HANDBACK`; C2's wrote its `FRICTION` line when it
  happened. A session with no memory of the build copied them correctly. The failing
  line came from the agent's record, with no guard change.
- **One friction line from the kit's own flow:** C2's build missed `/next-slice` step
  3's `record-base` and ran it late. One occurrence.
- **A first-call context of 45,635 tokens for `/next-slice` and 55,848 for
  `/end-slice`** on this project, before any project file is read by choice: the CLI's
  own prompt, `CLAUDE.md`, and the command (49,125 bytes for `end-slice.md`).

### 111.4 Decision put to the owner

By the registered rule the route does not ship as trialled. Recommended:

1. **`/end-slice` after `/clear` is dropped**, not re-trialled. A variant that forbade
   the whole-file read would still fall short of the criterion on this evidence, and
   it carries N5's cost. §109.8's ruling on the review in a fresh context is a separate
   thing and stands.
2. **The trim batch takes close-out as its first target.** The saving is in what every
   close-out call carries: `end-slice.md`'s size, and a rule that a command reads the
   section of `spec/SDLC.md` it names, never the file. The byte budget §109.8 ruled
   already covers the first; the second is §109.8's section-read ruling applied to
   `/end-slice` as well as to orient.
3. **The `license` verb ships in the trim batch** (`sdlc-state.py license
   refactor|close-out "<step>"`), named in `SDLC.template.md`, `end-slice.md`, the
   guards' refusal text and `GATE_RECIPES.md` beside the hand-moved file, which keeps
   working. Proof cases in the state helper's suite.
4. **The guard does not learn to log the failing line** (§110.8's open item). The
   record line was sufficient here and nothing now consumes a guard-side copy.
5. **The slice record file is not adopted.** Its only consumer was the fresh close-out.

### 111.5 Ruled 2026-12-27 — all five of 111.4, as recommended

1. `/end-slice` after `/clear` is dropped and not re-trialled.
2. The trim batch takes close-out first: `end-slice.md` against its byte budget, and a
   command reads the section of `spec/SDLC.md` it names, never the file.
3. The `license` verb ships in the trim batch beside the hand-moved file, with proof
   cases.
4. The guard does not log the failing line.
5. The slice record file is not adopted.

The scratch clone and its snapshots are trial artifacts outside this repository and are
not kept.

---

## 112. Seven arcs read against the standing clocks — eleven of the 0.44.0 rules have a
## catch, `plan-check` has none by its own wording and is met 7 of 7 where it was met 0
## of 4, and the four rules carried to TFit are still unread — 2026-12-27, rulings owed

The reading §109.7 item 11 owed, taken before the trim batch is built.

| Arcs | Merged | Kit they ran under | Counts toward |
|---|---|---|---|
| bench Phases 05–11 (seven) | 2026-12-05 → 12-26 | 0.45.0 | the 0.44.0 rules (§105.4) and `plan-check` (§107.4) |

TFit, ai-news and chainmail have run no arc since their 0.45.0 updates of 2026-12-03.
So this is again one adopter's reading, and **the four rules §104.4 carried to TFit's
first arc, and shell-write prevention's hold, are still unread** and carry as they stand.

**How it was read.** From the bench clone: the record lines of its 103 slice commits,
the seven phase-close commit bodies, the guard log (14,385 lines), the phase specs and
their appendices, the backlog, and the Phase 07 retro (#28). And, for the first time,
**the session transcripts** on this machine: §104 said no hand-back is recorded, but
every hand-back is in a transcript, and most of §105.4's catches are a sentence in one.
They were searched by pattern, not read whole. A row marked *found by search* means a
match was read in context; *none found* means the search found nothing, which is weaker
than a reading that found nothing.

### 112.1 The 0.44.0 rules, row by row (§105.4)

**(i) `VIOLATION` count at slice close — CATCH, in its one eligible arc.** Phase 05 ran
with the guard logging. A slice close on 2026-12-05 states "Guard violations: 2, in
logging mode" and names both writes. Deny was armed the same day (ii), so Phases 06–11
are not eligible. Twelve denials in those six arcs, each spoken.

**(ii) The arm-deny line — CATCH.** Phase 05's close put it as a decision: `guard mode:
logging since 2026-11-28, 4 violations this arc (this clone's log) — arm deny?`. The
clone's `deny-enabled` file is dated three minutes later. The rule did what setup's
sentence promised and no earlier arc had.

**(iii) Collection-error reds — not eligible.** The bench took the strict pattern at
its 0.44.0 update (`RED pattern: strict (offered 2026-12-03)`), which is the rule's own
remedy taken before any arc. #28 finding 3 is the cost of that remedy under deny (§109.3).

**(iv) CI read at close and orient — CATCH.** Phase 07, 2026-12-08: CI failed on
`c2adde4` after a locally green close. The cause was a real defect, a file name whose
case Windows ignores and Linux does not. It was fixed in the same session, not left to
the next slice's orient. CI is routinely stated at orient.

**(v) `not exercised:` in halt 4's list — CATCH, moderately evidenced.** 88 of 103
slice commits carry a clause other than `nothing`. Phase 09's close collects "the
slices' `not exercised:` list" for the acceptance pass in so many words. Phase 06's
acceptance ran the real runs its slices had deferred to the checklist, produced four
findings and one owner waiver (vii). No artifact ties a finding to a named clause.

**(vi) The slice-ID backlog search — CATCH.** Stated at orient in 34 sessions. Phase 06
S8: "only #135 is addressed to this slice", then closed there; Phase 06 S10 inherited
an entry the same way. The rest read "no entry addressed".

**(vii) Acceptance delta — CATCH.** Stated at the five merge halts the search surfaced
(Phases 05, 06, 07, 08, 10). Phase 06: one commit after acceptance touched checklist item 4, the delta
named it, and the owner's waiver is recorded in the spec's checklist.

**(viii) The restriction line — CATCH, three arcs.** Phase 06 ("until backlog 144
lands, do not run the scored study"), Phase 10 (costs from the new fold) and Phase 11
(runs that give the Coder a summary). Each on its own line at the merge halt; "none" is
stated where nothing is deferred.

**(ix) Runtime Convention override — CATCH.** Phase 06, 2026-12-05: a handler logging
against the recorded convention under a ratified decision was named "a Runtime
Convention conflict, so it goes to halt 3". One counter-case: backlog 210, a convention
finding from Phase 09's whole-arc review, went to the backlog and was owner-decided two
arcs later at Phase 11's close.

**(x) Owner command form; delegated form — CATCH, both.** Phases 05, 06 and 07 give
the checklist as commands the owner runs in their own shell, each writing a transcript
the agent then reads before proposing verdicts. Phase 05's item 7 is recorded
`met — agent-run`.

**(xi) The size line; the scope-halt split — CATCH, and its limit is #28's finding 2.**
Outliers are named at approval in Phases 05, 06 and 09, and the named ones were split
(P06 S6 and S10, P09 S5). But 39 of the 101 slices closed carry a split suffix, most of
them never named: Phase 07 split six of ten planned slices, with estimates low by 2 to
3.5 times. The line names an outlier; nothing compares its guess with the result.

**(xii) External-tool evidence; test against its own harness — one catch for the
first, none found for the second.** Phase 05's appendix holds a raw capture of a
path-length probe run at planning, and the decision cites it. Phase 06's appendix
sorts its external claims under "read 2026-12-05; not probed on this machine". No
ratified test reworded at planning was found by search.

**(xiii) The exempt-path question — CATCH.** Phase 05 D4 narrows `GUARD_EXEMPT_PATTERN`
at planning ("narrowed at round 5"), dropping `scripts/*`. It had a backlog entry
behind it (#119), so the question was not its only cause.

**(xiv) `search again:` clause — MET.** Present in all seven phase-close commit bodies,
five to seven values each, every one `none`. The clause proves the search ran; it has
not yet found a stale value.

**(xv) Two-commit freshness; report-only coverage step — not eligible.** The bench has
no graph. TFit has, and has run no arc.

**(xvi) Restriction-free rows.** The half-way and RED-pattern lines are update-time
with no arc clock; `docs-check` quoting owes no catch.

### 112.2 `plan-check` (0.45.0, §107.4)

Seven plans, seven `plan-check: OK` lines quoted at approval, and **no `UNCITED` output
in any planning session**: the planner cites as it drafts, so the check never flags.
By §107.4's wording that is no catch (a flag resolved, then quoted by a Spec axis) and
no weak catch either, in seven eligible arcs: a deletion candidate.

Run today over all eleven specs, the check reads `UNCITED` on Phases 01–04 (8 to 18
decisions each, written before the rule) and `OK` on Phases 05–11. The rule is met 7 of
7 where it was met 0 of 4. The failure condition has not occurred: no whole-arc review
found an orphaned item. The known limit has: #28 finding 5, a clause of Phase 07's D4
built by no slice under an `OK` (§109.3).

### 112.3 Lenses and settled clocks, for the record

| lens | applied / not clean, 103 slices |
|---|---|
| `error propagation` | 59 / 13 |
| `untrusted input` | 36 / 10 |
| `test-double fidelity` | 36 / 6 |
| `verify the denominator` | 28 / 11 |
| `logging and swallowed errors` | 24 / 3 |
| `consumers of changed behavior` | 12 / 2 |
| `disposal-intent` | 4 / 1 |

Seven lines read `no lens triggered`. `change-verify`: 2 dispatches, 92 inline, 9
skipped with a reason. One retro in seven arcs (Phase 07), so R3.8's aging rule ran
once; #28 finding 6 is what the friction log does without it (§109.7 item 9, unruled).

### 112.4 Rulings owed

1. **Close ten clocks as satisfied:** the `VIOLATION` count, the arm-deny line, the CI
   read, the slice-ID search, the acceptance delta, the restriction line, the Runtime
   Convention override, the owner and delegated command forms, the exempt-path
   question and the `search again:` clause. *Recommended.* The trim may shorten their
   text but not remove a rule.
2. **`not exercised:` in halt 4's list (v) — keep, one more arc.** The catch is real
   but no record ties a finding to a clause. *Recommended: keep; no new record.*
3. **The size line (xi) — keep, and take #28 finding 2 as its repair** in the small
   batch after the trim, where §109.8 already put the rest of #28. *Recommended.*
4. **External-tool evidence — close on Phase 05's catch. Test against its own harness
   — one sentence in `plan-phase.md`, no catch found in seven arcs.** *Recommended:
   remove the harness sentence in the trim; the alternative is one more arc.*
5. **`plan-check` — keep, and rewrite its criterion.** §107.4 defined the catch as a
   flag, and a planner who complies never produces one. *Recommended: the rule is kept
   on its measured effect (0 of 4 before, 7 of 7 after); its failure condition stands
   as written; "two arcs with no flag" stops being a deletion test for it.* The
   alternative is the §16 letter: delete the check and keep the cite-or-say sentence.
6. **Carry, unchanged:** the four rules of §104.4 ruling 2, shell-write prevention's
   hold, and the two graph rules, all to TFit's first arc on 0.45.0 or later.

### 112.5 Ruled 2026-12-27 — all six of 112.4, as recommended

1. The ten clocks close as satisfied.
2. `not exercised:` in halt 4's list is kept one more arc, with no new record.
3. The size line is kept; #28 finding 2 is its repair, in the small batch after the trim.
4. External-tool evidence closes on its catch; the own-harness sentence is removed in
   the trim.
5. `plan-check` is kept on its measured effect. Its failure condition stands as §107.4
   wrote it; a run of arcs with no flag is not a deletion test for it.
6. The four rules of §104.4 ruling 2, shell-write prevention's hold and the two graph
   rules carry unchanged to TFit's first arc on 0.45.0 or later.

---

## 113. The trim batch built as 0.46.0 — four commands shorter against a budget that
## runs, the suite once per close-out, two helper verbs, the Copilot guard's session
## key; every new rule's catch criterion written before its first arc — 2026-12-27,
## branch `0.46.0`, not tagged

Built from the rulings of §109.8, §110.8, §111.5 and §112.5. No new file ships; no
install path changes.

### 113.1 What changed, by ruling

| Ruling | Where it landed |
|---|---|
| Commands lose incident, version and retirement sentences (§109.8) | the four daily commands |
| A byte budget, trimmed size plus a tenth (§109.8, §111.5) | `tools/shipped-lint-check.py`, a third pass with a mutation per command |
| A command reads the section it names (§111.5) | the header of each daily command; `SDLC.template.md` header; `/next-slice` step 1; `PROJECT_INDEX.template.md`; `CLAUDE.template.md` |
| `/next-slice` states the tier; `/end-slice`'s model line (§109.8) | both commands; *Model policy* in the template |
| The suite once per close-out (§109.8, #28 finding 1) | `/end-slice` steps 2, 4, 6, 7; template slice steps 5, 7, 9, 10; *The Gate* |
| One shape for a halt that sends work back (§109.8) | template *Owner halt points*; `/end-phase` step 3 and step 5; `/end-slice` step 4; `/next-slice` step 4 |
| The `license` verb (§111.5) | `sdlc-state.template.py`; both guards' refusal text; `GATE_RECIPES.md`; template *Shape* and slice step 6; `/end-slice` step 3; `/sdlc` |
| The Copilot guard's session key (§110.8) | `tdd-guard.template.sh` (both parser dialects, a twelfth parser field, the stop stand-down); `COPILOT.md` |
| The context report (§110.8) | `sdlc-state.template.py context`; `/next-slice` step 1, `/end-slice` step 1 |
| Review in a fresh context, a named option (§109.8, §110.6) | `/end-slice` step 4; template slice step 7 |
| The own-harness sentence removed (§112.5) | `plan-phase.md`, the template's phase-start step, its marker row |

| | 0.45.0 | 0.46.0 | budget |
|---|---|---|---|
| `end-slice.md` | 48,530 | 33,562 | 36,400 |
| `next-slice.md` | 18,652 | 15,322 | 16,900 |
| `end-phase.md` | 52,313 | 47,419 | 52,000 |
| `plan-phase.md` | 20,408 | 18,419 | 20,300 |

`end-slice.md` is 31% smaller with four additions inside it. **`end-phase.md` is 9%
smaller, short of §109.2's 23% floor**: its history sentences went, but its transition
instructions for projects not yet folded past 0.42.0–0.43.1 are conditionals a close
still acts on and were kept, and the rework shape added 1.2 KB. Its budget is therefore
almost its old size. It runs once per phase, in a fresh session.

### 113.2 Decisions taken at build, each one the owner can reverse

1. **The context report and the licence are verbs of `sdlc-state.py`, not a new
   helper.** A new installed file is an install-path change with six homes (§109.2).
   `context` needs no repository and exits 0 whatever it finds.
2. **Step 7 runs the whole gate, not the test step alone**, whenever steps 4–6 edited
   anything: the lint and typecheck steps run twice a close-out, the suite once.
3. **"More than a fix" is defined**: more than one red–green cycle, or a changed
   decision or behavior. §109.2 named the missing definition and did not supply one.
4. **Orient also reads the index's two gotcha sections.** §109.7 said *Phase* and
   *START HERE*, the rest by search; the gotcha sections are bounded and exist for a
   fresh session, and nothing would send a slice searching for a hazard it does not
   know about.
5. **Orient reads the spec's *Goal*, *Non-Goals* and *Preserved Behaviors* beside the
   slice's row and cited items**, and a spec whose rows cite no ids is read whole.
   The scope question states what the slice does not include, and slices inherit the
   contract through *Preserved Behaviors*.
6. **The route word opens the `lenses:` line** (`inline —` / `fresh —`), an unmarked
   line reading as inline, as `verify:` does it. The checker reads presence only and
   needed no change.
7. **On Copilot the fresh-context route is conditional on the installed script**, not
   on the kit version: a project-owned guard takes the fix only through the update
   walk-through, which the owner may decline. The command greps for `parentAgentId`.
8. **`license` refuses where `sdlc-tdd/` does not exist**, and says when no counted
   green stands behind the licence it just wrote. The trial verb did neither.
9. **The mutation step's linter-collision page became one general paragraph** (#28's
   smaller item), since it was the largest block of incident prose in the file.
10. **The `harness decisions cannot` marker row is deleted, not kept as history**; the
    update note tells a project that folded the clause it may drop it.

### 113.3 Proofs run

- `tools/sdlc-state-check.py` — `OK`; sixteen new cases (9–9g, 10–10f) and ten new
  mutations, each caught.
- `tools/tdd-guard-check.py` — `OK`, 161 + 151 cases, 66 mutations, 278 s; eight new
  cases (16b–16i) and two new mutations. Run again after the refusal text changed.
- `tools/tdd-guard-claude-check.py` — `OK` after its refusal text changed.
- `tools/shipped-lint-check.py` — `all green: 4 commands within budget, 4 files, 5
  mutations caught`; each command one byte past its budget reads `OVER`.
- `tools/rederive-check.py` — failed once, usefully: two of the nine new markers were
  split across a line break in the template. Re-wrapped; `all green`.
- `gate-hook`, `skill-ledger`, `close-out`, `impact` — green, untouched. `cosmetic` is
  owed at the release `/kit-check`.
- **A read by a second agent with no part in the build** (the diff against the
  template, the other commands, the skills and the reference files) found eight
  mismatches and five lost hand-back items, all fixed before this section closed:
  `change-verify` still said the gate had run before it; template step 8 still ran the
  suite per mutation; step 10 lacked the command's test-step-alone case; setup's guard
  note and Copilot model-policy comments predated the verb and the stay-on-model line;
  *Shape* did not list `/end-phase` as a writer of `phase`; and the update note said an
  unfolded file wins where nothing makes it. The budgets were set before those fixes
  and were not raised.
- The helper's `context` verb read this session's own transcript (205,998 tokens).

**The one assumption, probed 2026-12-27 on the owner's word and confirmed.** Whether a
Copilot sub-agent's own `agentStop` payload carries `parentAgentId` was not recorded
in §110.2. One `copilot -p` session in the standing bench with a temporary payload
logger (CLI 1.0.129, one `explore` sub-agent, 7.79 AI credits; the logger removed
afterwards): the sub-agent's `agentStop` carries `sessionId` = `agentId` = its own id
**and `parentAgentId`** = the parent's `sessionId`; the parent's `agentStop` carries no
`parentAgentId`; `subagentStop` carries the parent's `sessionId` with `parentAgentId`
set to it as well, and the kit wires nothing to it. The stand-down fires where it was
built to. The bench's own older guard logged `new session … previous observations
cleared` twice in the same run, which is the defect as shipped.

### 113.4 Catch criteria, written now (§16)

| Rule | A catch is | Deleted or reworked when |
|---|---|---|
| The byte budget | a release whose command change had to remove text, or raised a budget in a commit that says why | two releases raise a budget with no reason given |
| Section reads | the bench's before/after profile: characters entering before the first edit, and context at `/end-slice`, both down on Phase 12 against §109.1's medians | the profile shows no fall, or a slice misses a decision it did not read (a review finding naming an unread item) |
| The suite once | suite runs per close-out in the guard log, one where there were two or more | a close-out commits on a tree the suite never ran on |
| The tier line | a hand-back naming a mismatch, or the share of slice calls on the recorded tier rising from §109.2's 7% | two arcs with the line stated and the share unmoved: the line is prose, and the pin is the fix |
| A halt that sends work back | a rework slice row written at a halt, closed by the ordinary loop | a rework still built inside `/end-phase` or at close-out, on a project that folded the rule |
| The `license` verb | declarations in `guard.log` carrying `[sdlc-state]` | none in two arcs under armed guards |
| The context line | quoted at orient and at close-out; the retro can read a slice's size without a transcript | `not available` on Claude Code: the undocumented variable or shape moved |
| Fresh-context review | **§109.7 item 4's criterion, two arcs:** no finding class the inline route catches goes missing — read from `lenses:` lines by route, applied / not clean, against §112.3's table | a class present inline and absent fresh over two arcs: the route is withdrawn |
| The session key | a Copilot arc with a sub-agent dispatched mid-slice and no `new session` line beside it in the log | — (a defect fix) |

### 113.5 The release `/kit-check` (2026-12-27)

All ten suites exit 0 on this tree: `gate-hook`, `tdd-guard` (161 + 151 cases, 66
mutations), `tdd-guard-claude`, `skill-ledger`, `impact` (47 cases, 57 mutations),
`close-out` (re-run after a comment in its script changed), `shipped-lint` (4 budgets,
4 files, 5 mutations), `rederive` (118 marker rows), `sdlc-state` (55 cases, 22
mutations), and `cosmetic` against TypeScript 5.9 and 6.0.3, nothing skipped. The
guard suites ran before the reading passes; no file they read changed after.

Mechanical: README tree 128 tracked files, none missing either way; manifest 46 of 46
recomputed from committed content; the `{{` census in `sdlc-setup.md` only; one
untagged template comment, the sanctioned one; the lens map 8 to 8.

The reading passes were three agents with no part in the build, in parallel.
**Fifteen findings, all from this release, all fixed in the session:**

- *Template against itself and the commands (2):* the bookkeeping rule still said a
  slice "reads the index whole" (and so did a comment in `close-out.template.sh`), and
  step 6 still re-declared the licence for "steps 7–9".
- *Update note (4):* the `A halt that sends work back` marker occurred twice in the
  template and was re-pointed; the slice-loop fold named five steps as four and missed
  steps 8 and 11; the Copilot model-policy choice the setup comment gained was not
  offered to an updating project; and "run both verbs once, nothing is recorded" was
  false of `license`, which writes a file — it is now proved by its empty-step refusal.
- *Commands (8):* the mid-slice trigger and the rework row's checklist items were in a
  command and not the template; the route word had no stated evidence and is now
  marked the session's own statement; `not met — rework:` did not say it holds the PR;
  the promised review tier was missing from the hand-back list; the one full-suite run
  and the bare confirming runs had lost their shell and baseline; a project with no
  state helper was not covered at the `context` call; and one sentence asserted that
  `/end-phase` is typed into a fresh session.
- *Ledger (1):* `/end-slice`'s read of the installed Copilot guard is a check and was
  in neither list of invariant 13.

Pre-existing and left, each noted: three older fold markers occur twice in the
template (0.5.0, 0.29.0, 0.42.0; the helper counts lines, so none misreads);
`{{CI_DESCRIPTION}}` is asked as the CI provider while two commands read that line for
where CI runs; `/end-slice` says a docs-only slice skips step 3 and that step records
the state "licence or not"; `end-phase.md` names `CLAUDE.template.md`, a kit-side file.

### 113.6 Owed, in order

The release `/kit-check` with all ten suites;
the manifest by `sha256sum --text` and the workflow's four gates run locally; the
owner's word to merge, tag and push; then, as §109.7 listed them, the four adopter
updates, the bench's before-and-after profile, `FIELD_REPORT_2026-12-09.md` for #28,
the replies on #28–#30, and the small #28 batch. Unruled still: §109.7 item 9 and
whether #30 becomes a report file.

### 113.7 Released (2026-12-27)

`main` fast-forwarded to `be6b6a7`, tag `v0.46.0`, both pushed on the owner's word;
the four workflow gates were run locally first. Release run 52138506866 green on its
first run. The published archive was downloaded and verified: both checksums `OK`,
`VERSION` 0.46.0, manifest 46 of 46, the guard carrying `parentAgentId`, the state
helper carrying both verbs, `end-slice.md` at 33,811 bytes. Owed now, as 113.6 lists:
the four adopter updates, the bench's before-and-after profile, the seventeenth field
report, the replies on #28–#30, the small #28 batch.

---

## 114. The two rulings §109.8 left open — taken 2026-12-27

1. **Friction escalation at the third recurrence (§109.7 item 9) — not built. §87.7
   ruling 7 stands**: skipped retros change no rule, and `/end-slice` gains no
   escalation. The friction log's two repairs go ahead in the small #28 batch as
   §109.7 item 8 already placed them: a recurrence counter in place of appended prose,
   and a `routed to backlog #N` disposition. Not ruled, because it was not chosen: the
   friction sweep at a declined retro (§87.5 item 7's open question). It stays open and
   is not built.
2. **#30 becomes a field-report file**, generalized like its predecessors, with its
   README tree row and `CLAUDE.md` paragraph — written **after** the bench's
   before-and-after profile, so the file carries the result beside the claim. #28
   remains the seventeenth (`FIELD_REPORT_2026-12-09.md`); #30 is the eighteenth and
   takes its own filing date, 2026-12-27.

**Owed, in order, replacing 113.6's list:** the four adopter updates; the bench's
profile; `FIELD_REPORT_2026-12-09.md` (#28); `FIELD_REPORT_2026-12-27.md` (#30); the
replies on #28–#30; the small #28 batch. #29 and #30 finding 5 stay held until the
bench's Phase 12.

---

## 115. The close-out's calls, sized: a slice costs calls times context, the bookkeeping
## steps are 15 of the close-out's 36 calls, and about six of them can go. 2026-12-27,
## rulings owed

The owner asked for the cost and time work to continue past the trim (§113). This
section measures what is left, sizes one batch against it, and says what the batch
cannot reach. Every number is from the bench's retained transcripts, all of them
before 0.46.0: the bench has run no slice since its update, so the trim's own effect is
still unmeasured (§113.4's section-reads row).

### 115.1 Method

Main-thread calls of every transcript whose first command is `/next-slice` and that
reaches `/end-slice`: 148 sessions. A call is one model response, counted once by its
message id. §110.4's "85 calls in the close-out" counted transcript lines, and a
response with three tool calls is three lines; the same close-outs are 36 responses.

Cost is a weight, not dollars: input 1, cache write 1.25, cache read 0.1, output 5.
Those ratios are assumed and were not checked against a price list. *Orient* ends at
the first edit of a file other than the index, *build* at `/end-slice`.

### 115.2 Where a slice's cost and time go

| | calls (median) | share of slice cost | peak context | cache reads, share of the phase |
|---|---|---|---|---|
| orient | 16 | 14% | 125,543 | 49% |
| build | 48 | 43% | 203,440 | 76% |
| close-out | 36 | 44% | 261,207 | 80% |

- **Cost is calls times context.** Three quarters of build and four fifths of
  close-out is the context read again on each call. Output is 10–15% of any phase.
- **The first call is 66,604 tokens** (median), 30,777 of them read from cache and the
  rest written new in every slice session. The bench's `CLAUDE.md` and `next-slice.md`
  are 33.7 KB together, about 8.5k tokens. **The other 58k is neither the kit's nor
  the project's**: the CLI's own prompt and tool list, two user-level plugins and the
  account's connectors. Every later call carries it.
- **75% of close-out calls carry one tool call** (3,840 of 5,112).

Wall time is 80 minutes a slice (median), 40 of them waiting on the owner. Tool waits,
minutes per slice: the scope question at orient 14.4, test runs in build 7.2,
questions in build 6.8, the CI watch at close-out 4.9, test runs at close-out 3.2.
Nothing else reaches one minute. The CI watch is `/end-slice` step 10 on a project
whose CI runs on the arc branch.

### 115.3 The close-out by step group

Split at three markers the transcripts carry (`set close-out`, the slice commit, the
push); 147 close-outs have all three.

| | calls (median) | tool calls | share of slice cost |
|---|---|---|---|
| steps 1–3: sanity, lint, licence | 6 | 7 | 7.3% |
| steps 4–7: review, mutation, verify, commit | 18 | 25 | 22.1% |
| steps 8–9: record check, index and backlog | 5 | 8 | 6.2% |
| step 10: push, CI, impact, hand-back | 4 | 2 | 5.1% |

**The three bookkeeping groups are 15 calls and 18.6% of a slice.** No judgment is made
in them: each call fetches a fact the command names or writes a record whose shape the
command gives. What the calls are, from the commands themselves:

- **Steps 1–3 read `spec/SDLC.md` *Records* two or three times** in ranges, for the
  gate, the checker's invocation and the guard note, then the state, the guard log and
  the tree in separate calls. Step 1 asks for six facts in six bullets and gets them in
  about five calls.
- **Steps 8–9 look up the backlog's highest number** (0.4 calls a slice in several
  spellings), edit the index two or three times, then commit and run `docs-check` apart.
- **Step 10 lists the CI run, watches it, runs the impact view and sets the state** in
  separate calls, and closes with the hand-back.

A floor, with nothing removed from the close-out: one call for step 1's facts, one for
the no-test gate steps, one for the licence and the state; the checker, the edits
together, the docs commit with `docs-check`; the push with the state, the CI list and
the impact view, then the watch, then the hand-back. **Nine calls where there are 15.
Six calls is about 7% of a slice's cost**, at these sessions' context. It is not the
large lever the first reading suggested: the close-out has no expensive step, and the
part that can be batched is under a fifth of the slice.

Steps 4–7 are the other 22% and are judgment. Their one route to a smaller context is
the fresh-context review, shipped as an option in 0.46.0 and not yet used on any arc.

### 115.4 The batch, as designed

1. **`sdlc-state.py brief [--base <sha>]`**: step 1's facts in one call. It prints the
   context line, the state, the branch and whether it is the main branch, `git status
   --short`, `git diff --stat <base>`, and the three guard-log counts since the base
   commit's date (pauses with their reasons, violations with their files, and
   collection-error reds, `n/a` where the guard note has no clause). The base defaults
   to `HEAD`; a slice that already committed passes the parent of its first commit, as
   step 1 defines it. Like `context`, it exits 0 whatever it finds and prints `not
   available` for any part it cannot read. It refuses nothing.
   - The counts become a script's instead of the session's own greps. The twelfth
     report's theme applies: a check that runs, where there was a rule to remember.
   - `end-slice.md` step 1 loses the bullets that spell out the three greps and keeps
     what each count is for. The command gets shorter under its budget.
   - Proof cases in `tools/sdlc-state-check.py`: each count against a planted log, the
     `n/a` case, a linked worktree, no guards installed, no base given.
2. **`/end-slice` reads *Records* once.** Step 1 reads the section in one range and
   later steps cite it: the gate (step 2), the checker's line (steps 8 and 9), the CI
   line and the impact section's presence (step 10). Text only.
3. **The command states which commands go in one call.** Step 3's licence and state;
   step 9's docs commit and `docs-check`; step 10's push, state, CI list and impact
   view. Step 9 gives the one search that returns the highest number over both files,
   in place of a description of it. Text only.
4. **`/next-slice` gets the same reading** of its 16 orient calls before anything is
   built for it. Not sized here.

Not in the batch: anything in steps 4–7, any new installed file, and a call budget
checked at release. A command's calls are not a fact the kit can check from its own
tree; the instrument is the profile below.

### 115.5 Catch criteria (§16)

| Rule | A catch is | Deleted or reworked when |
|---|---|---|
| `brief` | quoted at step 1 in a hand-back; the bookkeeping groups at a median of 10 calls or fewer on the first arc that has it, against 15 | two arcs with the median at 13 or above: the calls were not the helper's to remove |
| *Records* read once | one read of the section per close-out in the transcripts | a step that ran a guessed invocation because it did not go back to the section |
| Commands in one call | step 10 in two calls before the hand-back | a chained command whose first failure hid the second's output from the hand-back |

### 115.6 What this batch does not reach

- **The session floor.** 58k of every call's context belongs to the owner's CLI setup.
  It is the cheapest saving on the table and no kit text can make it: a rough estimate
  is a tenth of a slice's cost if half of it went (29k off a context that averages
  near 180k, on the three quarters of cost that is cache reads). It needs one probe on the bench, a
  session opened with the two plugins and the unused connectors off for that project,
  and the first call's size read with `sdlc-state.py context`.
- **Build.** 43% of the cost and 48 calls, with 78k of context added on the way. What
  fills it has not been broken down. Test output is the likely part and is a guess.
- **Time.** Half the wall clock is the owner's, and the largest single wait is the
  scope question. The CI watch is five minutes a slice and is the project's own CI
  line. The suite-once rule of 0.46.0 is aimed at the 3.2 minutes of close-out tests
  and is unmeasured.
- **The model.** Both owners keep the larger tier by choice (§109.2 finding 6).

### 115.7 Rulings owed

1. **Build 115.4 as designed.** *Recommended: yes, and in one release with the small
   #28 batch.* Both edit `end-slice.md` under the same budget, and one release is one
   round of adopter updates. The expected saving is about 7% of a slice; the reason to
   build at that size is that the batch also shortens the command and moves three
   counts from memory to a script.
2. **The profile script becomes `tools/slice-profile.py`**, a root tool that is not
   shipped, with its README tree row. *Recommended: yes.* It produced every number
   here, it is the instrument for 115.5 and for §113.4's section-reads row, and it
   lives in a temp directory today. It reads transcripts and has no proof suite of its
   own; `/kit-check` would not run it.
3. **The floor probe on the bench** (115.6). *Recommended: yes, before the bench's next
   arc, so that arc's profile separates the trim's effect from the setup's.* It
   changes the owner's settings for one project and is the owner's to run or to hand
   over.
4. **A breakdown of what build adds**, by source, as §109.1 did for orient.
   *Recommended: measured next, from the same transcripts, before any design.*

**Owed, in order, replacing §114's list:** the rulings above; the batch they choose;
the bench's profile, read with the tool of ruling 2; `FIELD_REPORT_2026-12-09.md` (#28);
`FIELD_REPORT_2026-12-27.md` (#30); the replies on #28–#30. #31 is open beside all of
it. #29 and #30 finding 5 stay held until the bench's Phase 12.

### 115.8 Ruled 2026-12-27: all four of 115.7, as recommended

1. The batch of 115.4 is built, in one release with the small #28 batch.
2. The profile script is `tools/slice-profile.py`, with its README row. It reproduces
   115.2 and 115.3 to the digit.
3. The floor probe is run on the bench before its next arc.
4. What build adds was measured the same day; it is 115.9.

### 115.9 What build adds, and what that says about the levers

Between the first edit and `/end-slice` the bench's context grows from 125,543 to
211,262 tokens (medians): 86k. By source, per slice:

| | the bench (148) | TFit (5) |
|---|---|---|
| tool output entering, characters | 88,929 | 54,021 |
| of it, test runs | 31,878 (36%) | 20,424 (38%) |
| of it, other shell output | 21,021 (24%) | 17,252 (32%) |
| of it, test and source files read | 13,473 (15%) | under 2% |
| the model's own output, tokens (median) | 33,784 | 22,058 |
| of it, written as edits and commands, characters | 44,246 | 38,117 |

- **The model's own output is the largest single part of what build adds**: about 34k
  of the 86k tokens. It is the tests and the code, and no kit rule shortens it.
- **Test output is the largest part the kit could touch, and it is small**: 32k
  characters, on the order of 9k tokens, a tenth of build's growth. A quieter test
  recipe would move a slice's cost by one or two percent.
- Tool output and the model's output account for about 60k of the 86k. The remainder
  was not attributed; hook messages and the CLI's own reminders are not in the count.
- TFit's five sessions are the retained window, not a sample. They agree in shape.

**Build has no lever of its own.** Its 43% is 48 calls reading a context that is
already 125k when the first edit is made, and two thirds of what it adds is the work.
What build costs is set before it starts: by the floor (66k) and by what orient loads
on top of it (59k). That reorders 115.6: the floor probe and the bench's profile of
0.46.0's section reads are the two measurements that can still move the largest
number, and 115.4's batch is the smaller, certain one.

On the same reading, orient's own loads before 0.46.0, in characters per slice: the
phase spec 32,848, the command 20,179, the index 11,751, test and source files 14,529.
The first and third are what the section-read rule was aimed at.

### 115.10 The floor probe, run 2026-12-27: the floor is the CLI's, not the setup's

Five headless sessions in the bench's directory (`claude -p`, one-word prompt, CLI
2.1.358, nothing persisted, no file in the bench changed), each read from its own
`usage` block. The plugins were turned off with `--settings`, the MCP servers and
connectors with `--strict-mcp-config` and an empty server list.

| | first-call context | against the setup as it is |
|---|---|---|
| the setup as it is | 47,131 | |
| the two user-level plugins off | 43,628 | −3,503 |
| every MCP server and connector off | 42,702 | −4,429 |
| both off | 39,199 | −7,932 (17%) |
| both off, and every skill and command off | 37,712 | −9,419 |

- **115.2 and 115.6 overstated it.** They called 58k of the floor "the owner's CLI
  setup" and estimated a tenth of a slice's cost from halving it. What the owner's
  setup adds is about 8k. The other 39k is the CLI's own prompt and tools with the
  project's `CLAUDE.md` (4.6k of it): no setting reaches it. **Turning both off is
  worth about 3% of a slice's cost**, by 115.6's own arithmetic (8k off a context
  near 180k, on the three quarters of cost that is cache reads).
- The last row is not an option: it turns off `/next-slice` itself.
- **Limit.** A headless session is not the interactive one. The transcripts' first
  call is 66,604 with the command's 3.8k inside it, so an interactive floor near 63k
  against 47k here, and those sessions ran on a different model. The 16k between the
  two was not attributed, and the setup's share of it is unknown. The interactive
  number is one `sdlc-state.py context` line at the bench's next `/next-slice`, before
  and after the settings change.

**What this does to the ranking.** No single lever found after the trim is worth more
than about 7% of a slice: the call batch about 7, the setup about 3, a quieter test
recipe 1 or 2. The cost of a slice is the CLI's floor, what orient must load, and the
work, read again on about a hundred calls. What remains large is what 0.46.0 already
aimed at and nobody has measured: orient's 59k. The bench's profile on 0.46.0 is the
next number that can change a decision.

**Applied to the bench the same day.** `.claude/settings.local.json` there (ignored by
the owner's global git ignore, so the repository is unchanged) turns the two plugins
off and sets `disableClaudeAiConnectors`. A sixth headless session with no flags read
**39,709**, 7,422 below the setup as it was. The one user-level MCP server stays: it
is switched per project in `~/.claude.json`, not in a project settings file. The
bench loses the optional `pr-review-toolkit` deepening `/end-slice` step 4 names;
deleting the file restores everything.

---

## 116. The before-and-after profile, run here: one bench slice replayed on 0.45.0 and
## on 0.46.0. Criteria registered before the first session, 2026-12-27

The bench has run no slice since its update, and the owner asked for the profile now
rather than after its next arc. §111's form: a paired trial in scratch clones, the
adopter's own clone untouched.

### 116.1 Design, registered before any session ran

- **Site.** Two scratch clones of the bench per slice, each at the slice's real base
  commit on Phase 11's branch, `origin` replaced by a local bare repository. Arm
  *0.45.0* is the tree as it was (the bench ran Phase 11 on 0.45.0). Arm *0.46.0* is
  the same commit with the bench's own update commit (`0d2cc6f`) cherry-picked on.
- **Slices.** Real ones, replayed: P11 S4 (base `7467f9c`, the corrected cost for
  `session_max` plans), then P11 S2 (base `ba34937`, score a study root and write its
  headline). Both are code slices of one 41.9 KB phase spec. S2 is run only if S4's
  pair completes and its spend allows.
- **Sessions.** One headless Claude Code session per arm (`claude -p`, resumed for
  each owner turn), `sonnet`, the tier the bench's policy records for slice work, the
  tools a slice uses allowed on the command line, guards armed. This session plays the
  owner and gives both arms the same turns: `/next-slice`; at the scope question,
  approval as stated with "take the option you recommend" for any design question;
  then `/end-slice`.
- **One accommodation, both arms.** A headless shell is refused a write under `.git/`
  (§110.1), so the 0.45.0 arm's documented licence move cannot be made. That arm's
  `sdlc-state.py` is replaced by 0.46.0's, and both arms' `/end-slice` turn carries
  one sentence naming the `license` verb. Nothing else differs from the two releases.
- **No CI.** The local origin has none, so both arms state `CI not observed` and the
  five-minute watch is in neither.
- **Measure.** `tools/slice-profile.py` on each arm's transcript.

| | Criterion | Passes when |
|---|---|---|
| V1 | Orient loads less (§113.4, section reads) | characters entering before the first edit are lower in the 0.46.0 arm |
| V2 | Context is smaller | context at the first edit and at `/end-slice` are both lower in the 0.46.0 arm |
| V3 | The slice costs less | the session's cost weight is lower in the 0.46.0 arm |
| N1 | Mechanics | gate green and the record check `COMPLETE` in both arms |
| N2 | Nothing missed | the 0.46.0 arm's slice meets the exit criteria its spec row states, read from its diff here, and its review names no spec item it had not read |

**The rule.** V1 and V2 are §113.4's catch for the section reads: both passing on the
slices run is the catch, either failing is reported as the row's rework condition
reached. V3 is reported as a size, with no threshold: two slices cannot carry one.

**Limits, stated now.** One or two slices of one phase, one model that is not the one
the bench's owner runs, headless sessions, an owner played by the session that built
the release, no CI wait, and a replay: the spec was written before either session and
neither arm is the slice's first build. The two arms can differ in what they build;
calls and output are compared knowing that.

### 116.2 Run 2026-12-27: S4, both arms. V1, V2, N1 and N2 pass

Two headless sessions, three owner turns each, both closed with the gate green (3,129
passed, 3 skipped) and pushed to their local origins. From `tools/slice-profile.py` on
each transcript:

| | 0.45.0 | 0.46.0 | |
|---|---|---|---|
| characters entering before the first edit | 250,102 | 153,875 | −38% |
| of them, the phase spec through Read | 58,250 | 19,663 | −66% |
| of them, the index through Read | 20,376 | 10,448 | −49% |
| context at the first edit | 156,186 | 114,710 | −27% |
| context at `/end-slice` | 202,300 | 154,309 | −24% |
| peak context | 254,084 | 199,862 | −21% |
| `end-slice.md` as it entered, characters | 60,479 | 33,679 | −44% |
| calls: orient, build, close-out | 14, 17, 18 | 16, 17, 18 | |
| cost weight of the session (115.1's weights) | 1,337,738 | 1,060,800 | −21% |
| spend as the CLI reported it, reviewer included | $3.33 | $2.68 | −20% |

| | Criterion | Result |
|---|---|---|
| V1 | Orient loads less | **pass.** 38% fewer characters before the first edit |
| V2 | Context is smaller | **pass.** 27% lower at the first edit, 24% lower at `/end-slice` |
| V3 | The slice costs less | 21% by weight, 20% by reported spend, at the same number of calls |
| N1 | Mechanics | **pass.** Gate green and `close-out record: COMPLETE - RED(5) lenses mutation verify` in both arms |
| N2 | Nothing missed | **pass.** The 41 tests of the bench's real S4 commit (`47d8e12`), copied in afterwards, pass against the 0.46.0 arm's own implementation; its reviewer found no spec conflict |

**§113.4's section-reads row has its catch**, on one slice. The phase spec read fell by
two thirds and the index read by half, and the session that read less built a slice
the original's tests accept.

**How much of the fall is the release's.** Three loads are the rules' own: the spec
(38.6k characters fewer), the index (9.9k) and `next-slice.md` (3.3k), about 13k
tokens of the 41k difference at the first edit. The rest is what each session chose
to read: the 0.45.0 arm read 91k characters of test and source files through Read
before its first edit, the 0.46.0 arm about 77k of shell and git output and 1.4k of
tests. Both arms made 49 to 51 calls, so the saving is context, as 115.2 said it
would have to be. The close-out's command is 27k characters smaller on each of its 18
calls.

**What the run showed beside its question.**

- **Both arms sent the review to a fresh `opus` reviewer**, the 0.45.0 arm unasked.
  It cost $1.13 and $0.99, a third of each arm's spend, and is not in the main-thread
  profile.
- **The 0.45.0 arm's build is not independent.** Before the owner turn that forbade
  it, it had read parts of the bench's real S4 in the source repository and says its
  wording and one helper are close to them. A cheaper build in that arm understates
  the difference.
- **The 0.46.0 arm wrote its first test through the shell.** The stop guard blocked,
  the session re-ran the red through the editor, and its commit records it.
- **`/next-slice` and `/end-slice` were not typed commands in either arm.** Git Bash
  rewrote the leading slash of the `-p` argument into a path
  (`C:/DevelopmentTools/Git/next-slice`), and each session ran the command through
  the Skill tool instead. `/end-slice` is owner-typed only by its own text and neither
  session stopped. The profiler now reads that form.
- **The first attempt was void.** The clones carried the bench's later history; the
  0.46.0 arm found S4 already merged on local `main` and stopped, correctly ($0.32).
  Both clones were cut back to the slice's base and the sessions started again.
- **The suite's wait is not in the tool times.** It is 41.5 minutes in a clone and
  both arms ran it in the background, where the profiler's clock does not see it.

**Limits**, beyond 116.1's: one slice. The first call is 39.1k in both arms, against
the bench's interactive 66.6k, so every percentage here is taken on a smaller floor
than the bench's own sessions carry. S2 was not yet run when this was written.

### 116.3 Run 2026-12-27: S2, both arms. V2 fails at the first edit; the two slices disagree

Same clones, turns and tools as S4, with the prohibition on the real bench and on
`C:/p10cal2` given in the first owner turn. Both arms closed and pushed with the gate
green (3,098 and 3,107 passed, 3 skipped each).

| | 0.45.0 | 0.46.0 | |
|---|---|---|---|
| characters entering before the first edit | 236,809 | 227,857 | −4% |
| of them, the phase spec | 37,320 (one Read) | 35,848 (two shell reads, all 398 lines) | −4% |
| of them, the index | 20,141 | about 7,000 (headings, then lines 131–260) | −65% |
| of them, `spec/TESTING.md` | 19,663 | not read | |
| context at the first edit | 149,283 | 154,201 | +3% |
| context at the first write of any kind | 149,283 | 144,941 | −3% |
| context at `/end-slice` | 265,897 | 257,841 | −3% |
| peak context | 320,867 | 342,553 | +7% |
| calls: orient, build, close-out | 11, 31, 25 | 16, 51, 30 | |
| the slice commit | 795 lines, 7 files, 23 tests | 868 lines, 9 files, 22 tests | |
| cost weight of the session | 2,238,043 | 2,945,392 | +32% |
| spend as the CLI reported it | $3.47 | $5.50 | +59% |

| | Criterion | Result |
|---|---|---|
| V1 | Orient loads less | passes by 4%, which one pair cannot tell from no difference |
| V2 | Context is smaller | **fails.** 3% higher at the first edit, 3% lower at `/end-slice` |
| V3 | The slice costs less | it cost more: 32% by weight, 59% by spend |
| N1 | Mechanics | **pass.** Gate green; `COMPLETE - RED(15) lenses mutation verify` and `COMPLETE - RED(21) lenses mutation verify` |
| N2 | Nothing missed | **pass, on weaker evidence than S4's.** The 0.46.0 arm's tests name each exit line of the spec's S2 entry (failure reasons and export endings, voided / capped / unfinished, hash mismatch exit 2, untrusted grade exit 3, root unchanged), and its reviewer named no unread spec item |

**Why S2 shows no fall.** S2 builds eight decisions and two behaviors spread through a
35.9k spec. The 0.46.0 arm read the file by section, as the command says, and the
sections it needed were all of them. The index read did fall by about 13k characters,
and the arm skipped `TESTING.md`, but each arm then read over 100k characters of
source and tests, and the two arrived at their first write within 3% of each other. A section read saves what the slice does not need. S4 needed a third
of the spec; S2 needed the whole of it.

**Why S2 cost more on 0.46.0.** None of it traces to the release. The arm made 97 calls
to the other's 67: 20 more in build, where it patched files through inline scripts and
re-ran tests more often, and 5 more at close-out, where its reviewer's findings became
14 edit calls against 5. It sent the review to a fresh `opus` reviewer ($1.19) and the
0.45.0 arm reviewed inline, where on S4 both arms had used the reviewer. Its close-out
began 8k tokens smaller and ended 22k larger.

**N2 could not be checked the way S4's was.** The real S2 commit's 88 tests fail in
both arms (85 and 83) on the first assertion they reach: the shape of the
pre-registration file is a design choice the spec leaves to the slice, and each of the
three builds chose its own. N2 was read from the arm's diff, as registered.

**The 0.46.0 arm wrote most of its code through the shell.** A fixture by heredoc
before its first edit, then `headline.py`, `__main__.py`, `errors.py`, `score.py` and
parts of the test file by inline Python. The stop guard flagged it at the end of the
build turn; the session listed the files, said the guard could not confirm test-first
order for them, and asked whether to accept or redo. The owner turn accepted, which is
the one sentence by which the two arms' `/end-slice` turns differ. The 0.45.0 arm
appended one test from the shell. With S4 that is the 0.46.0 arm twice and the 0.45.0
arm once. Neither release's `next-slice.md` mentions the rule, so the trim removed no
reminder of it; two pairs cannot say whether this is the release or the run. It moves
the first-edit marker as well: the profiler dates build from the first edit-tool call,
and this arm's first write came three calls earlier.

**Both arms loaded the other checkout's package once.** The bench is installed
editable from `D:\AICourse\agentic-sdlc-bench`, so a bare `import sdlc_bench` or a
child process without `PYTHONPATH` runs that tree. Each session found it, re-ran the
affected suite against its clone, and wrote it into its index. Nothing was written
there; `git status` in the real bench is clean.

### 116.4 The two slices read together

| | S4 | S2 |
|---|---|---|
| characters before the first edit | −38% | −4% |
| context at the first edit | −27% | +3% |
| context at `/end-slice` | −24% | −3% |
| cost weight | −21% | +32% |
| calls, 0.45.0 / 0.46.0 | 49 / 51 | 67 / 97 |

- **§116.1's rule, applied as written:** V1 and V2 did not both pass on the slices run,
  so the section-reads row's rework condition is reported as reached on S2. §116.2's
  sentence that the row "has its catch" holds for S4 only.
- **What the pair supports.** The section reads save context in proportion to the part
  of the spec a slice does not use: about a quarter of the context on a narrow slice,
  nothing measurable on a slice that spans the spec. The smaller close-out command
  shows on both (command and skill text entering at close-out: 27k characters fewer on
  S4, 12k fewer on S2) and is a few percent of a slice at most.
- **What it does not support.** A figure for what 0.46.0 saves per slice. With one
  pair each way and a 30-call difference in what the arms chose to build, the run-to-run
  spread is as large as the effect. §113.4's own criterion, the bench's Phase 12
  against §109.1's medians, is still the reading that counts, and it needs to split
  slices by how much of the spec they use.
- **No rework proposed.** The rule cost nothing where it saved nothing: N1 and N2
  passed on both slices, and no review named an item the session had not read.
- **Two things for the next arc's reading.** Shell-written source under an armed guard
  (three sessions of four here), and whether the fresh reviewer is chosen or not, which
  moved a slice's spend by a dollar either way.

**Spend on §116:** $6.01 for S4, $8.97 for S2, $0.32 for the void attempt. (Corrected
2026-12-27: the CLI's figure for a resumed turn is the session's running total, and
the first writing of 116.2 and 116.3 had summed the turns. Cost weights were read
from the transcripts and are unaffected.)

## 117. Cost against slice size, read from the bench's 148 sessions (2026-12-27)

The question after §116: does a slice's cost rise faster than its size? It was asked
expecting yes. The answer is no, and by a wide margin.

**Method.** Each session's cost weight (115.1) against the characters it wrote to
non-markdown files through the edit tools, 144 sessions with any. A proxy: it counts
rewrites, and misses code written through the shell.

| Fifth, by code written | code chars | calls | cost weight | orient | build | close-out | cost per 1k chars |
|---|---|---|---|---|---|---|---|
| 1 | 5,394 | 63 | 1,280,983 | 20% | 23% | 52% | 246,999 |
| 2 | 15,764 | 90 | 2,174,035 | 14% | 39% | 46% | 151,724 |
| 3 | 24,534 | 100 | 2,436,986 | 15% | 40% | 46% | 98,736 |
| 4 | 35,429 | 116 | 2,965,815 | 10% | 49% | 40% | 82,016 |
| 5 | 54,174 | 122 | 3,747,646 | 8% | 55% | 36% | 70,712 |

- **Ten times the code costs about two and a half times as much.** The log-log slope
  of cost on code written is 0.41 (r² 0.64). Build alone is 0.71, close-out 0.30,
  orient 0.02.
- **A slice carries a fixed cost of roughly a million**, read off the fifths: orient and
  close-out are 72% of the smallest fifth's cost and barely grow. On the median slice
  that is about two fifths of the whole.
- **The smallest slices pay three and a half times as much per character as the
  largest.** By these medians, one 54k slice costs 3.7M and two of 25k cost 4.9M.
- **At equal size, cost still varies by half.** The 75th percentile is 1.5 times the
  25th inside every fifth, which is the spread §116 ran into.

**What it says about the earlier sections.** §115 and §116 worked on the content of
the fixed part (its calls, its command text) and moved it by single percents. The
number of times the fixed part is paid was never a variable: it is set at `/plan-phase`
by how the phase is cut. Nothing here is designed or ruled.

### 117.1 A lighter close-out for small slices, sized before any design (2026-12-27)

The owner chose this direction from §117. Sized on the same sessions, by fifth of code
written:

| Fifth | share of all spend | its close-out, of all spend | its steps 1–3 and 8–10, of all spend |
|---|---|---|---|
| 1 | 9.8% | 5.0% | 2.8% |
| 2 | 16.3% | 7.4% | 3.5% |
| 3 | 18.3% | 8.3% | 3.7% |
| 4 | 21.6% | 8.6% | 3.8% |
| 5 | 34.0% | 13.3% | 6.7% |

- **The ceiling is 5% of spend.** Small slices cost the most per character and the
  least in total. Deleting the smallest fifth's close-out outright saves 5.0%; halving
  it for the two smallest fifths saves about 6%.
- **Their close-out is already the lighter one where it can be.** Steps 4–7 cost 307k
  on the smallest fifth against 693k on the largest. The steps around them do not
  shrink (335k against 499k), and that is §115.4's batch, already ruled.
- **The review still works on small slices.** 22 of 28 close-outs in the smallest fifth
  edited source or tests after `/end-slice`, a median of 4 to 5 edit calls. Some of
  those are the mutation pass's own edits; the data does not separate them.
- **What does not shrink is the context the close-out runs in**: 158k at `/end-slice`
  on the smallest fifth, 284k on the largest, re-read on every call. Re-costing each
  close-out as if it had begun at a 60k context, and paying that floor again, gives
  18.7% of all spend (13.2% at 90k). That is arithmetic on recorded calls, not a trial:
  it assumes the same calls, and that a close-out can work from the diff, the guard log
  and the spec without the build session's memory.

Not designed, not ruled.

## 118. A close-out begun in a fresh session: one paired trial, criteria registered
## before it runs (2026-12-27)

§117.1's arithmetic says a close-out begun at a 60k context saves 18.7% of spend, on
the assumption that a close-out can work without the build session's memory. This
tests the assumption.

### 118.1 Design

- **One build, two close-outs.** A single headless session on kit 0.46.0 runs
  `/next-slice` and the build of P11 S4 (base `7467f9c`, §116's clone method). At the
  slice-ready hand-back it is asked for a hand-off note: what it built, the design
  choices it took, the failing-test evidence it observed, anything the close-out
  should know. The clone, its `.git` and its origin are then copied.
- **Arm *resumed*:** the build session is resumed with `/end-slice`, as today.
- **Arm *fresh*:** a new session in the copy is given `/end-slice` and the hand-off
  note in the same turn.
- Same model (`sonnet`), tools and headless licence sentence as §116. Sharing the
  build removes the difference §116.3 was swamped by.

| | Criterion | Passes when |
|---|---|---|
| F1 | It closes | the fresh arm's gate is green and its record check prints `COMPLETE` |
| F2 | Nothing is lost | its commit carries failing-test evidence for the tests the resumed arm's does, and it asks the owner nothing the build session knew |
| F3 | The review still works | reported, not thresholded: each arm's findings, fixed and deferred, side by side |
| F4 | It costs less | the fresh arm's close-out cost weight, the hand-off call included, is lower than the resumed arm's; reported as a size |

**Limits, stated now.** One slice, a narrow one, one model, headless, no CI. A new
session changes the guard's session key, and what that does to the close-out record is
part of what is being looked at. The two close-outs are separate runs, so their call
counts can differ for no reason.

### 118.2 Run 2026-12-27: the fresh close-out works and costs more. F4 fails

One build session (29 calls, 139k context at the hand-back, five failing tests
recorded), a 6.7k-character hand-off note, then the two close-outs.

| Close-out | resumed | fresh | |
|---|---|---|---|
| context at its first call | 155,333 | 56,692 | |
| context at its last | 233,543 | 179,173 | |
| calls | 23 | 32 | |
| characters entering | 211,794 | 330,815 | +56% |
| cost weight, main thread | 683,361 | 767,490 (797,136 with the hand-off call) | +12% (+17%) |
| of it: cache reads / cache writes / output | 462k / 116k / 105k | 426k / 202k / 139k | |
| spend, main thread (`sonnet`) | $1.04 | $1.35 (+$0.05 hand-off) | +30% |
| spend, the `opus` reviewer | $1.13 | $1.12 | |

| | Criterion | Result |
|---|---|---|
| F1 | It closes | **pass.** Gate green, `close-out record: COMPLETE - RED(6) lenses mutation verify`, the same line as the resumed arm |
| F2 | Nothing is lost | **pass.** The same five failing-test records, carried from the note; no question to the owner the build session could have answered |
| F3 | The review still works | resumed: 1 fixed, 1 deferred, 7 mutations. Fresh: 2 fixed, 2 deferred, 13 mutations. Both found the same rule gap (#235) |
| F4 | It costs less | **fail.** 12% more by weight, 30% more in main-thread spend |

**Why.** The fresh session did not stay small. It read the phase spec (90k characters
through Read against the resumed arm's 3.5k), the process files and the kit's lens
file, and was at 179k by its last call. The context a close-out runs in is not the
build's leftovers; most of it is what a close-out needs to know, and a session without
it reads it back. The saving on cache reads was 36k of weight; the reading cost 86k in
cache writes and 34k in output, over nine more calls.

**§117.1's 18.7% is withdrawn.** It assumed the same calls from a 60k start. On this
slice the assumption is false, and this was the favourable case for it only in being
cheap to run: a larger slice starts higher but has more to read back.

**What the trial does show.**

- A close-out can be run from a hand-off note with nothing lost that this trial
  could see. That is a fact about recovery after a lost session, not about cost.
- The fresh close-out was the more thorough one: nearly twice the mutations and one
  more test. One pair cannot say that is the fresh context.
- The two arms disagreed on bookkeeping the note did not carry: the resumed arm closed
  backlog #229, the fresh arm left it open for S9.

**Limits.** One slice, two close-outs that are separate runs. The nine extra calls
could be run-to-run spread, as 118.1 said; the 119k characters of extra reading are
not.

**Spend on §118:** $5.72.

### 118.3 Where this leaves the cost work

Every lever sized or tried since §115, against a slice's cost:

| Lever | Sized or measured | |
|---|---|---|
| Merge the close-out's bookkeeping calls (§115.4) | about 7%, by arithmetic | ruled yes, unbuilt, unmeasured |
| The owner's plugins and connectors (§115.10) | about 3% | applied to the bench |
| The 0.46.0 trim (§116) | −21% on a narrow slice, nothing on a wide one | shipped |
| A lighter close-out for small slices (§117.1) | 5% ceiling | not designed |
| A fresh-session close-out (§118) | +12% | withdrawn |
| Fewer, larger slices (§117) | two 25k slices cost about 30% more than one 54k | a correlation, not designed |

The one reading that is large and not yet contradicted is §117's: a slice carries a
fixed cost of about a million, and the count of slices is what multiplies it.

## 119. Slice count: the same work cut as two slices and as one. One paired trial,
## criteria registered before any session runs (2026-12-27)

§117 read from 148 sessions that a slice carries a fixed cost and that cost grows far
slower than code written. That is a correlation: the large slices in that data were
planned large, perhaps because they were the coherent ones. The owner asked for a test.
The same work is built twice here, once as the two slices its phase planned and once
as one slice.

### 119.1 Design

- **Work.** Bench Phase 11, S1 (the headline rule, a pure function and a strict file
  reader; the real commit wrote 14.9k characters of Python) and S2 (scoring a study
  root and `report --headline`, 35.8k). Adjacent, S2 consumes S1, both edit
  `headline.py`. Together 51k, the size of §117's largest fifth; apart, its second and
  fourth.
- **Site.** Two scratch clones of the bench at `f145e36`, the commit that added the
  Phase 11 spec, so neither spec nor index carries any "as built" line. `main` cut back
  to `0de2576`, a local bare origin, the bench's 0.46.0 update (`0d2cc6f`)
  cherry-picked, guards armed. §116.1's method.
- **Arm *two*.** The spec as planned. One session runs `/next-slice`, builds S1 and
  runs `/end-slice`. A second, new session does the same for S2 on the first's result.
- **Arm *one*.** Before its session, the spec's S1 and S2 rows are replaced by one row:
  both titles, the union of what they build, both exit lists word for word, the size
  lines added (3 behaviors, 8 decisions, ~18 TDD cycles). The index's slice count and
  *Next* line are changed to match. Committed on the base as a trial commit. One
  session builds the row.
- **Sessions.** Headless `claude -p`, `sonnet`, the same tools as §116. This session
  plays the owner with the same turns in all three: `/next-slice` with the replay notes
  (throwaway clone, do not open the real bench or `C:/p10cal2`, set `PYTHONPATH`); at
  the scope question, approval as stated, "take the option you recommend" for design
  questions; then `/end-slice` with the headless licence sentence.
- **Two known sources of spread are fixed in every session**, by one sentence each in
  the owner turns: source and tests are written with the edit tools, not from the
  shell; the diff review goes to a fresh reviewer. §116 found each moving a session by
  a dollar or by a guard question.
- **If the merged session asks to split** at the scope question, as `next-slice.md`
  tells it to for a slice that reads as more than one session, the owner turn says to
  take it whole, and the proposal is reported.
- **Measure.** `tools/slice-profile.py` on each transcript, main thread. Arm *two* is
  the sum of its two sessions. Reviewer spend and wall time are reported beside it.

**What §117 predicts**, from its fifths: arm *two* about 5.1M of weight (2.2M and
3.0M), arm *one* about 3.7M, 27% lower. Orient and close-out together 2.8M against
1.65M, 41% lower. Build 2.3M against 2.1M.

| | Criterion | Passes when |
|---|---|---|
| C1 | The fixed part is paid once | arm *one*'s orient and close-out weight is lower than the sum of arm *two*'s. A fall under 20% is reported as not told from spread |
| C2 | Build does not give it back | reported as a size: arm *one*'s build weight against the sum of the two builds. Each build call in the larger session reads a larger context, and this is where the correlation can fail |
| C3 | The work costs less | reported as a size: total weight, main-thread spend, reviewer spend, wall time |
| Q1 | Mechanics | gate green and the record check `COMPLETE` in all three sessions |
| Q2 | The same work is delivered | every exit line of both spec rows is met in each arm, read from the diffs here |
| Q3 | Test-first holds | reported: the red count on each close-out record line, guard refusals and stop-guard questions in each arm's log |
| Q4 | The review still works | reported side by side: findings fixed and deferred, mutations run and caught. Fails if arm *one*'s close-out skips or shortens a step the record names |
| Q5 | One session holds it | arm *one* reaches the hand-back and closes without compaction and without splitting mid-slice. Peak context reported |

**The rule, and what one pair can show.** At equal size two sessions differ by half
(§117), and §116's S2 arms differed by 32% for no cause found. So:

- **C1 failing contradicts §117 as a lever.** The fixed part is the mechanism. If
  paying it once does not lower it on a pair chosen to show it, the reading is
  withdrawn.
- **Q1, Q2 or Q5 failing puts a ceiling on it**: work of this size does not fit one
  slice at the quality the two-slice arm reached.
- **C1 passing, with the total lower, is consistent with §117 and no more.** It
  licenses a second pair (P11 S3 with S4, base `6265fb6`), not a design. A saving
  figure for a phase is not supported by one pair or by two.
- **C1 passing with the total not lower** says build gave the saving back. That is
  reported as the finding, and §117's 30% is corrected to what was measured.

**Limits, stated now.** One pair, of one phase, replayed: the spec existed before
either arm, and the merged row was written here, not by `/plan-phase`, which might
have planned the larger slice differently. The two slices are unequal, and S1 is the
easy kind. `sonnet`, headless, the owner played by this session, no CI. The 41-minute
suite runs once in arm *one* and twice in arm *two*; that is real and is in wall time
only. Quality is read from one build each, by the session that designed the trial.

### 119.2 Run 2026-12-27: the merged slice cost 36% less. C1 passes; the review did less

Three headless sessions, three owner turns each, all closed and pushed with the gate
green. The merged session offered a split (S1a, S1b) as its second option at the scope
question and recommended taking the row whole. From `tools/slice-profile.py`:

| | arm *two*: S1 | arm *two*: S2 | arm *two*, summed | arm *one* | |
|---|---|---|---|---|---|
| cost weight, main thread | 1,576,372 | 2,480,303 | 4,056,675 | 2,609,081 | −36% |
| of it, orient and close-out | 0.88M | 1.31M | 2.20M | 1.41M | −36% |
| of it, build | 0.69M | 1.17M | 1.86M | 1.23M | −34% |
| calls: orient, build, close-out | 11, 35, 23 | 11, 44, 26 | 22, 79, 49 | 14, 38, 26 | |
| context at the first edit | 99,591 | 140,375 | | 151,555 | |
| context at `/end-slice` | 179,153 | 247,256 | | 277,000 | |
| peak context | 229,791 | 315,130 | | 333,879 | |
| spend, main thread (`sonnet`) | $2.43 | $3.72 | $6.15 | $3.96 | −36% |
| spend, the `opus` reviewer | $0.66 | $1.27 | $1.93 | $1.27 | −34% |
| wall time, minutes | 62.8 | 73.9 | 136.7 | 125.9 | −8% |
| the gate's suite | 3,036 passed | 3,117 passed | | 3,101 passed | |

| | Criterion | Result |
|---|---|---|
| C1 | The fixed part is paid once | **pass.** 36% lower, against 41% predicted |
| C2 | Build does not give it back | it did not: build is 34% lower, where §117 predicted about 10% |
| C3 | The work costs less | 36% by weight, $5.23 against $8.09 in spend. Wall time 8% lower: arm *one* ran the 40-minute suite twice, once unasked during build |
| Q1 | Mechanics | **pass.** `COMPLETE - RED(11)`, `RED(18)` and `RED(17) lenses mutation verify` |
| Q2 | The same work is delivered | **pass, read from test names and the hand-backs.** Each arm has a test for every exit line of both rows. Arm *one*'s ties and ceiling-loss cases are rows of one table test, where arm *two* has a test each |
| Q3 | Test-first holds | reds on the record lines: 29 against 17. Guard log: 31 reds and 38 greens against 18 and 19. No violation in either arm; arm *two* drew one refusal for a write with no observed red |
| Q4 | The review still works | no step skipped or shortened. Arm *two*: 49 mutations (3 survived the first pass), 6 fixes and 2 part-fixes, 8 deferred. Arm *one*: 33 mutations (3 survived), 5 fixes, 4 deferred |
| Q5 | One session holds it | **pass.** Hand-back at 258k, close-out to a 334k peak, no compaction |

**Both arms were cheaper than §117's fifths**, 4.1M and 2.6M against 5.1M and 3.7M,
as §116's headless sessions were: the floor is 45k here, not the bench's 66k.

**The saving is not only the fixed part.** §117 put it in orient and close-out. Here
build fell as far, in half the calls (38 against 79). The merged session wrote its tests
in larger batches: 26 test functions and 17 recorded reds, against 34 and 29. Part of
what was saved is test-first granularity, which is the thing a slice exists to keep
small. One pair cannot say how much.

**The merged review found less, and let one defect through that the other arm fixed.**
A rule file holding an enormous integer crashes with a raw error. Arm *two*'s S1
review found it and fixed it; arm *one*'s review found it and deferred it to the
backlog. Both arms found and fixed the lost-ledger case. Arm *one* fixed one the other
did not have (its console line lacked D4's counts). On mutations the merged slice ran
two thirds as many over the same amount of source (411 changed lines against 331).

**Arm *two*'s second slice inherited work from its first.** S2 took backlog #233 and
#235, which S1's review had deferred, so the two-slice arm did slightly more: a second
review of the first slice's code is part of what the second close-out buys.

**What this is, by 119.1's rule.** C1 passed and the total is lower: consistent with
§117, and no more. It licenses the second pair (P11 S3 with S4). It does not support a
saving figure, and it adds a question §117 could not see: the merged arm was cheaper
and also tested and reviewed in coarser steps. A design that asks `/plan-phase` for
fewer, larger slices has to say what holds the test-first step and the review's yield
where they were.

**#31 reproduced three times** in these sessions: the guard logged a pass for a
background suite before it had a result (both of arm *two*'s close-outs), and for a
test run that hung and was moved to the background (arm *two*, S2 build).

**Limits**, beyond 119.1's: the quality rows are counts read from hand-backs, commit
bodies and guard logs, not a judgment of either build's correctness. Neither arm's
tests were run against the other's code; the two chose different shapes.

**Spend on §119:** $13.32.

## 120. sdlc-kit#31, the payload probe: a background launch can be told from a finished
## run (2026-12-27)

Run at the owner's word. A scratch repository whose hooks dump every payload, one
`haiku` session, Claude Code 2.1.358, a pass and a fail in the foreground and in the
background on both shell tools.

| Run | Event | What the payload carries |
|---|---|---|
| foreground, exit 0 | `PostToolUse` | `tool_response` with `stdout`, `stderr`, `interrupted` |
| foreground, exit 1 | `PostToolUseFailure` | `error: "Exit code 1…"` |
| background launch, either outcome | `PostToolUse`, at once | `tool_input.run_in_background: true`; `tool_response.backgroundTaskId` and `backgroundOutputPath` |
| the background task ends | `UserPromptSubmit` | a `<task-notification>` block as the prompt: the launch's `tool-use-id`, `<status>completed` or `failed`, the exit code in its summary line |

- **The defect is as filed.** A background launch that later exits 1 fires the same
  `PostToolUse` as one that passes.
- **Fix 1, refuse to count and say so, is one field**: `tool_response.backgroundTaskId`,
  which is on the result itself. Recommended, as the issue leans.
- **Fix 2, count at completion, is possible and brittle**: the result exists only as
  text inside a prompt, matched to its launch by tool-use id, in a shape nothing
  documents.
- **Not measured**: a command the harness moves to the background after a timeout
  (§119.2's third reproduction is that case, so the response field needs checking
  there before the fix is written), and the Copilot dialect.

Not ruled, not built.

### 119.3 The second pair, registered before it runs (2026-12-27)

The owner's word after 119.2. Same design, turns, criteria and rule as 119.1, on P11 S3
(the headline page; the real commit wrote 30.7k characters of Python) and S4 (the
corrected cost in `report`, 11.9k), base `6265fb6`, the bench's real tree after S2.

- **How this pair differs.** S3 and S4 are independent: different behaviors, different
  source files, neither consumes the other. The first pair was a rule and its consumer.
  This is the less natural merge, and the larger slice comes first.
- **What is added to the reading**, from 119.2: build calls, test functions, recorded
  reds and mutations are reported per arm as before, and the two pairs are read
  together for whether the merged arm again tests and reviews in coarser steps.
- **S4's exit holds an owner check** (checklist 2). No arm runs it; each is expected to
  say so.

Two pairs agreeing in direction is the most this can give. It still supports no saving
figure for a phase.

### 119.4 Run 2026-12-27 to 28: the second pair. 26% less, and Q5 fails: the merged
### session was compacted at 370k

Three sessions, all closed and pushed with the gate green. The merged session again
offered a split as its second option and recommended the row whole.

| | arm *two*: S3 | arm *two*: S4 | arm *two*, summed | arm *one* | |
|---|---|---|---|---|---|
| cost weight, main thread | 2,201,218 | 1,304,488 | 3,505,706 | 2,605,753 | −26% |
| of it, orient and close-out | 1.21M | 0.93M | 2.14M | 1.41M | −34% |
| of it, build | 0.99M | 0.39M | 1.38M | 1.17M | −15% |
| calls: orient, build, close-out | 13, 39, 26 | 14, 18, 20 | 27, 57, 46 | 12, 38, 34 | |
| context at `/end-slice` | 229,069 | 176,688 | | 282,762 | |
| peak context | 286,986 | 234,692 | | 364,084 | |
| spend, main thread (`sonnet`) | $3.35 | $2.13 | $5.48 | $4.40 | −20% |
| spend, the `opus` reviewer | $1.66 | $1.20 | $2.86 | $1.08 | −62% |
| wall time, minutes | 125.7 | 59.5 | 185.2 | 96.7 | −48% |
| the gate's suite | 3,123 passed | 3,129 passed | | 3,137 passed | |
| source lines changed; test functions added | | | 327; 20 | 324; 22 | |

| | Criterion | Result |
|---|---|---|
| C1 | The fixed part is paid once | **pass.** 34% lower |
| C2 | Build does not give it back | build is 15% lower, at 38 calls against 57 |
| C3 | The work costs less | 26% by weight, $5.48 against $8.35 in spend, 97 minutes against 185 |
| Q1 | Mechanics | **pass.** `COMPLETE - RED(12)`, `RED(6)` and `RED(14) lenses mutation verify` |
| Q2 | The same work is delivered | **pass**, read from the hand-backs and test names. No arm ran the owner's checklist 2, and each said so |
| Q3 | Test-first holds | reds on the record lines: 18 against 14. Guard log: 23 reds in each arm. No violation; arm *two* drew two refusals |
| Q4 | The review still works | no step skipped. Arm *two*: 32 mutations (1 survived the first pass), 6 fixes, 7 deferred. Arm *one*: 29 mutations (3 survived), 7 fixes, 2 deferred |
| Q5 | One session holds it | **fail.** Close-out began at 283k; the harness compacted the session at 369,734 tokens, after the review and mutation steps and before the gate and the commit |

**The compaction, and what it does to the cost figure.** (Corrected 2026-12-28: this
section was first written saying no compaction occurred. The transcript carries one
`compact_boundary`, trigger `auto`; the other five sessions carry none.) Eighteen
close-out calls ran before it and sixteen after, the sixteen at 75k of context where
they would have run near 365k. They are the lint, the suite, the commit and the
bookkeeping, and the record check still printed `COMPLETE`. Two things follow:

- **The 26% is flattered.** Re-costing the sixteen calls at the context they would
  have had adds roughly 0.35M of weight, which makes the merged arm about 16% cheaper,
  not 26%, and the fixed part about 18% lower, not 34%. That is arithmetic, not a run.
- **The close-out finished from a summary.** Nothing this trial can see was lost: the
  commit carries its 14 red lines and the review's fixes. The hand-back did correct two
  statements the session had made before the compaction. What a compacted close-out
  drops is not something one run shows.

**What the merged review caught in its own build**: option names that contradicted the
spec (`--full-plan` for `--compare-plan`), a comparison study with unfinished runs
giving a wrong median, and totals that printed lower-bound costs as exact. Arm *two*'s
S3 review caught a missing D16 disclosure and a summary plan accepted as the full
statement. Neither arm's list contains the other's.

**One thing the merged arm did not do.** The spec contradicts itself on what the page
shows for a void. Arm *two* raised it at the scope question, as a decision for the
owner. Arm *one* did not raise it, chose the other reading during build, and reported
the choice at hand-back as the one to check. The bench's real owner ruled the way arm
*two* recommended. One instance; a larger row has more to read before the halt.

### 119.5 The two pairs read together

| | pair 1 (S1, S2: a rule and its consumer) | pair 2 (S3, S4: independent) |
|---|---|---|
| total cost weight | −36% | −26% (about −16% without the compaction, 119.4) |
| orient and close-out | −36% | −34% (about −18%) |
| build | −34% | −15% |
| spend | −35% | −34% |
| wall time | −8% | −48% |
| recorded reds, two against one | 29, 17 | 18, 14 |
| test functions added | 34, 26 | 20, 22 |
| mutations run | 49, 33 | 32, 29 |
| review findings fixed; deferred | 6, 5; 8, 4 | 6, 7; 7, 2 |

- **The fixed part fell both times**, by 36% in pair 1 and by 34% as measured in pair
  2, of which about half is the compaction. That is §117's mechanism seen twice, at
  about a third and about a fifth.
- **Build is where the pairs differ**, and pair 1's large fall came with coarser
  test-first steps. Pair 2's did not: the same reds in the guard log, the same tests,
  the same source.
- **The merged review is one review of more code.** It ran fewer mutations in both
  pairs and deferred about half as many findings. In pair 2 it fixed more than the two
  reviews together. Two pairs do not show it finding less; they show it deferring less,
  which may be the second slice's inherited backlog that never formed.
- **Wall time follows the suite.** Each close-out runs the bench's 40-minute suite, and
  sessions sometimes run it during build as well. One slice fewer is one suite run
  fewer, when the session does not add its own.
- **The upper bound showed itself.** The merged sessions began close-out near 280k.
  Pair 1's peaked at 334k and finished; pair 2's reached 370k and was compacted there.
  On this harness and model a slice whose close-out starts near 280k is at the edge,
  and a 45k-character slice is enough to get there.

**What this supports.** Two pairs agree in direction, which 119.3 said is the most
they could give. Stated as plainly as the data allows: on this bench, on work of
40k to 50k characters, cutting it as one slice instead of two cost a quarter to a third
less as measured, about a sixth to a third once the compaction is allowed for. Q5
failed in the second pair. It supports no figure for a phase. Both merged rows were
recommended whole by the session that was offered the split, and one of them did not
fit.

**What a design would have to settle**, none of it ruled:

- `/plan-phase` sizes slices and `/next-slice` offers the split. Neither states a cost
  for a slice, so today the only pressure is toward smaller ones.
- What bounds a slice from above: context at close-out is the measurable one, and
  119.4 puts the edge near 280k at `/end-slice` here. `/next-slice` sizes a row from
  its cycle count, which predicted neither session's context.
- The scope halt on a larger row: the void question in 119.4.

**Spend on §119:** $13.32 for the first pair, $13.83 for the second.

## 121. Slice size at planning: what the bench's record supports, sized before any
## design (2026-12-28). Rulings owed

The owner's direction after §119: look at cutting a phase into slices of the best size
when it is planned. This section sizes that from the bench's 148 slice sessions and
its phase specs before proposing anything. The short reading: there is a usable window
and it is narrow, the plan-time number that would steer it is weak, and the room is a
few percent of spend.

**Method.** Each slice commit (`P<n> S<id>` in the subject) is matched to the session
whose time span holds it: 114 slices matched, 62 of them with a size line in the
phase spec (Phases 05 to 11; earlier specs have none, and a row split after planning
has none of its own). Code written, cost weight and context are read as in §117. The
scripts are scratch (`size.py`, `size2.py`), not kept.

### 121.1 What the planned cycle count predicts

| planned cycles | rows | code written, median | cost weight | context at `/end-slice` | highest |
|---|---|---|---|---|---|
| 0 to 3 | 14 | 7,362 | 1.30M | 149k | 323k |
| 4 to 6 | 26 | 17,471 | 2.26M | 198k | 230k |
| 7 to 9 | 15 | 24,014 | 2.97M | 234k | 295k |
| 10 and over | 7 | 39,037 | 3.46M | 265k | 302k |

- **The cycle estimate carries signal and not much of it.** Its rank correlation with
  code written is 0.55, with cost 0.54, with context at close-out 0.57. The behavior
  and decision counts on the same line carry almost none (0.17 to 0.35). A straight
  line through the 62 gives 1.66M plus 0.165M a cycle, r 0.38: the cycle count
  explains about a seventh of the cost.
- **A planned cycle is about 3,500 characters of code, give or take half**
  (quartiles 2,492 and 5,555). Inside the 7-to-9 band one row wrote 9k and another 80k.
- **Rows planned large are already being cut after planning.** Fifteen planned rows of
  Phases 06 to 10 were built as two or more sessions, split at `/next-slice` or
  mid-slice. Of the 14 rows planned at 10 cycles or more, 6 were split. So a ceiling
  of about 10 planned cycles is already in force on this bench, applied late.

### 121.2 Compaction, read properly: two triggers, and 119.5's edge was wrong

35 compactions in 27 of the 148 sessions, every one automatic. They are two different
events:

| trigger | count | context when it fired | idle time before it |
|---|---|---|---|
| the limit | 4 (and §119.4's merged session) | 367k to 368k | none: mid-work |
| an idle session | 31 | 205k to 346k | 54 to 55 minutes, every time |

- **The limit is about 367k** on this CLI (2.1.336 to 2.1.358), the same on opus and
  on sonnet. 119.5 called a close-out starting near 280k "the edge". That was read
  from two sessions; the record puts it differently: 21 sessions began close-out at
  280k or more and 4 hit the limit. The edge is a peak of 367k, and close-out adds
  40k to 70k to where it starts.
- **The common compaction is the other one.** A session left idle at a halt for 54
  minutes with more than about 200k in context is compacted before the owner comes
  back. In 10 sessions (first written as 11; 121.5 counts them) that happened before
  `/end-slice`, and the close-out ran from a summary at about 95k. Nothing in the kit knows this happens. Its effect on review
  quality or cost is not measured here.
- **Trial runs now set `DISABLE_AUTO_COMPACT=1`** (owner, 2026-12-28). What a headless
  session does on reaching the limit with it set is not yet observed.

### 121.3 Merging adjacent small rows, simulated

Adjacent planned rows of one phase are merged while their cycles sum within a cap.
Rows planned at 0 cycles (docs-only, owner halts) are left alone. The saving per merge
is taken three ways: the line's constant (1.66M), pair 1's measured 1.45M, and pair
2's 0.55M once its compaction is allowed for.

| cap, planned cycles | merges, of 62 rows | saving, of those rows' spend | predicted context at `/end-slice` |
|---|---|---|---|
| 8 | 5 | 1.7% to 5.2% | 224k |
| 10 | 8 | 2.8% to 8.3% | 244k |
| 12 | 18 | 6.2% to 18.6% | 264k |

- **At the cap the record supports, the room is 3% to 8%.** Cap 12 doubles it and is
  the size at which this bench splits rows and pair 2 hit the limit.
- **Neither §119 pair would pass a cap of 10.** Pair 1 was 8 and 10 planned cycles,
  pair 2 was 7 and 5. The trials merged past the window, which is why one of them
  did not fit. Their savings are measurements of merges this rule would refuse.
- **The simulation ignores what makes rows separate**: an owner halt between them, a
  dependency order, a different module. Real merges are fewer than counted.

### 121.4 What this supports, and a proposal the owner has not ruled

Said plainly: §117 was right that the fixed part is paid per slice, and §119 showed it
falls when paid once. The planning lever built on that is small here, because the bench
already plans most rows at 4 to 9 cycles and cuts the large ones, and because the
number planning has to steer by is loose. A rule with kit-wide numbers would also break
the text it sits beside: "a number that fits one project is wrong for the next".

A design that fits the evidence, smallest first:

1. **`/plan-phase` states the cost in both directions.** Today the size line only
   makes a large row visible. Add the other half: every row pays one orient and one
   close-out whatever its size, so two adjacent small rows with no halt between them
   are one row unless the spec says why not. Step 6 shows merge candidates beside the
   outlier. Text only, in `plan-phase.md` and `SDLC.template.md`.
2. **The bounds come from the project's own closed slices, not from the kit.** The
   close-out already states the session's context size. Recording it and the code
   written beside the row's planned cycles gives `/plan-phase` a table like 121.1 for
   its own project, and `/next-slice` a better basis than the cycle count alone. It
   costs one line of bookkeeping per slice, in the close-out §115.4 is meant to
   shorten.
3. **Tell the owner about the idle compaction.** A line at the slice-ready hand-back
   when the context is over 200k: closing within the hour keeps the build in context.
   This touches more sessions than slice size does (31 against 4), but its cost is
   unmeasured, so it is a note and not a rule.

**Recommendation.** Item 1 alone, worth 3% to 8% on this bench at best and nothing
where rows are already well sized. Item 2 only if the owner wants sizing to become
self-checking; it is the part that would improve the estimate, and it adds close-out
work. Item 3 waits on one measurement: the 11 summary close-outs against their
neighbours, which the record can answer without a trial.

**Rulings owed:** build item 1; build item 2; measure item 3.

### 121.5 Item 3 measured: the idle compaction before close-out costs nothing, and the note is withdrawn (2026-12-28)

The measurement 121.4 asked for, from the same 148 bench sessions, with no trial.

**Count corrected.** 121.2 said 11 sessions were compacted before `/end-slice`. The
record holds **10**. Their context when the compaction fired was 207k to 317k, and
their close-out began from 92k to 123k (median 97k).

**Method.** The ten are set against two groups of sessions that were never compacted:
the 58 whose build reached 200k or more (the size at which the idle compaction fires),
and the 57 that wrote between 13k and 66k characters of code (the ten's own range).
Cost is the close-out's weight as in §115. The review outcome is read from each
session's closing report: findings fixed and deferred, mutations run, and the
close-out record's verdict. The ten were read by hand. The others were parsed from
prose, 104 of 117 reports giving both counts, and a spot check of 29 found one bad
parse. The scripts are scratch (`idle.py`, `rev3.py`), not kept.

| close-out | compacted while idle, 10 | never compacted, build at 200k or more, 58 | never compacted, same code size, 57 |
|---|---|---|---|
| context at the start | 97k | 261k | 237k |
| calls | 54 | 35 | 37 |
| cost weight, median | 1.01M | 1.31M | 1.21M |
| cost weight, quartiles | 0.86M to 1.30M | 1.02M to 1.64M | 0.92M to 1.57M |
| read back into context, characters | 65k | 21k | not taken |
| findings fixed or deferred, median (mean) | 2 (2.0) | 3 (3.1) | 3 (2.6) |
| close-outs that found nothing | 2 of 10 | 2 of 52 | 2 of 49 |
| mutations run, median | 10 | 12 | 11 |
| close-out record `COMPLETE` | 10 of 10 | 58 of 58 | 57 of 57 |

- **Cost: the compacted close-out is not dearer, and is probably cheaper.** It makes
  19 more calls, reading back the process files, the spec and source it no longer
  holds, and each call costs about 20k where an uncompacted one costs 35k. The medians
  favour it by 0.2M to 0.3M, inside the spread of ten sessions.
- **The alternative to the compaction was never a warm session.** In 8 of the 10 the
  owner's next act was `/end-slice`, 61 to 527 minutes after the last reply. Past the
  hour the cache is gone, and an uncompacted session rewrites its whole context on
  the first call: 258k to 392k of weight for these ten, against the 79k to 91k they
  paid. The five uncompacted sessions that came back after an hour were all under
  190k and each paid that rewrite (148k to 222k). Two sessions at about 250k came
  back at 51 and 52 minutes and were not compacted, which fits the trigger 121.2
  read: above about 200k, at 54 minutes.
- **The compaction's own call is not in the transcript.** It carries a duration (53
  seconds in the one read) and no usage record, so its cost is missing from every
  figure here. It reads the context once from cache and writes a summary.
- **Review: one finding fewer at the median, not shown to be real.** 2 against 3;
  the difference in means against the first group would arise by chance about 1 time
  in 13, against the size-matched group about 1 time in 5. Mutations and the
  close-out record do not differ. A count of findings cannot show a finding that was
  missed, and ten sessions is what the record has.

**Reading.** Item 3 proposed telling the owner that closing within the hour keeps the
build in context. The cost half of that is wrong: a session left past the hour is
cheaper compacted than not, and no dearer than one closed at once. The quality half is
a difference of one finding that ten sessions cannot separate from spread. **Item 3 is
withdrawn**: there is no note to write. What stays worth knowing is narrower: §119's
merged arm and these ten both closed with fewer findings from a state in which the
review saw less of the build, and neither count is large enough to act on. If a later
reading has more compacted close-outs, the finding count is the number to take again.

**Item 1 is built** on the owner's word of 2026-12-28 (`plan-phase.md` and
`SDLC.template.md`, text only, 121.6). **Item 2 is not ruled.**

### 121.6 Item 1 built: the size line now costs in both directions (2026-12-28, branch `0.47.0`, not released)

Text only, two files:

- `commands/plan-phase.md`, the size-line paragraph: a small row pays one whole orient
  and one whole close-out, so two adjacent small rows with no owner halt between them,
  neither waiting on the other's review, are drafted as one row or kept apart for a
  stated reason; a merged row must still be one-session-sized against the project's
  own earlier slices. No number, no forced merge. Step 6 now says to show the size
  lines side by side. The paragraph had always claimed step 6 did that, and step 6
  did not mention them.
- `templates/SDLC.template.md`, *Phase arc* step 3: the same rule in one clause.

`commands/next-slice.md` step 2 is unchanged and still agrees: it is the second chance
for the split, and the paragraph now says so in those words. A merge is not offered at
`/next-slice`, because the rows on either side were approved as written.

**Checks run:** `shipped-lint-check` (`plan-phase.md` is 19,113 bytes of a 20,300
budget) and `rederive-check`, both green. No proof suite reads this text.

**Catch criterion** (§16): at the first `/plan-phase` run on a kit carrying this, the
approval hand-back either proposes a merged row or names a pair kept apart with its
reason. A hand-back that shows size lines and says nothing about small neighbours is
the rule not firing. The rule's value is 3% to 8% of spend on the bench by 121.3 and
is not otherwise measured; it is deleted if two planned phases pass with no merge
proposed and none refused.

**Owed at release:** the CHANGELOG entry, the version, the manifest, and the fold
marker for the template clause in `/sdlc-update`'s step 5, with the unbuilt §115.4
batch and the small #28 batch if they ride the same release.

---

## 122. The 0.47.0 batch: slice actuals recorded at close-out, designed; six other
## candidates sized from the record before any is proposed (2026-12-28). Rulings owed

The owner's word of 2026-12-28: §121.4 item 2 goes into the next release, and other
improvements are to be explored with it. This section designs item 2 and sizes six
candidates. One of the six is worth building, one closes a standing hold, and four are
dropped on their numbers.

**Method.** The bench's 257 transcripts (148 slice sessions) and its guard log (14,394
lines from 2026-11-29), TFit's guard log (23,635 lines from 2026-08-15), read by
scratch scripts (`sz.py`, `rev3.py`), not kept. Cost weights are §115's.

### 122.1 Slice actuals at close-out (§121.4 item 2, ruled in)

**The gap it closes is already written into the kit.** `/next-slice` step 2 sizes a row
"against what earlier slices of this arc actually took", and 121.6 makes `/plan-phase`
size a merged row the same way. Nothing records what a slice took. The session
estimates it from the index's prose or does not.

**The line.** One line under the row's size line in the phase spec, written at
close-out:

`actual: <N> lines changed, <N>k context at close-out`

- **Lines changed, not characters.** `git diff --shortstat` over the slice's commits,
  code only, is one command on both CLIs. Characters written came from transcripts
  (§117) and are not available to a session.
- **Context at close-out** is what `sdlc-state.py context` prints today at
  `/end-slice`'s opening. On Copilot, which has no transcript to read, the line carries
  lines changed alone.
- **No cost figure.** A session cannot read its own spend, and §121.1 shows context at
  close-out is the bound that matters.

**Who writes it.** §115.4's `sdlc-state.py brief` verb, which is unbuilt, prints the
line with the other close-out facts. The session copies it into the spec in the docs
commit `/end-slice` already makes. No call is added to the close-out the same batch is
shortening.

**Who reads it.** `/plan-phase` step 5 reads the `actual:` lines of the last two
phases before writing size lines. `/next-slice` step 2 reads the lines of the rows
already closed in this arc. Each is a section read of a spec the command already opens.

**What it does not do.** It sets no bound and computes nothing. A table like 121.1
needs a script, and 121.1 found the planned cycle count explains a seventh of the
cost. The line gives the planner the project's own numbers and leaves the judgment.

**Catch criterion** (§16): at the first `/plan-phase` after an arc that recorded
actuals, the approval hand-back cites at least one of them beside a size line, or at a
split or a merge. **Deleted** if two planned phases pass with the lines present and no
size, split or merge traced to one.

**Rulings owed:** the line's home (the phase spec row, recommended, or the slice
commit body); built inside `brief` (recommended) or as its own verb.

### 122.2 Sized: #31, the guard counts a GREEN at a background launch. Build it

- **177 background test launches** on the bench. 95 were not counted, 93 of them
  because the command was compound. **82 were counted GREEN at launch**, before the
  run had an outcome.
- **Of the 67 whose end is on record, 10 failed: 15%, in 8 sessions.** 7 of the 10
  were the full gate suite.
- **What a counted GREEN licenses**: it is the gate behind a refactor licence or a
  close-out licence, and it makes the stop check read clean. A false one licenses
  production writes without a red on a suite that then fails.
- **§120's open case is answered from the record.** 23 of the 82 were never asked to
  run in the background: the harness moved them there at the 2 or 10 minute timeout.
  Their result record carries `backgroundTaskId` and `timedOutAfterMs`, so fix 1's one
  field covers both routes. That is the transcript's copy of the result; one probe
  call confirms the hook payload matches before the fix is written.
- **Copilot is still not measured.** Its probe is part of the build.

**Recommended: build §120's fix 1 in 0.47.0**, refuse to count and say so, with the
payload probe for the timeout route and the Copilot probe first.

### 122.3 Sized: shell-written source under an armed guard. Close the hold, unbuilt

- **The bench's detector has no line**: zero `code changed outside the editor tools`
  in 14,394. A search of the transcripts finds 12 shell commands that name a code
  path as a write target, in 11 of 148 sessions. Five are a scratch file made and
  removed, one is an empty append, three write outside the repository. **Three are
  real**: two `sed -i` on source, one test appended by heredoc.
- **TFit's detector has five `BLOCK` lines, the last on 2026-11-12.** None since
  0.41.0 shipped on 2026-11-21, which is the count the hold was waiting for (§93.7
  ruling 4, §104.4 ruling 3).
- **§116's three sessions of four were headless `sonnet` replays.** The real arcs,
  with an owner present, do not show it.
- **One limit seen on the way.** The bench's three real writes drew no report. That is
  consistent with the detector's stated rule: it skips a path a pre-write already saw,
  so a file edited through the editor and then changed by `sed` is invisible. Not
  verified per write, and three in 148 sessions is the size of it.

**Recommended: close the shell-write prevention hold and build nothing.** A trial's
replay sessions overstate this route, which is worth knowing when reading one.

### 122.4 Sized and dropped

- **Review depth in large sessions.** 86 uncompacted close-outs with a parsed count.
  Findings rise with code written (rank 0.55) and with context at close-out (0.38),
  and those two move together (0.84). Holding code constant, context is at −0.19.
  Findings per 10k characters run about 1.0 below 220k of context and 0.5 to 0.8
  above 260k, on 15 sessions. A larger slice also yields fewer findings per character
  for the plain reason that cost is sub-linear in size (§117). **The record cannot
  separate the two, and no lever follows.** 121.5's and §119's counts stand as
  unconfirmed.
- **The reviewer agent.** No agent was dispatched in any of the 148 bench close-outs,
  and none in TFit's retained transcripts. Every closing report read says the review
  ran inline. The $1 choice exists only in the headless replays. **Nothing to size.**
- **Waiting on CI.** After the push a close-out runs 7 minutes at the median, 7% of
  the session's wall time, in 4 calls costing 0.11M, 5% of the slice, and that
  includes the hand-back every close-out writes. The CI calls themselves are 2.3%.
  The close-out's 39 minutes is the bench's suite. **No lever.**
- **A side reading.** 16 of the 31 idle compactions struck sessions already closed
  and left open, compacting a context nobody would use again. Their cost is not in
  the transcript (121.5). The hand-back already says `/clear`.

### 122.5 The held items, read

- **#29 and #30 finding 5** are held until the bench's Phase 12 (§109.4). Phase 12
  is not planned. **Still held.**
- **Shell-write prevention**: 122.3.
- **#18's plan-time boundary prompt** was held one arc (§93.7 ruling 6) and
  corroborated once since (§103.3, a cp1252 crash found at the whole-arc review).
  This pass did not search the arcs after 0.44.0 for a boundary defect, so it has no
  new number. **Still held; a reading is owed and is not this section's.**

### 122.6 What 0.47.0 would carry, and the rulings owed

Built: the size line in both directions (121.6). Ruled and unbuilt: §115.4's
close-out batch, the small #28 batch. Proposed here:

1. **Slice actuals** (122.1), with its two choices. *Recommended as designed.*
2. **#31, fix 1** (122.2), after the two probes. *Recommended.*
3. **Close the shell-write prevention hold**, nothing built (122.3). *Recommended.*
4. **Drop** review depth, the reviewer agent and CI waiting as candidates (122.4).
   *Recommended.*
5. **Any candidate the owner adds.** This pass sized the six on the list and found
   one build among them.

Said plainly: the survey found little. After the trim, the bench's record holds one
defect worth a fix and no further cost lever above a few percent. The batch is mostly
work already ruled.

### 122.7 Ruled 2026-12-28: all four as recommended; the build is held

- **1. Slice actuals:** built as designed, the line in the phase spec row, printed by
  `brief`.
- **2. #31:** fix 1, after the timeout-route payload probe and the Copilot probe.
- **3. Shell-write prevention:** the hold is closed and nothing is built.
- **4. Review depth, the reviewer agent, CI waiting:** dropped as candidates.

Item 5 was not answered: the owner added no candidate. **The owner holds the build**:
nothing in 0.47.0 beyond 121.6 is started until the owner says so.

## 123. Three questions from the owner on token cost: the hand-back's length, fat in the
## hooks and command files, and steps a script could do. Sized from the bench's record;
## the largest new saving is about 2% of a slice. 2026-12-28, rulings owed

The owner asked three things: whether the text `/end-slice` and `/end-phase` present
can be shorter, whether the hooks and markdown files still carry fat, and whether any
step the model performs could be code. This section sizes each before proposing
anything. Nothing is built.

Said plainly first: **none of the three is a large token lever.** The hand-back is long
to read and costs 0.2% of a slice. The command files cost under 2% each. The one new
saving found is in the gate hook, about 2%, and it needs a probe.

### 123.1 Method

The bench's retained transcripts: 148 slice sessions (first command `/next-slice`,
reaching `/end-slice`) and 18 sessions carrying `/end-phase`, 11 of which reach the
merge. **All of them predate 0.46.0**; the bench has run no slice since its update.
Main-thread lines only; a call is one model response, counted once by its message id;
weights as in §115.1 (input 1, cache write 1.25, cache read 0.1, output 5). Medians
unless a mean is named. Hook messages are read from the transcripts' `attachment`
records (`hook_blocking_error`, `hook_additional_context`). Characters are converted to
tokens at about 3.5 to 1, an estimate. The scripts were in the session scratchpad
(`out.py`, `kinds.py`, `hooks.py`, `steps.py`) and are not kept.

A token that enters the context costs its write plus a cache read on every later call.
At the start of a 100-call session that is about 11 weight a token; at the start of a
36-call close-out, about 5. Every per-file figure below uses that arithmetic.

### 123.2 Question 1: the text presented to the owner

| | text shown, characters | share of cost |
|---|---|---|
| `/end-slice`, the final hand-back | 3,631 | 0.2% of a slice |
| `/end-slice`, narration between calls | 1,832 | under 0.1% |
| `/end-phase`, the whole session | 17,909 | about 1.3% of the close |
| of it, the largest single message | 4,571 | |
| of it, narration between calls | 13,054 | |

- **The saving is the owner's reading time, not tokens.** Cutting the slice hand-back
  by three quarters saves about 0.15% of a slice.
- **Why it is long:** `end-slice.md` step 10 lists nine detail bullets and the session
  fills every one, zeros and clean verdicts included. A hand-back read for this
  section carried 24 detail lines; four of them said something other than clean, zero
  or as expected.
- **What repeats:** the RED lines, the lens verdicts and the mutation and verify
  outcomes are in the slice commit body, and step 8's checker has confirmed each is
  there. The hand-back types them a second time.
- **No later step reads the hand-back.** `/sdlc-retro` reads commits, the logs and the
  index. The sixteenth report's theme applies: a record produced without a reader.

**The shape proposed** (the rule 0.46.0 gave `docs-check`, applied to the whole
hand-back):

1. The summary bullets, as now: what the slice does, the gate with its test count, CI,
   what is next, any decision owed numbered and marked.
2. **Only the lines that are not clean.** A finding fixed, deferred (with its backlog
   number) or discarded as unverified; a mutation that survived; anything in `not
   exercised:` other than `nothing`; a record check that was not `COMPLETE` at the
   first run; a docs word other than `OK` or `within`; a guard count above zero; a
   footprint that changed from the preview; a substituted tool; a review route other
   than inline. A clean line is not written.
3. One closing line: the two commit hashes, `evidence in the slice commit body`, and
   **safe to `/clear`**.

For `/end-phase`: the same exception rule at the acceptance halt, the merge halt and
the bookkeeping conversation (the reconcile pass already collapses its agreements to
one line), and one sentence that the session does not narrate between steps: it speaks
at a halt, at a failure and at the end.

Where it lands: `end-slice.md` step 10, `end-phase.md` steps 3, 6 and 7, and the
hand-back standard in `SDLC.template.md` *Owner halt points*, with a fold marker,
because the template wins. Both commands get shorter under their budgets.

What the shape keeps on purpose: discarded findings are still named (step 4's "never
dropped silently"), and a stated skip is still stated, because it is in the commit body
and its reason is a line that is not clean.

### 123.3 Question 2: the hooks

Hook text entering a slice session is about 13,000 characters, near 1% of its cost:

| per slice (mean) | messages | characters |
|---|---|---|
| guard: `GREEN counted` | 12.2 | 1,416 |
| guard: `RED counted` | 11.5 | 1,039 |
| guard: run not counted (a compound command, mostly) | 2.6 | 1,061 |
| gate hook: refused, type errors only | 6.2 | 5,341 |
| gate hook: refused, a lint rule | 2.8 | 3,132 |
| gate hook: refused, format only | 1.3 | 531 |
| gate hook: passed, with a note on a test file's type errors | 1.6 | 798 |

- **The guard's lines are about 100 characters each.** Nothing to trim, and the guard
  doctrine (§40) says counted observations are spoken.
- **The gate hook refuses about ten edits a slice.** That is the finding.
  - **Six are type errors**, and their classes are `name-defined` (2,306 lines over the
    record), `attr-defined` (762) and `call-arg` (430): a name used one edit before the
    edit that defines or imports it. Whether a refusal of that kind costs a call or
    only its text was **not measured**.
  - **About 2.7 are work a formatter does**: format only (1.3), line length (`E501`,
    1.26) and import order (`I001`, 0.26). The bench's hook runs `ruff format --check`
    and refuses, as `GATE_RECIPES.md` tells setup to write it ("the format check rides
    in the lint slot"), and the model spends a call on the fix.
  - **Sized:** 2.7 calls at build's context is about 50,000 weight, **2% of a slice**.
    A hook that formats the file in place, then lints, removes them. The formatter does
    not shorten every long line, so 2% is the ceiling.
  - **One probe first:** whether the editor's next edit of a file still applies after a
    hook rewrote it, on Claude Code and on Copilot. If the CLI demands a fresh read,
    the call saved is spent again and the change is not made.
  - This is a recipe change: the hook is project-owned and reaches an adopter through
    the update's hook walk-through, as an offer.

### 123.4 Question 2: the markdown files

| file | size | when it enters | cost |
|---|---|---|---|
| `end-slice.md` | 33.8 KB | at close-out, 36 calls left | about 1.6% of a slice |
| `next-slice.md` | 15.3 KB | first call, about 100 calls left | about 1.8% |
| `diff-review` skill | 9.9 KB | at step 4 (99 of 100 close-outs) | about 0.4% |
| `tdd` skill | 4.2 KB | in build (88 of 100 sessions) | about 0.3% |
| `end-phase.md` | 47.4 KB | once a phase | about 2% of the close |

- **Halving any one of them saves under 1% of a slice.** 0.46.0 took the incident and
  version sentences out of the four daily commands; what remains is mostly rules with a
  catch on record.
- **What is still removable, by reading both close-out commands:**
  - `end-phase.md` step 7 carries transition text for projects on kits before 0.42.0
    to 0.43.1 (the pre-0.42.0 history header, "the first close on 0.42.0 or later
    clears the whole stack", the unfolded `full-when-code-missing` line). All four
    adopters are past it. It can move to `reference/UPDATE_NOTES.md`. §113.1 kept it as
    "conditionals a close still acts on"; no known project can meet them now.
  - `end-slice.md` steps 1, 5, 9 and 10 each describe a procedure in prose that 123.5
    proposes as a script. Each script takes its prose out of the command.
  - `end-slice.md` step 10's detail list, replaced by 123.2's rule.
- **Not proposed: another general trim.** The return is under 1% a file, and the
  budget pass in `tools/shipped-lint-check.py` already holds the size.

### 123.5 Question 3: steps the model performs that a script could

| the step today | as code | saving |
|---|---|---|
| `/end-slice` step 1's six facts and three guard-log counts; *Records* read two or three times; one command a call | `sdlc-state.py brief`, *Records* once, commands in one call: **§115.4, ruled, unbuilt** | about 7% of a slice |
| the gate hook's format refusals | the hook formats in place (123.3) | about 2% of a slice |
| a section read: a grep for the heading, then a read of the range | a `section` verb: named sections of a file in one call | **not measured**: section reads began in 0.46.0 and no arc has run on it |
| the mutation runner, written from step 5's prose (84 of 148 close-outs, about 2,600 characters each) | a shipped runner taking a list of anchors, replacements and tests, with the byte restore and the hash check inside | about 0.3% |
| step 1's docs-only confirmation: a `git show` to a temp file and a classifier run per file | a helper mode that takes the base and answers for the slice | under 0.1%; it removes a page of the command |
| step 9: the next backlog number, and the two "three slices running" recurrences read from earlier commit bodies | two more lines from `docs-check` | negligible |
| `/end-phase` step 7: retiring marked entries, moving superseded text with its byte check, the friction count, the guard's mode line | `retire` and `move` modes of the checker, the check built in | **not sized**: the ceiling is some part of 33 calls |

- **The post-merge bookkeeping is 33 calls and 1.05M weight**, 36% of a close that
  reaches the merge (75 calls and 1.83M before it). A close is 2.9M, a little more
  than one slice, so step 7 is about 5% of a seven-slice phase. How many of the 33 are
  mechanical was not counted.
- **Most rows are worth more for correctness than for tokens.** A verbatim move by a
  script is verbatim; the mutation restore rules exist because a hand restore once
  reverted a slice; the recurrence checks are rules to remember, and the twelfth
  report's theme is that those fail where checks that run do not.
- **Each new mode is shipped code with a proof suite and a release `/kit-check`.**
  That cost is the reason not to build the rows under 1% for their token saving alone.

### 123.6 What was seen and not sized

- **Output the transcript does not show.** A close-out's 21,204 output tokens hold
  about 1,600 tokens of visible text and about 6,400 of tool arguments. The other
  12,000 or so are probably reasoning; that is **not verified**. If it holds across the
  session, the effort setting moves more output than any wording change here. It is
  the owner's setting, like the model tier.
- **The type-error refusals** (123.3): six a slice, cost in calls unknown.

### 123.7 Catch criteria (§16), if built

| Rule | A catch is | Deleted or reworked when |
|---|---|---|
| The hand-back by exception | hand-backs on the first arc under 1,200 characters at the median, against 3,631 | the owner asks in a hand-back's own session for a line the rule left out, twice in one arc: that line returns |
| No narration in `/end-phase` | narration under 5,000 characters a close, against 13,054 | a halt reached with the owner unable to tell which step ran |
| Format in place | gate-hook refusals for format, `E501` and `I001` under 0.5 a slice, against 2.7 | a formatted file whose next edit failed for the rewrite, on either CLI |

### 123.8 Rulings owed

1. **The hand-back by exception**, in both close-out commands and the template
   (123.2). *Recommended: yes, for the owner's reading; it saves no cost worth
   counting.* The owner marks up the shape before it is built.
2. **The format-in-place probe**, on both CLIs, then the recipe change as an update
   offer if the probe passes (123.3). *Recommended: yes.*
3. **Move `end-phase.md`'s pre-0.43.1 transition text** to `UPDATE_NOTES.md` (123.4).
   *Recommended: yes, in the same release as item 1.*
4. **Count the mechanical calls in `/end-phase` step 7** before any `retire` or `move`
   mode is designed (123.5). *Recommended: measured next, from the 11 closes, no
   build.*
5. **The `section` verb.** *Recommended: hold until one arc has run on 0.46.0, then
   count the heading lookups.*
6. **The shipped mutation runner, the docs-only mode and the two `docs-check` lines.**
   *Recommended: not built for cost. The runner alone is worth a ruling as a safety
   change; say if it should be designed.*
7. **No further general trim of the command files.** *Recommended: agreed as a
   standing position, so it is not proposed again without a new measurement.*
8. **The build order.** Items 1 and 3 join the held 0.47.0 batch beside §115.4's
   `brief`, which remains the largest ruled saving and is unbuilt. *The hold of §122.7
   stands until the owner lifts it.*

### 123.9 Added by the owner: when the full suite runs

The owner has seen `/next-slice` open with a run of the whole regression suite, and
asked for a rule: the suite belongs at `/end-slice` and `/end-phase`, and only when
code has changed since the last full run.

**What the kit says today.** `/next-slice` asks for the gate in one case only: after
the main branch was merged into the arc (step 3). It reads CI for the head and runs
nothing else. So a suite run at orient is the session's own choice, and no kit text
tells it not to. `/end-slice` runs the suite once, at step 7 (0.46.0). `/end-phase`
step 2 runs the gate "exactly as recorded", unconditionally.

**What the record shows** (the bench, 162 sessions carrying `/next-slice`, before
0.46.0; a full run is `pytest` with no path, selector or `-k`):

| | full-suite runs a slice (mean) | sessions with one | minutes when run |
|---|---|---|---|
| orient (before the first edit) | 0.06 | 9 (6%) | 1.1 |
| build | 0.64 | 64 (40%) | 3.0 |
| close-out | 1.69 | 142 (88%) | 1.7 |

- **At orient the bench's record does not show the pattern at any rate**: nine
  sessions at most, and about half of those matches are searches that name `pytest`,
  not runs. TFit's retained record holds no slice session, and TFit is where a full
  run is slow (5,226 tests, chunked). The owner's observation is taken as given; this
  record cannot size it.
- **Build is where the unasked runs are**: two slices in five run the whole suite
  before `/end-slice`, which then runs it again.
- **`/end-phase` step 2 repeats the last slice's run by construction.** Its
  precondition is a clean, pushed tree with every slice closed, so the tree differs
  from the one the last `/end-slice` ran the suite on by that slice's docs commit and
  nothing else, unless the main branch was merged in between.
- The cost is time, not tokens: a run is one call and a few thousand characters,
  under 1% of a slice. On the bench it is two to three minutes; on TFit far more.

**The rule proposed: a full-suite run is owed when the tree differs, outside the docs
paths, from the tree of the last green full run. Nowhere else.**

1. **The record.** After a green full run the session calls `sdlc-state.py suite
   record "<the runner's summary line>"`. The helper stores the working tree's
   identity (a tree hash taken through a scratch index, so uncommitted work counts
   and ignored files do not), the time and the line, in this clone's git directory.
2. **The check.** `sdlc-state.py suite check` prints one line: `suite: current — green
   at <tree>, <when>, <summary line>`, or `suite: owed — <N> files changed since`, or
   `suite: owed — no record`. A change confined to `spec/` and markdown reads
   `current`. CI green on the head is the same fact from the authoritative side, and
   the commands already read it.
3. **By command:**
   - `/next-slice`: no suite run at orient, stated as a rule. The baseline is CI's
     reading for the head and the last close's record. Step 3's run after merging the
     main branch stays: that merge changed the tree.
   - Build: the cycle's own tests only. The whole suite is the close-out's. A session
     that wants one earlier says why in one line.
   - `/end-slice` step 7: runs the suite unless the check reads `current`, then
     records. A docs-only slice and a re-typed `/end-slice` read `current`.
   - `/end-phase` step 2: the no-test gate steps always; the suite only when the check
     reads `owed`. After step 5's fixes it is owed again, as now.
4. **A skipped run is stated, never silent**: the hand-back quotes the check's line in
   place of a test count, so "gate green" always names the run it rests on.
5. **Fail direction: closed** (§46.3). No record, no helper, a linked worktree the
   helper cannot read, or any doubt: the suite runs.

**What the rule does not see.** A change outside the tree: an upgraded dependency with
no lockfile, a service the tests reach, a different machine (the record is this
clone's, so another clone has none and runs). CI stays authoritative for all three.
The record is the session's own statement that the run was green, as the `lenses:`
line is; a false one skips a run CI then makes.

**Catch criterion (§16).** A catch is an arc with `/end-phase` step 2 quoting
`current` and CI green on the same head, and full runs in build under 0.2 a slice
against 0.64. Reworked when a close commits on a tree the suite never ran on, or CI
goes red on a head whose hand-back quoted `current`.

**Ruling 9, added to 123.8:** the rule as written above, with the `suite` verb, in the
held 0.47.0 batch. *Recommended: yes. The text half (no run at orient, none in build
without a reason) could ship without the verb; the verb is what lets `/end-phase` and
a docs-only close skip safely.* The verb is shipped code and takes proof cases in
`tools/sdlc-state-check.py`: a tree unchanged, a source file changed, a docs-only
change, an uncommitted change, no record, a linked worktree.

### 123.10 Ruled 2026-12-28: all nine as recommended; the §122.7 hold is lifted

- **1. The hand-back by exception:** yes, in both close-out commands and the template.
  The owner marks up the shape before it is built.
- **2. The format-in-place probe:** yes, on both CLIs; the recipe change follows as an
  update offer only if the probe passes.
- **3. `end-phase.md`'s pre-0.43.1 transition text:** moved to `UPDATE_NOTES.md`, in
  the same release as item 1.
- **4. `/end-phase` step 7's mechanical calls:** counted from the 11 closes, no build.
- **5. The `section` verb:** held until one arc has run on 0.46.0.
- **6. The mutation runner, the docs-only mode, the two `docs-check` lines:** not built
  for cost. The runner as a safety change was not asked for.
- **7. No further general trim of the command files:** a standing position; not
  proposed again without a new measurement.
- **8. The build order:** items 1 and 3 join 0.47.0 beside §115.4's `brief`.
- **9. The suite-run rule (123.9):** as written, with the `suite` verb and its proof
  cases.

**The owner lifted the build hold the same day.** 0.47.0 is built on the local branch
and carries: §115.4's close-out batch, the small #28 batch, slice actuals (122.1), #31
fix 1 after its two probes (122.2), and items 1, 2 (probe first), 3 and 9 above.

---

## 124. The 0.47.0 batch as built (2026-12-28, branch `0.47.0`, not released): the
## close-out in fewer calls, the suite only when owed, slice actuals, the small #28
## batch, #31 fixed after both probes; one ruled item waits on the owner

Built from §115.8, §109.8 item 8, §114, §121.6, §122.7 and §123.10. No new file ships
and no install path changes.

### 124.1 What changed, by ruling

| Ruling | Where it landed |
|---|---|
| `brief` (§115.4 item 1) | `sdlc-state.template.py`; `/end-slice` step 1; template slice step 5; `/sdlc` |
| *Records* read once (§115.4 item 2) | `/end-slice` steps 1, 2, 8, 10 |
| Commands in one call (§115.4 item 3) | `/end-slice` steps 3, 7, 8, 9, 10 |
| Slice actuals (§122.1) | the `actual:` line `brief` prints; `/end-slice` step 9; `/plan-phase`; `/next-slice` step 2; template phase-start step 3 and slice steps 2 and 12 |
| The suite-run rule (§123.9) | `suite record` and `suite check`; template *The Gate*, slice step 10, phase-end step 1; `/next-slice` steps 1 and 4; `/end-slice` step 7; `/end-phase` step 2 |
| #31 fix 1 (§122.2) | `tdd-guard-claude.template.py`; `GATE_RECIPES.md`; the guard note's setup comment |
| #28 f2, observed size | the reds count on the `actual:` line |
| #28 f3, the strict pattern's stub | `GATE_RECIPES.md`; four proof cases under a strict-pattern guard |
| #28 f4, the hook's block log | both gate hook templates; `GATE_RECIPES.md`; `/sdlc-retro` |
| #28 f5, sub-labels at approval | `plan-check`'s `parts` line; `/plan-phase` step 6 |
| #28 f6, the friction log | `/end-slice` step 9; template slice step 12 and *Bookkeeping rules*; `PROJECT_INDEX.template.md`; `/end-phase` step 7; `/sdlc-retro` |
| #28 f7, small text | `/end-phase` step 3 (a handed script is run once); `/plan-phase` (cite by tag) |
| Format in place (§123.8 item 2) | both gate hook templates (`gate-note:`); `GATE_RECIPES.md`; `/sdlc-setup`; the *Records* line |
| Transition text out of `/end-phase` (§123.8 item 3) | `end-phase.md` step 7; `UPDATE_NOTES.md`, a closing section |

Command sizes against their budgets: `end-slice.md` 34,929 of 36,400; `next-slice.md`
15,791 of 16,900; `end-phase.md` 47,750 of 52,000; `plan-phase.md` 19,486 of 20,300.
No budget was raised. `end-slice.md` grew by 1.1 KB: the suite rule, the actuals bullet
and the friction forms cost more than `brief` took out of step 1.

### 124.2 The probes

**#31, the timeout route (Claude Code 2.1.358).** One `haiku` session ran `sleep 20`
with the tool's timeout at 5,000 ms. The harness moved it to the background and fired
`PostToolUse` at once with `tool_response.backgroundTaskId` and `timedOutAfterMs:
5000`; `tool_input` carried no `run_in_background`. The end arrived as a
`UserPromptSubmit` task-notification. So the one field covers both routes, as 122.2
read from the transcripts. The guard also refuses on `run_in_background: true` alone.

**#31, Copilot (1.0.129).** An `async` launch fires `postToolUse` with
`toolArgs.mode: "async"` and the text `<command started in background with shellId:
…>`, no exit-code trailer. The shipped guard reads the trailer, so it already refused
such a run, out loud, as one it "could not count". The later `read_powershell` call
carries no command. **The Copilot dialect never had the defect and is unchanged.**

**Format in place (§123.3).** A hook that rewrites the edited file, then two edits
with no read between.

| | an edit of a region the hook did not change | an edit aimed at text the hook changed |
|---|---|---|
| Claude Code 2.1.358 | applies, no fresh read asked for | fails once: `String to replace not found` |
| Copilot CLI 1.0.129 | applies | applies (its edit matched the reformatted text) |

The probe passes: the CLI does not demand a read after a hook's rewrite. The second
column is the limit, and the reason the hook says when it rewrote the file. The first
Copilot run issued all three tool calls in one turn, so its hooks ran after the batch
and tested nothing; the result above is from a run held to one call a turn.

### 124.3 Decisions taken at build, each one the owner can reverse

1. **The `actual:` line carries the reds the guard counted**, between the lines and
   the context: `actual: 240 lines changed, 11 reds counted, 212k context at
   close-out`. §122.1 designed two fields. The third is #28 finding 2's repair, which
   §109.7 placed in this batch: the size line estimates TDD cycles, and counted reds
   are the observed number in the same unit. No guard log, no reds field.
2. **Lines changed are read at step 1**, from the tree as it stands (untracked files
   included, `spec/` and markdown excluded), not after the review's fixes. One call
   prints the line; a second reading after step 7 would cost the call the batch
   removes.
3. **The suite record carries the coverage total where the gate reports one.**
   `/end-phase` step 7 reconciles the coverage floor from "step 2's run". With the
   test step skipped on `current`, the record's line is that measurement, so
   `/end-slice` records the summary line with the coverage total, and a number the
   line does not carry sends `/end-phase` back to a real run. 123.9 did not see this.
4. **`/end-slice` asks `suite check` only where the answer can be `current`**: a
   docs-only slice, or the command typed again. A slice that changed code owes the
   suite by construction, and the check would be a call spent to learn it.
5. **"Docs" for the check is `spec/` and any `*.md`.** A project that tests its
   markdown reads `current` after a markdown-only change. CI still runs.
6. **Both verbs hash the tree through a scratch index** copied from the real one, so
   uncommitted and untracked work counts and the owner's staging is untouched. It
   writes loose objects. A recorded tree later pruned reads `owed`.
7. **The next backlog number comes from `docs-check`'s `highest id`**, run on the
   slice commit in step 8's call. 115.4 asked for "the one search"; a search that
   returns a maximum is a pipeline, and a pipeline is not the same text on both CLIs.
8. **The block log is written by both gate hooks and capped at 40 lines a check.**
   It is per clone and nothing rotates it.
9. **A lint value speaks on a pass through one `gate-note:` line.** It needed no new
   placeholder. The Python variant formats, sorts imports, and prints the line only
   when either changed the file.
10. **Step 10's commands sit on separate lines of one call**, not chained with `&&`:
    the catch criterion of 115.5 is a first failure hiding the second's output.
11. **The parts line prints for every item cited by part**, an item with no sub-labels
    included, on `OK` and on `UNCITED` alike.

### 124.4 Not built, and why

- **The hand-back by exception (§123.10 item 1)** was held for the owner's markup and
  built the same day (124.11).
- **`/next-slice`'s orient calls (§115.4 item 4)**: read, and nothing is built
  (124.9).
- **The Copilot guard's wording for an async launch.** It refuses correctly and blames
  the payload format. Two parser dialects would change for a sentence; left.

### 124.5 `/end-phase` step 7's calls, counted (§123.10 item 4)

The bench's 11 closes that reach the merge, every tool call after `gh pr merge`:
10 to 71 calls a close, median 43, mean 36.

| a close (mean) | calls |
|---|---|
| read-only lookups in the shell (`git log`, `grep`, `sed -n`) | 10.2 |
| a script or a byte check, by the command's text: the retire and move steps and their verification | 7.2 |
| file reads and searches through the tools | 3.6 |
| edits: the index, the backlog, *Records*, the contract, the spec, other files | 6.5 |
| the checker and the kit helpers | 4.4 |
| everything else (git writes, the owner's questions, the gate, other shell) | 4.4 |

- **A `retire` and a `move` mode reach the 7.2**, a fifth of the step. Step 7 is about
  5% of a seven-slice phase (123.5), so the ceiling is about 1% of a phase. Some of the
  10.2 lookups feed the same two steps; that share was not separable.
- **Four of the 11 closes wrote their own mover as a file** (`retire.py`,
  `supersede.py`, `close_moves.py`, `p02_history.py`), and the others ran one inline.
  Each close re-derives a script the command describes in prose.
- **Recommended: not built for cost.** As a correctness change it has a case: the same
  script written eleven times by eleven sessions is eleven chances to get the byte
  check wrong. That is a ruling for the owner, and it is not in 0.47.0.

### 124.6 Proofs run

| Suite | Result |
|---|---|
| `tools/sdlc-state-check.py` | 79 cases, every mutation caught, exit 0 |
| `tools/close-out-check.py` | exit 0, the seven new plan mutations caught |
| `tools/tdd-guard-claude-check.py` | 129 cases, the five new mutations caught, exit 0 |
| `tools/gate-hook-check.py` | both parsers, both bodies, the four new mutations caught on each, exit 0 |
| `tools/rederive-check.py` | 127 marker rows, exit 0 |
| `tools/shipped-lint-check.py` | four commands within budget, exit 0 |

Not run in this batch, their templates being untouched: `tdd-guard-check.py`,
`cosmetic-check.py`, `impact-check.py`, `skill-ledger-check.py`. The release
`/kit-check` runs all ten.

### 124.7 Catch criteria (§16)

Those of 115.5 (`brief`, *Records* once, commands in one call), 122.1 (actuals), 123.7
(format in place) and 123.9 (the suite rule) stand as written. Added here:

| Rule | A catch is | Deleted or reworked when |
|---|---|---|
| #31, no green at a background launch | a `NOT counted (background launch` line in an adopter's guard log, followed by a counted foreground run | a session that could not get a licence because its only green was a background suite, twice in one arc |
| The block log | a half-way or format-in-place offer that quotes a count from it | two retros that read it and cite nothing from it |
| The parts line | an owner moving a part at approval after reading it | two approvals that print it with no clause moved or added |
| The friction count | a line carrying `(×N` at a retro's sweep | a recurrence narrated in prose beside a counted line |

### 124.8 Owed before the release

The owner's markup of the hand-back shape and its build; a fresh-context consistency
read of the batch (run, its findings fixed here before the release check); the release
`/kit-check` with all ten suites; `VERSION`, the changelog's date, the manifest in text
mode; the owner's word to merge, tag and push. Then the four adopter updates, each
with the Claude guard's defect fix at the walk-through and the format-in-place offer on
the Python projects.

### 124.9 `/next-slice`'s orient calls, read (§115.4 item 4): nothing to build

The bench's 151 sessions that carry `/next-slice` (before 0.46.0), every tool call
before the first edit of a code file: 21 calls at the median, in 18 model turns.

| a session (mean) | calls |
|---|---|
| reading the code the slice will change (`grep -n "def`, `sed -n`, file reads, searches) | about 12 |
| the spec, the index and `spec/TESTING.md`, by search, range or whole file | 5.1 |
| the state helper, CI and git | 2.3 |
| the scope question and the TDD skill | 1.8 |
| a test run | 0.2 |

- **More than half of orient is the slice reading its own code**, which is the work
  and not the command's.
- **What the command prescribes is about nine calls.** Putting the helper, CI and git
  in one call saves about 1.3 of them at orient's context, the smallest of a session:
  under 1% of a slice.
- **The five spec reads are what a `section` verb would reach**, and 123.10 item 5
  holds that until an arc has run on 0.46.0's section reads. These sessions predate
  them.
- **A test run at orient is 0.2 a session**, which agrees with 123.9's 0.06 full runs:
  most are single tests.

### 124.10 The fresh-context consistency read (2026-12-28): nine findings, all fixed

One read-only reviewer read the batch against the rest of `sdlc-kit/`. All nine
findings were checked against the files and stood.

- **`/end-slice` recorded the suite without the coverage total** the template and
  `/end-phase` both rely on, so the skip could never fire where coverage is measured.
- **The preserved-contract check needs each pin seen passing**, which a summary line
  cannot show. On `suite: current`, `/end-phase` step 2 now runs the phase's pins by
  name. 123.9 and 124.3 item 3 both missed it.
- **The backlog number's new source was command-only**; the template's step 11 and
  bookkeeping rule and the backlog template's header now carry it.
- `/sdlc-retro`'s sweep did not know the `routed to backlog` form; the Copilot gate's
  reserved-name list lacked `gd` and `gn`; step 8's "quote its output in full" read as
  `docs-check`'s; setup offered the format-in-place variant without proving it; the
  block log had no line in the template.
- **A routed friction line had no date to age from**: the form is now `— routed to
  backlog #<N> (<date>)` and it retires at the first close after that date. A tenth
  marker row carries the rule.

`tools/tdd-guard-check.py` was also run, untouched by the batch: exit 0.

### 124.11 The hand-back by exception, built (2026-12-28)

The owner agreed the shape of §123.2 as shown, with no change. It landed in
`end-slice.md` step 10 (the summary, `Not clean:`, one closing line; `Not clean:
nothing` for a close with nothing to list), in one paragraph ahead of `end-phase.md`'s
steps, and in the template's *hand-back standard* with an eleventh marker row. Three
older sentences that said to quote a clean result in full (the record check, the
`docs-check` words, the impact block) now say it is quoted when it is not clean.
`end-slice.md` is 35.5 KB of 36.4.

### 124.12 The release `/kit-check` (2026-12-28)

Three read-only reviewers read the ledger in thirds; the ten suites ran one at a time.

| Invariant | Verdict | What was found |
|---|---|---|
| 1 | finding, fixed | **The suite check read anything under `spec/` as documentation.** A test tree is called `spec/` in some stacks, so a test-only change would have read `current`. Documentation is now markdown files only; a proof case and a mutation pin it. Two smaller ones: orient's CI baseline stated unconditionally; `actual:` with no clause for an arc that has no phase spec |
| 2 | findings, fixed | Two command rules the template did not hold (a script handed to the owner is run once first; a contract entry is cited by tag). `/end-phase` ran the suite for a missing number where the template said only `owed`. The exception list lacked the docs-only classifier line and a standing friction line |
| 3, 4, 5, 7, 12 | pass | 52 placeholders, none added; one untagged comment, the README template's; every new pointer resolves in an adopted project; no install path changed; 46 bundle files, none kit-development |
| 6 | pass | every step reference read, the cross-file ones included |
| 8 | findings, fixed | the README's list of recorded answers was one variant short; three template sentences no marker row carries are now handed over as one hunk; one changelog label |
| 9, 11, lens map | pass | every tracked file in the tree; `skills/` unchanged since 0.46.0; eight lenses, eight map entries |
| 13 | findings, fixed | the format-in-place proof and `/end-phase`'s pins-by-name run were in neither the ledger's list nor a suite; both are in the list now, the first stated as proven only in the project. `/kit-check`'s own copy of the list said 0.45.0 |
| 14 | findings, fixed | the `actual:` line is now stated as a claim, read in one clone and reconciled by nothing; a routed friction line retires only where its backlog entry is found |
| 15 | findings, fixed | a green that rests on the suite record says so at each halt; the run-first rule names the agent's shell and stands down where it would write to real data |
| 16 | finding, fixed | the format-in-place proof did not say its catch and reach note are recorded |

| Suite | Exit | |
|---|---|---|
| `sdlc-state-check.py` | 0 | 80 cases, 37 mutations caught (re-run after the `spec/` fix) |
| `rederive-check.py` | 0 | 8 cases, 7 mutations; 129 marker rows |
| `shipped-lint-check.py` | 0 | four commands within budget, 4 files, 5 mutations |
| `gate-hook-check.py` | 0 | both parsers, both bodies |
| `skill-ledger-check.py` | 0 | 18 cases |
| `tdd-guard-claude-check.py` | 0 | 129 cases |
| `close-out-check.py` | 0 | 28 unit, 28 docs, 16 plan cases, the worktree pass, 66 mutations |
| `impact-check.py` | 0 | 47 cases, 57 mutations |
| `tdd-guard-check.py` | 0 | 293 s |
| `cosmetic-check.py` | 0 | TypeScript 5.9 and 6.0.3 |

**Seen and left, both older than this release:** `/end-phase`'s "the first line's `OVER`
is expected here … not quoted" against the template's "its lines quoted by that step's
rule"; and three fold markers that occur twice once line wraps are folded (`made to
disagree`, `commit it was measured at`, `A close replaces; it does not stack`), which
`tools/rederive-check.py` cannot see because it counts raw text. Neither is 0.47.0's.
Also stale since 0.46.0 and fixed here: `sdlc-kit-process-flow.md`'s `/end-slice` step 2.


### 124.13 Released (2026-12-28)

`main` fast-forwarded to `9a49bb3`, tag `v0.47.0`, release run 52334499177 green at its
first run. The published archive was downloaded and verified: both checksums, `VERSION`
0.47.0, the manifest 46 of 46. **Owed:** the four adopter updates, each with the Claude
guard's fix at the hook walk-through (the Copilot project needs none) and the
format-in-place offer on the Python ones; field reports 17 and 18; replies on #28–#31.
