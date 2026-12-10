#!/usr/bin/env python3
from argparse import ArgumentParser
from fractions import Fraction
from time import monotonic

from verify import (
    add, aggregate_rows, chain, derivative, extrema_interlace, extremes, insertion,
    interlaces, scale, sturm_counts, variations,
)


def evaluate(polynomial, x):
    numerator, denominator = x.numerator, x.denominator
    value = 0
    power = 1
    for coefficient in reversed(polynomial):
        value = value * numerator + coefficient * power
        power *= denominator
    return value


def variation_at(sequence, x):
    return variations([evaluate(poly, x) for poly in sequence])


def witness_gap(early, late):
    seq_early = list(chain(early, derivative(early)))
    seq_late = list(chain(late, derivative(late)))

    def counts(x):
        left = len(early) - 1 - variation_at(seq_early, x)
        right = len(late) - 1 - variation_at(seq_late, x)
        return left, right

    points = [-Fraction(2) ** exponent for exponent in range(80, -81, -1)]
    counts_at_points = [(point, counts(point)) for point in points]
    stack = list(zip(counts_at_points, counts_at_points[1:]))
    while stack:
        (left, a), (right, b) = stack.pop()
        if a[1] - a[0] > 1:
            return left, a
        if b[1] - b[0] > 1:
            return right, b
        if max(a[1], b[1]) - min(a[0], b[0]) <= 1:
            continue
        middle = (left + right) / 2
        counts_middle = counts(middle)
        stack.extend([((left, a), (middle, counts_middle)), ((middle, counts_middle), (right, b))])
    raise AssertionError("No rational root count separation of two")


def main():
    cli = ArgumentParser()
    cli.add_argument("--maximum", type=int, default=54)
    cli.add_argument("--seconds", type=int, default=100)
    args = cli.parse_args()

    start = monotonic()
    rows = dict(aggregate_rows(args.maximum))
    first_incompatible = None
    for k in range(5, args.maximum + 1):
        assert interlaces(insertion(3 * k - 7, rows[k - 1][4]), rows[k - 2][0]), (k, "aggregate")
        if k > 4 and first_incompatible is None:
            early, late = extremes(k, 4)
            if not extrema_interlace(early, late):
                first_incompatible = k
                x, counts = witness_gap(early, late)
                print(f"four-deletion incompatible k={k}, cut {x}, root counts {counts}", flush=True)
        print(f"k={k}: Ma–Wang sufficient comparison certified ({monotonic()-start:.2f}s)", flush=True)
        if monotonic() - start > args.seconds:
            break


if __name__ == "__main__":
    main()
