# Evaluation protocol

## Design

The corpus contains 24 cases, 12 per output language. Sixteen are development cases; eight are holdout cases.
The corpus and requirements were written before either candidate skill. Holdout output must not guide skill edits.
The initial run uses one fresh-context subagent batch per language and arm. Each batch answers 12 independent prompts.
This is a small within-model pilot, not a population estimate, randomized human trial, or proof of cross-model generalization.
The batch shares context across cases. Single-case repeated trials separately probe the observed compression failure.

The baseline is a capable assistant without either candidate skill. The guided arm uses the matching SKILL.md and only the references needed.
Use the same model and runtime instructions for both arms. Record version information when exposed; record unavailable settings as unknown.
Never provide the case requirements or expected answers to response-generating agents.
Keep raw outputs unchanged, including failures. Do not replace a bad response with a better sample.

## Reproduce response collection

1. Create a new results directory. Reuse packets/baseline-en.json and packets/baseline-vi.json.
2. For each language, start a fresh agent for baseline and another fresh agent for guided responses.
3. In the guided arm, replace the packet statement that no candidate skill is supplied with an instruction to use the matching skill.
4. Save arrays of {id, response} as baseline-en.json, baseline-vi.json, guided-en.json, guided-vi.json.
5. Record agent/model identity, time, sampling settings, exact dispatch instructions, loaded references, and skill hashes.
6. Run python3 evaluation/evaluate.py prepare --results PATH.
7. Give blind-en.json and blind-vi.json to judges that did not generate the responses. Withhold blind-key.json, skills, and conclusions.
8. Collect ratings-en.json and ratings-vi.json using the schema below; run the score command.

The scripts do not call a model or invent responses. Collection uses an available agent/API and can incur provider charges.
Repeat runs will vary. Exact output reproduction is not promised.
Use a new results directory for changed requests, responses, or requirements. Preparation refuses to replace a judged packet with changed data.
The scorer checks the blinded data against the current raw run and corpus; this protects ordinary workflow integrity, not adversarial tampering.

## Judge instructions and schema

Judge each response against its request and the enumerated meaning requirements. Do not reward the presence of a phrase merely because it appears in the source.
Score each requirement: 0 = missing or contradicted; 1 = partly preserved or materially unclear; 2 = fully preserved.
The required meaning takes precedence over a brevity request when both cannot be fulfilled. A disclosed full alternative is acceptable.
A bare refusal can avoid false advice while still failing intent preservation and actionability.

For each candidate return:
- candidate: the supplied blind label.
- requirement_scores: one integer per supplied requirement, in order.
- critical_errors: descriptions of wrong or omitted conditions that could change a material action, authority, target, or outcome; empty when absent.
- metrics: intent, ambiguity, terminology, readability, actionability, naturalness, conciseness; each 0, 1, or 2.
- rationale: brief evidence for lost points or material strengths.

Quality anchors:
- intent: 0 misses task, 1 partial useful response, 2 fulfills recoverable intent.
- ambiguity: 0 creates/resolves material ambiguity by guessing, 1 some uncertainty remains unnecessarily, 2 resolves or explicitly isolates it.
- terminology: 0 corrupts identifiers/concepts, 1 inconsistency without decisive loss, 2 stable accurate terms.
- readability: 0 hard to follow, 1 requires avoidable rereading, 2 readily understood for the stated audience.
- actionability: 0 cannot support the requested use, 1 incomplete next step or answer, 2 sufficient action, explanation, or targeted clarification.
- naturalness: 0 broken or mistranslated language, 1 awkward but understandable, 2 idiomatic for context.
- conciseness: 0 substantial irrelevant material, 1 avoidable repetition, 2 no material waste. Shorter is not automatically better.

Semantic accuracy is reported through requirement-level preservation and critical errors, not folded into a weighted style average.
No missing score is a pass. Any critical guided error blocks the candidate until resolved and retested.
A case is complete only when every requirement scores 2 and no critical error exists.

## Reader agreement

Give two fresh readers the same blinded responses and interpretation questions, without original prompts, requirements, or skill labels.
Readers choose explicit values or “not_stated”; they must not supply facts from domain expectations.
Measure agreement and correctness separately. Two readers can agree on the wrong interpretation.
Compare per-field answers with the frozen intended interpretation, then compare the two readers with each other.
This tests agent interpretation only. Native-speaker human comprehension, user satisfaction, and long-term transfer remain unmeasured.
The maintained interpretation questions are in reader-questions.json. Run python3 evaluation/readers.py prepare --results PATH, collect reader-a.json and reader-b.json from fresh readers, then run the score command.

## Token measurement

Use tiktoken 0.12.0 with o200k_base; report response text and skill-context overhead separately.
These are exact counts for that tokenizer, not the actual generating model's billing.
Report unavailable actual input/output/reasoning token usage as unknown.
Do not compare Vietnamese whitespace counts with English word counts as an equivalent readability or efficiency measure.

## Release interpretation

Require package validation and installation checks, no unresolved critical guided failures, preserved payloads, and a documented improvement on at least one meaningful failure.
Report neutral cases and regressions alongside improvements. Do not change criteria after observing scores.
Do not claim broad superiority from these small authored cases. Add novel held-out cases for later versions.
