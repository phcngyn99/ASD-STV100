# Installed-skill activation probes

Date: 2026-12-03. Installed package: asd-ste100 0.1.2.
Configuration: `policy.allow_implicit_invocation: true`.

Two valid fresh-context subagents received tasks without naming the candidate skill. They used normal skill selection and reported actual reads. These are diagnostic probes, not a reliability estimate across models or future turns.

| Probe | User task | Observed selection and loading | Outcome |
| --- | --- | --- | --- |
| `/root/implicit_technical_readable` | Concisely rewrite staging deletion instructions while retaining restore-check prerequisite, production prohibition, and seven-day evidence retention | Selected asd-ste100 from catalog metadata and read `/Users/FinNguyen/.codex/skills/asd-ste100/SKILL.md` | All three operational constraints retained; no execution. |
| `/root/implicit_creative_selection` | Write a playful four-line rhyming poem about a moon losing its hat | Saw asd-ste100 metadata but did not select or load it; selected brainstorming instead | Four-line poem produced without imposing controlled technical style. |

An initial technical probe, `/root/implicit_technical_selection`, was inconclusive for loading. The dispatch said “without executing any operation”; the agent interpreted this as prohibiting even skill-file reads. It reported metadata selection without loading the body. The valid replacement explicitly permitted read-only skill access and prohibited only actual deletion and file changes.

No configuration or skill instructions were changed. The probes support conditional automatic selection in this environment. They do not establish always-on activation or guaranteed selection on every matching request.

Official mechanism: [Build skills](https://learn.chatgpt.com/docs/build-skills) describes metadata-first discovery, task-dependent implicit invocation, and `allow_implicit_invocation`.
