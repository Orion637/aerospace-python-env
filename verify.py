"""Verify the bootstrapped environment and its deterministic CSV output."""
from pathlib import Path
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
EXPECTED = [
    "t,value",
    "0.000000,1.000000000",
    "0.250000,0.778800783",
    "0.500000,0.606530660",
    "0.750000,0.472366553",
    "1.000000,0.367879441",
]


def main():
    for _ in range(2):
        subprocess.run([sys.executable, "bootstrap.py"], cwd=ROOT, check=True)
    python = ROOT / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    output = subprocess.check_output(
        [str(python), "sample.py", "--steps", "4"], cwd=ROOT, text=True, encoding="utf-8"
    )
    if output.splitlines() != EXPECTED:
        raise SystemExit("Unexpected CSV output from the bootstrapped environment")
    print(output, end="")


if __name__ == "__main__":
    main()
