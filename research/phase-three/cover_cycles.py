"""Construct the CRT optimizer and check its exact missed count. No dependencies."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod


def formula(factors):
    k = len(factors)
    bell = [1]
    for h in range(1,k+1):
        bell.append(-sum(comb(h-1,s-1)*bell[h-s] for s in range(1,h+1)))
    weights = [sum(Fraction(1,p**e) for e in range(1,a+1)) for p,a in factors]
    return sum(bell[h]*sum(prod(xs) for xs in combinations(weights,h))
               for h in range(k+1))


def cycles(factors):
    k = len(factors)
    if any(p<k or (p==k and a>1) for p,a in factors):
        raise ValueError("First-digit obstruction forbids an exclusive choice")
    for exps in product(*(range(a+1) for p,a in factors)):
        indices = [i for i,e in enumerate(exps) if e]
        if not indices:
            continue
        r,d = 0,1
        for i,j in zip(indices,indices[1:]+indices[:1]):
            p = factors[i][0]
            e = exps[i]
            pe = p**e
            digit_word = k*((p**(e-1)-1)//(p-1)) + j*p**(e-1)
            r += d*((digit_word-r)*pow(d,-1,pe) % pe)
            d *= pe
        yield d,r


def exhaustive_three_primes(p,q,r):
    # Translate pure planes to zero. Moving a mixed class with a forbidden
    # fixed coordinate into the surviving box can only enlarge its coverage.
    points = list(product(range(1,p),range(1,q),range(1,r)))
    lines = []
    for i,j in combinations(range(3),2):
        masks = {}
        for bit,v in enumerate(points):
            key = (v[i],v[j])
            masks[key] = masks.get(key,0) | (1<<bit)
        lines.append(masks.values())
    most = max((a|b|c).bit_count() for a,b,c in product(*lines))
    return max(0,len(points)-most-1)  # final modulus can remove one point


def check(factors):
    n = prod(p**e for p,e in factors)
    rows = list(cycles(factors))
    assert len({d for d,r in rows}) == prod(e+1 for p,e in factors)-1
    for (d,r),(e,s) in combinations(rows,2):
        g = gcd(d,e)
        assert g==1 or (r-s)%g
    covered = bytearray(n)
    for d,r in rows:
        covered[r::d] = bytes([1])*(n//d)
    missed = covered.count(0)
    assert missed == n*formula(factors)
    print(f"N={n}, {len(rows)} classes, optimum missed={missed}")


if __name__ == "__main__":
    assert exhaustive_three_primes(3,5,7) == 35  # all 2,304 choices of the three lines
    for factorization in [[(3,1),(5,1),(7,1)],[(3,6),(5,2)],[(5,1),(7,1),(11,1),(13,1),(17,1)],
                          [(5,2),(7,2),(11,1),(13,1)],[(2,1),(3,3)]]:
        check(factorization)
