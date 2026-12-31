import runpy
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Programs(unittest.TestCase):
    def test_generated_directory(self):
        subprocess.run([sys.executable, ROOT / "tools/programs.py", "--check"], check=True)

    def test_aging(self):
        starter = runpy.run_path(str(ROOT / "projects/aging/starter.py"))
        for seed in range(3):
            self.assertEqual(starter["compare"](seed), {"storage": (.75, .75), "repair": (1., .75)})
        page = (ROOT / "projects/aging/README.md").read_text()
        self.assertEqual(page.count("## AGE-"), 4)
        self.assertEqual(page.count("**Check**"), 4)
