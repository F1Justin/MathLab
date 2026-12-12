"""Price both surviving residues modulo 3 separately and certify each affine interval."""
from fractions import Fraction as F
from math import prod
from verify_three_layers import (
    all_costs, backwards, caps, distant_cubic, law, odd_primes_through,
    P, LIMIT, up, score,
)


def lower_bound(entries, r0, r1, left, right, mass, factor, tail):
    # x is the relative weight of the branch carrying 15.
    best = (0, 0, 0)
    for x, y in [(x, 100) for x in range(35, 101, 5)]+[(100, y) for y in range(35, 100, 5)]:
        runs = []
        for s in (left, right):
            t = mass-s
            demand = s*x*r1+t*y*r0
            charges = [max(3*s*x*v, 3*t*y*u) if e == 1 else
                       factor*max(x*v, y*u) for u, v, e in entries]
            charges.sort(reverse=True)
            paid = 0
            for j, amount in enumerate(charges, 1):
                if paid+amount >= demand:
                    if amount > 100*factor*tail:
                        runs.append((j, (demand-paid)//(100*factor)))
                    break
                paid += amount
        if len(runs) == 2:
            best = max(best, (min(r[0] for r in runs), min(r[1] for r in runs), x, y))
    assert best[0] and best[1] > 0
    return best


def main():
    assert prod((3, 5, 7, 11, 13, 17, 19)) > 4*LIMIT
    primes = list(odd_primes_through(10**7))
    data = backwards(caps(primes), distant_cubic(primes))
    intercept = 1-score(data, law(3, 0), law(5, 0))
    for c5 in (F(4, 3), F(20, 19), F(1)):
        top = 1/(1/c5-F(1, 5))
        r0 = int((1-score(data, law(3, 0), law(5, c5)))*P)
        r1 = int((1-score(data, law(3, 0), law(5, top)))*P)
        a, b = all_costs(c5, intercept), all_costs(top, intercept)
        # Keep a conservative cutoff above the external tail.
        tail = up(F(1, 4000))
        assert tail >= up(F(32, LIMIT))
        entries = [(w, b[m][0], e) for m, (w, e) in a.items()
                   if m != 15 and max(w, b[m][0]) > tail]
        print("cap5", c5, "retained", len(entries), "reserves", r0, r1, flush=True)
        totals = []
        mixed = []
        for r in range(1, 10):
            factor = 36*3**r
            mass = factor//2 + (18 if r < 9 else 0)
            low, high = mass-factor//3, factor//3
            assert (high-low) % 6 == 0
            inc = (high-low)//6
            bounds = [lower_bound(entries, r0, r1, low+i*inc, low+(i+1)*inc,
                                  mass, factor, tail) for i in range(6)]
            count = min(v[0] for v in bounds)+1   # include 15
            print("pure", r, "nonpure", count, "total", r+count,
                  "others by interval", [v[0] for v in bounds],
                  "min gap", min(v[1] for v in bounds),
                  "weights", [(v[2], v[3]) for v in bounds], flush=True)
            totals.append(count+r)
            mixed.append(count)
        print("min total", min(totals), "min nonpure", min(mixed), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
