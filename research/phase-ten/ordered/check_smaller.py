"""Certify Gamma rows by three coefficients of formal real ball series."""

import argparse
from fractions import Fraction
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def check(n, j, shape, mark, radius, bits, min_row):
    require_worker()
    from flint import arb, arb_series, ctx

    def ball(q):
        return arb(q.numerator) / q.denominator

    with ctx.workprec(bits):
        cap = ctx.cap
        try:
            ctx.cap = n+1
            r, t = ball(radius), ball(mark)
            z = arb_series([0, r], prec=n+1)
            exponential = z.exp()
            short = arb_series([0] + [exponential[h] for h in range(1, j)],
                               prec=n+1)
            long = exponential - 1 - short
            inverse = 1 / (1 - (short + t * long) / shape)
            f = (shape * inverse.log()).exp()
            q = long * inverse
            g = q * f
            h = (1 + arb(1) / shape) * q * g
            rows = []
            for row in range(min_row, n+1):
                f0, f1, f2 = f[row], g[row], h[row]
                product = f0 * f2
                if product > 0:
                    ratio = f1**2 / product
                    if ratio < 1:
                        rows.append((row, str(ratio)))
            return dict(cutoff=j, shape=shape, mark=str(mark),
                        radius=str(radius), bits=bits,
                        first_row=min_row, last_row=n, witnesses=rows)
        finally:
            ctx.cap = cap


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, required=True)
    parser.add_argument("--threshold", type=int, required=True)
    parser.add_argument("--shape", type=int, required=True)
    parser.add_argument("--mark", type=Fraction, required=True)
    parser.add_argument("--radius", type=Fraction, required=True)
    parser.add_argument("--bits", type=int, default=768)
    parser.add_argument("--min-row", type=int)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    lo = args.row if args.min_row is None else args.min_row
    if not (2 <= args.threshold <= lo <= args.row and 0 < args.shape
            and args.mark < 0 and 0 < args.radius and args.bits >= 64):
        parser.error("invalid row, cutoff, parameter or precision")
    result = check(args.row, args.threshold, args.shape, args.mark,
                   args.radius, args.bits, lo)
    output = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(output)
    print(output, end="")
    if not result["witnesses"]:
        sys.exit("No strict reverse Laguerre inequality was certified.")
