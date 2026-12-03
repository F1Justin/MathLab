#!/usr/bin/env python3
"""Exact all-rank certificates for decorated heights 4 through 17.

Python standard library only. Polynomials are reconstructed independently of
SymPy. Rational Bernstein subdivision certifies infinitely many ranks via
nonnegative powers of m = n-H-3. The two smaller allowed ranks are checked at
all Jacobi nodes by a Sturm root count and rational interval evaluation.
"""
from fractions import Fraction as F
from math import comb
import argparse
import json

if not __debug__:
    raise SystemExit("Run without -O: assertions are part of this exact verifier.")

# Bivariate power polynomials in (n,x), represented sparsely.
def tidy(p): return {k:F(v) for k,v in p.items() if v}
def add(*ps):
    q={}
    for p in ps:
        for k,v in p.items():q[k]=q.get(k,0)+v
    return tidy(q)
def scale(p,a):return tidy({k:v*a for k,v in p.items()})
def mul(p,q):
    o={}
    for (i,j),a in p.items():
        for (k,l),b in q.items():o[i+k,j+l]=o.get((i+k,j+l),0)+a*b
    return tidy(o)
def prod(ps):
    o=ONE
    for p in ps:o=mul(o,p)
    return o
def div_x(p):
    assert all(j>=1 for i,j in p)
    return {(i,j-1):v for (i,j),v in p.items()}
ONE={(0,0):F(1)};X={(0,1):F(1)};N={(1,0):F(1)}
def nc(a):return add(N,scale(ONE,a))
Y=scale(add(mul(X,X),scale(ONE,-1)),F(1,4))

