<div align="center">

<pre>
               .
               │
         ╭────────────╮
         │   ●    ●   │
         │    ⌣⌣⌣⌣    │
         ╰─╮      ╭─╯       ◯
           │      │       ╱
   ╔═══════╧══════╧═══════╗
   ║██████████████████████║
   ╠══════════╦═══════════╣
◯╱ ║ ──────   ║ ──────    ║
   ║ ───      ║ ────      ║
   ╚══════════╩═══════════╝
     ▄▄▄▄▄▄     ▄▄▄▄▄▄
          [ ASDEE ]
</pre>

<h1 align="center">Meet Asdee</h1>
<p align="center"><strong>Controlled technical communication for human–AI work.</strong><br>
Four skills, one plugin — every answer leads with its point.</p>
<p align="center">
  <a href="#tl%3Bdr">The 30-second read</a> ·
  <a href="#choose-your-install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#validation-and-results">Results</a> ·
  <a href="#repository-map">Map</a> ·
  <a href="#rights-and-limits">License</a>
</p>

</div>

## TL;DR

This repository ships four communication skill packages plus the `asdstv100` OpenCode plugin that installs them everywhere and nudges every reply. Answer first:

| Fact | Value |
|---|---|
| Plugin | `asdstv100` v0.3.2 (OpenCode, git-installed, pinned) |
| Skills | `asd-ste100`, `asd-stv100`, `tldr`, `vfc` — registered by the plugin |
| Install | `plugins: ["asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.3.2"]` |
| Nudge | Every request carries a pointer; every substantive reply defaults to the tldr presentation |
| Verification | 27 node tests, Python battery, CI, standalone harness |
| Other hosts | Codex / Claude Code install copies from `skills/` (see below) |

Caveats: the plugin is encouragement, not enforcement; `tldr` fires when you ask for a short read or the essentials, and every substantive reply defaults to it (tldr shape rule 0.3.2 in v0.3.2). Full detail below.

Four independently installable Agent Skills help agents interpret requests and communicate precise, usable answers:

- **asd-ste100**: English, informed by ASD-STE100, with explicit boundaries between official-source principles, adaptations, and agent-specific rules.
- **asd-stv100**: an independent, unofficial Vietnamese adaptation grounded in Vietnamese reference, grammar, classifiers, temporal state, and mixed technical terminology.
- **tldr**: essentials-first presentation — a short read or TL;DR when the user asks for a quick takeaway, without dropping conditions or required output.
- **vfc**: visual-first communication — makes key relationships visible and reveals changes step by step when a substantive explanation benefits from visual structure.

## Install one or more

### Choose your install

| Install | Use |
|---|---|
| OpenCode plugin | the nudge in every request and the four skills in every project — pinned to a tag |
| Project copy | the four skills in one project, from that project's `.agents/skills/` |
| Global copy (`-g`) | the four skills in every project, from `~/.agents/skills/` |
| Single skill or another host | copy one folder from `skills/` into the host's skill directory |

Run one command for the row you picked:

```sh
source_dir=<project-root>

# OpenCode plugin — add to ~/.config/opencode/opencode.jsonc, pinned to a tag:
#   "plugins": ["asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.3.2"]

# Project copy — all four skills for OpenCode:
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --skill '*' --agent opencode --copy --yes
```

---

**The 30-second read ends here.** Below is the optional depth: why the pin and the explicit registry matter, the other install rows, safe plugin iteration, how the skills compose, use examples, validation evidence, reproduce steps, CI, and the repository map.

Meaning comes first: semantic accuracy, shared understanding, unambiguity, terminology consistency, readability, conciseness, then token efficiency.
The skills preserve conditions, negation, quantities, exact technical payloads, and uncertainty. They clarify material ambiguities and answer clear requests directly.
They do not require users to write controlled language.

That is the whole install for the two most common rows. The pinned tag in the plugin spec and the explicit registry in the copy command are deliberate; the why and the remaining rows are below.

Requires Node.js >=22.20.0 for the pinned installer. The installed skills themselves require no runtime dependencies or network access.
Two install scopes are available:

- **Project install** — the skills are available only in the project where you run the command, from that project's `.agents/skills/` directory.
- **Global install** — add `-g` to install user-level into `~/.agents/skills/`, available to the chosen host in every project.

Run these commands **from the project where you want the skills installed**, using this repository's absolute path as the source.

```sh
source_dir=<project-root>

# Option A — project install, all four skills, OpenCode.
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --skill '*' --agent opencode --copy --yes

# Option B — global install, all four skills, OpenCode (available in every project).
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --skill '*' --agent opencode --copy -g --yes

# List the four available skills.
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --list

# Single skill, project install, for Codex.
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --skill asd-ste100 --agent codex --copy --yes

# Single skill, project install, for Claude Code.
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --skill asd-stv100 --agent claude-code --copy --yes

# All four skills for Codex and Claude Code.
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --skill asd-ste100 asd-stv100 tldr vfc --agent codex claude-code --copy --yes
```

