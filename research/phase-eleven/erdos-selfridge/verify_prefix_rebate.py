"""Rational finite-height certificate for odd distinct covers, with a shared first digit."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
import sys

LIMIT = 15 * 10**15
PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61)
CUTS = (0, 0, 2, 4, 6, 8, 8, 12, 16, 16, 20, 20, 24, 24, 28, 28, 32)


@lru_cache(maxsize=128)
def distribution(p, height):
    # A list of probabilities, excluding the outcome T=0.
    scale = p**height
    return tuple(F((p-1)*p**(height-i-1) if i < height else 1, scale)
                 for i in range(1, height+1))


@lru_cache(maxsize=1024)
def backward(start, heights, cuts, width):
    # Exact values for 0 <= x < width, then slope and intercept of the affine tail.
    if not heights:
        return (F(0),)*(width+2)
    p, e, t = PRIMES[start], heights[0], cuts[0]
    row = backward(start+1, heights[1:], cuts[1:], width)
    slope, offset = row[-2:]
    sig = F(p**e-1, (p-1)*p**e)
    c = 1/(1-t*sig)
    if not (1 <= c <= p and 0 < t <= width):
        raise ValueError((p, e, t))
    def value(x):
        return row[x] if x < width else x*slope+offset

    vals = []
    for x in range(width):
        same = value(x)
        increase = sum(w*(value(x*i)-same) for i, w in enumerate(distribution(p, e), 2))
        kappa = 1/(1-min(x,t)*sig)
        loss = max(0, 1-c+c*sig*x)
        vals.append(same + loss + max(kappa*increase, c*increase-1+kappa/c))
    return (*vals, slope+(1+slope)*c*sig, offset+1-c)


def excess(heights, cuts=CUTS):
    h, e = max(2, heights[0]), heights[1]
    width = max(cuts[2:len(heights)])
    row = backward(2, heights[2:], cuts[2:len(heights)], width)
    def v(x):
        return row[x] if x < width else row[-2]*x+row[-1]

    sigma = F(5**e-1, 4*5**e)
    total = F(3**h+1, 2*3**h)
    cap = [total]+[F(1,3**i) for i in range(1,h+1)]
    delta = [v(i+1)-v(i) for i in range(h+1)]
    if not (v(0)==0 and 0 <= delta[0] and delta==sorted(delta)):
        raise ValueError("Nonconvex table")
    base = -(1-sigma)*total + sigma*sum(cap[3:])
    for i, mass in enumerate(cap):
        base += mass*((F(4,5)-sigma)*delta[i] +
                      sum(w*(v((i+1)*j)-v(i*j))
                          for j,w in enumerate(distribution(5,e), 2)))
    corners = []
    for first in (total-F(2,9), F(1,3)):
        mu = (first, total-first)
        for alpha in ((sigma,0), (0,sigma)):
            rebate = 0
            for l in range(2,h+1):
                tail = sum(cap[l:])
                weight = F(1,5**(l//2)) if l//2 <= e else 0
                rebate += (delta[l]-delta[l-1])*min(
                    alpha[b]*tail+weight*(cap[1]-mu[b]) for b in (0,1))
            for beta in ((0,0), (sigma/9,0), (0,sigma/9)):
                tax = sum(alpha[b]*mu[b]+beta[b] for b in (0,1))
                loss = base+(1-delta[0])*tax
                first_rebate = (1-sigma)*cap[1]-max(
                    (1-sigma-alpha[b])*mu[b]-beta[b] for b in (0,1))
                corners.append(loss-delta[1]*first_rebate-rebate)
    return max(corners)/total


def floor_log(n, p):
    exponent = 0
    while n >= p:
        n //= p
        exponent += 1
    return exponent


def verify(limit):
    if tuple(p for p in range(3,PRIMES[-1]+1,2)
             if all(p % j for j in range(2,isqrt(p)+1))) != PRIMES:
        raise ArithmeticError("Incorrect primes")
    if prod(PRIMES) <= limit:
        raise ValueError("Prime list too short")

    def certify(box):
        nonlocal count, peak
        gap = excess(box)
        if gap >= 0:
            alt = (*CUTS[:4],4,*CUTS[5:])
            gap = min(gap, excess(box,alt))
        if gap >= 0:
            return False
        peak = max(peak, gap)
        count += 1
        return True

    def visit(primes, prefix, budget):
        j = len(prefix)
        outer = prefix+tuple(1+floor_log(budget,p) for p in primes[j:])
        if certify(outer):
            return
        if j == len(primes):
            raise ArithmeticError(("unresolved profile",prefix,prod(
                p**h for p,h in zip(primes,prefix)),excess(prefix)))
        i = 1
        while budget:
            visit(primes, prefix+(i,), budget)
            budget //= primes[j]
            i += 1

    for rank in range(7,len(PRIMES)):
        primes = PRIMES[:rank]
        if prod(primes) > limit:
            break
        count, peak = 0, F(-1)
        if rank==7:
            if not certify(tuple(floor_log(limit,p) for p in primes)):
                raise ArithmeticError("Low ranks")
        else:
            visit(primes, (), limit//prod(primes))
        print(f"rank {'1-7' if rank==7 else rank}: boxes {count}, "
              f"guaranteed gap >= {int(-peak*10**9)}/10^9", flush=True)
    print("LCM strictly greater than",limit)


if __name__=="__main__":
    verify(int(sys.argv[1]) if len(sys.argv)>1 else LIMIT)

