# ASDSTV100 Codex Desktop Plugin

## Intent

Give Codex desktop one local plugin that exposes the repository's four canonical communication skills and adds the existing OpenCode reminder to each submitted prompt. The plugin must stay advisory and keep skill content in the existing root `skills/` packages.

## Goals

- Package `asd-ste100`, `asd-stv100`, `tldr`, and `vfc` from the repository's root `skills/` directory without copies.
- Add a `UserPromptSubmit` command hook that returns the reminder through `hookSpecificOutput.additionalContext`.
- Preserve the current reminder's skill composition and tldr-default guidance.
- Make the package discoverable from a repo-local Codex marketplace.
- Verify manifests, marketplace paths, hook protocol, and documentation locally.
- Run the new Node tests in the repository's continuous integration workflow.
- Do not publish the plugin publicly.

## Non-goals

- Reproduce OpenCode's mutable context/system-array API.
- Change skill contents or install skills globally.
- Automatically install, enable, or trust plugin hooks.
- Package Codex CLI hooks or claim a live desktop load without observing it.

## Approaches

1. **Root plugin using canonical `skills/` (chosen).** Add portable root `plugin.json`, `.agents/plugins/marketplace.json`, and hook files. The marketplace points to `./`, so Codex reads skills already at the plugin root. This keeps one source of truth and matches the current repo layout.
2. **Plugin subdirectory with copied skills.** This creates a clearer package boundary, but duplicates four skill packages and requires synchronization checks.
3. **Skills only, reminder in `AGENTS.md`.** This avoids hooks, but does not package the per-prompt reminder with the Codex plugin.

The first approach is the only one that preserves the one-source-of-truth requirement and delivers the requested prompt reminder.

## Design

- Plugin name: `asdstv100-codex`.
- Initial plugin version: `0.1.0`.
- Display name: `ASDSTV100 for Codex`.
- Use the Agent Plugins root `plugin.json` manifest. Put hook configuration in `extensions.com.openai.hooks` and keep the portable plugin identity at the root.
- Declare a local repo marketplace in `.agents/plugins/marketplace.json`. Its local source path is `./`, relative to the repository root.
- Adjust `.gitignore` only enough to track `.agents/plugins/marketplace.json`; keep other `.agents/` content, including copied skills, ignored.
- Let Codex discover the four existing skill packages from root `skills/`.
- Configure `hooks/hooks.json` for `UserPromptSubmit` and run a dependency-free Node.js command at `${PLUGIN_ROOT}/hooks/user_prompt_submit.js`.
- For a valid `UserPromptSubmit` JSON event, emit JSON with `hookSpecificOutput.hookEventName` set to `UserPromptSubmit` and `additionalContext` equal to the existing OpenCode plugin's `BOOTSTRAP_BODY` in `.opencode/plugins/asdstv100.js`, without its `<extremely_important>` wrapper. This preserves the skill names, invocation syntax, composition rules, tldr-default preference, and advisory status.
- For malformed input or a different event, exit successfully without output. Never block or rewrite the user's prompt.
- Document local desktop discovery, installation, new-session testing, and the required manual hook review/trust step.

## Constraints and verification

- Use only Node.js built-ins for hook and tests.
- Keep skill content unchanged and avoid duplicate skill directories.
- Test valid output, exact parity with the existing OpenCode reminder, non-blocking shape, malformed input, wrong event, marketplace path, manifest hook path, and canonical skill directories.
- Run the focused Node test plus the repository's existing validation suite.
- Codex desktop may install a cached copy and does not run untrusted plugin hooks until the user reviews and trusts the hook definition. A live prompt check is complete only after observing it in a new desktop session.

## Documentation sources

- OpenAI plugin package guide: https://developers.openai.com/plugins/build/plugins
- Codex hooks guide: https://learn.chatgpt.com/docs/hooks
