"""Check finiteness of the singular locus of the trace-zero decic signal."""

from itertools import product
from fractions import Fraction
from math import gcd, isqrt
import argparse
import json


def multiplicities(total, count, minimum=1):
    if count == 1:
        if total >= minimum:
            yield (total,)
        return
    for first in range(minimum, total // count + 1):
        for tail in multiplicities(total - first, count - 1, first):
            yield (first,) + tail


def scalar(numerator, denominator, prime):
    if prime is None:
        return Fraction(numerator, denominator)
    return (numerator * pow(denominator, -1, prime)) % prime


def reduce(value, prime):
    return value if prime is None else value % prime


def pivot_product(rows, prime):
    """Return rank and a nonzero square minor up to sign."""
    pivots = {}
    minor = 1
    for row in rows:
        row = [reduce(entry, prime) for entry in row]
        for i, entry in enumerate(row):
            if not entry:
                continue
            if i not in pivots:
                inverse = scalar(1, entry, prime)
                pivots[i] = [reduce(inverse * value, prime) for value in row]
                minor = reduce(minor * entry, prime)
                break
            row = [reduce(a - entry * b, prime) for a, b in zip(row, pivots[i], strict=True)]
        if len(pivots) == len(row):
            break
    return len(pivots), minor


def chart(counts, coordinates, prime):
    count = len(counts)
    if count < 5:
        dependent = -sum(n * x for n, x in zip(counts[:-1], coordinates, strict=True))
        return [*coordinates, scalar(dependent, counts[-1], prime)]
    # For five distinct values impose both the weighted and unweighted traces.
    free = counts[1:-1]
    trace = -sum(coordinates)
    weighted = -sum(n * x for n, x in zip(free, coordinates, strict=True))
    right = scalar(weighted - counts[0] * trace, counts[-1] - counts[0], prime)
    return [reduce(trace - right, prime), *coordinates, right]


def equations(counts, coordinates, prime):
    roots = chart(counts, coordinates, prime)
    p2 = sum(n * x**2 for n, x in zip(counts, roots, strict=True))
    p3 = sum(n * x**3 for n, x in zip(counts, roots, strict=True))
    square_sum = scalar(7, 12, prime) * p2
    cube_sum = scalar(29, 49, prime) * p3
    if len(roots) == 3:
        pair_sum = -sum(roots)
        pair_product = (pair_sum**2 + sum(x**2 for x in roots) - square_sum)
        pair_product *= scalar(1, 2, prime)
        cubic = (sum(x**3 for x in roots) + pair_sum**3
                 - 3 * pair_product * pair_sum - cube_sum)
        p4 = sum(n * x**4 for n, x in zip(counts, roots, strict=True))
        fourth_sum = scalar(7, 12, prime) * p4 + scalar(5, 2304, prime) * p2**2
        quartic = (sum(x**4 for x in roots) + pair_sum**4 - 4 * pair_product * pair_sum**2
                   + 2 * pair_product**2 - fourth_sum)
        return reduce(cubic, prime), reduce(quartic, prime)
    if len(roots) == 4:
        roots.append(-sum(roots))
    return (reduce(sum(x**2 for x in roots) - square_sum, prime),
            reduce(sum(x**3 for x in roots) - cube_sum, prime))


def product_rows(counts, prime):
    for point in product(range(5), repeat=3):
        quadratic, cubic = equations(counts, point, prime)
        yield [*(quadratic * point[i] * point[j] for i in range(3) for j in range(i, 3)),
               *(cubic * x for x in point)]


def remove_small_primes(value):
    if value:
        for p in (2, 3, 5, 7, 11):
            while value % p == 0:
                value //= p
    return value


def bad_prime_divisor(counts):
    if len(counts) == 3:
        numerator_gcd = 0
        for point in product(range(5), repeat=2):
            for value in equations(counts, point, None):
                numerator_gcd = gcd(numerator_gcd, value.numerator)
        return remove_small_primes(numerator_gcd)

    rows = list(product_rows(counts, None))
    numerator_gcd = 0
    size = len(rows)
    # Each full-rank pivot product is a determinant of nine of the rows.
    for step in (1, -1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 19):
        for offset in range(0, size, 7):
            ordered = (rows[(offset + step * i) % size] for i in range(size))
            row_rank, minor = pivot_product(ordered, None)
            assert row_rank == 9
            numerator_gcd = remove_small_primes(gcd(numerator_gcd, minor.numerator))
            if numerator_gcd == 1:
                return 1
    return numerator_gcd


def check_prime(prime):
    failures = []
    counts_checked = {}
    for count in (3, 4, 5):
        cases = list(multiplicities(9, count))
        counts_checked[count] = len(cases)
        for counts in cases:
            if count == 3:
                if not any(any(equations(counts, point, prime))
                           for point in product(range(5), repeat=2)):
                    failures.append([counts, "zero cubic and quartic"])
                continue
            if pivot_product(product_rows(counts, prime), prime)[0] != 9:
                failures.append([counts, "unresolved quadratic-cubic intersection"])
    return {"prime": prime, "multiplicity_cases": counts_checked, "unresolved": failures}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", nargs="*", type=int)
    parser.add_argument("--universal", action="store_true")
    args = parser.parse_args()
    if args.universal:
        for count in (3, 4, 5):
            for counts in multiplicities(9, count):
                print(json.dumps({"multiplicities": counts,
                                  "possible_bad_prime_divisor": bad_prime_divisor(counts)}))
    for p in args.primes:
        assert p > 11 and all(p % n for n in range(2, isqrt(p) + 1))
        print(json.dumps(check_prime(p)))