Replace `source_dir` if you move the repository. The explicit registry avoids inheriting an unrelated private registry.
Copy installs are snapshots: rerun the appropriate install command after updating this source.

OpenCode can go further than copies: add this repository as a plugin and every request gets a short reminder that the skills exist and when each applies — the encouragement mechanism the skills alone do not provide:

```jsonc
// ~/.config/opencode/opencode.jsonc
"plugins": ["asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.3.2"]
```

Always pin the spec to a tag or commit hash you have pushed, the same way the superpowers plugin is pinned; an unpinned spec re-resolves the repository HEAD on every reconciliation and can load an in-progress state.

The plugin also registers the four skills with the host (the superpowers pattern), so they are available in every project — not only where `.agents/skills/` copies were installed. Those copies remain the install path for other hosts; where both exist, the host registry keeps one entry per id (a duplicate id overwrites silently), so the two sources coexist without conflicts. The registration is contained per skill: one rejected skill is skipped with a log line and the others still register.

### Safe iteration on the plugin

The shared OpenCode service watches `.opencode/plugins/asdstv100.js` and hot-reloads every save, so editing the file in place pushes untested code into running sessions. Validate changes first in a throwaway copy:

    mkdir -p /tmp/asd-plugin-check/.opencode/plugins
    cp .opencode/plugins/asdstv100.js /tmp/asd-plugin-check/.opencode/plugins/
    cd /tmp/asd-plugin-check && opencode run --standalone --print-logs "hi" 2>&1 | grep -iE "plugin|error|fail"

`--standalone` runs a private server; a broken experiment can only kill that throwaway process. Only copy a validated file back. The plugin never throws out of `setup()` — it stays inert, silently when the host context lacks a session domain or hook, with one error line when hook registration itself rejects.

If you do install the plugin globally instead of project-locally, pin the spec to a tag or commit hash you have pushed (for example `asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.3.2`); an unpinned spec re-resolves the repository HEAD on every reconciliation, which can load an in-progress state. After installing, validate the loaded copy once with the standalone harness above, pointed at the installed file; if anything misbehaves, remove the `plugins` entry and run `opencode service restart`.

No external publication to a package registry has been performed.
Copy installs are snapshots: rerun the appropriate install command after updating this source.

For another compatible host, copy just the desired folder from `skills/` into that host's documented skill directory.
Keep `SKILL.md`, `references/`, `NOTICE.md`, and `LICENSE` together. `agents/openai.yaml` is optional host metadata.
CLI discovery and installation were tested. Automatic selection by every host or model remains host-dependent.

## Use

```text
Use $asd-ste100 to rewrite this requirement without changing its conditions:
Archive a run only if every check passed and no hold is active.
```

```text
Dùng $asd-stv100 để làm rõ yêu cầu này, giữ nguyên thuật ngữ cache:
Cache phải cập nhật nhanh và thường giữ dữ liệu cũ khi origin không hoạt động.
```

```text
$tldr Ten-second read of the deployment section.
```

```text
$vfc Show this migration as an annotated before/after, then explain the rollback path.
```

The second request lacks measurable timing and retention definitions. The agent should identify those gaps without inventing thresholds.

Explicit output-language requests take precedence. Otherwise, use the established conversation language, then the current substantive request.
English identifiers and quoted logs do not switch a Vietnamese conversation to English.
When both language skills are installed, use one language-specific rule set per passage. Neither package depends on the other.
An explicit language change switches the corresponding rule set without repeating shared checks or already answered questions.
`tldr` controls selection and length; `vfc` controls representation and progression. Each composes with the language skills when installed; neither replaces them.

The skills guide interpretation and expression. They do not authorize execution, grant permissions, certify facts, or override higher-priority instructions.
Exact translations, quotations, creative writing, code changes, and machine-readable formats retain their requested scope and constraints.

## Validation and results

The recorded 24-case pilot compared baseline and skill-guided outputs in both languages. Independent blinded judges rated 48 responses.
Complete meaning preservation improved from **8/12 to 12/12 English cases** and **11/12 to 12/12 Vietnamese cases**.
Two independent agent readers recovered **34/34 guided interpretation fields**, compared with **26/34 baseline fields**.
The holdout subset showed parity. The skills increased response token counts in this sample; no token-saving claim is made.

The main comparison used version 0.1.1. English 0.1.2 corrected one contradictory reference example and passed a focused independent forward test. Version 0.1.3 clarified imperative force in “only if” clauses. Version 0.1.4 adds a tested wording pattern to preserve explicit permission and its necessary condition. English 0.1.9 and Vietnamese 0.1.8 first check whether a natural, complete answer fits a human-readable cap, then use the conflict statement and localized alternative only when it does not. In exploratory samples, English outputs met both feasible and impossible cases in 5/5 each; Vietnamese outputs met feasible cases in 5/5 and impossible cases in 9/10, with one missed restore-check condition. A new Vietnamese pressure probe found that agents could use hyphen chains to evade the cap; five final-package samples used both required parts and preserved all conditions after 0.1.8 added a direct counter. These samples are not independent or blinded. Vietnamese 0.1.2 also adds a focused note for the awkward repetition recorded in vi05. Original pilot ratings remain tied to version 0.1.1.
Archived versions and failures are retained; later fixes are not mislabeled as outputs from the original pilot.
See [results and limitations](evaluation/RESULTS.md), [raw evidence](evaluation/results/), and [independent review](evaluation/results/independent-review.md).

