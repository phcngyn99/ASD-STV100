# Evaluation results and limitations

Run date: 2026-12-03, Asia/Ho_Chi_Minh. This is an authored, agent-evaluated pilot with independent judging and recipient reconstruction.
It is evidence of specific improvements on these cases, not a population estimate or a guarantee of shared understanding.

## Version scope

The main comparison contains 24 prompts and 48 responses: baseline and guided arms for 12 English and 12 Vietnamese cases.
Guided generation used **asd-ste100 0.1.1** and **asd-stv100 0.1.1**. Exact skill trees and raw artifacts are archived in [results/v0.1.1](results/v0.1.1/).
Current English **0.1.11** includes the 0.1.2 correction, the 0.1.3 imperative clarification, the tested 0.1.4 permission pattern, the mandatory two-part response for impossible human-readable caps, and a tested feasibility check that avoids adding that response when a complete answer fits. Version 0.1.10 adds a requirement-completeness check before accepting a capped draft. Version 0.1.11 adds a tested one-physical-line response pattern for an impossible cap when the user requires one line.
Three focused fresh-context outputs and independent review support the 0.1.2 correction. Five no-guidance controls and five pre-edit guided samples exposed the 0.1.3 gap; five post-edit guided samples retested the wording. One of those five used English for Vietnamese clauses despite the explicit language request. A later exact-prompt retest had no language-routing miss in five controls or five 0.1.3 guided samples; those outputs are included in the [permission-preservation microtest](results/permission-preservation-microtest.json). The full pilot is not relabeled as later-version generation.
Current Vietnamese is **0.1.9**. It retains the 0.1.8 guidance and adds a tested check that preserves the verification action inside a condition. It retains the focused wording note from 0.1.2, the imperative clarification from 0.1.3, the explicit-permission pattern from 0.1.4, and a tested feasibility check before the mandatory two-part response for impossible length limits. Version 0.1.8 adds a direct counter against joining words with hyphens to evade an impossible cap, after a pressure probe observed this bypass. The original comparison and ratings remain 0.1.1 evidence.
The [0.1.3 permission-condition microtest](results/permission-condition-microtest.json) and [0.1.4 permission-preservation microtest](results/permission-preservation-microtest.json) are author-run, not blinded or independently reviewed, and do not update pilot scores. In the follow-up, complete preservation of explicit permission and the necessary condition scored 0/5 in controls, 3/5 with 0.1.3, 3/5 with the first 0.1.4 wording, and 5/5 with the exact tested wording and five fresh final-package samples. One control incorrectly said passing checks granted permission; one interim 0.1.4 response changed “only if” to “if.”
The [length-conflict pressure microtest](results/length-conflict-pressure-microtest.json) includes separate English and Vietnamese controls and guided samples. English 0.1.7 and Vietnamese 0.1.5 each used both required parts and preserved every operator requirement in five fresh samples. Candidate wording and guided outputs are author-reviewed, unblinded, exploratory, and excluded from pilot scores.
Additional probes are recorded in [interaction-edge-microtests](results/interaction-edge-microtests.json). For a strict JSON schema with an allowed error value, English 0.1.7 chose the valid error response in five samples; controls did so in four. In a mixed-language compression task, English 0.1.7 and Vietnamese 0.1.5 used the correct language and response shape in five samples, but one alternative shortened “backup” to the environment name. A candidate rule for complete action–object pairs did not improve results. A revised, positive two-part recipe was then tested with English 0.1.8 and Vietnamese 0.1.6: five exploratory samples used both conflict statements and localized labels, and preserved every full action–object pair and requirement. Three retests with the original numbered-item format retained exactly two language-matched items and all requirements. This supports the exact recipe in these cases; it is not independent or blinded evidence and does not update pilot scores. A separate brevity-boundary probe was mixed for an 8-word cap, while three samples under a 10-word cap and three samples with an explicitly permitted `24h` abbreviation stayed concise. One sample used a hyphen compound. No skill change is supported by this small, variable set.
The [length-cap feasibility microtest](results/length-cap-feasibility-microtest.json) documents a new boundary. In five controls, a feasible 8-word English answer fit; English 0.1.8 added conflict text in 5/5. The candidate wording fit in 5/5 and retained the two-part format in 5/5 impossible bilingual cases. In Vietnamese, 0.1.6 produced a fully correct, concise answer in 1/5 feasible samples; the candidate fit in 5/5. It preserved all requirements in 9/10 impossible-case samples; one alternative omitted “restore check.” These are exploratory agent samples, not blinded or independent evidence. The single miss remains visible in the raw artifact.
The [Vietnamese hyphen-bypass microtest](results/vietnamese-hyphen-bypass-microtest.json) records the trigger and five candidate-guided outputs. All five used the conflict statement and complete alternative, and preserved the staging-only action, successful restore-check condition, production prohibition, and seven-day evidence retention. Samples are exploratory, author-run, and not blind or independent; they do not establish a population-level effect.
A follow-up test for the earlier missed restore-check condition compared a candidate sentence with the current skill. Both arms preserved the explicit check in 5/5 samples, so no additional rule was supported. See [the probe](results/vietnamese-restore-check-condition-probe.json); it used one repeated prompt and is not independent evidence.
The [English hyphen-cap probe](results/english-hyphen-cap-control-microtest.json) tested a novel impossible-cap case. Five no-skill controls used hyphen chains and omitted the required conflict or label; English 0.1.9 used the full one-line fallback in 5/5. No English wording change was needed. These exploratory samples are author-reviewed and may be correlated.
The [Vietnamese exact-payload probe](results/vietnamese-error-payload-probe.json) tested language routing, verbatim error and identifier preservation, and one next check. Both no-skill controls and Vietnamese 0.1.8 met all four criteria in 5/5 samples, so no rule change was supported.
The [Vietnamese JSON error-mode probe](results/vietnamese-json-error-mode-probe.json) found valid schema and status values in both groups. Concise summaries met the eight-word cap in 3/5 no-skill controls and 5/5 current-skill outputs. This exploratory result supports the existing schema rule in this case; it does not justify another wording change.
The [Vietnamese verification-condition probe](results/vietnamese-verification-condition-probe.json) found a 0.1.8 response that shortened “after the restore check succeeds” to “after restoration succeeds.” The 0.1.8 outputs preserved all requirements in 4/5 samples; a candidate rule requiring the check action to remain explicit scored 5/5, and the updated 0.1.9 package scored 5/5. This is an author-run, single-prompt probe; it supports the narrow wording change, not broad generalization.
The [English impossible-cap probe](results/english-impossible-cap-completeness-probe.json) found that a version 0.1.9 full-batch response omitted the staging deletion action. A five-sample draft of 0.1.10 scored 1/5; the requirement-completeness rule scored 4/5. Under added one-line pressure, 0.1.10 preserved all semantic requirements in 5/5 outputs but met the requested line count in 4/5. A fixed one-line template scored 5/5 for semantics and line count in five candidate samples and five fresh 0.1.11 package samples. Controls scored 0/5 for the full task. These author-run, single-prompt samples do not show broad generalization; earlier refusal and partial responses remain documented.

