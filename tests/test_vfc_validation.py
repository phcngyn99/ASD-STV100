import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/validate_vfc.py'

class ValidationTests(unittest.TestCase):
    def run_fixture(self, mutation=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'SKILL.md').write_text('---\nname: vfc\ndescription: Visual teaching\n---\n[Guide](guide.md)\n[Demo](demo.html)\n')
            (root/'guide.md').write_text('Guide')
            (root/'demo.html').write_text('<p>Demo</p>')
            if mutation: mutation(root)
            return subprocess.run([sys.executable,str(SCRIPT),str(root)],capture_output=True,text=True)
    def test_valid(self): self.assertEqual(self.run_fixture().returncode,0)
    def test_missing_entrypoint(self): self.assertNotEqual(self.run_fixture(lambda p:(p/'SKILL.md').unlink()).returncode,0)
    def test_wrong_name(self): self.assertNotEqual(self.run_fixture(lambda p:(p/'SKILL.md').write_text('---\nname: wrong\ndescription: x\n---')).returncode,0)
    def test_missing_frontmatter(self): self.assertNotEqual(self.run_fixture(lambda p:(p/'SKILL.md').write_text('hello')).returncode,0)
    def test_broken_reference(self): self.assertNotEqual(self.run_fixture(lambda p:(p/'guide.md').unlink()).returncode,0)
    def test_missing_asset(self): self.assertNotEqual(self.run_fixture(lambda p:(p/'demo.html').unlink()).returncode,0)
    def test_private_path(self): self.assertNotEqual(self.run_fixture(lambda p:(p/'guide.md').write_text('/'+'Users/example/private')).returncode,0)
    def test_escape(self): self.assertNotEqual(self.run_fixture(lambda p:(p/'guide.md').write_text('[Outside](../outside.md)')).returncode,0)

if __name__ == '__main__': unittest.main()
