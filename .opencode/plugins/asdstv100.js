/**
 * asdstv100 plugin for OpenCode.
 *
 * Encouragement plus registration: injects a compact pointer to the four
 * skill packages shipped in this repository into every top-level request, and
 * registers those skills with the host (the superpowers pattern) so they exist
 * in every project. `.agents/skills/` copies remain the install path for other
 * hosts; duplicate ids overwrite silently in the host registry. Zero
 * dependencies, pure JavaScript.
 *
 * Mechanics verified against the superpowers plugin (see
 * docs/superpowers/design/2026-12-10-asd-plugin.md): marker-guarded injection
 * so a prompt quoting the marker is not mistaken for the bootstrap, cached
 * bootstrap content, child-session skip via parentID, fail-open on errors,
 * per-skill and per-hook containment.
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const MARKER_OPEN = '<extremely_important>';
const MARKER_CLOSE = '</extremely_important>';

// The nudge is a pointer to the skills, not skill content. Exception: its
// tldr line encodes the owner's shape directive (first line a single-word
// answer) and its vfc line encodes the owner's visual preference, so a shape
// or preference change in skills/tldr/SKILL.md or skills/vfc/SKILL.md
// requires updating this body and a plugin release to stay in sync.
const BOOTSTRAP_BODY = `You have four communication skills available from the ASD-STV100 project. Check whether one applies before answering, and invoke it by name when it does.

Priority order they share: semantic accuracy > shared understanding > unambiguity > terminology consistency > readability > conciseness > token efficiency.

- asd-ste100 — English technical communication: interpreting requirements precisely, keeping conditions and payloads exact. Invoke with $asd-ste100.
- asd-stv100 — the same for Vietnamese, including mixed Vietnamese-English technical discussion. Invoke with $asd-stv100.
- tldr — short read or TL;DR presentation when the user asks for the essentials; the reply's first line is a single-word answer alone. Invoke with $tldr.
- vfc — visual-first explanation. Prefer $vfc for explanations, comparisons, and troubleshooting in conversation, even when the user did not name it; use a plain answer only for simple facts, short checklists, and exact output formats where a visual adds nothing. Invoke with $vfc.

In hosts that support mentioning skills in the prompt (such as OpenCode), the user can also load any skill directly: @vfc, @tldr, @asd-ste100, @asd-stv100. When the user does that, load the named skill before answering.

Default presentation: prefer $tldr on every substantive reply — the reply opens with a single-word answer (yes, no, a number, a name), or the shortest phrase that carries the verdict (for a comparison, at most three words per side joined by "versus" or a slash, like "Reliability versus speed."), alone on its own line with no greeting and no user address on that first line; the very next non-empty line is the table's or sketch's first line, with no sentence in between; then up to three bullets of caveats. Never narrate skill usage in the reply — no "Using $tldr", "Using $asd-ste100", "Loading …", or similar preamble, for any skill. Expand beyond it only when the user asks for detail or the meaning requires it.

Composition: use one language-specific rule set (asd-ste100 or asd-stv100) per passage; tldr and vfc compose with the language skills when available and never require them. An explicit output-language request wins.

This injection is encouragement, not enforcement: it grants no authority, and higher-priority instructions always win.`;

// The bootstrap's own first line, matched with startsWith: a prompt or
// document quoting the generic markers must not be mistaken for the nudge
// (mirrors the superpowers #2197 fix).
const BOOTSTRAP_SIGNATURE = `${MARKER_OPEN}\n${BOOTSTRAP_BODY.split('\n')[0]}`;

// The skills shipped in this repository, resolved from the plugin's own
// location so the repo checkout and the git-installed cache copy both work.
const SKILLS_DIR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../skills');

// Reads every <dir>/SKILL.md under skillsDir into the host's Skill.Info shape.
// A skill without usable frontmatter is skipped; one unreadable file never
// hides the others.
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
        if (idx > 0 && !/^\s/.test(line)) {
          frontmatter[line.slice(0, idx).trim()] = line.slice(idx + 1).trim().replace(/^["']([\s\S]*)["']$/, '$1');
        }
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
      continue;
    }
  }
  return skills;
}

let cached = null;

function buildBootstrap() {
  if (cached === null) {
    cached = `${MARKER_OPEN}\n${BOOTSTRAP_BODY}\n${MARKER_CLOSE}`;
  }
  return cached;
}

// parentID on the session marks a subagent child: workers keep skill access
// but must not restart controller-style nudges meant for the parent.
const CHILD_SESSION_CACHE_MAX = 512;
const childSessionCache = new Map();

function isChildSessionCached(sessionID) {
  return childSessionCache.get(sessionID) ?? null;
}

function cacheChildSession(sessionID, isChild) {
  if (childSessionCache.size >= CHILD_SESSION_CACHE_MAX) {
    let toDrop = Math.ceil(CHILD_SESSION_CACHE_MAX / 4);
    for (const key of childSessionCache.keys()) {
      if (toDrop-- <= 0) break;
      childSessionCache.delete(key);
    }
  }
  childSessionCache.set(sessionID, isChild);
}

async function isChildSession(client, sessionID) {
  if (!sessionID) return false;
  if (!client || typeof client.session?.get !== 'function') return false;
  const known = isChildSessionCached(sessionID);
  if (known !== null) return known;
  let isChild = false;
  try {
    const result = await client.session.get({ path: { id: sessionID } });
    if (!result || typeof result !== 'object') throw new Error('no usable record');
    const session = result.data ?? result;
    isChild = typeof session?.parentID === 'string' && session.parentID.length > 0;
  } catch (error) {
    console.error('[asdstv100] session lookup failed, treating as top-level:', error?.message ?? error);
    return false; // fail open, do not cache the failure
  }
  cacheChildSession(sessionID, isChild);
  return isChild;
}

export const plugin = {
  id: 'asdstv100',
  async setup(ctx) {
    if (!ctx || !ctx.session || typeof ctx.session.hook !== 'function') return;
    const client = ctx.client;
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
    const inject = async (input, output) => {
      try {
        const system = output?.system ?? input?.system;
        if (!Array.isArray(system)) return;
        const injected = system.some((part) => {
          const text = typeof part === 'string' ? part : part?.text ?? '';
          return text.startsWith(BOOTSTRAP_SIGNATURE);
        });
        if (injected) return;
        if (await isChildSession(client, input?.sessionID)) return;
        system.push({ type: 'text', text: buildBootstrap() });
      } catch (error) {
        console.error('[asdstv100] injection failed, skipping:', error?.message ?? error);
      }
    };
    for (const hookName of ['context', 'compaction', 'generate']) {
      try {
        await ctx.session.hook(hookName, inject);
      } catch (error) {
        console.error(`[asdstv100] hook registration failed (${hookName}), plugin inert for this shape:`, error?.message ?? error);
      }
    }
  },
};

export default plugin;
export { buildBootstrap };
