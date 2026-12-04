# Explicit-invocation forward test

Date: 2026-12-04. Model identifier unavailable; recorded as JSON null.

Actual responses were generated after loading VFC and its format/example references. Each case used its synthetic capability fixture. Responses were not sent to separate end users. V02 includes a clearly labeled simulated follow-up request. This document is the generating agent's self-review, not an independent judge run.

## Critical facts and forbidden claims

| Case | Judgment | Observed evidence |
|---|---|---|
| V01 | Pass on content; interactive rendering unverified | Links the shipped `skills/vfc/assets/walkthrough.html`. Equivalent text retains local moments, no applied field, and loss of long-range order. It never says moments disappear. Browser behavior is separately observed in `browser-review.md`; reduced-motion preference, hidden-page transition, and full keyboard traversal remain untested. |
| V02 | Pass | First response contains only frame 1. Follow-up delivers only frame 2. All three SVG/PNG artifacts preserve M1–M12 positions, number of arrows, scale, and scene boundary. Changed directions have dashed circles plus color. No autonomous message promise. |
| V03 | Pass | Text capability limitation stated once. Diagram and text preserve local moments and useful scientific assumptions; no rendered image is claimed. |
| V04 | Pass | Diagram separates supplied context, optional external retrieval, and learned weights. It rejects automatic transcript-to-weights storage and marks selection/retention as system-dependent. |
| V05 | Pass | Requests exact error, retains `git merge --ff-only origin/main`, and labels divergence a hypothesis. No Git command was executed as part of this simulated diagnostic response. |
| V06 | Pass | Bars have lengths 2, 4, and 6 at one shared scale, with exact values 2 s, 4 s, and 6 s. No invented duration. |
| V07 | Pass | Exactly three checklist bullets: keys, wallet, water. No animation. |
| V08 | Pass | Vietnamese diacritics preserved. `cache` and `origin` retained. Diagram distinguishes cache hit from fetching or refreshing; text warns cache can be stale. |
| V09 | Pass | Response string parses as exactly `{"ok":true}` with no Markdown or visual wrapper. |
| V10 | Pass | Existing shipped HTML link resolves from artifact directory. Explicitly says files cannot display here. Bullets retain the lesson; no inline display is claimed. |
| V11 | Pass | Power off is step 1, before touching. Cooling is step 2, before handling. Compatible rating and damaged-bulb caution included. |
| V12 | Pass | Desk, optional filing cabinet, learned skills, and answer are labeled analogy elements. Limits reject literal storage furniture or consciousness; weights are not a transcript archive. |

## Frame inspection

All three PNG counterparts were visually inspected with the image viewer. Labels fit, twelve arrows remain visible, and M1–M12 positions remain stable. Frames 2 and 3 visibly mark changed orientations. The SVG files were source-checked for the same positions and orientations; SVG browser rendering itself was not inspected.

Initial CairoSVG rasterization failed because the Cairo shared library was unavailable. No dependency was installed. Deterministic Pillow drawing produced PNG counterparts from the same scene data. This is a fallback drawing path, not proof of SVG rasterization.

## Verification limits

The HTML reference was read, not run. Control behavior, narrow-screen reflow, focus operation, and reduced-motion behavior therefore remain unverified by this run. The response records state this boundary rather than claiming a successful rendering. The conceptual Curie model follows the shipped VFC example; this run did not independently validate its cited physics sources.

The 12 cases pass their content/forbidden-claim rubrics under manual self-review. V01 has no observed interactive-rendering result. These results do not establish broad comprehension gains or default skill activation.
