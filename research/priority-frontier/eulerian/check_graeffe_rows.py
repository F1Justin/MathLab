"""Enclose every nonzero root and prove strict row interlacing by Graeffe iteration."""
import argparse

from flint import arb, arb_poly, ctx, fmpz


def separated_log_radii(row, n):
    coefficients = row.coeffs()
    for step in range(32):
        ctx.prec = max(100, int(1.4 * n / 1.7**step) + 100)
        if len(coefficients) != n or not all(a > 0 for a in coefficients):
            raise ArithmeticError(f"Graeffe positivity not certified in degree {n}, step {step}")
        if all(coefficients[k]**2 > 2**24 * coefficients[k-1] * coefficients[k+1]
               for k in range(1, n-1)):
            log_error = arb(0, arb(2)**(-20))
            return [((a / b).log() + log_error) / 2**step
                    for a, b in zip(coefficients, coefficients[1:])]
        parts = [
            arb_poly([a if k % 2 == 0 else -a for k, a in enumerate(coefficients[parity::2])])
            for parity in (0, 1)
        ]
        even, odd = parts
        coefficients = (even**2 + (odd**2).left_shift(1)).coeffs()
    raise ArithmeticError(f"Graeffe roots did not separate in degree {n}")


def check(through, first):
    precision = 2 * through + 100
    triangle = []
    weights = [fmpz(1)]
    previous = []
    for n in range(1, through + 1):
        ctx.prec = precision
        if n > 1:
            weights = [
                (k+1) * (weights[k] if k < n-1 else 0)
                + (n-k) * (weights[k-1] if k else 0)
                for k in range(n)
            ]
        triangle.append(arb_poly([arb(a) for a in weights]))
        if n < first:
            continue
        row = arb_poly([0])
        for weight, eulerian in zip(weights, triangle):
            row += arb(weight) * eulerian
        current = separated_log_radii(row, n)
        for k, old in enumerate(previous):
            if not (current[k] < old and old < current[k+1]):
                raise ArithmeticError(f"Rank {k+1} did not separate at degree {n}")
        previous = current
        if n % 100 == 0 or n == through:
            print(f"Verified through degree {n}.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=1024)
    parser.add_argument("--first", type=int, default=1,
                        help="First row of this contiguous verification segment")
    args = parser.parse_args()
    if not 1 <= args.first <= args.through:
        parser.error("require 1 <= first <= through")
    check(args.through, args.first)
