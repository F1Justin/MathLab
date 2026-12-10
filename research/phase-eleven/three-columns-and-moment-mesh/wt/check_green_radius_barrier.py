"""Directed two-variable exclusion for the one-slit WT repair criterion."""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
import json

from flint import arb, ctx


B_MAX = Q("1.957")
Q_MIN = 2-B_MAX
WIDTH_MIN = Q(".437438")
CUT_RATIO_MAX = Q(".275381")


def ball(value):
    value = Q(value)
    return arb(value.numerator)/value.denominator


def branch(x):
    return x*x.cos()/x.sin()-1-(x/x.sin()).log()


def height(rho):
    return (2*rho).exp()-(1+rho)**2


def check_branch_bounds():
    y_lo, y_hi = map(ball, ("7.46148928", "7.46148930"))
    y2_hi = ball("13.87905610")
    rho_lo, rho_hi, rho2_hi = map(ball, ("2.0888430", "2.0888431", "2.664069"))
    assert branch(y_lo) > 0 and branch(y_hi) < 0 and branch(y2_hi) < 0
    assert height(rho_lo) < y_lo**2 and height(rho_hi) > y_hi**2
    assert height(rho2_hi) > y2_hi**2
    assert 2*rho_lo/(rho_lo+y_hi) > ball(WIDTH_MIN)
    assert (rho2_hi-rho_lo)/rho_lo < ball(CUT_RATIO_MAX)


def power_series(coefficients, argument):
    value = arb(0)
    for coefficient in reversed(coefficients):
        value = value*argument+coefficient
    return value


@lru_cache(maxsize=2048)
def elliptic_coefficients(k):
    b = [ball(Q(comb(2*j, j), 4**j)) for j in range(65)]
    kk = ball(k)**2
    complete = arb.pi()/2*power_series([value**2 for value in b], kk)
    partial = [power_series([b[i]*b[j-i] for i in range(j+1)], kk)/(2*j+1)
               for j in range(15)]
    return complete, partial


def ratio_bound(k, z):
    complete, partial = elliptic_coefficients(k)
    squared = z**2
    # The missing numerator coefficients before termwise integration are <= 1.
    tail = z*squared**len(partial)/((2*len(partial)+1)*(1-squared))
    return (z*power_series(partial, squared)+tail)/complete


@lru_cache(maxsize=2048)
def largest_source_width(x):
    p = x-1-Q_MIN
    discriminant = p*p-4*Q_MIN*(1+Q_MIN)
    if p <= 0 or discriminant <= 0:
        return None
    source_left = 1+ball(2*Q_MIN*(1+Q_MIN))/(ball(p)+ball(discriminant).sqrt())
    return ball(x)-source_left


def main():
    ctx.prec = 128
    check_branch_bounds()
    pending = [(Q(1), B_MAX, Q(0), Q(1), 0)]
    counts = Counter()
    deepest = 0
    while pending:
        xl, xr, kl, kr, depth = pending.pop()
        deepest = max(deepest, depth)
        width = largest_source_width(xr)
        if width is None:
            counts["physical"] += 1
            continue
        coarse = xr-1-max(Q(0), 1-(B_MAX-xl)/WIDTH_MIN)**2
        if coarse <= 0:
            counts["coarse_without_loss"] += 1
            continue
        z = width/ball(xr+Q_MIN)
        assert z > 0 and z < ball(".5")
        omega = ratio_bound(kl, z)
        if ball(CUT_RATIO_MAX*kr)*width*omega < ball(Q_MIN):
            counts["horizontal"] += 1
            continue
        if ball(Q_MIN+coarse)*omega < ball(Q_MIN):
            counts["coarse"] += 1
            continue
        assert depth < 38, (xl, xr, kl, kr)
        if xr-xl >= (kr-kl)/4:
            m = (xl+xr)/2
            pending.extend(((xl, m, kl, kr, depth+1), (m, xr, kl, kr, depth+1)))
        else:
            m = (kl+kr)/2
            pending.extend(((xl, xr, kl, m, depth+1), (xl, xr, m, kr, depth+1)))
    print(json.dumps({"radius_excluded_through": str(B_MAX), "bits": ctx.prec,
                      "maximum_depth": deepest, "leaf_counts": counts}, sort_keys=True))


if __name__ == "__main__":
    main()
