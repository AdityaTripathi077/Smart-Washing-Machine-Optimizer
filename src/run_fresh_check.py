"""Step 7 fresh-clone check. Run it on a FRESH clone, after: pip install -r requirements-runtime.txt

    python src/run_fresh_check.py

It records the commit, Python, operating system, `pip check` and the result of
`python src/run_step6_checks.py`, saves everything in data/reports/step7_fresh_check.txt and
fills the table between the FRESH-CHECK markers in docs/STEP-7.md with those real values.
Nothing is typed by hand, so the table can only show what really happened on this computer.
"""
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "data" / "reports" / "step7_fresh_check.txt"
DOC = ROOT / "docs" / "STEP-7.md"
START, END = "<!-- FRESH-CHECK-START -->", "<!-- FRESH-CHECK-END -->"


def run(args):
    out = subprocess.run(args, capture_output=True, text=True, cwd=ROOT)
    return out.returncode, (out.stdout + out.stderr).strip()


def main():
    _, commit = run(["git", "rev-parse", "--short", "HEAD"])
    _, branch = run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    _, dirty = run(["git", "status", "--porcelain", "--untracked-files=no"])
    python = f"Python {platform.python_version()}, {platform.platform()}"
    pip_code, pip_text = run([sys.executable, "-m", "pip", "check"])
    checks_code, checks_text = run([sys.executable, "src/run_step6_checks.py"])
    lines = [l for l in checks_text.splitlines() if l.startswith(("PASS", "FAIL"))]
    passed = sum(l.startswith("PASS") for l in lines)

    EVIDENCE.parent.mkdir(parents=True, exist_ok=True)
    EVIDENCE.write_text(
        f"Commit: {commit} (branch {branch})\nPython and OS: {python}\n"
        f"Uncommitted changes to tracked files: {'yes' if dirty else 'no'}\n\n"
        f"$ python -m pip check\n{pip_text}\n(exit code {pip_code})\n\n"
        f"$ python src/run_step6_checks.py\n{checks_text}\n(exit code {checks_code})\n", encoding="utf-8")

    table = (f"{START}\n| Item | Result |\n|---|---|\n"
             f"| Commit tested | `{commit}` (branch `{branch}`) |\n"
             f"| Python and OS | {python} |\n"
             f"| `pip check` | {pip_text.splitlines()[0] if pip_text else 'no output'} (exit code {pip_code}) |\n"
             f"| `run_step6_checks.py` | {passed} of {len(lines)} checks PASS (exit code {checks_code}) |\n"
             f"| Evidence file | `data/reports/step7_fresh_check.txt` |\n{END}")
    text = DOC.read_text(encoding="utf-8")
    if START in text and END in text:
        before, rest = text.split(START, 1)
        _, after = rest.split(END, 1)
        DOC.write_text(before + table + after, encoding="utf-8")
        print("Filled the table in docs/STEP-7.md")
    print(table)
    print("\nSaved: data/reports/step7_fresh_check.txt")
    sys.exit(0 if pip_code == 0 and checks_code == 0 else 1)


if __name__ == "__main__":
    main()
