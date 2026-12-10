# MEMORY

- 2026-12-10: Started CI + GitHub releases workflow — design at `docs/superpowers/design/2026-12-10-ci-release.md`, plan at `docs/superpowers/plans/2026-12-10-ci-release.md`, branch `feature/ci-release` in worktree `.worktrees/ci-release` (from synced `develop`).
  - [x] 1. Privacy gate script, TDD (`scripts/check_privacy.py`)
  - [x] 2. CI workflow (`.github/workflows/ci.yml`)
  - [x] 3. Release workflow (`.github/workflows/release.yml`)
  - [x] 4. Docs (README section, decisions entry)
  - [x] 5. Verify battery + CI green + rc-tag release exercise + merge

- 2026-12-10: Started ASD skills plugin for OpenCode — design `docs/superpowers/design/2026-12-10-asd-plugin.md`, plan `docs/superpowers/plans/2026-12-10-asd-plugin.md`, branch `feature/asd-plugin` in `.worktrees/asd-plugin`.
  - [ ] 1. Plugin file + package, TDD smoke test
  - [ ] 2. Install in opencode.jsonc, push, CI green, live verify
  - [ ] 3. Docs (README, design.md, decisions.md)
  - [ ] 4. Merge and push
