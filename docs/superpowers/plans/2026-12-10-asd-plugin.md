# Plan: ASD skills plugin for OpenCode

Design: `docs/superpowers/design/2026-12-10-asd-plugin.md` (same date). Branch: `feature/asd-plugin` from `develop`.

## Task 1 — Plugin file and package (TDD where testable)

1. Write `tests/plugin_smoke.test.mjs` first: it imports the bootstrap builder from `.opencode/plugins/asd-skills.js` and asserts the output names all four skills, states the composition rule, contains the marker pair exactly once at the boundaries, and is cache-stable (two builds return the same string). Run `node --test tests/plugin_smoke.test.mjs` → must fail (module missing).
2. Implement `.opencode/plugins/asd-skills.js` (pure JS, zero deps): module-level cached bootstrap builder, `{ id: "asd-skills", async setup(ctx) }` registering a `context` hook that pushes the bootstrap into `system` when not present, child-session skip via `parentID`, fail-open error handling. Root `package.json`: `{ "name": "asd-skills", "version": "0.1.0", "private": true, "type": "module", "main": ".opencode/plugins/asd-skills.js" }`.
3. `node --check .opencode/plugins/asd-skills.js` passes; the smoke test passes; `python3 -m unittest discover -s tests` still OK; `python3 scripts/check_privacy.py` clean.

## Task 2 — Install and verify live

1. Append `"asd-skills@git+https://github.com/phcngyn99/ASD-STV100.git"` to `plugins` in `~/.config/opencode/opencode.jsonc` only after the branch is pushed (the plugin must exist on the remote).
2. Push the branch; wait for CI; confirm `verify` green via the GitHub API.
3. Fresh `opencode run` session: confirm the plugin loads (log or behavior) and that a request touching the skills' territory gets the nudge applied. Also confirm no duplicate skill ids appear.

## Task 3 — Docs and evidence

1. README: plugin install paragraph (OpenCode users add the git plugin; other hosts keep using the skill-copy commands). `docs/design.md`: note the encouragement layer. `docs/decisions.md`: entry referencing the design doc.
2. Refresh `evaluation/results/installation.json` only if install scenarios change (they do not — the plugin is not a skill package).
3. Commit each task separately; flip the matching `MEMORY.md` step in the same action.

## Task 4 — Merge and push

Fetch latest `develop`, merge the feature branch (conflicts resolve here), merge `develop` into `main`, push both. The global `AGENTS.md` reply-style default already covers presentation; no change there.

## Boundaries

- No registry publication; no changes to the four packages' SKILL.md or references; the plugin must stay dependency-free and privacy-clean; every claim of done needs observed command output.
