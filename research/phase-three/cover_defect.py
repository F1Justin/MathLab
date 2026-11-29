"""Ternary-tower covering extremizers and an exhaustive three-level lower proof."""
import argparse
from itertools import product
from math import prod


def assignment(a, q, r):
    yield [(q, 0)]
    yield [(r, 0)]
    yield [(q, 1), (r, 1)]
    for i in range(1, a+1):
        pure, point = '2'*(i-1)+'0', '2'*(i-1)+'1'
        if a==1:
            row, col = '1', '2'
        elif a==2:
            row, col = [('1','1'),('21','22')][i-1]
        elif i==1:
            row, col = '1', '1'
        elif i==2:
            row, col = '10', '21'
        else:
            row, col = '2'*(i-1)+'1', '21'+'2'*(i-3)+'0'
        for word, outer in [(pure, []), (row, [(q, 4 if a>=3 and i==2 else 3)]),
                            (col, [(r, 4 if i>=3 else 3)]), (point, [(q,2),(r,2)])]:
            yield [(3**i, int(word[::-1],3))] + outer


def check(a,q,r):
    n = 3**a
    period = n*q*r
    covered = bytearray(period)
    seen = set()
    for constraints in assignment(a,q,r):
        modulus = prod(m for m,_ in constraints)
        residue = sum(v*(modulus//m)*pow(modulus//m,-1,m) for m,v in constraints) % modulus
        assert modulus not in seen and all(residue%m == v for m,v in constraints)
        seen.add(modulus)
        covered[residue::modulus] = bytes([1])*(period//modulus)
    assert len(seen)==4*(a+1)-1
    excess = 0 if a==1 else 3 if a==2 else 4*3**(a-2)
    expected = ((n+1)//2)*q*r-n*(q+r)+(n-1)//2+excess
    assert covered.count(0)==expected
    print(f"period={period}, primes={q},{r}, height={a}, missed={expected}, excess={excess}")


def audit_prefixes(depth):
    import numpy as np
    n=3**depth
    leaves=np.arange(n)
    sizes=[3**i for i in range(1,depth+1)]
    choices=product(*(range(size) for size in sizes))
    profiles=np.asarray([sum((leaves%size==word).astype('int16') for size,word in zip(sizes,words))
                         for words in choices])
    mass=(n-1)//2

    def signature(mask):
        if len(mask)==1:
            return int(mask[0])
        return tuple(sorted(signature(mask[i::3]) for i in range(3)))

    representatives={}
    for profile in profiles:
        free=profile==0
        representatives.setdefault(signature(free),free)
    minimum=None
    for free in representatives.values():
        u=profiles[:,free]
        lost=mass-u.sum(axis=1)
        pure_excess=mass-(n-int(free.sum()))
        # All summands are bounded by a few hundred at the three audited depths.
        table=15*pure_excess+4*(lost[:,None]+lost[None,:])+u@u.T
        smallest=int(table.min())
        minimum=smallest if minimum is None else min(minimum,smallest)
    assert minimum==(0,3,12)[depth-1]
    print(f"depth={depth}, profiles={len(profiles)}, pure union shapes={len(representatives)}, minimum={minimum}")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-prefixes",action="store_true")
    args=parser.parse_args()
    for q,r in [(5,7),(5,11),(7,11),(11,13),(13,19)]:
        for height in (range(1,9) if (q,r)==(5,7) else range(1,5)):
            check(height,q,r)
    if args.audit_prefixes:
        for b in (1,2,3):
            audit_prefixes(b)
