# Examples and failure modes

| Domain and request | Positive behavior | Negative behavior |
|---|---|---|
| Physics: Curie point | Same sampled region: ordered local moments below the transition, weaker alignment while heating, lost long-range order above it; highlight changed directions. | Arrows disappear as though local moments ceased to exist; all metal becomes nonmagnetic; a rewind claims cooling restores the original magnet. |
| LLMs: context handling | Separate supplied context, model, output, and any external retrieval; show one selection/truncation change and label system-dependent behavior. | Present every LLM as a fixed sliding window or claim model weights automatically store every conversation. |
| Git troubleshooting | Ask for missing decisive error evidence; illustrate possible branch divergence as a hypothesis, preserve the exact command, put preservation steps before mutations. | Diagnose divergence from the command alone or prescribe reset/merge as universally safest. |
| Quantitative comparison | Chart supplied values with labels, units, uncertainty, and a common scale. | Invent values or compare bars with inconsistent scales. |
| Everyday process: packing | Short checklist for simple needs; spatial packing diagram when placement matters. | Unnecessary multi-step animation for a three-item list. |
| Vietnamese explanation | Vietnamese captions and text alternatives with diacritics; preserve exact API names. | English captions forced by an English identifier in the prompt. |
| One-line command / JSON-only output | Return the requested exact form, with no unsolicited visual wrapper. | Break machine parsing to insert a diagram or caption. |

### Curie demonstration storyboard

1. Below the Curie point: show local magnetic moments within one domain, predominantly aligned. Caption: 'Inside one domain, neighboring magnetic moments tend to align.'
2. Heating, still below: preserve positions; change directions to illustrate thermal fluctuations and weaker alignment. Caption: 'Thermal fluctuations disrupt alignment; the domain’s magnetization weakens.'
3. Above: show disordered directions, with local moments still present. Caption: 'Long-range magnetic order is lost. Local moments remain; the material is now paramagnetic.'

Label it a simplified conceptual snapshot with no applied magnetic field, not a quantitative simulation. Do not equate one ordered domain with guaranteed net magnetization of an entire sample. Paramagnetic material can still respond to an applied field. Do not claim all short-range correlations vanish exactly at the transition.

Physics sources: [Georgia State HyperPhysics](https://hyperphysics.phy-astr.gsu.edu/hbase/Solids/ferro.html) and [UCSB magnetic-materials demonstration](https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/68.69.html).
