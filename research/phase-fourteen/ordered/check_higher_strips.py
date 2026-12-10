"""Certify the degree-nine and degree-ten strips for ordered partitions."""

import argparse
from fractions import Fraction as Q
import json
from math import comb, factorial
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(research / "phase-eleven/ordered"))
from check_sextics import check_row, ordered_rows, positive_on_interval

START = {9: 160, 10: 256}
EPSILON = Q(1, 10**10)
TOP_UPPER = Q(251, 250)
EXTREME = 5000


def shift_bound(start):
    q = Q(7, 10)/(start+1)
    return q/(1-q)**2


def third_loss(k):
    return Q(57, 40)*comb(k+1, 3)


def remainder_loss(k):
    return comb(k, 3)*(Q(17, 20)*(k+1))**3


def terms(k, mass, scale):
    if k == 0:
        return ()
    if k == 1:
        return ((0, 2*mass/scale),)
    result = [(k-1, k*k*mass/scale), (k-2, third_loss(k)/scale**2)]
    if k >= 3:
        result.append((k-3, remainder_loss(k)/scale**3))
    return result


def signed_envelope(y, sign, degree, mass, scale):
    coefficients = [Q(0)]*(degree+1)
    for k in range(degree+1):
        polarity = sign*(-1)**k
        if k == degree and polarity == 1:
            continue
        upper = TOP_UPPER if k == degree else 1+EPSILON
        factor = y**k/factorial(k)
        summands = [(k, (1-EPSILON) if polarity == 1 else -upper)]
        if polarity == 1:
            summands.extend((power, -(1-EPSILON)*loss)
                            for power, loss in terms(k, mass, scale))
        for power, multiplier in summands:
            for i in range(power+1):
                coefficients[i] += factor*multiplier*comb(power,i)*(2-k)**i
    return coefficients


def propose(u, degree, mass, scale):
    """Find trial probes numerically. Exact Bernstein tests decide every sign."""
    z = [1+(2-k)*float(u) for k in range(degree+1)]
    lower = [float(1-EPSILON)*(1-sum(float(loss)/z[k]**(k-power)
                                    for power,loss in terms(k,mass,scale)))
             for k in range(degree)] + [0]
    upper = [float(1+EPSILON)]*degree+[float(TOP_UPPER)]
    negative = [lower[k] if k % 2 else -upper[k] for k in range(degree+1)]
    positive = [lower[k] if k % 2 == 0 else -upper[k] for k in range(degree+1)]
    inverse_factorials = [1/factorial(k) for k in range(degree+1)]
    probes = []
    best_score = best_y = 0.0
    y = 1.0
    while y < EXTREME:
        envelope = negative if len(probes)%2 == 0 else positive
        powers = [(y*a)**k*reciprocal
                  for k, (a,reciprocal) in enumerate(zip(z,inverse_factorials))]
        score = sum(a*b for a,b in zip(powers,envelope))/sum(powers)
        if score > best_score:
            best_score, best_y = score, y
        if score <= 0 and best_score > 0:
            probes.append(Q(round(best_y*10000),10000))
            if len(probes) == degree-2:
                return probes
            best_score = 0.0
        y *= 1.0025
    if len(probes) == degree-3 and best_score > 0:
        probes.append(Q(round(best_y*10000),10000))
    return probes


