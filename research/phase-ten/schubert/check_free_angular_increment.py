"""Certify one angular slice of the continuous empty free increment."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker

SCALE = 1 << 22
QUADRATURE_ORDER = 48


def tables(mesh, angle):
    from flint import acb, arb, ctx

    ctx.prec = 128
    last = 26 * mesh
    theta = arb(angle.numerator) / angle.denominator
    f = [arb(0) for _ in range(last + 1)]
    df = [arb(0) for _ in range(last + 1)]
    for ell in range(1, QUADRATURE_ORDER // 2 + 1):
        phase = arb.pi() * ell / (QUADRATURE_ORDER + 1)
        v = phase.cos()
        # Each site accounts for its complex-conjugate site.
        weight = 4 * phase.sin() ** 2 / (QUADRATURE_ORDER + 1)
        if angle:
            lv = acb(theta.cos(), v * theta.sin()).log() / theta
        else:
            lv = acb(0, v)
        step = (lv / mesh).exp()
        state = acb(weight)
        for i in range(last + 1):
            f[i] += state.real
            df[i] += (lv * state).real
            state *= step

    def fixed(value, gauss=False):
        # The dyadic midpoint only proposes the integer; Arb checks its radius.
        candidate = int((value * SCALE).mid().floor().unique_fmpz())
        approximation_error = arb(1) / (1 << 41) if gauss else arb(0)
        if not abs(value * SCALE - candidate) + SCALE * approximation_error < 2:
            raise ArithmeticError("Could not verify a one-dimensional table entry")
        return candidate

    sine = [fixed((arb(i) / mesh).sin()) for i in range(last + 1)]
    cosine = [fixed((arb(i) / mesh).cos()) for i in range(last + 1)]
    return [fixed(v, True) for v in f], [fixed(v, True) for v in df], sine, cosine


def certify(mesh, slices, index):
    angle_step = Fraction(9, 50 * slices)
    angle = index * angle_step
    q, d = angle.numerator, angle.denominator
    last = 26 * mesh
    first_x = (17 * mesh) // 20
    a, da, sine, cosine = tables(mesh, angle)
    phi = [a[i] * sine[i] for i in range(last + 1)]
    dphi = [da[i] * sine[i] + a[i] * cosine[i] for i in range(last + 1)]
    first_traps = [0] * (last + 1)
    for i in range(1, last + 1):
        first_traps[i] = first_traps[i-1] + phi[i-1] + phi[i]

    denom = 12 * mesh * d*d * SCALE**3
    h = Fraction(1, mesh)
    cost = []
    for i in range(last + 1):
        x = i * h
        max_x = min(26, x + h)
        # On Y <= 26, 3*(0.29Y^2 + 0.71Y) <= 645.
        interpolation = (2 + max_x) * h*h + (180 + 645 * max_x) * angle_step**2 / 8
        integration = 8 * x * h*h / 12
        quantization = 24 * (1 + x) / SCALE
        error = Fraction(1, 10000) + integration + interpolation + quantization
        scaled_error = error * denom
        cost.append(-((-scaled_error.numerator) // scaled_error.denominator))

    best = None
    location = None
    sites = 0
    for j in range(3*mesh, last + 1):
        psi0 = a[0] * a[j]
        dpsi0 = da[0] * a[j] - a[0] * da[j]
        previous = psi0
        convolution = 0
        for i in range(1, j + 1):
            psi = a[i] * a[j-i]
            convolution += previous + psi
            previous = psi
            if i < first_x:
                continue
            dpsi = da[i] * a[j-i] - a[i] * da[j-i]
            main = first_traps[i] * SCALE + sine[j] * (2*i*a[j]*SCALE - convolution)
            edge = (phi[i] - phi[0]) * SCALE - sine[j] * (psi - psi0)
            derivative = (dphi[i] - dphi[0]) * SCALE - sine[j] * (dpsi - dpsi0)
            sample = 6*d*d*main + 6*mesh*d*q*edge + mesh*q*q*derivative
            lower = sample - cost[i]
            if best is None or lower < best:
                best, location = lower, [i, j]
            sites += 1
    return dict(mesh=mesh, slices=slices, index=index, numerator_pair=location,
                sites=sites, lower_times_billion=(best*10**9)//denom, passed=best > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mesh", type=int, default=16)
    parser.add_argument("--slices", type=int, default=12)
    parser.add_argument("--index", type=int, required=True)
    args = parser.parse_args()
    require_worker()
    if not (8 <= args.mesh <= 64 and 1 <= args.slices <= 128 and 0 <= args.index <= args.slices):
        parser.error("require mesh 8..64, slices 1..128, and index 0..slices")
    result = certify(args.mesh, args.slices, args.index)
    print(json.dumps(result, sort_keys=True))
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
