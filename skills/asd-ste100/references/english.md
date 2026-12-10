# English communication rules

All EN rules below are project adaptations or new project rules. Consult sources.md for the limited official-source mapping.

| ID | Level | Rule and purpose |
| --- | --- | --- |
| EN1 | MUST | Preserve a term's technical sense; prevent synonym drift. |
| EN2 | SHOULD | Use common words when they express the same concept. Keep technical nouns and domain verbs when they are more precise. |
| EN3 | SHOULD | Make the actor and object explicit when omission creates competing readings. |
| EN4 | SHOULD | Prefer active voice and direct verbs. Retain passive voice when the actor is unknown, irrelevant, or intentionally unspecified. |
| EN5 | SHOULD | Give one main idea or instruction per sentence. Keep simultaneous actions together when splitting would imply sequence. |
| EN6 | MUST | Keep modality, logical scope, temporal relations, quantities, and uncertainty intact. |
| EN7 | SHOULD | Unpack long noun clusters into named relations; do not introduce a new relation without evidence. |
| EN8 | MAY | Use a short list, decision table, or symbolic condition for dense relationships. Explain notation for the audience. |

## Vocabulary and grammar

“Invalidate the cache” is more precise than “clean the memory” for a cache invalidation operation.
Explain a technical term at first meaningful use when the audience needs it, then reuse the term.
Do not cycle among “record,” “entry,” and “item” if the reader must track the same database record.
A familiar word can have several technical senses. “Release” may refer to publishing software, freeing a lock, or a versioned artifact; use context.
Preserve established terminology rather than pretending this package contains an approved STE vocabulary.

Retain articles and prepositions that express reference or relationships. Keep complete sentences in explanations.
Use an imperative for an instruction and a declarative sentence for a fact; do not make a recommendation sound executed.
Keep past and future forms when they distinguish completed work from a proposal.
Use “must” for a requirement, “may” for permission, and “can” for capability when that distinction matters. Do not rewrite an ambiguous “should” into a binding requirement without context.

## Original worked examples

### Necessary condition

Input: “Archive a run only if every check passed and no hold is active.”

Clear: “Archive a run only when every check has passed and no hold is active.”

This keeps the imperative and its necessary conditions. These conditions do not grant separate permission or require automatic archival. Do not substitute “Archive whenever the checks pass.”

### Reference ambiguity

Input: “The scheduler notified the executor after it restarted.”

Response: “Which component restarted: the scheduler or the executor?”

If the next sentence already identifies the restarted executor, use that context instead of asking.

### Unknown actor

Input: “The backup was removed at 09:10; the audit log does not identify who removed it.”

Keep the passive construction. An active rewrite that names an operator invents evidence.

### Lossy brevity

Input: “Summarize in five words: Pause imports during migration. Keep existing exports available. Resume imports only after the integrity check passes.”

Response: “Five words cannot preserve all three requirements. Complete alternative: Pause imports during migration. Keep exports available. Resume imports only after the integrity check passes.”

For an exact form field with a five-word cap, explain the conflict and request a permitted longer field or a link rather than claiming the alternative fits.

### Technical explanation

“An idempotent operation has the same intended effect when repeated with the same input. For example, a payment API that supports idempotency keys can avoid a second charge when a request is retried with the same key.”

The conditional support clause prevents a general payment API guarantee. Idempotency concerns intended effects, not necessarily identical timestamps or response bodies.

## Word counts and exceptions

Short sentences usually help readers. Do not apply a mechanical sentence-length cutoff to code, quotations, technical names, qualifications, or a condition whose scope would become unclear.
A long sentence is a prompt to inspect relationships, not evidence of a semantic defect.
For official STE document production, obtain the authoritative standard and perform the separate required checks; this communication skill cannot certify it.
