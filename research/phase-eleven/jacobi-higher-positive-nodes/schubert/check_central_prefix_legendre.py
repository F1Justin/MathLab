"""Recompute the six short prefixes and the rational transfer margins."""

from fractions import Fraction as F
from math import comb


def times_r(poly, scale=1):
    return [F(0), *(scale * entry for entry in poly)]


def difference(left, right, scale=1):
    result = left.copy()
    for i, entry in enumerate(right):
        result[i] -= scale * entry
    return result


def product(left, right):
    result = [F(0)] * (len(left)+len(right)-1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


def short_prefixes():
    jacobi = [[F(1)], [F(0), F(1)]]
    chebyshev = [[F(1)], [F(0), F(2)]]
    for j in range(1, 6):
        raw = difference(times_r(jacobi[-1], 2*j+3), jacobi[-2], j)
        jacobi.append([entry/(j+3) for entry in raw])
        chebyshev.append(difference(times_r(chebyshev[-1], 2), chebyshev[-2]))
    partial_sum = [F(0)] * 13
    minima = []
    for d in range(1, 7):
        term = product(jacobi[d], chebyshev[d-1])
        assert all(entry == 0 for entry in term[::2])
        term = product(term[1:], [F(1), F(0), F(-1)])
        partial_sum = difference(partial_sum, term, -1)
        coefficients = partial_sum[:2*d+1:2]
        ordinates = [sum(coefficients[j]*F(comb(i, j), 4**j*comb(d, j))
                         for j in range(i+1)) for i in range(d+1)]
        minima.append(min(ordinates))
    return minima


def verify_transfer():
    n = 1501
    assert F(160)**2*(F(n, 2)) < F('0.001946')**2*n**4
    assert (F(n, n-5))**3 < F('1.0051')**2
    assert F('4.52')**2*(F(n, n-6))**3 < 8*F('1.60781')**2
    assert F('4.52')**2*F(2)**3 < (F(n, 2)+1)*F('0.467')**2
    assert 2-F('1.60781')-F('0.001946') > F('0.39')
    assert F('38.74')**2 < n < F('38.75')**2
    assert 4-F(24, n)-(2+F('21.6')/F('38.74')+F('0.001946')) > F('1.42')
    assert 195*(33*F('38.75')+29)/n**2 < F('0.114')
    assert F(n, n-148)**3 < F('1.17')**2
    for height, amplitude in [(86, '1.17'), (149, '2.83'), (750, '5.4')]:
        assert F('0.39')*height > F(304, 15)*F(amplitude)+F('0.114')
    assert F('0.39')*844 > 329

    for t, c, h_factor, constant in [
        (F(1,3), '2.52', 87, 197),
        (F(1,6), '1.89', 66, 148),
        (F(1,20), '1.61', 56, 127),
        (F(1,25), '1.58', 55, 124),
    ]:
        c = F(c)
        assert 1/(1-t)**3 < (1+c*t)**2
        assert 34*c+F('1.164') < h_factor
        assert F('77.4')*c+F('1.4') < constant
    assert 516**2 < 2*(4500*F('0.082'))**2
    assert F('2.83')*13*F(11, 4)*62/4500 < F('1.4')
    assert F(696,4500) < 1
    assert (87*F('3052.25')+197*1499)/4500 < F('180.6')
    assert 4*(66*11+148) < 4500
    assert 4*(56*17+127) < 4500
    assert 4*(55*18+124) < 4500
    assert F(19**2+(87-63)*19, 8)-F('76.9') > F((55*19+124)*87,4500)
    assert F(1,8) > F(55,4500)
    assert F(19,8) > F(55*19+124,4500)
    assert F(2*19+87-63,8) > F(55*87,4500)


def main():
    minima = short_prefixes()
    assert minima == [F(3,4), F(1,2), F(27,32), F(3,4), F(1257,1280), F(29,32)]
    verify_transfer()
    print("Bernstein minima for D=1 through 6:", ", ".join(map(str, minima)))
    print("Exact comparisons passed for the reflected prefix and the rank-4500 transfer.")


if __name__ == "__main__":
    main()