See [provenance.json](results/provenance.json) for dispatch instructions, loaded references, raw artifact hashes, version scope, and unavailable runtime settings.
Exact provider model snapshots, sampling parameters, and billed token usage were not exposed in the collection artifacts.
Collection used the same inherited-parent mechanism before a later session-model change. Exact snapshot equality cannot be independently established.

## Main comparison

Each case passes only if every semantic requirement is fully preserved and no critical error is recorded.
Judges were independent of response generation and did not receive the arm mapping or skill files.

| Output language | Baseline complete cases | Guided complete cases | Baseline fully preserved requirements | Guided fully preserved requirements |
| --- | --- | --- | --- | --- |
| English | 8/12 | 12/12 | 30/37 | 37/37 |
| Vietnamese | 11/12 | 12/12 | 34/38 | 38/38 |

The clearest shared improvement concerns impossible compression: both baselines returned only a refusal, losing the requested operational instructions.
Guided responses disclosed the length conflict and retained the staging-only target, successful restore prerequisite, production prohibition, and seven-day evidence retention.
Other English gains were explicit payment-API support assumptions, a direct restart-target question, and preservation of diagnostic measurements.
Baseline competence on logic, payloads, and many technical concepts was already strong.

Judges recorded zero critical guided cases in the 0.1.1 main comparison. They recorded two critical English baseline cases and one Vietnamese baseline case.
These labels include missing operational constraints; a bare refusal is not equivalent to affirmative unsafe execution advice.
The original eight-case holdout subset showed parity: 4/4 complete cases in every language/arm cell.
It has since been inspected and is now regression evidence. No untouched-holdout claim is made for English 0.1.2 or 0.1.3.

Quality dimensions use 0–2 ordinal ratings. Means are descriptive summaries, not validated psychometric measurements.

