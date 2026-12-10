"""Search a finite runner catalogue with no fixed roster and exact cell constraints."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction
from itertools import islice
from math import lcm
from pathlib import Path
from tempfile import TemporaryFile
import argparse
import json
import subprocess
import sys
import time

import z3


research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/runner"))
from verify_cover import gaps, load_tracks

GRID = 10**10


def aligned(tracks):
    phase_two = dict(tracks).get(2, Fraction(0))
    shift = -(phase_two + Fraction(1, 2)) % 1 - Fraction(1, 2)
    return [(v, (p + shift * v / 2) % 1) for v, p in tracks]


def load_sources(n):
    prior = research / "phase-eleven/row-cones-and-runner-thresholds/verification/runner"
    affine = json.loads((prior / "tight-58-to-62.json").read_text())["cases"]
    ma = json.loads((research / "phase-eleven/central-interlacing-and-incidence/runner/ma-certs.json").read_text())
    ma_tracks = [
        list(zip(row["speeds"], (Fraction(p, row["shift_den"]) for p in row["shift_num"]),
                 strict=True))
        for row in ma["certificates"]
    ]
    public63 = load_tracks(research / "phase-eleven/quartic-colouring/runner/seed-063-normal.json")
    if n <= 67:
        sources = [
            load_tracks(prior / "public63-to58-a-polished.txt"),
            load_tracks(research / "phase-eleven/verification/best-58-1947.txt"),
            public63, *ma_tracks,
            *[[(v, Fraction(p)) for v, p in row["runners"]] for row in affine],
        ]
    elif n == 94:
        sources = [
            load_tracks(research / "phase-eleven/verification/exact-polished-94.json"),
            load_tracks(research / "phase-eleven/quartic-colouring/runner/seed-095.json"),
        ]
    else:
        raise ValueError("no source catalogues for this size")
    return sorted((aligned(seed) for seed in sources), key=lambda seed: abs(len(seed)-n))


def residual_probes(sources, n, radius):
    probes = {}
    for source in sources[:5]:
        trimmed = sorted(source)[:n]
        anchor_gaps = gaps(trimmed, radius)
        # Include both the bottleneck cells and the support needed by modest deletions.
        available = sorted((v for v, _ in trimmed if v > 4), reverse=True)[:5]
        for removed in available[::2]:
            anchor_gaps.extend(gaps([(v, p) for v, p in trimmed if v != removed], radius))
        for a, b in sorted(anchor_gaps, key=lambda interval: interval[0]-interval[1])[:100]:
            midpoint = (a+b)/2
            probes[midpoint] = max(probes.get(midpoint, Fraction(0)), b-a)
    return probes


def put(catalogue, speed, phase):
    catalogue[speed].add(round((phase % 1)*GRID) % GRID)


def new_speed_options(catalogue, probes, cap, radius):
    suggestions = []
    for speed in range(1, cap+1):
        if speed in catalogue:
            continue
        positions = sorted(((-speed*t) % 1, float(weight)) for t, weight in probes.items())
        if not positions:
            continue
        centers = [t for t, _ in positions]
        centers += [t+1 for t in centers]
        weights = [w for _, w in positions] * 2
        sums = [0.]
        for weight in weights:
            sums.append(sums[-1]+weight)
        choices = []
        for i, left in enumerate(centers[:len(positions)]):
            j = bisect_left(centers, left+2*radius, lo=i+1)
            middle = (left+centers[j-1])/2
            choices.append((sums[j]-sums[i], middle))
        best = sorted(choices, reverse=True)[:5]
        suggestions.append((best[0][0], speed, [phase for _, phase in best]))
    for _, speed, phases in sorted(suggestions, reverse=True)[:32]:
        for phase in phases:
            for offset in (-2, 0, 2):
                put(catalogue, speed, phase + offset*radius/100)


def menu(n, radius, cap):
    sources = load_sources(n)
    catalogue = defaultdict(set)
    base_offsets = (0, -1, 1, -4, 4, -10, 10)
    phases_by_source = [dict(seed) for seed in sources]
    for source in phases_by_source:
        for speed, phase in source.items():
            for offset in base_offsets:
                put(catalogue, speed, phase+offset*radius/1000)
    for first, other in zip(phases_by_source, phases_by_source[1:]):
        for speed in first.keys() & other.keys():
            a, b = first[speed], other[speed]
            delta = (b-a+Fraction(1, 2)) % 1-Fraction(1, 2)
            if abs(delta) <= radius:
                for k in (1, 2, 3):
                    put(catalogue, speed, a+k*delta/4)
    probes = residual_probes(sources, n, radius)
    new_speed_options(catalogue, probes, cap, radius)
    return [(v, p) for v, phases in sorted(catalogue.items()) for p in sorted(phases)]


def all_cells(sweep, candidates, radius):
    D = lcm(GRID, radius.denominator)
    t = radius * D
    assert t.denominator == 1
    payload = f"{len(candidates)} {D} {t.numerator}\n" + "".join(
        f"{v} {p*(D//GRID)}\n" for v, p in candidates)
    with TemporaryFile() as file:
        subprocess.run([str(sweep.resolve())], input=payload.encode(), stdout=file, check=True)
        file.seek(0)
        cells = set()
        for line in file:
            mask = 0
            for index in map(int, line.split()):
                mask |= 1 << index
            cells.add(mask)
    return sorted(cells, key=lambda mask: (mask.bit_count(), mask))


def ids(mask):
    while mask:
        first = mask & -mask
        yield first.bit_length()-1
        mask ^= first


def keep_candidate(snapshots, output, tracks, radius, unmet_count):
    speed_set = tuple(v for v, p in tracks)
    holes = gaps(tracks, radius)
    score = sum((b-a for a, b in holes), Fraction(0))
    former = snapshots.get(speed_set)
    if former is None or score < former[0]:
        snapshots[speed_set] = (score, {
            "runners": [(v, str(p)) for v, p in tracks], "uncovered": str(score),
            "gaps": len(holes), "unmet_supports": unmet_count
        })
    keep = sorted(snapshots.items(), key=lambda item: item[1][0])[:8]
    snapshots.clear()
    snapshots.update(keep)
    path = output.with_name(output.stem + "-scouts.json")
    path.write_text(json.dumps([entry for _, (_, entry) in keep], indent=2) + "\n")


def search(n, output, sweep, speed_cap, seconds, margin):
    radius = Fraction(1, n+1)-margin
    candidates = menu(n, radius, speed_cap)
    cells = all_cells(sweep, candidates, radius)
    size_counts = {"candidates": len(candidates), "speeds": len({v for v, _ in candidates}),
                   "unique_cells": len(cells), "smallest_support": cells[0].bit_count()}
    print(json.dumps({"n": n, "radius": str(radius), **size_counts}), flush=True)
    variables = [z3.Bool(f"track_{i}") for i in range(len(candidates))]
    groups = defaultdict(list)
    for i, (v, _) in enumerate(candidates):
        groups[v].append(variables[i])
    solver = z3.SolverFor("QF_FD")
    use = [z3.Bool(f"speed_{v}") for v in groups]
    for var, group in zip(use, groups.values(), strict=True):
        solver.add(var == z3.Or(*group))
        if len(group) > 1:
            solver.add(z3.PbLe([(x, 1) for x in group], 1))
    solver.add(z3.PbLe([(var, 1) for var in use], n))
    active = set()

    def add(clause_pool, limit):
        for mask in islice((c for c in clause_pool if c not in active), limit):
            active.add(mask)
            solver.add(z3.Or(*(variables[i] for i in ids(mask))))

    add(cells, 3200)
    very_best = len(cells)
    scouts = {}
    start = time.monotonic()
    rounds, result = 0, "budget"
    while time.monotonic()-start < seconds:
        rounds += 1
        solver.set(timeout=max(1, int((seconds+start-time.monotonic())*1000)))
        status = solver.check()
        result = str(status)
        if status != z3.sat:
            break
        model = solver.model()
        chosen = [i for i, var in enumerate(variables) if z3.is_true(model.eval(var))]
        selected = sum(1 << i for i in chosen)
        unmet = [mask for mask in cells if not mask & selected]
        tracks = [(candidates[i][0], Fraction(candidates[i][1], GRID)) for i in chosen]
        if not unmet:
            used = {v for v, _ in tracks}
            assert len(used) == len(tracks) <= n and not gaps(tracks, radius)
            speed = 1
            while len(tracks) < n:
                if speed not in used:
                    tracks.append((speed, Fraction(0)))
                speed += 1
            output.write_text(json.dumps({"n": n, "radius": str(radius),
                                          "runners": [(v, str(p)) for v, p in sorted(tracks)]},
                                         indent=2)+"\n")
            result = "verified_cover"
            break
        if len(unmet) < very_best:
            very_best = len(unmet)
            print(json.dumps({"round": rounds, "unmet_cells": very_best}), flush=True)
            keep_candidate(scouts, output, tracks, radius, very_best)
        add(unmet, 400)
    if result == "unsat":
        receipt = {"n": n, "radius": str(radius), "phase_denominator": GRID,
                   "candidates": candidates, "supports": [list(ids(mask)) for mask in sorted(active)]}
        output.with_name(output.stem+"-unsat.json").write_text(
            json.dumps(receipt, separators=(",", ":")) + "\n")
    print(json.dumps({"n": n, "result": result, "rounds": rounds, "clauses": len(active),
                      "best_unmet_cells": very_best, **size_counts}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("output", type=Path)
    parser.add_argument("sweep", type=Path)
    parser.add_argument("--seconds", type=int, default=120)
    parser.add_argument("--speed-cap", type=int, default=240)
    parser.add_argument("--margin", type=Fraction, default=Fraction(1, 10**9))
    args = parser.parse_args()
    search(args.n, args.output, args.sweep, args.speed_cap, args.seconds, args.margin)
