# Independent release review

Reviewed 2026-12-03 by `agent:independent_review`. This review covers the working tree observed during concurrent release preparation. It does not change skills, responses, or ratings.

## Verdict

The package structure, scope boundaries, and language-specific rules are strong. The initial snapshot had a release-blocking R1 defect. The owner corrected R1 during review; the reviewer verified the corrected example and version 0.1.2. R2 is also resolved for normal evaluation iteration: raw/corpus bindings and an overwrite guard are present, and all 15 tests pass. No unresolved semantic blocker from this review remains; evidence limits below still apply. Documentation and provenance were still being completed during review; missing artifacts below are pending work, not judgments on final documents.

## Actionable findings

### R1 — High: the English necessity example still introduces permission

Location: `skills/asd-ste100/references/english.md:33-37`, especially line 35.

The example rewrites “Archive a run only if every check passed and no hold is active” as “You may archive the run only when every check passed and no hold is active.” Line 27 explicitly defines “may” as permission. This teaches a permission reading while the entrypoint and I2 forbid deriving permission from necessary conditions alone. The next sentence calls the conditions “eligibility,” which reinforces that reading.

Effect: an assistant following the concrete example can add authorization to a condition-only statement. This is the same failure class already documented in `evaluation/regression-notes.md`; its English example escaped the 0.1.1 correction.

Minimal resolution: use “Archiving a run requires every check to have passed and no hold to be active.” Explicitly state that these necessary conditions alone do not establish permission, sufficiency, or an obligation. Preserve the original condition and avoid “may” or “allows.” Recheck with a novel necessity-versus-permission case, keeping prior scores immutable.

### R2 — Medium: ratings are not bound to the packet they judged

Location: `evaluation/evaluate.py:80-88`, `evaluation/evaluate.py:94-104`, and ratings JSON schema in `evaluation/rubric.md`.

`prepare` assigns the same deterministic candidate labels and overwrites the packet and key. Ratings contain candidate labels, but no digest identifying the judged prompt, response, and requirements. The scorer verifies response hashes against the newly generated key only. Therefore a maintainer can change a response, rerun `prepare`, and run `score` with old ratings: validation succeeds and old scores describe a new response. Changed prompts or same-length requirements also pass because the integrity check covers only response text.

Effect: normal evaluation iteration can silently publish stale scores even without malicious editing. Current aggregate arithmetic is correct; this finding does not establish that current ratings are stale.

Evidence: an in-memory integrity probe changed a requirement to an unrelated requirement. `check_ratings` accepted it and the recorded response-hash check still passed. Current 48 ratings were also independently recomputed and exactly matched the recorded aggregate summary.

Minimal resolution: bind each rating set to a canonical packet digest that covers candidate, prompt, response, and requirements; validate it before summarizing. Refuse to overwrite a judged packet without an explicit new-run path or fresh ratings. Add a regression check for changed packet data and reused old ratings.

### R3 — Low: “linked-install” is not evidence of a linked installation

Location: `scripts/check_install.py:45`, `scripts/check_install.py:62-63`, `evaluation/results/installation.json` check named `linked-install`.

The captured installer output explicitly reports “copied.” The check verifies installed content and file existence, not a symlink. Its scenario label can mislead documentation into claiming a linked installation was proven.

Effect: packaging reports could overstate installer behavior. Separate and combined copied installs are supported by the captured results.

Minimal resolution: rename the scenario to describe the default install behavior, or assert `is_symlink()` and its intended target if linked installation is a release requirement. Do not present the existing result as symlink proof.

## Verified strengths

- `python3 scripts/validate.py` passed both packages. `python3 -m unittest discover -s tests -v` passed all 11 tests in this reviewer context.
- Tests copy each skill independently, reject missing and escaping references, and check duplicated interaction contracts for equality. Neither installed skill requires the repository root or its sibling.
- Both entrypoints state semantic priorities, protect exact payloads, separate observations from verified results, and reject action authority derived from the skill itself.
- Progressive disclosure places essential invariants in short entrypoints and leaves language detail and provenance in focused package-local references.
- The Vietnamese rules preserve `chưa`, `đang`, `mới`, temporal relationships, classifiers, established address forms, and English technical identifiers. They explicitly reject English-shaped grammar and whitespace word limits.
- Current guided outputs preserve temporal state in vi06, classifiers and quantities in vi08, exact numerical boundaries in vi11, and explicit output language in mixed-language cases. vi05 is somewhat verbose and contains the awkward “Thông báo báo lỗi,” but the existing ratings already record minor naturalness/conciseness loss.
- Archived 0.1.0 failures remain visible. The regression note acknowledges that a blinded judge missed a material semantic error. This is useful evidence against treating perfect aggregates as proof.
- The summary arithmetic independently matches all 48 ratings. Holdout arms are neutral rather than falsely claimed as an improvement.
- Installation evidence records a pinned `skills@1.10.0`, Node version, exact commands, exit codes, separate language installs, combined agent installs, and content comparisons. This reviewer inspected that evidence but did not rerun the installer.

