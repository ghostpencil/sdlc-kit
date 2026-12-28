# Next Slice

Bootstrap a fresh session onto the next slice of the current phase: orient → confirm scope
(one question) → branch → TDD. Process reference: `spec/SDLC.md` — **read by section,
never whole**: find the heading a step names (`grep -n '^##' spec/SDLC.md`) and read
that range.

## How to use

`/next-slice` — first command in a fresh session. Optional argument to name a specific
slice: `/next-slice S3` or `/next-slice the retry-backoff item`.

## Workflow

### 1. Orient

**Read what this slice needs, by section** (`CLAUDE.md` is already loaded):

- **`spec/PROJECT_INDEX.md`** — its *Phase* and *START HERE* sections, and its two
  gotcha sections (*Environment gotchas*, *Notes & gotchas*). Find the headings by
  search and read those ranges; Phase History, the friction log and anything else the
  file holds are read by search, when the slice needs them.
- **The current phase spec** (`spec/PHASE_NN_*.md`, where the phase has one) — its
  *Goal*, the slice's own row in *Slices*, every item that row cites (each opens with
  its bold id — `**D7**`, `**B3**`; an item cited by part is read whole), and *Non-Goals*
  and *Preserved Behaviors* where it has them. The rest by search. A spec whose slice
  rows cite no ids was written before rows did: read it whole, and say so.
- **Do not load `spec/BACKLOG.md`**: a slice that works a backlog entry reads that one
  entry, found by searching the file for its number at the start of a line.

From those, determine:

- Phase mode (BUILD vs STABILIZATION) — phase discipline in CLAUDE.md applies.
- The next unstarted slice and its exit criteria. If an argument named a slice, use that
  instead — but flag it if PROJECT_INDEX suggests a different order.

Load no other spec files yet (context-minimization rule); pull them in later only when
the slice touches their area.

**Search the backlog for this slice's own identifier** — `spec/BACKLOG.md`, for the
slice ID as the phase spec writes it (`S3`, or `P04 S3` where entries name the phase),
by search and never by loading the file. An earlier close can address an entry to a
later slice ("fix in S5"). Read each hit by its number, say which entries the slice
inherits in the scope question below, and say `none addressed to this slice` when the
search is empty.

**Read CI for the branch head**, where the project's CI line (`spec/SDLC.md`
*Records*) says CI runs on the arc branch or on a draft PR for it: `gh run list
--commit <HEAD's full sha> --limit 1 --json databaseId,status,conclusion` on GitHub
Actions, filtered by `--commit` alone. Green → one line. **Red → that failure is this
slice's first work**, before its own scope, and the scope question says so. No run for
the head, or one still running → `CI not observed — <which>`, stated and never read as
green. A branch with no pushed commit yet has nothing to read.

**No suite run at orient.** The baseline is CI's reading for the head, where CI runs on
it, and the last close's record (`spec/SDLC.md`, *The Gate*). Step 3's run after merging the main
branch stays: that merge changed the tree.

**State the model tier and the context size, one line each.** The tier is the one the
model policy (`spec/SDLC.md`, *Model policy*) records for slice work; where the CLI
tells the session which model it is on and that differs, say so — reported, never a
halt, and the owner switches (`/model`) or does not. The size is
`python .github/hooks/sdlc-state.py context`, its line quoted; `not available` is a
complete answer, and a project without the helper, or a helper without the verb, says
so.

### 2. Confirm scope — the ONE owner halt

Ask one question (AskUserQuestion on Claude Code; plain chat where the CLI lacks it):
the slice you propose to do, its exit criteria in a sentence or two, and what it
deliberately does NOT include — plain-English bullets per the hand-back standard
(`spec/SDLC.md`, *Owner halt points*), the decision explicitly marked. Offer the
next-best alternative slice as a second option. Do not proceed until answered; do not
ask anything else unless a genuine design question surfaces later.

**A slice that reads as more than one session is split here, not discovered at
close-out.** Read the slice's size line in the phase spec (an older spec has none —
count its behaviors and decisions yourself) against what earlier slices of this arc
actually took: the `actual:` lines under the rows already closed, where the spec
carries them. Where it stands well clear of them, name the split in the same question
— the two halves, each with its own exit criteria, and which goes first — as an option
beside taking it whole. On the owner's yes, **record the halves in the phase spec's
slice list before starting**, renumbering nothing that already shipped (`S4a`, `S4b`),
in the docs commit `/end-slice` makes. The Notes cover a second behavior found
mid-slice.

**Skip the question when the slice is already owner-decided.** If PROJECT_INDEX records
this slice as OWNER-DECIDED with its scope and constraints spelled out, state in one
line that you are proceeding on the recorded decision, and go. The halt exists for
unscoped or ambiguous slices.

