# MEMORY archive

- 2026-12-10: Started ASD plugin hardening — design `docs/superpowers/design/2026-12-10-asd-plugin-hardening.md`, plan `docs/superpowers/plans/2026-12-10-asd-plugin-hardening.md`, branch `feature/asd-plugin-hardening` in worktree `.worktrees/asd-plugin-hardening` (from synced `develop`). Motivation: the unguarded `setup()` plus the unpinned global install contributed to an OpenCode breakage that needed a fresh install; harden to the superpowers standard.
  - [x] 1. Guard-path + callback-contract tests, TDD (`tests/plugin_smoke.test.mjs`)
  - [x] 2. Entry guard, contained registration, client-surface validation in `.opencode/plugins/asd-skills.js`
  - [x] 3. Run the mjs suite in CI (`.github/workflows/ci.yml`)
  - [x] 4. README: standalone-harness safe iteration note
  - [x] 5. Full battery + standalone live check + merge
- 2026-12-10: Started ASD plugin request-shapes alignment — design `docs/superpowers/design/2026-12-10-asd-plugin-shapes.md`, plan `docs/superpowers/plans/2026-12-10-asd-plugin-shapes.md`, branch `feature/asd-plugin-shapes` in worktree `.worktrees/asd-plugin-shapes` (from synced `develop`). Goal: register the nudge on context, compaction and generate like superpowers, so the cached prompt prefix never diverges (#2391).
  - [x] 1. Shape tests, TDD (`tests/plugin_smoke.test.mjs`)
  - [x] 2. Register on all three shapes in `.opencode/plugins/asd-skills.js`
  - [x] 3. Full battery + standalone live check + merge
