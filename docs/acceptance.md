# Completion audit

Audited 2026-12-03 against the original four-phase request. Evidence is local and version-scoped; limitations do not become claims of broader validation.

| Requirement | Authoritative evidence | Finding |
| --- | --- | --- |
| Research official STE, CNL, ambiguity, human–AI interaction, Vietnamese, skill specification, and distribution | `docs/research.md`; package `references/sources.md`; inspected official PDF fingerprint | Sufficient source basis for this framework, with edition, access, and rights boundaries recorded. |
| Evaluate transfer beyond aerospace | `docs/research.md`, `docs/decisions.md` | Terminology and procedural clarity retained; full dictionary, rigid grammar, and transplanted length limits rejected. |
| Bidirectional communication and all seven semantic priorities | Both `SKILL.md` files; shared interaction references; `docs/design.md` | Interpretation and response generation both addressed; priorities ordered explicitly. |
| Vocabulary, grammar, precision, context, logic, ambiguity, assumptions, clarification, density, language, exceptions | EN and VI rule references; I1–I8; entrypoint scope and routing | Mandatory invariants, recommendations, and contextual exceptions distinguished. |
| English official/adapted/new-rule distinction | English `references/sources.md`, EN and I rule labels, `NOTICE.md` | Foundation clearly attributed; compliance not claimed. |
| Independent Vietnamese linguistic design | Vietnamese `SKILL.md`, `references/vietnamese.md`, sources and notice | Word order, reference, pronouns, classifiers, aspect, technical vocabulary, and mixed language covered. |
| Independent installation and self-contained portable packages | Current `skills/` trees; 17-test suite; official validator; six installation scenarios | Each package installs without sibling or parent references. No runtime tool dependency. |
| Progressive disclosure and discoverable metadata | Entry points, package-local references, optional host metadata; CLI discovery log | Essential constraints remain in entrypoints. Installer discovery proven; live model auto-selection remains untested. |
| Both-skill activation and conflict behavior | Explicit language routing in both entrypoints; `dual-skill-dialogue.json` | One language rule set per passage; one clarification then resolved target; requested switch respected. |
| Exact technical payload, conditions, negations, quantities and units | Corpus cases en02/en05/vi02/vi05/vi06/vi08/vi11; raw outputs and ratings | Current main guided outputs preserve the tested invariants. No claim of formal universal guarantee. |
| Reproducible baseline and guided evaluation | `evaluation/cases.json`, packets, rubric, scorer, provenance, raw outputs and ratings | 24-case main comparison and version-scoped focused tests; deterministic scoring can be rerun. |
| Normal, edge, adversarial, complex, multilingual and lossy compression cases | Corpus categories; original prompt text; requirements; raw responses | All requested case classes represented. |
| Accuracy, intent, ambiguity, terms, readability, actionability, naturalness, brevity, tokens | `evaluation/RESULTS.md`, `summary.json` | Semantic requirements and seven quality dimensions scored; named tokenizer counts measured. Costs and minor regressions reported. |
| Independent readers derive intended meaning | Reader packet, two reader outputs, intended key, reader summary | Both agent readers recover all 34 guided fields; human comprehension remains untested. |
| Iterative improvement and critical regression resolution | Archived 0.1.0 and 0.1.1 trees; regression notes; focused responses; independent review | Necessity/permission defects fixed and independently checked. Stale-rating defect has negative regression tests. |
| Installation compatibility checked in isolation | `installation.json` exact commands, exit codes, content hashes; `scripts/check_install.py` | Pinned CLI, separate and combined project installs passed. Default copied; no symlink claim. |
| Research, design, rules, evaluation results, limitations, installation, usage and README | Root README; docs; self-contained skills; evaluation protocol/results | All deliverables present. |
| Intellectual property and no publication | Root/package licenses and notices; no standard or dictionary bundled; actions limited to local artifacts and read-only downloads | No external publication or global installation performed. |

## Release scope

Current packages: English 0.1.3 and Vietnamese 0.1.3.
The main comparative generation is 0.1.1 for both. English 0.1.2 has focused independent forward testing and review. Vietnamese 0.1.2 adds the focused note for vi05's awkward repetition; one [author-run smoke check](../evaluation/results/vietnamese-phrase-fix-smoke.json) is recorded, but it is neither independent nor blinded and does not update pilot ratings. Version 0.1.3 in both languages clarifies imperative force in “only if” clauses; its [microtest](../evaluation/results/permission-condition-microtest.json) is exploratory and not blinded or independent.
The hashes in `verification.json` and `provenance.json` identify the 2026-12-03 package snapshots: English 0.1.2 and Vietnamese 0.1.1. Vietnamese 0.1.2 passed local structural validation, the 17-test suite, pinned official validation, and six isolated install scenarios on 2026-12-09. The 0.1.3 packages passed the same checks on 2026-12-09. Neither 0.1.2 nor 0.1.3 has new independent behavioral evaluation. An author-run 5-control/5-guided vi05 microtest is recorded separately; controls also avoided the old guided repetition, so it does not establish the note's effect.
No unresolved critical defect is established by the completed checks. Small-sample, model, human-reader, token, and compliance limits remain explicit in `evaluation/RESULTS.md`.
