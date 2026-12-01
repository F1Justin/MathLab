"""Prepare integer witnesses for the unordered threshold-nine row at its fixed mark.

The tape is a proposal. All inequalities in check() are recomputed from its
integers. No real or complex approximations enter this check.
"""
import argparse
import json
import sys
from pathlib import Path

N, Q_BITS, T_BITS = 18420, 3750, 7700
WIDTH, BLOCK, CUTOFF = 15104, 64, 1450
P_BITS, R_BITS, DEFECT_BITS = 7050, 6900, 7735
HERE = Path(__file__).resolve().parent
NINE = HERE.parents[1] / 'phase-nine'
sys.path.insert(0, str(NINE))
from compute_guard import require_worker


def exact_inputs():
    t = 1 << T_BITS
    top, bottom = t, 1
    k, ell = [0], [0]
    for s in range(1, CUTOFF + 1):
        top *= 9
        bottom *= s
        # Truncation toward zero gives a genuinely finite signed kernel.
        if s < 9:
            k.append(s * top // bottom)
        else:
            k.append(-(60293 * s * top // (125000 * bottom)))
        ell.append(top // bottom if s >= 9 else 0)
    assert 9 * top < bottom and CUTOFF > 9
    return k, ell


def check(p, blocks):
    from flint import fmpz_poly
    t = 1 << T_BITS
    k, ell = exact_inputs()
    r = [1 << 46]
    for a, count in blocks:
        for _ in range(count):
            r.append((a * r[-1] + 31) // 32)
    assert len(r) == len(p) == N + 1 and p[0] == 1 << Q_BITS
    assert max(map(abs, p)) < 1 << P_BITS and max(r) < 1 << R_BITS
    assert max(ell) < 1 << (T_BITS + 11)
    kp = fmpz_poly(k).mul_low(fmpz_poly(p), N + 1)
    kr = fmpz_poly([abs(x) for x in k]).mul_low(fmpz_poly(r), N + 1)
    defect = max(abs(i * t * p[i] - int(kp[i])) for i in range(1, N+1))
    slack = min(i * t * r[i] - int(kr[i]) for i in range(1, N+1))
    assert defect < 1 << DEFECT_BITS and slack >= 1 << (DEFECT_BITS + 1)
    assert N * ((1 << P_BITS) + (1 << R_BITS)) <= 1 << DEFECT_BITS

    # Common scale Q*T^2. Each multiplier in the finite convolution
    # differs from its truncation by at most 1 in T units.
    ell2 = fmpz_poly(ell) ** 2
    centers = [p[-1] * t*t,
               t * sum(a * p[N-i] for i, a in enumerate(ell)),
               sum(int(a) * p[N-i] for i, a in enumerate(ell2))]
    max_u, max_p, max_r = t << 12, 1 << P_BITS, 1 << R_BITS
    radii = [t*t * max_r, t * (N+1) * (max_u*max_r + max_p),
             (N+1)**2 * (max_u**2*max_r + 2*max_u*max_p)]
    lo, hi = zip(*[(x-y, x+y) for x, y in zip(centers, radii)])
    a, b = max(abs(lo[1]), abs(hi[1]))**2, hi[0]*hi[2]
    assert hi[0] < 0 and hi[2] < 0 and 1_000_000*a < 38162*b
    return dict(row=N, cutoff=CUTOFF, radix_bits=WIDTH, max_defect_bits=defect.bit_length(),
                minimum_slack_floor_log2=slack.bit_length()-1,
                proposal_max_bits=max(abs(v).bit_length() for v in p),
                radius_max_bits=max(r).bit_length(),
                terminal_relative_error_bits=[abs(x).bit_length()-y.bit_length()-1
                                              for x,y in zip(centers,radii)],
                ratio_ceiling_millionths=(1_000_000*a+b-1)//b), (k, ell, p, r)


def main():
    require_worker()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tape',type=Path)
    parser.add_argument('--lean-inputs',type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(NINE / 'lean'))
    from egf_residual import load_tape
    from egf_majorant import majorant
    from fractions import Fraction
    _, slopes = majorant(N)
    blocks = [(int(Fraction(a)*32), int(i)) for a,i in slopes.items()]
    p = load_tape(args.tape, Q_BITS, T_BITS)
    result, inputs = check(p, blocks)
    if args.lean_inputs:
        from kernel_packets import write_inputs
        write_inputs(args.lean_inputs, *inputs)
        from terminal_input import write_terminal
        write_terminal(args.lean_inputs, inputs[1])
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
