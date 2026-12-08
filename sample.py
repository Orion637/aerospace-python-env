"""Print a dimensionless decay experiment as CSV."""
import argparse
import csv
import math
import sys

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=10)
    n = parser.parse_args().steps
    if n < 1:
        parser.error("--steps must be positive")
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("t", "value"))
    for i in range(n + 1):
        t = i / n
        out.writerow((f"{t:.6f}", f"{math.exp(-t):.9f}"))

if __name__ == "__main__":
    main()
