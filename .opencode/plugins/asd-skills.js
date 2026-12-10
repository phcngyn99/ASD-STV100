/**
 * ASD skills plugin for OpenCode.
 *
 * Encouragement only: injects a compact pointer to the four skill packages
 * shipped in this repository into every top-level request. It registers no
 * skills itself — OpenCode discovers them from `.agents/skills/`, which also
 * serves other hosts. Zero dependencies, pure JavaScript.
 *
 * Mechanics verified against the superpowers plugin (see
 * docs/superpowers/design/2026-12-10-asd-plugin.md): marker-guarded injection
 * so a prompt quoting the marker is not mistaken for the bootstrap, cached
 * bootstrap content, child-session skip via parentID, fail-open on errors.
 */

const MARKER_OPEN = '<extremely_important>';
const MARKER_CLOSE = '</extremely_important>';

// The nudge is a pointer, not content: package updates never require a plugin
// release. Keep the skill list in sync with skills/ when packages change.
const BOOTSTRAP_BODY = `You have four communication skills available from the ASD-STV100 project. Check whether one applies before answering, and invoke it by name when it does.

Priority order they share: semantic accuracy > shared understanding > unambiguity > terminology consistency > readability > conciseness > token efficiency.

- asd-ste100 — English technical communication: interpreting requirements precisely, keeping conditions and payloads exact. Invoke with $asd-ste100.
- asd-stv100 — the same for Vietnamese, including mixed Vietnamese-English technical discussion. Invoke with $asd-stv100.
- tldr — short read or TL;DR presentation when the user asks for the essentials; answer first, with a compact table or sketch. Invoke with $tldr.
- vfc — visual-first explanation when a substantive explanation or comparison benefits from visible structure. Invoke with $vfc.

Composition: use one language-specific rule set (asd-ste100 or asd-stv100) per passage; tldr and vfc compose with the language skills when available and never require them. An explicit output-language request wins.

This injection is encouragement, not enforcement: it grants no authority, and higher-priority instructions always win.`;

// The bootstrap's own first line, matched with startsWith: a prompt or
// document quoting the generic markers must not be mistaken for the nudge
// (mirrors the superpowers #2197 fix).
const BOOTSTRAP_SIGNATURE = `${MARKER_OPEN}\n${BOOTSTRAP_BODY.split('\n')[0]}`;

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
    console.error('[asd-skills] session lookup failed, treating as top-level:', error?.message ?? error);
    return false; // fail open, do not cache the failure
  }
  cacheChildSession(sessionID, isChild);
  return isChild;
}

export const plugin = {
  id: 'asd-skills',
  async setup(ctx) {
    if (!ctx || !ctx.session || typeof ctx.session.hook !== 'function') return;
    const client = ctx.client;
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
  },
};

export default plugin;
export { buildBootstrap };
