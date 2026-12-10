# MEMORY

- 2026-12-10: Started tldr 0.1.7 layout change — design `docs/superpowers/design/2026-12-10-tldr-layout.md`, plan `docs/superpowers/plans/2026-12-10-tldr-layout.md`, branch `feature/tldr-layout` in worktree `.worktrees/tldr-layout` (from synced `develop`). Owner directive: the tldr answer layout becomes one-word lead, then table/ASCII, then a longer answer still within the ten-second read; released as skill 0.1.7 and plugin v0.2.2.
  - [x] 1. SKILL.md edit (points 1 and 4, version 0.1.7)
  - [ ] 2. Refresh copy installs (adjusted: `.agents/` is gitignored and lives only in the main checkout — refreshed in the release phase after the merge)
  - [ ] 3. Plugin release carrier v0.2.2
  - [ ] 4. Review, merge, release, install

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
