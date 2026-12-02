"""Check terminal rank profiles by cardinality layers, using exact rationals."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

from check_terminal_deficits import bernstein_from_equispaced, bisect_curve

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def angular_excursions(d, x):
    """Return Re and Im/(ru) of every needed a^length F_(length,marks)."""
    def multiply(left, right):
        p, q = left
        v, w = right
        return (p * v - x * (1 - x) * q * w, p * w + q * v)

    zero, one = Fraction(0), Fraction(1)
    full = [(one, zero), (x, one)]
    for j in range(1, d):
        left = multiply((x, one), full[j])
        right = multiply((2 * x - 1, 2 * one), full[j - 1])
        full.append(tuple(((2 * j + 3) * v - j * w) / (j + 3)
                          for v, w in zip(left, right)))

    marked = [None]
    for length in range(1, d + 1):
        row = []
        for mask in range(1 << (length - 1)):
            re, im = full[length]
            pending = mask
            while pending:
                bit = pending & -pending
                i = bit.bit_length()
                first = marked[i][mask & (bit - 1)]
                p, q = multiply(first, full[length - i])
                re -= p
                im -= q
                pending -= bit
            row.append((re, im))
        marked.append(row)
    return marked


def nonnegative(curve, strict, depth, limit, stats):
    stats["depth"] = max(stats["depth"], depth)
    if curve[0] < 0 or curve[-1] < 0:
        return False
    if strict and (curve[0] <= 0 or curve[-1] <= 0):
        return False
    if min(curve) >= 0:
        stats["leaves"] += 1
        return True
    if depth == limit:
        return False
    return all(nonnegative(half, strict, depth + 1, limit, stats)
               for half in bisect_curve(curve))


def layers(d, ranks):
    prefix_masks = [(1 << i) - 1 for i in range(1, d + 1)]
    capacities = [(ranks & prefix).bit_count() for prefix in prefix_masks]
    family = {mask for mask in range(1 << d)
              if all((mask & prefix).bit_count() <= cap
                     for prefix, cap in zip(prefix_masks, capacities))}
    rank = ranks.bit_count()
    counts = [0] * (rank + 2)
    pivots = [[] for _ in counts]
    for mask in sorted(family):
        e = mask.bit_count()
        counts[e] += 1
        for index in range(d):
            bit = 1 << index
            if not mask & bit and (mask | bit) not in family:
                pivots[e].append((index + 1, mask & (bit - 1)))
    return rank, counts, pivots


def check(d, ranks, mesh, limit):
    rank, counts, pivots = layers(d, ranks)
    imag = [[] for _ in counts]
    budget = [[] for _ in counts]
    for x, marked in mesh:
        real_sums = []
        imag_sums = []
        for entries in pivots:
            re = sum((marked[i][mask][0] for i, mask in entries), Fraction(0))
            im = sum((marked[i][mask][1] for i, mask in entries), Fraction(0))
            real_sums.append(re)
            imag_sums.append(im)
        for e in range(rank + 2):
            # The unused last layer has zero counts and pivot sums.
            prev_count = counts[e - 1] if e else 0
            prev_re = real_sums[e - 1] if e else 0
            prev_im = imag_sums[e - 1] if e else 0
            imag[e].append(imag_sums[e])
            budget[e].append(4 * (counts[e] + prev_count) + 4 * prev_re
                             - (1 - x) * (imag_sums[e] + 2 * prev_im))

    stats = {"depth": 0, "leaves": 0}
    failures = []
    for name, curves in (("imaginary", imag[:-1]), ("budget", budget)):
        for e, values in enumerate(curves):
            strict = name == "budget" and e in (0, rank + 1)
            curve = bernstein_from_equispaced(values)
            if not nonnegative(curve, strict, 0, limit, stats):
                failures.append([name, e])
    return {"rank_word": ranks, "rank": rank, **stats, "failures": failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--d", type=int, required=True)
    parser.add_argument("--first", type=int, default=0)
    parser.add_argument("--last", type=int)
    parser.add_argument("--depth", type=int, default=6)
    args = parser.parse_args()
    require_worker()
    if not 1 <= args.d <= 11 or not 0 <= args.depth <= 12:
        parser.error("use d in 1..11 and depth in 0..12")
    stop = (1 << args.d) if args.last is None else args.last + 1
    if not 0 <= args.first < stop <= 1 << args.d:
        parser.error("rank word interval outside the chosen terminal length")
    mesh = []
    for i in range(args.d + 1):
        x = Fraction(i, args.d)
        mesh.append((x, angular_excursions(args.d, x)))
    records = [check(args.d, word, mesh, args.depth) for word in range(args.first, stop)]
    data = {"terminal_length": args.d, "first": args.first, "last": stop - 1,
            "profiles": len(records), "max_depth": max(r["depth"] for r in records),
            "failed_profiles": sum(bool(r["failures"]) for r in records),
            "records": records}
    print(json.dumps(data, separators=(",", ":"), sort_keys=True))
    return int(data["failed_profiles"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
