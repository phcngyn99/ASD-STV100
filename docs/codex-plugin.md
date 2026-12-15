# Codex desktop plugin

The repository includes a local Codex desktop plugin named `asdstv100-codex`. It packages `asd-ste100`, `asd-stv100`, `tldr`, and `vfc` from the canonical `skills/` directory and adds the OpenCode reminder on each `UserPromptSubmit` event.

## Install from this repository

Node.js must be installed, and `node` must be available on the Codex desktop app's execution `PATH`.

1. Open this repository in the Codex desktop app.
2. Restart the app if it was open before `.agents/plugins/marketplace.json` was added.
3. Open the Plugins Directory and select the `ASDSTV100 Local Plugins` marketplace.
4. Install `ASDSTV100 for Codex`.
5. Open **Review hooks** in the composer or **Settings > Hooks**. Review `hooks/hooks.json` and `hooks/user_prompt_submit.js`, then trust the hook only after you approve its command and behavior.
6. Start a new chat. Ask Codex to quote the exact sentence in its injected context that begins `This injection is encouragement`. This checks for the plugin-specific reminder, instead of relying on a response style that another skill could produce.

Codex skips plugin-bundled hooks until you review and trust the current hook definition and script. Review and trust the updated script again after each script change. The hook adds advisory developer context. It does not block or rewrite prompts.

## Update the local install

Codex installs a cached copy of a local plugin. After you change the plugin, refresh or reinstall it from the local marketplace, then restart the app and test in a new chat. See the [OpenAI plugin guide](https://developers.openai.com/plugins/build/plugins) and [Codex hooks guide](https://learn.chatgpt.com/docs/hooks) for current host behavior.

## Scope

This package targets manual installation in Codex desktop. It does not configure Codex globally or trust hooks automatically. Plugins with lifecycle hooks are not eligible for the public plugin directory. To install individual skills for other hosts, copy packages from `skills/` as described in the [plugin guide](plugin-guide.md).
