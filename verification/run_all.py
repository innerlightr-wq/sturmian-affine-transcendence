# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Elias De Jesús
"""Run each finite check independently and compare stdout to its reference."""
import difflib
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CASES = ("affine", "flp", "additions", "ternary", "lu_zheng", "residue")
# Most cases follow the verify_<name>.py convention; the residue check keeps the
# script name it was deposited under.
SCRIPTS = {"residue": "check_residue.py"}


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled, without -O or PYTHONOPTIMIZE.")
    errors = []
    for name in CASES:
        script = SCRIPTS.get(name, f"verify_{name}.py")
        reference = ROOT / f"{name}.txt"
        result = subprocess.run(
            [sys.executable, "-B", script], cwd=ROOT,
            stdout=subprocess.PIPE, text=True, encoding="utf-8", check=False,
        )
        expected = reference.read_text(encoding="utf-8")
        if result.returncode or expected != result.stdout:
            errors.append(script)
            print(f"FAIL {script} (exit {result.returncode})", file=sys.stderr)
            sys.stderr.writelines(difflib.unified_diff(
                expected.splitlines(keepends=True), result.stdout.splitlines(keepends=True),
                fromfile=reference.name, tofile=script + " output",
            ))
        else:
            print(f"PASS {script}")
    if errors:
        raise SystemExit(f"Failed checks: {', '.join(errors)}")
    print("All finite checks matched their reference outputs.")


if __name__ == "__main__":
    main()
