"""Run the dependency-free local release gate."""

from __future__ import annotations

import compileall
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(*args: str) -> None:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "src")
    subprocess.run([sys.executable, *args], cwd=ROOT, check=True, env=env)


if not compileall.compile_dir(str(ROOT / "src"), quiet=1):
    raise SystemExit("compileall failed")
run("-m", "unittest", "discover", "-s", "tests", "-v")
run(
    "-m",
    "pip",
    "wheel",
    ".",
    "--no-deps",
    "--no-build-isolation",
    "--wheel-dir",
    ".tmp/wheel",
)
print("CLIPSHAPE_CHECK=PASS")
