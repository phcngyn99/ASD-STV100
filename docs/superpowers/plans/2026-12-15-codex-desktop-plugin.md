# ASDSTV100 Codex Desktop Plugin Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Package the four canonical ASDSTV100 skills and their per-prompt reminder as a locally installable Codex desktop plugin.

**Architecture:** Use root `plugin.json` and root `skills/` for the portable plugin package. Add a repo-local marketplace and a `UserPromptSubmit` command hook that emits advisory context through the documented hook output.

**Tech Stack:** Node.js built-ins, JSON manifests, Markdown documentation.

**Spec:** `docs/superpowers/specs/2026-12-15-codex-desktop-plugin-design.md`

## Global Constraints

- Plugin name is `asdstv100-codex` and initial version is `0.1.0`.
- Reuse root `skills/` and do not duplicate or change skill packages.
- Hook event is `UserPromptSubmit` and context key is `hookSpecificOutput.additionalContext`.
- Malformed input and unsupported event input must exit successfully without output.
- Hook must not block or rewrite the prompt.
- Do not publish publicly or silently enable or trust the hook.
- Use Node.js built-ins only.

## Review Focus

- Invalid JSON must not crash or block a prompt. Test empty and malformed stdin for exit code `0` and empty stdout.
- A different event must not emit this reminder. Test `hook_event_name: "Stop"`.
- JSON serialization must preserve the existing OpenCode reminder exactly, without its marker wrapper. Compare hook output and `.opencode/plugins/asdstv100.js` output against a hand-audited fixture.
- Marketplace-relative `./` must resolve to the plugin root. Test `plugin.json` and all four canonical skill folders.
- Hook configuration must select the documented event and local script. Test command path and event mapping.

---

### Task 1: Add and test the prompt hook

**Files:**
- Create: `tests/codex_plugin.test.mjs`
- Create: `tests/fixtures/codex-reminder.txt`
- Create: `hooks/user_prompt_submit.js`

**Interfaces:**
- Consumes: Node.js stdin JSON with `hook_event_name`.
- Produces: For `UserPromptSubmit`, one JSON object with `hookSpecificOutput.hookEventName` and `hookSpecificOutput.additionalContext`; for malformed or unsupported input, no stdout and exit code `0`.

- [x] **Step 1: Write failing subprocess tests**

Test valid event output, exact context equality with `tests/fixtures/codex-reminder.txt`, parity of that fixture with `buildBootstrap()` from `.opencode/plugins/asdstv100.js` after removing its outer marker lines, absence of blocking fields, malformed and empty input, and unsupported event input. Spawn the hook with `process.execPath` and pass JSON through stdin.

- [x] **Step 2: Run the focused test and confirm it fails because the hook is missing**

Run: `node --test tests/codex_plugin.test.mjs`
Expected: FAIL because `hooks/user_prompt_submit.js` does not exist.

- [x] **Step 3: Implement the dependency-free hook**

Create `hooks/user_prompt_submit.js`. Parse stdin, require `hook_event_name === "UserPromptSubmit"`, and emit the approved reminder in the documented JSON shape. Catch invalid input and exit without output.

- [x] **Step 4: Run the focused test**

Run: `node --test tests/codex_plugin.test.mjs`
Expected: PASS with all hook protocol cases.

### Task 2: Add plugin and marketplace manifests

**Files:**
- Create: `plugin.json`
- Create: `hooks/hooks.json`
- Create: `.agents/plugins/marketplace.json`
- Modify: `.gitignore`
- Modify: `tests/codex_plugin.test.mjs`

**Interfaces:**
- Consumes: Task 1 hook at `hooks/user_prompt_submit.js`.
- Produces: Root Agent Plugins manifest, local marketplace entry resolving `./` to repo root, and a hook registration pointing to the command script.

- [x] **Step 1: Add manifest and package-structure assertions**

Assert plugin name/version, OpenAI hook path, `UserPromptSubmit` event, command path, marketplace `source.path`, and existence of `plugin.json` plus the four root skill directories. Assert Git tracks the marketplace, continues to ignore `.agents/skills/`, and `plugins/<skill-name>/` copies do not exist.

