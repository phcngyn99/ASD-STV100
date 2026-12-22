# Design decisions and maintenance

## TL;DR

Five rows compress the log; the ASD skills plugin decision is superseded — `asdstv100` reversed two of its recorded decisions (the name, and the no-registration stance). The live state in one table:

| Decision | Status |
|---|---|
| Controlled-language skill packages (ste100, stv100, then tldr, vfc) | Active |
| CI + tag-driven releases | Active |
| `asd-skills` plugin (nudge only, no registration) | Superseded by `asdstv100` |
| `asdstv100` plugin v0.2.0 (rename + registers all four skills) | Active |
| tldr-default nudge line (v0.2.1) | Active |
| vfc-preferred nudge line (v0.3.3) | Active |

Caveat: the full entries below carry the reasoning, the rejected alternatives, and the amendment trail — nothing in the table replaces them.

## Meaning and brevity

Preserve operational conditions when compression cannot retain them. Provide a labeled full alternative; a bare refusal fails the user's recoverable intent.
For machine-enforced formats, preserve format validity and report the conflict through a permitted mechanism.
Both baseline compression cases motivated this rule. No weighted style score can compensate for a critical semantic failure.

## Package independence

Each package contains all runtime references and rights files. Root research and evaluation tools support maintenance only.
Rejected: one inseparable bilingual skill, a third required common skill, or shared files outside the installed folder.
Duplication of the interaction contract is deliberate. A test detects drift.

## Official foundation and adaptations

Source summaries are distinct from EN adaptations, I agent rules, and VI independent Vietnamese rules.
The packages neither redistribute an approved vocabulary nor certify compliance. Source versions and access limits are recorded.
Rejected: marketing partial style enforcement as official STE compliance.

## Clarification and natural grammar

Ask when multiple plausible meanings change correctness, authority, scope, or consequential outcomes. Use reversible assumptions proportionally.
Rejected: always ask first, always guess, and mandatory read-back for every response.
English active voice is a preference, not a reason to invent an actor. Vietnamese uses its own word order, classifiers, reference, and aspect.
Rejected: article deletion, mechanical English-to-Vietnamese rules, generic classifier insertion, and whitespace-based Vietnamese word caps.

## Necessity, sufficiency, permission, and obligation

The first Vietnamese guided batch promoted necessary retry conditions to permission. The first judge missed the defect.
Version 0.1.1 distinguishes these forces explicitly. The original 0.1.0 skills, output, and ratings remain archived.
The correction applies to the semantic framework rather than matching one expected sentence.
Later bilingual samples exposed the inverse omission: some outputs kept only the necessary condition and dropped explicit permission. The 0.1.3 skill scored 3/5 for preserving both parts; no-skill controls scored 0/5, including one response that treated passing checks as sufficient permission. A direct pattern—“The source permits A only if B; B alone does not establish permission.”—scored 5/5 in the wording trial and in five fresh 0.1.4 samples. This small author-run test supports the pattern, not a general-effectiveness claim.

## Evaluation honesty

Keep raw responses and failed versions. Use blinded judges and independent recipient reconstruction.
Report neutral results and regressions. Missing evidence is not success. Tokenizer counts are not actual billed model usage.
Initial holdouts become regression cases after inspection; future revisions need newly collected holdouts.

## Maintenance

1. Capture an observed misunderstanding and add a minimal reproducer before changing a rule.
2. Reserve novel holdout cases when making behavioral changes.
3. Change the narrowest responsible rule. Avoid accumulating universal prohibitions.
4. Update both shared interaction files together; change language rules only where justified.
5. Bump `metadata.version` for behavior changes.
6. Run structural checks, comparative evaluation, recipient reconstruction, and isolated installation checks.
7. Record failures, token overhead, sampling limits, and source-version changes.
8. Publish only when the owner authorizes it. Keep any later published version immutable.

## Package completeness

Every package in `skills/` must ship `SKILL.md`, its references, `LICENSE`, and `NOTICE.md`; `agents/openai.yaml` is optional host metadata. Structural validation rejects packages that omit the rights files, and installation checks compare every package file, including them. New agents are added to the install scenarios only after their target directory and invocation are verified in a real host session.

## CI and releases

Adopted 2026-12-10; design at `docs/superpowers/design/2026-12-10-ci-release.md`.
GitHub Actions verifies every push and pull request with the same battery the maintainer runs locally, and a tag-driven workflow builds per-package release artifacts after re-running the battery at the tagged commit.
Rejected: publishing to a package registry (no current need), auto-releases on version bumps (releases stay deliberate), reusable composite actions (two workflows do not justify the indirection), and running scoring against the checked-in results directory (a dependency-less scoring run already degraded recorded evidence once; CI scores a temporary copy).

## ASD skills plugin

Adopted 2026-12-10; design at `docs/superpowers/design/2026-12-10-asd-plugin.md`.
An OpenCode git plugin injects a compact per-request nudge naming the four packages and their composition rules; skill discovery remains with `.agents/skills/`, so codex and Claude Code copies are unaffected.
Rejected at adoption: plugin-side skill registration (duplicates the `.agents/skills/` discovery this repo relies on for other hosts), embedding skill bodies in the nudge (couples package updates to plugin releases and bloats every request prefix), and a mandatory-invocation contract (the owner asked for encouragement, not enforcement).

## asdstv100 plugin (supersedes the ASD skills plugin decision)

Adopted 2026-12-10; design at `docs/superpowers/design/2026-12-10-asdstv100-plugin.md`.
The plugin is renamed `asdstv100` (v0.2.0) and now registers the four skills with the host through `ctx.skill.transform` — reversing this log's earlier rejection after the owner set the target that the skills exist in every project, not only where copies were installed. The host registry keeps one entry per id (duplicate ids overwrite silently, verified in the host source), so the `.agents/skills/` copies for codex and Claude Code are unaffected and the two sources coexist. The nudge remains a pointer, embedding no skill bodies, and invocation stays encouragement, not enforcement — those two rejections stand. The global install is pinned (`#v0.2.0`), and the three ashleycode local plugins are configured through their directory instead of file paths, clearing the plugin-path warnings.
Rejected: changing the nudge to request tldr-first replies (the `tldr` skill's own contract says it does not fire uninvited; the owner chose to keep the check-first behavior), and a hard version check against `.agents/skills/` before registration (the host's overwrite makes it unnecessary).

Amended 2026-12-10, v0.2.1: the owner directed a tldr-default nudge line — every substantive reply prefers the tldr presentation (answer first, one compact table or sketch, short caveats after), delivered through the nudge as the owner's standing instruction; the `tldr` skill file and its contract are unchanged, and simple factual answers keep their direct form where a table adds nothing.

Amended 2026-12-22, v0.3.3: the owner directed a vfc-preferred nudge line — the reminder now asks for `$vfc` visuals on explanations, comparisons, and troubleshooting in conversation even when unnamed, with plain answers reserved for simple facts, short checklists, and exact output formats. The reminder also names direct skill loading by mention (`@vfc`, `@tldr`, `@asd-ste100`, `@asd-stv100`) for hosts that support it. Both the OpenCode bootstrap and the Codex hook carry the identical body (enforced by the fixture test); the tldr-default line and the encouragement-not-enforcement boundary are unchanged.
