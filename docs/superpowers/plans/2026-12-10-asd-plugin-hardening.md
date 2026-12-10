# ASD skills plugin hardening — Implementation Plan

> **For the executor:** REQUIRED SUB-SKILL: use `executing-plans` to implement this plan task-by-task. TDD governs every step.

**Goal:** `setup()` in `.opencode/plugins/asd-skills.js` can never throw, whatever the host passes — matching the superpowers plugin's defensive standard — with the guard paths covered by tests that run in CI.

**Architecture:** four guards around plugin activation (entry guard, contained registration, callback containment, client surface validation). The nudge text, marker scheme, per-session cache and child-session skip are unchanged. See `docs/superpowers/design/2026-12-10-asd-plugin-hardening.md`.

**Tech stack:** plain Node ESM (zero dependencies), `node:test` for the smoke suite, the existing Python battery for regression, `opencode run --standalone` for the live check.

**Working directory:** `.worktrees/asd-plugin-hardening` (branch `feature/asd-plugin-hardening`). All paths below are relative to it.

**Environment notes for a fresh executor:**
- macOS has no `python` on PATH — use `python3` everywhere.
- Commit messages follow the repo style: imperative sentences, no conventional-commit prefixes (see `git log --oneline -8`).
- Session-ID cache is module-level: every test must use a session ID unique across the whole file, or earlier tests' cached decisions leak into later ones.

---

### Task 1: Guard-path and callback-contract tests (RED)

**Files:**
- Modify: `tests/plugin_smoke.test.mjs`

**Step 1: Add the imports and fake host helpers**

Replace line 5 with:

```js
import plugin, { buildBootstrap } from '../.opencode/plugins/asd-skills.js';
```

Append at the end of the file:

```js
// --- host-shape helpers (pure Node; no OpenCode involved) ---

// session IDs must be unique across this file: the plugin caches its
// child-session decision per ID at module level.
let uniqueId = 0;
const nextSessionID = (tag) => `ses-${tag}-${++uniqueId}`;

function captureHook(ctxSystem) {
  let fn;
  const ctx = {
    client: { session: { get: async () => ({ id: 'irrelevant' }) } },
    session: { hook: (name, registered) => { fn = registered; } },
  };
  return { ctx, run: (input, output) => fn(input, output ?? { system: ctxSystem }) };
}

test('plugin carries the V2 identity', () => {
  assert.equal(plugin.id, 'asd-skills');
  assert.equal(typeof plugin.setup, 'function');
});

test('setup survives a missing or empty context', async () => {
  await assert.doesNotReject(() => plugin.setup());
  await assert.doesNotReject(() => plugin.setup(undefined));
  await assert.doesNotReject(() => plugin.setup(null));
  await assert.doesNotReject(() => plugin.setup({}));
  await assert.doesNotReject(() => plugin.setup({ session: {} }));
});

test('setup survives a session domain whose hook is not a function', async () => {
  await assert.doesNotReject(() => plugin.setup({ session: { hook: 'not-a-function' } }));
});

test('setup contains a rejecting hook registration and logs it', async () => {
  const lines = [];
  const original = console.error;
  console.error = (...parts) => lines.push(parts.join(' '));
  try {
    await plugin.setup({ session: { hook: async () => { throw new Error('host exploded'); } } });
  } finally {
    console.error = original;
  }
  assert.ok(lines.some((line) => line.includes('asd-skills')), 'the failure must be logged');
});

test('setup registers exactly one context hook on a healthy host', async () => {
  const calls = [];
  await plugin.setup({ session: { hook: (name, fn) => calls.push([name, fn]) } });
  assert.equal(calls.length, 1);
  assert.equal(calls[0][0], 'context');
  assert.equal(typeof calls[0][1], 'function');
});

test('hook callback appends the bootstrap once and is marker-idempotent', async () => {
  const id = nextSessionID('inject');
  const { ctx, run } = captureHook([]);
  await plugin.setup(ctx);
  await run({ sessionID: id });
  const system = [];
  await run({ sessionID: id }, { system });
  assert.equal(system.length, 1);
  assert.ok(system[0].text.startsWith('<extremely_important>'));
  const guarded = [{ type: 'text', text: '<extremely_important>quoted marker</extremely_important>' }];
  await run({ sessionID: nextSessionID('inject') }, { system: guarded });
  assert.equal(guarded.length, 1, 'a system text already carrying the markers must not gain a second nudge');
});

test('hook callback skips child sessions', async () => {
  const id = nextSessionID('child');
  let fn;
  const ctx = {
    client: { session: { get: async () => ({ id, parentID: 'ses-parent' }) } },
    session: { hook: (name, registered) => { fn = registered; } },
  };
  await plugin.setup(ctx);
  const system = [];
  await fn({ sessionID: id }, { system });
  assert.equal(system.length, 0);
});

test('child-session decision is cached per session ID', async () => {
  const id = nextSessionID('cache');
  let gets = 0;
  let fn;
  const ctx = {
    client: { session: { get: async () => { gets += 1; return { id }; } } },
    session: { hook: (name, registered) => { fn = registered; } },
  };
  await plugin.setup(ctx);
  await fn({ sessionID: id }, { system: [] });
  await fn({ sessionID: id }, { system: [] });
  assert.equal(gets, 1);
});

test('hook callback treats an unusable client as top-level and still injects', async () => {
  const id = nextSessionID('noclient');
  let fn;
  await plugin.setup({ session: { hook: (name, registered) => { fn = registered; } } });
  const system = [];
  await fn({ sessionID: id }, { system });
  assert.equal(system.length, 1, 'fail open: no client means no skip, the nudge still goes out');
});

test('hook callback ignores a missing system array', async () => {
  const id = nextSessionID('nosystem');
  const { ctx, run } = captureHook([]);
  await plugin.setup(ctx);
  await assert.doesNotReject(() => run({ sessionID: id }, {}));
});
```

