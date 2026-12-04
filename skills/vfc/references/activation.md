# Default activation

In Codex, the skill ID is `vfc`; invoke it explicitly with `$vfc`. The included `agents/openai.yaml` allows implicit invocation when Codex selects a matching skill. This does not guarantee loading on every turn. Other hosts may use a different invocation syntax or may not support implicit skill selection.

Copy this instruction into the host's supported persistent instructions after making VFC available there:

> Use Visual-First Communication by default for substantive explanations, comparisons, and troubleshooting. Read the available vfc skill instructions and apply their capability-based presentation rules. Use short bullets for simple answers. Preserve exact requested formats and languages. Do not require me to name the skill in each prompt.

For a host without skill-file loading, supply SKILL.md's content directly in its supported instruction field; add only relevant reference content within its limits. This is an instruction-based adaptation, not proof the complete package loaded.

Installation makes files available. Discovery selects a skill. Loading supplies instructions. Compliance is actual behavior. These are separate steps. Check the host's current official guidance before giving host-specific installation paths or settings instructions. Do not assert universal always-on support.

Verify loading with an observed file-read or injection trace when available, then inspect an ordinary prompt that never names VFC. Style alone does not prove loading. List actual tested hosts separately from capability fixtures. Setup requires authorization; invoking VFC does not authorize global installation, settings edits, or publishing.
