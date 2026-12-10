"""Verify rational probe bounds and the finite complement for ordered sextics."""
from fractions import Fraction as Q
import json
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-ten" / "ordered"))
from check_small_ordered_quartics import check_row, ordered_rows


def probe(y, degree):
    # Each summand is (-y)^k (1+(2-k)u)^k / k!.
    coefficients = [Q(0)] * (degree + 1)
    for k in range(degree + 1):
        for i in range(k + 1):
            coefficients[i] += (-y)**k * comb(k, i) * (2-k)**i / factorial(k)
    return coefficients


def positive_on_interval(coefficients, left, right):
    degree = len(coefficients) - 1
    transformed = [sum(coefficients[k] * comb(k, i) * left**(k-i) * (right-left)**i
                       for k in range(i, degree + 1)) for i in range(degree + 1)]
    return all(sum(transformed[i] * Q(comb(j, i), comb(degree, i))
                   for i in range(j + 1)) > 0 for j in range(degree + 1))


def main():
    start, end = Q(19, 100), Q(1, 4)
    tested = []
    for y, degree, sign, margin in [(Q(19, 8), 6, -1, Q(1, 200)),
                                     (Q(7, 2), 5, 1, Q(1, 50)),
                                     (Q(7), 6, -1, Q(2, 5)),
                                     (Q(24), 5, 1, Q(80))]:
        coefficients = [sign * c for c in probe(y, degree)]
        coefficients[0] -= margin
        for index in range(8):
            left = start + (end - start) * index / 8
            right = left + (end - start) / 8
            if not positive_on_interval(coefficients, left, right):
                raise ArithmeticError(f"probe {y}, segment {index}")
        tested.append(str(y))

    mu, eps, M = Q(1, 40), Q(1, 100000), 128
    high = [Q(1), Q(5, 4), Q(1), Q(81, 100), Q(62, 100), Q(43, 100), Q(24, 100)]
    cheap = [Q(0), Q(0), Q(3, 2), Q(6), Q(15), Q(100)]
    debit = [eps, 2 * mu / M + eps * high[1]]
    debit += [k*k * mu * high[k]**(k-1) / M + cheap[k] * high[k]**(k-2) / M**2
              + eps * high[k]**k for k in range(2, 6)]
    credit = [eps * bound**k for k, bound in enumerate(high)]
    credit[6] = high[6]**6 / 250
    for y, margin in [(Q(19, 8), Q(1, 200)), (Q(7), Q(2, 5))]:
        loss = sum(y**k / factorial(k) * (debit[k] if k % 2 else credit[k])
                   for k in range(7))
        if loss >= margin:
            raise ArithmeticError(f"upper debit at {y}: {loss}")
    for y, margin in [(Q(7, 2), Q(1, 50)), (Q(24), Q(80))]:
        loss = sum(y**k / factorial(k) * (credit[k] if k % 2 else debit[k])
                   for k in range(6))
        if loss >= margin:
            raise ArithmeticError(f"lower debit at {y}: {loss}")
    if not 1 - eps - 25*mu/32 - Q(100, 32**2) > Q(7, 8):
        raise ArithmeticError("relative fifth coefficient")
    ratio = Q(5, 6) * (1+eps) * Q(251, 250) * Q(8, 7)**2 * high[4]**4 * high[6]**6 / high[5]**10
    extreme = 3 * Q(7, 8) * high[5]**5 / (Q(251, 250) * high[6]**6)
    if not ratio < Q(1, 4) or not extreme > 24 or Q(3, 4)**3-debit[3] <= Q(2, 5):
        raise ArithmeticError("last two signs")

    count = 0
    for j in range(5, 32):
        rows = ordered_rows(j, 6)
        for n in range(6*j, 7*j):
            if len(rows[n]) != 7 or rows[n][0] <= 0 or check_row(rows[n]) != 6:
                raise ArithmeticError(f"finite row {(n, j)}")
            count += 1
    print(json.dumps({"probes": tested, "segments_per_probe": 8, "finite_rows": count,
                      "maximum_finite_rank": 216, "negative_simple_roots_per_row": 6}))


if __name__ == "__main__":
    main()
