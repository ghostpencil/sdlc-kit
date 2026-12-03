# Next Slice

Bootstrap a fresh session onto the next slice of the current phase: orient → confirm scope
(one question) → branch → TDD. Process reference: `spec/SDLC.md`.

## How to use

`/next-slice` — first command in a fresh session. Optional argument to name a specific
slice: `/next-slice S3` or `/next-slice the retry-backoff item`.

## Workflow

### 1. Orient

Read `spec/PROJECT_INDEX.md` (CLAUDE.md is already loaded). **Do not load
`spec/BACKLOG.md`**: a slice that works a backlog entry reads that one entry, found by
searching the file for its number at the start of a line. From the index's Phase
section and START HERE, determine:
- Phase mode (BUILD vs STABILIZATION) — phase discipline in CLAUDE.md applies.
- The current phase spec (`spec/PHASE_NN_*.md`); read it if one exists for this phase.
- The next unstarted slice and its exit criteria. If an argument named a slice, use that
  instead — but flag it if PROJECT_INDEX suggests a different order.

Load no other spec files yet (context-minimization rule); pull them in later only when the
slice touches their area.

**Search the backlog for this slice's own identifier** — `spec/BACKLOG.md`, for the
slice ID as the phase spec writes it (`S3`, or `P04 S3` where entries name the phase),
by search and never by loading the file. An earlier close can address an entry to a
later slice ("fix in S5"), and the rule above reads an entry only once something has
named it; nothing did. Read each hit by its number, say which entries the slice
inherits in the scope question below, and say `none addressed to this slice` when the
search is empty.

**Read CI for the branch head**, where the project's CI line (`spec/SDLC.md`
*Records*) says CI runs on the arc branch or on a draft PR for it — the read
`/end-slice` step 10 makes after its push, repeated here because a run still in
progress then has finished by now: `gh run list --commit <HEAD's full sha> --limit 1
--json databaseId,status,conclusion` on GitHub Actions, filtered by `--commit` alone.
Green → one line. **Red → that failure is this slice's first work**, before its own
scope, and the scope question says so. No run for the head, or one still running →
`CI not observed — <which>`, stated and never read as green. A branch with no pushed
commit yet has nothing to read.

### 2. Confirm scope — the ONE owner halt

Ask one question (AskUserQuestion on Claude Code; plain chat where the CLI lacks
it): the slice you propose to do, its exit criteria in a
sentence or two, and what it deliberately does NOT include — plain-English bullets per
the hand-back standard (`spec/SDLC.md`, *Owner halt points*), the decision explicitly
marked. Offer the next-best alternative
slice as a second option. Do not proceed until answered; do not ask anything else unless a
genuine design question surfaces later.

**A slice that reads as more than one session is split here, not discovered at
close-out.** Read the slice's size line in the phase spec (`/plan-phase` writes one;
an older spec has none — count its behaviors and decisions yourself) against what
earlier slices of this arc actually took. Where it stands well clear of them, name the
split in the same question — the two halves, each with its own exit criteria, and
which goes first — as an option beside taking it whole. On the owner's yes, **record
the halves in the phase spec's slice list before starting**, renumbering nothing that
already shipped (`S4a`, `S4b`), in the docs commit `/end-slice` makes. The Notes cover
the other case, a second behavior found mid-slice.

**Skip the question when the slice is already owner-decided.** If PROJECT_INDEX records
this slice as OWNER-DECIDED with its scope and constraints spelled out, re-asking "is
this the scope?" is ceremony — state in one line that you are proceeding on the recorded
decision, and go. The halt exists for unscoped or ambiguous slices; keep it for those.

**Re-derive the entry's stated cause before writing any fix — proportionally to its
marker.** A backlog entry is a hypothesis with a timestamp, not a finding — of the first
three entries a real project checked at slice start, all three stated a wrong cause, and
a fix aimed at a fictional trigger can be right anyway, pass every test, and silently
teach the next reader a false fact. The `measured` / `suspected` marker records how much
evidence the entry already carries; read it and scale the work to it:

- **`measured`** — spot-check that the cited evidence still holds: the `:NNNN` anchors
  point where they did, the named behavior still reproduces the obvious way. Minutes,
  not a re-investigation.
- **`suspected`** — full re-derivation: reproduce or disprove the claimed cause before
  any fix. (Every wrong-cause catch on record came from this class.)
- A `measured` entry whose anchors have drifted, or whose spot-check surprises you in
  any way, falls back to full re-derivation — and is re-tagged with what you find.

The reproduction runs where the cause was observed — the entry's provenance names the
stage. An owner-shell or CI-observed cause cannot be disproved from this session's
shell; a failed reproduction from a different environment downgrades the entry to
"could not reproduce here", never to a corrected cause.

Either way, when the cause does not hold where it was claimed to hold, correct the
entry in place — and the halt-2 skip lapses (`spec/SDLC.md`, *Owner halt points*): a
slice recorded OWNER-DECIDED on that cause goes back to the owner with what is
actually true, exactly as a changed number does below, and is re-scoped on the answer.

**An entry whose fix deletes a record-shaped artifact adds one check to its
re-derivation:** the deletion rule's contract-and-specs search (`spec/SDLC.md`,
*Product contract*) runs before the slice is scoped — a hit is a spec conflict
(halt 3), not a cleanup, and a real cleanup slice once deleted the only remnant of
a ratified behavior on the strength of a dead-artifact entry alone.

**The same rule covers an `estimated` number this slice implements.** If the slice
builds to a decision in the phase spec whose number is tagged **estimated**, derive it
before starting: run the count, the query, or the measurement the plan could not take
yet. Cheap now, and the plan was ratified against reasoning rather than a figure — on a
real project seven of forty-four decisions changed on contact with code, one of them a
cap whose approved value implied roughly two orders of magnitude more spend than
intended. A derived number that differs from the ratified one goes back to the owner
**inside this halt** — it is a scope question, not a new halt, and it un-skips the
recorded-OWNER-DECIDED shortcut above, because what was decided is no longer what is
true. Never absorb the difference quietly — present it as its own numbered, marked
decision (`Decision 2: the derived value differs — keep the ratified number or adopt
the derived one?`), with both numbers and the derivation. When the derivation confirms
the number, re-tag the decision **measured** in the spec with what you ran.

**The same rule covers a ratified *method* this slice implements through.** Where the
phase spec ratified not only an outcome but *how* it would be established — a byte-diff,
a named probe, a specific comparison — the slice owes that method, or an explicit
substitution presented here. A different route that satisfies the question still costs
whatever the ratified one would have established: on a real arc the slice went straight
to a bisect, passed this step cleanly, and only the prescribed byte-diff — run later —
proved the region byte-identical and named a difference the bisect had eliminated by
inference alone. Cause and number are re-derived because a stale one misleads; a method
is re-read because a substituted one **answers a different question**, and this halt is
the only place that comparison is cheap. If the substitution is better, say so with both
and let the owner take it as a numbered decision inside this halt.

The re-derivation is done when every marker has had its proportional check, every
`estimated` number the slice implements carries a recorded derivation, and every
ratified method it implements through has been run or explicitly substituted — any
changed cause corrected in place and, like any changed number or method, back to the
owner.

### 3. Ensure the branch

The rule, mode-independent: **slices accumulate on one arc branch until `/end-phase`;
only `/end-phase` opens a PR.** One arc, one branch, one whole-arc review. (A **draft**
PR opened only so CI runs on the arc is not that PR — `spec/SDLC.md` *Shape*.)

- Check for **any unmerged arc branch** (`git branch --no-merged <main>`), not just
  whether you are on the main branch. If one exists, this slice almost certainly
  belongs on it — check it out and `git pull`. Starting a second branch mid-arc splits
  the arc into two PRs and forfeits the single whole-arc review, which is the stage
  with the best defect track record; do it only if the owner confirms this work is
  genuinely a separate arc or an urgent hotfix (the one sanctioned second branch —
  `spec/SDLC.md` *Shape* defines its path).
