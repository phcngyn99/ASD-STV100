# MEMORY

- 2026-12-10: Started ASD plugin hardening — design `docs/superpowers/design/2026-12-10-asd-plugin-hardening.md`, plan `docs/superpowers/plans/2026-12-10-asd-plugin-hardening.md`, branch `feature/asd-plugin-hardening` in worktree `.worktrees/asd-plugin-hardening` (from synced `develop`). Motivation: the unguarded `setup()` plus the unpinned global install contributed to an OpenCode breakage that needed a fresh install; harden to the superpowers standard.
  - [x] 1. Guard-path + callback-contract tests, TDD (`tests/plugin_smoke.test.mjs`)
  - [x] 2. Entry guard, contained registration, client-surface validation in `.opencode/plugins/asd-skills.js`
  - [ ] 3. Run the mjs suite in CI (`.github/workflows/ci.yml`)
  - [ ] 4. README: standalone-harness safe iteration note
  - [ ] 5. Full battery + standalone live check + merge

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
