"""Finite rational checks of the identities in the two rank comparisons."""
from fractions import Fraction as Q
from math import comb, factorial


def convolution(f,g):
    return [sum(f[k]*g[n-k] for k in range(n+1)) for n in range(len(f))]


def translated(j,N):
    rows=[[1]]
    for v in range(1,N+1):
        row=[0]*(1+v//j)
        for h in range(1,v+1):
            for k,val in enumerate(rows[v-h]):
                row[k+(h>=j)] += comb(v-1,h-1)*val
        rows.append(row)
    def shifted(v,k):
        return Q(sum(comb(h,k)*t for h,t in enumerate(rows[v]) if h>=k),factorial(v))
    # Independent exponential series for B, e^z-1 and the Bell numbers.
    B=[Q(int(i>=j),factorial(i)) for i in range(N+1)]
    e=[Q(int(i>0),factorial(i)) for i in range(N+1)]
    H=[Q(factorial(j),factorial(j+i)) for i in range(N+1)]
    bell=[Q(1)]
    for i in range(1,N+1):
        bell.append(sum(h*e[h]*bell[i-h] for h in range(1,i+1))/i)
    for sigma in (0,1):
        A=[a-(1-sigma)*b for a,b in zip(e,B)]
        base=[Q(1)]
        for v in range(1,N+1):
            base.append(sum(h*A[h]*base[v-h] for h in range(1,v+1))/v)
        for k in range(1+N//j):
            for v in range(N+1):
                expected=shifted(v,k) if sigma else Q(rows[v][k] if k<len(rows[v]) else 0,factorial(v))
                assert base[v]/factorial(k)==expected
            base=convolution(base,B)
    C=[bell]
    for k in range(N//j+1):
        if k:
            C.append(convolution(C[-1],H))
        for v in range(j*k,N+1):
            assert C[k][v-j*k]/(factorial(k)*factorial(j)**k)==shifted(v,k)
        for m in range(1,N+1):
            rhs=sum(C[k][m-h]/factorial(h-1) for h in range(1,m+1))
            if k:
                rhs+=k*sum(h*H[h]*C[k-1][m-h] for h in range(1,m+1))
            assert rhs==m*C[k][m]
    for n in range(2*j,N):
        D=n//j
        for i in range(1,D):
            m=n-i*j
            v0=D-i
            u=Q(3,4)
            r=Q(7,5)
            beta=r**j*u**(1-2*i)/(v0*factorial(j))
            def ref(k):
                return comb(D,k)*beta**k*u**(k*(k-1))
            for k in range(D+1):
                h=k-i
                M=n-j*k
                ratio=shifted(n,k)*ref(i)/(shifted(n,i)*ref(k))
                phi=C[k][M]/C[i][m]*r**(-j*h)*u**(-h*h)
                phi*=Q(factorial(v0-h),factorial(v0))*Q(v0)**h
                assert phi==ratio
                assert r*shifted(n+1,k)/shifted(n,k)==r*C[k][M+1]/C[k][M]


def reference():
    for q in (Q(1,2),Q(7,8),Q(99,100)):
        coeff=[Q(1)]
        for D in range(1,24):
            coeff=[a+b for a,b in zip(coeff+[0],[0]+[x*q**k for k,x in enumerate(coeff)])]
            assert coeff==[comb(D,k)*q**comb(k,2) for k in range(D+1)]
    assert Q(1000,3)>30


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for j in (2,3,4,7,9,13):
        translated(j,32)
    print('ordinary translated and original coefficients, insertions and reference ratios exact through row 32')
    reference()
    print('finite deformed reference recurrence verified')
