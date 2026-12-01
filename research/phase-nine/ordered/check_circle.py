"""Rebuild the limit from labelled partitions and independent circular placements."""
from itertools import combinations
from math import comb, factorial
import json

def block_sizes(n, active=()):
    if not n:
        yield active
        return
    yield from block_sizes(n-1, active+(1,))
    for a in range(len(active)):
        yield from block_sizes(n-1, active[:a]+(active[a]+1,)+active[a+1:])

def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    rows=0
    for n in range(1,10):
        parts=list(block_sizes(n))
        for j in range(2,n+2):
            seen=[0]*(1+n//j)
            for sizes in parts:
                k=sum(v>=j for v in sizes)
                b=len(sizes)
                assert n-b >= (j-1)*k
                if n-b == (j-1)*k:
                    seen[k] += factorial(b-1)*factorial(j)**k
            for k,v in enumerate(seen):
                m=n-(j-1)*k
                c=n*comb(m,k)//m
                starts=sum(all((a-b)%n>=j and (b-a)%n>=j for a,b in combinations(s,2))
                           for s in combinations(range(n),k))
                assert m*c==n*comb(m,k) and starts==c and v==factorial(n-1)*c
            rows+=1
    m,j=18429,9
    d=m//j
    exponent=1+2*d*((2*d-1).bit_length()+m*(1+2*(m-1).bit_length())+(m-1).bit_length())
    assert exponent==2339008645
    return dict(enumerated_rows=rows,n_max=9,window_end=m,threshold=j,shape_bound_exponent=exponent)

if __name__=='__main__':
    print(json.dumps(verify(),indent=2))
