"""Test the true tag-transfer quadratic on the full nonpositive mark half-line."""
import argparse
import json
from math import comb
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def signs_without_zeros(values):
    return [1 if c > 0 else -1 for c in values if c]


def variations(values):
    return sum(a != b for a, b in zip(values, values[1:]))


def count_negative(p, rational):
    sequence = [rational(p), rational(p.derivative())]
    if not sequence[-1]:
        return 0
    while sequence[-1]:
        rem = -(sequence[-2] % sequence[-1])
        if not rem:
            break
        sequence.append(rem / abs(rem.leading_coefficient()))
    left = signs_without_zeros([s.leading_coefficient()*(-1)**s.degree() for s in sequence])
    right = signs_without_zeros([s(0) for s in sequence])
    return variations(left)-variations(right)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--threshold", type=int, default=4)
    ap.add_argument("--last", type=int, default=42)
    a = ap.parse_args()
    require_worker()
    from flint import fmpz_poly, fmpq_poly
    r = a.threshold - 1
    t = fmpz_poly([0, 1])
    ordinary = [fmpz_poly([1])]
    for n in range(1, a.last+1):
        ordinary.append(sum(comb(n-1,s-1)*ordinary[n-s]*(t if s>r else 1)
                            for s in range(1,n+1)))
    tagged = {}
    cases = 0
    all_positive = 0
    first_obstruction = None
    for n in range(a.last+1):
        for e in range(n+1):
            if e<r:
                tagged[n,e] = ordinary[n]
                continue
            tagged[n,e] = tagged[n,e-1] + comb(e-1,r-1)*(t-1)*tagged[n-r,e-r]
            if e<2*r:
                continue
            T = (comb(e-1,r-1)*tagged[n-r,e-r]**2 -
                 comb(e-r-1,r-1)*tagged[n,e]*tagged[n-2*r,e-2*r])
            cases += 1
            if T and T(0)>0 and count_negative(T,fmpq_poly)==0:
                all_positive += 1
            elif first_obstruction is None:
                first_obstruction = dict(n=n,e=e,coefficients=[str(c) for c in T.coeffs()],
                                         at_zero=str(T(0)),negative_roots=count_negative(T,fmpq_poly) if T else None)
    print(json.dumps(dict(threshold=a.threshold,through=a.last,cases=cases,
                          positive_throughout=all_positive,first_obstruction=first_obstruction)))


if __name__ == "__main__":
    main()
