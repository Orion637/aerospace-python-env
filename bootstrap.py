"""Create a network-free local environment, then run its checks."""
import os
from pathlib import Path
import subprocess
import sys
import venv

ROOT = Path(__file__).resolve().parent

def main():
    if sys.version_info < (3, 11):
        raise SystemExit("Use Python 3.11 or newer.")
    env = ROOT / ".venv"
    python = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file():
        venv.EnvBuilder(with_pip=False).create(env)
    subprocess.run([str(python), "-c", "import sys; raise SystemExit(sys.version_info < (3, 11))"],
                   cwd=ROOT, check=True)
    subprocess.run([str(python), "-m", "unittest", "discover", "-s", "tests", "-v"],
                   cwd=ROOT, check=True)

if __name__ == "__main__":
    main()
