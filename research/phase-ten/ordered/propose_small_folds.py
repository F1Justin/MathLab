"""Propose two-variable Gamma fold boxes near a fixed small-row witness."""

import argparse
import json
import math
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


class FourierJets:
    def __init__(self, n, j, radius, points):
        import numpy as np
        self.np = np
        angles = 2*np.pi*np.arange(points//2+1)/points
        z = radius*np.exp(1j*angles)
        term = np.ones_like(z)
        self.short = np.zeros_like(z)
        for i in range(1, j):
            term = term*z/i
            self.short += term
        self.long = np.expm1(z)-self.short
        self.phase = np.exp(-1j*(n*np.arange(points//2+1)%points)*2*np.pi/points)
        self.phase[1:-1] *= 2

    def laguerre(self, shape, t):
        np = self.np
        b = self.short+t*self.long
        h = 1-b/shape
        if h.real.min() < .005:
            return math.inf
        action = -shape*np.log1p(-b/shape)
        peak = action.real.argmax()
        chosen = action.real > action[peak].real-50
        weights = np.exp(action[chosen]-action[peak].real)*self.phase[chosen]
        d = self.long[chosen]/h[chosen]
        centered = d-(self.long[peak]/h[peak]).real
        fields = (weights, weights*centered,
                  weights*(centered**2+d**2/shape))
        f, g, h = [v.real.sum() for v in fields]
        ef, eg, eh = [2e-8*np.abs(v).sum() for v in fields]
        if f*h <= 0 or abs(f) <= ef or abs(h) <= eh:
            return math.inf
        return float((abs(g)+eg)**2/((abs(f)-ef)*(abs(h)-eh)))

    def step(self, shape, t):
        np = self.np
        b = self.short+t*self.long
        h = 1-b/shape
        if h.real.min() < .005:
            return None
        logh = np.log1p(-b/shape)
        action = -shape*logh
        peak = action.real.argmax()
        chosen = action.real > action[peak].real-50
        weights = np.exp(action[chosen]-action[peak].real)*self.phase[chosen]
        d0 = (self.long[peak]/h[peak]).real
        e0 = (action[peak]-b[peak]/h[peak]).real
        b, h = b[chosen], h[chosen]
        d = self.long[chosen]/h
        dt = d-d0
        e = action[chosen]-b/h-e0
        mass = weights.real.sum()
        slope = (weights*dt).real.sum()
        curvature_terms = weights*(dt*dt+d*d/shape)
        shape_terms = weights*e
        curvature = curvature_terms.real.sum()
        shape_slope = shape_terms.real.sum()
        cross = (weights*(dt*e-d*b/(shape*h))).real.sum()
        det = shape_slope*curvature - slope*cross
        if det == 0 or abs(shape_slope) < 1e-10*np.abs(shape_terms).sum() or \
                abs(curvature) < 1e-10*np.abs(curvature_terms).sum():
            return None
        log_step = (slope*slope-mass*curvature)/det
        mark_step = (mass*cross-shape_slope*slope)/det
        return float(log_step), float(mark_step), float(-2*shape_slope/curvature)


def search(n, j, shape, mark, radius, seconds):
    require_worker()
    start = time.monotonic()
    coarse = FourierJets(n, j, radius, 1 << n.bit_length())
    fine = FourierJets(n, j, radius, 2 << n.bit_length())
    folds = []
    attempts = 0
    for shift in (0, -.025, .025, -.07, .07, -.14, .14, -.22, .22):
        for offset in (0, -.0005, .0005, -.0012, .0012, -.0025, .0025,
                       -.0045, .0045):
            if time.monotonic()-start > seconds:
                return dict(row=n, cutoff=j, radius=radius, attempts=attempts, folds=folds)
            k, t = shape*math.exp(shift), mark+.08*shift+offset
            attempts += 1
            for iteration in range(28):
                update = coarse.step(k, t)
                if update is None:
                    break
                dk, dt, split = update
                if abs(dk) < 2e-9 and abs(dt) < 2e-11:
                    check = fine.step(k, t)
                    if check is not None and abs(check[0]) < 1e-8 and \
                            abs(check[1]) < 1e-10 and split*check[2] > 0:
                        if not any(abs(k-f["shape"]) < .003 and
                                   abs(t-f["mark"]) < 1e-6 for f in folds):
                            folds.append(dict(shape=k, mark=t,
                                              split_per_log_shape=check[2]))
                    break
                factor = min(1, .025/max(abs(dk), 1e-30),
                             .0015/max(abs(dt), 1e-30))
                k *= math.exp(dk*factor)
                t += dt*factor
                if not .5*shape <= k <= 2*shape or abs(t-mark) > .05:
                    break
    return dict(row=n, cutoff=j, radius=radius, attempts=attempts, folds=folds)


def marker(n, j, shape, mark, radius, seconds, span):
    require_worker()
    coarse = FourierJets(n, j, radius, 1 << n.bit_length())
    fine = FourierJets(n, j, radius, 2 << n.bit_length())
    start = time.monotonic()
    best = None
    tested = 0
    for i in range(1, 1201):
        for sign in (-1, 1):
            if time.monotonic()-start > seconds:
                return dict(row=n, cutoff=j, shape=shape, tested=tested, marker=best)
            t = round(mark+sign*i*span/1200, 9)
            if abs(t-mark) < .0003:
                continue
            tested += 1
            score = coarse.laguerre(shape, t)
            if score < .85 and (best is None or score <= best["ratio"]):
                confirmed = max(score, fine.laguerre(shape, t))
                if confirmed < .85 and (best is None or confirmed < best["ratio"]):
                    best = dict(mark=t, ratio=confirmed)
    return dict(row=n, cutoff=j, shape=shape, tested=tested, marker=best)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=int, default=15733)
    parser.add_argument("--threshold", type=int, default=9)
    parser.add_argument("--shape", type=float, default=7138)
    parser.add_argument("--mark", type=float, default=-.628565)
    parser.add_argument("--radius", type=float, default=8.48)
    parser.add_argument("--seconds", type=float, default=12)
    parser.add_argument("--find-marker", action="store_true")
    parser.add_argument("--span", type=float, default=.05)
    args = parser.parse_args()
    base = (args.row, args.threshold, args.shape, args.mark, args.radius, args.seconds)
    result = marker(*base, args.span) if args.find_marker else search(*base)
    print(json.dumps(result, indent=2))
