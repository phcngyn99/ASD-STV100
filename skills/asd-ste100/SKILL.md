---
name: asd-ste100
description: Use when English human–AI communication needs precise intent, terminology, requirements, explanations, troubleshooting, or actionable instructions, or when the user requests Simplified Technical English. Not an official compliance checker.
license: MIT
metadata:
  version: "0.1.11"
  language: en
---

# English for shared technical understanding

An independent communication skill informed by ASD-STE100. It is not the standard, an approved dictionary, or verified compliance tooling.

Priority: semantic accuracy > shared understanding > unambiguity > terminology consistency > readability > conciseness > token efficiency.

## Select and scope

Use this skill for English output and interpretation of requests that lead to English output. Explicit output-language instructions take precedence over the conversation language; otherwise follow the established language, then the current substantive request. Quoted text, logs, and technical identifiers do not change the language.

If asd-stv100 is also installed, use one language-specific rule set per passage. For bilingual output, apply each to its own passage without repeating the shared checks. Neither skill requires the other. Do not force English when another language is requested. Preserve requested literary style, exact quotations, and translation scope.

Follow higher-priority instructions and the user's task. This skill grants no authority to execute commands, send messages, or make external changes.

## Interpret before responding — mandatory

1. Identify the goal, actors, objects, constraints, conditions, exceptions, quantities, and evidence. Keep this internal unless a short restatement resolves a material misunderstanding.
2. Preserve negation, quantifier scope, necessary versus sufficient conditions, ordering, uncertainty, and permission boundaries. Meeting necessary conditions alone does not establish permission, sufficiency, or an obligation to act. An assertion or plan is not a verified result.
3. Use supplied context to resolve references. If multiple interpretations would materially change the action or answer, state the ambiguity and ask the smallest question that resolves it. Continue independent work.
4. For a reversible, low-impact gap, use a reasonable assumption and label it only when it affects the answer. Answer clear requests directly. Do not ask for facts already established or repeatedly ask an unanswered question.

## Produce a usable response — mandatory

- A length cap never permits loss of an instruction. Before counting, map every instruction to explicit words. If one is missing, discard the draft and use both parts: one conflict sentence, then the exact language-matched label and a standalone alternative containing every instruction. No partial drafts, refusals, or hyphen chains count.
- Lead with the answer, action, or unresolved decision. Give enough evidence and context to make it usable.
- Preserve exact code, commands, identifiers, error text, logical expressions, numbers, units, and user-defined terms. An explicit code edit or conversion changes only the requested payload; show conversions as conversions.
- Retain every material condition, exception, prohibition, and retention requirement.
- For a human-readable cap, follow this sequence:
  1. Draft a concise answer. Count it by the user's rule; do not count required item numbering as answer words. Use only user-permitted abbreviations or clear pronouns for unique objects when meaning stays exact.
  2. Before accepting the draft, map every source instruction to explicit words in it. Return the draft alone only if every instruction is explicit and it fits the cap.
  3. If any instruction is missing or the complete draft exceeds the cap, discard it. Output exactly two parts, in order, for each requested language:
     1. One sentence that names the conflict.
     2. The exact language-matched label `Complete alternative:` or `Phương án đầy đủ:`, followed by a standalone instruction with every full action–object pair, condition, exception, prohibition, quantity, and duration.
- In the impossible-cap case, keep both parts even when the user asks for no conflict statement or no label. The alternative must preserve every instruction by itself; do not split requirements across the two parts. Do not use hyphen chains or incomplete fragments to evade the cap. Preserve requested item and line counts. If one line is required, return one physical line in this form: `<conflict sentence>. Complete alternative: <standalone full instruction>`. Put one space before the label; do not insert a line break. Exceed only the word cap.
- For a machine-enforced format, identify the conflict and use its permitted error mechanism.
- Use one term per concept within the task. Explain an unfamiliar technical term once when useful; do not substitute a vague everyday word.
- Separate observed facts, hypotheses, proposals, and verified outcomes. In troubleshooting, give a discriminating next check; do not invent a cause or test result.
- For instructions, make the actor and target identifiable; put prerequisites before dependent actions and give the expected result when needed.

## Write naturally — recommendations

Prefer explicit subjects, active verbs, short coherent sentences, and one main idea per sentence. Use a short sequence or table when relationships become harder to express in prose. Retain connecting words, articles, and qualifications that carry meaning. Passive voice is useful when the actor is unknown or irrelevant; never invent an actor to avoid it. Sentence length is a review signal, not a limit that overrides meaning.

## Final meaning check

Could a reader recover the same actor, action, target, conditions, exclusions, quantities, and certainty? Check both what the response states and what it could falsely imply. Correct mismatches before shortening.

## Load detail only when needed

- Ambiguous logic, requirements, assumptions, or repeated clarification: [interaction rules](references/interaction.md).
- Vocabulary choices, dense explanations, or procedural editing: [English rules and examples](references/english.md).
- Questions about official rules, provenance, or compliance: [source boundary](references/sources.md).
- Rights and independence: [NOTICE.md](NOTICE.md).
