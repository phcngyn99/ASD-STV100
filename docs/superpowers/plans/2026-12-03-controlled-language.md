# Controlled Technical Language Implementation Plan

> For agentic workers: use superpowers:executing-plans for inline implementation. Independent subagents provide baseline, guided evaluation, and review as required by writing-skills.

**Goal:** Deliver two independently installable, evidence-based communication skills.
**Architecture:** Self-contained packages under skills/; research and evaluations remain at repository root.
**Tech Stack:** Markdown, YAML, Python standard library, pinned validation and installation tools.
**Spec:** ../../design.md

## Global constraints

- Preserve meaning before brevity; protect exact technical payloads.
- Do not redistribute the ASD standard or dictionary.
- Do not publish externally or install globally.
- User requests autonomous completion; design and plan decisions do not require another approval round.
- The workspace is empty and has no Git repository. Use it directly; no worktree or commits are needed.

## Review focus

- Necessary conditions must not become sufficient conditions.
- Vietnamese chưa, đang, mới, chỉ, and không must retain scope and state.
- Both installed skills must not cause language oscillation or clarification loops.
- Installation must include every required reference without sibling dependencies.
- Evaluation must not turn missing scores, failed output generation, or character counts into passing results.

## Tasks

- [x] Research primary sources, versions, licensing notices, and adaptation limits; save docs/research.md.
- [x] Freeze evaluation/cases.json and collect baseline packets before authoring either skill.
- [x] Implement English entrypoint and references; compare fresh guided responses with baseline.
- [x] Implement Vietnamese entrypoint and references; compare fresh guided responses with baseline.
- [x] Run holdout and repeated ambiguity probes; independently reconstruct meaning from blinded responses.
- [x] Add reproducible validation, evaluation scoring, and isolated installation scripts with meaningful negative tests.
- [x] Run the full local validation suite, official skills-ref validation, and pinned npx installation checks.
- [x] Obtain an independent review; fix material defects; document results and limitations.
- [x] Complete README, usage examples, design decisions, maintenance instructions, and rights notices.

## Progress

Completed against the package state at the time. See docs/acceptance.md and evaluation/RESULTS.md for current evidence, version scope, and limitations. The main comparison is version 0.1.1; English 0.1.2 also passed a focused independent correction test. That revision passed structural validation, 17 tests, and six isolated installation checks. No publication performed.
