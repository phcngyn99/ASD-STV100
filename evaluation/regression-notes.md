# Regression found during semantic audit

The first Vietnamese guided response for vi02 added: “Các điều kiện này cho phép thử lại, không bắt buộc thử lại.”
This can promote necessary conditions to sufficient authorization. The blinded judge gave full credit, so the aggregate score alone missed the defect.
The author classified the extra statement as a material logical regression. The original response, ratings, and exact 0.1.0 skills are preserved under results/v0.1.0/.

Version 0.1.1 explicitly distinguishes necessity from sufficiency, permission, and obligation in both entrypoints, the shared interaction reference, and the Vietnamese example.
Retest both complete language batches with fresh agents. Preserve every new response, and evaluate the necessity rule explicitly during final review.
Do not replace or reinterpret the original ratings as though the first version passed this audit.

## English reference correction

Independent review subsequently found that the English worked example still added “You may archive”. English version 0.1.2 removes that permission wording and explicitly distinguishes necessary conditions from permission and automatic archival.
The complete 0.1.1 comparison is preserved under results/v0.1.1/. Three exact prompts are in focused-cases.json; generated responses are in results/english-fix-forward.json.
The reviewer confirmed the corrected outputs and source example. The full 0.1.1 pilot is not relabeled as a 0.1.2 run.

## Evaluation integrity correction

Independent review demonstrated that a response-only checksum could not prevent changed requests or regenerated packets from reusing old ratings.
The scorer now verifies raw responses and corpus prompts, requirements, language, and split. Preparation refuses changed packets when ratings already exist.
Negative tests demonstrate both failures before the corresponding fixes. See tests/test_validation.py and the final independent review.
