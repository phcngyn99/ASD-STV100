# ASD skills plugin — marker guard fix — Implementation Plan

> **For the executor:** REQUIRED SUB-SKILL: use `executing-plans` to implement this plan task-by-task. TDD governs every step.

**Goal:** the re-injection guard detects our own nudge anywhere in `system` by its exact signature; tests pin re-delivery idempotence, quoted-marker tolerance, callback identity, and per-shape containment.

**Architecture:** one derived `BOOTSTRAP_SIGNATURE` constant and a whole-array scan replacing the `system[0]` check. Everything else untouched. See `docs/superpowers/design/2026-12-10-asd-plugin-guard.md`.

**Working directory:** `.worktrees/asd-plugin-guard` (branch `feature/asd-plugin-guard`, from `develop` @ `1627445`).

**Environment notes:** `python3` not `python`; `check_install.py` last then `git restore evaluation/results/installation.json`; imperative commit messages.

---

### Task 1: Guard and contract tests (RED where applicable)

**Files:**
- Modify: `tests/plugin_smoke.test.mjs`

**Step 1: Add the four tests** (append at the end):

```js
test('re-delivered system array gains no second nudge', async () => {
  const id = nextSessionID('redelivery');
  const { ctx, run } = captureHook([]);
  await plugin.setup(ctx);
  const system = [{ type: 'text', text: 'host system prompt' }];
  await run({ sessionID: id }, { system });
  await run({ sessionID: id }, { system });
  assert.equal(system.length, 2, 'one original part plus exactly one nudge');
  assert.equal(system.filter((p) => p.text.includes('<extremely_important>')).length, 1);
});

test('quoted markers in a system part do not block injection', async () => {
  const id = nextSessionID('quoted');
  const { ctx, run } = captureHook([]);
  await plugin.setup(ctx);
  const system = [{ type: 'text', text: 'docs say <extremely_important> be nice </extremely_important> always' }];
  await run({ sessionID: id }, { system });
  assert.equal(system.length, 2, 'a quoted marker pair is not our bootstrap');
});

test('the three hooks share one callback object', async () => {
  const registered = [];
  await plugin.setup({ session: { hook: (name, fn) => registered.push([name, fn]) } });
  const fns = new Set(registered.map(([, fn]) => fn));
  assert.equal(fns.size, 1, 'context, compaction and generate resolve to the same function');
});

test('one rejecting registration does not stop the other shapes', async () => {
  const registered = [];
  await plugin.setup({
    session: {
      hook: (name, fn) => {
        if (name === 'context') throw new Error('host exploded');
        registered.push(name);
      },
    },
  });
  assert.deepEqual(registered.sort(), ['compaction', 'generate']);
});
```

**Step 2: Run the suite**

Run: `node --test tests/plugin_smoke.test.mjs`
Expected: `re-delivered` and `quoted` FAIL (the current guard misses the appended nudge and blocks on a quoted `system[0]`); `shared callback` and `rejecting registration` PASS as contract pins. 21 tests total, 2 fail.

**Step 3: Commit**

```bash
git add tests/plugin_smoke.test.mjs
git commit -m "Add guard and contract tests for the ASD plugin"
```

---

### Task 2: Signature-based guard (GREEN)

**Files:**
- Modify: `.opencode/plugins/asd-skills.js`

**Step 1: Add the signature** after the `BOOTSTRAP_BODY` constant:

```js
// The bootstrap's own first line, matched with startsWith: a prompt or
// document quoting the generic markers must not be mistaken for the nudge
// (mirrors the superpowers #2197 fix).
const BOOTSTRAP_SIGNATURE = `${MARKER_OPEN}\n${BOOTSTRAP_BODY.split('\n')[0]}`;
```

**Step 2: Replace the guard** in `inject`:

```js
        const first = system[0];
        const firstText = typeof first === 'string' ? first : first?.text ?? '';
        if (firstText.includes(MARKER_OPEN) && firstText.includes(MARKER_CLOSE)) return;
```

becomes:

```js
        const injected = system.some((part) => {
          const text = typeof part === 'string' ? part : part?.text ?? '';
          return text.startsWith(BOOTSTRAP_SIGNATURE);
        });
        if (injected) return;
```

**Step 3: Run the suite**

Run: `node --test tests/plugin_smoke.test.mjs`
Expected: all 21 pass.

**Step 4: Commit**

```bash
git add .opencode/plugins/asd-skills.js
git commit -m "Match the bootstrap signature anywhere in system"
```

---

### Task 3: Battery, live rig, finish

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
Expected: privacy clean; unittest OK; validate ok; node checks pass; install-check exit 0; tree clean.

**Step 2: Live rig** (accumulation must stay zero with the new guard)

```bash
DBG="${TMPDIR:-/tmp}/asd-guard-check"
rm -rf "$DBG"; mkdir -p "$DBG/.opencode/plugins"
cp .opencode/plugins/asd-skills.js "$DBG/.opencode/plugins/"
cat > "$DBG/.opencode/plugins/dbg.js" <<'EOF'
import fs from 'fs';
const LOG = process.env.DBG_LOG;
const seen = new Map();
export const plugin = {
  id: 'dbg',
  async setup(ctx) {
    if (!ctx || !ctx.session || typeof ctx.session.hook !== 'function') return;
    await ctx.session.hook('context', async (input, output) => {
      const system = output?.system ?? input?.system;
      if (!Array.isArray(system)) return;
      const markers = system.filter((p) => (typeof p === 'string' ? p : p?.text ?? '').includes('<extremely_important>')).length;
      const key = String(input?.sessionID);
      fs.appendFileSync(LOG, `systemLen=${system.length} markerParts=${markers} prev=${seen.get(key) ?? 'first'}\n`);
      seen.set(key, system.length);
    });
  },
};
export default plugin;
EOF
cat > "$DBG/opencode.json" <<'EOF'
{
  "$schema": "https://opencode.ai/config.json",
  "model": "dbg/x",
  "provider": { "dbg": { "npm": "@ai-sdk/openai-compatible", "name": "Debug", "options": { "baseURL": "http://127.0.0.1:9" }, "models": { "x": { "name": "X" } } } }
}
EOF
export DBG_LOG="$DBG/dbg.log"; rm -f "$DBG_LOG"
cd "$DBG" && opencode run --print-logs "hi" >/dev/null 2>&1; opencode run --continue --print-logs "again" >/dev/null 2>&1
cat "$DBG_LOG"
```
Expected: two lines, both `markerParts=1`, same `systemLen` both turns.

**Step 3: Flip the MEMORY step and finish**

`git status --short` empty; merge through `finishing-a-development-branch` after review; no push.
