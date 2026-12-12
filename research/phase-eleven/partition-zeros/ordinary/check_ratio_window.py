"""Rational margins of the coefficient-ratio proof, including the two opposite tails."""
from fractions import Fraction as Q
from math import factorial


def exp_bounds(x, n=21):
    p = sum(x**i/factorial(i) for i in range(n+1))
    return p, p+x**(n+1)/factorial(n+1)/(1-x/(n+2))


def check():
    # Isolating intervals and the dominance of the lower alternating sum.
    assert (Q(10,11)+Q(11,800))/(1-Q(11,800)) < 1
    assert Q(11,10)*Q(2,3) < 1
    assert Q(11,10)**2*Q(2,3) == Q(121,150) < 1-Q(33,800)
    print('root isolation and opposite-tail comparison verified')
    assert exp_bounds(Q(1))[1] < 3
    assert exp_bounds(Q(4))[1] < 64
    assert Q(4,3)*4*Q(3,4)**16 < 1
    assert 1/(1-Q(1,16))**2 < 2
    # N >= 2j implies j >= 16(1+R), with R > 4.
    j = Q(80)
    assert j-1-j/4-Q(1,4) >= 2*j/3
    assert j+j/4+Q(1,4) <= 4*j/3
    assert 2*(Q(13,4)/(1-Q(1,4)/j))**2 < 25
    assert Q(128,27) > Q(9,2)
    assert Q(15,16)*exp_bounds(Q(9,2))[0] > 80 > Q(3,2)*26
    assert Q(8,39) > Q(1,5)
    assert Q(8,39) == Q(2,3)/Q(13,4)
    print('coefficient bounds and ratios verified')
    R=Q(8)
    rhs=Q(3,2)*(1+5*(1+R))
    assert rhs < 80
    assert 2*exp_bounds(R/2)[0]/(5*3) > 3*R/4
    assert Q(15,16)*exp_bounds(3*R/4)[0] > rhs
    assert Q(1,2)-1/(2*(1+R))-1/R > 0
    assert Q(3,4)-5/(1+5*(1+R)) > 0
    print('two exponential bounds at log(2N) = 8 and derivative margins verified')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
