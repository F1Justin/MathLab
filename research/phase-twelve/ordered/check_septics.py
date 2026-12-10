"""Certify the full degree-seven strip of ordered partition rows."""

import argparse
from fractions import Fraction
import json
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-eleven" / "ordered"))
from check_sextics import check_row, positive_on_interval, probe

START = 96
DEGREE = 7


def analytic():
    start, end = Fraction(41, 250), Fraction(1, 5)
    high = [max(1 + (2-k)*start, 1 + (2-k)*end) for k in range(DEGREE+1)]
    low = [min(1 + (2-k)*start, 1 + (2-k)*end) for k in range(DEGREE+1)]
    mu, epsilon, scale = Fraction(1, 125), Fraction(1, 100_000), 480
    constants = [comb(k, 2) * (Fraction(17, 20) * (k+1))**2 for k in range(DEGREE)]
    debit = [epsilon, 2*mu/scale + epsilon*high[1]]
    debit += [k*k*mu*high[k]**(k-1)/scale + constants[k]*high[k]**(k-2)/scale**2
              + epsilon*high[k]**k for k in range(2, DEGREE)]
    credit = [epsilon*z**k for k, z in enumerate(high)]
    credit[7] = high[7]**7 / 250
    probes = [(Fraction(51, 20), -1), (Fraction(19, 5), 1), (Fraction(27, 4), -1),
              (Fraction(16), 1), (Fraction(68), -1)]
    for y, sign in probes:
        degree = 6 if sign < 0 else 7
        loss = sum(y**k / factorial(k) * (credit[k] if sign*(-1)**k < 0 else debit[k])
                   for k in range(degree+1))
        coefficients = [sign*c for c in probe(y, degree)]
        coefficients[0] -= loss
        for index in range(16):
            left = start + (end-start)*index/16
            right = left + (end-start)/16
            if not positive_on_interval(coefficients, left, right):
                raise ArithmeticError(f"probe {y}, segment {index}, debit {float(loss)}")

    relative = 1 - epsilon - 36*mu/START - constants[6]/START**2
    if not relative > Fraction(7, 8):
        raise ArithmeticError("relative sixth coefficient")
    factor = Fraction(251, 250)
    ratio = Fraction(6, 7) * (1+epsilon)*factor / relative**2
    ratio *= high[5]**5 * high[7]**7 / high[6]**12
    extreme = Fraction(7, 2) * relative * high[6]**6 / (factor * high[7]**7)
    if not ratio < Fraction(1, 4) or not extreme > 68:
        raise ArithmeticError("last three terms")
    if not low[4]**4-debit[4] > Fraction(1, 10) or not high[3]**3+credit[3] < 1:
        raise ArithmeticError("lower terms at the extreme")
    if not high[1]+credit[1] < 2 or not Fraction(68, 240)-Fraction(1, 6)-Fraction(2, 68**2)>0:
        raise ArithmeticError("extreme sign")
    print(json.dumps({"probes": [str(y) for y, _ in probes], "segments_per_probe": 16,
                      "analytic_from_cutoff": START, "top_ratio_upper": float(ratio),
                      "extreme_probe_lower": float(extreme)}), flush=True)


def finite():
    maximum = (DEGREE+1) * (START-1) - 1
    binomials = [[1]]
    for n in range(1, maximum+1):
        previous = binomials[-1]
        binomials.append([1, *(a+b for a, b in zip(previous, previous[1:])), 1])
    count = 0
    for cutoff in range(5, START):
        rows = [[1]]
        for size in range(1, (DEGREE+1)*cutoff):
            row = [0] * (1 + size//cutoff)
            for length in range(1, size+1):
                factor = binomials[size][length]
                shift = int(length >= cutoff)
                for k, coefficient in enumerate(rows[size-length], shift):
                    row[k] += factor * coefficient
            rows.append(row)
            if size >= DEGREE*cutoff:
                if len(row) != DEGREE+1 or min(row) <= 0 or check_row(row) != DEGREE:
                    raise ArithmeticError(f"finite row cutoff {cutoff}, size {size}")
                count += 1
    print(json.dumps({"finite_rows": count, "maximum_finite_rank": maximum,
                      "negative_simple_roots_per_row": DEGREE}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analytic-only", action="store_true")
    arguments = parser.parse_args()
    analytic()
    if not arguments.analytic_only:
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
        from compute_guard import require_worker
        require_worker()
        finite()
