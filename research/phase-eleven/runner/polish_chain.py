"""Retiming proposals from difference constraints on a cyclic chain of arcs."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import random

from verify_cover import gaps, load_tracks


def chain_edges(tracks, radius):
    one = Q(1) if isinstance(radius, Q) else 1.0
    arcs = []
    for i, (speed, phase) in enumerate(tracks):
        half_width = radius / speed
        for k in range(-1, speed + 2):
            center = (k-phase)/speed
            arcs.append((center-half_width, center+half_width, i, center))
    frontier = []
    end = -2.0
    for _, right, i, center in sorted(arcs):
        if right > end:
            end = right
            if 0 <= center < 1:
                frontier.append((i, center))
    first, center = frontier[0]
    constraints = {}
    for (i, a), (j, b) in zip(frontier, frontier[1:] + [(first, center+1)], strict=True):
        # The two arcs overlap if the signed center difference stays in
        # [-r*(1/v_i+1/v_j), r*(1/v_i+1/v_j)].
        constraints[i, j] = max(constraints.get((i, j), -2.0), b-a)
        constraints[j, i] = max(constraints.get((j, i), -2.0), a-b)
    return [(i, j, one/tracks[i][0]+one/tracks[j][0], delta)
            for (i, j), delta in constraints.items()]


def delays(tracks, edges, radius):
    size = len(tracks)
    exact = isinstance(radius, Q)
    bound = Q(3, 50) if exact else 0.06
    zero = Q(0) if exact else 0.0
    tolerance = zero if exact else 1e-14
    differences = [(i, j, radius*weight-delta) for i, j, weight, delta in edges]
    for i, (speed, _) in enumerate(tracks[1:], 1):
        differences.extend(((0, i, bound/speed), (i, 0, bound/speed)))
    distance = [zero] * size
    # The artificial zero-cost source is represented by zero initialization.
    for _ in range(size):
        changed = False
        for i, j, limit in differences:
            trial = distance[i] + limit
            if trial < distance[j] - tolerance:
                distance[j] = trial
                changed = True
        if not changed:
            return [t-distance[0] for t in distance]
    return None


def exact_polish(original, output):
    n = len(original)
    target = Q(1, n+1)
    trials = [(target * (1 + Q(offset, 10000)), target - Q(1, 10**12))
              for offset in (0, -2, 2, 10, -10, 30, -30)]
    trials += [(width, target) for width, _ in trials]
    normalized = [(v, s % 1) for v, s in original]
    for template, radius in trials:
        edges = chain_edges(normalized, template)
        chosen = delays(normalized, edges, radius)
        if chosen is None:
            continue
        tracks = [(v, (s-v*t) % 1) for (v, s), t in zip(normalized, chosen, strict=True)]
        if gaps(tracks, radius):
            raise ArithmeticError("exact cyclic-chain solution does not cover")
        result = {"n": n, "radius": str(radius), "strict": radius < target,
                  "template_radius": str(template), "verified_closed_cover": True}
        print(json.dumps(result), flush=True)
        data = {**result, "runners": [[v, str(s)] for v, s in tracks]}
        output.write_text(json.dumps(data, indent=2) + "\n")
        return
    print(json.dumps({"n": n, "tested_cyclic_chains": len(trials), "verified_closed_cover": False}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--trials", type=int, default=24)
    parser.add_argument("--seed", type=int, default=2701)
    parser.add_argument("--exact", action="store_true", help="check fixed chains at rational radii")
    args = parser.parse_args()
    original = load_tracks(args.input)
    if args.exact:
        exact_polish(original, args.output)
        return
    n = len(original)
    target = Q(1, n+1)
    rng = random.Random(args.seed)
    states = [(v, float(s % 1)) for v, s in original]
    best = 1/(n-1) if n > 1 else 0.5
    for trial in range(args.trials):
        prescribed = (1 if trial == 0 else rng.uniform(0.991, 1.009)) * min(best, float(target))
        seed = states.copy()
        if trial % 3 == 2:
            for i in rng.sample(range(n), min(3, n)):
                v, phase = seed[i]
                seed[i] = (v, (phase + rng.uniform(-0.1, 0.1)*float(target)) % 1)
        edges = chain_edges(seed, prescribed)
        low, high = 0.98*float(target), best + 1e-11
        chosen = delays(seed, edges, high)
        if chosen is None:
            continue
        for _ in range(23):
            middle = (low+high)/2
            proposal = delays(seed, edges, middle)
            if proposal is None:
                low = middle
            else:
                high, chosen = middle, proposal
        if high < best:
            states = [(v, (s-v*t) % 1) for (v, s), t in zip(seed, chosen, strict=True)]
            best = high
            rounded = [(v, Q(round(s*10**12), 10**12)) for v, s in states]
            checked_radius = Q(round(best*10**12)+100, 10**12)
            covered = not gaps(rounded, checked_radius)
            result = {"n": n, "trial": trial, "verified_closed_cover": covered,
                      "radius": str(checked_radius), "strict": covered and checked_radius < target}
            print(json.dumps(result), flush=True)
            if covered:
                data = {**result, "runners": [[v, str(s)] for v, s in rounded]}
                args.output.write_text(json.dumps(data, indent=2) + "\n")
            if result["strict"]:
                return


if __name__ == "__main__":
    main()
