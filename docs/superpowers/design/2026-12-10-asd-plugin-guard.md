# ASD skills plugin — marker guard fix — design

## TL;DR

Decided the signature-based re-injection guard, after the parity audit found the `system[0]` guard could never fire.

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

Date: 2026-12-10. Status: directed by the owner after the superpowers parity audit ("yes"). Companion to `2026-12-10-asd-plugin-shapes.md`.

## Intent and why

The parity audit (clone of `obra/superpowers` at `22f0b46`, the commit behind the installed `v7.0.2`) found one genuine mismatch: our re-injection guard checks only `system[0]` for the marker pair, but the plugin appends its nudge at the **end** of `system` — so the guard can never detect our own nudge. Superpowers' guard matches the injected content's own signature at the injected position, and their test proves it by re-delivering the same event object; our "marker-idempotent" test encodes a pre-marked `system[0]`, a position that never occurs, so the test passed while the property was unguarded.

Measured live with a debug plugin: the host rebuilds `system` per request (`systemLen` constant across turns of one session; `markerParts=1` with our plugin loaded), so no accumulation occurs today. The defect is latent: if the host ever re-delivers `system` arrays, we would double-inject silently, one nudge per request.

## Goals, non-goals

- Goal: the guard detects our own bootstrap anywhere in the `system` array by matching its exact signature; tests pin re-delivery idempotence at the real position, quoted-marker tolerance, callback identity across shapes, and per-shape registration containment (folding in the two Minors the shapes review deferred).
- Non-goals: no change to the nudge text, hook surface, cache, child-skip, entry guard, or install; no new dependencies.
- Anti-goal: matching on the generic marker pair alone — an `AGENTS.md` that quotes `<extremely_important>` … `</extremely_important>` inside one system part must not suppress the nudge.

## Design

- New constant `BOOTSTRAP_SIGNATURE` = `MARKER_OPEN` + newline + the first line of `BOOTSTRAP_BODY` (derived, not duplicated). This mirrors superpowers' `#2197` fix: match the bootstrap's own first line, not a generic tag.
- Guard: scan **all** parts; skip only when some part's text `startsWith(BOOTSTRAP_SIGNATURE)`. Quoted markers mid-text no longer match; our appended nudge does.
- Tests added before the fix (red where they can fail):
  1. re-delivered same `system` array → exactly one nudge (fails today: two),
  2. a `system[0]` part containing both markers mid-text does not block injection (fails today),
  3. the three hooks resolve to the same function object (passes now — contract pin, from the shapes review),
  4. a hook that rejects only `context` still leaves `compaction` and `generate` registered (passes now — contract pin, from the hardening review).

## Verification

- `node --test tests/plugin_smoke.test.mjs` all pass; `node --check` silent.
- Full battery with `check_install.py` last and the evidence file restored afterwards.
- Live rig re-run: with the fixed plugin and the debug counter, `markerParts=1` and constant `systemLen` across turns of one session.

## Decision log

- D1 — Signature = marker + first body line, derived from `BOOTSTRAP_BODY`. Alternative: full-body comparison. Chosen: stable, precise, cheap; full-body equality is stricter than needed.
- D2 — Scan all parts, not the last only. The host may legitimately insert parts after ours in later releases; position-independence is the robust invariant.
