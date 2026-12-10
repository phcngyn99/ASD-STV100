"""Behavioral tests for the privacy gate script."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'check_privacy.py'


class PrivacyCheckTests(unittest.TestCase):
    def run_check(self, repo, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args],
                              cwd=repo, text=True, capture_output=True)

    def init_repo(self, files):
        directory = tempfile.TemporaryDirectory()
        repo = Path(directory.name)
        subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
        subprocess.run(['git', 'config', 'user.email', 'test@example.invalid'], cwd=repo, check=True)
        subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=repo, check=True)
        for name, content in files.items():
            path = repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            subprocess.run(['git', 'add', name], cwd=repo, check=True)
        subprocess.run(['git', 'commit', '-qm', 'init'], cwd=repo, check=True)
        self.addCleanup(directory.cleanup)
        return repo

    def test_clean_tree_passes(self):
        repo = self.init_repo({'README.md': '# Clean\n\nNo private markers here.\n'})
        result = self.run_check(repo)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('clean', result.stdout.lower())

    def test_private_marker_fails_with_context(self):
        repo = self.init_repo({
            'docs/notes.md': 'line one\nsource_dir=/Users/someone/Work/not-finn/ASDSTV100\nline three\n',
        })
        result = self.run_check(repo)
        self.assertEqual(result.returncode, 1)
        output = result.stdout + result.stderr
        self.assertIn('docs/notes.md:2', output)
        self.assertIn('not-finn', output)

    def test_agent_root_marker_fails(self):
        repo = self.init_repo({'results.md': 'Reviewed by `/root/independent_review` today.\n'})
        result = self.run_check(repo)
        self.assertEqual(result.returncode, 1)
        self.assertIn('results.md:1', result.stdout + result.stderr)

    def test_home_path_pattern_fails(self):
        repo = self.init_repo({'provenance.json': '{"agent": "agent:baseline", "path": "/Users/fin"}\n'})
        result = self.run_check(repo)
        self.assertEqual(result.returncode, 1)
        self.assertIn('provenance.json:1', result.stdout + result.stderr)

    def test_untracked_files_are_ignored(self):
        repo = self.init_repo({'README.md': 'clean\n'})
        (repo / 'scratch.md').write_text('contact /Users/FinNguyen\n')
        result = self.run_check(repo)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_allow_pattern_suppresses_match(self):
        repo = self.init_repo({'README.md': 'placeholder stays, but /root/reviewer reviewed\n'})
        wrong_allow = self.run_check(repo, '--allow-pattern', 'not-finn')
        self.assertEqual(wrong_allow.returncode, 1)
        right_allow = self.run_check(repo, '--allow-pattern', '/root/')
        self.assertEqual(right_allow.returncode, 0, right_allow.stdout + right_allow.stderr)


if __name__ == '__main__':
    unittest.main()
