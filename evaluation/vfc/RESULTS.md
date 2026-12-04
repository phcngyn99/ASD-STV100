# VFC validation results

Date: 2026-12-04. Package version: 0.1.0. Local checkout only; not installed globally, committed, or published.

## Summary

| Gate | Result | Evidence and boundary |
|---|---|---|
| Package structure | Pass | `python3 scripts/validate_vfc.py`; reports structural checks only. |
| Validator fixtures | Pass | `python3 -m unittest discover -s tests -p 'test_vfc_validation.py' -v`; 8 tests cover valid package, missing entrypoint/frontmatter, wrong name, broken reference, missing asset, private path, and path escape. |
| Explicit cases V01–V12 | Pass for recorded content review | Prompts and generated responses: [explicit-responses.json](artifacts/explicit-responses.json). Reviewer notes: [explicit-review.md](artifacts/explicit-review.md). The generator's review was not an independent judge. |
| Default-instruction cases V01/V04/V05/V08/V07/V09 | Pass for recorded content review | Outputs: [default-responses.json](artifacts/default-responses.json). Portable default instruction was supplied and the VFC entrypoint was read; prompts did not name VFC. This was one agent context, not a fresh-context or native persistent-default test. |
| Image sequence | Pass for observed frame continuity | Three SVG frames and PNG inspection copies are in `artifacts/curie-frame-{1,2,3}.{svg,png}`. Reviewer visually inspected all PNGs. Identities and positions persist; changed directions use both color and dashed outlines. |
| Interactive HTML | Fail: Back shows incorrect change highlights | Source review at `skills/vfc/assets/walkthrough.html:74-90` shows `lastAngles` is replaced on every render. After stage 3, Back to stage 2 highlights differences from stage 3, not the changes introduced from stage 1. The earlier browser review confirmed ordinary forward progression and Back navigation, but did not check Back-state highlights. |
| Accessibility checks | Partial | Text equivalent, native controls, visible focus styling, non-color cues, and reduced-motion CSS are present. Reduced-motion preference was not enabled for a live test. Full tab traversal and hidden-page stop were not exercised. |
| Host skill activation | Not verified | Browser preview tested the local HTML only. No native skill-load trace or persistent default setting was tested. Do not infer activation from output style. |
| Learning effect | Not measured | No comprehension, retention, or learning outcome is claimed. |

## Case review

The explicit run records the actual prompt, capability fixture, response, loaded files, and local date for each V01–V12 case. Review criteria cover required meaning, forbidden claims, and output contract. The case records and review are evidence from one generating agent's self-review, not blinded or independent evaluation.

The six additional default-instruction cases preserve the original prompts without naming VFC. Their activation method is an explicitly supplied portable instruction plus manual reading of the package entrypoint. This tests application of supplied instructions in that run. It does not establish that Codex, ChatGPT, Doodoo, or other agents load VFC automatically.

## Browser and image evidence

The browser review observed all three HTML stages, the paused initial state, Back/Next bounds, Enter activation, Play/Pause timing, end stopping, and narrow layouts. It did not exercise a live reduced-motion preference, a page visibility transition, or complete keyboard focus traversal. The report retains these limits.

An independent subagent review found the Back-navigation highlight defect described above. The source was re-read and confirms it. This verification-only goal does not authorize a product fix. A fresh browser re-run was blocked because the browser policy rejects `file:` URLs and forbids workarounds; the earlier browser report remains evidence only for the states it observed.

The independent reviewer also checked the recorded explicit and unnamed-default examples. The English and Vietnamese substantive answers use visual structures; simple checklist and exact JSON cases stay concise. The unnamed-default run used a supplied portable instruction and manually loaded VFC, so it does not prove native automatic activation. A separate baseline agent answered the same kind of English Curie, Vietnamese cache/origin, checklist, and JSON prompts without a visual-first instruction. The baseline used prose for Curie and preserved the checklist and JSON format. These are small qualitative samples, not a controlled study.

The V08 fixture remains ambiguous: “cache và origin” does not specify which meaning of `origin`; the guided response assumes an origin server, while the baseline interprets the web security origin. The fixture needs context or an ambiguity check before it can prove terminology accuracy. The former description-format concern was resolved during polish: `SKILL.md` now starts its description with “Use when...”. Native skill activation remains unverified.

All three PNG frame copies were visually inspected. SVG source was checked for continuity; browser rendering of SVG files was not independently inspected. A CairoSVG conversion attempt failed because its system Cairo library was unavailable. Pillow generated PNG inspection copies from the deterministic scene data; no dependency was installed.

## Blocked guidance lookup

The repository-required `modern-web-guidance` skill was read. Its recommended current guidance package was searched for relevant modern web patterns, but package retrieval was rejected by automatic approval review. No external package code ran and no guidance package content was retrieved. Therefore this package does not claim that guidance was applied. The HTML uses native controls, responsive CSS, reduced-motion CSS, and local JavaScript; its observed behavior is reported above.

## Privacy and scope

The new package and VFC evaluation artifacts use generic case names and repository-relative artifact paths. The existing staged privacy-related changes outside `evaluation/vfc/` were preserved and were not edited for the original implementation. A later user-authorized install copied VFC into the current Codex skills directory and passed its structural validator. VFC has not been pushed or published.
