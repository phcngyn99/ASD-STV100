# asdstv100 plugin — rename + skill registration — Implementation Plan

> **For the executor:** REQUIRED SUB-SKILL: use `executing-plans` to implement this plan task-by-task. TDD governs the behavioral tasks; the rename task is mechanical with full-suite verification.

**Goal:** the plugin is renamed to `asdstv100` and registers all four skills (superpowers pattern, full containment), released as `v0.2.0` and installed globally under the new pinned spec.

**Architecture:** mechanical rename first, then testable `collectSkills` + contained registration, then docs, then release/install. See `docs/superpowers/design/2026-12-10-asdstv100-plugin.md`.

**Working directory:** `.worktrees/asdstv100-plugin` (branch `feature/asdstv100-plugin`, from `develop` @ `1d251a6`).

**Environment notes:** `python3`; `check_install.py` last then `git restore evaluation/results/installation.json`; imperative commit messages.

---

### Task 1: Mechanical rename

**Files:**
- Rename: `.opencode/plugins/asd-skills.js` → `.opencode/plugins/asdstv100.js` (git mv)
- Modify: `package.json` (name `asdstv100`, version `0.2.0`, main `.opencode/plugins/asdstv100.js`)
- Modify: `.opencode/plugins/asdstv100.js` (`plugin.id` → `'asdstv100'`; log prefixes `[asd-skills]` → `[asdstv100]`)
- Modify: `tests/plugin_smoke.test.mjs` (import path; the identity test expects `plugin.id === 'asdstv100'`)
- Modify: `.github/workflows/ci.yml` (node --check path)
- Modify: `README.md` (`.opencode/plugins/asd-skills.js` → `asdstv100.js` in the harness section; spec examples `asd-skills@…` → `asdstv100@…#v0.2.0`)

**Step 1: Make the changes.** In the plugin file only the id string, the two `console.error('[asd-skills] …')` prefixes and (after Task 2) nothing else change — no logic.

**Step 2: Verify**

Run: `node --check .opencode/plugins/asdstv100.js && node --test tests/plugin_smoke.test.mjs`
Expected: silent check; all 21 tests pass.

Run: `python3 scripts/check_privacy.py && python3 scripts/validate.py && grep -c "asd-skills" README.md package.json .github/workflows/ci.yml tests/plugin_smoke.test.mjs .opencode/plugins/asdstv100.js`
Expected: privacy clean; validate ok; `grep -c` exits 1 per file (zero matches) — no stale references in live files.

**Step 3: Commit**

```bash
git add -A
git commit -m "Rename the plugin to asdstv100"
```

---

### Task 2: Skill registration tests (RED)

**Files:**
- Modify: `tests/plugin_smoke.test.mjs`

**Step 1: Add imports and helpers** (adjust the import to match Task 1):

```js
import { collectSkills } from '../.opencode/plugins/asdstv100.js';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
```

Append:

```js
// --- skill registration ---

function fixtureSkill(dir, id, body) {
  const skillDir = path.join(dir, id);
  fs.mkdirSync(skillDir, { recursive: true });
  fs.writeFileSync(path.join(skillDir, 'SKILL.md'), body);
  return skillDir;
}

test('collectSkills reads id, name, description and content from frontmatter', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'asd-skills-'));
  fixtureSkill(dir, 'demo-skill', '---\nname: Demo Skill\ndescription: Use when demonstrating.\n---\n\nBody text here.\n');
  const skills = collectSkills(dir);
  assert.equal(skills.length, 1);
  assert.equal(skills[0].id, 'demo-skill');
  assert.equal(skills[0].name, 'Demo Skill');
  assert.equal(skills[0].description, 'Use when demonstrating.');
  assert.match(skills[0].content, /Body text here\./);
  assert.ok(!skills[0].content.includes('name: Demo Skill'), 'frontmatter stripped from content');
  assert.ok(skills[0].path.endsWith(path.join('demo-skill', 'SKILL.md')));
});

test('collectSkills skips a malformed skill without throwing', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'asd-skills-'));
  fixtureSkill(dir, 'good', '---\nname: Good\ndescription: Fine.\n---\nBody.\n');
  fixtureSkill(dir, 'bad', 'no frontmatter at all\n');
  const skills = collectSkills(dir);
  assert.deepEqual(skills.map((s) => s.id), ['good']);
});

test('the plugin registers the four repo skills with the host', async () => {
  const added = [];
  await plugin.setup({
    skill: { transform: async (fn) => fn({ add: (s) => added.push(s) }) },
    session: { hook: () => {} },
  });
  const ids = added.map((s) => s.id).sort();
  assert.deepEqual(ids, ['asd-ste100', 'asd-stv100', 'tldr', 'vfc']);
  for (const s of added) {
    assert.ok(s.description && s.description.length > 20, `${s.id} carries a description`);
    assert.ok(s.content.length > 50, `${s.id} carries content`);
  }
});

test('one rejected skill does not stop the others', async () => {
  const added = [];
  await plugin.setup({
    skill: {
      transform: async (fn) =>
        fn({
          add: (s) => {
            if (s.id === 'tldr') throw new Error('host exploded');
            added.push(s.id);
          },
        }),
    },
    session: { hook: () => {} },
  });
  assert.deepEqual(added.sort(), ['asd-ste100', 'asd-stv100', 'vfc']);
});

test('a missing skill domain does not disable the nudge hooks', async () => {
  const hooks = [];
  await plugin.setup({ session: { hook: (name, fn) => hooks.push(name) } });
  assert.deepEqual(hooks.sort(), ['compaction', 'context', 'generate']);
});
```

