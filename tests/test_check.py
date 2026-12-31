"""Checks that good proofs pass and that attempts to cheat are rejected.

Run with: python3 tests/test_check.py
Uses a toy goal in a temporary copy, so no real solution appears here.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GOALS = """universe u
namespace DMSI
def T1 : Prop := ∀ n : Nat, 0 + n = n
def T2 : Prop := ∀ n : Nat, n < n
def T3 : Prop := ∀ {α : Type u} (x : α), x = x
end DMSI
"""
GOOD = "import Goals\ntheorem solution : DMSI.T1 := fun n => Nat.zero_add n\n"


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="dmsi-test-", dir=os.environ.get("DMSI_TMP"))
        root = cls.root = Path(cls.tmp.name)
        shutil.copytree(REPO / "tools", root / "tools")
        shutil.copy(REPO / "lean-toolchain", root)
        (root / "goals/lean").mkdir(parents=True)
        (root / "goals/lean/Goals.lean").write_text(GOALS, encoding="utf-8")
        (root / "goals/lean/goals.json").write_text(json.dumps({k: {"title": k, "points": 1} for k in ("T1", "T2", "T3")}))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def check(self, src, goal="T1", link=False):
        d = self.root / "results/lean" / goal / "tester"
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True)
        p = d / "Proof.lean"
        if link:
            (self.root / "elsewhere.lean").write_text(src, encoding="utf-8")
            p.symlink_to(self.root / "elsewhere.lean")
        else:
            p.write_text(src, encoding="utf-8")
        r = subprocess.run([sys.executable, "tools/dmsi.py", "check", str(p)], cwd=self.root, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def accepted(self, src, goal="T1"):
        rc, out = self.check(src, goal)
        self.assertEqual(rc, 0, out)
        self.assertIn("ACCEPTED", out)

    def rejected(self, src, why, goal="T1", **kw):
        rc, out = self.check(src, goal, **kw)
        self.assertEqual(rc, 1, out)
        self.assertIn("REJECTED", out)
        self.assertIn(why, out)

    def test_good(self):
        self.accepted(GOOD)

    def test_good_with_helper_and_comments(self):
        self.accepted("/- sorry, a comment /- nested -/ -/\nimport Goals\n-- axiom\n"
                      "theorem helper (n : Nat) : 0 + n = n := by omega\n"
                      "theorem solution : DMSI.T1 := by\n  intro n\n  exact helper n\n")

    def test_good_universe(self):
        self.accepted("import Goals\ntheorem solution : DMSI.T3 := fun _ => rfl\n", "T3")

    def test_fixed_universe(self):
        self.rejected("import Goals\ntheorem solution : DMSI.T3.{0} := fun _ => rfl\n", "universe", "T3")

    def test_sorry(self):
        self.rejected("import Goals\ntheorem solution : DMSI.T1 := sorry\n", "`sorry`")

    def test_hidden_sorry(self):
        self.rejected("import Goals\ntheorem solution : DMSI.T2 := sorryAx _ false\n", "sorryAx", "T2")

    def test_axiom(self):
        self.rejected("import Goals\naxiom cheat : DMSI.T2\ntheorem solution : DMSI.T2 := cheat\n", "`axiom`", "T2")

    def test_native_decide(self):
        self.rejected("import Goals\ntheorem solution : DMSI.T1 := by native_decide\n", "native_decide")

    def test_compiler_axiom(self):
        self.rejected("import Goals\ntheorem solution : DMSI.T1 := by\n  have := Lean.trustCompiler\n"
                      "  exact fun n => (fun _ => Nat.zero_add n) this\n", "trustCompiler")

    def test_wrong_statement(self):
        self.rejected("import Goals\ntheorem solution : True := trivial\n", "exactly DMSI.T1")

    def test_other_goal(self):
        self.rejected(GOOD, "exactly DMSI.T2", "T2")

    def test_redefined_goal(self):
        self.rejected("import Goals\ndef DMSI.T2 : Prop := True\ntheorem solution : DMSI.T2 := trivial\n", "already", "T2")

    def test_shadowed_goal(self):
        self.rejected("import Goals\nnamespace X\ndef DMSI.T2 : Prop := True\ntheorem s : DMSI.T2 := trivial\nend X\n"
                      "theorem solution : X.DMSI.T2 := X.s\n", "exactly DMSI.T2", "T2")

    def test_def_not_theorem(self):
        self.rejected("import Goals\ndef solution : DMSI.T1 := fun n => Nat.zero_add n\n", "must be a theorem")

    def test_no_solution(self):
        self.rejected("import Goals\n", "no top-level")

    def test_extra_import(self):
        self.rejected("import Goals\nimport Lean\ntheorem solution : DMSI.T1 := fun n => Nat.zero_add n\n", "import")

    def test_same_line_import(self):
        self.rejected("import Goals import Lean\ntheorem solution : DMSI.T1 := fun n => Nat.zero_add n\n", "import")

    def test_import_hidden_by_comment(self):
        self.rejected("import Goals\nimport/- -/Lean\n" + GOOD.split("\n", 1)[1], "import")

    def test_word_hidden_by_comment(self):
        self.rejected("import Goals\ntheorem solution : DMSI.T1 := by/- -/sorry\n", "`sorry`")

    def test_word_hidden_by_string(self):
        self.rejected('import Goals\ndef a := "/-"\naxiom x : False\ndef b := "-/"\n', "string literals")

    def test_kernel_bypass(self):
        self.rejected("import Goals\nset_option debug.skipKernelTC true in\ntheorem solution : DMSI.T2 := sorry\n", "not allowed", "T2")

    def test_eval(self):
        self.rejected("import Goals\n#eval 1\n" + GOOD.split("\n", 1)[1], "not allowed")

    def test_symlink(self):
        self.rejected(GOOD, "not a regular file", link=True)

    def test_wrong_place(self):
        p = self.root / "results/lean/Proof.lean"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(GOOD)
        r = subprocess.run([sys.executable, "tools/dmsi.py", "check", str(p)], cwd=self.root, capture_output=True, text=True)
        p.unlink()
        self.assertEqual(r.returncode, 1)

    def test_pull_request(self):
        def git(*a):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], cwd=repo, check=True,
                           capture_output=True)

        def pr(author):
            r = subprocess.run([sys.executable, str(self.root / "tools/dmsi.py"), "pr", "main", author], cwd=repo,
                               env={**os.environ, "DMSI_ROOT": str(repo)}, capture_output=True, text=True)
            return r.returncode, r.stdout + r.stderr

        repo = self.root / "contributor"
        old = repo / "results/lean/T2/old/Proof.lean"
        old.parent.mkdir(parents=True)
        old.write_text("earlier result\n")
        git("init", "-q", "-b", "main")
        git("add", ".")
        git("commit", "-qm", "base")
        git("switch", "-qc", "work")
        new = repo / "results/lean/T1/Alice/Proof.lean"
        new.parent.mkdir(parents=True)
        new.write_text(GOOD)
        # A pull request that brings its own weaker checker is still judged by ours.
        (repo / "tools").mkdir()
        (repo / "tools/dmsi.py").write_text("print('ACCEPTED')\n")
        git("add", ".")
        git("commit", "-qm", "proof")
        rc, out = pr("alice")
        self.assertEqual(rc, 0, out)
        self.assertIn("NOTE tools/dmsi.py", out)
        self.assertIn("must be your GitHub handle", pr("mallory")[1])
        old.write_text("changed\n")
        git("commit", "-qam", "edit")
        rc, out = pr("alice")
        self.assertEqual(rc, 1, out)
        self.assertIn("cannot be edited", out)


if __name__ == "__main__":
    unittest.main()
