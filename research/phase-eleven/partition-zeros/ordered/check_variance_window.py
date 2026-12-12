"""Rational checks for the residual recursion, gap products and two endpoints."""
from fractions import Fraction as Q
from math import factorial as fac, prod
from check_variance import mult


def verify(k,j,N):
    # Direct binomial expansion, independent of the derivative recurrence.
    unit=[Q(1)]+[Q(0)]*N
    T=[Q(int(l>0),fac(l)) for l in range(N+1)]
    U=[Q(fac(j),fac(j+l)) for l in range(N+1)]
    powers=[unit]
    for i in range(N):
        powers.append(mult(powers[-1],T))
    def H(p):
        weights=[Q(1)]
        for l in range(1,N+1):
            weights.append(weights[-1]*(p+l-1)/(k*l))
        return [sum(weights[i]*powers[i][l] for i in range(l+1)) for l in range(N+1)]
    d=N//j
    b=[H(k+h) for h in range(d+3)]
    assert b[0][1]**2 < b[0][0]*b[0][2]
    for h in range(1,d+2):
        p=k+h
        for l in range(1,N):
            a=b[h]
            weights=[b[h+1][l-s]/fac(s-1) for s in range(1,l+1)]
            E=sum(v/s for s,v in enumerate(weights,1))/sum(weights)
            assert a[l+1]/a[l]==(p/k+(1+1/k)*l*E)/(l+1)
            assert a[l]**2>=a[l-1]*a[l+1]
        assert (b[h][1]**2==b[h][2])==(h==1)
    C=[]
    U_power=unit
    for h in range(d+2):
        C.append(mult(b[h],U_power))
        U_power=mult(U_power,U)
    def I(m,h):
        return C[h+1][m]/C[h][m]
    def u(m,h):
        return C[h][m-1]/C[h][m]
    def a(v,h):
        return C[h][v-h*j]*prod(k+i for i in range(h))/(fac(h)*k**h*fac(j)**h)
    def R(v,h):
        return a(v,h-1)/a(v,h)
    def eta(t,h):
        return u(t+j,h-1)/u(t,h)
    for h in range(1,d):
        for m in range(N):
            assert I(m+1,h)>=I(m,h)>=I(m,h+1)
    for v in range(j,N+1):
        assert a(v,1)/a(v,0)==I(v-j,0)*prod(u(v-l,0) for l in range(j))/fac(j)
        for h in range(1,v//j+1):
            pref=Q(h+1,h)*(k+h-1)/(k+h)
            m=v-h*j
            if v+j<=N:
                assert R(v+j,h+1)/R(v,h)==pref*I(m+j,h-1)/I(m,h)
            if v<N:
                assert R(v,h)/R(v+1,h)==eta(m+1,h)
            if m>=j:
                gap=pref*I(m,h-1)/I(m-j,h)*prod(eta(t,h) for t in range(m-j+1,m+1))
                assert gap==R(v,h+1)/R(v,h)
                # Exact cancellation of the last term of the product at one step.
                if v<N:
                    shorter=prod(eta(t,h) for t in range(m+2-j,m+1))
                    assert pref*I(m+1,h-1)/I(m+1-j,h)*shorter==R(v+1,h+1)/R(v,h)
            # Normalization (2) in the bounded-shape comparison. Divide
            # out Gamma(k), h0^k, j^(1-k), rad^v as a common factor.
            rad=Q(7,11)
            h0=(1+k)*rad/k
            L=h0*k*fac(j)/(j*rad**j)
            assert a(v,h)*L**h==prod(k+i for i in range(h))*h0**h/(fac(h)*j**h)*C[h][m]*rad**(-j*h)
    # Ratio of the two consecutive exact binomial multipliers in (3).
    for l in range(1,N):
        for i in range(l+1):
            p=k+1
            def coef(m):
                return prod(p+t for t in range(m))/Q(fac(m))
            assert coef(l+1-i)/coef(l+1)-coef(l-i)/coef(l)==coef(l-i)/coef(l)*i*(p-1)/((l+1-i)*(l+p))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for k in (Q(1,101),Q(1,3),Q(1),Q(13,4),Q(120)):
        for j in (2,3,5,8):
            verify(k,j,24)
    print('H power ratios and exact log-concavity threshold through residual 24')
    print('insertion monotonicities, gap products, cancellation and normalization through row 24')
    assert -Q(1,4)+Q(1,2)*Q(1,2)**2==-Q(1,8)
    print('corner (length,shape)=(2,0): upper bound at the finite root is -1/8')
