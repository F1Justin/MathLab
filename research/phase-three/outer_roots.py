"""Uniform certificate for the twelve largest-modulus roots at thresholds 5--8.

Run with python-flint 0.9.0 and NumPy. With no arguments all four
thresholds run. Floating-point arithmetic only proposes rational test radii.
"""
import argparse
from fractions import Fraction
import gzip
import json
from math import factorial, pi, sin
from pathlib import Path

from flint import arb, arb_poly, ctx

RANK = 12
DEGREE = 32
PRECISION = 192


def ball(q):
    return arb(q.numerator) / q.denominator


def coefficient_rows(j, base):
    """Reciprocal coefficients as polynomials in y = base/m, for each n mod j."""
    limit = j * DEGREE + j - 1
    scale = arb(j + 1) / base
    small = [arb(1)]
    for n in range(1, limit + 1):
        terms = (small[n-h] * scale**h / factorial(h-1)
                 for h in range(1, min(n, j-1) + 1))
        small.append(sum(terms) / n)
    excess = arb_poly([0] + [base * scale**h * factorial(j) / factorial(j+h)
                             for h in range(1, limit + 1)])
    columns = [arb_poly(small)]
    for i in range(1, limit + 1):
        columns.append((columns[-1] * excess).truncate(limit+1) * (arb(1)/i))
    falling = [arb_poly([1])]
    for h in range(limit + DEGREE):
        falling.append(falling[-1] * arb_poly([1, -arb(h)/base]))
    for s in range(j):
        row = []
        for ell in range(DEGREE + 1):
            d = s + j * ell
            terms = ((falling[ell+i] * columns[i][d]).left_shift(d-i)
                     for i in range(d+1))
            row.append(sum(terms, arb_poly([])))
        yield s, row


def graeffe(coefficients):
    """Coefficients of F(sqrt(z)) F(-sqrt(z)), before parameter evaluation."""
    result = []
    size = len(coefficients)
    for h in range(size):
        v = coefficients[h]**2 * (-1)**h
        for i in range(max(0, 2*h-size+1), h):
            v += coefficients[i] * coefficients[2*h-i] * (2*(-1)**i)
        result.append(v)
    return result


def propose_radii(j, s, midpoint):
    """Pick one point of large relative signed value in each sampled lobe."""
    import numpy as np
    scaled = np.array([float(c * arb(32)**(j*i)) for i, c in enumerate(midpoint)])
    exponents = j * np.arange(len(scaled))
    denominator = 5
    last = 0
    radii = []
    for k in range(1, RANK+1):
        estimate = pi * (k + s/j) / sin(pi/j)
        proposals = []
        for numerator in range(last+1, int(denominator*(estimate+15))+1):
            x = numerator / denominator
            terms = scaled * (x/32)**exponents
            score = (-1)**k * (sum(terms[::2]) - sum(terms[1::2])) / sum(terms)
            if score > 0:
                proposals.append((score, numerator))
            elif proposals:
                break
        if not proposals:
            return []
        last = max(proposals)[1]
        radii.append(Fraction(last, denominator))
    return radii


def certify_slab(j, s, levels, lo, hi, proposed=None):
    box = ball(lo).union(ball(hi))
    row = levels[0]
    values = [p(box) for p in row]
    if any(not c > 0 for c in values):
        return False
    if proposed is None:
        proposed = propose_radii(j, s, [p(ball((lo+hi)/2)) for p in row])
    if len(proposed) != RANK or any(a >= b for a,b in zip([0]+proposed,proposed)):
        return False
    for k, x in enumerate(proposed, 1):
        v = ball(x)**j
        ratio = v * values[-1] / values[-2]
        if not ratio < 1:
            return False
        error = values[-1] * v**DEGREE * ratio / (1-ratio)
        signed = arb_poly([])
        for p in reversed(row):
            signed = signed * (-v) + p
        if not (-1)**k * signed(box) > error:
            return False

    # All signs and the disk test use the same scale. Here v is the last radius.
    radius = v
    for level in levels:
        magnitudes = [abs(p(box)) * radius**i for i, p in enumerate(level)]
        others = magnitudes[:RANK] + magnitudes[RANK+1:]
        if magnitudes[RANK] > sum(others) + error:
            return proposed
        error *= 2 * sum(magnitudes) + error
        radius *= radius
    return False


def cell(index):
    if type(index) is not int or index < 1:
        raise ValueError("Dyadic cell index must be a positive integer")
    den = 1 << (index.bit_length()-1)
    return Fraction(index-den, den), Fraction(index-den+1, den)


def certify(j, stored=None):
    ctx.prec = PRECISION
    base = 2000 // j
    counts = []
    cells = []
    if stored is not None and len(stored) != j:
        raise ValueError(f"Expected {j} residue classes")
    for s, row in coefficient_rows(j, base):
        levels = [row]
        for _ in range(3):
            levels.append(graeffe(levels[-1]))
        accepted = []
        if stored is not None:
            next_left = Fraction(0)
            for index, numerators in stored[s]:
                lo,hi = cell(index)
                radii = [Fraction(k,5) for k in numerators]
                if lo != next_left or not certify_slab(j,s,levels,lo,hi,radii):
                    raise ArithmeticError((j,s,index))
                next_left = hi
            if next_left != 1:
                raise ValueError("Incomplete dyadic cover")
            counts.append(len(stored[s]))
            continue
        pending = [1]
        while pending:
            index = pending.pop()
            lo, hi = cell(index)
            points = certify_slab(j, s, levels, lo, hi)
            if points:
                accepted.append([index,[int(5*x) for x in points]])
            elif hi-lo <= Fraction(1, 16384):
                raise ArithmeticError((j, s, lo, hi))
            else:
                pending.extend([2*index+1,2*index])
        counts.append(len(accepted))
        cells.append(accepted)
    print(f"j={j}, m≥{base}, {RANK} outer simple negative roots; slabs by residue {counts}",
          flush=True)
    return cells


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("threshold", nargs="?", type=int, choices=range(5, 9))
    files = parser.add_mutually_exclusive_group()
    files.add_argument("--write-certificate", type=Path)
    files.add_argument("--replay", type=Path)
    args = parser.parse_args()
    saved = json.loads(gzip.decompress(args.replay.read_bytes())) if args.replay else None
    generated = {}
    for threshold in ([args.threshold] if args.threshold else range(5, 9)):
        generated[threshold] = certify(threshold, saved[str(threshold)] if saved is not None else None)
    if args.write_certificate:
        data = json.dumps(generated,separators=(',',':')).encode()
        args.write_certificate.write_bytes(gzip.compress(data,mtime=0))
