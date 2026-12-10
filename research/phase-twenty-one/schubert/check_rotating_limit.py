"""Certify the compact part of the free two-cut Schubert comparison."""

from fractions import Fraction
from functools import lru_cache
import json

from flint import arb, ctx


def ball(x):
    value = Fraction(x)
    return arb(value.numerator) / value.denominator


def interval(lo, hi):
    return ball((lo + hi)/2) + arb(0, ball((hi - lo)/2).upper())


@lru_cache(maxsize=4096)
def g(lo, hi):
    """Evaluate at the midpoint and enclose using the semicircle derivative bound."""
    midpoint = (lo + hi)/2
    centre = ball(midpoint)
    value = 2*centre.bessel_j(1)/centre if midpoint else arb(1)
    return value + arb(0, ball((hi-lo)/4).upper())


@lru_cache(maxsize=4096)
def wave(lo, hi):
    x = interval(lo, hi)
    return x.cos() - 2*x.sin()


def separated(a, b, c, d):
    gs, gt = g(a, b), g(c, d)
    gap_lo, gap_hi = max(Fraction(0), c-b), d-a
    value = 1 - gs*wave(a,b) - (gt-gs*g(gap_lo,gap_hi))*wave(c,d)
    return value.lower()


def main():
    ctx.prec = 100
    queue = [(Fraction(1), Fraction(10), Fraction(1), Fraction(10), 0)]
    lower, leaves, discarded, maximum_depth = None, 0, 0, 0
    target = ball(Fraction(9,10)).upper()
    while queue:
        a,b,c,d,depth = queue.pop()
        if a>d:
            discarded += 1
            continue
        bound = separated(a,b,c,d)
        if bound > target:
            lower = bound if lower is None else min(lower,bound)
            leaves += 1
            maximum_depth = max(maximum_depth,depth)
            continue
        if depth == 30:
            raise ArithmeticError((a,b,c,d,str(bound)))
        if b-a >= d-c:
            m = (a+b)/2
            queue.extend(((a,m,c,d,depth+1),(m,b,c,d,depth+1)))
        else:
            m = (c+d)/2
            queue.extend(((a,b,c,m,depth+1),(a,b,m,d,depth+1)))
    print(json.dumps({"domain":"1 <= s <= t <= 10", "precision_bits":ctx.prec,
                      "positive_boxes":leaves, "outside_triangle":discarded,
                      "maximum_depth":maximum_depth, "lower_bound":str(lower)}), flush=True)


if __name__ == "__main__":
    main()