def analytic(degree):
    start = START[degree]
    scale = (degree-2)*start
    mu = shift_bound(start)
    low = (start-Q(17,20))/((degree-1)*start+Q(31,20))
    high = Q(1,degree-2)
    assert Q(5,2)*Q(7,62)**11 < EPSILON
    assert factorial(degree)*Q(7,5)**(degree+1) < (Q(5,6)*(degree+1))**degree
    for k in range(1,degree):
        assert max(k,2)*(start-9) >= start+Q(17,20)*(k+1)
        assert Q(7,5)*k <= 9+Q(5,6)*(k+1)
        assert TOP_UPPER*(9+Q(17,20)*(k+1))**k < start**k
        debit = sum(loss/start**(k-power) for power,loss in terms(k,mu,1))
        assert (1-EPSILON)*(1-debit) > Q(7,8)

    queue = [(low,high,0)]
    leaves = []
    while queue:
        left,right,depth = queue.pop()
        middle = (left+right)/2
        probes = propose(middle,degree,mu,scale)
        if len(probes) == degree-2 and all(
            positive_on_interval(signed_envelope(y,(-1)**i,degree,mu,scale),left,right)
            for i,y in enumerate(probes,1)
        ):
            assert probes == sorted(set(probes)) and 0 < probes[0] < probes[-1] < EXTREME
            leaves.append((left,right,depth,probes))
            continue
        if depth == 15:
            raise ArithmeticError(("unresolved probe cell",degree,str(left),str(right),list(map(str,probes))))
        queue.extend(((middle,right,depth+1),(left,middle,depth+1)))

    z = lambda k: 1+(2-k)*low
    ratio = (Q(degree-1,degree)*(1+EPSILON)*TOP_UPPER*Q(8,7)**2
             *z(degree-2)**(degree-2)*z(degree)**degree/z(degree-1)**(2*degree-2))
    extreme = Q(degree,2)*Q(7,8)/TOP_UPPER*z(degree-1)**(degree-1)/z(degree)**degree
    assert ratio < Q(1,4) and extreme > EXTREME
    power = degree-3
    lead = Q(7,8)*(1+(2-power)*high)**power*EXTREME/factorial(power)
    tail = sum((1+EPSILON)*max(z(k),1+(2-k)*high)**k
               *Q(EXTREME)**(k-power+1)/factorial(k) for k in range(power-1,-1,-2))
    assert lead > tail
    print(json.dumps({"degree": degree, "analytic_from_cutoff": start,
                      "exact_probe_cells": len(leaves), "depth": max(row[2] for row in leaves),
                      "maximum_fixed_probe": max(float(row[3][-1]) for row in leaves),
                      "top_ratio_upper": float(ratio), "extreme_probe_lower": float(extreme)}),
          flush=True)


def finite(degree):
    from flint import ctx, fmpq, fmpq_series, fmpz

    start = START[degree]
    through = (degree+1)*(start-1)
    ctx.cap = through
    factorials = [fmpz(1)]
    for n in range(1,through):
        factorials.append(n*factorials[-1])
    inverses = [fmpq(1,x) for x in factorials]
    ordered = 1/(2-fmpq_series(inverses))
    count = 0
    for cutoff in range(5,start):
        ctx.cap = (degree+1)*cutoff
        multiplier = fmpq_series(inverses[cutoff:ctx.cap])*ordered
        column = ordered
        first = degree*cutoff
        rows = [[] for _ in range(cutoff)]
        for k in range(degree+1):
            for n in range(first,first+cutoff):
                scaled = column[n-k*cutoff]*factorials[n]
                assert scaled.denominator == 1 and scaled.numerator > 0
                rows[n-first].append(int(scaled.numerator))
            if k < degree:
                ctx.cap -= cutoff
                column *= multiplier
        if cutoff in (5,11):
            ordinary = ordered_rows(cutoff,degree)
            for n,row in enumerate(rows,first):
                assert row == [sum(ordinary[n][i]*comb(i,k) for i in range(k,degree+1))
                               for k in range(degree+1)]
        for n,row in enumerate(rows,first):
            assert check_row(row) == degree, (degree,cutoff,n)
        count += cutoff
        if (cutoff+1)%16 == 0:
            print("FINITE_THROUGH_CUTOFF",degree,cutoff,"rows",count,flush=True)
    print(json.dumps({"degree": degree, "finite_rows": count, "maximum_rank": through-1,
                      "simple_negative_zeros_per_row": degree}),flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("degree", type=int, choices=START)
    parser.add_argument("--analytic-only", action="store_true")
    args = parser.parse_args()
    analytic(args.degree)
    if not args.analytic_only:
        finite(args.degree)
