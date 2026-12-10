# asdstv100 — tldr by default — Implementation Plan

> **For the executor:** REQUIRED SUB-SKILL: use `executing-plans` to implement this plan task-by-task. TDD governs every step.

**Goal:** the nudge requests the tldr presentation by default; released as `v0.2.1` and installed globally under the updated pin.

**Architecture:** one sentence added to `BOOTSTRAP_BODY`; everything else untouched. See `docs/superpowers/design/2026-12-10-asdstv100-tldr-default.md`.

**Working directory:** `.worktrees/asdstv100-tldr-default` (branch `feature/asdstv100-tldr-default`, from `develop` @ `c79ac60`).

**Environment notes:** `python3`; `check_install.py` last then `git restore evaluation/results/installation.json`; imperative commit messages.

---

### Task 1: Content test (RED)

**Files:** Modify: `tests/plugin_smoke.test.mjs`

**Step 1: Add the test** (append):

```js
test('requests the tldr default presentation', () => {
  assert.match(BOOT, /prefer \$tldr on every substantive reply/i);
  assert.match(BOOT, /answer first, one compact table or sketch/i);
  assert.match(BOOT, /expand beyond it only when the user asks for detail/i);
});
```

**Step 2: Run** — `node --test tests/plugin_smoke.test.mjs`; Expected: 27 tests, the new one FAILS, the other 26 pass.

**Step 3: Commit** — `git commit -m "Add the tldr default content test"` (after `git add`).

---

### Task 2: Nudge text (GREEN)

**Files:** Modify: `.opencode/plugins/asdstv100.js`

**Step 1:** In `BOOTSTRAP_BODY`, after the `- vfc — …` line and before the `Composition:` paragraph, insert:

```
Default presentation: prefer $tldr on every substantive reply — answer first, one compact table or sketch, short caveats after; expand beyond it only when the user asks for detail or the meaning requires it.
```

**Step 2: Run** — `node --test tests/plugin_smoke.test.mjs`; Expected: all 27 pass (including no-`MUST`, marker pair, composition line).

**Step 3: Commit** — `git commit -m "Prefer the tldr presentation by default"`.

---

### Task 3: Version and docs

**Files:** `package.json` (version `0.2.1`), `README.md` (spec examples `#v0.2.0` → `#v0.2.1`), `docs/decisions.md` (append one sentence to the asdstv100 entry: the owner later directed a tldr-default nudge line, released in v0.2.1 — superseding the check-first choice recorded above).

**Verify:** `python3 scripts/check_privacy.py`; `grep -c "v0.2.0" README.md package.json` exits 1 (zero matches).

**Commit:** `git commit -m "Release v0.2.1 with the tldr default"`.

---

### Task 4: Battery, harness, release, install

**Step 1: Battery** — privacy, unittest, validate, node check + 27 tests, install-check last, restore evidence file. Tree clean.

**Step 2: Harness** — standalone run on the worktree copy: clean load, zero failures.

**Step 3: Flip MEMORY steps in-task. After the review pair and the gate:**
- Merge into `develop`; fast-forward `main`; `git tag v0.2.1 && git push origin main v0.2.1`.
- Global config: the asdstv100 entry moves to `#v0.2.1`.
- Verify: `opencode plugin list` shows the tag; the installed cache copy contains the new nudge line (`grep -c "prefer \$tldr on every substantive reply"` ≥ 1); service log clean.
- Chore branch: flip the final MEMORY step, archive the bullet, move the plan doc; merge; push main (owner-directed release flow).