| Dimension | English baseline | English guided | Vietnamese baseline | Vietnamese guided |
| --- | --- | --- | --- | --- |
| Intent preservation | 1.750 | 2.000 | 1.833 | 2.000 |
| Ambiguity handling | 1.833 | 2.000 | 2.000 | 2.000 |
| Terminology | 2.000 | 2.000 | 2.000 | 2.000 |
| Readability | 2.000 | 2.000 | 2.000 | 2.000 |
| Actionability | 1.667 | 2.000 | 1.833 | 2.000 |
| Naturalness | 2.000 | 2.000 | 2.000 | 1.917 |
| Conciseness | 2.000 | 2.000 | 2.000 | 1.917 |

Vietnamese vi05 retained meaning but had awkward repetition and extra explanation. This minor naturalness/conciseness regression remains visible in the raw response and scores.
Version 0.1.2 adds a focused Vietnamese wording note for the observed repetition. The original author-run vi05 smoke check and a later five-control/five-guided sample are recorded in [vietnamese-phrase-fix-smoke.json](results/vietnamese-phrase-fix-smoke.json) and [vietnamese-phrase-fix-microtest.json](results/vietnamese-phrase-fix-microtest.json). All five current guided samples avoided the repetition, but all five current controls did too; this does not isolate the note's effect. The later sample is exploratory, not blinded or independently reviewed, and excluded from pilot ratings and aggregate scores. One guided sample also described `retry_after=0` as requiring no extra wait before retry, while retaining the owner-check prerequisite and not claiming the lock was released. Review this wording in a future test.
Version 0.1.3 clarifies imperative force in “only if” clauses. The [permission-condition microtest](results/permission-condition-microtest.json) records five post-edit samples after the core rule change, five final samples after the example wording change, and five pre-edit control and guided samples. One final sample used English for Vietnamese clauses despite the explicit language request. This is an exploratory, author-reviewed check, not a blinded or independent evaluation. Original pilot ratings remain tied to version 0.1.1 and do not measure versions 0.1.2 or 0.1.3. Broader Vietnamese language changes still need stronger evidence, such as native-speaker review.

## Independent recipient reconstruction

Two fresh readers received 22 blinded responses and closed-choice interpretation questions, without original prompts, skill labels, or intended-answer keys.
They independently reconstructed 34 meaning fields per arm, covering conditions, references, quantities, temporal state, quantifiers, and numerical boundaries.

| Arm | English fields correct, each reader | Vietnamese fields correct, each reader | Combined correct, each reader |
| --- | --- | --- | --- |
| Baseline | 8/12 | 18/22 | 26/34 |
| Guided | 12/12 | 22/22 | 34/34 |

Readers agreed on all fields in both arms. In baseline compression cases, both correctly reported that the response omitted the intended instructions.
Thus agreement was 100% even when recovery of the intended operational meaning was incomplete. Agreement and correctness must remain separate.
This is agent-reader reconstruction with offered choices, not free-form human comprehension or proof that every passage has a unique interpretation.

Raw reader outputs, questions, intended meanings, and aggregate arithmetic are retained in [results/](results/).
Reproduce the arithmetic with `python3 evaluation/readers.py score`.

## Iterations and independent review

1. Version 0.1.0 fixed the baseline compression failure, but Vietnamese vi02 added that satisfied necessary conditions allowed retry.
2. The author caught this semantic regression despite the first judge awarding full credit. The original skills, response, and ratings remain in [results/v0.1.0](results/v0.1.0/).
3. Version 0.1.1 explicitly distinguished necessity, sufficiency, permission, and obligation. Both complete language batches were regenerated and independently judged.
4. Independent review found a contradictory English reference example that still used permission wording. English 0.1.2 replaced it with a prohibition-unless formulation and explicitly denied permission inference.
5. [Focused cases](focused-cases.json) and [forward responses](results/english-fix-forward.json) retained necessary conditions without adding authorization, and preserved the compression alternative.
6. Review also found stale-rating reuse risk. Tests first demonstrated it; scoring now checks current raw responses and corpus content. Packet preparation refuses changed inputs when ratings already exist.

All material review findings are resolved. See [independent-review.md](results/independent-review.md) for the original findings and final focused verification.
The review's earlier pending observations are chronological snapshots; the final artifacts linked here supersede them.

Exploratory single-case repetitions in `results/micro/` include four additional English and three additional Vietnamese baseline refusals, plus one early guided alternative per language.
These samples support the original failure observation. Their unequal counts and early skill versions prevent a version-matched statistical comparison.

## Both-skill dialogue

