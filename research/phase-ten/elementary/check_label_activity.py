"""Exact ordinary-mark controls for all-eligible-block activity and Newton curvature."""
import argparse
from fractions import Fraction
import json
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def signs_at_infinity(p, direction):
    leading = p.leading_coefficient()
    return (1 if leading > 0 else -1) * (direction ** p.degree())


def variations(signs):
    return sum(a != b for a, b in zip(signs, signs[1:]))


def distinct_real(p):
    sequence = [p, p.derivative()]
    if not sequence[-1]:
        return 0
    while sequence[-1]:
        rem = -(sequence[-2] % sequence[-1])
        if not rem:
            break
        # Positive rescaling controls rational coefficient sizes.
        sequence.append(rem / abs(rem.leading_coefficient()))
    return (variations([signs_at_infinity(x, -1) for x in sequence]) -
            variations([signs_at_infinity(x, 1) for x in sequence]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=int, default=4)
    parser.add_argument("--last", type=int, default=36)
    args = parser.parse_args()
    require_worker()
    from flint import fmpq_poly, fmpq
    r = args.threshold - 1
    missing = {}
    total = 0
    for mark in [0, -1, -2, -4, -10, -100, Fraction(-1, 10), Fraction(-1, 2), -10000]:
        mark = Fraction(mark)
        ordinary = [Fraction(1)]
        for n in range(1, args.last + 1):
            ordinary.append(sum(comb(n-1, s-1) * (mark if s>r else 1) * ordinary[n-s]
                                for s in range(1, n+1)))
            for e in range(2*r, n+1):
                xs = [ordinary[n-i*r] * (factorial(e) // (factorial(e-i*r)*factorial(i)*factorial(r)**i))
                      for i in range(e//r+1)]
                p = fmpq_poly([fmpq(v.numerator, v.denominator) for v in xs])
                if not p:
                    continue
                real_count = distinct_real(p)
                y = fmpq(mark.numerator, mark.denominator)-1
                curvature = (e-r)*p.derivative()(y)**2 - e*p(y)*p.derivative().derivative()(y)
                total += 1
                if real_count < p.degree() and p.gcd(p.derivative()).degree()==0:
                    key = "nonreal_activity_at_" + str(mark)
                    if key not in missing:
                        missing[key] = dict(n=n, e=e, mark=str(mark), real_count=real_count,
                                            coefficients=[str(v) for v in xs], curvature=str(curvature))
                if curvature < 0:
                    key = "negative_Newton_at_" + str(mark)
                    if key not in missing:
                        missing[key] = dict(n=n, e=e, mark=str(mark), real_count=real_count,
                                            coefficients=[str(v) for v in xs], curvature=str(curvature))
    print(json.dumps(dict(threshold=args.threshold, last=args.last, tests=total, examples=missing)))


if __name__ == "__main__":
    main()
