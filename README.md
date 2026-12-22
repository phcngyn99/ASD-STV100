<div align="center">

<pre>
   ╭────╮╭────╮
   │ ◉  ││ ◉  │
   ╰─┬──╯╰─┬──╯
     │     │
╔════╧═════╧════╗
║███████████████║
╠═══════╦═══════╣
║ ────  ║  ──── ║
╚═══════╩═══════╝
(●●●●●●●●●●●●●●●)
    [ ASDEE ]
</pre>

<h1 align="center">Meet Asdee</h1>
<p align="center"><strong>Controlled technical communication for human–AI work.</strong><br>
Four skills for OpenCode and Codex desktop — every answer leads with its point.</p>
<p align="center">
  <a href="#tl%3Bdr">The 30-second read</a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#results">Results</a> ·
  <a href="#reproduce">Reproduce</a> ·
  <a href="#license">License</a>
</p>

</div>

## TL;DR

This repository ships four communication skill packages, the `asdstv100` OpenCode plugin, and a local Codex desktop plugin. Answer first:

| Fact | Value |
|---|---|
| OpenCode plugin | `asdstv100` v0.3.3 (git-installed, pinned) |
| Codex desktop plugin | `asdstv100-codex` v0.1.0 (repo-local marketplace, hook review required) |
| Skills | `asd-ste100`, `asd-stv100`, `tldr`, `vfc` — available through both plugins |
| OpenCode install | `opencode plugin add "asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.3.3"` |
| Codex install | See [Codex desktop plugin](docs/codex-plugin.md) |
| Prompt guidance | OpenCode and Codex add the same skill reminder to each request; substantive replies default to tldr presentation, and vfc visuals are preferred for explanations and comparisons |
| Verification | 37 Node tests, Python battery, CI, standalone harness |
| Other installs | Codex CLI / Claude Code skill copies from `skills/` |

Caveats: both plugins encourage skill use, not enforce it. Codex hooks require manual review and trust. The skills preserve conditions, negation, quantities, and required output formats; they clarify ambiguities instead of guessing; they never require users to write controlled language. Full detail: [the plugin guide](docs/plugin-guide.md).

## Install

| Install | Use |
|---|---|
| OpenCode plugin | the nudge in every request and the four skills in every project — pinned to a tag |
| Codex desktop plugin | the four skills and prompt reminder from this repository's local marketplace — [setup](docs/codex-plugin.md) |
| Project copy | the four skills in one project, from that project's `.agents/skills/` |
| Global copy (`-g`) | the four skills in every project, from `~/.agents/skills/` |
| Single skill or another host | copy one folder from `skills/` into the host's skill directory |

```sh
source_dir=<project-root>

# OpenCode plugin — one command, pinned to a tag:
opencode plugin add "asdstv100@git+https://github.com/phcngyn99/ASD-STV100.git#v0.3.3"

# Project copy — all four skills for OpenCode:
npx --yes --registry=https://registry.npmjs.org skills@1.10.0 add "$source_dir" --skill '*' --agent opencode --copy --yes
```

The add command writes the pinned spec into the global config for you; pinning to a pushed tag is deliberate — an unpinned spec re-resolves the repository HEAD on every reconciliation. Copy installs are snapshots: rerun the command after updating this source. The pinned installer needs Node.js >=22.20.0.
Every other variant (single skill, Codex CLI, Claude Code, global `-g`) and the safe-iteration loop for editing the OpenCode plugin: [the plugin guide](docs/plugin-guide.md). For Codex desktop setup, see [the local plugin guide](docs/codex-plugin.md).

## Use

```text
Use $asd-ste100 to rewrite this requirement without changing its conditions:
Archive a run only if every check passed and no hold is active.
```

```text
$tldr Ten-second read of the deployment section.
```

Explicit output-language requests take precedence; otherwise use the established conversation language. `tldr` controls selection and length; `vfc` controls representation and progression; each composes with the language skills.

## Results

The recorded 24-case pilot: complete meaning preservation improved from **8/12 to 12/12 English** and **11/12 to 12/12 Vietnamese**; two independent agent readers recovered **34/34 guided interpretation fields**. A small agent-evaluated pilot — not a human-reader study; no token-saving claim.
Evidence: [results and limitations](evaluation/RESULTS.md), [raw outputs](evaluation/results/), [independent review](evaluation/results/independent-review.md).

## Reproduce

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate.py
.venv/bin/python evaluation/evaluate.py score
.venv/bin/python evaluation/readers.py score
python3 scripts/check_install.py
```

CI (`ci.yml`) runs this battery on every push. `release.yml` re-runs it at a pushed `v*` tag and publishes byte-verified release artifacts; to cut a release, push the tag. Protocol details: [the evaluation rubric](evaluation/rubric.md).

## Repository map

| Path | Purpose |
| --- | --- |
| `skills/…` | The four self-contained packages |
| [Codex desktop plugin](docs/codex-plugin.md) | Local marketplace setup, hook review, and testing |
| [Design](docs/design.md) · [Research](docs/research.md) · [Decisions](docs/decisions.md) | Framework, sources, trade-offs |
| [Plugin guide](docs/plugin-guide.md) | The plugin, its defenses, install patterns, safe iteration |
| [Evaluation protocol](evaluation/rubric.md) | Collection, blinding, scoring, read-back |
| `evaluation/results/` | Raw outputs, ratings, review, installation proof |
| `scripts/`, `tests/` | Structural and installation verification |

## License

Original project material is MIT-licensed. These skills are independent and unofficial: ASD-STE100 is an ASD trademark, and nothing here certifies official compliance or is an ASD-issued Vietnamese standard. Consult [the documented limits](evaluation/RESULTS.md) before extending claims beyond the evidence.
