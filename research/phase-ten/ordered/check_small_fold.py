"""Certify a transverse double root of a fixed Gamma row in a rational box."""

import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from check_smaller_fourier import integrated_jets, require_worker


def midpoint(x):
    a, b = map(int, x.mid().man_exp())
    return Q(a*(1 << b), 1) if b >= 0 else Q(a, 1 << -b)


def nearest(x, den):
    return Q(round(x*den), den)


def check(n, j, k, t, radius, hk, ht, bits, exact_center=False):
    require_worker()
    from flint import arb, ctx
    def ball(a):
        return arb(a.numerator)/a.denominator
    def jets(k0, t0, k_width, t_width):
        return integrated_jets(n, j, k0, t0, radius, bits, k_width,
                               t_width, shape_derivatives=True)

    with ctx.workprec(bits):
        if not exact_center:
            first, _ = jets(k, t, Q(0), Q(0))
            f, g, h, w, m = map(midpoint, first)
            det = w*h-g*m
            if det == 0:
                raise ArithmeticError("Degenerate proposal Jacobian.")
            k = nearest(k+(g*g-f*h)/det, 10**15)
            t = nearest(t+(m*f-w*g)/det, 10**20)
        center, center_record = jets(k, t, Q(0), Q(0))
        box, box_record = jets(k, t, hk, ht)
        f, g = center[:2]
        curvature, speed, cross = box[2:]
        if not (curvature > 0 or curvature < 0) or not (speed > 0 or speed < 0):
            raise ArithmeticError(f"Cannot separate the unfolding derivatives: {box[2:]}")
        hh, tt = ball(hk), ball(ht)
        slope_error = abs(g) + abs(cross)*hh
        if not slope_error < abs(curvature)*tt:
            raise ArithmeticError(f"Horizontal sign test failed: {slope_error}, {abs(curvature)*tt}")
        value_error = abs(f)+(slope_error+abs(curvature)*tt)*tt
        if not value_error < abs(speed)*hh:
            raise ArithmeticError(f"Vertical sign test failed: {value_error}, {abs(speed)*hh}")
        split = -2*speed/curvature
        return dict(row=n, cutoff=j,
                    shape_interval=[str(k-hk), str(k+hk)],
                    mark_interval=[str(t-ht), str(t+ht)],
                    center_vals=center_record["centered_values"][:2],
                    box_dtt_dshape_dtshape=box_record["centered_values"][2:],
                    square_root_mark_squared_per_unit_shape=str(split),
                    two_real_for="larger shape" if split > 0 else "smaller shape",
                    center_record=center_record, box_record=box_record)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, default=15733)
    parser.add_argument("--threshold", type=int, default=9)
    parser.add_argument("--radius", type=Q, default=Q(212, 25))
    parser.add_argument("--shape", type=Q, required=True)
    parser.add_argument("--mark", type=Q, required=True)
    parser.add_argument("--shape-radius", type=Q, default=Q(1, 10**8))
    parser.add_argument("--mark-radius", type=Q, default=Q(1, 10**12))
    parser.add_argument("--bits", type=int, default=180)
    parser.add_argument("--exact-center", action="store_true",
                        help="Replay the stated rational center without a proposal correction.")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not (2 <= args.threshold <= args.row and args.shape > args.shape_radius > 0
            and args.mark+args.mark_radius < 0 and args.mark_radius > 0
            and args.radius > 0 and args.bits >= 128):
        parser.error("Invalid parameters.")
    report = check(args.row, args.threshold, args.shape, args.mark, args.radius,
                   args.shape_radius, args.mark_radius, args.bits, args.exact_center)
    out = json.dumps(report, indent=2)+"\n"
    if args.output:
        args.output.write_text(out)
    print(out, end="")
