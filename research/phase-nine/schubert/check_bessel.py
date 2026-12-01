"""Certify the decorated Jacobi edge prefix at every J1 zero below 160.

Requires python-flint with Arb. All interval tests are rigorous. The note
proves the quadrature bound, interpolation between mesh points and the
analytic estimate at every larger zero.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import json
from flint import arb, ctx


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def root(index):
    sign = (-1) ** (index - 1)
    left = (index + arb(3) / 20) * arb.pi()
    right = (index + arb(7) / 20) * arb.pi()
    require(sign * left.bessel_j(1) > 0 and sign * right.bessel_j(1) < 0,
            f"endpoint signs, root {index}")
    for _ in range(75):
        mid = (left + right) / 2
        value = sign * mid.bessel_j(1)
        if value > 0:
            left = mid
        else:
            require(value < 0, f"undecided root split, {index}")
            right = mid
    return left.union(right)


def g(x):
    # The last panel can cross zero. Its endpoint is removed from zero
    # by the certified enclosure of the irrational root.
    if x == 0:
        return arb(1)
    return 2 * x.bessel_j(1) / x


def gprime(x):
    if x == 0:
        return arb(0)
    return -2 * x.bessel_j(2) / x


def run():
    ctx.prec = 128
    mesh = 64
    h = arb(1) / mesh
    cutoff = 160
    slope = arb(1) / 8
    derivative = [gprime(arb(k) / (2 * mesh))
                  for k in range(2 * (cutoff + 1) * mesh + 1)]
    index = 1
    panels = 0
    while True:
        c = root(index)
        if c > cutoff:
            break
        require(c < cutoff, "root overlaps analytic cutoff")
        denominator = 2 * c.bessel_j(0) / c
        require(abs(denominator) > 0, "non-simple root")
        count = int((c * mesh).upper().ceil().unique_fmpz())
        integral = arb(0)
        prev_g = arb(0)  # exact g(c)
        prev_value = arb(0)
        for k in range(count):
            start = k * h
            midpoint = derivative[2 * k + 1] * g(c - start - h / 2)
            next_g = g(c - start - h)
            end = derivative[2 * k + 2] * next_g
            abs_integrand = ((abs(derivative[2*k]) + h) *
                             (abs(prev_g) + h) / abs(denominator))
            error = 16 * start * h**4 / (2880 * abs(denominator))
            lower = (1 - slope) * start - integral / denominator - error
            # A lower bound at the left endpoint and on the derivative
            # covers the complete panel, including the final partial panel.
            if k == 0:
                require(abs_integrand < 1 - slope, f"initial slope {index}")
            else:
                require(lower > 0 and
                        lower + h * (1 - slope - abs_integrand) > 0,
                        f"panel {k}, root {index}")
            integral += h * (prev_value + 4 * midpoint + end) / 6
            prev_value, prev_g = end, next_g
        panels += count
        index += 1
    return {"bessel_roots_checked": index - 1,
            "first_root_past_cutoff": index,
            "cutoff": cutoff, "panels": panels, "mesh_step": "1/64",
            "arb_precision_bits": ctx.prec, "uniform_lower_slope": "1/8"}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True))
