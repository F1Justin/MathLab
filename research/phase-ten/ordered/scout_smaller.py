"""Propose small Gamma rows from the centered Laguerre inequality."""

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def run(stage, seconds, anchor):
    require_worker()
    import numpy as np

    start = time.monotonic()
    if stage == "near":
        cases = [(9, r) for r in (8.8, 8.5, 8.2, 9.0)]
        markings = (.48, .5, .45, .55, .4, .6, .35, .7)
        allowed = (100, 18419)
        shapes = (250000, 65536, 16384, 8192, 4096, 2048)
    elif stage == "focus":
        an, aj, ak, at, ar = anchor
        cases = [(aj, ar-gap) for gap in (.22, .4, .1, .55, .32, .7,
                                           .16, .47, .85, 0, .28, .62)]
        markings = (1, .985, 1.015, .965, 1.035, .94, 1.06, .9, 1.1)
        allowed = (80, an+150)
        shapes = (.82, 1.0, .67, 1.21, 1.48, .55)
        anchor_short = sum(ar**h/math.factorial(h) for h in range(1, aj))
        anchor_long = math.expm1(ar)-anchor_short
    elif stage == "target":
        cases = [(9, r) for r in (8.48, 8.64, 8.32, 8.74, 8.16, 8.55, 8.8,
                                   8.4, 8.0, 8.7, 8.24, 8.85)]
        markings = (1, .98, 1.02, .96, 1.04, .93, 1.07, .89, 1.11, .84, 1.16)
        allowed = (1000, 17400)
        shapes = (.72, .9, 1.08, .6, 1.3, 1.65)
        anchor_short = sum(8.8**h/math.factorial(h) for h in range(1, 9))
        anchor_long = math.expm1(8.8)-anchor_short
    elif stage == "low":
        cases = [(j, r) for r in (3.5, 4.25, 5.0, 3.0, 5.75, 2.5)
                 for j in (8, 7, 9, 6, 10, 5, 4)]
        markings = (.1, .25, .5, .75, 1.25, 2.0, .05)
        allowed = (20, 2400)
        shapes = (128, 256, 64, 512, 32, 1024, 2048, 16)
    elif stage == "inner":
        cases = [(8, 6.6), (9, 7.8), (8, 7.5), (9, 8.35), (7, 5.8),
                 (8, 5.8), (9, 8.65), (7, 6.65), (6, 5.2), (9, 6.8),
                 (8, 8.1), (6, 4.5), (9, 7.4), (8, 7.1), (7, 6.1)]
        markings = (.45, .6, .33, .75, .23, .9, .15, 1.15)
        allowed = (80, 17200)
        shapes = (1.32, 1.14, 1.64, 2.1, 2.85, 1.07)
    else:
        cases = [(8, r) for r in (7.5, 7.0, 8.0, 6.5, 8.5, 6.0)]
        cases += [(9, r) for r in (7.5, 8.0, 7.0, 6.5)]
        cases += [(7, r) for r in (6.5, 7.0, 6.0, 7.5)]
        markings = (.5, .35, .7, .25, 1.0, .15, 1.4, .08)
        allowed = (80, 8000)
        shapes = (4096, 16384, 1024, 65536, 512, 8192)
    points = 1 << (2 * allowed[1]).bit_length()
    unit = np.exp(2j * np.pi * np.arange(points // 2 + 1) / points)
    best = {}
    control = None
    runs = 0
    for ci, (j, radius) in enumerate(cases):
        z = radius * unit
        total = np.expm1(z)
        short = np.zeros_like(z)
        term = np.ones_like(z)
        for ell in range(1, j):
            term = term * z / ell
            short += term
        long = total - short
        for mark_factor_input in markings:
            if stage in ("low", "inner"):
                neg_mark = round(mark_factor_input * short[0].real / long[0].real, 5)
            elif stage == "target":
                neg_mark = round(.55*mark_factor_input * short[0].real/long[0].real
                                 * anchor_long/anchor_short, 6)
            elif stage == "focus":
                neg_mark = round(abs(at)*mark_factor_input*short[0].real/long[0].real
                                 * anchor_long/anchor_short, 7)
            else:
                neg_mark = mark_factor_input
            action = short - neg_mark * long
            max_real = action.real.max()
            for shape_input in shapes:
                if time.monotonic() - start > seconds:
                    return report(best, control, runs, start)
                if stage in ("target", "inner", "focus"):
                    if time.monotonic()-start > seconds*(ci+1)/len(cases):
                        break
                    if stage == "inner":
                        shape = max(2, round(max_real*shape_input))
                    elif stage == "focus":
                        shape = max(2, round(ak*math.exp(2.3*(radius-ar))*shape_input))
                    else:
                        shape = round(16384*math.exp(radius-8.8)*shape_input)
                else:
                    shape = shape_input
                # This absolute bound keeps the defining logarithm analytic
                # inside the candidate contour. Final acceptance uses balls.
                majorant = (max_real if stage in ("inner", "focus")
                            else short[0].real + neg_mark * long[0].real)
                if majorant >= .985 * shape:
                    continue
                runs += 1
                denominator = 1 - action / shape
                phase = -shape * np.log1p(-action / shape)
                peak = phase.real.argmax()
                if stage in ("inner", "focus"):
                    first = (z*((1+neg_mark)*(1+short-term)
                             -neg_mark*(1+total)))[peak]
                    mode = (first/denominator[peak]).real
                    if mode > .8*points or mode < -points/8:
                        continue
                weights = np.exp(phase - phase[peak].real)
                mark_factor = long / denominator
                centered = mark_factor - mark_factor[peak].real
                terms = [
                    weights, weights * centered,
                    weights * (centered**2 + mark_factor**2 / shape),
                ]
                vectors = []
                errors = []
                lo, hi = allowed
                for values in terms:
                    vectors.append(np.fft.hfft(values)[lo:hi+1])
                    errors.append(3e-8 * (2 * np.sum(np.abs(values))))
                f, g, h = vectors
                ef, eg, eh = errors
                product = (np.abs(f) - ef) * (np.abs(h) - eh)
                keep = (f * h > 0) & (np.abs(f) > ef) & (np.abs(h) > eh)
                indices = np.flatnonzero(keep)
                if not indices.size:
                    continue
                ratios = (np.abs(g[indices]) + eg)**2 / product[indices]
                minimum = int(ratios.argmin())
                proposal = dict(
                    row=int(indices[minimum]) + lo, cutoff=j, shape=shape,
                    mark=-neg_mark, radius=radius, score=float(ratios[minimum]),
                )
                if control is None or proposal["score"] < control["score"]:
                    control = proposal
                selected = np.flatnonzero(ratios < .9)
                if selected.size:
                    # Retain the smallest and strongest row for each cutoff.
                    for label, idx in (("smallest", selected[0]),
                                       ("strongest", minimum)):
                        row = int(indices[idx]) + lo
                        candidate = dict(proposal, row=row, score=float(ratios[idx]))
                        name = f"{j}-{label}"
                        key = "row" if label == "smallest" else "score"
                        if name not in best or candidate[key] < best[name][key]:
                            best[name] = candidate
    return report(best, control, runs, start)


def report(best, control, runs, start):
    return dict(proposals=best, lowest_observed=control, contours=runs,
                seconds=round(time.monotonic()-start, 3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=["small", "near", "low", "target", "inner", "focus"], default="small")
    parser.add_argument("--seconds", type=float, default=12)
    parser.add_argument("--anchor-row", type=int, default=15733)
    parser.add_argument("--anchor-cutoff", type=int, default=9)
    parser.add_argument("--anchor-shape", type=int, default=7138)
    parser.add_argument("--anchor-mark", type=float, default=-.628565)
    parser.add_argument("--anchor-radius", type=float, default=8.48)
    args = parser.parse_args()
    if args.seconds <= 0:
        parser.error("seconds must be positive")
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    anchor = (args.anchor_row, args.anchor_cutoff, args.anchor_shape,
              args.anchor_mark, args.anchor_radius)
    print(json.dumps(run(args.stage, args.seconds, anchor), indent=2))
