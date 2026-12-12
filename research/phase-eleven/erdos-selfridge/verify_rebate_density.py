"""Lower bounds on the ordinary density of uncovered residues using exact rationals."""
from fractions import Fraction as F
from math import prod, isqrt
from functools import lru_cache
from verify_prefix_rebate import PRIMES, CUTS, floor_log, backward, distribution

TRIALS = (
    (0,0,2,4,4,6,8,8,12,12,16,16,18,18),
    (0,0,2,4,4,8,8,12,12,16,20,20,24,24),
    (0,0,2,4,4,8,8,12,16,16,20,20,24,24),
    (0,0,2,4,4,8,8,9,12,16,20,20,24,24),
    CUTS,
)
WINDOWS = ((15*10**15,15000),(10**15,4000))


@lru_cache(maxsize=128)
def vertices(h,e):
    s = F(5**e-1, 4*5**e)
    rem = F(1+3**h,2*3**h)
    branch = (0,0,0,1,1)
    saved = {}
    for small in (0,3):
        mass = [F(1,9)]*5
        mass[small] = rem-F(4,9)
        mu = [sum(mass[:3]),sum(mass[3:])]
        for alpha in ((s,0),(0,s)):
            later = []
            for l in range(2,h+1):
                tail = (F(1,3**(l-1))-F(1,3**h))/2
                weight = F(1,5**(l//2)) if l//2 <= e else F(0)
                later.append(min(alpha[b]*tail+weight*(F(1,3)-mu[b])
                                  for b in (0,1)))
            for target in range(5):
                area = [m*(1-s-alpha[branch[i]]-(s if i==target else 0))
                        for i,m in enumerate(mass)]
                charge = (1-s)*rem-sum(area)
                first = ((1-s)*F(4,9) -
                         max(sum(area[:3]),sum(area[3:])) - max(area))
                saved[charge, first, *later] = None
    return list(saved)


def density(heights,cuts):
    h,e = max(2, heights[0]), heights[1]
    width = max(cuts[2:len(heights)])
    row = backward(2, heights[2:], cuts[2:len(heights)], width)
    def v(x):
        return row[x] if x < width else row[-2]*x+row[-1]
    sig = F(5**e-1,4*5**e)
    total = F(3**h+1,2*3**h)
    cap = [total]+[F(1,3**i) for i in range(1,h+1)]
    delta = [v(i+1)-v(i) for i in range(h+1)]
    if not (v(0)==0 and 0 <= delta[0] and delta==sorted(delta)):
        raise ValueError("Nonconvex table")
    base = -(1-sig)*total+sig*sum(cap[3:])
    for i, mass in enumerate(cap):
        base += mass*((F(4,5)-sig)*delta[i] +
                      sum(w*(v((i+1)*j)-v(i*j))
                          for j,w in enumerate(distribution(5,e), 2)))
    prices = [1-delta[0],-delta[1]]
    prices += [delta[i-1]-delta[i] for i in range(2,h+1)]
    loss = base + max(sum(x*y for x,y in zip(prices,corner))
                      for corner in vertices(h,e))
    if loss >= 0:
        return F(0)
    return -loss*prod(1-t*F(p**a-1,(p-1)*p**a)
                      for p,a,t in zip(PRIMES[2:],heights[2:],cuts[2:]))


def verify(limit, denominator):
    if tuple(p for p in range(3,PRIMES[-1]+1,2)
             if all(p % j for j in range(2,isqrt(p)+1))) != PRIMES:
        raise ArithmeticError("Incorrect primes")
    if prod(PRIMES[:14]) <= limit:
        raise ValueError("Unsupported range")
    need = F(1,denominator)
    print("window", limit, "density strictly above", need, flush=True)

    def certify(box):
        nonlocal count, low
        for cuts in TRIALS:
            value = density(box,cuts)
            if value>need:
                low = min(low,value)
                count += 1
                return True
        return False

    def visit(primes,prefix,budget):
        j = len(prefix)
        outer = prefix+tuple(1+floor_log(budget,p) for p in primes[j:])
        if certify(outer):
            return
        if j == len(primes):
            raise ArithmeticError(("unresolved",prefix,
                                   max(density(prefix,c) for c in TRIALS)))
        i = 1
        while budget:
            visit(primes,prefix+(i,),budget)
            budget //= primes[j]
            i += 1

    for rank in range(7,14):
        primes = PRIMES[:rank]
        if prod(primes)>limit:
            break
        count,low = 0,F(1)
        if rank==7:
            if not certify(tuple(floor_log(limit,p) for p in primes)):
                raise ArithmeticError("Low ranks")
        else:
            visit(primes,(),limit//prod(primes))
        print(f"rank {'1-7' if rank==7 else rank}: {count} boxes, "
              f"density >= {int(low*10**10)}/10^10",flush=True)


if __name__=="__main__":
    for window in WINDOWS:
        verify(*window)
