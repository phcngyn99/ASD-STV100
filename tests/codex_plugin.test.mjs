import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildBootstrap } from '../.opencode/plugins/asdstv100.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const hookPath = path.join(root, 'hooks/user_prompt_submit.js');
const reminderFixture = readFileSync(path.join(root, 'tests/fixtures/codex-reminder.txt'), 'utf8').replace(/\n$/, '');
const wrappedReminder = buildBootstrap();
const markerPrefix = '<extremely_important>\n';
const markerSuffix = '\n</extremely_important>';

function runHook(input) {
  return spawnSync(process.execPath, [hookPath], {
    input,
    encoding: 'utf8',
  });
}

test('the reminder fixture matches the current OpenCode bootstrap body', () => {
  assert.ok(wrappedReminder.startsWith(markerPrefix));
  assert.ok(wrappedReminder.endsWith(markerSuffix));
  assert.equal(wrappedReminder.slice(markerPrefix.length, -markerSuffix.length), reminderFixture);
});

test('UserPromptSubmit returns the exact advisory reminder without a blocking decision', () => {
  const result = runHook(JSON.stringify({ hook_event_name: 'UserPromptSubmit', prompt: 'Explain the release notes' }));
  assert.equal(result.error, undefined, result.error?.message);
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(JSON.parse(result.stdout), {
    hookSpecificOutput: {
      hookEventName: 'UserPromptSubmit',
      additionalContext: reminderFixture,
    },
  });
});

test('malformed JSON exits successfully without output', () => {
  const result = runHook('{broken');
  assert.equal(result.error, undefined, result.error?.message);
  assert.equal(result.status, 0, result.stderr);
  assert.equal(result.stdout, '');
});

test('empty input exits successfully without output', () => {
  const result = runHook('');
  assert.equal(result.error, undefined, result.error?.message);
  assert.equal(result.status, 0, result.stderr);
  assert.equal(result.stdout, '');
});

test('a different event exits successfully without output', () => {
  const result = runHook(JSON.stringify({ hook_event_name: 'Stop', prompt: 'do not add context' }));
  assert.equal(result.error, undefined, result.error?.message);
  assert.equal(result.status, 0, result.stderr);
  assert.equal(result.stdout, '');
});

test('UserPromptSubmit without a string prompt exits successfully without output', () => {
  for (const input of [
    { hook_event_name: 'UserPromptSubmit' },
    { hook_event_name: 'UserPromptSubmit', prompt: 42 },
  ]) {
    const result = runHook(JSON.stringify(input));
    assert.equal(result.error, undefined, result.error?.message);
    assert.equal(result.status, 0, result.stderr);
    assert.equal(result.stdout, '');
  }
});

test('portable plugin manifest declares the plugin identity and hook file', () => {
  const manifest = JSON.parse(readFileSync(path.join(root, 'plugin.json'), 'utf8'));
  assert.equal(manifest.name, 'asdstv100-codex');
  assert.equal(manifest.version, '0.1.0');
  assert.equal(manifest.extensions?.['com.openai']?.hooks, './hooks/hooks.json');
  assert.equal(manifest.extensions?.['com.openai']?.interface?.displayName, 'ASDSTV100 for Codex');
});

test('hook manifest registers the prompt event and plugin-local command', () => {
  const manifest = JSON.parse(readFileSync(path.join(root, 'hooks/hooks.json'), 'utf8'));
  const handlers = manifest.hooks?.UserPromptSubmit;
  assert.equal(handlers?.length, 1);
  assert.equal(handlers[0]?.hooks?.length, 1);
  assert.deepEqual(handlers[0].hooks[0], {
    type: 'command',
    command: 'node "${PLUGIN_ROOT}/hooks/user_prompt_submit.js"',
    timeout: 5,
    statusMessage: 'Applying communication guidance',
  });
});

test('local marketplace resolves to the canonical plugin root and skills', () => {
  const marketplace = JSON.parse(readFileSync(path.join(root, '.agents/plugins/marketplace.json'), 'utf8'));
  const [entry] = marketplace.plugins ?? [];
  assert.equal(marketplace.name, 'asdstv100-local');
  assert.equal(entry?.name, 'asdstv100-codex');
  assert.equal(entry?.source?.source, 'local');
  assert.equal(entry?.source?.path, './');
  assert.equal(path.resolve(root, entry.source.path), root);
  assert.equal(entry?.policy?.installation, 'AVAILABLE');
  assert.equal(entry?.policy?.authentication, 'ON_INSTALL');
  assert.equal(entry?.category, 'Productivity');
  assert.equal(marketplace.interface?.displayName, 'ASDSTV100 Local Plugins');
  assert.ok(existsSync(path.join(root, 'plugin.json')));

  for (const name of ['asd-ste100', 'asd-stv100', 'tldr', 'vfc']) {
    assert.ok(existsSync(path.join(root, 'skills', name, 'SKILL.md')), `missing canonical skill ${name}`);
    assert.ok(!existsSync(path.join(root, 'plugins', name)), `unexpected copied skill ${name}`);
  }
});

test('Git tracks only the repo marketplace inside .agents', () => {
  const marketplaceIgnore = spawnSync('git', ['check-ignore', '--no-index', '-q', '.agents/plugins/marketplace.json'], {
    cwd: root,
    encoding: 'utf8',
  });
  const skillSnapshotIgnore = spawnSync('git', ['check-ignore', '--no-index', '-q', '.agents/skills/tldr/SKILL.md'], {
    cwd: root,
    encoding: 'utf8',
  });
  const otherPluginFileIgnore = spawnSync('git', ['check-ignore', '--no-index', '-q', '.agents/plugins/other.json'], {
    cwd: root,
    encoding: 'utf8',
  });
  const nestedAgentsIgnore = spawnSync('git', ['check-ignore', '--no-index', '-q', 'examples/.agents/private.json'], {
    cwd: root,
    encoding: 'utf8',
  });
  assert.equal(marketplaceIgnore.error, undefined, marketplaceIgnore.error?.message);
  assert.equal(marketplaceIgnore.status, 1, 'marketplace must not be ignored');
  assert.equal(skillSnapshotIgnore.error, undefined, skillSnapshotIgnore.error?.message);
  assert.equal(skillSnapshotIgnore.status, 0, 'skill snapshots must remain ignored');
  assert.equal(otherPluginFileIgnore.error, undefined, otherPluginFileIgnore.error?.message);
  assert.equal(otherPluginFileIgnore.status, 0, 'other .agents plugin files must remain ignored');
  assert.equal(nestedAgentsIgnore.error, undefined, nestedAgentsIgnore.error?.message);
  assert.equal(nestedAgentsIgnore.status, 0, 'nested .agents files must remain ignored');
});

test('desktop guide verifies hook execution and documents runtime requirements', () => {
  const guide = readFileSync(path.join(root, 'docs/codex-plugin.md'), 'utf8');
  assert.match(guide, /Node\.js/);
  assert.match(guide, /PATH/);
  assert.match(guide, /Review hooks|Settings > Hooks/);
  assert.match(guide, /exact sentence.*injected context/i);
  assert.match(guide, /UserPromptSubmit/);
  assert.match(guide, /updated.*script.*review|review.*updated.*script/i);
});

test('CI runs all Node test files', () => {
  const workflow = readFileSync(path.join(root, '.github/workflows/ci.yml'), 'utf8');
  assert.match(workflow, /node --test tests\/\*\.test\.mjs/);
});
