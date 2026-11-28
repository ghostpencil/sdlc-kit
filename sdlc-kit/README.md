# The Agentic SDLC Kit — bundle

This folder is the kit itself: a language-agnostic software development lifecycle for
AI-assisted development with Claude Code or GitHub Copilot CLI, delivered as prompt
files. There is no application code here and nothing to build.

Version: see `VERSION`. Full documentation, the field report, and the changelog live in
the kit's home repository: <https://github.com/ghostpencil/sdlc-kit>

---

## Install

Prerequisites: an agent CLI — Claude Code (CLI, desktop app, or IDE extension) or GitHub
Copilot CLI 1.0.63 or newer — plus `git`, and — for the verify and update scripts — a
POSIX shell with `sha256sum` (standard on Linux, `shasum -a 256` on macOS, Git Bash on
Windows). The edit-time hook additionally needs **either `python` or `node`** to read
its JSON payload; it ships both dialects and picks whichever it finds, and reports
loudly rather than passing quietly if it finds neither. That is unrelated to what your
project is written in.

1. Make sure this folder sits at the root of your project and is named `sdlc-kit` —
   `/sdlc-setup` looks for it by name.
2. Install `sdlc-setup` by hand. It is the only one: setup installs the other seven
   commands itself, but it cannot install its own entry point.
   - **Claude Code:** copy `commands/sdlc-setup.md` into your project's
     `.claude/commands/`.
   - **Copilot CLI:** write `.github/skills/sdlc-setup/SKILL.md` — a `---` block
     carrying `name: sdlc-setup` and a **quoted** one-line `description`, then one blank
     line, then `commands/sdlc-setup.md` byte-for-byte. Copilot reads no
     `.claude/commands/` and has no markdown slash commands. Keeping the body unchanged
     is what lets `/sdlc-update` recognize the file later; quoting the description is
     what stops an unquoted `: ` from making Copilot drop it silently.
     `reference/COPILOT.md` has the mapping for every other file.
3. Open your CLI in the project and run **`/sdlc-setup`** — on Copilot, confirm
   `/skills` lists it under *Project skills* first, since a frontmatter error is silent.

Setup auto-detects **New Project** mode (interview → scaffold → establish a green gate)
or **Existing Project** mode (analyze → propose → confirm → generate, merging and never
overwriting), instantiates every template, installs the daily commands and the six
skills (four vendored, two kit-written), and writes the edit-time gate hook.

After setup the daily loop is `/plan-phase` → `/next-slice` → `/end-slice` → `/end-phase`,
one slice per session, `/clear` between slices.

## What is in here

```
VERSION                  ← the kit version this bundle is
MANIFEST.sha256          ← checksums of every file below (see "Verifying" and "Updating")
commands/                ← installed into <project>/.claude/commands/
                           (Copilot CLI: .github/skills/<name>/SKILL.md)
skills/                  ← TDD skill set + the two kit-written passes
                           (diff-review, change-verify)
                           → <project>/.claude/skills/
                           (one directory per skill; both CLIs read that path)
templates/               ← instantiated into the project by /sdlc-setup; eleven are
                           copied verbatim instead (the explore agent profile, the TDD
                           guards' hook JSON, the gate hook's launcher JSON and the
                           skill-ledger hook JSON — all Copilot-side — plus the skill-ledger script (both
                           CLIs since 0.31.1), the close-out evidence checker,
                           the architecture-impact adapter, the cosmetic
                           classifier and the SDLC state helper, all four both CLIs, and
                           the product-contract seed →
                           spec/PRODUCT_CONTRACT.md and the backlog's file →
                           spec/BACKLOG.md, every adoption; none takes values)
reference/               ← consulted by /sdlc-setup; REVIEW_LENSES.md is also installed,
                           and /sdlc-update reads UPDATE_NOTES.md from its kit clone
LICENSE                  ← MIT
THIRD_PARTY_NOTICES.md   ← attributions for the vendored skills (MIT; python-pro's
                           redistribution status unverified — the notices say so)
```

`commands/`, `skills/`, the installed `reference/REVIEW_LENSES.md`, the Copilot
read-only sweep profile (`.github/agents/explore.agent.md`, a verbatim template
copy), and the
close-out evidence checker (`.github/hooks/sdlc-close-out.sh`, both CLIs, a verbatim
copy holding no project values), the architecture-impact adapter (`.github/hooks/sdlc-impact.py`,
both CLIs, verbatim), the cosmetic classifier (`.github/hooks/sdlc-cosmetic.py`,
both CLIs, verbatim) and the SDLC state helper (`.github/hooks/sdlc-state.py`, both
CLIs, verbatim) are **kit-owned**:
they track upstream and an update may overwrite them when they are unmodified. Everything else `/sdlc-setup` writes into your project
(`CLAUDE.md`, `spec/*.md`, the gate hook — `.github/hooks/sdlc-gate-claude.sh` +
its launcher block in `.claude/settings.json` on Claude Code,
`.github/hooks/sdlc-gate.sh` + `sdlc-gate.json` on Copilot CLI — the optional
TDD-ordering guards,
`.github/hooks/sdlc-tdd-guard.*`, and the optional skill-activation ledger hook,
`.github/hooks/sdlc-skill-ledger.sh` with its launcher — `sdlc-skill-ledger.json` on
Copilot, a settings block on Claude Code) is **project-owned** and is never
overwritten by an update — it holds your recorded gate baseline, owner decisions, and
gotchas. The trade-off is worth knowing: a fix to a hook script's template in a later
release reaches it only through `/sdlc-update`'s walk-through, which shows you the full
diff and offers to apply it — never by overwrite.

## Verifying this bundle

```bash
cd sdlc-kit && sha256sum -c MANIFEST.sha256      # shasum -a 256 -c on macOS
```

## Updating an already-adopted project

Run `/sdlc-update` in the adopted project (setup installs it alongside the daily
commands), or see the *Updating an adopted project* section of the home repository's
README — both state the same procedure. The short version: compare your installed
`.claude/commands/*.md` and `.claude/skills/*/SKILL.md` (plus `.github/skills/` and
`.github/agents/` on a Copilot CLI project, `.github/hooks/sdlc-close-out.sh` on
kits ≥ 0.20.0, `.github/hooks/sdlc-close-out.json` where the backstop offer of kits
0.22.0–0.37.1 was accepted (0.38.0 removes it), `.github/hooks/sdlc-impact.py` on kits ≥ 0.28.0,
`.github/hooks/sdlc-cosmetic.py` on kits ≥ 0.34.0, `.github/hooks/sdlc-state.py` on
kits ≥ 0.39.0, and `.claude/agents/*.md` on kits
0.6.0–0.9.0) against the
`MANIFEST.sha256` of the version you are currently
on (recorded in your `spec/SDLC.md`). Files that match are provably unmodified and safe
to overwrite; files that differ are yours to reconcile.