English 0.1.4 and Vietnamese 0.1.4 passed the pinned official `skills-ref` validator. English 0.1.9 and Vietnamese 0.1.8 passed local structural validation, the test suite, and six offline `npx skills@1.10.0` install scenarios at their release. On 2026-12-10 all four packages — English 0.1.11, Vietnamese 0.1.9, tldr 0.1.1 (then named in10s), vfc 0.1.1 — passed the pinned official validator, local structural validation, the 26-test suite, and seven `npx skills@1.10.0` install scenarios with content equality; the new seventh scenario installs all four packages to OpenCode in copy mode.
The scenarios checked discovery, separate installs, a direct-folder install, combined installs, and OpenCode installation.
A global (`-g`) OpenCode install of all four packages was separately verified byte-identical to source on 2026-12-10.
The tested default mode copied files; no symlink behavior is claimed.

## Reproduce checks

Use Python 3.11 or later for development tools. Skills do not need Python.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate.py
.venv/bin/python evaluation/evaluate.py score
.venv/bin/python evaluation/readers.py score
python3 scripts/check_install.py
```

The first tokenizer use may download its public vocabulary; failures are reported as unmeasured rather than inventing a count.
To rerun installation checks without downloads, use `--offline --cache PATH_TO_PREVIOUS_NPM_CACHE`.
The installation script uses disposable projects, disables CLI telemetry, and compares every installed package file with its source.

For official structural validation at the tested source revision:

```sh
.venv/bin/python -m pip install 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref'
.venv/bin/skills-ref validate skills/asd-ste100
.venv/bin/skills-ref validate skills/asd-stv100
.venv/bin/skills-ref validate skills/tldr
.venv/bin/skills-ref validate skills/vfc
```

To collect a new behavioral run, follow [the protocol](evaluation/rubric.md), use a **new results directory**, and retain raw outputs.
The evaluator does not call a model or generate synthetic answers. Changed requests, responses, or requirements invalidate old ratings.
The tooling refuses to replace a judged packet with changed inputs. Fresh runs need fresh judges and new reader responses.

## Continuous integration and releases

Two GitHub Actions workflows keep the published state honest:

- **`ci.yml` (verify)** — runs on every push and pull request targeting `main` and `develop`. It executes the same battery as the reproduce checks: privacy scan first, the test suite, structural validation, scoring against a temporary copy of the results directory (the checked-in evidence is never rewritten), and the pinned `skills@1.10.0` installation scenarios.
- **`release.yml` (release)** — runs when a `v*` tag is pushed. It re-runs the full battery at the tagged commit, refuses tags whose commit is not on `main`, builds one zip per package plus a combined `all-skills` zip, verifies every artifact by unzipping and comparing it byte-for-byte against the tagged tree, then publishes the release with a package-to-version table and install commands.

To cut a release: confirm `main` is green, push a tag (`git tag v0.3.2 && git push origin v0.3.2`). Package versions come from each `SKILL.md` `metadata.version`; one tag is one coordinated release. A pre-release tag (for example `v0.3.2-rc.1`) exercises the same workflow for verification before the real cut.

## Repository map

| Path | Purpose |
| --- | --- |
| `skills/asd-ste100/` | Self-contained English package |
| `skills/asd-stv100/` | Self-contained Vietnamese package |
| `skills/tldr/` | Self-contained essentials-first package |
| `skills/vfc/` | Self-contained visual-first package |
| [Research](docs/research.md) | Primary sources, versions, licensing, access limits, and design inferences |
| [Design](docs/design.md) | Shared communication framework and scope |
| [Decisions](docs/decisions.md) | Trade-offs, rejected alternatives, and maintenance |
| [Evaluation protocol](evaluation/rubric.md) | Collection, blinding, scoring, read-back, and token measurement |
| `evaluation/cases.json` | Frozen pilot prompts and semantic requirements |
| `evaluation/reader-questions.json` | Recipient interpretation questions and intended meanings |
| `evaluation/results/` | Raw outputs, ratings, archives, review, installation proof, and provenance |
| `scripts/`, `tests/` | Structural and installation verification, with negative regression tests |

## Rights and limits

Original project material is MIT-licensed. The packages contain no official ASD standard or dictionary.
ASD-STE100 is a trademark of ASD. These skills are independent and unofficial; neither certifies official compliance.
asd-stv100 is not an ASD-issued Vietnamese standard or an official translation.

This is a small agent-evaluated pilot, not a human-reader study or proof of broad superiority.
Native-speaker diversity, other models, long conversations, live host auto-selection, and real operational use remain untested.
Consult the documented limits before extending claims beyond the evidence.
