// Behavioral smoke test for the ASD skills plugin bootstrap builder.
// Run: node --test tests/plugin_smoke.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import plugin, { buildBootstrap } from '../.opencode/plugins/asd-skills.js';

const BOOT = buildBootstrap();

test('names all four skills', () => {
  for (const name of ['asd-ste100', 'asd-stv100', 'tldr', 'vfc']) {
    assert.ok(BOOT.includes(name), `bootstrap must mention ${name}`);
  }
});

test('states the composition rule', () => {
  assert.match(BOOT, /one language-specific rule set/i);
  assert.match(BOOT, /per passage/i);
  assert.match(BOOT, /compose with the language skills when available/i);
  assert.match(BOOT, /never require them/i);
});

test('marker pair sits exactly at the boundaries', () => {
  assert.ok(BOOT.startsWith('<extremely_important>\n'));
  assert.ok(BOOT.endsWith('\n</extremely_important>'));
  const open = BOOT.indexOf('<extremely_important>');
  const close = BOOT.lastIndexOf('</extremely_important>');
  assert.equal(BOOT.indexOf('<extremely_important>', open + 1), -1, 'marker must appear once');
  assert.equal(BOOT.indexOf('</extremely_important>', close + 1), -1, 'close marker must appear once');
  assert.ok(close > open);
});

test('is encouragement, not enforcement', () => {
  assert.match(BOOT, /encourag/i);
  assert.match(BOOT, /higher-priority instructions/i);
  assert.doesNotMatch(BOOT, /\bMUST\b/);
});

test('cache-stable across builds', () => {
  assert.equal(buildBootstrap(), BOOT);
  assert.equal(buildBootstrap(), buildBootstrap());
});

test('names the invocation syntax', () => {
  assert.match(BOOT, /\$asd-ste100|\$tldr|\$vfc/);
});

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
