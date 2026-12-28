# Deferred backlog

Review findings and small follow-ups deferred at `/end-slice` and `/end-phase`. Every
entry here is open unless its line carries a closing marker; closed entries retire to
`spec/PROJECT_INDEX_HISTORY.md` at the phase close. This is a menu, not a mandate — a
big enough pile becomes a cleanup slice by owner decision at the next phase boundary,
where `/end-phase` presents it.

**Who reads it.** `/plan-phase`, `/end-phase` and `/sdlc-retro` read the file. A slice
working an entry reads that entry by number, by search. `/end-slice` appends to it and
searches it, and never loads it.

**An entry starts on a line of its own with its number, a full stop and a space** —
`12. ` at the start of the line, no bullet before it. Its detail may run on below it,
indented, up to the next entry or heading. The close-outs' `docs-check` reads that
prefix to count the open entries and report a number used twice, so an entry written
any other way is not counted. After the number: what, where, why
deferred; the cause marked **measured** (reproduced or observed) or **suspected**
(inferred); and where it came from, e.g. `(slice review, 2026-07-19)` or
`(whole-arc review, PR #2)`. Provenance is what makes the pile triageable months later.
Evidence and detail belong in the phase spec the entry came from.

**A new entry's number is the next integer above the highest in this file and
`spec/PROJECT_INDEX_HISTORY.md` together**, read at the moment of the append — never
carried from earlier in a session and never inferred from the entry count. `/end-slice` takes it from
the `highest id` its checker prints for the slice commit; by hand, search the history
file for its highest number and do not load it. The highest entry retiring would
otherwise hand its number to the next append.

**A number used twice is fixed by renumbering the later-provenance entry**, to the next
integer by the rule above, and the entry carries its old number in its own text:
`251. (was 37) …`. No line is left at the old number: any line starting `37. ` is an
entry, so the number would still be used twice and the collision would never clear. A
search for the old number finds the `(was 37)`.

**An entry closes on its numbered line:** `— done (<fix commit>)` or
`— dropped (owner, <date>)`, at the end of that line however far the entry wraps. An
entry without one of those there never retires; `docs-check` reads `MISPLACED` for a
marker it finds on a continuation line instead. A
half-delivered entry is split: the delivered part is marked done, and the remainder
opens as a new numbered entry whose provenance names the one it came from.

## Entries

