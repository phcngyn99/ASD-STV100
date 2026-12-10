# ASD skills plugin — all request shapes — design

## TL;DR

Decided registering the nudge on all three request shapes, closing the prompt-cache divergence (superpowers #2391).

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

Date: 2026-12-10. Status: directed by the owner ("do our plugin the same as the superpowers one"), informed by the hardening session. Companion to `2026-12-10-asd-plugin-hardening.md`, whose guards this change keeps unchanged.

## Intent and why

The hardening change made `setup()` unthrowable, but the plugin still registers its nudge on the `context` hook only. The superpowers plugin registers the same injection on `context`, `compaction`, and `generate`, and its source records why (issue #2391): OpenCode's built-in plugins register on all three request shapes, and a plugin that skips one leaves that request's prompt diverging from the cached prefix at exactly the injected position — forcing a cold re-prefill of the session on the largest request of its life (compaction is typically the largest). The owner directed closing this gap.

This reverses the first design's anti-goal "re-injection after compaction". That decision was made before the #2391 mechanism was understood; the owner re-decided it with the mechanism in view. The nudge stays a bounded ~200–400 token prefix, so the token cost per compaction request is bounded by the same number.

## Evidence (host source, dev branch, read 2026-12-10)

- `packages/plugin/src/effect/session.ts`: `SessionCompaction extends SessionContext`, `SessionGenerate extends SessionContext`, and `SessionContext extends SessionRequest` — every request hook carries the same mutable `system: Array<SystemPart>` plus `messages`. Injecting into `system` produces an identical prefix across all three shapes.
- `packages/core/src/plugin/hooks.ts`: `MESSAGE_HOOKS = { context, compaction, generate, title }`. The `title` hook is an auxiliary request; superpowers does not hook it and this design does not either.
- The plugin's callback already reads `output?.system ?? input?.system` and returns when `system` is not an array, so a shape variance degrades to a no-op rather than a wrong injection.

## Design

- Extract the existing contained callback into one `inject` function inside `setup()`; register it on all three hook names in a loop, each registration individually wrapped in `try/catch` (a rejecting `compaction` registration must not prevent the `generate` registration). One `console.error("[asd-skills] hook registration failed (<name>) …")` line per failed registration; the plugin stays inert for that shape only.
- The callback body is unchanged: marker guard, child-session skip, single append, fail-open. `title` is not registered.
- Tests: the healthy-host registration test becomes "registers exactly `context`, `compaction`, `generate`" and a per-shape behavior check proves the `compaction`-registered callback injects and is marker-idempotent (same callback, same contract).

## Verification

- `node --test tests/plugin_smoke.test.mjs` — all tests pass, including the new shape assertions.
- Full battery (privacy, unittest, validate, install scenarios) with the evidence file restored afterwards — `check_install.py` run from a worktree leaves local paths in `evaluation/results/installation.json` (known issue, follow-up pending).
- Standalone live check: one `loading plugin` line for the copy, no plugin errors.

## Decision log

- D1 — Same callback object for all three shapes (superpowers' pattern); not three callbacks. Keeps the marker guard and cache semantics trivially identical.
- D2 — Per-registration `try/catch` with the hook name in the log. Alternative: one try around the loop. Chosen so one rejecting shape cannot take down the other two.
- D3 — No `title` hook. Matches superpowers; a title request does not need the nudge and the prefix argument does not apply across different prompt content.
