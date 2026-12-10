# tldr 0.1.7 — one-word lead layout — Implementation Plan

> **For the executor:** REQUIRED SUB-SKILL: use `executing-plans` to implement this plan task-by-task.

**Goal:** the tldr skill's answer layout becomes one-word lead → table/sketch → longer answer (ten-second read); released to all hosts as skill 0.1.7 and plugin v0.2.2.

**Working directory:** `.worktrees/tldr-layout` (branch `feature/tldr-layout`, from `develop` @ `a9a7a84`).

---

### Task 1: SKILL.md edit

**Files:** Modify: `skills/tldr/SKILL.md` (version `0.1.6` → `0.1.7`)

**Step 1:** Replace point 1 of "Select and present" with:

```
1. Identify the one thing the reader needs to understand or decide. Lead with a one-word answer — yes, no, a number, a name — whenever one word can carry the verdict; when no single word can answer, use the shortest phrase that does.
```

**Step 2:** Replace point 4 with:

```
4. Include exactly one compact table or one small ASCII diagram in every answer — no exceptions. The order is fixed: the one-word lead, then a small two- or three-column table for parallel facts, options, states, or steps (or a minimal labeled ASCII sketch when a relationship or sequence matters more than the facts themselves), then the longer answer — a short paragraph or up to three bullets that stays within the ten-second read and carries conditions, exceptions, caveats, or the next action; do not fold those into table cells to avoid the list. A single-fact answer still gets a table: one row, the fact and its state or timestamp. Keep the visual small; it presents the facts already stated, it never replaces the answer. Omit greetings, recaps, background, repeated conclusions, optional examples, and offers to expand. Explain an essential unfamiliar term in place.
```

**Step 3:** In the frontmatter, `version: "0.1.6"` → `version: "0.1.7"`.

**Step 4: Verify and commit**

```bash
python3 scripts/check_privacy.py && python3 scripts/validate.py && python3 -m unittest discover -s tests 2>&1 | tail -2
git add skills/tldr/SKILL.md && git commit -m "Lead the tldr answer with one word (0.1.7)"
```

---

### Task 2: Refresh the copy installs

**Files:** `.agents/skills/tldr/*` (and `.claude/skills/tldr/*` when present) — snapshots of `skills/tldr`.

**Step 1:** Rerun the documented install command for this host set:

```bash
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$PWD" --skill tldr --agent codex claude-code opencode --copy --yes
```

(From the repository root; `--agent opencode` covers `.agents/skills/`. Adjust to exactly what `scripts/check_install.py` and the README document.)

**Step 2: Verify the copy matches the source**

```bash
diff skills/tldr/SKILL.md .agents/skills/tldr/SKILL.md && echo "copies in sync"
```

**Step 3: Commit** — `git add -A && git commit -m "Refresh the tldr copy installs (0.1.7)"`.

---

### Task 3: Plugin release carrier (v0.2.2)

**Files:** `package.json` (`0.2.1` → `0.2.2`), `README.md` (spec examples `#v0.2.1` → `#v0.2.2`).

**Step 1:** Edit both; verify `grep -c "v0.2.1" README.md package.json` exits 1 (zero matches) and `grep -c "0.1.6" skills/tldr/SKILL.md` exits 1.

**Step 2: Battery** — privacy, unittest, validate, node check + 27 node tests, install-check last + restore the evidence file; tree clean.

**Step 3: Commit** — `git commit -m "Release v0.2.2 carrying tldr 0.1.7"`.

---

### Task 4: Review pair, merge, release, install

- `requesting-code-review` over the range (requirements: only points 1 and 4 and the version changed in the skill; copies in sync; plugin version bumped), then `receiving-code-review`.
- After the gate: merge to `develop`, fast-forward `main`, `git tag v0.2.2`, push main + tag, update the global pin to `asdstv100@…#v0.2.2`, verify `opencode plugin list` shows the tag and the installed cache copy's `skills/tldr/SKILL.md` carries the new point 1.
- Chore branch: flip the final MEMORY step, archive bullet + plan doc, merge, push.
