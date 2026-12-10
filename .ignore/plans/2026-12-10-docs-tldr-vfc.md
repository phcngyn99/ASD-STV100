# Docs in tldr and vfc — Implementation Plan

> **For the executor:** REQUIRED SUB-SKILL: use `executing-plans` to implement this plan task-by-task. Docs-only; no TDD (no code changes). Verification is the pattern check, privacy gate, and review.

**Goal:** all 13 documents lead with a tldr block (answer + compact table) and use vfc structure, with zero facts removed.

**Working directory:** `.worktrees/docs-tldr-vfc` (branch `feature/docs-tldr-vfc`, from `develop` @ `4779214`).

**Verification per task:** `python3 scripts/check_privacy.py`, `python3 scripts/validate.py`, and the pattern grep: every edited doc contains `TL;DR` in its first three lines and at least one table row (`|`) or sketch. Commit per task.

---

### Task 1: README.md

Add under the title: `# TL;DR` section — one paragraph (what the repo is: four communication skill packages + the `asdstv100` OpenCode plugin v0.2.1) and a quick-facts table (Name `asdstv100` v0.2.1 · Install `plugins: ["asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.2.1"]` · Skills `asd-ste100, asd-stv100, tldr, vfc` · Registration plugin registers all four · Verification 27 node tests + battery). Keep every existing section below unchanged.

Commit: `Lead README with the tldr quick facts`.

---

### Task 2: docs/design.md, docs/decisions.md

- design.md: TL;DR block — what the repo is (ASD-STE100/STV100-informed communication skill packages + the plugin) with a two-column table (Component → Role) covering the four skills, the plugin, CI, and releases.
- decisions.md: TL;DR block — table of decisions (Decision · Status) listing: controlled-language packages (active), CI + releases (active), asd-skills plugin (superseded), asdstv100 plugin (active, supersedes), tldr default (active, v0.2.1). Keep all entries verbatim below.

Commit: `Lead the design and decisions docs with tldr blocks`.

---

### Task 3: docs/acceptance.md, docs/research.md, docs/vfc.md

- acceptance.md: TL;DR — what was audited, result, scope limitation (one sentence each) + a small evidence table.
- research.md: TL;DR — the source register's conclusion + a table of the source classes.
- vfc.md: TL;DR — what VFC is and when to use it, as a two-row table (Use for / Skip for).

Commit: `Lead the remaining living docs with tldr blocks`.

---

### Task 4: The seven dated records (docs/superpowers/design/*)

Each gains a TL;DR block: one sentence (what was decided) + the shared chain table (Record · Decision · Status) — the plugin timeline: asd-plugin (superseded by asdstv100) → hardening (active) → shapes (active) → guard (active) → asdstv100 (active) → tldr-default (active, v0.2.1) → docs-tldr-vfc (this record). Plus, per record, one table capturing its decision log if the log is prose (e.g., D1–D4 rows). Bodies preserved.

Commit: `Lead the dated design records with tldr blocks and the chain table`.

---

### Task 5: Verification battery

- `python3 scripts/check_privacy.py && python3 scripts/validate.py` — clean.
- Pattern check: `for f in README.md docs/*.md docs/superpowers/design/*.md; do head -3 "$f" | grep -q "TL;DR" || echo "MISSING: $f"; done` — expect no output.
- Flip the MEMORY step; commit.

---

### Task 6: Review pair, merge, housekeeping

- `requesting-code-review` subagent over the range with requirements (pattern present, zero removals in the diff of facts, tables truthful); `receiving-code-review`.
- After the gate: merge to `develop`, fast-forward `main`, push, archive via chore branch (bullet + plan doc).
