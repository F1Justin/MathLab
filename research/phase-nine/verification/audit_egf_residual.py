"""Replay the scalar EGF tape with factorial floors and a direct L² coefficient.

The input is the plain signed-integer tape written by lean/egf_residual.py.
This checker imports neither its coefficient enclosures nor its majorant.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
from fractions import Fraction
import gzip
import json
from math import ceil, comb
from pathlib import Path

from flint import fmpz_poly


SHAPE_MARK = Fraction(-60293, 125000)


def slope_envelope(n):
    slopes = sorted({Fraction(i, 32) for i in range(32, 97)}
                    | {Fraction(i, 4) for i in range(13, 41)}
                    | {Fraction(i) for i in (12, 16, 24, 32, 64)})
    starts = []
    for slope in slopes:
        x = 9 / slope
        term = Fraction(1)
        partial = Fraction(0)
        for s in range(1, 97):
            term *= x / s
            weight = 1 if s < 9 else abs(SHAPE_MARK)
            partial += s * term * weight
        tail = abs(SHAPE_MARK) * x * term / (1 - x / 97)
        starts.append(ceil(Fraction(1, 2) + partial + tail))
    assert all(a >= b for a, b in zip(starts, starts[1:]))
    lengths = [0] * len(slopes)
    position = len(slopes) - 1
    for i in range(1, n + 1):
        while position and starts[position - 1] <= i:
            position -= 1
        assert starts[position] <= i
        lengths[position] += 1
    envelope = Fraction(2)
    for slope, length in zip(slopes, lengths):
        envelope *= slope ** length
    exponent = max(0, envelope.numerator.bit_length() - envelope.denominator.bit_length())
    if envelope.numerator >= (envelope.denominator << exponent):
        exponent += 1
    assert (envelope.denominator << (exponent - 1)) <= envelope.numerator < (envelope.denominator << exponent)
    return exponent, sum(length > 0 for length in lengths)


def factorial_coefficients(n, t):
    """Exact floors of T*b_s, T*L_s and T*(L²)_s, including the signed tail."""
    derivative, long, second = [0], [0], [0]
    factorial, nine_to_s = 1, 1
    cutoff = None
    for s in range(1, n + 1):
        if cutoff is not None:
            derivative.append(-s)
            long.append(0)
            second.append(0)
            continue
        factorial *= s
        nine_to_s *= 9
        scaled = t * nine_to_s
        marked = 1 if s < 9 else SHAPE_MARK
        derivative.append(s * (scaled * marked.numerator // (factorial * marked.denominator)))
        long.append(scaled // factorial if s >= 9 else 0)
        if s >= 18:
            choices = (1 << s) - 2 * sum(comb(s, k) for k in range(9))
            second.append(scaled * choices // factorial)
            if (scaled << s) < factorial:
                cutoff = s
        else:
            second.append(0)
    return derivative, long, second, cutoff


def run(tape):
    with gzip.open(tape, 'rt') as stream:
        coeff_bits, input_bits = map(int, stream.readline().split())
        p = [int(line, 16) for line in stream]
    q, t, n = 1 << coeff_bits, 1 << input_bits, len(p) - 1
    assert n == 18420 and p[0] == q
    exponent, blocks = slope_envelope(n)
    derivative, long, second, cutoff = factorial_coefficients(n, t)
    product = fmpz_poly(derivative).mul_low(fmpz_poly(p), n + 1)
    for i in (9, 512, n // 2, n - 1, n):
        assert int(product[i]) == sum(derivative[k] * p[i-k] for k in range(1, i+1))
    residual = max(abs(i * t * p[i] - int(product[i])) for i in range(1, n+1))
    pnorm = sum(map(abs, p))
    # At each fixed i, s*|T*b_s - floor(T*b_s)| <= n.
    residual += n * pnorm
    error = residual << exponent
    lbound = (sum(long) + (n - 8) + t - 1) // t
    centers = [t * p[n], sum(x * y for x, y in zip(long, reversed(p))),
               sum(x * y for x, y in zip(second, reversed(p)))]
    errors = [error, lbound * error + pnorm, lbound**2 * error + pnorm]
    p_upper = centers[0] + errors[0]
    h_upper = centers[2] + errors[2]
    assert p_upper < 0 and h_upper < 0
    denominator = p_upper * h_upper
    numerator = (abs(centers[1]) + errors[1]) ** 2
    assert 10**6 * numerator < 38162 * denominator
    return {'row': n, 'mark': [SHAPE_MARK.numerator, SHAPE_MARK.denominator],
            'slope_terms_summed': 96, 'slope_blocks': blocks, 'amplification_power': exponent,
            'first_certified_small_18_power_term': cutoff, 'long_norm_upper': lbound,
            'integer_product_spot_indices': [9,512,n//2,n-1,n],
            'uniform_residual_numerator_bits': residual.bit_length(),
            'common_jet_denominator_exponent': coeff_bits + input_bits,
            'relative_jet_accuracy_lower_bits': [abs(c).bit_length()-e.bit_length()-1 for c,e in zip(centers,errors)],
            'p_and_h_negative': True, 'ratio_upper_millionths': (10**6*numerator+denominator-1)//denominator,
            'ratio_upper_trillionths': (10**12*numerator+denominator-1)//denominator}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tape', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = json.dumps(run(args.tape), indent=2)+'\n'
    if args.output:
        args.output.write_text(report)
    print(report, end='')
