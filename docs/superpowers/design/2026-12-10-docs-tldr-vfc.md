# Docs in tldr and vfc — design

## TL;DR

Every document leads with a tldr block and uses vfc structure; the treatment is additive and removes no facts.

| Aspect | Decision |
| --- | --- |
| Scope | All 13 docs: 6 living + 7 dated records |
| Mechanism | `## TL;DR` block (answer + table) inserted after each title; bodies preserved verbatim |
| Records | Shared plugin chain table makes the supersede/active timeline visible |
| Provenance | Nothing re-dated, weakened, or deleted; no `MUST` language added |

Caveat: a tldr block that cannot be written without dropping a condition must include the condition (tldr's own contract).

Date: 2026-12-10. Status: directed by the owner ("update the docs, all docs must be in tldr and vfc").

## Intent and why

Every document in the repository must lead the way the `tldr` skill leads a reply — answer or core concept first, one compact table or sketch, short caveats — and use `vfc`'s discipline where relationships are easier to see than to read. The docs currently open with dated prose paragraphs; a reader needs several screens to learn what a document decides.

## The treatment (additive, never destructive)

Each of the 13 documents gains:

1. **A `TL;DR` block directly under the title** — one short paragraph stating the document's decision or answer, plus one compact table (status, key facts, or the options chosen). Written to the tldr contract: answer first, table, then caveats — nothing dropped.
2. **vfc structure where prose was dense** — parallel facts converted to two/three-column tables, sequences to small labeled lists or ASCII sketches where a relationship matters. No decorative tables; simple facts stay prose.
3. **The existing body preserved below**, unedited except where a table now carries facts that a duplicated sentence stated (dedup only when meaning is untouched).

Scope: `README.md`, `docs/design.md`, `docs/decisions.md`, `docs/acceptance.md`, `docs/research.md`, `docs/vfc.md`, and the seven dated records under `docs/superpowers/design/`. The dated records keep their full narrative (provenance); their new TL;DR block sits above it.

## Boundaries

- No fact is removed, weakened, or re-dated. A tldr block that cannot be written without dropping a condition is written to include it.
- No `MUST`-style enforcement language introduced.
- No content changes to skills, plugin, CI, or code — docs only.
- The tldr blocks in the dated records state the record's decision and current status (including "superseded by X" where a later record reversed it — five plugin records chain into one timeline; the chain is made visible).

## Verification

- Every doc starts with `## TL;DR` (or `# TL;DR` for README) within its first three lines.
- Every TL;DR block contains at least one table or labeled sketch.
- Privacy gate clean; structural validation green; no stale references introduced.
- Review: a reviewer subagent checks each doc for the pattern and for fact preservation against the prior version (diff shows additions, not removals).

## Decision log

- D1 — Additive TL;DR blocks over full-content preservation. Alternative: compress records into the new format. Chosen: provenance and meaning preservation outrank brevity in records; tldr's own contract says never silently drop content.
- D2 — The five plugin design records get a shared chain table in each TL;DR (record → what it decided → current status), so the reversal history is visible at a glance.
- D3 — README leads with a quick-facts table (name, version, install, skills, verification) before any prose.