- If the main branch has moved since the arc branched (a hotfix landed), merge it into
  the arc branch and re-run the gate (as `spec/SDLC.md` *Records* defines it, against
  the recorded baseline — green in this session's shell, with CI authoritative on any
  disagreement, as ever) before starting the slice — drift is cheapest to
  absorb here, one slice at a time, not at phase end.
- If there is no arc branch yet, create one off the up-to-date main branch:
  `feat/phase-NN-<slug>` (BUILD) or `chore/cleanup-<arc-theme>` (STABILIZATION — name
  it for the **arc's theme**, not for this first slice, because later slices accumulate
  onto it and a branch named for its first slice misdescribes everything after).
- Never implement a slice directly on the main branch.
- **Record the slice's state and its base for the architecture impact view**, once the
  branch is settled and before any implementation begins: first
  `python .github/hooks/sdlc-state.py set slice --phase NN --slice Sn --by next-slice`
  (`spec/SDLC.md` *Shape*; a project without that helper predates it — skip and say so;
  a `paused` state is named in one line and replaced), then
  `python .github/hooks/sdlc-impact.py record-base`. It prints one line and does
  nothing at all on a project without an Understand Anything graph, which is most
  projects — `spec/SDLC.md` (*Architecture impact view*) is the canonical statement.
  The base has to be taken here because every slice of the arc accumulates on one
  branch, so `<main>...HEAD` would describe the whole phase rather than this slice.
  A project whose `spec/SDLC.md` has no such section predates the adapter; skip this
  and say so in the hand-back rather than guessing an invocation.

### 4. Enter the TDD loop

**First, the one assessment that can skip it — a docs-only slice.** When the phase
spec ratified this slice's test approach as `none` and the slice plans to touch no
production source beyond comments and layout and no test file, state that in one line,
citing the ratified approach, and make the edit without this loop: no `spec/TESTING.md`, no TDD skill. Its
RED record is the zero-form `RED: none — no behavior batches this slice`, and
`/end-slice` handles the rest. Both conditions, or it is not docs-only. A comment- or
layout-only source edit stays docs-only only on the cosmetic classifier's word at
`/end-slice`, never on yours here — and only where `spec/SDLC.md` slice-loop step 4
carries that clause; without it any source file voids. **A docstring never does**: a
string literal the parser keeps, as Python's is, is code, so it is a
behavior-preserving production write made in this loop under the refactor licence
where the TDD guards are installed (`spec/SDLC.md`). A doc comment (Javadoc, JSDoc, C#
`///`) is a comment, except a TypeScript `@deprecated` tag, which reads real. It needs no guard
of its own — a "docs-only" slice that writes source meets the guard and the gate
exactly as any production write does — and `/end-slice` step 1 confirms it against
everything the slice will commit, commits it already made included, before writing any
skip.