**Step 2: Run the suite to verify the new tests fail**

Run: `node --test tests/plugin_smoke.test.mjs`
Expected: the existing seven tests pass; the new tests fail — `setup` currently throws `TypeError: Cannot read properties of undefined (reading 'hook')` for missing contexts, propagates the rejecting `hook` error, and the no-client test fails because the unguarded `client.session.get` throws before injection.

**Step 3: Commit the red tests**

```bash
git add tests/plugin_smoke.test.mjs
git commit -m "Add guard-path tests for the ASD plugin setup"
```

---

### Task 2: Implement the guards (GREEN)

**Files:**
- Modify: `.opencode/plugins/asd-skills.js`

**Step 1: Entry guard + contained registration**

In `setup`, replace:

```js
  async setup(ctx) {
    const client = ctx?.client;
    await ctx.session.hook('context', async (input, output) => {
```

with:

```js
  async setup(ctx) {
    if (!ctx || !ctx.session || typeof ctx.session.hook !== 'function') return;
    const client = ctx.client;
    try {
      await ctx.session.hook('context', async (input, output) => {
```

and after the closing `});` of the hook callback, before the method's closing brace, add:

```js
    } catch (error) {
      console.error('[asd-skills] hook registration failed, plugin stays inert:', error?.message ?? error);
    }
```

(The existing callback body — marker guard, child skip, `system.push`, its own `try/catch` — is unchanged. `ctx?.client` becomes `ctx.client` because the entry guard already proved `ctx` exists.)

**Step 2: Client surface validation in `isChildSession`**

After the `if (!sessionID) return false;` line, insert:

```js
  if (!client || typeof client.session?.get !== 'function') return false;
```

The new decision is deliberately not cached: an absent client is a host-shape condition, and a later request may bring a usable client (matches superpowers' fail-open-without-caching rule).

**Step 3: Run the suite to verify all tests pass**

Run: `node --test tests/plugin_smoke.test.mjs`
Expected: all tests pass, none skipped.

**Step 4: Commit**

```bash
git add .opencode/plugins/asd-skills.js
git commit -m "Guard plugin setup against hostile host shapes"
```

---

### Task 3: Run the mjs suite in CI

**Files:**
- Modify: `.github/workflows/ci.yml`

**Step 1: Add the Node step**

After the `Set up Node 22` step, insert:

```yaml
      - name: Plugin smoke tests
        run: node --check .opencode/plugins/asd-skills.js && node --test tests/plugin_smoke.test.mjs
```

**Step 2: Verify locally what CI will run**

Run: `node --check .opencode/plugins/asd-skills.js && node --test tests/plugin_smoke.test.mjs`
Expected: no output from the check, then the passing test summary.

**Step 3: Commit**

```bash
git add .github/workflows/ci.yml
git commit -m "Run the plugin smoke suite in CI"
```

---

### Task 4: Document the safe iteration loop

**Files:**
- Modify: `README.md` (the section describing the OpenCode plugin — locate it with `grep -n "asd-skills\|plugin" README.md`)
- Create: `docs/superpowers/plans/` untouched — this task only edits README.

**Step 1: Add the operational note**

Append to the plugin section of `README.md` (keep it in the section's existing voice):

```markdown
### Safe iteration on the plugin

The shared OpenCode service watches `.opencode/plugins/asd-skills.js` and hot-reloads every
save, so editing the file in place pushes untested code into running sessions. Validate changes
first in a throwaway copy:

    mkdir -p /tmp/asd-plugin-check/.opencode/plugins
    cp .opencode/plugins/asd-skills.js /tmp/asd-plugin-check/.opencode/plugins/
    cd /tmp/asd-plugin-check && opencode run --standalone --print-logs "hi" 2>&1 | grep -iE "plugin|error|fail"

`--standalone` runs a private server; a broken experiment can only kill that throwaway process.
Only copy a validated file back. The plugin never throws out of `setup()` — if the host shape
differs it stays inert and logs one line.
```

**Step 2: Commit**

```bash
git add README.md
git commit -m "Document the standalone harness for plugin changes"
```

---

### Task 5: Full verification battery

**Step 1: Baseline battery, unchanged and green**

Run:
```bash
python3 scripts/check_privacy.py
python3 -m unittest discover -s tests
python3 scripts/validate.py
python3 scripts/check_install.py
node --check .opencode/plugins/asd-skills.js
node --test tests/plugin_smoke.test.mjs
```
Expected: privacy clean; unittest `OK`; validate and install-check silent-success; node check silent; all mjs tests pass.

**Step 2: Live check through the standalone harness**

```bash
mkdir -p "${TMPDIR:-/tmp}/asd-plugin-hardening-check/.opencode/plugins"
cp .opencode/plugins/asd-skills.js "${TMPDIR:-/tmp}/asd-plugin-hardening-check/.opencode/plugins/"
cd "${TMPDIR:-/tmp}/asd-plugin-hardening-check" && opencode run --standalone --print-logs "hi" 2>&1 | grep -iE "loading plugin|failed to load|error" | head -10
```
Expected: one `loading plugin` line for the copied file; no `failed to load`, no plugin error lines. (A model/provider error from the missing gateway env is a test artifact, not a plugin failure — it appears identically without the plugin.)

**Step 3: Final commit and push**

```bash
git status --short   # must be empty
git push -u origin feature/asd-plugin-hardening
```

The merge back into `develop` happens through `finishing-a-development-branch` after review, not inside this plan.
