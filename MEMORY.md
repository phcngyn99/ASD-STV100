# MEMORY

- 2026-12-10: Started tldr 0.1.8 bare-word lead — design `docs/superpowers/design/2026-12-10-tldr-lead.md`, plan `docs/superpowers/plans/2026-12-10-tldr-lead.md`, branch `feature/tldr-lead` in worktree `.worktrees/tldr-lead` (from synced `develop`). Owner directive after the live test: the tldr first line must be the single word alone; released as skill 0.1.8 and plugin v0.2.3.
  - [x] 1. SKILL.md edit (0.1.8, owner amendment: longer answer is bullets)
  - [x] 2. Plugin release carrier v0.2.3
  - [ ] 3. Review, merge, release, install, live re-test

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