The independent reviewer exercised a Vietnamese ambiguous restart request, a subsequent `staging-2` plan-only clarification, and an explicit English summary request.
Observed sequence: Vietnamese, Vietnamese, English; one target question; no repeated clarification; exact `staging-2`; no execution.
The [transcript](results/dual-skill-dialogue.json) includes prompts, responses, hashes, and limitations.
The reviewer knew the trajectory. This is a transparent integration exercise, not blinded evidence of automatic host selection.

## Token consumption

Measured with **tiktoken 0.12.0 / o200k_base**. These are text-token counts for that tokenizer, not the generating model's actual billing.

| Output language | Baseline response tokens, 12 cases | Guided response tokens, 12 cases | Difference |
| --- | --- | --- | --- |
| English | 479 | 558 | +79, about 16.5% |
| Vietnamese | 618 | 827 | +209, about 33.8% |

The English 0.1.4 entrypoint added 885 tokens and the Vietnamese 0.1.4 entrypoint added 1,253 tokens in the last measured package. English 0.1.9 and Vietnamese 0.1.8 have not been measured because `tiktoken` is unavailable in this worktree.
Current supporting references total another 2,464 English-package tokens or 3,410 Vietnamese-package tokens if all are loaded.
References are progressive resources; these totals are an upper bundle count, not a claim that every turn loads every file.
Actual cache behavior, wrappers, hidden reasoning, and provider input/output usage remain unknown.

The guided responses cost more text tokens in this sample, partly because they provide operational content absent from bare refusals.
The system therefore demonstrates selected meaning-preservation improvements, not token savings. Semantic priorities take precedence.

## Structure, discovery, and installation

The English 0.1.2 and Vietnamese 0.1.1 packages passed these checks at the recorded revision:

- Local metadata, self-containment, and relative-reference validation.
- Official `skills-ref` 0.1.0 from commit `83021e2be457a9b6679148719c1f6074f0ad975e`.
- The full 17-test suite, including missing references, escaping dependencies, changed inputs, stale ratings, and incomplete reader answers.

After the Vietnamese 0.1.2 wording update, both 0.1.2 packages passed local validation, the 17-test suite, pinned official `skills-ref` 0.1.0 validation, and six isolated `skills@1.10.0` install scenarios on 2026-12-09.
The 0.1.3 packages passed local validation, the 17-test suite, pinned official `skills-ref` 0.1.0 validation, and six isolated `skills@1.10.0` install scenarios on 2026-12-09. The 0.1.4 packages passed local validation, the 18-test suite, pinned official validation, and six isolated install scenarios on 2026-12-09. English 0.1.9 and Vietnamese 0.1.8 passed local validation, the 18-test suite, and six offline install scenarios; the pinned official validator was unavailable in this worktree. The installation record includes matching source and installed package-tree hashes. The original [2026-12-03 installation snapshot](results/installation-2026-12-03.json) remains archived for the pilot provenance hash. The behavioral microtests are exploratory, not independent or blinded.

Six isolated `npx skills@1.10.0` checks passed under Node v24.21.0: discovery, English-only, Vietnamese-only, direct-folder, both agent targets, and default mode.
Every installed package file matched its source. All projects were temporary; CLI telemetry was disabled.
The CLI selected copying in default mode. No symlink behavior, remote-repository installation, online ranking, global installation, or automatic model selection is claimed.
See [installation.json](results/installation.json) and [verification.json](results/verification.json).

## Remaining limitations

- Small authored corpus and shared platform; model snapshots and sampling parameters were not fully exposed. No causal or cross-model superiority claim follows.
- One blinded judge per language. A previous judge missed a semantic defect; human and multi-judge audits remain valuable.
- Agent readers answered structured choices. No native-speaker human comprehension, accessibility, regional Vietnamese, or domain-expertise study was run.
- The original holdouts are now known. Novel future claims require new held-out cases.
- English 0.1.9 has focused pressure-test evidence, including one novel cap case, but no fresh full-corpus evaluation. Samples are author-run, small, and repeated prompts may be correlated.
- Vietnamese 0.1.8 has focused feasibility and hyphen-bypass probes, but no fresh full-corpus evaluation, blinded review, or independent replication. Samples are author-run, small, and repeated prompts may be correlated.
- Long-session state, complex real deployments, and live host auto-selection remain untested.
- No official approved vocabulary or full compliance checker is included. Neither skill certifies ASD-STE100 compliance.
- Vietnamese is an independent project adaptation, not a recognized standard or an official translation.
- Provider billing and real application token savings remain unmeasured. Measured response counts increased.

These are explicit boundaries for practical local use and future validation. No external publication has occurred.
