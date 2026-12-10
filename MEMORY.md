# MEMORY

- 2026-12-10: Started docs tldr+vfc treatment — design `docs/superpowers/design/2026-12-10-docs-tldr-vfc.md`, plan `docs/superpowers/plans/2026-12-10-docs-tldr-vfc.md`, branch `feature/docs-tldr-vfc` in worktree `.worktrees/docs-tldr-vfc` (from synced `develop`). Owner directive: all docs lead with tldr blocks and vfc structure; additive, zero facts removed.
  - [x] 1. README quick-facts lead
  - [x] 2. design.md + decisions.md leads
  - [x] 3. acceptance.md + research.md + vfc.md leads + plugin field guide
  - [ ] 4. Seven dated records + chain table
  - [ ] 5. Battery + pattern check
  - [ ] 6. Review, merge, archive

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
