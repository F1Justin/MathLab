"""Exact spectral-chart checks for additional near-full Schubert column pairs."""
import argparse
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "phase-nine/schubert"))
from check_two_flags import d, lam, n, t, symbolic


def coefficient_positive(polynomial):
    return all(value > 0 for value in polynomial.coeffs())


def chart(top, lo, hi, floor):
    """Use d=(lo+hi*t)/(1+t) and express the numerator in n-floor and t."""
    source = sp.Poly(top, d)
    degree = source.degree()
    transformed = sum(
        coefficient * (lo + hi*t)**index * (1+t)**(degree-index)
        for (index,), coefficient in source.terms()
    )
    shifted = sp.Poly(transformed.subs(n, n+floor), n, t)
    return (coefficient_positive(shifted)
            and shifted.coeff_monomial(1) > 0
            and shifted.coeff_monomial(t**degree) > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=6)
    parser.add_argument("--rank-floor", type=int, default=81)
    args = parser.parse_args()
    flags = [(a, b) for a in range(4, args.through+1) for b in range(1, a+1)]
    mixed = symbolic(flags)
    for a, b in flags:
        passed = []
        trouble = []
        for mask in ("0", "1", "2", "12"):
            top, bottom = sp.fraction(mixed[a, b, mask])
            floor = args.rank_floor
            den = sp.Poly(bottom.subs(n, n+floor), n, d)
            if not coefficient_positive(den) or den.as_expr().subs({n: 0, d: 1}) <= 0:
                trouble.append((mask, "denominator"))
                continue
            a_positive = chart(top, 13, 15, floor)
            b_positive = chart(top, 30, lam, floor)
            if a_positive and b_positive:
                passed.append(mask)
            else:
                trouble.append((mask, a_positive, b_positive))
        print("TERMINAL_PAIR", a, b, "from", args.rank_floor, "passed", passed,
              "unresolved", trouble, flush=True)


if __name__ == "__main__":
    main()
