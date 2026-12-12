"""Rational replay of variable-coefficient backward histories."""
from fractions import Fraction as F
from math import ceil, factorial, lcm
from functools import lru_cache
import hashlib
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")


def max_reciprocal(j,u,v):
    assert j>=4 and 0<=u<=v<=1
    # Select a rational test point near the double-positive-root radius.
    lo,hi=F(0),F(1)
    for _ in range(14):
        w=(lo+hi)/2
        if sum(w**h*u**(h-1)/factorial(h) for h in range(1,j))>=1:hi=w
        else:lo=w
    x=hi*j/(j-1)
    X=sum(x**h*u**(h-1)/factorial(h) for h in range(1,j))
    assert X>1 and v*x<j+1
    Q=1+v*x/(j+1)/(1-v*x/(j+2))
    return F(ceil(10**7*x**j*Q/(X-1)),10**7)


@lru_cache(maxsize=128)
def coefficients(j,K,M,R,u,v):
    assert 0<R<j+1 and M>K>=2*j
    P=[F(1)]+[R**i/factorial(i) for i in range(1,j)]
    Q=[F(1)]
    for i in range(1,K+3):
        Q.append(Q[-1]*R/(j+i))
    tail=[F(0)]*len(Q)
    tail[-1]=Q[-1]/(1-R/(j+len(Q)))
    for i in range(len(Q)-2,-1,-1):
        tail[i]=Q[i]+tail[i+1]
    # bound the excess after cancelling the first long correction
    loss=sum(tail[2:])/(j+1)+tail[-1]*R/(j+len(Q)-R)/(j+1)
    A0=1+sum(P[h]*v**(h-1) for h in range(1,j))
    A1=A0+R/(j+1)*(1+P[j-1]*v**(j-2))
    if loss>=1:return None
    A=min(A1/(1-loss), A0/(1-tail[1]) if tail[1]<1 else A1/(1-loss))
    A=F(ceil(10**4*A),10**4)
    # only entries at a retained backward distance <=K
    r=F(1,4) if 2*u<=1<=2*v else max(u*(1-u),v*(1-v))
    g=[F(1)]*(K+2)
    for h in range(2,K+2):
        d=M-K
        g[h]=g[h-1]*(1+r*(h-1)/((d+u)*(d+1+u*(h-1))))
    Plo=[F(1)]+[P[h]*u**(h-1) for h in range(1,j)]
    Phi=[F(1)]+[P[h]*min(1,v**(h-1)*g[h]) for h in range(1,j)]
    Qlo=[Q[l]*u**l for l in range(K-j+2)]
    Qhi=[Q[l]*min(g[j],v**l*g[j+l]) for l in range(K-j+2)]
    return Plo,Phi,Qlo,Qhi,tail,A,g[j]


def children(pattern,j):
    sign=pattern[-1] if pattern else 1
    run=0
    for v in reversed([1]*j+pattern):
        if v!=sign:break
        run+=1
    for k in range(max(0,j-run),j+1):
        yield pattern+[sign]*k+[-sign]*(j-k)


def system(j,K,M,R,u,v,lo,hi,pattern,goal,exact=True,template=None):
    assert 0<=lo<hi and len(pattern)<=K-j and goal in (1,2)
    P,p,Q,q,tail,A,G=coefficients(j,K,M,R,u,v)
    L,H=lo/R**j,hi/R**j
    assert H*A<1
    if not exact:
        L,H,R,A,G=map(float,(L,H,R,A,G))
        P,p,Q,q,tail=([float(x) for x in w] for w in (P,p,Q,q,tail))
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
        if template is not None:
            return interval({k:(b,b) for k,b in coeff.items()},-rhs)
        rows.append(({index[d,i]:w for (d,i),w in coeff.items() if i},rhs))
    def interval(coeff,errors=0,swap=None):
        if template is not None:
            terms=[(index[d,i],i,a*A**d,b*A**d) for (d,i),(a,b) in coeff.items() if i]
            assert all(a<=b for _,_,a,b in terms)
            template.append((swap,terms,-errors))
            return
        # A linear form with interval coefficients may be >= -errors.
        vs={}
        for (d,i),(a,b) in coeff.items():
            if sign[i]>0:vs[d,i]=b
            elif sign[i]<0:vs[d,i]=a
            else:
                vs[d,i]=(a+b)/2
                errors+=(b-a)*A**d/2
        ge(vs,-errors)
    for s in (-1,1):
        ge({(0,i):s for i in range(1,j)},s)
    for d in range(1,levels+1):
        for i in range(d*j,K+1):
            s=sign[i]
            if template is not None:
                # For a positive V the first row is U - L V >= 0.
                # With negative or unassigned sign, -U occurs first.
                interval({(d-1,i):(1,1),(d,i):(-H,-L)},swap=(i,1))
                interval({(d-1,i):(-1,-1),(d,i):(L,H)},swap=(i,-1))
            elif s:
                ge({(d-1,i):s,(d,i):-s*L})
                ge({(d-1,i):-s,(d,i):s*H})
            else:
                for s in (-1,1):
                    ge({(d-1,i):s,(d,i):-s*(L+H)/2},-(H-L)*A**d/2)
        for i in range((d-1)*j,K-j+1):
            c={(d-1,i):(-F(1),-F(1))} if exact else {(d-1,i):(-1.,-1.)}
            c.update({(d-1,i+h):(P[h],p[h]) for h in range(1,j)})
            c.update({(d,i+j+l):(-q[l],-Q[l]) for l in range(K-i-j+1)})
            err=G*A**d*tail[K-i-j+1]
            interval(c,err)
            interval({k:(-b,-a) for k,(a,b) in c.items()},err)
    cost={}
    for h in range(1,j-1):
        t=p[1+h] if goal==1 else sum(p[h+k]/R**(k-1) for k in range(1,j-h))
        if goal==2 and h==j-2:t-=1/(2*R*H)
        cost[0,h]=(t,t)
    err=2*A*G*tail[K-j+2]
    for i in range(j,K+1):
        k=i-j+1
        cost[1,i]=(-q[k]*(1+F(1,i+1)) if exact else -q[k]*(1+1/(i+1)),-Q[k])
    interval({**cost,(0,j-1):(-1/H,-1/H)},err)
    if levels==2:
        for h in range(1,j):
            i=j-1+h
            a,b=cost[1,i]
            cost[1,i]=(a-p[h],b-P[h])
        for l in range(1,K-2*j+2):
            cost[2,2*j-1+l]=(Q[l],q[l])
        interval(cost,err+G*A**2*tail[K-2*j+2])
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


