# ASD skills plugin hardening — design

## TL;DR

Decided the four guards that make `setup()` unable to throw, after the first global install contributed to a host breakage.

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

Date: 2026-12-10. Status: agreed by the owner in conversation (harden to the superpowers standard). Companion to `2026-12-10-asd-plugin.md`, which it does not replace.

## Intent and why

The plugin shipped on 2026-12-10 worked, but the incident around its first global install
(`asd-skills@git+…`, unpinned) contributed to an OpenCode breakage the owner could only clear
with a fresh install. The pre-crash logs were rotated, so the exact original error is not
provable. What is provable:

- The superpowers plugin, installed the same way (pinned git spec, global config), never broke
  the host. Its source defends every error path on purpose.
- The committed asd-skills plugin contains one unguarded throw path: `setup()` calls
  `ctx.session.hook(...)` directly. If the host context shape differs (API drift, odd host
  state), the TypeError escapes `setup()`.
- Superpowers' own comment documents the stakes: one failing plugin can take down the whole V2
  plugin generation, "including provider/catalog plugins => no models in TUI".
- Measured on v2.4.3 with a standalone server: a module-load crash in a project plugin is
  contained (`WARN "failed to load plugin"`, server continues). Host containment is partial and
  version-dependent — not something a plugin should rely on.

## Goals, non-goals, anti-goals

- Goal: `setup()` cannot throw, whatever the host passes. Registration failures are logged and
  absorbed. The nudge contract (content, markers, child-session skip) is unchanged and now
  covered by tests.
- Non-goals: no compaction or `generate` hooks (the original design's anti-goal — no
  re-injection after compaction — stands; the prompt-cache divergence documented as superpowers
  #2391 is consciously accepted); no plugin-side skill registration; no codex support; no
  global-config install in this change.
- Anti-goals: relying on host containment instead of plugin containment; verbose logging on the
  happy path.

## Approaches considered

1. **Copy superpowers' setup defenses (chosen).** Entry guard + contained registration + client
   surface validation. Small, proven by the most battle-tested OpenCode plugin, testable in pure
   Node.
2. **Trust the host** (do nothing). Rejected: containment is version-dependent (measured WARN on
   2.4.3, documented takedown on 2.0.x), and the incident already cost a fresh install.
3. **Full superpowers parity** (V1 named export, three request shapes, skill registration).
   Rejected: YAGNI — this repo targets v2.4.3 only, and the original design deliberately keeps
   registration with `.agents/skills/`.

## Design

Four guards, in load order. The nudge text, marker scheme, cache and child-session skip are
unchanged.

- **G1 — entry guard.** First line of `setup()`:
  `if (!ctx || !ctx.session || typeof ctx.session.hook !== "function") return;`
  Mirrors superpowers: a host whose shape differs gets a silent no-op plugin, never a throw.
- **G2 — contained registration.** Wrap the `ctx.session.hook(...)` call in `try/catch`;
  on failure log one `console.error("[asd-skills] …")` line and return. Registration failure
  degrades to "no nudge", never to a broken host.
- **G3 — callback containment** (already present, kept): the hook callback body is wrapped;
  any error fails open with a console warning.
- **G4 — client surface validation.** `isChildSession` uses the client only when
  `client && typeof client.session?.get === "function"`; otherwise treat the session as
  top-level without caching. Mirrors superpowers' shape validation of host data.

Operational rules that come with this change (no code):

- The plugin stays **project-local** (`.opencode/plugins/`, discovered). No global-config git
  spec; if a global install is ever wanted, pin a tag or commit hash like superpowers does.
- Plugin changes are validated **before** the shared service sees them: copy to a throwaway
  directory and run
  `opencode run --standalone --print-logs "hi" 2>&1 | grep -iE "plugin|error|fail"`.
  `--standalone` runs a private server; a broken experiment cannot touch the shared service.
  The shared service watches the plugin file and hot-reloads saves, which is why in-place
  editing is the unsafe path.

## Verification

- Extended `tests/plugin_smoke.test.mjs`: guard paths (no context, missing `session`,
  `session.hook` not a function, rejecting `hook`), happy-path registration (called once with
  `"context"`), callback injection/idempotence/child-skip with fake hosts. Pure Node, runs in
  CI via the existing `python -m unittest discover`? No — the mjs suite runs under
  `node --test`; CI's Node step must run it. Confirm CI calls it (it does not today — the
  workflow only runs Python suites), so add a Node test step to `ci.yml` alongside the Python
  suite.
- `node --check .opencode/plugins/asd-skills.js`.
- Full baseline battery: privacy scan, Python suites, structural validation, install scenarios.
- Local live check through the standalone harness above; expect `loading plugin` for the file
  and no plugin error lines.

## Assumptions

- The `opencode` binary is available locally for the standalone harness; CI cannot run it, so
  the harness stays a documented local step, not a CI gate.
- `console.error` is an acceptable failure signal for a single-maintainer plugin (matches
  superpowers).

## Decision log

- D1 — Harden only the paths the plugin actually uses (G1–G4); no V1 export, no extra request
  shapes. Alternatives: full parity, do nothing. Chosen for YAGNI after the measured evidence.
- D2 — Entry guard returns silently, without logging, exactly like superpowers. A different
  host shape is a supported condition, not an error.
- D3 — Registration failure logs once and leaves the plugin inert. Alternative: throw.
  Chosen because the host escalates thrown setup errors.
- D4 — CI gains a Node step for the mjs smoke suite instead of moving the tests into Python.
  The plugin is JavaScript; its tests should run under Node's own runner.
