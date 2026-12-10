"""Certify the middle angular band by separating the final 5/2 cut lengths."""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
import json

from flint import arb, ctx


F = Fraction
TIP = F(5,2)


@lru_cache(maxsize=16384)
def ball(value):
    return arb(value.numerator) / value.denominator


def interval(lo, hi):
    return ball((lo+hi)/2) + arb(0,ball((hi-lo)/2).upper())


def error(radius):
    return arb(0,radius.upper())


@lru_cache(maxsize=65536)
def values(x):
    if not x:
        return arb(1),arb(0)
    t = ball(x)
    return 2*t.bessel_j(1)/t, -2*t.bessel_j(2)/t


@lru_cache(maxsize=32768)
def envelope(x):
    if not x:
        return arb(1)
    t = ball(x)
    bound = min(arb(1),(arb(2).sqrt()/t).upper())
    if x>=1:
        factor = (1+3/(2*t))/(1-3/(4*t*t)).sqrt()
        bound = min(bound,(ball(F(8,5))*factor/(t*t.sqrt())).upper())
    return bound


@lru_cache(maxsize=32768)
def derivatives(x):
    bound = envelope(x)
    second,third = ball(F(1,4)),ball(F(1,4))
    if x:
        t = ball(x)
        second = min(second,((1+3/t)*bound).upper())
        third = min(third,((1+3/t+12/(t*t))*bound).upper())
    return min(ball(F(1,2)),bound),second,third


@lru_cache(maxsize=65536)
def span(lo,hi):
    radius = ball((hi-lo)/2)
    absolute = envelope(lo)
    first,second,_ = derivatives(lo)
    centre,derivative = values((lo+hi)/2)
    g = error(absolute) if radius*first >= absolute else centre+error(radius*first)
    gp = error(first) if radius*second >= first else derivative+error(radius*second)
    return g,gp


@lru_cache(maxsize=16384)
def polar(lo,hi):
    a,b = span(lo,hi)
    beta = 3/interval(lo,hi)
    return a+(beta+2)*b,b-2*a


def check_box(box, small, tip):
    T0,T1,s0,s1,c0,c1 = box
    t0,t1 = max(s0,T0-c1),T1-c0
    b0,b1 = max(F(0),t0-s1),t1-s0
    front_goal = F(1,2)
    point_goal = F(-3,2) if tip else front_goal
    omega = (ball(F(253,100))/ball(T1)**3).lower()
    factor = ball(F(9,5))*ball(T1)*ball(T1).sqrt()
    A,B = polar(T0,T1)
    gc,gpc = span(c0,c1)
    qp = A*gc+B*gpc
    if small:
        # Smooth the divided covariance using the midpoint rule with its Taylor remainder.
        half0,half1 = max(F(0),t0-s1/2),t1-s0/2
        average = span(half0,half1)[1]+error(ball(s1*s1/24)*derivatives(b0)[2])
        debit = interval(s0/8-s0**3/192,s1/8)
        covariance = average+debit*span(b0,b1)[0]
        allowed = ball(F(31,16)-5/T0-point_goal)
        return (covariance*qp).upper() < (allowed*omega).lower()

    last0,last1 = max(c0,T0-s1),T1-s0
    absolute = factor*(envelope(s0)*envelope(last0)
                      +(envelope(t0)+envelope(s0)*envelope(b0))*envelope(c0))
    if absolute.upper() < ball(1-point_goal).lower():
        return True
    gs = span(s0,s1)[0]
    gt = span(t0,t1)[0]
    cov = gt-gs*span(b0,b1)[0]
    gl,gpl = span(last0,last1)
    total = gs*(A*gl+B*gpl)+cov*qp
    return total.upper() < (ball(1-point_goal)*omega).lower()


def clip(box):
    T0,T1,s0,s1,c0,c1 = box
    T0 = max(T0,s0+c0)
    if T0>T1:
        return None
    return T0,T1,s0,min(s1,T1-c0),c0,min(c1,T1-s0)


def cover(left,right,limit):
    todo = []
    counts = Counter()
    for small,tip in ((True,False),(False,False),(True,True),(False,True)):
        s0,s1 = (F(0),F(1)) if small else (F(1),right)
        c0,c1 = (F(0),TIP) if tip else (TIP,right)
        todo.append(((left,right,s0,s1,c0,c1),small,tip,0))
    while todo:
        box,small,tip,depth = todo.pop()
        box = clip(box)
        if box is None:
            counts["outside"] += 1
            continue
        if check_box(box,small,tip):
            counts["front" if not tip else "reflected"] += 1
            counts["maximum_depth"] = max(depth,counts["maximum_depth"])
            continue
        if depth==limit:
            raise ArithmeticError((tuple(map(str,box)),small,tip,dict(counts)))
        widths = [hi-lo for lo,hi in zip(box[::2],box[1::2])]
        axis = 2*max(range(3),key=widths.__getitem__)
        middle = (box[axis]+box[axis+1])/2
        lo = box[:axis+1]+(middle,)+box[axis+2:]
        hi = box[:axis]+(middle,)+box[axis+1:]
        todo.extend(((lo,small,tip,depth+1),(hi,small,tip,depth+1)))
    print(json.dumps({"range":[str(left),str(right)],**counts}),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lower", type=F)
    parser.add_argument("upper", type=F)
    parser.add_argument("--strip-width", type=F, default=F(4))
    parser.add_argument("--depth", type=int, default=36)
    args = parser.parse_args()
    assert 20 <= args.lower < args.upper <=192 and args.strip_width>0
    ctx.prec = 96
    left = args.lower
    while left<args.upper:
        right = min(left+args.strip_width,args.upper)
        cover(left,right,args.depth)
        left = right


if __name__ == "__main__":
    main()
