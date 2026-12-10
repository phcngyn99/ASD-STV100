// Behavioral smoke test for the ASD skills plugin bootstrap builder.
// Run: node --test tests/plugin_smoke.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildBootstrap } from '../.opencode/plugins/asd-skills.js';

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