def all_numerators(H):
    A=[ONE,X];W=[{},ONE]
    for j in range(1,H):
        A.append(scale(add(scale(mul(X,A[j]),2*j+3),scale(A[j-1],-j)),F(1,j+3)))
        W.append(add(mul(mul(add(scale(N,2),scale(ONE,3-2*j)),X),W[j]),
                     scale(mul(mul(nc(3-j),nc(1-j)),W[j-1]),-1)))
    D=prod(nc(-k) for k in range(1,H))
    vv=[{}]+[mul(W[j],prod(nc(-k) for k in range(j,H))) for j in range(1,H+1)]
    q0=add(*(div_x(mul(A[j],vv[j])) for j in range(1,H+1)))
    c1=add(*(div_x(mul(add(A[j],scale(mul(X,A[j-1]),-1)),vv[j])) for j in range(2,H+1)))
    c2=add(*(div_x(mul(add(A[j],scale(mul(A[2],A[j-2]),-1)),vv[j])) for j in range(3,H+1)))
    c12=add(*(div_x(mul(add(A[j],scale(mul(X,A[j-1]),-1),scale(mul(Y,A[j-2]),-1)),vv[j])) for j in range(3,H+1)))
    ad=mul(add(scale(N,2),ONE),prod(nc(-k) for k in range(2,H)))
    qs=[q0,add(scale(D,H-1),c1),add(scale(D,H-1),scale(mul(ad,A[2]),H-2),c1,c2),
        add(scale(add(D,mul(ad,Y)),H-2),c12)]
    assert all(all(j%2==0 for i,j in q) for q in qs)
    return [{(i,j//2):v for (i,j),v in q.items()} for q in qs]

def shifted_coefficients(q,n0):
    degree=max(i for i,j in q); degree_s=max(j for i,j in q)
    rows=[[F(0)]*(degree_s+1) for _ in range(degree+1)]
    for (i,j),v in q.items():
        for k in range(i+1):rows[k][j]+=v*comb(i,k)*n0**(i-k)
    return [trim(row) for row in rows]
def bernstein(a):
    d=len(a)-1
    return [sum((a[i]*F(comb(k,i),comb(d,i)) for i in range(k+1)),F(0)) for k in range(d+1)]
def split_half(b):
    rows=[b]
    while len(rows[-1])>1:rows.append([(q+r)/2 for q,r in zip(rows[-1],rows[-1][1:])])
    return [r[0] for r in rows],[r[-1] for r in reversed(rows)]
def certify_positive(b,depth=0):
    if min(b)>0:return depth,min(b),1
    assert b[0]>0 and b[-1]>0, ('endpoint',depth,b[0],b[-1])
    assert depth<20, ('subdivision limit',depth)
    l,r=split_half(b);a=certify_positive(l,depth+1);c=certify_positive(r,depth+1)
    return max(a[0],c[0]),min(a[1],c[1]),a[2]+c[2]

# Univariate exact polynomial / Sturm / interval routines.
def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0:p.pop()
    return p

def uadd(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,c in enumerate(a):out[i]+=c
    for i,c in enumerate(b):out[i]+=c
    return trim(out)
def uscale(a,c):return trim([x*c for x in a])
def ux(a):return [F(0)]+a

def remainder(a,b):
    a=trim(a);b=trim(b)
    while len(a)>=len(b) and any(a):
        z=a[-1]/b[-1];k=len(a)-len(b)
        for i,c in enumerate(b):a[i+k]-=z*c
        a=trim(a)
    return a

def val(a,x):
    out=F(0)
    for c in reversed(a):out=out*x+c
    return out

def sturm(p):
    q=trim([i*p[i] for i in range(1,len(p))]);seq=[p,q]
    while len(q)>1:
        r=uscale(remainder(seq[-2],q),-1)
        assert any(r), 'Jacobi polynomial should be square-free'
        r=uscale(r,1/abs(r[-1]));seq.append(r);q=r
    return seq

def variation(seq,x):
    vs=[val(p,x) for p in seq];sg=[1 if v>0 else -1 for v in vs if v]
    return sum(a!=b for a,b in zip(sg,sg[1:]))

def interval(a,lo,hi):
    l=u=F(0)
    for c in reversed(a):
        z=[l*lo,l*hi,u*lo,u*hi];l=min(z)+c;u=max(z)+c
    return l,u

def jacobi_squared(n):
    a=[F(1)];b=[F(0),F(1)]
    for j in range(1,n):a,b=b,uscale(uadd(uscale(ux(b),2*j+3),uscale(a,-j)),F(1,j+3))
    assert all(c==0 for k,c in enumerate(b) if k%2!=n%2)
    return b[n%2::2]

def fixed_rank(qs,n):
    numerators=[]
    for q in qs:
        row=[F(0)]*(1+max(j for i,j in q))
        for (i,j),v in q.items():row[j]+=v*n**i
        numerators.append(trim(row))
    p=jacobi_squared(n);seq=sturm(p)
    assert val(p,F(0))!=0 and val(p,F(1))!=0
    def visit(lo,hi,vl,vh,depth=0):
        count=vl-vh
        if not count:return 0,depth
        if count==1 and all(interval(q,lo,hi)[0]>0 for q in numerators):return 1,depth
        assert depth<64, 'node isolation limit'
        mid=(lo+hi)/2
        assert val(p,mid)!=0, 'unexpected rational Jacobi node; bisect at another rational'
        vm=variation(seq,mid)
        a,ad=visit(lo,mid,vl,vm,depth+1);b,bd=visit(mid,hi,vm,vh,depth+1)
        return a+b,max(ad,bd)
    count,depth=visit(F(0),F(1),variation(seq,F(0)),variation(seq,F(1)))
    assert count==n//2
    return {'n':n,'positive_nodes':count,'maximum_bisection_depth':depth}

def verify(height):
    qs=all_numerators(height);summaries=[]
    for group,q in enumerate(qs):
        rows=shifted_coefficients(q,height+3)
        certs=[certify_positive(bernstein(a)) for a in rows]
        summaries.append({'group':group,'m_coefficients':len(rows),
                          'maximum_bernstein_depth':max(c[0] for c in certs),
                          'bernstein_intervals':sum(c[2] for c in certs),
                          'smallest_bernstein_coefficient':str(min(c[1] for c in certs))})
    base=[fixed_rank(qs,height+i) for i in [1,2]]
    return {'height':height,'all_ranks_from':height+3,'groups':summaries,'base_ranks':base}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-height',type=int,default=17)
    args=parser.parse_args()
    results=[]
    for h in range(4,args.max_height+1):
        result=verify(h);results.append(result)
        print(json.dumps(result,sort_keys=True),flush=True)
    print(json.dumps({'verified_heights':[4,args.max_height],
                      'all_nonnegative_weights':True,'all_admissible_ranks':True,
                      'group_polynomials':4*len(results),
                      'rank_power_coefficient_polynomials':sum(g['m_coefficients'] for r in results for g in r['groups']),
                      'base_rank_node_checks':sum(b['positive_nodes'] for r in results for b in r['base_ranks'])},sort_keys=True))
