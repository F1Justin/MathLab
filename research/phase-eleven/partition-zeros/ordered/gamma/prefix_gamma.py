"""Consecutive Gamma rows on the full unit interval, by integer resultants."""
from hashlib import sha256
from math import comb, factorial
import json
import sys
import flint
from flint import fmpz, fmpz_poly as Poly

if not __debug__:
    raise RuntimeError("Assertions required")


def rows(j,a,last):
    # n! [z^n] (1-X_a - y z^j U_j(a z))^(-a) / a, n>=1.
    J=factorial(j)
    x=Poly([0,1])
    p=[None]
    for n in range(1,last+1):
        A=Poly([a**(n-1)]) if n<j else x*(J*a**(n-j))
        for h in range(1,n):
            r=comb(n-1,h)+a*comb(n-1,h-1)
            if h<j:A+=p[n-h]*(r*a**(h-1))
            else:A+=(x*p[n-h])*(r*J*a**(h-j))
        assert A.degree()==n//j
        p.append(A)
    return p


def interpolate(vals):
    d=len(vals)-1
    first=[]
    while vals:
        first.append(vals[0])
        vals=[v-u for u,v in zip(vals,vals[1:])]
    r=Poly([first[d]])
    f=fmpz(1)
    for i in reversed(range(d)):
        f*=i+1
        r=r*Poly([-i,1])+f*first[i]
    assert f==factorial(d)
    return r


def check(j,M):
    assert M>j>=4
    deg={}
    for n in range(j,M):
        d,e=n//j,(n+1)//j
        deg[n]=e*(n-1)+d*n-(j-1)*d*e
    vals={n:[] for n in deg}
    for a in range(max(deg.values())+2):
        p=rows(j,a,M)
        for n,D in deg.items():
            if a<=D+1:vals[n].append(p[n].resultant(p[n+1]))
    digest=sha256()
    for n,D in deg.items():
        poly=interpolate(vals[n][:-1])
        assert poly(D+1)==factorial(D)*vals[n][-1],(j,n,D)
        f=[fmpz(factorial(i)) for i in range(D+1)]
        # Scaled coefficients of (1+u)^D poly(u/(1+u)).
        q=Poly([poly[i]*f[D-i] for i in range(D+1)])*Poly([f[-1]//v for v in f])
        sign=1 if q[0]>0 else -1
        assert all(sign*q[i]>0 for i in range(D+1)),(j,n,D)
        digest.update((' '.join(str(q[i]) for i in range(D+1))+'\n').encode())
    print(json.dumps(dict(j=j,through=M,max_degree=max(deg.values()),
                          scaled_sha256=digest.hexdigest())),flush=True)


if __name__=='__main__':
    if not sys.argv[1:]:
        raise SystemExit('Pass cutoff,8 pairs, e.g. 4,8 5,8')
    print("python-flint",flint.__version__, flush=True)
    for entry in sys.argv[1:]:
        j,mul=map(int,entry.split(','))
        check(j,j*mul)
