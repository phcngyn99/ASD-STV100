# Research and source register

## TL;DR

Thirteen sources ground the design; each carries an explicit access boundary, and the official ASD-STE100 standard is never redistributed. Source classes:

| Class | Sources | What they ground |
| --- | --- | --- |
| Official standard | ASD-STE100 Issue 9 (+FAQ) | Stable vocabulary, procedural/descriptive writing |
| Human–AI interaction | Amershi 2019, Bansal 2024, Zhang & Choi 2025 | Uncertainty, boundaries, clarification costs |
| Vietnamese linguistics | Đinh 2008, Nguyễn Phú Phong 1996, Simpson & Ngo 2018, Nguyễn Đình-Hoà 1996, Nguyen & Kauchak 2022 | Word boundaries, pronouns, classifiers, tense, simplification |
| Tooling and style | Microsoft style guides, Agent Skills spec, Vercel skills CLI | Conventions, packaging, installation |
| Controlled languages | Kuhn 2014 | Distinct CNL purposes |

Caveat: findings support design decisions; they do not establish the effectiveness of these particular skills. The Vietnamese Microsoft guide could not be opened and is not treated as verified evidence.

Reviewed 2026-12-03. Source findings support design decisions; they do not establish the effectiveness of these particular skills.

| Source | Evidence used | Version and access boundary |
| --- | --- | --- |
| [ASD-STE100 Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf), [official FAQ](https://www.asd-ste100.org/STE_faq.html) | Stable vocabulary, prescribed meanings, identifiable actions, procedural and descriptive writing | Issue 9, 2025-01-15. Official PDF inspected in temporary storage. FAQ identified this as current. |
| [Kuhn, A Survey and Classification of Controlled Natural Languages](https://aclanthology.org/J14-1005/) | Controlled languages serve distinct human communication, translation, and formal representation purposes | Computational Linguistics 40(1), 2014, pp. 121–170; DOI 10.1162/COLI_a_00168. |
| [Amershi et al., Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/) | Uncertainty, capability boundaries, correction, and user control need explicit treatment | CHI 2019; DOI 10.1145/3290605.3300233. Primary research. |
| [Bansal et al., Challenges in Human-Agent Communication](https://www.microsoft.com/en-us/research/publication/human-agent-interaction-challenges/) | Grounding and communication problems operate in both user-to-agent and agent-to-user directions | MSR-TR-2024-53, December 2024. Primary technical report. |
| [Zhang and Choi, Clarify When Necessary](https://aclanthology.org/2025.findings-naacl.306/) | Deciding whether to clarify is distinct from generating a question; clarification has interaction costs | Findings of NAACL 2025, pp. 5541–5558. Primary research. |
| [Đinh et al., Word Segmentation of Vietnamese Texts](https://aclanthology.org/L08-1355/) | Vietnamese whitespace does not reliably identify lexical word boundaries | LREC 2008. No corpus redistributed. |
| [Nguyễn Phú Phong, Personal pronouns and pluralization in Vietnamese](https://sealang.net/sala/archives/pdf8/nguyen1996personal.pdf) | Person reference interacts with plurality and social relations | Mon-Khmer Studies 25, 1996, pp. 7–14. Primary paper in scholarly archive. |
| [Simpson and Ngo, Classifier syntax in Vietnamese](https://link.springer.com/article/10.1007/s10831-018-9181-5) | Classifier distribution differs between nouns | Journal of East Asian Linguistics 27, 2018, pp. 211–246. Publisher abstract inspected; subscription full text not accessed. |
| [Nguyễn Đình-Hoà, Vietnamese verbs](https://sealang.net/sala/archives/pdf8/nguyen1996vietnamese.pdf) | Verbs do not inflect for tense; context and temporal expressions matter | 1996 primary linguistic paper. Do not map individual particles mechanically to English tenses. |
| [Nguyen and Kauchak, Complex Word Identification in Vietnamese](https://aclanthology.org/2022.mia-1.6/) | Lexical familiarity is one aspect of text simplification | MIA 2022. Frequency does not establish semantic equivalence. |
| [Microsoft Localization Style Guides](https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides), [technical writing guidance](https://learn.microsoft.com/en-us/contribute/content/style-quick-start) | Localization needs language-specific conventions and terminology | Official index updated 2025-04-25. Vietnamese download could not be opened; its detailed rules are not treated as verified evidence. |
| [Agent Skills specification](https://agentskills.io/specification) | YAML metadata, directory naming, package resources, progressive disclosure, relative references | Live specification checked 2026-12-03; no numbered release displayed. |
| [Vercel skills CLI](https://github.com/vercel-labs/skills) | Local discovery, named selection, project installation, agent targets | npm skills 1.10.0, Node >=22.20.0. MIT-licensed tooling; downloaded version and package integrity were queried. |

## Source rights

The official PDF is 434 pages. Inspected file SHA-256: `d1f4ea9e7cd6e46b47aa9057209f99e78c0e9cfc4e27a5b07895b05c1a166431`.
Its copyright page restricts reproduction and identifies special permissions for specified organizations. This project does not assume eligibility.
The repository excludes the standard, dictionary, source examples, and third-party papers. It provides original instructions, original examples, brief attributed summaries, and links.
Package MIT licenses cover original project material only. Each installed package carries its own rights notice.
ASD-STE100 is a trademark of ASD. Neither package is endorsed by ASD; asd-stv100 is not an official Vietnamese standard.

## What transfers from STE

Terminology consistency, clear actions, explicit conditions, and manageable steps remain useful in technical dialogue.
Official STE also restricts vocabulary and grammar for document production. An interactive assistant needs questions, evidence state, assumptions, and language negotiation.
The packages therefore distinguish official-source summaries from adapted English rules and new agent rules. The complete dictionary and verb inventory are not enforced.

Official procedural and descriptive sentence limits differ. A universal word cap would misrepresent that distinction and can detach an exception from its rule.
The project treats sentence length as a review signal. This differs from official compliance checking and cannot certify compliance.
The requested package identifiers remain, with independent visible titles and explicit source boundaries.

## Vietnamese derivation

Whitespace segmentation motivates rejecting transplanted English word limits. Vietnamese lexical words can contain multiple written syllables.
Pronoun research motivates named technical components where a social pronoun has several referents. Established address forms remain valid.
Classifier research motivates natural noun-specific choices rather than inserting “cái” everywhere.
Verb research motivates preserving context, pending/ongoing/completed state, and temporal particles when these affect meaning.
The framework allows topic-first constructions and clear contextual subject omission. It does not enforce an English sentence template.
Mixed-language rules preserve team-defined English terms and identifiers; an explanation in Vietnamese may introduce a term without renaming it.
These are project design inferences. The cited authors did not specify these skills.

## Ambiguity and shared understanding

The internal meaning record tracks goal, actor, action, target, conditions, exceptions, quantities, evidence, and unresolved decisions.
Lexical ambiguity needs a stable task-specific sense. Referential ambiguity needs context or a targeted question.
Logical ambiguity requires preserving negation, quantifiers, necessary/sufficient conditions, and modal force.
Temporal ambiguity requires ordering and state. Pragmatic ambiguity requires separating capability, permission, and obligation.
Epistemic ambiguity requires distinguishing observation, hypothesis, and verification. A chronology does not prove causation.
Quantitative ambiguity requires exact units, thresholds, distributions, and time windows.

Clarify only when plausible interpretations materially change the outcome. A low-impact reversible gap can use a labeled assumption.
Independent read-back tests whether recipients recover the same operational meaning. Agreement alone is insufficient if both readers infer the wrong meaning.
This is a lightweight natural-language framework, not a formal language with guaranteed unique parses.

## Distribution choice

Use `skills/<name>/SKILL.md` with package-local references, license, notice, and optional OpenAI metadata.
No package depends on its sibling or repository root. The shared interaction contract is duplicated intentionally and checked for equality.
Generic metadata supports portable discovery. OpenAI-specific UI metadata is optional and has no runtime tool dependency.
CLI listing proves installer discovery, not automatic selection by every host or model. Local-path installation needs no public release.

## Evidence limits

The pilot uses authored cases and agents from the same platform. It is not a human comprehension study or a cross-model efficacy claim.
Regional Vietnamese usage, varied domain expertise, long conversations, host auto-selection, and real deployments need further evidence.
Token counts are diagnostic and include instruction overhead; no provider billing reduction is asserted.
