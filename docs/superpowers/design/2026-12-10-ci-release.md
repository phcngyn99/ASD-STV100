# CI and GitHub releases for the skill packages

## TL;DR

Decided CI plus tag-driven per-package releases: one battery locally and in CI, releases stay deliberate.

### Plugin record chain

| Record | Decision | Status |
| --- | --- | --- |
| `2026-12-10-asd-plugin` | `asd-skills`: nudge-only, `context` hook, no registration | Superseded by `asdstv100` |
| `2026-12-10-asd-plugin-hardening` | `setup()` can never throw: entry guard, contained registration, client validation | Active |
| `2026-12-10-asd-plugin-shapes` | Register the nudge on `context`, `compaction`, `generate` | Active |
| `2026-12-10-asd-plugin-guard` | Signature-based re-injection guard scanning all of `system` | Active |
| `2026-12-10-asdstv100-plugin` | Rename to `asdstv100` v0.2.0; register all four skills | Active |
| `2026-12-10-asdstv100-tldr-default` | v0.2.1: every substantive reply defaults to the tldr presentation | Active |
| `2026-12-10-docs-tldr-vfc` | All docs lead with tldr blocks and vfc structure | This record |

Caveat: bodies below are preserved verbatim; this block only leads them.

Date: 2026-12-10. Status: design validated in conversation; owner confirmed the understanding lock and each design section.

## Understanding summary

- What: a GitHub Actions CI workflow verifying every push/PR to `main` and `develop`, and a tag-driven release workflow publishing one zip per skill package plus a combined zip.
- Why: every change gets the maintainer's verification battery automatically; releases become repeatable and byte-identical to their tag.
- Who: the maintainer, and consumers installing the packages from GitHub releases.
- Constraints: public repo (address as configured on the remote); no secrets beyond `GITHUB_TOKEN`; pinned tooling (`skills@1.10.0`, Python 3.12, Node 22, action SHAs).
- Non-goals: no registry publication, no multi-OS matrix, no auto-releases, no global-install story changes.

## Assumptions

1. A privacy-scan gate runs first in both workflows (this session re-established the scrub conventions; CI must keep `main` clean).
2. CI installs `requirements-dev.txt`, so token counting runs *measured* (the local dependency-less run degraded evidence once — see decision log).
3. Releases are cut from `main` only; the tag's commit must pass the full battery before artifacts are built.
4. Per-package version truth lives in each `SKILL.md` `metadata.version`; the release reads them.

## Decision log

| Decision | Alternatives considered | Why chosen |
|---|---|---|
| Two flat workflow files | Reusable composite actions; Make targets + thin CI | Two callers, ~10 steps — no abstraction payoff (YAGNI); steps mirror the README verbatim |
| CI push trigger broadened to all branches (amendment, same date) | Push filter limited to `main` and `develop` only | The first push of the workflows to a feature branch produced no run — a solo-maintainer repo needs verification on feature pushes too; pull-request filters unchanged |
| Tag-driven releases | Auto-release on version bump; manual `workflow_dispatch` | Deliberate releases; owner confirmed |
| Per-skill zips + combined zip | Single combined zip; notes only | Owner confirmed; consumers can take one package |
| Privacy gate as a repo script (`scripts/check_privacy.py`) | Inline grep in YAML | Testable, matches the repo's scripts+tests style, allowlist is versioned |
| `.gitignore` vs ignore for `.worktrees/` | Commit to `.gitignore` on `develop` | `.git/info/exclude` avoids a direct `develop` commit (repo rule) |
| CI scores a temp copy of `evaluation/results/` | Run scoring in place | Both tools accept `--results <dir>` and write only there; recorded evidence must never be rewritten (observed failure today) |
| `gh release create` over a third-party release action | `softprops/action-gh-release` | Fewer third-party actions to pin and trust |

## Final design

### CI workflow (`.github/workflows/ci.yml`)

Triggers: `push` and `pull_request` on `main` and `develop`. One job, `ubuntu-latest`, permissions `contents: read`, `concurrency` cancel-in-progress per ref:

1. Checkout (pinned SHA)
2. Python 3.12 + pip cache → `pip install -r requirements-dev.txt`
3. Node 22 + npm cache
4. `python scripts/check_privacy.py` — first, fail fast
5. `python -m unittest discover -s tests -v`
6. `python scripts/validate.py`
7. Copy `evaluation/results/` to a temp dir; `python evaluation/evaluate.py score --results <copy>` and `python evaluation/readers.py score --results <copy>` — measured, read-only toward the record
8. `python scripts/check_install.py` — last (longest, online npm)

### Release workflow (`.github/workflows/release.yml`)

Trigger: push of `v*` tags. One job, permissions `contents: write`:

1. Checkout at the tag; verify the tag commit is an ancestor of `origin/main` (refuse non-`main` tags)
2. Re-run the full CI battery on the tagged tree
3. Extract `metadata.version` per package; build `zip` per skill + `all-skills` zip
4. Unzip each artifact and `diff -r` against the tagged `skills/` tree — refuse non-identical artifacts
5. `gh release create <tag>` with the five zips; notes = generated changelog + package→version table + install commands pointing at the tag

### Privacy gate (`scripts/check_privacy.py`)

- Scans `git ls-files` tracked files only; named pattern constants covering the same markers the scrub removes (personal home paths, host agent identifiers, personal name, working-directory name, GitHub handle); exit 1 with `file:line` context on hits; `--allow-pattern` escape hatch versioned in the repo. The script and its own test file are excluded from the scan because they must carry the pattern literals; pattern matches never fire on the public repository address form `handle/repo-name`.
- Runs first in CI and again in the release job.
- Grep-class matching only; no secret scanning (different threat model; repo holds no credentials).

### Testing and edge cases

- `tests/test_privacy_check.py`: clean tree passes; seeded marker fails with context; allowlist suppresses a match.
- `check_install.py` network flake: accepted; rare re-run at this scale.
- Non-`main` tags refused by the ancestor check.
- Tag/version mismatch (e.g. `v0.3.0` vs metadata 0.1.x) proceeds but is visible in the release notes table — no hard block.
- Scoring never writes to the checked-in results directory.
