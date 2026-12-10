"""Fail when tracked files contain private markers that the published tree must not carry.

The patterns mirror the privacy scrub conventions used to publish this repository:
local filesystem paths, host-specific agent identifiers, and personal names or
handles. The scan covers the invoking repository's tracked files only, so caches
and virtualenvs never trigger it.

The script itself and its behavioral test file are excluded from the scan: both
must contain the pattern literals to define and exercise them.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

# Named constants: auditable patterns, longest-first so specific forms win.
# Each entry is a compiled regular expression matched case-insensitively.
PATTERNS = {
    'local-repo-path': re.compile(r'/users/finnguyen/work/not-finn/asdstv100', re.IGNORECASE),
    'worktree-path': re.compile(r'/users/finnguyen/\.codex/worktrees/', re.IGNORECASE),
    'home-path': re.compile(r'/users/[a-z0-9._-]+', re.IGNORECASE),
    'agent-identifier': re.compile(r'/root/[a-z0-9_-]+', re.IGNORECASE),
    'personal-name': re.compile(r'fin\s+nguyen', re.IGNORECASE),
    'directory-name': re.compile(r'not-finn', re.IGNORECASE),
    'github-handle': re.compile(r'phcngyn99(?!/asd-stv100\b)', re.IGNORECASE),
}

# Files that define or exercise the patterns and therefore carry their literals.
EXCLUDED = {'scripts/check_privacy.py', 'tests/test_privacy_check.py'}


def repository_root():
    toplevel = subprocess.run(['git', 'rev-parse', '--show-toplevel'], text=True,
                              capture_output=True, check=True)
    return Path(toplevel.stdout.strip())


def tracked_files(root):
    listing = subprocess.run(['git', 'ls-files', '-z'], cwd=root, text=True,
                             capture_output=True, check=True)
    return [Path(entry) for entry in listing.stdout.split('\0') if entry]


def scan(root, allow_patterns):
    findings = []
    for path in tracked_files(root):
        if str(path) in EXCLUDED:
            continue
        try:
            lines = (root / path).read_text(encoding='utf-8', errors='replace').splitlines()
        except OSError:
            continue
        for number, line in enumerate(lines, start=1):
            if any(allowed.lower() in line.lower() for allowed in allow_patterns):
                continue
            for label, pattern in PATTERNS.items():
                if pattern.search(line):
                    findings.append((str(path), number, label, line.strip()))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allow-pattern', action='append', default=[],
                        help='Skip any line containing this text (repeatable).')
    args = parser.parse_args()
    root = repository_root()
    findings = scan(root, args.allow_pattern)
    if findings:
        for path, number, label, context in findings:
            print(f'{path}:{number}: {label}: {context}', file=sys.stderr)
        print(f'FAIL: {len(findings)} private marker(s) found in tracked files.', file=sys.stderr)
        return 1
    print(f'clean: {len(tracked_files(root))} tracked files scanned, no private markers.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
