"""Exact finite-series checks for the common radius and the full-shift difference."""
from fractions import Fraction as Q
from math import comb, factorial, prod


def mult(a,b):
    return [sum(a[k]*b[i-k] for k in range(i+1)) for i in range(len(a))]


def check(N,j,kappa):
    # Series T counts all nonempty blocks. Compute coefficient paths separately.
    T=[Q(int(i>0),factorial(i)) for i in range(N+1)]
    U=[Q(factorial(j),factorial(i+j)) for i in range(N+1)]
    u=[Q(1)]+[Q(0)]*N
    rows=[u]
    for n in range(1,N+1):
        a=[Q(0)]*(N+1)
        for size in range(1,n+1):
            # From (kappa-F)G'=kappa F'G in the original coordinate.
            weight=Q(n-size+kappa*size,n*kappa*factorial(size))
            for l in range((n-size)//j+1):
                a[l+int(size>=j)]+=weight*rows[n-size][l]
        rows.append(a)
    def H_power(p):
        power=u
        row=[Q(0)]*(N+1)
        b=Q(1)
        for i in range(N+1):
            row=[t+b*v for t,v in zip(row,power)]
            power=mult(power,T)
            b*=(p+i)/((i+1)*kappa)
        return row
    extra=mult(H_power(1),U)
    C=H_power(kappa)
    U_power=u
    for k in range(N//j+1):
        assert C==mult(H_power(kappa+k),U_power)
        for v in range(k*j,N+1):
            coef=sum(a*comb(l,k) for l,a in enumerate(rows[v]) if l>=k)
            b=prod(kappa+i for i in range(k))/(factorial(k)*kappa**k*factorial(j)**k)
            assert coef==C[v-k*j]*b
        C=mult(C,extra)
        U_power=mult(U_power,U)
    for k in range(1,N//j+1):
        p=kappa+k
        def pref(h):
            return prod(kappa+i for i in range(h))/Q(factorial(h))
        for i in range(-k,N//j-k+1):
            lhs=pref(k+i+1)*pref(k)/(pref(k+i)*pref(k+1))
            assert lhs==(1+i/p)/(1+Q(i,k+1))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for a in (Q(1,3),Q(1),Q(9,2),Q(179)):
        for j in (2,3,5,9):
            check(18,j,a)
    print('translated Gamma coefficients, extra-factor convolution and full-shift ratios exact through row 18')
