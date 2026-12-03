"""Exact compact Bessel integral test for a single exceptional terminal height."""

import argparse
import json
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker

SCALE = 1 << 16


def certify(mesh):
    import numpy as np
    from flint import arb, ctx

    ctx.prec = 96
    last = 64 * mesh

    def rounded(value):
        scaled = SCALE * value
        lower = int(scaled.lower().floor().unique_fmpz())
        upper = int(scaled.upper().ceil().unique_fmpz())
        if upper - lower > 2 or max(abs(lower), abs(upper)) >= 4 * SCALE:
            raise ArithmeticError("sample enclosure wider than the input bound")
        return lower

    samples = []
    for i in range(last + 1):
        x = arb(i) / mesh
        cosine, sine = x.cos(), x.sin()
        j0, j1 = x.bessel_j(0), x.bessel_j(1)
        g = 2 * j1 / x if i else arb(1)
        c = 2 * (j0 * sine - j1 * cosine)
        s = 2 * (1 - j0 * cosine - j1 * sine)
        samples.append(tuple(rounded(v) for v in (g*cosine, g*sine, c, s)))

    zr, zi, c, s = np.asarray(samples, dtype=np.int64).T
    # Each component has absolute input bound 4*SCALE. A doubled sum of
    # products or the final numerator has magnitude at most this bound.
    if 96 * SCALE**2 * (last + 1) >= 1 << 62:
        raise OverflowError("mesh exceeds the int64 sum bound")

    worst = [None, None, None]
    loss = Fraction(3, mesh) + Fraction(1, mesh**2) + Fraction(32, SCALE)
    for top in range(mesh, last + 1):
        subset = slice(None, top + 1)
        back = slice(top, None, -1)
        real = zr[subset]*c[back] - zi[subset]*s[back]
        imaginary = zr[subset]*s[back] + zi[subset]*c[back]
        products = (real, imaginary, imaginary)
        base = (int(c[top])*SCALE, (4*SCALE-int(s[top]))*SCALE,
                int(s[top])*SCALE)
        widths = np.arange(top, 0, -1, dtype=np.int64)
        for which, values in enumerate(products):
            sums = np.cumsum(values[::-1], dtype=np.int64)[::-1]
            twice_trap = 2*sums[:-1] - values[:-1] - values[-1]
            numerator = 2*widths*base[which]
            numerator += (twice_trap if which == 1 else -twice_trap)
            lower = numerator // (2*widths)
            idx = int(lower.argmin())
            margin = min(int(lower[idx]), base[which])
            origin = idx if margin == int(lower[idx]) else top
            if worst[which] is None or margin < worst[which]["floor"]:
                worst[which] = dict(floor=margin, x_index=origin, X_index=top)

    return dict(mesh=mesh, spectral_interval=[1, 64],
                denominator=SCALE**2, worst=worst, analytic_loss=str(loss),
                passed=all(w["floor"] * loss.denominator >
                           SCALE**2 * loss.numerator for w in worst))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mesh", type=int, default=64)
    args = parser.parse_args()
    require_worker()
    if not 16 <= args.mesh <= 128:
        parser.error("mesh must be in 16..128")
    result = certify(args.mesh)
    print(json.dumps(result, sort_keys=True))
    return int(not result["passed"])


if __name__ == "__main__":
    raise SystemExit(main())
