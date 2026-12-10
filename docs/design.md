# Controlled technical communication design

## TL;DR

The repository is four self-contained skill packages plus the `asdstv100` OpenCode plugin; each component has one job and they compose per passage.

| Component | Role |
|---|---|
| `asd-ste100` / `asd-stv100` | English / Vietnamese interpretation and communication rules (one rule set per passage) |
| `tldr` | Essentials-first presentation when the user asks for a short read; the v0.2.1 nudge makes it the default for substantive replies |
| `vfc` | Visual-first representation for explanations and comparisons |
| `asdstv100` plugin | Registers the four skills in every OpenCode project; injects the per-request nudge; pinned install |
| CI + releases | Same battery locally and in CI; tag-driven per-package artifacts |

Caveat: design decisions and their dates live in the sections below; the plugin's decision history is chained in `docs/decisions.md`.

Date: 2026-12-03. Status: implementation design chosen under the user's explicit autonomous execution instruction.

## Purpose and priorities

Create two independent Agent Skills: asd-ste100 (English) and asd-stv100 (Vietnamese).
Prioritize semantic accuracy, shared understanding, unambiguity, terminology consistency, readability, conciseness, then token efficiency.
The system covers interpreting user requests and producing agent responses. It does not impose controlled language on users.

## Architecture and alternatives

Use a repository containing skills/asd-ste100 and skills/asd-stv100. Each folder includes its own entrypoint, focused references, and rights notice.
Root documentation and evaluation tools support development; installed skills must not depend on sibling or root files.
A single bilingual skill would simplify maintenance but prevent independent installation. A shared runtime dependency would reduce duplication but weaken portability.
Full ASD-STE100 enforcement would require authoritative vocabulary checking and a different document-production workflow. Reject that scope.
Use original instructions informed by published principles. Identify official-source summaries, project adaptations, and agent-specific additions separately.
Vietnamese rules derive from Vietnamese usage and linguistic research; they do not translate English sentence limits or tense restrictions.
No official affiliation, Vietnamese standard, verified compliance, or formal semantic guarantee is claimed.

## Runtime contract

Choose the explicit requested output language first; otherwise use the established conversation language, then the current substantive request.
Quoted material, logs, identifiers, and English technical terms do not trigger a language switch.
When both skills are installed, choose one per output passage. Shared principles apply once.
Keep an internal compact record of the goal, actors, objects, conditions, exceptions, quantities, terminology, evidence, and unresolved decisions.
Ask only when a missing detail materially changes correctness, safety, permission, scope, or an irreversible outcome.
Proceed with a stated reversible assumption when appropriate; answer clear low-risk requests directly.
Preserve necessary versus sufficient conditions, negation scope, uncertainty, quantifiers, exact payloads, and temporal state.
Use plain complete language, not telegrams. Sentence length is a diagnostic, never a semantic override.
The skills do not grant action permission or override system, developer, or explicit user instructions.

## Validation and release boundary

Freeze 24 bilingual cases before writing either skill. Reserve eight as holdout cases.
Collect baseline outputs without candidate skills, then fresh-context outputs with the relevant skill.
Keep raw responses, case requirements, scores, reader reconstructions, provenance, and known limitations.
Blind response labels during judgment. Treat semantic errors as release blockers, not as costs offset by shorter responses.
Measure tokens with a named tokenizer when available; do not confuse estimates with provider billing.
Validate metadata and references, then install each package separately and together using a pinned skills CLI in temporary projects.
No external publishing, global installation, or repository upload is authorized.

## Scope extension: tldr and vfc (2026-12-10)

Two further independent packages joined the repository under the same architecture: `skills/tldr` (essentials-first selection and length when the user asks for a short read) and `skills/vfc` (visual-first representation and stepwise progression for substantive explanations).

Each folder is self-contained with its own entrypoint, references, `LICENSE`, and `NOTICE.md`; neither depends on the language skills or on root files. `tldr` controls selection and length, `vfc` controls representation and progression; both compose with `asd-ste100` or `asd-stv100` per passage and never replace them. The shared priority order and meaning-preservation rules apply unchanged. Both packages entered with missing rights files; local structural validation caught the gap, and `LICENSE` plus scoped `NOTICE.md` files were added before the packages were committed. Later on the same date the essentials-first package was renamed from `in10s` to `tldr` at the owner's request; the identifier and invocation became `$tldr`, the ten-second presentation target is unchanged, and recorded evaluation evidence keeps the name the package carried when it was produced.

An OpenCode plugin (`asdstv100`, v0.2.0; latest design at `docs/superpowers/design/2026-12-10-asdstv100-plugin.md`) adds the encouragement layer: a compact per-request pointer to the four packages injected on the `context`, `compaction`, and `generate` hooks, and registers the four skills with the host so they exist in every project. `.agents/skills/` copies remain the install path for other hosts; duplicate ids overwrite silently in the host registry. The plugin never throws out of `setup()` — every registration and callback is contained, so a failure degrades to a log line, never a broken host.