**Step 2: Run**

Run: `node --test tests/plugin_smoke.test.mjs`
Expected: 26 tests total; the four new ones fail (`collectSkills` undefined, no registration), the prior 21 keep passing (the `missing skill domain` test also passes pre-change since `setup` ignores unknown domains — contract pin).

**Step 3: Commit**

```bash
git add tests/plugin_smoke.test.mjs
git commit -m "Add skill registration tests"
```

---

### Task 3: Implement registration (GREEN)

**Files:**
- Modify: `.opencode/plugins/asdstv100.js`

**Step 1: Add the collector and signature-safe parsing** (above `export const plugin`):

```js
const SKILLS_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../skills');
```

Add `path`/`url` imports (`import path from 'path'; import { fileURLToPath } from 'url';`).

```js
export function collectSkills(skillsDir) {
  const skills = [];
  if (!fs.existsSync(skillsDir)) return skills;
  for (const entry of fs.readdirSync(skillsDir, { withFileTypes: true })) {
    if (!entry.isDirectory() || entry.name.startsWith('.')) continue;
    const skillPath = path.join(skillsDir, entry.name, 'SKILL.md');
    if (!fs.existsSync(skillPath)) continue;
    try {
      const raw = fs.readFileSync(skillPath, 'utf8');
      const match = raw.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
      if (!match) continue;
      const frontmatter = {};
      for (const line of match[1].split('\n')) {
        const idx = line.indexOf(':');
        if (idx > 0 && !/^\s/.test(line)) frontmatter[line.slice(0, idx).trim()] = line.slice(idx + 1).trim().replace(/^["']([\s\S]*)["']$/, '$1');
      }
      if (!frontmatter.name || !frontmatter.description) continue;
      skills.push({
        id: entry.name,
        name: frontmatter.name,
        description: frontmatter.description,
        path: skillPath,
        content: match[2],
      });
    } catch {
      continue; // one unreadable skill must not hide the others
    }
  }
  return skills;
}
```

**Step 2: Register in `setup()`** — add `fs` import; insert before the session-hook block:

```js
    if (ctx.skill && typeof ctx.skill.transform === 'function') {
      try {
        const skills = collectSkills(SKILLS_DIR);
        await ctx.skill.transform((draft) => {
          for (const skill of skills) {
            try {
              draft.add(skill);
            } catch (error) {
              console.error(`[asdstv100] skill "${skill.id}" rejected by host, skipping:`, error?.message ?? error);
            }
          }
        });
      } catch (error) {
        console.error('[asdstv100] skill registration failed:', error?.message ?? error);
      }
    }
```

**Step 3: Run** — `node --test tests/plugin_smoke.test.mjs`; Expected: all 26 pass.

**Step 4: Commit**

```bash
git add .opencode/plugins/asdstv100.js
git commit -m "Register the four skills with the host"
```

---

### Task 4: Docs

**Files:** `README.md`, plus nothing else in-repo.

- In the plugin section: state that the plugin registers the four skills with the host (superpowers pattern) and that `.agents/skills/` copies remain the install path for other hosts; duplicate ids overwrite silently (host `Map.set`), so both can coexist.
- Update the spec example to `asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.2.0`.

**Commit:** `git commit -m "Document the asdstv100 plugin"` (after editing).

---

### Task 5: Battery, harness, release, install

**Step 1: Battery** (same order as before; `check_install.py` last, then restore the evidence file). Expected all green; node suite 26/26.

**Step 2: Standalone harness** on the renamed file — one `loading plugin`, zero failures.

**Step 3: Flip MEMORY steps in-task; after review and gate:**
- Merge into `develop`; fast-forward `main`.
- `git tag v0.2.0 && git push origin main v0.2.0`.
- Global config: replace the `asd-skills@…#v0.1.0` entry with `asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.2.0`; replace the three `./plugin/<file>` entries with `"./plugin"`.
- Verify: `opencode plugin list` shows `asdstv100` at the tag; service log clean loads; the `must be a directory` warnings gone.
