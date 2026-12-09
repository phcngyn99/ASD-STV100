---
name: asd-ste100
description: Use when English human–AI communication needs precise intent, terminology, requirements, explanations, troubleshooting, or actionable instructions, or when the user requests Simplified Technical English. Not an official compliance checker.
license: MIT
metadata:
  version: "0.1.9"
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

- Lead with the answer, action, or unresolved decision. Give enough evidence and context to make it usable.
- Preserve exact code, commands, identifiers, error text, logical expressions, numbers, units, and user-defined terms. An explicit code edit or conversion changes only the requested payload; show conversions as conversions.
- Retain every material condition, exception, prohibition, and retention requirement.
- For a human-readable cap, first form and count a concise, natural, unambiguous complete answer by the user's counting rule. Count only answer words, not required item numbering. Use a user-permitted abbreviation or a clear pronoun for a unique named object when meaning stays exact. If this answer fits, return only it. Do not add conflict text or an alternative label because a longer explicit version exceeds the cap.
- If no such answer fits, output exactly two parts, in order, for each requested language:
  1. One sentence that names the conflict.
  2. The exact language-matched label `Complete alternative:` or `Phương án đầy đủ:`, followed by a standalone instruction with every full action–object pair, condition, exception, prohibition, quantity, and duration.
- A response is complete only when both parts are present. Keep both parts even when the user asks for no conflict statement or no label. Preserve the requested item and line counts; when one line is required, put both parts on that line. Exceed only the word cap.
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
