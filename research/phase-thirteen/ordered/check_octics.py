"""Rational probes and the finite complement for degree-eight ordered rows."""
import argparse
from fractions import Fraction as Q
import json
from math import comb, factorial
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(research / "phase-eleven/ordered"))
from check_sextics import check_row, ordered_rows, positive_on_interval

START = 128
LOW, HIGH = Q(177, 1250), Q(1, 6)
EPS = Q(1, 100000)
MU = Q(11, 2000)
M = 6*START


def basis(k, d):
    """Coefficients of (1+(2-k)u)^d."""
    return [Q(comb(d, i)*(2-k)**i) for i in range(d+1)]


def constant(k):
    return comb(k, 2) * (Q(17, 20)*(k+1))**2


def coefficients(y, sign):
    result = [Q(0)] * 9
    degree = 8 if sign == -1 else 7
    for k in range(degree+1):
        signed = sign*(-1)**k
        upper = Q(251,250) if k == 8 else 1+EPS
        scale = (1-EPS) if signed == 1 else -upper
        factor = y**k/factorial(k)
        for i, value in enumerate(basis(k, k)):
            result[i] += scale*factor*value
        if signed == 1 and k == 1:
            result[0] -= (1-EPS)*factor*2*MU/M
        if signed == 1 and k >= 2:
            for d, loss in ((k-1, k*k*MU/M), (k-2, constant(k)/M**2)):
                for i, value in enumerate(basis(k, d)):
                    result[i] -= (1-EPS)*factor*loss*value
    return result


def analytic():
    assert (START-Q(17,20))/(7*START+Q(31,20)) > LOW
    shift = Q(7,10)/(START+1)
    assert shift/(1-shift)**2 < MU
    assert factorial(8)*Q(7,5)**9 < (9*Q(21,25))**8
    probes = [(Q(29,10), -1), (Q(193,50), 1), (Q(303,50), -1),
              (Q(12), 1), (Q(33), -1), (Q(174), 1)]
    for y, sign in probes:
        polynomial = coefficients(y, sign)
        for index in range(20):
            left = LOW + (HIGH-LOW)*index/20
            right = left + (HIGH-LOW)/20
            assert positive_on_interval(polynomial,left,right), (str(y),index)

    z = lambda k: 1+(2-k)*LOW
    for k in (5,7):
        assert (1-EPS)*(1-k*k*MU/START-constant(k)/START**2) > Q(7,8)
    ratio = Q(7,8)*(1+EPS)*Q(251,250)*Q(8,7)**2*z(6)**6*z(8)**8/z(7)**14
    last = 4*Q(7,8)*Q(250,251)*z(7)**7/z(8)**8
    assert ratio < Q(61,1000) and last > 1000
    assert Q(7,8)*Q(1,2)**5 > Q(1,40)
    assert Q(1000,4800) > Q(1,12) + Q(1,1000**2) + Q(2,1000**4)
    print(json.dumps({"probes": [str(y) for y, _ in probes], "segments": 20,
                      "analytic_from_cutoff": START, "top_ratio_upper": float(ratio),
                      "extreme_probe_lower": float(last)}), flush=True)


def finite():
    from flint import ctx, fmpq, fmpq_series, fmpz

    through = 9*(START-1)
    ctx.cap = through
    factorials = [fmpz(1)]
    for n in range(1, through):
        factorials.append(n*factorials[-1])
    inverses = [fmpq(1, value) for value in factorials]
    ordered = 1/(2-fmpq_series(inverses))
    count = 0
    for cutoff in range(5, START):
        ctx.cap = 9*cutoff
        multiplier = fmpq_series(inverses[cutoff:9*cutoff])*ordered
        column = ordered
        first = 8*cutoff
        rows = [[] for _ in range(cutoff)]
        for k in range(9):
            for n in range(first, first+cutoff):
                scaled = column[n-k*cutoff]*factorials[n]
                assert scaled.denominator == 1 and scaled.numerator > 0
                rows[n-first].append(int(scaled.numerator))
            if k < 8:
                ctx.cap -= cutoff
                column *= multiplier
        if cutoff in (5, 11):
            ordinary = ordered_rows(cutoff, 8)
            for n in range(first, first+cutoff):
                translated = rows[n-first]
                assert translated == [sum(ordinary[n][j]*comb(j,k) for j in range(k,9))
                                      for k in range(9)]
        for n, row in enumerate(rows, first):
            assert check_row(row) == 8, (n, cutoff)
        count += cutoff
        if (cutoff+1) % 16 == 0:
            print("FINITE_THROUGH_CUTOFF", cutoff, "rows", count, flush=True)
    print(json.dumps({"finite_rows": count, "maximum_rank": through-1,
                      "simple_negative_zeros_per_row": 8}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analytic-only", action="store_true")
    args = parser.parse_args()
    analytic()
    if not args.analytic_only:
        finite()