1. Read `spec/TESTING.md` — fresh, every time; do not rely on memory.
2. Invoke the TDD skill.
3. Implement the slice in small red–green–refactor cycles, one behavior at a time.
   **RED is observed, not assumed:** run each behavior's new test and watch it fail
   before writing the code, and record the observation **as it happens** — the exact
   test command, the failing test's line, the exit code — in a running record kept for
   `/end-slice`, which writes it into the slice commit body. An observed red cannot be
   reconstructed at close-out; a red never recorded reads later as a red never run,
   and the close-out states `not observed` rather than omitting the line.

   **A characterization test has no natural red, and "green on first run" is not
   evidence.** A test written against behavior that already exists passes
   immediately — and a test that passes immediately may be pinning nothing at all:
   the wrong object, a value the implementation never produces, an assertion that
   would hold against any implementation whatsoever. Its red is **manufactured, and
   still observed**: assert the wrong value first (or break the behavior under test
   for one run), watch it fail *for the reason you expect*, then set the assertion to
   what the code actually does and watch it pass. Record it in the ordinary shape,
   marked for what it is — `RED: <command> — <test>:<line> — exit 1 (characterization:
   asserted <wrong value> first)`. Without this the step has no shape for such a
   slice and quietly takes the zero-form a docs edit takes: a real arc's 129-test
   characterization slice, thrown around the module that guards a non-regenerable
   database, recorded exactly the evidence a README edit would have.

   **Order a change that spans files so each edit leaves its file whole:** providers
   before consumers — the type member before the code that uses it, the export before
   its importer, the port before its adapter — and each file's change in one edit, not
   an import now and its use in the next. Where the edit-time hook is installed
   (`spec/SDLC.md` *Records*), it checks every file as it lands, so a consumer written
   first is reported as broken until the provider exists:
   on one adopter that ordering alone produced 9 of 20 blocks in a slice, none a
   defect, and a stream of moot blocks is how a real one gets skimmed past. The
   ordering is cheap, not free, and it does not reach every case: when the provider and
   its consumer are in **one** file — an import at the top, its use far below — neither
   order avoids the block, and one edit spanning both is a large edit. Where that
   recurs, the remedy is the recipe's opt-in half-way variant for the stack, whose
   offer and answer are a dated line in `spec/SDLC.md` *Records*; a project with no
   such line was never offered it, and `/sdlc-update` makes the offer.

   **Settle the hook's formatting demands on a test before running its red.** Where the
   TDD guards are installed, any test edit makes every earlier red stale — a
   formatting-only one too, since the cosmetic exemption covers production writes only.
   So a re-wrap the edit-time hook asks for *after* the red denies the next production
   write until the red is run again: on one adopter it cost exactly that, a denied write
   and a re-observed red. Apply the hook's fix to the test first, then run the red; if a
   fix lands after it anyway, re-run the red before writing the code. A red you
   manufactured and then had to correct is the same case: correcting the test is a test
   edit, so the corrected test is its own red–green pair, run red again before the
   production write. **Format and test
   in separate calls**: a formatter chained onto the run (`<formatter> --write <file>;
   <test command> <file>`) makes it compound, and the guard counts only a single bare
   test command — one adopter's slice had seven runs refused for that shape alone.

   **A library the slice needs that `spec/SDLC.md` *Approved libraries* does not list is
   an owner decision** — halt and ask before installing it, per item 4 below; on
   approval, add it to that list in the same commit as its first use. The phase's
   expected libraries were ratified at `/plan-phase`, so an unlisted one is new
   information, and without a defined moment to ask, one arc deferred a verification
   rather than raise it.
4. A spec conflict or owner-facing design decision HALTS with a question — never resolve
   one silently. State it per the hand-back standard: plain English, the decision
   numbered and marked, options with a recommendation.

### 5. Finish

When the slice's exit criteria are met, tell the owner the slice is ready for close-out
— an executive summary per the hand-back standard: what the slice now does, in plain
English — **and stop there. Do not run `/end-slice`; the owner runs it** (gate, close-out
licence, review, mutation check, verification, commit, record check, PROJECT_INDEX,
then `/clear`).

**Quote the architecture impact preview in that hand-back**, where the project has one:
run `python .github/hooks/sdlc-impact.py slice` and paste the block it prints. Quote it,
never paraphrase it — the value is that the selection is mechanical, and a summary of a
summary is a model's opinion about the footprint rather than the footprint. It is a
comprehension aid and explicitly not verification (`spec/SDLC.md`, *Architecture impact
view*), so it never gates the hand-back: `UNAVAILABLE` is stated in one line and the
hand-back proceeds, since absence must be visible rather than silent. `ERROR` is worth a
Kit-friction line at close-out.
Close-out commits and pushes without asking, so this hand-back is the owner's one
moment to look at the work before it lands on the arc branch — a summary delivered in
the same turn as the commit it describes is a summary no one could act on.

## Notes

- One slice per session. If the confirmed slice turns out to hide two behaviors, finish
  the first, note the second in PROJECT_INDEX via `/end-slice`, and take it next session.
- If PROJECT_INDEX and the phase spec disagree about what is next, PROJECT_INDEX is newer
  — trust it, and fix the spec as part of the slice's docs commit.