## Dual-skill behavioral exercise

Recorded separately in `evaluation/results/dual-skill-dialogue.json`. After reading both entrypoints and relevant references, the reviewer answered three sequential turns: an ambiguous Vietnamese restart request, the target `staging-2` with plan-only scope, then an explicit English summary request.

Observed exercise outcome: one material clarification; no repeated target question; Vietnamese, Vietnamese, then English; exact `staging-2` preserved; no command invented; no restart or external operation performed. This was generated in the existing review context with knowledge of the requested trajectory. It is not a blinded trial, a fresh-context sample, or proof of host automatic skill selection.

## Research spot-check

Primary landing pages were independently reopened for [Clarify When Necessary](https://aclanthology.org/2025.findings-naacl.306/), [Vietnamese word segmentation](https://aclanthology.org/L08-1355/), [Classifier syntax in Vietnamese](https://link.springer.com/article/10.1007/s10831-018-9181-5), and the [Agent Skills specification](https://agentskills.io/specification). Their public abstracts or specification support the limited design motivations recorded in `docs/research.md`: proportional clarification, nontrivial Vietnamese word boundaries, noun-specific classifiers, and portable skill metadata. No claim of skill efficacy follows from these sources. The classifier source remains subscription-preview access only.

## Pending artifacts and limitations

At the time inspected, the root README and final run/provenance report were not available. The recorded summary still said token counts were `not_measured`. Release preparation was active; reassess those artifacts after the owner finishes them rather than interpreting this as their final state. In particular, link raw outputs to model/agent identity, exact dispatch instructions, time, loaded references, and skill hashes as required by the rubric. Report unavailable sampling or billing fields as unknown.

The original holdout cases have been inspected and a behavioral correction followed. They remain useful regression evidence but are no longer novel holdouts for later revisions. Collect new cases before claiming untouched holdout support for the revised skill.

No human native-speaker comprehension study, regional Vietnamese review, cross-model evaluation, long-session stress test, or host automatic selection test was performed. Source spot-checks did not independently audit every cited PDF or the complete official standard. The reviewer did not publish, install globally, access servers, restart processes, or change external systems.

## Follow-up during release preparation

- R1: resolved in the working tree. The example now says “A run must not be archived unless every check has passed and no hold is active.” Its explanation explicitly denies permission and automatic archival. English metadata is 0.1.2; the original full-run 0.1.1 evidence is archived. This review does not relabel that full-run evidence as 0.1.2 generation.
- R2: partially resolved at this inspection. `validate_binding` now checks raw responses, corpus prompts, requirements, language, and split before scoring. A new guard regression test was added before its implementation: the concurrent 15-test run had 14 passes and `test_prepare_cannot_reuse_ratings_for_changed_responses` failed. The owner was implementing the guard; this is an in-progress red test, not a final failure verdict.
- R3: scenario renamed `default-mode` in the script. The existing captured result still describes copied installation. A rerun or final report should use that accurate description.
- Token-count artifact now reports `measured`. That replaces the earlier pending observation; actual provider billing remains unmeasured.
- The dual-skill transcript was generated before the English 0.1.2 reference correction, with both entrypoint hashes recorded. That correction changes the English archival example, not the dialogue routing rule; the transcript is still accurately version-scoped evidence.

## Final focused verification

The owner completed the `prepare` guard. It now refuses changed packet/key data when `ratings-*.json` already exists and directs the maintainer to preserve the run and use a new results directory. The reviewer observed the final `python3 -m unittest discover -s tests -v` run: all 15 tests passed, including changed prompt, changed raw response, empty requirements, and prepare-with-stale-ratings checks. Together with `validate_binding`, this resolves R2 for the normal collection workflow. It is not a signed or adversary-resistant provenance system.

The reviewer inspected `evaluation/results/english-fix-forward.json`: fix01 and fix02 expressly deny that satisfied necessary conditions establish permission to archive. fix03 preserves the staging-only deletion prerequisite, production prohibition, and seven-day failed-check evidence retention, while clearly labeling the complete alternative as exceeding the short limit. No critical semantic defect was found in those outputs. Exact fix01/fix02/fix03 prompts were not yet present in the repository at this focused inspection; include them in the final provenance artifact for auditability. These focused outputs support the 0.1.2 correction; they do not replace a full novel holdout run.

The reviewer inspected `reader-summary.json`: each reader recovered 34/34 guided fields and 26/34 baseline fields. Interreader agreement was 34/34 in each arm. Agreement and correctness are properly separate; the baseline shows why agreement alone is insufficient. These are agent-reader results, not human comprehension evidence.

The owner also reported pinned official `skills-ref` validations passing. That was not independently rerun by this reviewer and is not included among reviewer-observed command results.
