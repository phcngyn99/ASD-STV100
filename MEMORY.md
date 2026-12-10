# MEMORY

- 2026-12-10: Started asdstv100 tldr-default nudge — design `docs/superpowers/design/2026-12-10-asdstv100-tldr-default.md`, plan `docs/superpowers/plans/2026-12-10-asdstv100-tldr-default.md`, branch `feature/asdstv100-tldr-default` in worktree `.worktrees/asdstv100-tldr-default` (from synced `develop`). Owner directive: every substantive reply defaults to the tldr presentation, delivered through the nudge; release v0.2.1 and update the global pin.
  - [x] 1. Content test, TDD
  - [x] 2. Nudge text
  - [x] 3. Version 0.2.1 + docs
  - [x] 4. Battery + harness
  - [ ] 5. Release v0.2.1 + install (global pin update) — after merge and gate

- 2026-12-10: Started CI + GitHub releases workflow — design at `docs/superpowers/design/2026-12-10-ci-release.md`, plan at `docs/superpowers/plans/2026-12-10-ci-release.md`, branch `feature/ci-release` in worktree `.worktrees/ci-release` (from synced `develop`).
  - [x] 1. Privacy gate script, TDD (`scripts/check_privacy.py`)
  - [x] 2. CI workflow (`.github/workflows/ci.yml`)
  - [x] 3. Release workflow (`.github/workflows/release.yml`)
  - [x] 4. Docs (README section, decisions entry)
  - [x] 5. Verify battery + CI green + rc-tag release exercise + merge

- 2026-12-10: Started ASD skills plugin for OpenCode — design `docs/superpowers/design/2026-12-10-asd-plugin.md`, plan `docs/superpowers/plans/2026-12-10-asd-plugin.md`, branch `feature/asd-plugin` in `.worktrees/asd-plugin`.
  - [x] 1. Plugin file + package, TDD smoke test
  - [x] 2. Install in opencode.jsonc, push, CI green, live verify
  - [x] 3. Docs (README, design.md, decisions.md)
  - [x] 4. Merge and push
