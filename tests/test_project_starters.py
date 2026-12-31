"""Run with python3 tests/test_project_starters.py."""
import math
from pathlib import Path
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "projects"


class Starters(unittest.TestCase):
    def test_relay(self):
        failure = runpy.run_path(str(PROJECTS / "optical-swarm/relay.py"))["failure"]
        self.assertAlmostEqual(failure(1, 1), math.exp(-1))
        self.assertAlmostEqual(failure(200000, 32), 2.5328331e-9, places=15)
        self.assertAlmostEqual(failure(2, 3, 4), 1-(1-math.exp(-3))**8)

    def test_arm(self):
        moment = runpy.run_path(str(PROJECTS / "humanoid/loads.py"))["moment_nm"]
        self.assertEqual(moment(21, 0), 0)
        self.assertAlmostEqual(moment(10, .60), 58.8399)
        self.assertGreater(moment(10, .60), moment(21, .15))

    def test_projects(self):
        index = (ROOT / "README.md").read_text()
        for name, prefix in (("optical-swarm", "SW"), ("humanoid", "HUM")):
            page = (PROJECTS / name / "README.md").read_text()
            ids = re.findall(r"^## (\S+-\d+[a-z]) ", page, re.M)
            self.assertEqual(len(ids), len(set(ids)))
            self.assertIn(prefix + "-1a", ids)
            self.assertEqual(page.count("**Check**"), len(ids))
            for folder in ("projects", "results"):
                self.assertIn(f"({folder}/{name}/)", index)
                self.assertTrue((ROOT / folder / name / "README.md").exists())


if __name__ == "__main__":
    unittest.main()
