"""Integer checks of the starting rows and algebra in ordinary-new.md.
The induction, sharp Fourier comparison and saddle arguments are analytic.
"""
from math import comb
from fractions import Fraction as Q
import json

if not __debug__:
    raise RuntimeError('Enable assertions')

def rows(j, w, N):
    P = [[1]]
    for n in range(N):
        A = [0]*((n+1)//j+1)
        for s in range(n+1):
            for i, a in enumerate(P[n-s]):
                A[i+(s+1 >= j)] += comb(n,s)*a*(1 if s+1 >= j else w[s+1])
        P.append(A)
    return P

def evaluate(p, x):
    a = Q(0)
    for c in reversed(p):
        a = a*x+c
    return a

def sign(s):
    assert s
    return '+' if s > 0 else '-'

p = rows(3, [0,1,1], 8)
assert p[3:] == [[4,1],[10,5],[26,26],[76,117,10],[232,540,105],[764,2445,931]]
assert [Q(-u[0],u[1]) for u in p[3:6]] == [-4,-2,-1]
assert evaluate(p[6],-1) == -31
print(json.dumps({"threshold":3,"first_nonconstant":3,"rows":p[3:],"P6(-1)":-31}))
for n, xs in [(6, [-5,-1,Q(-1,2)]), (7, [-3,-1,Q(-2,5)])]:
    values = [[evaluate(p[k],x) for k in (n,n+1)] for x in xs]
    assert [''.join(map(sign,r)) for r in values] == ['-+','--','+-']
    print(json.dumps({"rows":[n,n+1],"arguments":list(map(str,xs)),
                      "values":[list(map(str,r)) for r in values]}))

# Check the Vandermonde identity for the insertion and derivative sums.
for n in range(1,33):
    for r in range(1,n+1):
        for k in range(n-r+1):
            assert sum(comb(i,k)*comb(n-i-1,r-1)
                       for i in range(k,n-r+1)) == comb(n,k+r)
print(json.dumps({"Vandermonde":"1 <= r <= n <= 32, 0 <= k <= n-r"}))
