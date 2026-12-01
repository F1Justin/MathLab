"""Independent fold replay on a shifted 150000-point grid using complex Arb.

This evaluates the gamma power by direct logarithm and uses its closed-form
parameter derivative. The supplied fold intervals are inputs, not assumed
conclusions. All acceptance decisions use ball arithmetic.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import json
from pathlib import Path
from flint import acb, arb, ctx, fmpq

N = 150000
ROW = 18420
A = 20000000
BASE = fmpq(-482341158783, 10**12)


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def read_pair(strings):
    # The input file stores outward decimal bounds, including trailing digits.
    from fractions import Fraction
    vals = [Fraction(q) for q in strings]
    lo, hi = (fmpq(q.numerator, q.denominator) for q in vals)
    return arb((lo + hi)/2), arb((hi - lo)/2)


def grid():
    kept = []
    for k in range(N//2):
        sn, cs = arb.sin_cos_pi_fmpq(fmpq(2*k+1, N))
        z = acb(9*cs, 9*sn)
        piece = acb(1)
        for j in range(8, 0, -1):
            piece = 1 + z*piece/j
        large = z.exp()-piece
        small = piece-1
        if (small + arb(BASE)*large - 2285).real < -160:
            continue
        sn, cs = arb.sin_cos_pi_fmpq(fmpq(-ROW*(2*k+1), N))
        kept.append((small, large, acb(cs,sn)))
    return kept


def jet(kept, x, mark):
    vals = [arb(0) for _ in range(5)]
    for small, large, phase in kept:
        b = small+mark*large
        denominator = 1-x*b/A
        logged = denominator.log()
        f = (-A*logged/x - 2285).exp()*phase
        v = large/(10000*denominator)
        dx = A*logged/x**2 + b/(x*denominator)
        dxv = b/(A*denominator)
        for i, expr in enumerate((f, f*v, f*v*v*(1+x/A), f*dx, f*v*(dx+dxv))):
            vals[i] += expr.real
    # Cauchy on |z|=10 bounds grid aliases by 2^-130, allowing two
    # derivatives. Excision costs at most 2*exp(-109). See the review.
    correction = arb(0, arb(2)**-120)
    return [q*(arb(2)/N) + correction for q in vals]


def verify():
    ctx.prec = 176
    file = Path(__file__).resolve().parents[1]/"ordered"/"fold-certificate.json"
    folds = json.loads(file.read_text())["folds_in_increasing_x"]
    kept = grid()
    types = []
    for fold in folds:
        x, hx = read_pair(fold["x_star"])
        t, ht = read_pair(fold["t_star"])
        hv = 10000*ht
        require(abs(t-arb(BASE)) + ht + arb(1)/10000 < arb(21)/10000, "mark margin")
        require(abs(x) + hx + 1 < 43, "parameter margin")
        value, slope, _, _, _ = jet(kept, x, t)
        _, _, curvature, speed, cross = jet(kept, x+arb(0,hx), t+arb(0,ht))
        require(speed > 0, "transversality")
        require(abs(slope) + abs(cross)*hx < abs(curvature)*hv, "critical point inside box")
        vmax = abs(slope) + abs(cross)*hx + abs(curvature)*hv
        require(abs(value)+hv*vmax < speed*hx, "extremum crosses zero")
        if curvature < 0:
            types.append("recovery")
        else:
            require(curvature > 0, "nonzero curvature")
            types.append("loss")
    return {"grid": N, "half_step_rotated": True, "kept_half_nodes": len(kept),
            "arb_precision_bits": ctx.prec, "three_checked_folds": types}


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
