# asdstv100 — tldr by default — design

## TL;DR

Decided the v0.2.1 nudge line: every substantive reply defaults to the tldr presentation, as the owner's standing instruction.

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

Date: 2026-12-10. Status: directed by the owner ("i want it always answer me in tldr by default, so we gonna do it with plugin"). Amends `2026-12-10-asdstv100-plugin.md` D4 ("nudge text unchanged") and the decision-log entry that rejected a tldr-first nudge.

## Intent and why

The owner wants every reply to default to the tldr presentation. The delivery mechanism is the plugin's nudge — the owner's standing instruction, injected on every request — rather than AGENTS.md, keeping the preference versioned and shipped with the plugin (release `v0.2.1`).

## The change

One sentence added to `BOOTSTRAP_BODY`, in the nudge's encouragement voice, placed after the skill list:

> Default presentation: prefer $tldr on every substantive reply — answer first, one compact table or sketch, short caveats after; expand beyond it only when the user asks for detail or the meaning requires it.

Everything else is untouched: marker scheme, signature, hook surface, guards, cache, skill registration. The line contains no `MUST` (the encouragement-not-enforcement test enforces that) and no enforcement language.

## Reconciling with the tldr skill's contract

The `tldr` skill states it does not fire uninvited on simple answers. The nudge line is the owner's standing instruction and overrides that default for their sessions; when `tldr` fires, its own rules govern the format (answer first, table or sketch, caveats after, no meaning loss). The skill file is unchanged.

## Versioning and install

`package.json` version `0.2.1`; README spec examples move to `#v0.2.1`; release: merge → `main` fast-forward → tag `v0.2.1` → push → global config pin updated to `#v0.2.1` → live verification that the loaded copy carries the new nudge.

## Verification

- New test: the bootstrap requests the tldr default (fails before the change).
- All 26 prior tests keep passing (no `MUST`, markers, composition line, cache stability).
- Battery + standalone harness.
- Live check: the git-installed copy's file content contains the new line.

## Decision log

- D1 — Nudge line, not a skill change. Alternatives: edit the `tldr` skill's trigger contract (breaks its meaning-preservation design and affects other contexts), AGENTS.md line (unversioned from the plugin; the owner chose the plugin). Chosen: owner preference rides the versioned plugin.
- D2 — "prefer … on every substantive reply", with an explicit expansion clause. Alternative: unconditional tldr on every message including trivial ones. Chosen: simple factual answers gain nothing from a table; the owner's intent is the presentation default, not a straitjacket.
- D3 — Release as `v0.2.1` (patch: text-only change in injected content).
