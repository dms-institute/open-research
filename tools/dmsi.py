#!/usr/bin/env python3
"""DMSI Open Research tool. Python 3.9+, standard library only.

  tools/dmsi.py list                  open and solved Lean goals
  tools/dmsi.py next                  pick a random open Lean goal
  tools/dmsi.py new ID HANDLE         create results/lean/ID/HANDLE/Proof.lean
  tools/dmsi.py check [PATH ...]      check proofs (default: all)
  tools/dmsi.py pr BASE [AUTHOR]      check only what a pull request changes since BASE
  tools/dmsi.py credits               solved goals and points as Markdown

`check` compiles a proof against goals/lean/Goals.lean, replays it through Lean's
kernel, and confirms the statement and axioms. Set DMSI_ROOT to check another
checkout with this copy of the tool and goals. DMSI_SANDBOX=required refuses to run
without the sandbox; DMSI_SANDBOX=off skips it.
"""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent          # trusted goals and checker
ROOT = Path(os.environ.get("DMSI_ROOT", TOOL)).resolve()  # where submissions live
GOALS = TOOL / "goals/lean/Goals.lean"
META = json.loads((TOOL / "goals/lean/goals.json").read_text())
RESULTS = ROOT / "results/lean"
HANDLE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")
MAX_BYTES = 200_000

# A readable first filter. The kernel replay and Verify.lean are the real checks.
BANNED = re.compile(
    r"\b(sorry|admit|axiom|unsafe|partial|opaque|native_decide|implemented_by|extern|csimp|"
    r"run_cmd|run_tac|run_meta|initialize|builtin_initialize|elab|elab_rules|macro|macro_rules|"
    r"syntax|notation|IO|include_str|debug|skipKernelTC)\b|#")


def strip_comments(src):
    """Replace each comment with a space. Return None for string literals or quoted
    names, which could be used to hide text from the filter."""
    out, depth, i = [], 0, 0
    while i < len(src):
        two = src[i:i + 2]
        if two == "/-":
            depth, i = depth + 1, i + 2
        elif depth and two == "-/":
            depth, i = depth - 1, i + 2
            out.append(" ")
        elif depth:
            i += 1
        elif two == "--":
            i = src.find("\n", i)
            if i < 0:
                break
        elif src[i] in '"«':
            return None
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def run(cmd, work, writable, timeout):
    """Run in a sandbox with no network when bubblewrap works here."""
    env = {"PATH": os.environ["PATH"], "HOME": os.environ.get("HOME", "/"), "LEAN_PATH": str(work)}
    if "ELAN_HOME" in os.environ:
        env["ELAN_HOME"] = os.environ["ELAN_HOME"]
    if SANDBOX:
        bind = "--bind" if writable else "--ro-bind"
        cmd = ["bwrap", "--ro-bind", "/", "/", "--dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp",
               bind, str(work), str(work), "--unshare-all", "--die-with-parent", "--new-session",
               "--chdir", str(work)] + cmd
    try:
        p = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True, errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return 1, f"stopped after {timeout} s"
    return p.returncode, (p.stdout + p.stderr).strip()


def sandbox_works():
    if os.environ.get("DMSI_SANDBOX") == "off" or not shutil.which("bwrap"):
        return False
    return subprocess.run(["bwrap", "--ro-bind", "/", "/", "--unshare-all", "true"], capture_output=True).returncode == 0


def lean_bin(name):
    """Resolve the real toolchain binary once, so nothing is downloaded inside the sandbox."""
    p = subprocess.run(["lean", "--print-prefix"], cwd=TOOL, capture_output=True, text=True)
    if p.returncode:
        sys.exit("Lean is not installed. See https://lean-lang.org/install/")
    return str(Path(p.stdout.strip()) / "bin" / name)


def check(path):
    """Return None if the proof is accepted, otherwise the reason."""
    path = Path(path).absolute()
    try:
        rel = path.relative_to(RESULTS)
    except ValueError:
        return "must be under results/lean/"
    if len(rel.parts) != 3 or rel.parts[2] != "Proof.lean":
        return "path must be results/lean/<ID>/<handle>/Proof.lean"
    goal, handle, _ = rel.parts
    if goal not in META:
        return f"unknown goal {goal}"
    if not HANDLE.fullmatch(handle):
        return "bad handle"
    if path.is_symlink() or path.resolve() != RESULTS.resolve() / rel or not path.is_file():
        return "not a regular file"
    if path.stat().st_size > MAX_BYTES:
        return f"larger than {MAX_BYTES} bytes"
    try:
        src = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return "not UTF-8"
    code = strip_comments(src)
    if code is None:
        return "string literals and «quoted» names are not allowed"
    if not re.match(r"\s*import Goals[ \t\r]*\n", code) or len(re.findall(r"\bimport\b", code)) != 1:
        return "the only import allowed is `import Goals`, on its own line at the start"
    m = BANNED.search(code)
    if m:
        return f"`{m.group(0)}` is not allowed"

    lean, checker = lean_bin("lean"), lean_bin("leanchecker")
    with tempfile.TemporaryDirectory(prefix="dmsi-", dir=os.environ.get("DMSI_TMP")) as d:
        trusted, build = Path(d, "trusted"), Path(d, "build")
        trusted.mkdir()
        build.mkdir()
        shutil.copy(GOALS, trusted / "Goals.lean")
        shutil.copy(TOOL / "tools/Verify.lean", trusted / "Verify.lean")
        rc, out = run([lean, "-o", "Goals.olean", "Goals.lean"], trusted, True, 120)
        if rc:
            return "Goals.lean does not compile: " + out[-500:]
        shutil.copy(trusted / "Goals.olean", build)
        (build / "Proof.lean").write_text(src, encoding="utf-8")
        rc, out = run([lean, "-M", "4096", "-o", "Proof.olean", "Proof.lean"], build, True, 300)
        if rc:
            return "does not compile:\n" + out[-2000:]
        # Keep only the compiled proof. Everything else is the trusted copy.
        olean = build / "Proof.olean"
        if olean.is_symlink() or not olean.is_file():
            return "no compiled output"
        shutil.copy(olean, trusted / "Proof.olean")
        rc, out = run([checker, "Proof"], trusted, False, 300)
        if rc:
            return "kernel replay failed: " + out[-1000:]
        rc, out = run([lean, "--run", "Verify.lean", goal], trusted, False, 120)
        if rc:
            return out[-1000:] or "final check failed"
    return None