**Re-derive the entry's stated cause before writing any fix — proportionally to its
marker.** A backlog entry is a hypothesis with a timestamp, not a finding. The
`measured` / `suspected` marker records how much evidence it already carries:

- **`measured`** — spot-check that the cited evidence still holds: the `:NNNN` anchors
  point where they did, the named behavior still reproduces the obvious way. Minutes,
  not a re-investigation.
- **`suspected`** — full re-derivation: reproduce or disprove the claimed cause before
  any fix.
- A `measured` entry whose anchors have drifted, or whose spot-check surprises you in
  any way, falls back to full re-derivation — and is re-tagged with what you find.

The reproduction runs where the cause was observed — the entry's provenance names the
stage. An owner-shell or CI-observed cause cannot be disproved from this session's
shell; a failed reproduction from a different environment downgrades the entry to
"could not reproduce here", never to a corrected cause.

When the cause does not hold where it was claimed to hold, correct the entry in place —
and the halt-2 skip lapses: a slice recorded OWNER-DECIDED on that cause goes back to
the owner with what is actually true, and is re-scoped on the answer.

**An entry whose fix deletes a record-shaped artifact adds one check:** the deletion
rule's contract-and-specs search (`spec/SDLC.md`, *Product contract*) runs before the
slice is scoped — a hit is a spec conflict (halt 3), not a cleanup.

**The same rule covers an `estimated` number this slice implements.** If the slice
builds to a decision in the phase spec whose number is tagged **estimated**, derive it
before starting: run the count, the query, or the measurement the plan could not take
yet. A derived number that differs from the ratified one goes back to the owner
**inside this halt** — a scope question, not a new halt, and it un-skips the
OWNER-DECIDED shortcut above. Never absorb the difference quietly — present it as its
own numbered, marked decision (`Decision 2: the derived value differs — keep the
ratified number or adopt the derived one?`), with both numbers and the derivation.
When the derivation confirms the number, re-tag the decision **measured** in the spec
with what you ran.

**The same rule covers a ratified *method* this slice implements through.** Where the
phase spec ratified not only an outcome but *how* it would be established — a
byte-diff, a named probe, a specific comparison — the slice owes that method, or an
explicit substitution presented here as a numbered decision with both: a different
route answers a different question even when it satisfies the same one.

The re-derivation is done when every marker has had its proportional check, every
`estimated` number the slice implements carries a recorded derivation, and every
ratified method it implements through has been run or explicitly substituted.

### 3. Ensure the branch

The rule, mode-independent: **slices accumulate on one arc branch until `/end-phase`;
only `/end-phase` opens a PR.** (A **draft** PR opened only so CI runs on the arc is
not that PR — `spec/SDLC.md` *Shape*.)

- Check for **any unmerged arc branch** (`git branch --no-merged <main>`), not just
  whether you are on the main branch. If one exists, this slice almost certainly
  belongs on it — check it out and `git pull`. A second branch mid-arc forfeits the
  single whole-arc review; start one only if the owner confirms this work is a
  separate arc or an urgent hotfix (`spec/SDLC.md` *Shape* defines its path).
