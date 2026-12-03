"""Directed one-dimensional test for one terminal cardinality ceiling."""

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


SCALE = 1 << 32


def enclose(value):
    scaled = value * SCALE
    low = int(scaled.lower().floor().unique_fmpz())
    high = int(scaled.upper().ceil().unique_fmpz())
    if high - low > 2:
        raise ArithmeticError("directed sample requires more precision")
    return low, high


def samples(x, max_ceiling):
    from flint import arb

    cosine, sine = x.cos(), x.sin()
    previous, current = x.bessel_j(0), x.bessel_j(1)
    integrals = [(arb(1), arb(0)),
                 (2*(previous*sine-current*cosine),
                  2*(1-previous*cosine-current*sine))]
    for q in range(1, max_ceiling+1):
        h = (1 << q)*q*current/x
        old_real, old_imag = integrals[q-1]
        real, imag = integrals[q]
        integrals.append((4*(old_real-imag-cosine*h),
                          4*(old_imag+real-sine*h)))
        previous, current = current, 2*q*current/x-previous

    values = []
    for k in range(2, max_ceiling+1):
        real, imag = integrals[1]
        weight = arb(1)
        for m in range(1, k+1):
            weight = -weight*(k-m+1)/x
            real += weight*integrals[m+1][0]
            imag += weight*integrals[m+1][1]
        values.append(tuple(enclose(v) for v in (real, imag, 4-imag)))
    return values


def certify(mesh, max_ceiling):
    from flint import arb, ctx

    ctx.prec = 160
    last = max(64, 8*max_ceiling)
    records = {k: dict(floors=[None]*3, cells=[None]*3,
                       negative_grid_sample=None)
               for k in range(2, max_ceiling+1)}
    left = samples(arb(1), max_ceiling)
    for cell in range(mesh, last*mesh):
        middle = samples(arb(2*cell+1)/(2*mesh), max_ceiling)
        right = samples(arb(cell+1)/mesh, max_ceiling)
        for index, k in enumerate(records):
            record = records[k]
            # Each loss is rounded *up* in units of 1/(2*SCALE).
            numerator = 2*SCALE*(1 << k)*(8*(cell+1)+12*mesh)
            denominator = 48*mesh**4
            loss = (numerator+denominator-1)//denominator
            for which in range(3):
                start, mid, end = (side[index][which]
                                   for side in (left, middle, right))
                lower = min(2*start[0], 4*mid[0]-start[1]-end[1],
                            2*end[0])-loss
                if record["floors"][which] is None or lower < record["floors"][which]:
                    record["floors"][which] = lower
                    record["cells"][which] = cell
                if record["negative_grid_sample"] is None:
                    for offset, pair in enumerate((start, mid, end)):
                        if pair[1] < 0:
                            record["negative_grid_sample"] = dict(
                                index=2*cell+offset, mesh=2*mesh,
                                which=which, upper=pair[1], denominator=SCALE)
                            break
        left = right
    for record in records.values():
        record["passed"] = min(record["floors"]) > 0
    return dict(mesh=mesh, interval=[1, last], denominator=2*SCALE,
                order=["real", "imaginary", "4-imaginary"], results=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mesh", type=int, default=64)
    parser.add_argument("--max-ceiling", type=int, default=8)
    args = parser.parse_args()
    require_worker()
    if not 16 <= args.mesh <= 256 or not 2 <= args.max_ceiling <= 16:
        parser.error("mesh must be 16..256 and max-ceiling 2..16")
    result = certify(args.mesh, args.max_ceiling)
    print(json.dumps(result, sort_keys=True))
    return int(any(not r["passed"] for r in result["results"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
