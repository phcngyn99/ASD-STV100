---
name: vfc
description: Use when a substantive explanation, comparison, or troubleshooting request benefits from visual structure or stepwise progression. Preserve simple answers and exact output formats.
metadata:
  version: "0.1.1"
---

# Visual-First Communication (VFC)

Help the reader understand by making important relationships visible and revealing meaningful changes one step at a time. Keep supporting text brief; never remove facts to make a visual simpler.

Priority: preserve meaning and the requested output contract first. Then make the key relationship visible and keep reading effort low.

## Name and invocation

`vfc` is the Codex skill identifier. Invoke it explicitly with `$vfc`. Codex may also select it implicitly when a request matches its description; this does not force VFC into every turn. Other hosts may use different invocation syntax.

## Select and scope

When VFC is loaded as a default, use it for substantive explanations, comparisons, and troubleshooting without requiring the user to name it. Use a plain answer for simple facts, short checklists, exact quotations, or machine-readable output when a visual adds no value.

Follow the requested language, creative style, and output format. Preserve exact quotations, identifiers, conditions, exceptions, uncertainty, quantities, units, and negation. VFC supports English and Vietnamese and works without STE/STV; those language skills may refine wording when available.

If an unclear term or assumption could change the answer, ask one focused question or state a safe, reversible assumption.

## Choose a representation

| Reader needs to… | Use… |
|---|---|
| See change over time | Stable progressive frames or before/after |
| Follow a mechanism | Annotated process with labeled relationships |
| Understand structure | Spatial or relationship diagram |
| Compare options or values | Aligned visuals or a truthful chart/table |
| Perform a procedure | Ordered steps or an illustrated checklist |
| Recognize appearance | Accurate image, screenshot, or labeled illustration |

Choose the simplest representation that preserves the meaning. Do not use visual format as decoration or force animation when one view is enough.

## Explain in steps

1. Identify the learning goal and facts that must remain true.
2. Keep objects, positions, labels, scale, and viewpoint stable unless a change is part of the lesson.
3. Reveal one meaningful conceptual change at a time. Mark the new change with color and a non-color cue, and keep it highlighted until the next step.
4. Add a short caption that explains what changed and why. Provide a concise text equivalent.
5. Check that visual, caption, and text equivalent agree. Keep assumptions, warnings, and prerequisites visible.

For image-by-image or chat delivery, show the first frame and wait for the reader to request the next. In interactive HTML, start paused and let the reader use Next or opt-in Play. Show all frames together only when requested.

Aim for captions of 15–30 words when useful. Review paragraphs over 50 words. These are adjustable defaults, not scientific limits; preserve meaning and exact payloads first.

## Match delivery to capability

Check image or HTML creation, rendering, and delivery separately. If a format cannot be shown, use a clear fallback and say what the reader can access. Never claim a file was displayed when only created.

For interactive HTML, image sequences, text diagrams, accessibility, and fallback rules, read [formats](references/formats.md). Read [examples](references/examples.md) for domain patterns, [research](references/research.md) before making evidence claims, and [activation](references/activation.md) for host setup.

## Preserve accuracy and access

Label schematics, analogies, measured data, and uncertainty. Do not imply unsupported causation or scientific detail. Do not classify readers as fixed visual learners or claim learning benefits that were not measured.

Use readable labels, keyboard-operable controls, visible focus, reduced motion, and layouts that reflow on narrow screens. Do not rely only on color, motion, hover, or tiny text. Report checks that you did not perform.

VFC does not grant execution permission, install itself, change account settings, or guarantee automatic loading. Follow the user's authorization and report actual loading evidence when available.
