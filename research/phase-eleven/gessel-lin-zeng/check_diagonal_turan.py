#!/usr/bin/env python3
"""Exact Sturm certificates for the mixed diagonal Turan criterion."""

from argparse import ArgumentParser

from verify import add, chain, derivative, multiply, scale, trim, variations


def levels(limit):
    f = g = [[1]]
    for n in range(limit):
        def step(polynomial, index):
            weighted = [(n + 1 - index + i) * c for i, c in enumerate(polynomial)]
            return multiply([1, -1], weighted)

        u = [step(p, m) for m, p in enumerate(g)]
        v = [step(p, m) for m, p in enumerate(f)]
        f = u
        g = [add(u[m] if m < len(u) else [], v[m - 1] if m else [])
             for m in range((n + 2) // 2 + 1)]
        yield n + 1, f, g


def remove_endpoint(p):
    quotient = []
    for a in p:
        quotient.append(a + (quotient[-1] if quotient else 0))
    if not quotient or quotient[-1]:
        raise ArithmeticError("Missing common endpoint factor")
    return trim(quotient[:-1])


def strictly_positive(p):
    if not p or p[0] <= 0 or len(p) % 2 == 0 or p[-1] <= 0:
        return False
    sequence = list(chain(p, derivative(p)))
    left = variations([row[-1] * (-1) ** (len(row) - 1) for row in sequence])
    right = variations([row[-1] for row in sequence])
    return left == right


def verify(limit):
    count = 0
    for n, f, g in levels(limit - 1):
        if len(f) != n // 2 + 1 or len(g) != (n + 1) // 2 + 1:
            raise ArithmeticError(f"Unexpected support at time {n}")
        for m in range(1, (n - 1) // 2 + 1):
            main = multiply(f[m], g[m])
            cross = multiply(f[m - 1], g[m + 1])
            p = remove_endpoint(remove_endpoint(trim(add(main, scale(cross, -1)))))
            if len(p) > 2 * n - 1 or not strictly_positive(p):
                raise ArithmeticError(f"Strict positivity not certified at time {n}, m={m}")
            count += 1
    print(f"2k-i <= {limit}: {count} mixed determinants strictly positive "
          "after dividing by (1-q)^2")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--time", type=int, default=15)
    args = parser.parse_args()
    if args.time < 1:
        parser.error("--time must be positive")
    verify(args.time)