@lru_cache(maxsize=4)
def compiled(j,K,M,R,u,v,lo,hi,second):
    # The distances and the presence of the second level determine
    # the list of interval rows before their weak signs are applied.
    data=[]
    mask=[-1]*(j-1) if second else []
    box,_=system(j,K,M,R,u,v,lo,hi,mask,1,template=data)
    # Normalize each column at level d by its absolute bound A^d,
    # then clear denominators once. A factor of two allows midpoints.
    den=1
    for _,terms,rhs in data:
        den=lcm(den,rhs.denominator)
        for _,_,a,b in terms:den=lcm(den,a.denominator,b.denominator)
    def integer(z):
        return z.numerator*(den//z.denominator)
    out=[]
    for swap,terms,rhs in data:
        out.append((swap,[(k,i,integer(a),integer(b)) for k,i,a,b in terms],
                    2*integer(rhs)))
    return len(box),out


def exact_gap(j,K,M,R,u,v,lo,hi,pattern,proof):
    assert len(proof)%2==0 and len(pattern)<=K-j
    sign=[0]+[1]*j+pattern+[0]*(K-j-len(pattern))
    n,rows=compiled(j,K,M,R,u,v,lo,hi,sign[2*j-1]<0)
    coeff=[0]*n
    signs=[0]*n
    target=0
    for k,t in zip(proof[::2],proof[1::2]):
        assert type(k) is int and type(t) is int and 0<=k<len(rows) and t>0
        swap,terms,rhs=rows[k]
        if swap and sign[swap[0]]<=0:
            _,terms,rhs=rows[k+swap[1]]
        target+=rhs*t
        for col,i,a,b in terms:
            s=sign[i]
            signs[col]=s
            if s>0:coeff[col]+=2*b*t
            elif s<0:coeff[col]+=2*a*t
            else:
                coeff[col]+=(a+b)*t
                target-=(b-a)*t
    return target-sum(abs(x) for x,s in zip(coeff,signs) if s*x>=0)


def replay(path,j):
    raw=Path(path).read_bytes()
    pieces=json.loads(raw)
    end=F(0)
    count=0
    for obj in pieces:
        K,M=obj["K"],obj["M"]
        u,v=F(obj["u"]),F(obj["v"])
        assert obj["j"]==j and type(j) is int and j>=4
        assert type(K) is int and type(M) is int and 2*j<=K<M==j*8
        assert u==end and u<v<=1
        end=v
        def node(t,lo,hi,pattern,R):
            nonlocal count
            if isinstance(t,dict):
                if 'mark' in t:
                    mid=F(t['mark'])
                    assert lo<mid<hi
                    node(t['a'],lo,mid,pattern,R)
                    node(t['b'],mid,hi,pattern,R)
                elif 'scale' in t:
                    node(t['node'],lo,hi,pattern,F(t['scale']))
                else:
                    branches=list(children(pattern,j))
                    assert len(t['sign'])==len(branches)
                    for p,z in zip(branches,t['sign']):
                        node(z,lo,hi,p,R)
            else:
                assert R is not None and isinstance(t,list)
                args=j,K,M,R,u,v,lo,hi,pattern
                if '--direct' in sys.argv:
                    assert gap(*system(*args,1),t)>0,args
                else:
                    assert exact_gap(*args,t)>0,args
                count+=1
        node(obj['1'],F(0),max_reciprocal(j,u,v),[],None)
    assert end==1
    print(json.dumps(dict(j=j,first_old_index=8*j,shape_segments=len(pieces),
                          strict_contradictions=count,
                          sha256=hashlib.sha256(raw).hexdigest())),flush=True)


if __name__=='__main__':
    if not [c for c in sys.argv[1:] if c!='--direct']:
        raise SystemExit('Pass the cutoffs, e.g. 4 5')
    for j in (int(c) for c in sys.argv[1:] if c!='--direct'):
        replay(Path(__file__).with_name(f'gamma-{j}.json'),j)
