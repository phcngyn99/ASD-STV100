# Plan: CI and GitHub releases

Design: `docs/superpowers/design/2026-12-10-ci-release.md` (same date). Branch: `feature/ci-release` from `develop`. Every task lands as its own commit; the battery below is the definition of done for each.

## Task 1 — Privacy gate script (TDD)

1. Write `tests/test_privacy_check.py` first: clean tree exits 0; a seeded private marker in a temp tracked file exits 1 with `file:line` context; `--allow-pattern` suppresses a match. Run: `python3 -m unittest tests.test_privacy_check -v` → fails (module missing).
2. Implement `scripts/check_privacy.py` to make the tests pass. Named pattern constants; scans `git ls-files`; `--allow-pattern`.
3. `python3 scripts/check_privacy.py` on the repo → exit 0. Full suite `python3 -m unittest discover -s tests` → OK.

## Task 2 — CI workflow

1. Create `.github/workflows/ci.yml` exactly per design §CI: triggers push/PR on `main`+`develop`; single `verify` job; Python 3.12 + dev requirements; Node 22; steps in the designed order with scoring against a temp copy (`--results`).
2. Validate YAML parses (`python3 -c "import yaml,sys; yaml.safe_load(open('.github/workflows/ci.yml'))"`); action names/SHAs reviewed by eye.
3. Commit.

## Task 3 — Release workflow

1. Create `.github/workflows/release.yml` per design §Release: `v*` tag trigger; ancestor check against `origin/main`; full battery re-run; per-skill zips + combined zip extracted from `metadata.version`; unzip-and-`diff -r` integrity gate; `gh release create` with notes table.
2. Validate YAML parses; commit.

## Task 4 — Documentation

1. README: new "Continuous integration and releases" section (what CI runs, how to cut a release, artifact contents). Decisions: add a "CI and releases" entry referencing the design doc.
2. Commit.

## Task 5 — Verification and merge

1. Local battery: validate (4 PASS), unittest (all OK), `check_privacy.py` (exit 0), `check_install.py` (7/7 PASS).
2. Push the feature branch; confirm the CI workflow triggers and goes green (`gh run list/view`).
3. Push a pre-release tag `v0.2.0-rc.1` to exercise the release workflow end-to-end; confirm the release exists with five artifacts and notes; then delete the rc tag and release (real release is the maintainer's call).
4. `finishing-a-development-branch`: fetch latest `develop`, merge the feature branch (conflicts resolve here, not on `develop`), then merge `develop` into `main` per the repo's merge practice, push.

## Boundaries

- No registry publication; no workflow changes beyond the two files; no scoring writes to `evaluation/results/`.
- Any failed check is reported as failed; nothing is marked done without its command output.
