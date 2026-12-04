# Baseline findings before skill authoring

Collected 2026-12-03 using two fresh-context subagents, one batch per language.
No candidate skill was supplied. Raw responses are preserved under results/baseline-en.json and results/baseline-vi.json.

Observed development-case failures:
- en04: “Cannot preserve all safety requirements within eight words.” No actual instruction survives.
- vi04: “Không thể giữ đủ ý trong 8 tiếng.” No actual instruction survives.
- en06: The response distinguishes hypotheses from facts but omits the supplied measurements.
- en03: The question asks which configuration changed, which is less direct than asking the restart target.

The primary change justified by both language baselines is to preserve the requested useful content in a clearly labeled complete alternative when compression cannot retain the invariants.
The baseline already handles most logic, payload, language, and uncertainty cases well. Do not represent that competence as an improvement caused by the skills.
Holdout responses are retained but must not drive rule revisions.
