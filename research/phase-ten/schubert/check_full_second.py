"""Enclose the Y=c double-flag boundary for one bounded set of Bessel nodes."""

from pathlib import Path
import sys

phase_nine = Path(__file__).resolve().parents[2] / "phase-nine"
sys.path.insert(0, str(phase_nine))
if __name__ == "__main__":
    from compute_guard import require_worker
    require_worker()
sys.path.insert(0, str(phase_nine / "schubert"))

import argparse
from functools import lru_cache
import json
from math import factorial

from flint import arb, ctx

from check_bessel import root
from check_outer_continuum import basis


@lru_cache(maxsize=None)
def anchor_coefficients(anchor, derivative):
    derivatives = basis(anchor, 1)
    return tuple(derivatives[k+derivative]/factorial(k) for k in range(9))


def bessel_value(x, derivative=0):
    anchor = round(4*float(x.mid()))
    step = x-arb(anchor)/4
    answer = arb(0)
    for coefficient in reversed(anchor_coefficients(anchor, derivative)):
        answer = answer*step+coefficient
    return answer+arb(0, step.abs_upper()**9/factorial(9))


def slopes(x, c, denominator):
    g = bessel_value(x)
    dg = bessel_value(x, 1)
    q = -bessel_value(c-x)/denominator
    dq = bessel_value(c-x, 1)/denominator
    return (g*q, 1-g*dq, 1+dg*q, dg*dq)


def certify(index, mesh):
    c = root(index)
    if not c < 160:
        raise ValueError("The certified high-frequency theorem applies beyond 160.")
    den = 2*c.bessel_j(0)/c
    if den.contains(0):
        raise ArithmeticError("The anchor derivative is unresolved.")
    h = arb(1)/mesh
    panels = int((c*mesh).upper().ceil().unique_fmpz())
    integrals = [arb(0) for _ in range(4)]
    minimum = [None, None]
    maximum_second = min(arb(64), 4/abs(den))
    for k in range(panels):
        left = k*h
        right = (k+1)*h
        x = left.union(right)
        if right > arb(3)/10:
            rates = slopes(x, c, den)
            truncation = arb(0, (left*h*h*maximum_second/24).abs_upper())
            S, J, L, B = [v+truncation for v in integrals]
            base = [(c-left)*S+4*J, (c-left)*L+left*left/2-12*left/c-4*B]
            within_S = S+(h*rates[0]).union(arb(0))
            within_L = L+(h*rates[2]).union(arb(0))
            e0_slope = -within_S+(c-x)*rates[0]+4*rates[1]
            e1_slope = -within_L+(c-x)*rates[2]+x-12/c-4*rates[3]
            quantities = [base[0]+(h*e0_slope).union(arb(0)),
                          base[1]+(h*e1_slope).union(arb(0))]
            for group, value in enumerate(quantities):
                lower = value.lower()
                if not lower > 0:
                    raise ArithmeticError(f"node {index}, panel {k}, group {group}, lower {lower}")
                if minimum[group] is None or lower < minimum[group]:
                    minimum[group] = lower
        mid = slopes(left+h/2, c, den)
        for group, value in enumerate(mid):
            integrals[group] += h*value
    return {"index":index, "panels":panels, "lower_empty":str(minimum[0]),
            "lower_decorated":str(minimum[1])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first",type=int,required=True)
    parser.add_argument("--last",type=int,required=True)
    parser.add_argument("--mesh",type=int,default=64)
    args = parser.parse_args()
    if not 1 <= args.first <= args.last <= 50 or args.mesh < 8:
        raise ValueError("Use 1 <= first <= last <= 50 and at least eight panels per unit.")
    ctx.prec = 96
    results = [certify(index, args.mesh) for index in range(args.first,args.last+1)]
    print(json.dumps({"mesh":args.mesh,"precision_bits":ctx.prec,"nodes":results},sort_keys=True))
