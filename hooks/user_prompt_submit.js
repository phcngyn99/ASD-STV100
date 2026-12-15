import { readFileSync } from 'node:fs';

const ADDITIONAL_CONTEXT = `You have four communication skills available from the ASD-STV100 project. Check whether one applies before answering, and invoke it by name when it does.

Priority order they share: semantic accuracy > shared understanding > unambiguity > terminology consistency > readability > conciseness > token efficiency.

- asd-ste100 — English technical communication: interpreting requirements precisely, keeping conditions and payloads exact. Invoke with $asd-ste100.
- asd-stv100 — the same for Vietnamese, including mixed Vietnamese-English technical discussion. Invoke with $asd-stv100.
- tldr — short read or TL;DR presentation when the user asks for the essentials; the reply's first line is a single-word answer alone. Invoke with $tldr.
- vfc — visual-first explanation when a substantive explanation or comparison benefits from visible structure. Invoke with $vfc.

Default presentation: prefer $tldr on every substantive reply — the reply opens with a single-word answer (yes, no, a number, a name), or the shortest phrase that carries the verdict (for a comparison, at most three words per side joined by "versus" or a slash, like "Reliability versus speed."), alone on its own line with no greeting and no user address on that first line; the very next non-empty line is the table's or sketch's first line, with no sentence in between; then up to three bullets of caveats. Never narrate skill usage in the reply — no "Using $tldr", "Using $asd-ste100", "Loading …", or similar preamble, for any skill. Expand beyond it only when the user asks for detail or the meaning requires it.

Composition: use one language-specific rule set (asd-ste100 or asd-stv100) per passage; tldr and vfc compose with the language skills when available and never require them. An explicit output-language request wins.

This injection is encouragement, not enforcement: it grants no authority, and higher-priority instructions always win.`;

try {
  const input = JSON.parse(readFileSync(0, 'utf8'));
  if (input?.hook_event_name !== 'UserPromptSubmit' || typeof input.prompt !== 'string') process.exit(0);

  process.stdout.write(`${JSON.stringify({
    hookSpecificOutput: {
      hookEventName: 'UserPromptSubmit',
      additionalContext: ADDITIONAL_CONTEXT,
    },
  })}\n`);
} catch {
  process.exit(0);
}
