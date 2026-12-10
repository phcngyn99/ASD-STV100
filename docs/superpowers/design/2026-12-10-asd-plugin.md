# ASD skills plugin for OpenCode — design

## TL;DR

Decided the original `asd-skills` plugin: nudge-only, `context` hook, no skill registration, project-local install — every one of those choices later superseded; kept as the provenance record.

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

Date: 2026-12-10. Status: approved by the owner in conversation (Approach A, compact nudge).

## Intent and why

The four skill packages in this repository (`asd-ste100`, `asd-stv100`, `tldr`, `vfc`) are installed as copy snapshots in `.agents/skills/`. OpenCode discovers them, but nothing reminds the model per turn that they exist and when each applies — the gap the superpowers project solved with a plugin `context` hook (verified in the opengoal session: copy-style install left the bootstrap hook unfired). This plugin adds that encouragement layer for OpenCode. Codex comes later through its own mechanism.

## Goals, non-goals, anti-goals

- Goal: every OpenCode request carries a compact pointer to the four skills — what each is for, how they compose, how to invoke — so the model checks for a matching skill before answering.
- Non-goals: skill registration by the plugin (copies in `.agents/skills/` stay the discovery path, and they also serve other hosts); codex support; automatic language switching; any enforcement beyond encouragement.
- Anti-goals: re-injection after compaction; injection into subagent child sessions; token bloat (the nudge must stay an order of magnitude smaller than the skills it points to).

## Approaches considered

1. **Nudge-only plugin (chosen).** The plugin registers nothing and injects a compact bootstrap via the `context` hook. Trade-off: the nudge's skill list is maintained by hand — buys zero duplication with `.agents/skills/`, keeps the multi-host story intact, and costs roughly 200–400 tokens per request prefix.
2. **Full registration (rejected).** Plugin registers all four skills via `ctx.skill.transform` like superpowers does. Rejected: duplicate registration against `.agents/skills/` (OpenCode reads both), and removing the copies would break codex and Claude Code installs.
3. **Hybrid conditional registration (rejected).** Registers only missing ids. Rejected: complexity solving a problem approach 1 does not have.

## Design

- **Package shape:** a root-level `package.json` (`name: asd-skills`, `main: .opencode/plugins/asd-skills.js`, `private: true`) plus the plugin file. Pure JavaScript, zero dependencies, dual-load compatible with the superpowers pattern (default export `{ id, setup }` for V2; `NodeJSScript`-style named export path is out of scope since this repo targets OpenCode v2.4.3 only).
- **Injection:** `ctx.session.hook("context", ...)` pushes one text part into `system`, marker-guarded (`<extremely_important>`-style opening plus an end marker, matched per session so a prompt quoting the marker is not mistaken for the bootstrap). Content cached at module level; errors fail open with a console warning, never breaking a session.
- **Child-session skip:** sessions with a `parentID` are subagent children; they get no bootstrap (verified mechanics from superpowers' plugin: parent session lookup via the client, cached per session).
- **Nudge content (compact, encourage-not-enforce):** the shared priority order in one line; the four skills with a one-line trigger each; the composition rules (one language rule-set per passage; `tldr`/`vfc` compose with the language skills when available, never require them; explicit output-language requests win); invocation via `$name`; the boundary sentence (grants no authority, follows higher-priority instructions). No skill bodies embedded — that is what keeps package updates independent of plugin releases.
- **Install:** `"asd-skills@git+https://github.com/phcngyn99/ASD-STV100.git"` appended to `plugins` in `~/.config/opencode/opencode.jsonc`. The repository `main` branch is the privacy-clean public face, so the plugin must contain no private markers (the existing `check_privacy.py` gate already enforces this repo-wide).

## Verification

- `node --check` on the plugin file; a small Node smoke test (`tests/plugin_smoke.test.mjs`) asserting the bootstrap builder output contains the four skill names, the composition line, and the marker pair, and that a second build is cache-stable.
- Live test: fresh `opencode run` session confirming the plugin loads and the nudge appears in the system parts; privacy gate stays clean; full existing battery unchanged.

## What is left to the builder

- Exact wording of the nudge text (within the content contract above).
- Whether the smoke test lives in `tests/` next to the Python suite or in `scripts/` (either is acceptable; CI must run it).
