#!/usr/bin/env python3
"""Run every numerical verifier in this repository with assertions enabled."""

from pathlib import Path
import os
import subprocess
import sys

import numpy as np


def main():
    if not __debug__:
        raise SystemExit("Run without Python's -O flag; these checks use assertions.")
    directory = Path(__file__).resolve().parent
    env = os.environ.copy()
    # The child processes must not disable the numerical assertions.
    env["PYTHONOPTIMIZE"] = "0"
    scripts = ("verify_phase_bank.py", "verify_universal_dimension.py")
    print(f"Python {sys.version.split()[0]}; NumPy {np.__version__}", flush=True)
    for name in scripts:
        print(f"\n=== {name} ===", flush=True)
        subprocess.run(
            [sys.executable, "-u", str(directory / name)],
            cwd=directory,
            env=env,
            check=True,
        )
    print("\nPASS: all numerical verification scripts completed.", flush=True)


if __name__ == "__main__":
    main()
