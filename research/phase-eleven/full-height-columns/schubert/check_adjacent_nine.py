"""Exact certificates for consecutive Schubert rows. No packages required."""
from functools import lru_cache
from itertools import combinations
from math import comb, factorial

def groups(H):
    # Replace h_i (working from right to left) by min(h_i,h_{i+1}-1).
    for k in range(1,H+1):
        for h in combinations(range(1,H+1),k):
            yield h,tuple(s for s in combinations(range(1,h[-1]+1),k)
                          if all(i<=a for i,a in zip(s,h)))


def plus(a,b,t=1):
    out=a+[0]*max(0,len(b)-len(a))
    for i,c in enumerate(b):
        out[i]+=t*c
    return out

def prod(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        if v:
            for j,w in enumerate(b):
                out[i+j]+=v*w
    return out

def positive(v):
    """Strict on (0,1). Endpoints may vanish. Use d! times Bernstein coefficients."""
    d=len(v)-1
    b=[factorial(i)*factorial(d-i)*sum(v[j]*comb(d-j,i-j) for j in range(i+1)) for i in range(d+1)]
    def check(a,k):
        if min(a)>=0:
            return any(a)
        if k>22 or a[0]<0 or a[-1]<0:
            return False
        left,right=[],[]
        for s in range(d,-1,-1):
            left.append(a[0]<<s)
            right.append(a[-1]<<s)
            a=[i+j for i,j in zip(a,a[1:])]
        if left[-1]<=0:
            return False
        return check(left,k+1) and check(right[::-1],k+1)
    return check(b,0)

def region(v,L,D=1):
    # Compute D^d v((L+(D-L)y)/D).
    d=len(v)-1
    return [sum(v[j]*comb(j,i)*L**(j-i)*D**(d-j) for j in range(i,d+1))*(D-L)**i for i in range(d+1)]

def low(H,N):
    p=[[1],[0,4]]
    for j in range(1,N):
        q=plus([0]+[4*(2*j+3)*a for a in p[j]],p[j-1],-16*j)
        assert all(c%(j+3)==0 for c in q)
        p.append([c//(j+3) for c in q])
    @lru_cache(maxsize=None)
    def cut(n,S):
        v=p[n]
        for i,j in enumerate(S):
            v=plus(v,prod(cut(j,S[:i]),p[n-j]),-1)
        return v
    count=0
    shifted=0
    for h,masks in groups(H):
        for n in range(h[-1]+1,N):
            def row(m):
                u=[]
                for s in masks:
                    u=plus(u,cut(m,s))
                return u
            r0,r1=row(n),row(n+1)
            m=n+1-n%2
            D=max(3,m*m//4)
            odd=r0 if m==n else r1
            for vv in (p[m],odd):
                assert not any(vv[::2])
                w=[(-1)**(m//2)*a*D**(m//2-i) for i,a in enumerate(vv[1::2])]
                assert positive(w) and sum(w)>0,(h,n,"odd")
            R=plus(prod(p[n+1],r0),prod(p[n],r1),-1)
            assert not any(R[::2])
            v=R[1::2]
            for i in range(1,len(v)):
                v[i]+=v[i-1]
            assert v.pop()==0
            if not positive(v):
                shifted+=1
                assert positive(region(v,1,D)),(h,n,"shifted R")
            count+=1
    assert count==sum(2**min(n-1,H)-1 for n in range(2,N))
    print("ranks",2,N-1,"group/rank pairs",count,"using shifted interval",shifted,flush=True)

# Integer polynomials with keys (degree in x, degree in n-N).
class Poly(dict):
    def __init__(self,a):
        if isinstance(a,int):
            a={(0,0):a}
        super().__init__({k:v for k,v in a.items() if v})

    def __add__(self,b):
        c=dict(self)
        for k,v in Poly(b).items():
            c[k]=c.get(k,0)+v
        return Poly(c)
    __radd__=__add__

    def __neg__(self):
        return Poly({k:-v for k,v in self.items()})

    def __sub__(self,b):
        return self+(-b)

    def __mul__(self,b):
        b=Poly(b)
        c={}
        for (i,j),v in self.items():
            for (k,l),w in b.items():
                key=(i+k,j+l)
                c[key]=c.get(key,0)+v*w
        return Poly(c)
    __rmul__=__mul__

    def __pow__(self,i):
        v=Poly(1)
        for _ in range(i):
            v=v*self
        return v

def high(H,N):
    x=Poly({(1,0):1})
    n=N+Poly({(0,1):1})
    p=[Poly(1),4*x]
    for j in range(1,H):
        v=4*(2*j+3)*x*p[j]-16*j*p[j-1]
        assert all(c%(j+3)==0 for c in v.values())
        p.append(Poly({k:c//(j+3) for k,c in v.items()}))
    def cut(m,S):
        v=p[m]
        for i,j in enumerate(S):
            v=v-cut(j,S[:i])*p[m-j]
        return v
    def back(u,v):
        a=[Poly(u),Poly(v)]
        for j in range(1,H):
            w=(2*n+3-2*j)*x*a[j]-(n+3-j)*a[j-1]
            a=[t*(n-j) for t in a]+[w]
        return a
    e=back(1,0)
    f=back(0,1)
    D=4*n*n
    a=1+(D-16)*x
    b=D*(1+x)
    basis={}
    def check(v,parity):
        assert all(i%2==parity for i,j in v)
        d=max(i//2 for i,j in v)
        w=Poly(0)
        for i in range(d+1):
            if (d,i) not in basis:
                basis[d,i]=a**i*b**(d-i)
            w=w+basis[d,i]*Poly({(0,k):c for (l,k),c in v.items() if l==2*i+parity})
        # Check each coefficient of (n-N)^j as a polynomial in t>=0.
        if w.get((0,0),0)<=0 or w.get((d,0),0)<=0:
            return ("ends",w.get((0,0),0),w.get((d,0),0))
        for j in sorted({l for i,l in w}):
            r=[w.get((i,j),0) for i in range(d+1)]
            if min(r)<0:
                v=[0]*(d+1)
                for i,c in enumerate(r):
                    for k in range(d-i+1):
                        v[i+k]+=c*comb(d-i,k)*(-1)**k
                if not positive(v):
                    return ("mid",j)
        return None

    @lru_cache(maxsize=None)
    def parts(S):
        A=B=C=Poly(0)
        for i,j in enumerate(S):
            u=4**(H-j)*cut(j,S[:i])
            A=A+u*((n+3)*e[j-1]-(2*n+3)*x*e[j])
            B=B+u*((n+3)*f[j-1]-(2*n+3)*x*f[j]+n*e[j])
            C=C+u*n*f[j]
        return A,B,C
    tested=0
    for h,masks in groups(H):
        A=B=C=Poly(0)
        for S in masks:
            a0,b0,c0=parts(S)
            A,B,C=A+a0,B+b0,C+c0
        a_err=check(C,1)
        d_err=check(4*A*C-B*B,0)
        assert a_err is None and d_err is None,(h,a_err,d_err)
        tested+=1
    assert tested==2**H-1
    print("all n >=",N,"quadratic forms",tested,flush=True)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    low(9,64)
    high(9,64)
