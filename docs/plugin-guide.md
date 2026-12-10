# Building a safe OpenCode plugin — a field guide

## TL;DR

An OpenCode plugin is a JavaScript module that OpenCode loads once and hooks into every request. Done right, it can add skills, inject context, and react to tools. Done wrong, it can take down the whole plugin generation — no models, broken sessions. The five laws below keep a plugin from breaking the host; each one exists because a real plugin was broken by its absence.

| Law | One line | Evidence this guide is built on |
| --- | --- | --- |
| 1. `setup()` can never throw | Guard the host API shape, contain every registration, fail open | A plugin whose `setup()` threw contributed to a host breakage that needed a reinstall |
| 2. Register on every request shape | `context`, `compaction`, `generate` — or the prompt cache diverges | OpenCode built-ins register all three; skipping one forces a cold re-prefill (superpowers #2391) |
| 3. Guard what you inject, where you inject it | Match your own content's signature at the position you actually inject | A guard that checked `system[0]` while appending at the end never fired — found by audit, benign only because the host rebuilds `system` per request |
| 4. Know who you are talking to | Skip child (subagent) sessions via `parentID`; validate every host response shape | Subagents must not restart controller workflows |
| 5. Install pinned, test standalone | Pin the git spec to a tag; validate in `--standalone`; recover by removing the entry, never reinstalling | An unpinned spec plus a hot-reload watcher let a moving HEAD reach the live service |

Caveat: patterns reduce failure classes; they do not prove zero bugs. Audit against a battle-tested plugin (this guide's patterns come from `obra/superpowers`), test every guard, and measure live behavior before trusting any "benign" claim.

## 1. What a plugin is

A plugin is one JavaScript (or TypeScript) module — zero dependencies recommended — declared in `opencode.json(c)`:

```jsonc
{
  "plugins": [
    "your-plugin@git+https://github.com/you/your-repo.git#v1.0.0",  // pinned npm/git package
    "./plugins/local-thing"                                          // or a local directory
  ]
}
```

The module's default export is `{ id, setup }`. OpenCode calls `setup(ctx)` once, when the plugin loads, and passes the **hook context**:

| Context member | What it gives you |
| --- | --- |
| `ctx.client` | SDK client for the OpenCode server (sessions, and more) |
| `ctx.skill.transform` | Change the skill registry: `draft.add(info)`, `draft.update`, `draft.remove` |
| `ctx.session.hook(name, fn)` | Register a callback on a lifecycle point |
| `ctx.session.get` | Read a session record (`parentID` marks a subagent child) |

Discover a plugin without config by dropping the file in `.opencode/plugins/` (project) or `~/.config/opencode/plugins/` (global) — the file is watched and hot-reloaded on every save, which is a gift and a hazard (see §6).

## 2. The hook surface that matters

Session hooks fire per request. The three message hooks carry the same payload shape (`SessionRequest`): a mutable `system: Array<SystemPart>`, `messages`, `options`, `sessionID`, `model`.

```
context    → every normal turn            (agent loop)
compaction → the auto-summary request     (usually the largest request)
generate   → explicit generation requests
```

`title` exists too (auxiliary, small) — plugins that inject instructions generally skip it.

Two injection surfaces, both valid:

- **Append to `system`** — one text part among the assembled instructions; the host rebuilds the array per request (measured: constant length across turns of one session).
- **Prepend to the first user `message`** — what superpowers does; messages are reloaded from the session store per agent step, so a re-injection guard is load-bearing there.

Either way: **register the same callback on all three shapes** so the prompt prefix stays identical and the provider cache never re-reads the session.

## 3. The five defensive laws

**Law 1 — `setup()` can never throw.** A thrown error escapes your control; the host escalates plugin failures (historically up to taking down the whole generation, including provider plugins — "no models in the TUI").

```js
async setup(ctx) {
  if (!ctx || !ctx.session || typeof ctx.session.hook !== 'function') return; // silent: supported condition, not an error
  for (const hookName of ['context', 'compaction', 'generate']) {
    try { await ctx.session.hook(hookName, inject); }                     // one rejecting registration
    catch (e) { console.error(`[${ID}] hook registration failed (${hookName}):`, e?.message); } // must not stop the others
  }
}
```

Wrap every capability in its own guarded block, and wrap every per-item operation (`draft.add` per skill) inside the callback — a throw escaping a transform callback has been observed to hard-disable the entire plugin asynchronously.

**Law 2 — Fail open, everywhere.** Inside hooks: `try { … } catch { log; return; }` — a hook error must never break the request pipeline. On host-data errors: treat the session as top-level, keep the previous behavior, and never cache the failure (so a transient error recovers next step).

**Law 3 — Guard what you inject, where you inject it.** Double-injection is the classic bug. Guard by matching your own content's **signature** (its first line, `startsWith`) and scan **all** parts/messages, not just the position you assume. Derive the signature from the content — never duplicate the text in the guard. Test it by re-delivering the same payload object twice.

**Law 4 — Know who you are talking to.** Controller workflows (design, approval) must not restart inside subagent children. Read the session: `parentID !== undefined` marks a child. Cache the decision per session ID in a bounded map (evict the oldest quarter when full — the service process lives for weeks), and do not cache failed lookups.

**Law 5 — Validate host data before trusting it.** The host may hand you an SDK envelope or a direct record depending on version: check for `result.error`, `result.response?.ok === false`, unwrap `result.data ?? result`, verify the `id` matches, type-check the fields you use. One shape-tolerant check costs less than one crash.

## 4. Registering skills

The host's skill registry accepts plugin entries through `ctx.skill.transform(draft => draft.add(info))`. The info shape (v2.0.4+): `{ id, name, description?, path, content }`.

- `id` is the bare skill name (models invoke it without a namespace).
- `description` is what the model sees when deciding to invoke — write it as a trigger condition.
- `path` pointing at a real `SKILL.md` on disk lets the host scan the skill's sibling files (references, assets) from that directory.
- **Duplicate ids overwrite silently** (`Map.set` semantics — verified in the host source): registering an id that also exists from project-local discovery cannot throw. Decide which source should win, or ship identical content.
- Parse frontmatter with a minimal hand-rolled parser (keys, quoted values, continuation lines) rather than pulling a YAML dependency.

## 5. Install patterns

| Pattern | When | Rule |
| --- | --- | --- |
| Project-local (`.opencode/plugins/`) | Iterating; single-project tools | Loaded by discovery; the file is hot-reloaded — test before you save |
| Global, pinned git spec | Skills/context wanted in every project | `name@git+URL#vX.Y.Z` — **always pin**; an unpinned spec re-resolves repo HEAD on every reconciliation |
| Global, local-path entry | Private machine-local plugins | Point at a **directory**, not a file — file paths load but emit `configured plugin path must be a directory` warnings that surface as failed rows in the `/plugins` panel |

## 6. The safe iteration loop

The shared service hot-reloads plugin files on save — editing in place pushes untested code into running sessions. The loop that avoids that:

```
edit a COPY in a throwaway dir
  → opencode run --standalone --print-logs "hi" 2>&1 | grep -iE "plugin|error|fail"
  → expect: "loading plugin" for your file, zero "failed to load"
  → copy back only after it is clean
```

`--standalone` runs a private server: a broken experiment kills only that throwaway process. Recovery from a bad install is data surgery, never a reinstall: remove the plugin (file or config entry), then `opencode service restart`.

## 7. Case notes (what actually happened)

- **The incident:** an unpinned global git install of a plugin whose `setup()` had an unguarded throw path; the host degraded until a fresh install seemed the only fix. Root cause was never provable — the reinstall rotated the logs. Lesson: pin everything, log with a prefix, and make the plugin itself incapable of propagating failure.
- **The audit:** diffing against a battle-tested plugin (superpowers) found a guard that checked the wrong position — invisible to tests that encoded the same wrong assumption. Lesson: test the real payload position, and re-deliver the same object in the idempotence test.
- **The measurement:** a debug plugin that logs `system.length` per turn proved the host rebuilds `system` per request — converting a suspected live bug into a test-quality issue. Lesson: measure host behavior before classifying a mismatch as harmful.

## 8. Release discipline

1. All tests green (unit + the host-contract tests you wrote for your guards).
2. Merge to the integration branch, fast-forward `main`.
3. Tag (`vX.Y.Z` — patch for content-only changes, minor for new capabilities) and push both.
4. Move the install pin to the new tag; verify `opencode plugin list` shows the tag and the installed cache copy contains the change.
5. Archive the working records; the decision log carries what changed and why.
