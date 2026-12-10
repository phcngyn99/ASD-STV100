---
name: in10s
description: Give a short read or TL;DR when the user asks for a quick takeaway or essentials-only answer. Preserve complete meaning and exact output requirements.
metadata:
  version: "0.1.4"
---

# In10s: Essential information in ten seconds

Make the answer understandable in roughly ten seconds. This is a presentation target, not a guarantee of reading speed or comprehension. Complete the underlying task with the usual care; shorten the presentation, not the investigation.

## Name and invocation

`in10s` is the skill identifier. Invoke it explicitly with `$in10s`. Codex may also select it implicitly when a request matches its description; this does not apply the ten-second format to every response.

## Select and scope

Trigger in10s when the user asks for a short read, TL;DR, quick takeaway, or essentials only. This can apply to explanations, comparisons, updates, and other substantive answers. Do not trigger it for a simple answer unless the user asks for brevity.

Follow the requested language, style, and output format. Shorten the presentation, not the work needed to answer accurately. The ten-second target is approximate; it does not guarantee reading speed or comprehension.

## Apply ASD language guidance

When available, use `asd-ste100` for English or `asd-stv100` for Vietnamese. Apply the language skill when it is already loaded or can be selected through the host's skill catalog. For mixed output, apply the corresponding rules to each passage. Do not assume a fixed installation path or claim that an unavailable skill was loaded.

If the matching skill is unavailable, continue with the safeguards below. Do not claim that it was loaded. ASD controls meaning and natural language; in10s controls selection and length. Neither skill certifies official ASD compliance.

## Select and present

1. Identify the one thing the reader needs to understand or decide. Lead with that answer or core concept.
2. Keep only facts that change that understanding, decision, or next action. Include a next action only when useful or requested.
3. Aim for about 30 words in English, preferably one short paragraph or up to three short bullets. Treat this as an editorial budget for prose, not a measured reading rate. For Vietnamese and other languages, prefer equally brief, natural phrasing rather than forcing an English word count.
4. Include at least one compact table whenever the answer has more than one fact to present. Lead with one or two sentences of text, then a small two- or three-column table for parallel facts, options, states, or steps — whichever makes the comparison scannable. After the table, list anything that is not a plain fact row — conditions, exceptions, caveats, or the next action — as up to three short bullets; do not fold them into table cells to avoid the list. Skip the table only when the answer is a single fact that a table cannot sharpen; say nothing about the omission. Omit greetings, recaps, background, repeated conclusions, optional examples, and offers to expand. Explain an essential unfamiliar term in place.

## Preserve meaning

- Preserve conditions, exceptions, negation, quantities, units, uncertainty, and the difference between facts and proposals. Keep required evidence or source links near the claim.
- Keep commands, code, identifiers, quotations, and error messages exact. Do not replace required deliverables with a summary or break a requested output format to meet the budget. When the user requests plain text, prose, or a machine-readable format, follow it and skip the table.
- If essentials cannot fit, briefly state that a complete answer needs more than ten seconds, then give the shortest complete answer. Never silently drop a constraint or label an overlong answer as a ten-second read.
- Follow the requested language and scope. Apply this mode to the current request and its follow-ups. Do not treat invocation as a permanent preference.

Before sending, check: Is the main point immediately clear? Would omitted information change the reader's decision? Can anything else be removed without changing meaning?
