"""Certify the next four positive Jacobi nodes using normalized triangles."""

from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
import sys

period = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(period / "jacobi-first-cut-mean/schubert"))

import check_refined_triangles as refined
from compute_guard import require_worker


NODES = range(9, 13)
MAX_ROOT = 39
BESSEL_DEGREE = 224


def main():
    require_worker()
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("node", nargs="?", type=int, choices=NODES)
    parser.add_argument("mask", nargs="?", type=int, choices=range(4))
    parser.add_argument("--low-from-log", type=Path)
    arguments = parser.parse_args()
    if arguments.low_from_log:
        refined.check_integer_ranges(arguments.low_from_log)
        return
    if arguments.node is None or arguments.mask is None:
        parser.error("supply both the node and the mask, or --low-from-log")

    refined.previous.MAX_ROOT = MAX_ROOT
    refined.previous.fourier.ORDER = BESSEL_DEGREE
    refined.CAPS = tuple(Fraction(k, 200) for k in range(20, 9, -1))
    refined.ctx.prec = 512
    refined.certify(arguments.node, arguments.mask)


if __name__ == "__main__":
    main()
