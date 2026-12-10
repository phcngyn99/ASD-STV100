# tldr 0.1.7 — one-word lead layout — design

Date: 2026-12-10. Status: directed by the owner: the tldr answer layout becomes `short answer (one word)` → `table / ASCII` → `longer answer (still a ten-second read)`.

## Intent and why

The owner wants a verdict-first shape: when a question is decidable, the reply opens with exactly one word (yes, no, a number, a name), then the visual carries the parallel facts, then a longer answer — still inside the ten-second read — carries the nuance. The current contract leads with one or two sentences, then the visual, then caveats bullets; the owner's order is stricter and front-loads the verdict.

## The change (skills/tldr/SKILL.md, version 0.1.6 → 0.1.7)

- Point 1 of "Select and present" becomes: lead with a one-word answer — yes, no, a number, a name — whenever one word can carry the verdict; when no single word can answer, use the shortest phrase that does.
- Point 4 becomes an explicit fixed order: the one-word lead, then the compact table or labeled sketch (unchanged rules for size and content), then the longer answer — a short paragraph or up to three bullets that stays within the ten-second read and carries conditions, exceptions, caveats, or the next action. The visual never replaces the answer.
- Everything else unchanged: meaning preservation, exact-output rule, machine-readable requests, no decorative tables, the conflict/complete-alternative machinery, language rules, ten-second target.

## Meaning preservation

Nothing is dropped: the caveats move from "after the visual" bullets into the longer answer's scope; the ~30-word editorial budget (point 3) now governs that longer answer. When one word would mislead (a question that is not decidable), the shortest-phrase fallback keeps negation, quantities, and uncertainty intact.

## Rollout

- `skills/tldr/SKILL.md` edited; version `0.1.7`.
- `.agents/skills/` copies refreshed with the documented install command (they are snapshots; this repo's OpenCode sessions and other hosts read them).
- The OpenCode plugin ships `skills/`, so the globally registered `tldr` updates through a plugin release: `package.json` `0.2.1` → `0.2.2`, tag `v0.2.2`, push, global pin `#v0.2.2`, verify the installed copy.
- Sessions started before the update keep the loaded 0.1.6 layout until they reconcile.

## Verification

- The skill's own battery: `check_privacy.py`, `validate.py` (4/4), the Python suites, `check_install.py` last with the evidence restore.
- The refreshed `.agents/skills/tldr/SKILL.md` matches the source (hash compare).
- Global: `opencode plugin list` shows `asdstv100` at `v0.2.2`; the installed cache copy's `skills/tldr/SKILL.md` contains the new point-1 wording.

## Decision log

- D1 — One-word lead with a shortest-phrase fallback, not a forced single word everywhere: a forced word on a non-decidable question would violate meaning preservation (the skill's highest priority).
- D2 — Longer answer absorbs the caveats bullets rather than keeping a separate bullets stage: the owner's three-stage layout has exactly three slots, and the ~30-word budget keeps it within the ten-second read.
- D3 — Ship through the plugin release (v0.2.2) rather than relying on `.agents/skills/` copies alone: the plugin is the global delivery path for OpenCode.
