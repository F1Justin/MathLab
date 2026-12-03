"""Outward lower bounds for dG/dY on 1 <= X <= Y <= 25."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
import json
from flint import arb, ctx


def certify(mesh):
    if mesh < 1:
        raise ValueError("The number of subdivisions per unit must be positive.")
    ctx.prec = 96
    last = 25 * mesh
    step = arb(1) / mesh
    points = [arb(i) / mesh for i in range(last + 1)]
    j1 = [x.bessel_j(1) for x in points]
    g = [arb(1)] + [2 * j1[i] / points[i] for i in range(1, last + 1)]
    sine = [x.sin() for x in points]
    primitive = [2 * (1 - x.bessel_j(0) * x.cos() - b * s)
                 for x, b, s in zip(points, j1, sine)]
    # |g''| <= 1/4 and |g'| <= 1/2 give |(g(s)g(Y-s))''| <= 1.
    # |(dG/dY)_X| <= 3 and |(dG/dY)_Y| <= 3X.
    # For Y >= X >= 1 the derivative in Y also has the uniform bound 12.
    error = [x * step**2 / 12 + (3 + min(arb(12), 3 * (x + step / 2))) * step / 2
             for x in points]
    minimum = None
    location = None
    cells = 0
    for j in range(mesh, last + 1):
        previous = g[j]
        trapezoids = arb(0)
        for i in range(1, j + 1):
            current = g[i] * g[j-i]
            trapezoids += previous + current
            previous = current
            if i < mesh:
                continue
            convolution = trapezoids * step / 2
            lower = (primitive[i] + sine[j] * (points[i] * g[j] - convolution)
                     - error[i]).lower()
            if not lower > 0:
                raise ArithmeticError(f"unresolved X={i}/{mesh}, Y={j}/{mesh}: {lower}")
            if minimum is None or lower < minimum:
                minimum = lower
                location = [i, j]
            cells += 1
    return dict(mesh=mesh, precision=ctx.prec, triangle=[1, 25], centers=cells,
                minimum_lower_bound=str(minimum), minimum_at_numerators=location)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mesh", type=int, default=32)
    args = parser.parse_args()
    print(json.dumps(certify(args.mesh), sort_keys=True))
