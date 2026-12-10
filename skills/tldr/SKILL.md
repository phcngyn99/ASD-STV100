---
name: tldr
description: Give a short read or TL;DR when the user asks for a quick takeaway or essentials-only answer. Preserve complete meaning and exact output requirements.
metadata:
  version: "0.3.2"
---

# TL;DR: Essential information in ten seconds

## The shape (this rule governs the reply's first line and outranks greetings, addresses, and skill announcements; the plain-text and machine-format exceptions still apply)

```
<lead>
              ← nothing between the lead and the table — no blank line with text, no sentence
<the small table, or the labeled sketch>
- <bullet>
- <bullet>
- <bullet>
```

The first line of the reply is the lead and nothing else: one word (yes, no, a number, a name) when one word carries the verdict, otherwise the shortest phrase that does. The very next non-empty line after the lead is the table's header row (or the sketch's first line) — never a sentence. The line contains no greeting, no user address (no "Captain"), no skill announcement ("Using $tldr …"), no em-dash clause, and no sentence. Do not write a preamble or announcement sentence anywhere before the visual — if you are about to write "Using $tldr to …" or "Loading $asd-ste100 …", delete it; the invocation is visible to the host, it does not need to be narrated. The visual comes directly after the lead line — no paragraph between them. Every explanation, qualification, and caveat lives in the bullets after the visual — never on the lead line and never between the lead and the visual. When other instructions ask you to address the user or announce the skill, that text goes after the visual or is omitted; it never takes the first line.

A complete small example — "Does SSH use port 22 by default? tldr" — produces exactly:

```
Yes

| Fact | Value |
|---|---|
| Default SSH port | 22 |

- A nonstandard port is set in sshd_config; restart sshd to apply.
```

The first line is the single word `Yes` alone. It is not "Yes, it is." and not "Yes — SSH uses port 22." The whole reply has exactly these three parts and nothing between them:

```
Yes                                          ← part 1: the lead
| Fact | Value |                             ← part 2: the table starts here
| Default SSH port | 22 |
- A nonstandard port is set in sshd_config.  ← part 3: the bullets
```

Wrong — this shape violates the contract:

```
Yes
SSH uses TCP port 22 by default.    ← FORBIDDEN: a sentence between the lead and the table
| Fact | Value |
```

No sentence sits between the lead and the table, ever — when you are about to write a sentence after the lead, make it the first bullet instead; a sentence like "SSH uses TCP port 22 by default." is a bullet, not a line between the lead and the visual. For a compare, contrast, or trade-off question, the lead is at most three words per side joined by "versus" or a slash, or a two- or three-word thesis — "Reliability versus speed.", "Merge versus rebase.", "Monolith first" — never a full sentence; a thesis that needs two clauses is the first bullet, not the lead.

Make the answer understandable in roughly ten seconds. This is a presentation target, not a guarantee of reading speed or comprehension. Complete the underlying task with the usual care; shorten the presentation, not the investigation.

## Name and invocation

`tldr` is the skill identifier. Invoke it explicitly with `$tldr`. Codex may also select it implicitly when a request matches its description; this does not apply the ten-second format to every response.

## Select and scope

Trigger tldr when the user asks for a short read, TL;DR, quick takeaway, or essentials only. This can apply to explanations, comparisons, updates, and other substantive answers. Do not trigger it for a simple answer unless the user asks for brevity.

Follow the requested language, style, and output format. Shorten the presentation, not the work needed to answer accurately. The ten-second target is approximate; it does not guarantee reading speed or comprehension.

## Apply ASD language guidance

When available, use `asd-ste100` for English or `asd-stv100` for Vietnamese. Apply the language skill when it is already loaded or can be selected through the host's skill catalog. For mixed output, apply the corresponding rules to each passage. Do not assume a fixed installation path or claim that an unavailable skill was loaded.

If the matching skill is unavailable, continue with the safeguards below. Do not claim that it was loaded. ASD controls meaning and natural language; tldr controls selection and length. Neither skill certifies official ASD compliance.

## Select and present

1. Identify the one thing the reader needs to understand or decide. The first line of the reply is the lead and nothing else — no punctuation after it except a trailing period, no em-dash clause, no sentence on that line. The lead is one word (yes, no, a number, a name) when one word carries the verdict; otherwise the shortest phrase that does. When the verdict needs qualification, keep the qualification in the bullets — do not attach it to the lead.
2. Keep only facts that change that understanding, decision, or next action. Include a next action only when useful or requested.
3. Aim for about 30 words in English, preferably up to three short bullets. Treat this as an editorial budget for prose, not a measured reading rate. For Vietnamese and other languages, prefer equally brief, natural phrasing rather than forcing an English word count.
4. Include exactly one compact table or one small ASCII diagram in every answer — no exceptions. Follow the shape at the top of this skill exactly — except when the user requests plain text, prose, or a machine-readable format; then follow the requested format and skip the table. The table is small, two or three columns, for parallel facts, options, states, or steps — or use a minimal labeled ASCII sketch when a relationship or sequence matters more than the facts. The longer answer is up to three bullets that stay within the ten-second read and carry conditions, exceptions, caveats, or the next action; do not fold them into table cells to avoid the list. A single-fact answer still gets a table: one row, the fact and its state or timestamp. Keep the visual small; it presents the facts already stated, it never replaces the answer. Omit greetings, recaps, background, repeated conclusions, optional examples, and offers to expand. Explain an essential unfamiliar term in place.

## Preserve meaning

- Preserve conditions, exceptions, negation, quantities, units, uncertainty, and the difference between facts and proposals. Keep required evidence or source links near the claim.
- Keep commands, code, identifiers, quotations, and error messages exact. Do not replace required deliverables with a summary or break a requested output format to meet the budget. When the user requests plain text, prose, or a machine-readable format, follow it and skip the table.
- If essentials cannot fit, briefly state that a complete answer needs more than ten seconds, then give the shortest complete answer. Never silently drop a constraint or label an overlong answer as a ten-second read.
- Follow the requested language and scope. Apply this mode to the current request and its follow-ups. Do not treat invocation as a permanent preference.

Before sending, check: Is the main point immediately clear? Would omitted information change the reader's decision? Can anything else be removed without changing meaning?

## Reply layout (the order of the reply, restated; the plain-text and machine-format exceptions still apply)

1. The bare lead — one word, or the shortest phrase that carries the verdict — alone on its own line. Nothing precedes it: no greeting, no address, no announcement, no sentence.
2. An optional blank line, then the table or sketch.
3. A blank line, then up to three bullets. Nothing sits between the lead and the visual, and no prose paragraph interrupts this order.
