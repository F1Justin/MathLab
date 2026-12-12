"""Integer/rational verification of the root-sign cones in ../ordered-cones.md.

This program is independent of the optimizer. All LPs are outer bounds.
Their stored nonnegative linear combinations must give a strict contradiction.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, ceil
from functools import lru_cache
import hashlib
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")


def max_reciprocal(j):
    """Two elementary zero-free ranges, in the mark b = -t/j!."""
    assert j >= 5
    x = F(17, 20)
    d = 1-x
    a = [sum(x**k/factorial(k) for k in range(1, i+1))-1 for i in range(5)]
    assert (a[4] > F(13,20)*x**5*(1+x/6/(1-x/7)))
    c2 = F(9,50)
    assert 0 < c2 <= a[2]+d*d and d*c2 <= a[3]-d*a[2]
    assert d*a[4] < c2*a[3] and d<c2
    rho = F(347,500)
    assert sum(rho**k/factorial(k) for k in range(1,5)) > 1
    c = F(j-1,j)
    y = rho/c
    assert y < F(7,8)
    assert y/2/(1-y/3) < 1
    return min(F(20,13), j*rho**j/(c**(j-1)*(1-y/(j+1))))


def positive_remainder(A,B):
    """Positive rescaling of minus the polynomial remainder of A by B."""
    A=list(A)
    assert B[-1] > 0
    while len(A) >= len(B):
        q=A[-1]
        A=[v*B[-1] for v in A]
        for h,v in enumerate(reversed(B)):
            A[-1-h]-=q*v
        while A and A[-1]==0:A.pop()
        g=gcd(*A)
        if g>1:A=[v//g for v in A]
    return [-v for v in A]


def prefix(j,K):
    rows=[[1]]
    for n in range(1,K+1):
        p=[0]*(n//j+1)
        for h in range(1,n+1):
            for r,c in enumerate(rows[n-h]):
                p[r+(h>=j)]+=comb(n,h)*c
        assert all(c>0 for c in p)
        rows.append(p)
    for m in range(K-j+1):
        for e in range(1,j+1):
            A,B=rows[m+e],rows[m]
            assert len(A)-len(B) in (0,1)
            while len(B)>1:
                A,B=B,positive_remainder(A,B)
                assert len(B)+1==len(A) and B[-1]>0


@lru_cache(maxsize=32)
def coefficients(j,K,R):
    assert 0<R<j+1
    P=[R**i/factorial(i) for i in range(j)]
    Q=[F(1)]
    for i in range(1,K+3):
        Q.append(Q[-1]*R/(j+i))
    tail=[F(0)]*len(Q)
    tail[-1]=Q[-1]/(1-R/(j+len(Q)))
    for i in range(len(Q)-2,-1,-1):
        tail[i]=Q[i]+tail[i+1]
    assert tail[1]<1
    A=F(ceil(10**5*sum(P)/(1-tail[1])),10**5)
    return P,Q,tail,A


def children(pattern,j):
    """At most one change in the next j entries, at distance >=j from the last."""
    sign = pattern[-1] if pattern else 1
    run=0
    for v in reversed([1]*j+pattern):
        if v!=sign:break
        run+=1
    for k in range(max(0,j-run),j+1):
        yield pattern+[sign]*k+[-sign]*(j-k)


def system(j,K,R,lo,hi,pattern,goal,exact=True):
    """Bounded box, then sparse inequalities sum(a_i x_i) >= rhs."""
    assert 0<=lo<hi and len(pattern)<=K-j and goal in (1,2)
    P,Q,tail,A=coefficients(j,K,R)
    L,H=lo/R**j,hi/R**j
    assert H*A < 1
    if not exact:
        L,H,R,A=map(float,(L,H,R,A))
        P,Q,tail=([float(x) for x in v] for v in (P,Q,tail))
    sign=[0]+[1]*j+pattern+[0]*(K-j-len(pattern))
    levels=2 if sign[2*j-1]<0 else 1
    box=[]
    index={}
    for d in range(levels+1):
        for i in range(max(1,d*j),K+1):
            B=A**d
            index[d,i]=len(box)
            box.append((0 if sign[i]>0 else -B, 0 if sign[i]<0 else B))
    rows=[]
    def ge(coeff,rhs=0):
        rows.append(({index[d,i]:v for (d,i),v in coeff.items() if i},rhs))
    def band(coeff,err):
        ge(coeff,-err)
        ge({i:-v for i,v in coeff.items()},-err)
    for s in (-1,1):
        ge({(0,i):s for i in range(1,j)},s)
    for d in range(1,levels+1):
        for i in range(d*j,K+1):
            s=sign[i]
            if s:
                ge({(d-1,i):s,(d,i):-s*L})
                ge({(d-1,i):-s,(d,i):s*H})
            else:
                band({(d-1,i):1,(d,i):-(L+H)/2},(H-L)*A**d/2)
        for i in range((d-1)*j,K-j+1):
            v={(d-1,i):-1}
            v.update({(d-1,i+a):P[a] for a in range(1,j)})
            v.update({(d,i+j+a):-Q[a] for a in range(K-i-j+1)})
            band(v,A**d*tail[K-i-j+1])
    cost={}
    for a in range(1,j-1):
        if goal==1: c=P[1+a]
        else: c=sum(P[a+k]/R**(k-1) for k in range(1,j-a))
        cost[0,a]=-c
    if goal==2:cost[0,j-2]+=1/(2*R*H)
    err=2*A*tail[K-j+2]
    for i in range(j,K+1):
        v=Q[i-j+1]
        cost[1,i]=v
        if sign[i]<0:cost[1,i]+=v/(i+1)
        if sign[i]==0:err+=v*A/(i+1)
    neg={k:-v for k,v in cost.items()}
    ge({**neg,(0,j-1):-1/H},-err)
    if levels==2:
        # Nonpositive sign of the discarded (2,2j-1) entry.
        neg=neg.copy()
        for a in range(1,j):
            neg[1,j-1+a]-=P[a]
        for a in range(1,K-2*j+2):
            neg[2,2*j-1+a]=Q[a]
        ge(neg,-err-A**2*tail[K-2*j+2])
    return box,rows


def gap(box,rows,proof):
    # Each row has a nonnegative integer multiplier. A positive deficit
    # against the maximum over the whole box proves infeasibility.
    assert len(proof)%2==0
    w=[F(0)]*len(box)
    rhs=F(0)
    for k,t in zip(proof[::2],proof[1::2]):
        assert type(k) is int and type(t) is int and 0<=k<len(rows) and t>0
        v,b=rows[k]
        rhs+=b*t
        for i,c in v.items():w[i]+=t*c
    return rhs-sum(x*(b if x>=0 else a) for x,(a,b) in zip(w,box))


def replay(path):
    obj=json.loads(Path(path).read_text())
    j,K=obj["j"],obj["K"]
    assert type(j) is int and type(K) is int and j>=5 and K>=2*j
    prefix(j,K)
    top=max_reciprocal(j)
    count=0
    def replay_tree(tree,lo,hi,pattern,goal,R):
        nonlocal count
        if isinstance(tree,dict):
            if 'mark' in tree:
                mid=F(tree['mark'])
                assert lo<mid<hi
                replay_tree(tree['a'],lo,mid,pattern,goal,R)
                replay_tree(tree['b'],mid,hi,pattern,goal,R)
            elif 'scale' in tree:
                replay_tree(tree['node'],lo,hi,pattern,goal,F(tree['scale']))
            else:
                assert len(pattern)+j<=K-j
                branches=list(children(pattern,j))
                assert len(tree['sign'])==len(branches)
                for p,node in zip(branches,tree['sign']):
                    replay_tree(node,lo,hi,p,goal,R)
        else:
            assert R is not None
            box,rows=system(j,K,R,lo,hi,pattern,goal)
            assert gap(box,rows,tree)>0,(j,lo,hi,pattern,goal)
            count+=1
    for g in (1,2):
        replay_tree(obj[str(g)],F(0),top,[],g,None)
    print(json.dumps(dict(j=j,K=K,prefix_through_start=K-j,max_reciprocal=str(top),
                          strict_contradictions=count,sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest())),flush=True)
    return j


if __name__=='__main__':
    requested = list(map(int,sys.argv[1:])) if sys.argv[1:] else list(range(5,17))
    folder = Path(__file__).resolve().parent
    for j in requested:
        assert replay(folder/f'cone-{j}.json')==j
    print(json.dumps({"verified_cutoffs":requested}),flush=True)
