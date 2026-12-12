"""Rational margins used for the extension across the ordered point."""
from fractions import Fraction as Q
from math import factorial


def exp_bounds(x, n=12):
    s = sum(x**i/factorial(i) for i in range(n+1))
    t = x**(n+1)/factorial(n+1)
    assert 0 < x < n+2
    return s, s+t/(1-x/(n+2))


def main():
    rho, x, L, low = map(Q, ('.69', '.7', '1.01', '.99'))
    assert exp_bounds(x, 5)[0] > 1+L > exp_bounds(rho*L)[1]
    assert 1+L < Q(3,4)*exp_bounds(Q(1))[0]
    assert 4+6*L < (2+Q(6,5))**2
    assert Q(1,4)+Q(6,5)/4 == Q(11,20)
    assert 2-Q(6,5)-Q(11,20)*Q(6,5)**2 > 0 and L/2 < 1
    print('short law, fixed-cutoff radius and cubic gap bounds verified')
    # Limits suffice because j and jb tend to infinity and every margin is strict.
    total = (exp_bounds(x)[1]-1)/x
    tail = total-1-x/2-x*x/6
    assert total < Q('1.46') and tail < Q('.017')
    assert 1-2*x/2 > Q('.25') and Q('.5')-2*x*x/6 > Q('.25')
    assert 2*tail < Q('.05') and 2*total < 3
    assert Q('.68')-Q('.05')/Q('.5') == Q('.58')
    assert (rho-Q('.5'))*Q('.29') > Q('.05')
    assert Q('.58')*Q('.25')/(4+Q('.25')) > Q('.03')
    print('growth estimates (4) and (5) verified')
    assert Q(1)/(rho*low) < Q('1.5')
    assert 1-Q('1.5')*x/2 > Q('.25')
    assert low*rho-Q('1.5')*x*x/6 > Q('.21')
    assert Q('1.5')*tail < Q('.05')
    assert Q('1.5')*(total-1) < Q('1.4')
    print('first change of sign on [99/100, 1] with independent scale verified')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
