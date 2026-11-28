"""Finite rational root certificates and analytic endpoint constants for four inner ranks."""
from fractions import Fraction as Q

import sympy as sp

from check_paired_edge import rows, transformed


def bisect_interval(coefficients, bound, sign_right):
    lo, hi = bound
    if lo == hi:
        return
    mid = (lo+hi)/2
    value = coefficients[0]
    denominator_power = 1
    for coefficient in coefficients[1:]:
        denominator_power *= mid.denominator
        value = value*mid.numerator + coefficient*denominator_power
    if value == 0:
        bound[:] = [mid, mid]
    elif (value > 0) == (sign_right > 0):
        bound[1] = mid
    else:
        bound[0] = mid


def check_adjacent(old, new):
    old_coefficients, old_bounds = old
    new_coefficients, new_bounds = new
    expected = []
    for i, bound in enumerate(new_bounds):
        expected.append((new_coefficients, bound, (-1)**(len(new_bounds)-1-i)))
        if i < len(old_bounds):
            expected.append((old_coefficients, old_bounds[i], (-1)**(len(old_bounds)-1-i)))
    for left, right in zip(expected, expected[1:]):
        for _ in range(512):
            if left[1][1] < right[1][0]:
                break
            if left[1][1] == right[1][0] and (left[1][0] < left[1][1] or right[1][0] < right[1][1]):
                break
            bisect_interval(*left)
            bisect_interval(*right)
        else:
            raise AssertionError("Adjacent roots did not separate")


def check_finite():
    x = sp.Symbol("x")
    triangle = rows(160)
    previous = None
    previous_all = None
    for n in range(5, 161):
        row = transformed(triangle[n], triangle)
        reciprocal = sp.Poly.from_list(row[1:], x, domain=sp.ZZ)
        intervals = reciprocal.intervals(fast=True)
        assert len(intervals) == n-1 and all(hi <= 0 and mult == 1 for (_, hi), mult in intervals)
        all_bounds = [[Q(int(lo.p), int(lo.q)), Q(int(hi.p), int(hi.q))] for (lo, hi), _ in intervals]
        current_all = row[1:], all_bounds
        if previous_all is not None:
            check_adjacent(previous_all, current_all)
        previous_all = current_all
        inside = sum(1 for (lo, hi), _ in intervals if -20000 <= lo and hi <= -1
                     and (lo < hi or -20000 < lo < -1))
        assert inside >= (n+1)//4-1
        four = []
        for (lo, hi), _ in intervals[:4]:
            if lo != hi:
                upper_sign = sp.sign(reciprocal.eval(hi))
                assert upper_sign and sp.sign(reciprocal.eval(lo)) == -upper_sign
                for _ in range(15):
                    mid = (lo+hi)/2
                    sign = sp.sign(reciprocal.eval(mid))
                    if sign == 0:
                        lo = hi = mid
                        break
                    if sign == upper_sign:
                        hi = mid
                    else:
                        lo = mid
            four.append((-hi, -lo))
        if previous:
            assert all(new[0] > old[1] for old, new in zip(previous, four))
            assert all(left[0] > right[1] for left, right in zip(previous, four[1:]))
        previous = four
    print("All four genuine inner ranks and all adjacent comparisons certified through rank 160.")
    print("The fixed bulk interval contains the claimed quarter-row count through rank 160.")
    print("All consecutive rows from 5 through 160 strictly interlace over their entire real root sets.")


def check_tail_numbers():
    # Rational logarithm bounds via log(q)=2 atanh((q-1)/(q+1)).
    def log_bounds(q):
        t = Q(q-1, q+1)
        low = 2*sum(t**(2*j+1)/(2*j+1) for j in range(60))
        return low, low + 2*t**121/(121*(1-t*t))
    lows, highs = [0, Q(1)], [0, Q(1)]
    for k in range(2, 7):
        lo, hi = log_bounds(k)
        lows.append((k-1)/hi)
        highs.append((k-1)/lo)
    for k in range(1, 6):
        assert highs[k]/lows[k+1] < Q(891, 1000)
        if k <= 4:
            assert highs[k]/lows[k+1] < Q(871, 1000)
    for k in range(1, 5):
        assert highs[k]*highs[k+2]/lows[k+1]**2 < Q(978, 1000)
        if k <= 3:
            assert highs[k]*highs[k+2]/lows[k+1]**2 < Q(967, 1000)
    assert 6*129*Q(891,1000)**129 < Q(1, 2000)
    u = Q(978, 1000)**129
    lower = Q(967, 1000)**129
    for a in (Q(96, 100), Q(109, 100), Q(14, 10)):
        main_error = (1+a)/1000
        lower_error = Q(1001, 1000)*lower/(a-lower)
        second = Q(1001, 1000)*u*a*a
        def offsets_from(p):
            return (p+1)*a**p*u**(p-1)/(1-a*u)**2
        if a == Q(96, 100):
            assert main_error+lower_error+offsets_from(3) < Q(29, 1000)
        elif a == Q(109, 100):
            assert main_error+lower_error+second+offsets_from(4) < Q(84, 1000)
        else:
            assert main_error+lower_error+second+offsets_from(3) < Q(165, 1000)
    assert Q(14, 10)*u < Q(96, 100)
    assert Q(109, 100)*Q(871, 1000) < Q(96, 100)
    assert Q(109, 100)*u < Q(48, 100)
    # On the initial unit-disk patch, the smallest admissible degree for each
    # midpoint gives its worst curvature.  All comparisons here are rational.
    low_g, high_g = [0, Q(1)], [0, Q(1)]
    for k in range(2, 33):
        low_log, high_log = log_bounds(k)
        low_g.append((k-1)/high_log)
        high_g.append((k-1)/low_log)
    for i in range(2, 32):
        n = 160
        while (23*(i-1))**2*n >= 100*(n+1)**2:
            n += 1
        upper_q = high_g[i-1]*high_g[i+1]/low_g[i]**2
        assert (n+1)*(1-upper_q) > Q(9, 4)
    print("Rational logarithm enclosures and the fixed-rank cutoff constants verified.")


if __name__ == "__main__":
    check_tail_numbers()
    check_finite()
