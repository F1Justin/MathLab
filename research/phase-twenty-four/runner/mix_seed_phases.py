"""Try exact discrete phase recombinations of Ma's published runner covers."""

import argparse
from bisect import bisect_left, bisect_right
from fractions import Fraction
from pathlib import Path
import json
import sys
import time

import z3

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-eleven/runner"))
from verify_cover import gaps


PHASE_SCALE = 10000


def load_seeds(path):
    seeds = []
    for certificate in json.loads(path.read_text())["certificates"]:
        shifts = {
            speed: Fraction(numerator, certificate["shift_den"])
            for speed, numerator in zip(
                certificate["speeds"], certificate["shift_num"], strict=True
            )
        }
        seeds.append(shifts)
    return seeds


def signed(phase):
    return (phase + Fraction(1, 2)) % 1 - Fraction(1, 2)


def baseline(speed, n):
    radius = Fraction(1, n + 1)
    if speed in (12, 24, 48, 96):
        return (1 + radius) / 2
    if speed in (16, 64):
        return -radius
    if speed == 128:
        return radius
    if speed in (3, 9):
        return Fraction(3, 4)
    return Fraction(0)


def tracks_at(speeds, seeds, position, n):
    tracks = []
    for speed in speeds:
        x = seeds[0].get(speed, baseline(speed, n))
        y = seeds[1].get(speed, baseline(speed, n))
        tracks.append((speed, (x + position * signed(y - x)) % 1))
    return tracks


def menus_for(speeds, seeds, n):
    menus = {}
    for speed in speeds:
        menu = set()
        base = baseline(speed, n)
        x = seeds[0].get(speed, base)
        y = seeds[1].get(speed, base)
        # Clock shifts proportional to the speed represent the same seed cover.
        for left, right in ((x, y), (x, y - Fraction(speed, 5000)), (base, x)):
            for j in range(-1, 6):
                phase = left + Fraction(j, 4) * signed(right - left)
                center = round(PHASE_SCALE * phase)
                menu.update((center + h) % PHASE_SCALE for h in (-4, -2, -1, 0, 1, 2, 4))
        menus[speed] = menu
    return menus


def seed_probes(speeds, seeds, radius, n):
    tips = set()
    for position in map(Fraction, ("0", "1/2", "1")):
        holes = gaps(tracks_at(speeds, seeds, position, n), radius)
        tips.update((a + b) / 2 for a, b in holes)
    return tips


def helper_menu(speed, probes, radius):
    # Sweep the exact phases at which a probe enters or leaves this runner's band.
    events = {}
    starts = 0
    for probe in probes:
        phase = -speed * probe
        left, right = (phase - radius) % 1, (phase + radius) % 1
        events[left] = events.get(left, 0) + 1
        events[right] = events.get(right, 0) - 1
        starts += left > right
    choices = []
    active = starts
    previous = Fraction(0)
    for point, change in sorted(events.items()):
        if previous < point:
            choices.append((active, (previous + point) / 2))
        active += change
        previous = point
    choices.append((active, (previous + 1) / 2))
    menu = set(range(0, PHASE_SCALE, 200))
    for _, phase in sorted(choices, reverse=True)[:48]:
        center = round(PHASE_SCALE * phase)
        menu.update((center + h) % PHASE_SCALE for h in (-2, -1, 0, 1, 2))
    return menu


def covered_variables(probe, radius, menus):
    base_left = -radius * PHASE_SCALE
    base_right = radius * PHASE_SCALE
    for speed, (phases, variables) in menus.items():
        center = (-speed * probe * PHASE_SCALE) % PHASE_SCALE
        lo, hi = center + base_left, center + base_right
        first, last = bisect_left(phases, lo), bisect_right(phases, hi)
        yield from variables[first:last]
        if lo < 0:
            yield from variables[bisect_left(phases, lo + PHASE_SCALE):]
        elif hi >= PHASE_SCALE:
            yield from variables[:bisect_right(phases, hi - PHASE_SCALE)]


def search(n, seeds, seconds, output):
    radius = Fraction(10000, 10000 * (n + 1) + 1)
    fixed = sorted((set(range(2, 2 * n + 1, 2)) - {8, 32, 96}) | {3, 9})
    assert len(fixed) == n - 1
    helpers = sorted({
        1, 5, 7, 15, 27, 32, 96, 118, 128, 130, 132, 134, 136, 138,
        2 * (n + 1), 2 * (n + 2), 4 * (n + 1), 4 * (n + 2)
    } - set(fixed))
    probes = seed_probes(fixed, seeds, radius, n)
    raw_menus = menus_for(fixed, seeds, n)
    raw_menus.update((v, helper_menu(v, probes, radius)) for v in helpers)
    solver = z3.Solver()
    menus = {}
    for speed, raw in raw_menus.items():
        phases = sorted(raw)
        variables = [z3.Bool(f"v{speed}_p{phase}") for phase in phases]
        menus[speed] = phases, variables
        if speed in fixed:
            solver.add(z3.PbEq([(var, 1) for var in variables], 1))
    solver.add(z3.PbEq([(var, 1) for v in helpers for var in menus[v][1]], 1))
    probes.update(Fraction(k, 2 * q) for q in (n + 1, n + 2) for k in range(2 * q))
    start = time.monotonic()
    tested = set()
    rounds = 0
    gap_count = None
    while time.monotonic() - start < seconds:
        for p in sorted(probes - tested):
            solver.add(z3.Or(*covered_variables(p, radius, menus)))
        tested.update(probes)
        solver.set(timeout=max(1, int(1000 * (seconds + start - time.monotonic()))))
        rounds += 1
        answer = solver.check()
        if answer != z3.sat:
            break
        model = solver.model()
        tracks = [
            (speed, Fraction(phase, PHASE_SCALE))
            for speed, (phases, variables) in menus.items()
            for phase, variable in zip(phases, variables, strict=True)
            if z3.is_true(model.eval(variable))
        ]
        assert len(tracks) == n
        holes = gaps(tracks, radius)
        gap_count = len(holes)
        if not holes:
            output.write_text(json.dumps({
                "n": n, "radius": str(radius), "runners": sorted(
                    (v, str(p)) for v, p in tracks)
            }, indent=2) + "\n")
            break
        probes.update((a + b) / 2 for a, b in holes)
        if probes <= tested:
            raise ArithmeticError("a gap probe was already covered by the accepted model")
    else:
        answer = "budget"
    print(json.dumps({
        "n": n, "radius": str(radius), "helpers": helpers,
        "phase_choices": sum(len(item[0]) for item in menus.values()),
        "rounds": rounds, "probes": len(tested), "gap_count": gap_count, "solver": str(answer),
        "certificate": str(output.name) if gap_count == 0 else None
    }), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=Path)
    parser.add_argument("n", type=int)
    parser.add_argument("output", type=Path)
    parser.add_argument("--seconds", type=int, default=150)
    arguments = parser.parse_args()
    search(arguments.n, load_seeds(arguments.seeds), arguments.seconds, arguments.output)