- [x] **Step 2: Run the focused test and confirm it fails because manifests are missing**

Run: `node --test tests/codex_plugin.test.mjs`
Expected: FAIL on absent manifests.

- [x] **Step 3: Add manifests using documented paths**

Use root `plugin.json`; set `extensions.com.openai.hooks` to `./hooks/hooks.json`. Update `.gitignore` to allow only `.agents/plugins/marketplace.json` within `.agents/`. Make that marketplace point to the repository root with local source path `./` and `AVAILABLE` installation policy. Configure its hook command to run `node "${PLUGIN_ROOT}/hooks/user_prompt_submit.js"`.

- [x] **Step 4: Run focused tests and parse both manifests**

Run: `node --test tests/codex_plugin.test.mjs`
Run: `node -e 'for (const p of ["plugin.json", "hooks/hooks.json", ".agents/plugins/marketplace.json"]) JSON.parse(require("node:fs").readFileSync(p, "utf8")); console.log("3 manifests parsed")'`
Expected: All tests pass and output is `3 manifests parsed`.

### Task 3: Document local Codex desktop use

**Files:**
- Create: `docs/codex-plugin.md`
- Modify: `README.md`
- Modify: `.github/workflows/ci.yml`
- Modify: `tests/codex_plugin.test.mjs`

**Interfaces:**
- Consumes: Marketplace name, plugin name, and trust behavior from Task 2.
- Produces: User-facing local installation, review/trust, and live-test instructions linked from the README.

- [x] **Step 1: Add a failing CI coverage test**

Assert `.github/workflows/ci.yml` runs all `tests/*.test.mjs` files in its Node test step, so the Codex plugin tests run in CI.

- [x] **Step 2: Run the focused test and confirm it fails because CI omits the new test file**

Run: `node --test --test-name-pattern='CI runs all Node test files' tests/codex_plugin.test.mjs`
Expected: FAIL because CI currently runs only `tests/plugin_smoke.test.mjs`.

- [x] **Step 3: Write the local installation guide**

Document repo marketplace discovery in Codex desktop, plugin installation, manual hook review/trust, app restart or new session as needed, how to test a prompt, and the local-only/public-publication limit. Do not claim the plugin is live-installed.

- [x] **Step 4: Prepare the repository test environment**

Run: `python3.14 -m venv .venv`
Run: `.venv/bin/python -m pip install -r requirements-dev.txt`
Expected: The pinned development dependencies install in the worktree virtual environment.

- [x] **Step 5: Link the guide from README installation and repository map sections, and add the Node suite to CI**

Identify Codex as a local desktop plugin alongside OpenCode. Update CI's Node test command to run all `tests/*.test.mjs` files. Preserve existing install paths and claims.

- [x] **Step 6: Run repository verification**

Run: `node --test tests/codex_plugin.test.mjs`
Run: `node --test tests/*.test.mjs`
Run: `.venv/bin/python -m unittest discover -s tests -v`
Run: `.venv/bin/python scripts/validate.py`
Run: `.venv/bin/python scripts/check_privacy.py`
Run: `.venv/bin/python evaluation/evaluate.py score`
Run: `.venv/bin/python evaluation/readers.py score`
Run: `python3 scripts/check_install.py`
Expected: Each command exits `0`; output reports no failures.

### Task 4: Fix review findings

- [x] Reject `UserPromptSubmit` input unless `prompt` is a string, with missing and numeric prompt tests.
- [x] Limit the `.agents` ignore exception to the repository root and test nested paths with `git check-ignore --no-index`.
- [x] Document Node.js/PATH requirements, current hook review steps, script re-review after changes, and a plugin-specific context phrase test.
- [x] Run focused tests and complete repository verification.

- [x] **Step 7: Review the final diff against the approved spec**

Run: `git diff --check` and `git status --short`. Confirm no skill files changed, no global Codex config changed, and no public publish or remote action occurred.
