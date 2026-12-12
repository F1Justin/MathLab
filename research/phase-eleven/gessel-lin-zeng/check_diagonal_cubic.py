#!/usr/bin/env python3
"""Sturm certificates for the initial time of the shifted cubic induction."""

from argparse import ArgumentParser

from check_diagonal_turan import levels, remove_endpoint, strictly_positive
from verify import add, multiply, scale, trim


def product(*terms):
    p = [1]
    for term in terms:
        p = multiply(p, term)
    return p


def linear(*pairs):
    p = []
    for factor, term in pairs:
        p = add(p, scale(term, factor))
    return trim(p)


def certificate(n, row):
    a, y, z, w = (remove_endpoint(term) for term in row[:4])
    lower = linear((1, product(y, y)), (-2, product(a, z)), (-7, product(a, a)))
    b = scale(y, 3)
    c = linear((6, z), (-3, a))
    d = linear((6, w), (-3, y), (12, a))
    discriminant = linear((1, product(b, b, c, c)),
                          (-4, product(a, c, c, c)),
                          (-4, product(b, b, b, d)),
                          (-27, product(a, a, d, d)),
                          (18, product(a, b, c, d)))
    checks = (strictly_positive(lower), strictly_positive(discriminant),
              min(a[0], b[0], c[0], d[0]) > 0)
    print(f"n={n}, lower degree={len(lower)-1}, cubic discriminant "
          f"degree={len(discriminant)-1}, certificates={checks}", flush=True)
    return all(checks)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--time", type=int, default=20)
    args = parser.parse_args()
    if args.time < 5:
        parser.error("--time must be at least 5")
    for n, _, row in levels(args.time):
        if n == args.time and not certificate(n, row):
            raise SystemExit("At least one initial condition was not certified.")
