# asdstv100 plugin — rename + skill registration — design

## TL;DR

Decided the rename to `asdstv100` and host-side registration of all four skills (the superpowers pattern), reversing the original registration non-goal.

### Plugin record chain

| Record | Decision | Status |
| --- | --- | --- |
| `2026-12-10-asd-plugin` | `asd-skills`: nudge-only, `context` hook, no registration | Superseded by `asdstv100` |
| `2026-12-10-asd-plugin-hardening` | `setup()` can never throw: entry guard, contained registration, client validation | Active |
| `2026-12-10-asd-plugin-shapes` | Register the nudge on `context`, `compaction`, `generate` | Active |
| `2026-12-10-asd-plugin-guard` | Signature-based re-injection guard scanning all of `system` | Active |
| `2026-12-10-asdstv100-plugin` | Rename to `asdstv100` v0.2.0; register all four skills | Active |
| `2026-12-10-asdstv100-tldr-default` | v0.2.1: every substantive reply defaults to the tldr presentation | Active |
| `2026-12-10-docs-tldr-vfc` | All docs lead with tldr blocks and vfc structure | This record |

Caveat: bodies below are preserved verbatim; this block only leads them.

Date: 2026-12-10. Status: directed by the owner. Supersedes two recorded decisions of `2026-12-10-asd-plugin.md` (name and registration non-goal) and completes the superpowers-parity program.

## Intent and why

Three owner directives:

1. **Fix the `/plugin` failed rows "just like superpowers".** The server API shows every plugin `active`; the failed-looking rows are (a) the three ashleycode entries configured as file paths, which emit `WARN "configured plugin path must be a directory"` at every reconciliation, and (b) the `ashley-standards` MCP server whose `ASHLEY_STANDARDS_MCP_URL` is unset. The plugin-side fix is (a): configure the directory, the way a superpowers-style local plugin is configured.
2. **Rename the plugin to `asdstv100`** (owner-confirmed choice; matches the repository name).
3. **The plugin comes with all of our skills** — register `asd-ste100`, `asd-stv100`, `tldr`, `vfc` via `ctx.skill.transform`, the superpowers pattern — so the skills exist in every project, not only where copies were installed. Combined with the existing nudge this is the owner's target: the agent always speaks with the skills' style, in any project.

This reverses the first design's non-goal "skill registration by the plugin" and its name. Evidence for safety: the host's `Skill` service `editor.add` is a plain `Map.set` — a duplicate id **overwrites silently** (`packages/core/src/skill.ts`, read 2026-12-10), so registering ids that also exist as `.agents/skills/` copies cannot throw or duplicate; last writer wins. The `.agents/skills/` copies stay for the other hosts (codex, Claude Code).

## Goals, non-goals

- Goals: rename package, id, plugin file and log prefix to `asdstv100`; register the four skills from the repo's `skills/` directory with superpowers' containment discipline; config fix for the ashleycode trio (applied at install time, not in this repo); docs updated; release as `v0.2.0` and reinstall globally under the new pinned spec.
- Non-goals: no nudge-text change (it already points at all four skills and matches their own trigger contracts — `tldr` itself says it does not fire unless the user asks for brevity; "prioritize tldr" is served by the skills always being present); no removal of `.agents/skills/` copies; no change to guards, cache, hook surface; no V1 export.
- Anti-goal: matching on generic markers for skills; registering skills from any directory other than the package's own `skills/`.

## Design

- **Rename (mechanical commit):** `package.json` name `asdstv100`, version `0.2.0`, `main` `.opencode/plugins/asdstv100.js`; plugin file renamed; `plugin.id` `'asdstv100'`; log prefix `[asdstv100]`; test import path; README spec references; the CI `node --check` path.
- **Skill collection:** exported `collectSkills(skillsDir)` (pure, testable) scanning `<skillsDir>/<dir>/SKILL.md`, parsing minimal frontmatter (name, description) with the same dependency-free approach superpowers uses, stripping frontmatter from `content`, returning `{ id, name, description, path, content }` entries — the host's `Skill.Info` shape (`path` field, post-2.0.4). `skillsDir` resolves from the plugin file's `__dirname`: `../../skills` — correct for both the repo checkout and the git-installed cache copy.
- **Registration:** in `setup()`, a separately guarded block: entry check `ctx.skill && typeof ctx.skill.transform === 'function'`; one `transform` call whose callback loops `draft.add` with per-skill `try/catch` and one `[asdstv100] skill "<id>" rejected` log per rejection — the superpowers lesson that a throw escaping the callback escalates to a whole-plugin hard-disable. The session-hook block keeps its own guard, so a missing skill domain disables registration but never the nudge (more granular than superpowers' single guard; same containment family).
- **Registration vs copies:** no dedupe logic. Overwrite semantics are the host's; content is identical either way.
- **Config fix (install-time):** global `plugins` replaces the three `./plugin/<file>` entries with `"./plugin"` (the directory holds exactly those three files), eliminating the directory warnings; the `asd-skills` entry is replaced by `asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.2.0`.

## Verification

- Tests: `collectSkills` against a temp fixture (a well-formed skill and a malformed one — the malformed is skipped without throwing); registration containment (an editor whose `add` throws for one skill still receives the others); extended entry-guard cases (`ctx.skill` missing → no throw, hooks still registered; `ctx.session` missing → no throw); plugin identity `asdstv100`.
- Battery + standalone harness on the renamed file; live rig unchanged.
- Install: after push + tag, `opencode plugin list` shows `asdstv100` at the tag; log shows clean loads; the `/plugin` failed rows disappear.

## Assumptions

- The `skills/` directory ships inside the git-installed package (the whole repo is the package), so the global copy can register the skills from its cache path. Verified by the install check reading the cache layout.
- `draft.add` accepts a plain object decoded against `Skill.Info` — the shape superpowers ships today.

## Decision log

- D1 — Name `asdstv100` (owner-confirmed via options).
- D2 — Separate guarded blocks for skills and session hooks. Alternative: superpowers' single all-or-nothing guard. Chosen: one missing domain must not disable the other capability.
- D3 — No dedupe against `.agents/skills/`; rely on the host's overwrite. Alternative: register only missing ids (the originally rejected hybrid). Chosen: simpler, and overwrite is proven safe by the host source.
- D4 — Nudge text unchanged.
