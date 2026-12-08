import csv
import io
import math
from pathlib import Path
import subprocess
import sys
import unittest

SAMPLE = Path(__file__).resolve().parents[1] / "sample.py"

def run(*args):
    return subprocess.run([sys.executable, str(SAMPLE), *args],
                          text=True, capture_output=True)

class TestSample(unittest.TestCase):
    def test_csv(self):
        result = run("--steps", "4")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = list(csv.DictReader(io.StringIO(result.stdout)))
        self.assertEqual(list(rows[0]), ["t", "value"])
        self.assertEqual(len(rows), 5)
        self.assertEqual([float(r["t"]) for r in rows], [0, .25, .5, .75, 1])
        for row in rows:
            self.assertAlmostEqual(float(row["value"]), math.exp(-float(row["t"])))

    def test_invalid_steps(self):
        result = run("--steps", "0")
        self.assertEqual(result.returncode, 2)
        self.assertIn("must be positive", result.stderr)

    def test_single_step(self):
        result = run("--steps", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "t,value", "0.000000,1.000000000", "1.000000,0.367879441",
        ])

    def test_non_integer_argument(self):
        result = run("--steps", "x")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
