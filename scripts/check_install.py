"""Verify discovery and separate/combined installs in disposable local projects."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAMES = ('asd-ste100', 'asd-stv100', 'in10s', 'vfc')
VERSION = '1.10.0'


def hashes(directory):
    return {str(p.relative_to(directory)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in directory.rglob('*') if p.is_file()}


def tree_hash(directory):
    payload = json.dumps(hashes(directory), sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(payload).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline', action='store_true', help='Require a previously cached CLI; prohibit npm downloads.')
    parser.add_argument('--cache', type=Path, default=Path(tempfile.gettempdir()) / 'asdstv100-npm-cache')
    args = parser.parse_args()
    source_hashes = {name: tree_hash(ROOT / 'skills' / name) for name in NAMES}
    report = {'cli': f'skills@{VERSION}', 'offline': args.offline,
              'node': subprocess.check_output(['node', '--version'], text=True).strip(),
              'source_skill_hashes': source_hashes, 'checks': []}
    with tempfile.TemporaryDirectory(prefix='asdstv100-install-') as temporary:
        base = Path(temporary)
        env = dict(os.environ, DISABLE_TELEMETRY='1', DO_NOT_TRACK='1', CI='1')
        # Isolate npm config and cache without repurposing HOME or CODEX_HOME.
        for key in ('userconfig', 'globalconfig'):
            config = base / f'{key}.npmrc'
            config.touch()
            env[f'npm_config_{key}'] = str(config)
        cli = ['npx', '--yes', '--registry=https://registry.npmjs.org', f'--cache={args.cache}']
        if args.offline:
            cli.append('--offline')
        cli.append(f'skills@{VERSION}')
        scenarios = [
            ('discover', ROOT, ['--list'], set()),
            ('english-only', ROOT, ['--skill', NAMES[0], '--agent', 'codex', '--copy', '--yes'], {NAMES[0]}),
            ('vietnamese-only', ROOT, ['--skill', NAMES[1], '--agent', 'codex', '--copy', '--yes'], {NAMES[1]}),
            ('direct-folder', ROOT / 'skills' / NAMES[1], ['--agent', 'codex', '--copy', '--yes'], {NAMES[1]}),
            ('both-agents', ROOT, ['--skill', *NAMES, '--agent', 'codex', 'claude-code', '--copy', '--yes'], set(NAMES)),
            ('default-mode', ROOT, ['--skill', *NAMES, '--agent', 'claude-code', '--yes'], set(NAMES)),
            ('opencode-copy', ROOT, ['--skill', *NAMES, '--agent', 'opencode', '--copy', '--yes'], set(NAMES)),
        ]
        for label, source, flags, expected in scenarios:
            project = base / label
            project.mkdir()
            command = cli + ['add', str(source), *flags]
            process = subprocess.run(command, cwd=project, env=env, text=True, capture_output=True, timeout=120)
            check = {'name': label, 'exit_code': process.returncode,
                     'command': command, 'output': (process.stdout + process.stderr).replace(str(base), '<temporary>')}
            report['checks'].append(check)
            if label == 'discover':
                check['passed'] = process.returncode == 0 and all(name in process.stdout for name in NAMES)
            else:
                installed = [p.parent for p in project.rglob('SKILL.md')]
                check['installed_paths'] = [str(p.relative_to(project)) for p in installed]
                check['installed_skill_hashes'] = {p.name: tree_hash(p) for p in installed}
                check['passed'] = process.returncode == 0 and {p.name for p in installed} == expected
                check['passed'] &= bool(installed) and all(hashes(p) == hashes(ROOT / 'skills' / p.name) for p in installed)
                check['passed'] &= all(check['installed_skill_hashes'].get(name) == source_hashes[name]
                                       for name in expected)
                if label in ('both-agents', 'default-mode'):
                    check['passed'] &= all((project / '.claude/skills' / name / 'SKILL.md').is_file() for name in NAMES)
                check['symlink_paths'] = [str(p.relative_to(project)) for p in project.rglob('*') if p.is_symlink()]
            print(f'{label}: {"PASS" if check["passed"] else "FAIL"}')
            if not check['passed']:
                break
    report['passed'] = len(report['checks']) == len(scenarios) and all(c['passed'] for c in report['checks'])
    output = ROOT / 'evaluation/results/installation.json'
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    return 0 if report['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
