# ASD skills plugin — all request shapes — Implementation Plan

> **For the executor:** REQUIRED SUB-SKILL: use `executing-plans` to implement this plan task-by-task. TDD governs every step.

**Goal:** the ASD plugin registers its contained nudge callback on `context`, `compaction`, and `generate`, matching the superpowers plugin, so the prompt prefix is identical on every request shape (superpowers #2391).

**Architecture:** one extracted `inject` callback inside `setup()`, registered in a loop over the three hook names, each registration individually contained. Callback body unchanged. See `docs/superpowers/design/2026-12-10-asd-plugin-shapes.md`.

**Tech stack:** plain Node ESM, `node:test`, existing Python battery, `opencode run --standalone` live check.

**Working directory:** `.worktrees/asd-plugin-shapes` (branch `feature/asd-plugin-shapes`, from `develop` @ `7e9d317`). All paths relative to it.

**Environment notes:** use `python3` (no `python` on PATH); run `check_install.py` last and `git restore evaluation/results/installation.json` afterwards — it leaves local worktree paths in the tracked evidence file (known issue); commit messages are imperative sentences.

---

### Task 1: Shape tests (RED)

**Files:**
- Modify: `tests/plugin_smoke.test.mjs`

**Step 1: Replace the registration test**

Replace the test `setup registers exactly one context hook on a healthy host` with:

```js
test('setup registers context, compaction and generate hooks on a healthy host', async () => {
  const calls = [];
  await plugin.setup({ session: { hook: (name, fn) => calls.push([name, fn]) } });
  assert.equal(calls.length, 3);
  assert.deepEqual(calls.map(([name]) => name).sort(), ['compaction', 'context', 'generate']);
  for (const [, fn] of calls) assert.equal(typeof fn, 'function');
});

test('every registered shape injects and is marker-idempotent', async () => {
  const registered = [];
  await plugin.setup({ session: { hook: (name, fn) => registered.push([name, fn]) } });
  for (const [name, fn] of registered) {
    const id = nextSessionID(`shape-${name}`);
    const system = [];
    await fn({ sessionID: id }, { system });
    assert.equal(system.length, 1, `${name} must inject`);
    assert.ok(system[0].text.startsWith('<extremely_important>'));
    const guarded = [{ type: 'text', text: '<extremely_important>quoted</extremely_important>' }];
    await fn({ sessionID: nextSessionID(`shape-${name}`) }, { system: guarded });
    assert.equal(guarded.length, 1, `${name} must not double-inject past the marker guard`);
  }
});
```

**Step 2: Run the suite to verify the new tests fail**

Run: `node --test tests/plugin_smoke.test.mjs`
Expected: the registration test fails (`calls.length` is 1, not 3); the per-shape test fails at `compaction` (undefined callback or missing registration).

**Step 3: Commit the red tests**

```bash
git add tests/plugin_smoke.test.mjs
git commit -m "Add request-shape tests for the ASD plugin"
```

---

### Task 2: Register on all three shapes (GREEN)

**Files:**
- Modify: `.opencode/plugins/asd-skills.js`

**Step 1: Extract the callback and loop the registrations**

In `setup`, replace the single `try { await ctx.session.hook('context', async (input, output) => { ... }); } catch ...` block with:

```js
    const inject = async (input, output) => {
      try {
        const system = output?.system ?? input?.system;
        if (!Array.isArray(system)) return;
        const first = system[0];
        const firstText = typeof first === 'string' ? first : first?.text ?? '';
        if (firstText.includes(MARKER_OPEN) && firstText.includes(MARKER_CLOSE)) return;
        if (await isChildSession(client, input?.sessionID)) return;
        system.push({ type: 'text', text: buildBootstrap() });
      } catch (error) {
        console.error('[asd-skills] injection failed, skipping:', error?.message ?? error);
      }
    };
    for (const hookName of ['context', 'compaction', 'generate']) {
      try {
        await ctx.session.hook(hookName, inject);
      } catch (error) {
        console.error(`[asd-skills] hook registration failed (${hookName}), plugin inert for this shape:`, error?.message ?? error);
      }
    }
```

The entry guard, `client` binding, `isChildSession`, `buildBootstrap` and the marker scheme are untouched.

**Step 2: Run the suite to verify all tests pass**

Run: `node --test tests/plugin_smoke.test.mjs`
Expected: all tests pass, none skipped.

**Step 3: Commit**

```bash
git add .opencode/plugins/asd-skills.js
git commit -m "Register the nudge on context, compaction and generate"
```

---

### Task 3: Full battery and live check

**Step 1: Battery**

```bash
python3 scripts/check_privacy.py
python3 -m unittest discover -s tests
python3 scripts/validate.py
node --check .opencode/plugins/asd-skills.js
node --test tests/plugin_smoke.test.mjs
python3 scripts/check_install.py
git restore evaluation/results/installation.json
```
Expected: privacy clean; unittest OK; validate silent-success; node check silent; all mjs tests pass; install-check exit 0; tree clean after the restore.

**Step 2: Standalone live check**

```bash
rm -rf "${TMPDIR:-/tmp}/asd-plugin-shapes-check"
mkdir -p "${TMPDIR:-/tmp}/asd-plugin-shapes-check/.opencode/plugins"
cp .opencode/plugins/asd-skills.js "${TMPDIR:-/tmp}/asd-plugin-shapes-check/.opencode/plugins/"
cd "${TMPDIR:-/tmp}/asd-plugin-shapes-check" && opencode run --standalone --print-logs "hi" 2>&1 | grep -iE "loading plugin|failed to load" | head -10
```
Expected: exactly one `loading plugin` line for the copy; zero `failed to load` lines. (Gateway-env model errors are test artifacts.)

**Step 3: Flip the MEMORY step and push-free finish**

```bash
git status --short   # empty
```
The merge back into `develop` happens through `finishing-a-development-branch` after review, not inside this plan. No push to any remote.
