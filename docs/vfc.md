# Visual-First Communication (VFC)

## TL;DR

VFC makes explanations visible: meaningful visuals, progressive steps, short supporting text — and it never distorts a fact to fit a picture.

| Use VFC for | Skip VFC for |
| --- | --- |
| Explanations, comparisons, troubleshooting that benefit from visible structure | Simple facts, exact quotations, machine-readable output |
| Change over time, mechanisms, stepwise procedures | Cases where a table would be decoration |

Caveat: a created file is not necessarily a displayed file — delivery and rendering are checked separately; no learning benefit is claimed without measurement.

VFC communicates through meaningful visuals, progressive changes, and short supporting bullets. It preserves exact formats and simple answers. It supports English and Vietnamese without requiring other skills.

## Package and usage

The portable package is [skills/vfc](../skills/vfc/SKILL.md). Copy that complete folder into a host's documented skill location, or provide its instructions through a supported persistent instruction mechanism. Verify the host's current setup instructions first.

Example requests:

- “Explain how an LLM handles context.”
- “Giải thích cache và origin bằng tiếng Việt.”
- “Compare these three durations: 2 s, 4 s, 6 s.”

In Codex, explicit invocation uses the skill ID: “Use $vfc to explain the Curie point step by step.” Other hosts may use different syntax. For default use, follow the [activation guidance](../skills/vfc/references/activation.md). Installation, discovery, loading, and compliance are separate. Inspect a loading trace when available; output style alone is insufficient evidence.

## Formats

Interactive HTML updates one scene with manual controls and opt-in playback. Image-only delivery uses stable numbered frames, one teaching frame per turn unless the user requests otherwise. Diagram and text fallbacks preserve meaning. A file that can be created is not necessarily a file the host can display inline.

Try the [standalone walkthrough](../skills/vfc/assets/walkthrough.html). It needs a browser with JavaScript; a text fallback is included for disabled scripts. It uses no CDN or private host APIs.

## Validation and limitations

Run `python3 scripts/validate_vfc.py` and `python3 -m unittest discover -s tests -p 'test_vfc_validation.py' -v` from the repository root. These structural tests do not prove teaching effectiveness or rendered correctness.

See [observed results](../evaluation/vfc/RESULTS.md) for behavioral outputs, render checks, host coverage, and blocked checks. The package is installed for Codex in the current environment. That does not prove it loads on every turn or works across other agents. No clinical or measured learning benefit is claimed.
