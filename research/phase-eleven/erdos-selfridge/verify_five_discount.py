"""Discount successive five-adic projection layers at a prime, with integer rounding."""
from fractions import Fraction as F
from math import prod
from pathlib import Path

from verify_mixed_fifteen import (
    SCALE, backwards, caps, distant_cubic, law, odd_primes_through, score,
)

P = 10**12
LIMIT = 1_000_000
MAX = 12
CAP = caps(list(odd_primes_through(997)))


def up(x):
    return -((-x.numerator*P)//x.denominator)


def extend(old, p, c, e):
    # Joint distribution of X and u | R (unnormalized).
    z = {d: c*(p-1)/p**d for d in range(max(2, e+1), MAX+1)}
    if not e:
        z[1] = 1-c/p
    out = [0]*(MAX+1)
    for i, prob in enumerate(old):
        if prob:
            for d, weight in z.items():
                if i*d <= MAX:
                    out[i*d] += prob*weight
    return out


def tables():
    rows = [tuple(map(int, row.split())) for row in
            Path("verification/full_suffix_moments.txt").read_text().splitlines()]
    moment = {(q, x): F(a, SCALE) for q, x, a in rows}
    assert len(rows) == len(moment) and set(moment) == {
        (q, x) for q in CAP if q <= 97 for x in range(1, MAX+1)}
    assert min(moment.values()) >= 0
    for key, val in list(moment.items()):
        moment[key] = min(val, 1/CAP[key[0]])
    return moment


def savings(moment, depth, q, c, first):
    def loss(t):
        return max(F(0), 1-c+c*t)

    def density(t):
        return c if t >= 1-1/c else 1/(1-t)

    best = c
    row = [0]
    for x in range(1, MAX+1):
        if x == 1 and not first:
            row.append(c)  # u>1 cannot divide the trivial prefix
            continue
        a = F(depth*x, q-1)
        mid = a+F(1, q-1)
        lo, hi = (a, mid) if first else (mid, F((depth+1)*x, q-1))
        future = moment.get((q, x), 1/c)
        cost = (loss(hi)-loss(lo)+(density(hi)-density(lo))*future)/(hi-lo)
        assert 0 <= cost <= c
        best = min(best, c-cost)
        row.append(best)
    return row


def fees(c3):
    # Split off all pure powers of q within each 5-adic depth.
    moment = tables()
    rates = {}
    secants = {}
    for u in range(1, 82, 2):
        if u % 5 == 0:
            continue
        rem = u
        prob = F(1)
        full = [0, 1]+[0]*(MAX-1)
        for q, c in [(3, c3), *CAP.items()]:
            if rem == 1:
                assert q >= 7 or u == 1
                if q != 3:
                    for depth in range(1, 5):
                        key = (depth, q, u == 1)
                        if key not in secants:
                            secants[key] = savings(moment, depth, q, c, u == 1)
                        discount = sum(a*b for a, b in zip(full, secants[key]))
                        assert sum(full) <= prob and 0 <= discount <= c*prob
                        rates[depth, u, q] = up(c*prob-discount)
            e = 0
            while rem % q == 0:
                rem //= q
                e += 1
            if e:
                prob *= c/q**e
            full = extend(full, q, c, e)
    return rates


def all_costs(c3):
    rates = fees(c3)
    largest = [0]*(LIMIT//5+1)
    for q in odd_primes_through(LIMIT//5):
        for j in range(q, len(largest), 2*q):
            largest[j] = q
    cost = []
    for m in range(5, LIMIT+1, 10):
        d, e = m, 0
        while d % 5 == 0:
            e += 1
            d //= 5
        if d == 1:
            continue
        q, v = largest[d], d
        while v % q == 0:
            v //= q
        if (e, v, q) in rates:
            fee = (rates[e, v, q]+m//v-1)//(m//v)
        else:
            c = F(1)
            while d > 1:
                p = largest[d]
                c *= c3 if p == 3 else CAP.get(p, F(10, 7))
                while d % p == 0:
                    d //= p
            fee = up(c/m)
        cost.append((fee, m))
    return sorted(cost, reverse=True)


def main():
    assert prod((3, 5, 7, 11, 13, 17, 19)) > 2*LIMIT
    tail = up(F(64, LIMIT))
    primes = list(odd_primes_through(10**7))
    data = backwards(caps(primes), distant_cubic(primes))
    for c3 in (F(6, 5), F(18, 17)):
        reserve = 1-score(data, law(3, c3), law(5, 0))
        base = int(reserve*P)
        assert base >= 541*10**9
        cost = all_costs(c3)
        print("cap3", c3, "reserve lower (10^-12)", base, flush=True)
        for first in (1, 2):
            results = []
            for r in range(0, 11):
                # First r pure powers permitted by this case.
                mass = 1-sum(F(1, 5**a) for a in range(first, first+r))
                if r == 10:
                    mass = 1-F(1, 4*5**(first-1))  # r >= 10
                target = -((-base*mass.numerator)//mass.denominator)
                total = 0
                for j, (weight, m) in enumerate(cost, 1):
                    assert weight > tail
                    if total+weight >= target:
                        assert cost[j][0] > tail
                        gap = target-total
                        forced = sorted(d for w, d in cost[:j]
                                        if total+weight-w+cost[j][0] < target)
                        results.append((j+r, r, j, gap, weight, len(forced), forced[:8]))
                        break
                    total += weight
                else:
                    raise AssertionError("Increase LIMIT")
            print("first exponent", first, "minimum nonpure", results[-1][2])
            print("total bounds for 0..9, 10+ pure powers:", [i[0] for i in results])
            for row in results:
                if row[0] == min(i[0] for i in results):
                    print("total, pure, nonpure, gap, edge, mandatory count, first examples", row)
            print("least gap in 10^-12", min(i[3] for i in results),
                  "least retained weight in 10^-12", min(i[4] for i in results), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
