"""Exact angular law, bank ties and examples in bulk.md.
Python 3, standard library. Inputs are b squared and a rational phase.
The script computes the limiting envelopes, not large finite roots.
"""
from fractions import Fraction as F
from itertools import combinations
import json

if not __debug__:
    raise RuntimeError("Enable assertions")


def branches(B, alpha):
    assert B > 0 and 0 <= alpha < 1
    h = 0
    while B*h*h <= F(1, 4):
        for i in ({h, -h} if h else {0}):
            x = i*alpha
            for m in range(int(x)-3, int(x)+4):
                center = x-m
                if -F(1, 2) <= center <= F(3, 2):
                    yield (center, B*i*i, i, m)
        h += 1


def envelope(B, alpha):
    B, alpha = F(B), F(alpha)
    rows = list(branches(B, alpha))
    lines = sorted(set(r[:2] for r in rows))
    cuts = {F(0), F(1)}
    for (p, a), (q, b) in combinations(lines, 2):
        if p != q:
            y = (q*q-p*p+b-a)/(2*(q-p))
            if 0 < y < 1:
                cuts.add(y)
    cuts = sorted(cuts)
    last, jumps = F(0), {}
    for left, right in zip(cuts, cuts[1:]):
        y = (left+right)/2
        _, p = min(((y-c)**2+a, c) for c, a in lines)
        if p != last:
            assert p > last
            jumps[left] = p-last
            last = p
    assert last == 1 and sum(jumps.values()) == 1
    assert all(jumps[1-y] == mass for y, mass in jumps.items())
    y = F(1, 2)
    low = min((y-c)**2+a for c, a in lines)
    active = sorted((h, m, y-c) for c, a, h, m in rows
                    if (y-c)**2+a == low and (h > 0 or (h == 0 and m == 0)))
    weights = sorted(2*abs(d) for _, _, d in active)
    assert len(set(weights)) == len(active)
    assert weights[-1] == jumps.get(y, F(0))
    print(json.dumps(dict(b_squared=str(B), alpha=str(alpha),
                          angular={str(k): str(v) for k, v in jumps.items()},
                          bank=[[h, m, str(d)] for h, m, d in active],
                          real_candidates=list(map(str, weights)))))
    return weights


if __name__ == '__main__':
    assert envelope('1/100', '2/7') == [F(1, 7)]
    assert envelope('2/147', '2/7') == [F(1, 7), F(3, 7)]
    assert envelope('1/16', '1/2') == [0]
    assert envelope('1/4', '1/2') == [0, 1]
    assert envelope('1/4', '2/7') == [1]
    assert envelope('3/16', '3/4') == [F(1, 2), 1]
    c = -F(1, 2)
    # At b=alpha=1/2 set t=exp(-v); the bank switch solves
    # c + t/(2*(1-t)) = 0. The radial law becomes uniform dt.
    t = -2*c/(1-2*c)
    assert c+t/(2*(1-t)) == 0 and t == F(1, 2)
    print(json.dumps(dict(half_boundary_c=str(c), nonreal=str(t))))
