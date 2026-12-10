"""Exact Bernstein verification of the bounded three-column edge band."""

from fractions import Fraction as Q
from math import comb, factorial
import json


ORDER = 24
BANDS = (
    ("3.5", "3.9", 0, -1),
    ("3.9", "4.875", -1, 0),
    ("4.875", "5.25", -2, 1),
    ("5.25", "7.25", 0, 1),
    ("7.25", "8.75", 1, 0),
    ("8.75", "9", 0, -1),
)


def polynomial(k, a, b):
    values = [Q(a if k == 0 else 0)]
    for j in range(1, ORDER+1):
        denominator = factorial(j)*factorial(j-1)*(j+k)*(j+k+1)
        values.append(Q((-1)**j*(a+b*(k+2*j)), denominator))
    return values


def bernstein_lower(poly, lo, hi):
    n = len(poly)-1
    shifted = [(hi-lo)**k*sum(poly[j]*comb(j, k)*lo**(j-k) for j in range(k, n+1))
               for k in range(n+1)]
    return min(sum(shifted[k]*Q(comb(j, k), comb(n, k)) for k in range(j+1))
               for j in range(n+1))


def main():
    w_max = Q(81, 4)
    j = ORDER+1
    assert w_max * Q(2*j+7, (j+1)*(j+2)*(2*j+5)) < Q(1, 2)
    tail = 2*(2*j+5)*w_max**j/Q(factorial(j)*factorial(j+1))
    for left, right, a, b in BANDS:
        lo, hi = Q(left)**2/4, Q(right)**2/4
        lower = min(bernstein_lower(polynomial(k, a, b), lo, hi) for k in range(4))
        assert lower > tail, (left, right, a, b, lower)
        # Downward rational rounding for compact output.
        minimum = (10**7*(lower-tail)) // 1
        assert minimum > 0
        print(json.dumps({"angle": [left, right], "functional": [a, b],
                          "groups": [0, 1, 2, 3], "order": ORDER,
                          "margin_lower": str(Q(minimum, 10**7))}), flush=True)


if __name__ == "__main__":
    main()