def pull_request(base, author):
    """Return (proofs to check, problems, notes) for the changes since `base`."""
    p = subprocess.run(["git", "diff", "--name-status", "--no-renames", "-z", f"{base}...HEAD"],
                       cwd=ROOT, capture_output=True, text=True)
    if p.returncode:
        sys.exit(p.stderr.strip())
    fields = p.stdout.split("\0")[:-1]
    proofs, problems, notes = [], [], []
    for status, name in zip(fields[::2], fields[1::2]):
        parts = name.split("/")
        if parts[0] != "results":
            notes.append(f"{name}: outside results/, a maintainer must read this change")
        elif status != "A":
            problems.append(f"{name}: existing results cannot be edited or deleted")
        elif parts[1] == "lean":
            proofs.append(ROOT / name)
            if author and len(parts) > 3 and parts[3].lower() != author.lower():
                problems.append(f"{name}: the folder must be your GitHub handle, {author}")
        else:
            notes.append(f"{name}: not a Lean proof, needs a rerun and review")
    return proofs, problems, notes


def report(paths):
    bad = 0
    for p in paths:
        why = check(p)
        bad += bool(why)
        print(f"{'REJECTED' if why else 'ACCEPTED'} {p}" + (f": {why}" if why else ""))
    print(f"{len(paths) - bad} accepted, {bad} rejected")
    return bad


def submissions():
    return sorted(RESULTS.glob("*/*/Proof.lean"))


def solved():
    """goal -> handles. Merged proofs only: a maintainer runs the check before merging."""
    s = {}
    for p in submissions():
        s.setdefault(p.parent.parent.name, []).append(p.parent.name)
    return s


def main(a):
    global SANDBOX
    cmd = a[0] if a else ""
    if cmd == "list":
        s = solved()
        for k, v in META.items():
            print(f"{k:4} {'solved' if k in s else 'open  '} {v['points']:>3} pts  {v['title']}")
    elif cmd == "next":
        s = solved()
        left = [k for k in META if k not in s]
        if not left:
            print("Every Lean goal is solved. Use the FEL track in agent.txt.")
            return 0
        k = random.choice(left)
        print(f"{k}: {META[k]['title']} ({META[k]['points']} pts)\nStatement: `def {k}` in goals/lean/Goals.lean"
              f"\nStart with: python3 tools/dmsi.py new {k} <github-handle>")
    elif cmd == "new" and len(a) == 3 and a[1] in META and HANDLE.fullmatch(a[2]):
        p = RESULTS / a[1] / a[2] / "Proof.lean"
        if p.exists():
            sys.exit(f"{p} already exists")
        p.parent.mkdir(parents=True)
        p.write_text(f"import Goals\n\nopen DMSI\n\ntheorem solution : DMSI.{a[1]} := by\n  unfold DMSI.{a[1]}\n  sorry\n")
        print(p.relative_to(ROOT))
    elif cmd == "check" or cmd == "pr" and len(a) in (2, 3):
        SANDBOX = sandbox_works()
        if not SANDBOX:
            if os.environ.get("DMSI_SANDBOX") == "required":
                sys.exit("the sandbox does not work here")
            print("note: no sandbox here. Only check proofs you trust, or use a disposable machine.")
        if cmd == "check":
            return 1 if report([Path(x) for x in a[1:]] or submissions()) else 0
        proofs, problems, notes = pull_request(a[1], a[2] if len(a) == 3 else "")
        for n in notes:
            print("NOTE", n)
        for x in problems:
            print("PROBLEM", x)
        return 1 if report(proofs) or problems else 0
    elif cmd == "credits":
        s, pts = solved(), {}
        print("| Goal | Title | Proved by |\n| --- | --- | --- |")
        for k, v in META.items():
            if k in s:
                print(f"| {k} | {v['title']} | {', '.join(s[k])} |")
                for h in s[k]:
                    pts[h] = pts.get(h, 0) + v["points"]
        print("\n| Contributor | Points |\n| --- | ---: |")
        for h, n in sorted(pts.items(), key=lambda x: (-x[1], x[0].lower())):
            print(f"| {h} | {n} |")
    else:
        print(__doc__)
        return 2
    return 0


SANDBOX = False
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
