"""Universal lower bounds on the number of multiples of three.

Use the committed five-layer secants with 3 and 5 interchanged.
Project pure powers of five at the first few ternary depths,
then tilt the distinguished branch carrying modulus fifteen.
"""
from fractions import Fraction as F
from math import prod
from verify_five_discount import (
    CAP, MAX, P, LIMIT, up, tables, savings, extend,
    backwards, caps, distant_cubic, law, odd_primes_through, score,
)


def fees(c5):
    # Split off all pure powers of q within each 3-adic depth.
    moment = tables()
    rates = {}
    secants = {}
    for u in range(1, 82, 2):
        if u % 3 == 0:
            continue
        rem = u
        prob = F(1)
        full = [0, 1]+[0]*(MAX-1)
        for q, c in [(5, c5), *CAP.items()]:
            if rem == 1:
                assert q >= 7 or u == 1
                if q != 5:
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


def all_costs(c5, intercept):
    rates = fees(c5)
    largest = [0]*(LIMIT//3+1)
    for q in odd_primes_through(LIMIT//3):
        for j in range(q, len(largest), 2*q):
            largest[j] = q
    cost = {}
    for m in range(3, LIMIT+1, 6):
        d, e = m, 0
        while d % 3 == 0:
            e += 1
            d //= 3
        if d == 1:
            continue
        q, v = largest[d], d
        while v % q == 0:
            v //= q
        if q == 5 and (e <= 2 or (e == 3 and m % 25 == 0)):
            fee = up(intercept*c5/m)
        elif (e, v, q) in rates:
            fee = (rates[e, v, q]+m//v-1)//(m//v)
        else:
            c = F(1)
            while d > 1:
                p = largest[d]
                c *= c5 if p == 5 else CAP.get(p, F(10, 7))
                while d % p == 0:
                    d //= p
            fee = up(c/m)
        cost[m] = (fee, e)
    return cost


def count(cost, tail, target):
    used = 0
    for j, (w, _) in enumerate(cost, 1):
        if used+w >= target:
            assert w > tail and cost[j][0] > tail
            forced = sorted(m for b, m in cost[:j]
                            if used+w-b+cost[j][0] < target)
            return j, target-used, forced, used+w-target, w
        used += w
    raise AssertionError("Insufficient finite range")


def main():
    assert prod((3, 5, 7, 11, 13, 17, 19)) > 4*LIMIT
    # Each m is a multiple of 3, whose cap does not enter the cost.
    tail = up(F(32, LIMIT))
    primes = list(odd_primes_through(10**7))
    data = backwards(caps(primes), distant_cubic(primes))
    intercept = 1-score(data, law(3, 0), law(5, 0))
    assert 0 < intercept < 1
    print("intercept upper in 1e-12", up(intercept))
    for c5 in (F(4, 3), F(20, 19), F(1)):
        top = 1/(1/c5-F(1, 5))
        reserve = 1-score(data, law(3, 0), law(5, c5))
        after = 1-score(data, law(3, 0), law(5, top))
        assert 0 < after < reserve < intercept
        assert after*(1-c5/5) == reserve-intercept*c5/5
        r0, r1 = int(reserve*P), int(after*P)
        a = all_costs(c5, intercept)
        b = all_costs(top, intercept)
        assert set(a) == set(b)
        options = [(w, b[m][0], m) for m, (w, _) in a.items()
                   if m != 15 and max(w, b[m][0]) > tail]
        print("caps", c5, top, "reserve lower in 1e-12", r0, r1, flush=True)
        for start in (1, 2):
            for occurs in (True, False):
                best = [None]*11
                for i in (range(70, 101) if occurs else [0]):
                    cost = sorted(((max(w, (y*i+99)//100), m) for w, y, m in options),
                                  reverse=True)
                    for r in range(11):
                        mass = 1-sum(F(1, 3**e) for e in range(start, start+r))
                        if r == 10:
                            mass = 1-F(1, 2*3**(start-1))
                        target = mass*r0-F(100*r0-i*r1, 300)*int(occurs)
                        required = -((-target.numerator)//target.denominator)
                        num, gap, forced, excess, edge = count(cost, tail, required)
                        candidate = (num+int(occurs), i, gap, forced, excess, edge)
                        if best[r] is None or (num+int(occurs), gap) > (best[r][0], best[r][2]):
                            best[r] = candidate
                totals = [r+i[0] for r,i in enumerate(best)]
                print("first", start, "15", occurs, "total by pure count", totals)
                print("nonpure minimum", min(i[0] for i in best),
                      "minimum gap", min(i[2] for i in best))
                for r, (num, i, gap, forced, excess, edge) in enumerate(best):
                    if totals[r] == min(totals):
                        if c5 == F(4, 3) and start == 1 and occurs:
                            # Any loss of available ternary mass, or pure
                            # deletion in the 15 branch, must fit this slack.
                            missing = [a for a in range(1, r+1)
                                       if (F(1, 3**a)-F(1, 3**(r+1)))*r0 > excess+1]
                            avoided = [a for a in missing
                                       if F(100*r0-i*r1, 100*3**a) > excess+1]
                            assert 59 == totals[r] and r in (5, 6)
                            assert set((21, 33, 39, 45, 51, 63, 75, 99, 105, 117)) <= set(forced)
                            print("r", r, "edge", edge, "excess upper", excess+1,
                                  "forced powers", missing, "outside 15 branch", avoided)
                        print("total", totals[r], "pure", r, "tilt /100", i, "gap", gap,
                              "forced other than 15", len(forced), forced[:10], flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
