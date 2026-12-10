"""Construct square rows in blocks and replay the existing Graeffe certificate."""

import argparse
from pathlib import Path
import sys

from flint import arb, arb_poly, ctx, fmpz

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "priority-frontier/eulerian"))
from check_graeffe_rows import separated_log_radii


def eulerian_rows(last):
    weights = [fmpz(1)]
    for n in range(1, last+1):
        yield weights
        weights = [
            (k+1)*(weights[k] if k < n else 0) + (n+1-k)*(weights[k-1] if k else 0)
            for k in range(n+1)
        ]


def square_block(first, last, row_weights):
    ctx.prec = 2*last+100
    outputs = [arb_poly() for _ in row_weights]
    for degree, row in enumerate(eulerian_rows(last), 1):
        basis = arb_poly([arb(value) for value in row])
        for i in range(max(0, degree-first), len(outputs)):
            outputs[i] += arb(row_weights[i][degree-1]) * basis
    return outputs


def check(first, last, block_size):
    next_weights = eulerian_rows(last)
    for _ in range(1, first):
        next(next_weights)
    previous = None
    for start in range(first, last+1, block_size):
        stop = min(last, start+block_size-1)
        row_weights = [next(next_weights) for _ in range(start, stop+1)]
        square_rows = square_block(start, stop, row_weights)
        del row_weights
        for n, row in enumerate(square_rows, start):
            radii = separated_log_radii(row, n)
            if previous is not None:
                for i, old in enumerate(previous):
                    if not radii[i] < old < radii[i+1]:
                        raise ArithmeticError(f"root {i+1} fails to separate at rank {n}")
            previous = radii
            if n % 50 == 0 or n == last:
                print(f"Verified through degree {n}.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, required=True)
    parser.add_argument("--through", type=int, required=True)
    parser.add_argument("--block", type=int, default=48)
    args = parser.parse_args()
    if not 1 <= args.first <= args.through or args.block < 1:
        parser.error("require a positive block size and 1 <= first <= through")
    check(args.first, args.through, args.block)


if __name__ == "__main__":
    main()
