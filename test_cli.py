"""End-to-end tests for diagnostics, exit codes and non-execution."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("quickstart.py").resolve()


class CommandLine(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.readme = self.root / "README.md"

    def invoke(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], cwd=self.root,
            capture_output=True, text=True, timeout=10,
        )

    def test_never_runs_snippet(self):
        self.readme.write_text("```py\nopen('marker', 'w')\n```")
        result = self.invoke()
        self.assertEqual(result.returncode, 0)
        self.assertFalse((self.root / "marker").exists())

    def test_multiple_files(self):
        self.readme.write_text("~~~py\nx = 1\n~~~")
        (self.root / "guide.md").write_text("# Guide\n```python\nx =\n```")
        result = self.invoke("README.md", "guide.md")
        self.assertEqual(result.returncode, 1)
        self.assertIn("guide.md:3:", result.stderr)
        self.assertIn("Python examples: 2 | Errors: 1", result.stdout)

    def test_empty(self):
        self.readme.write_text("# Title")
        self.assertEqual(self.invoke().returncode, 0)
        self.assertEqual(self.invoke("--require-examples").returncode, 1)

    def test_missing_file(self):
        self.assertEqual(self.invoke().returncode, 2)

    def test_invalid_encoding(self):
        self.readme.write_bytes(bytes([255]))
        self.assertEqual(self.invoke().returncode, 2)
