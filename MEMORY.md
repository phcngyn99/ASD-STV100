# MEMORY

- 2026-12-10: Started asdstv100 plugin rename + skill registration — design `docs/superpowers/design/2026-12-10-asdstv100-plugin.md`, plan `docs/superpowers/plans/2026-12-10-asdstv100-plugin.md`, branch `feature/asdstv100-plugin` in worktree `.worktrees/asdstv100-plugin` (from synced `develop`). Owner directives: rename to asdstv100, plugin registers all four skills (superpowers pattern), fix the failed /plugin rows (ashleycode file-path entries), release v0.2.0 and install globally.
  - [x] 1. Mechanical rename (package, file, id, imports, CI, README)
  - [x] 2. Skill registration tests, TDD
  - [x] 3. Implement registration (collectSkills + contained transform)
  - [x] 4. Docs
  - [x] 5. Battery + harness
  - [ ] 6. Release v0.2.0 + global install (config: asdstv100 pinned; ashleycode trio as directory) — after merge and gate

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