- If the main branch has moved since the arc branched (a hotfix landed), merge it into
  the arc branch and re-run the gate (`spec/SDLC.md` *The gate*, against the recorded
  baseline; green in this session's shell, CI authoritative on any disagreement)
  before starting the slice.
- If there is no arc branch yet, create one off the up-to-date main branch:
  `feat/phase-NN-<slug>` (BUILD) or `chore/cleanup-<arc-theme>` (STABILIZATION — named
  for the **arc's theme**, not for this first slice).
- Never implement a slice directly on the main branch.
- **Record the slice's state and its base**, once the branch is settled and before any
  implementation begins: first `python .github/hooks/sdlc-state.py set slice --phase NN
  --slice Sn --by next-slice` (a project without that helper skips it and says so; a
  `paused` state is named in one line and replaced), then `python
  .github/hooks/sdlc-impact.py record-base`. It prints one line and does nothing on a
  project without an Understand Anything graph (`spec/SDLC.md`, *Architecture impact
  view*). A project whose `spec/SDLC.md` has no such section skips it and says so in
  the hand-back.

### 4. Enter the TDD loop

**First, the one assessment that can skip it — a docs-only slice.** When the phase
spec ratified this slice's test approach as `none` and the slice plans to touch no
production source beyond comments and layout and no test file, state that in one line,
citing the ratified approach, and make the edit without this loop: no
`spec/TESTING.md`, no TDD skill. Its RED record is the zero-form `RED: none — no
behavior batches this slice`, and `/end-slice` step 1 confirms the declaration against
everything the slice commits. Both conditions, or it is not docs-only. A comment- or
layout-only source edit stays docs-only only on the cosmetic classifier's word at
`/end-slice`, never on yours here — and only where `spec/SDLC.md` slice-loop step 4
carries that clause; without it any source file voids. **A docstring never does**: a
string literal the parser keeps, as Python's is, is code, so it is a
behavior-preserving production write made in this loop under the refactor licence
where the TDD guards are installed. A doc comment (Javadoc, JSDoc, C# `///`) is a
comment, except a TypeScript `@deprecated` tag, which reads real.

1. Read `spec/TESTING.md` — fresh, every time; do not rely on memory.
2. Invoke the TDD skill.
3. Implement the slice in small red–green–refactor cycles, one behavior at a time.
   **RED is observed, not assumed:** run each behavior's new test and watch it fail
   before writing the code, and record the observation **as it happens** — the exact
   test command, the failing test's line, the exit code — in a running record kept for
   `/end-slice`, which writes it into the slice commit body. An observed red cannot be
   reconstructed at close-out; a red never recorded reads later as a red never run.

   **A characterization test has no natural red, and "green on first run" is not
   evidence.** A test written against behavior that already exists passes immediately
   — and may be pinning nothing at all. Its red is **manufactured, and still
   observed**: assert the wrong value first (or break the behavior under test for one
   run), watch it fail *for the reason you expect*, then set the assertion to what the
   code actually does and watch it pass. Record it in the ordinary shape, marked —
   `RED: <command> — <test>:<line> — exit 1 (characterization: asserted <wrong value>
   first)` — never with the zero-form.

   **Run the cycle's own tests, not the suite.** The whole suite is `/end-slice`'s,
   once, on the tree it commits. A build that wants it earlier says why in one line.

   **Order a change that spans files so each edit leaves its file whole:** providers
   before consumers — the type member before the code that uses it, the export before
   its importer — and each file's change in one edit. Where the edit-time hook is
   installed (`spec/SDLC.md` *Records*), it checks every file as it lands, so a
   consumer written first is reported as broken until the provider exists. When
   provider and consumer are in **one** file, neither order avoids the block; where
   that recurs, the remedy is the recipe's opt-in half-way variant for the stack, whose
   offer and answer are a dated line in *Records* (no line: never offered, and
   `/sdlc-update` makes the offer).

   **Settle the hook's formatting demands on a test before running its red.** Where the
   TDD guards are installed, any test edit makes every earlier red stale — a
   formatting-only one too. Apply the hook's fix to the test first, then run the red;
   if a fix lands after it anyway, re-run the red before writing the code. A red you
   manufactured and then had to correct is the same case: the corrected test is run
   red again before the production write. **Format and test in separate calls**: a
   formatter chained onto the run makes it compound, and the guard counts only a
   single bare test command.

   **A library the slice needs that `spec/SDLC.md` *Approved libraries* does not list is
   an owner decision** — halt and ask before installing it, per item 4 below; on
   approval, add it to that list in the same commit as its first use.
4. A spec conflict or owner-facing design decision HALTS with a question — never resolve
   one silently. State it per the hand-back standard: plain English, the decision
   numbered and marked, options with a recommendation. **An answer that asks for more
   than this slice** — a changed decision or behavior, work beyond its exit criteria —
   is not built here: record it and write it as a slice row (`spec/SDLC.md`, *Owner
   halt points*, *A halt that sends work back*), then finish what the slice still owes.

### 5. Finish

When the slice's exit criteria are met, tell the owner the slice is ready for close-out
— an executive summary per the hand-back standard: what the slice now does, in plain
English — **and stop there. Do not run `/end-slice`; the owner runs it.** Close-out
commits and pushes without asking, so this hand-back is the owner's one moment to look
at the work before it lands on the arc branch.

**Quote the architecture impact preview in that hand-back**, where the project has one:
run `python .github/hooks/sdlc-impact.py slice` and paste the block it prints. Quote
it, never paraphrase it — the selection is mechanical, and a summary of it is an
opinion about the footprint. It is a comprehension aid, not verification, and never
gates the hand-back: `UNAVAILABLE` is stated in one line, and `ERROR` is worth a
Kit-friction line at close-out.

## Notes

- One slice per session. If the confirmed slice turns out to hide two behaviors, finish
  the first, note the second in PROJECT_INDEX via `/end-slice`, and take it next session.
- If PROJECT_INDEX and the phase spec disagree about what is next, PROJECT_INDEX is newer
  — trust it, and fix the spec as part of the slice's docs commit.
