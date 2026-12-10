"""Exhaustive small checks of the endpoint counts and a rational Bessel bracket."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial
import json


def catalan(k):
    return comb(2 * k, k) // (k + 1)


def path_counts(n):
    counts = defaultdict(Counter)
    for steps in product((-1, 0, 1), repeat=n):
        height = 0
        first = None
        positive = 0
        for t, step in enumerate(steps):
            height += step
            if height < 0:
                break
            if height > 0:
                positive |= 1 << t
                if first is None:
                    first = t + 1
        else:
            if height == 1:
                counts[first][positive, steps.count(1)] += 1
    return counts


def check_counts(n):
    samples = 0
    paths = path_counts(n)
    for mask in range(1 << n):
        limit = (mask & -mask).bit_length() if mask else n
        for r in range(1, limit + 1):
            good = Counter()
            for (positive, pairs), count in paths[r].items():
                if positive & mask == mask:
                    good[pairs] += count
            assert good[1] == 1
            last = (n + 1) // 2
            forbidden = [catalan(k) * comb(n - 1, 2*k - 2) - good[k]
                         for k in range(1, last + 1)]
            assert all(d >= 0 for d in forbidden)
            if last >= 3:
                assert 2 * forbidden[2] <= (n - 3) * (n - 4) * forbidden[1]
            for k in range(3, last):
                assert ((k-1) * forbidden[k]
                        <= 2*comb(n+1-2*k, 2)*forbidden[k-1])
            samples += 1
    return samples


def series(c, terms):
    w = c*c/4
    return sum((-w)**j * Fraction(catalan(j+1), factorial(2*j)) for j in range(terms))


def main():
    low, high = map(Fraction, ("2.299910330", "2.299910331"))
    # These are respectively lower and upper alternating truncations.
    assert series(low, 24) > 0 and series(high, 25) < 0
    print(json.dumps({
        "ranks": [1, 10],
        "mask_and_first_up_checks": sum(check_counts(n) for n in range(1, 11)),
        "limiting_angle_lower": "2.299910330",
        "limiting_angle_upper": "2.299910331",
    }))


if __name__ == "__main__":
    main()
