"""Exact checks at zero tail scale. These are finite identities, not remainder estimates."""
from fractions import Fraction as Q
from math import factorial as fac, prod


def check(j, a, nmax):
    r = Q(j, j-1)
    b = (r-1)/r**j

    def jet(k):
        return -r*Q(1, j)**k + b*r**j

    assert 1+jet(0) == jet(1) == 0 and jet(2) > 0
    assert jet(3)/jet(2) == Q(j+1, j)
    rows = [[]]
    count = 0
    for n in range(1, nmax+1):
        # Rod recurrence for (D^(-a)-1)/a with logarithmic continuation.
        row = [Q(0)]*(1+n//j)
        for h, sign, off in [(1,1,0),(j,-1,1)]:
            if h == n:
                row[off] += sign
            elif h < n:
                for k, v in enumerate(rows[n-h]):
                    row[k+off] += sign*(n-h+a*h)*v/n
        rows.append(row)
        for d in range(1+min(4, n//j)):
            for k in range(d, len(row)):
                # Independent expansion by singletons and rods.
                s = n-j*k
                direct = Q((-1)**(k-d),fac(s)*fac(k-d))*prod(a+i for i in range(1,s+k))
                assert (-1)**d*row[k]*fac(k)/fac(k-d) == direct
            L = d-(a+d)*jet(3)/(3*jet(2))
            if j == 2:
                assert n-j*L == n-2*d+(a+d)
            count += 1
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cases = sum(check(j,Q(a),60) for j in (2,3,4,7,12,23)
                for a in ('0','1/11','1/2','1','5/2','7'))
    print('zero-scale fold jets and differentiated rows verified over rationals:',cases)
