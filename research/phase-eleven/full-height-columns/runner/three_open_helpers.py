"""Test three replacement trajectories by strict overlap of rational time bands."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from math import ceil, floor, lcm
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/endpoint-comparison/runner"))

from two_open_helpers import cells_for_speed
from multitrack import finite_cover, residual_for
from one_after_two import exposures
from one_to_two import possible_slow_phase
from verify_cover import gaps, load_tracks


def empty_bounds():
    return tuple(tuple(Fraction(0) if i == j else None for j in range(4))
                 for i in range(4))


def constrain(matrix, i, j, bound):
    """Add the strict inequality delay[j] - delay[i] < bound."""
    reverse = matrix[j][i]
    if reverse is not None and bound + reverse <= 0:
        return None
    old = matrix[i][j]
    if old is not None and old <= bound:
        return matrix
    result = [list(row) for row in matrix]
    for a in range(4):
        left = matrix[a][i]
        if left is None:
            continue
        for b in range(4):
            right = matrix[j][b]
            if right is None:
                continue
            total = left + bound + right
            if result[a][b] is None or total < result[a][b]:
                result[a][b] = total
    return tuple(tuple(row) for row in result)


def impose(matrix, constraints):
    for i, j, bound in constraints:
        matrix = constrain(matrix, i, j, bound)
        if matrix is None:
            return None
    return matrix


def real_delays(matrix):
    """Produce rational potentials after turning every strict edge into a closed one."""
    scale = lcm(*(bound.denominator for i, row in enumerate(matrix)
                  for j, bound in enumerate(row) if i != j))
    shrink = Fraction(1, 8*scale)
    result = [Fraction(0)]*4
    for _ in range(3):
        result = [min(own, *(result[i] + matrix[i][j] - shrink
                            for i in range(4) if i != j))
                  for j, own in enumerate(result)]
    assert all(result[j] - result[i] < matrix[i][j]
               for i in range(4) for j in range(4) if i != j)
    return [delay - result[0] for delay in result[1:]]


def interval_choices(a, b, cells, shifts, laps, radius, box):
    """Enumerate the overlap inequalities of simple paths spanning one gap."""
    if any(assignment[a] is not None and assignment[a] == assignment[b]
           for assignment in laps):
        return [()]
    bands = []
    starts, finishes = [], set()
    for slot, (cell, (low, high), assignment) in enumerate(zip(cells, shifts, laps), 1):
        v = cell.speed
        first = floor(v*(a-high)-radius) + 1
        stop = ceil(v*(b-low)+radius)
        for k in range(first, stop):
            index = len(bands)
            bands.append((slot, (k-radius)/v, (k+radius)/v))
            if k == assignment[a]:
                starts.append(index)
            if k == assignment[b]:
                finishes.add(index)

    neighbors = [[] for _ in bands]
    for i, (v, left_v, right_v) in enumerate(bands):
        for j in range(i+1, len(bands)):
            w, left_w, right_w = bands[j]
            if v == w:
                continue
            bounds = ((v, w, right_v-left_w), (w, v, right_w-left_v))
            if impose(box, bounds) is not None:
                neighbors[i].append((j, bounds))
                neighbors[j].append((i, bounds))

    def paths(i, seen, bounds, matrix):
        if i in finishes:
            yield tuple(sorted(set(bounds)))
            return
        for j, edge in neighbors[i]:
            if j in seen:
                continue
            updated = impose(matrix, edge)
            if updated is not None:
                yield from paths(j, seen | {j}, bounds + edge, updated)

    return sorted({path for i in starts for path in paths(i, {i}, (), box)}, key=len)


def solve_cells(cells, unit, times, intervals, radius):
    shifts = [cell.shifts(unit) for cell in cells]
    laps = [cell.laps(unit, times, radius) for cell in cells]
    box = impose(empty_bounds(), [(i, j, bound) for slot, (low, high) in enumerate(shifts, 1)
                                  for i, j, bound in [(0,slot,high), (slot,0,-low)]])
    assert box is not None
    choices = []
    for a, b in intervals:
        options = interval_choices(a, b, cells, shifts, laps, radius, box)
        if not options:
            return None
        if options != [()]:
            choices.append(options)
    choices.sort(key=len)

    states = {box}
    for options in choices:
        next_states = set()
        for matrix in states:
            for option in options:
                updated = impose(matrix, option)
                if updated is not None:
                    next_states.add(updated)
        if not next_states:
            return None
        states = next_states
    delays = real_delays(next(iter(states)))
    return [(cell.speed, -cell.speed*delay) for cell, delay in zip(cells, delays)]


def speed_limits(intervals, used, radius, work_cap):
    """Return complete integer caps when the eroded residual gives all three bounds."""
    if not intervals or not 0 < radius < Fraction(1, 6):
        return None
    length = max(b-a for a, b in intervals)
    first = floor(6*radius / ((1-6*radius)*length))
    if first < 1:
        return (0, 0, 0)
    if first > work_cap:
        return None
    delta = min(length/4, (1-2*radius)/(2*first))
    for _ in range(24):
        if not any(possible_slow_phase(v, intervals, radius, delta)
                   for v in range(1, first+1) if v not in used):
            second = ceil(4*radius / ((1-4*radius)*delta))-1
            break
        delta /= 2
    else:
        return None
    if second > work_cap:
        return None
    if second < 2:
        return (0, 0, 0)
    first = min(first, second-1)
    slower = [v for v in range(1,second+1) if v not in used]
    delta = min(length/4, Fraction(1,16*second))
    for _ in range(24):
        third = ceil(radius/delta)-1
        if third > work_cap:
            return None
        probes = sorted({t for a, b in intervals if b-a > 2*delta
                         for t in (a+delta, (a+b)/2, b-delta)})
        if probes and finite_cover(probes, radius+second*delta, slower, 2) is None:
            return first, second, third
        delta /= 2
    return None


def compatible_cells(times, speeds, radius, first_cap, second_cap):
    unit = lcm(radius.denominator, *(t.denominator for t in times))
    points = [int(time*unit) for time in times]
    width = int(radius*unit)
    full = (1 << len(times)) - 1
    cells = defaultdict(list)
    maxima = [0, 0]
    for speed in speeds:
        if speed > second_cap:
            break
        for mask, cell in cells_for_speed(speed, points, unit, width):
            cells[mask].append(cell)
            count = mask.bit_count()
            maxima[1] = max(maxima[1], count)
            if speed <= first_cap:
                maxima[0] = max(maxima[0], count)
    if not cells or not any(v <= first_cap for v in speeds):
        return unit, iter(()), 0
    fast_minimum = len(points)-sum(maxima)
    largest = maxima[1]
    for speed in speeds:
        if speed <= second_cap:
            continue
        for mask, cell in cells_for_speed(speed, points, unit, width):
            count = mask.bit_count()
            if count >= fast_minimum:
                cells[mask].append(cell)
                largest = max(largest, count)
    masks = []
    for mask, options in cells.items():
        count = mask.bit_count()
        cells[mask] = [
            cell for cell in options
            if count >= len(points)-largest-maxima[1 if cell.speed <= first_cap else 0]
        ]
        if cells[mask]:
            masks.append(mask)
    masks.sort(key=int.bit_count, reverse=True)
    support = [[] for _ in points]
    for mask in masks:
        bits = mask
        while bits:
            low = bits & -bits
            support[low.bit_length()-1].append(mask)
            bits ^= low

    def choices(missing):
        if not missing:
            return masks
        anchor = min((i for i in range(len(points)) if missing & (1 << i)),
                     key=lambda i: len(support[i]))
        return support[anchor]

    first_choices = choices(full)

    def triples():
        seen = set()
        for first in first_choices:
            after_first = full & ~first
            for second in choices(after_first):
                if second.bit_count() + largest < after_first.bit_count():
                    break
                after_second = after_first & ~second
                if after_second.bit_count() > largest:
                    continue
                for third in choices(after_second):
                    if third.bit_count() < after_second.bit_count():
                        break
                    if after_second & ~third:
                        continue
                    group = tuple(sorted((first, second, third)))
                    if group in seen:
                        continue
                    seen.add(group)
                    for candidate in product(*(cells[mask] for mask in group)):
                        speeds = sorted(cell.speed for cell in candidate)
                        if (speeds[0] > first_cap or speeds[1] > second_cap
                                or speeds[0] == speeds[1] or speeds[1] == speeds[2]):
                            continue
                        if any(group[i] == group[i+1] and candidate[i].speed > candidate[i+1].speed
                               for i in (0, 1)):
                            continue
                        yield candidate
    return unit, triples(), len(masks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("removed", type=int, nargs=3)
    parser.add_argument("--cap", type=int, default=400)
    parser.add_argument("--all-speeds", action="store_true")
    args = parser.parse_args()
    original = load_tracks(args.roster)
    removed = set(args.removed)
    survivors = [(v,p) for v,p in original if v not in removed]
    if len(original) - len(survivors) != 3:
        parser.error("supply three distinct speeds from the input")
    radius = Fraction(1,len(original)+1)
    bands, points = exposures(survivors, radius)
    intervals = residual_for(bands, ())
    times = sorted(set(points[()]) | {t for interval in intervals for t in interval})
    used = {v for v,p in survivors}
    scope = {"n": len(original), "removed": sorted(removed), "cap": args.cap,
             "probes": len(times), "positive_intervals": len(intervals),
             "all_speeds": args.all_speeds}
    if args.all_speeds:
        caps = speed_limits(intervals, used, radius, args.cap)
        if caps is None:
            print(json.dumps({**scope, "status": "cap-not-certified"}), flush=True)
            return
    else:
        caps = (args.cap,)*3
    first, second, third = caps
    scope["certified_or_imposed_caps"] = caps
    allowed = [v for v in range(1, third+1) if v not in used]
    unit, triples, masks = compatible_cells(times, allowed, radius, first, second)
    scope["masks"] = masks
    print(json.dumps({**scope, "status": "checking"}), flush=True)
    tested = 0
    for cells in triples:
        tested += 1
        helpers = solve_cells(cells, unit, times, intervals, radius)
        if helpers is None:
            if tested % 500 == 0:
                print(json.dumps({**scope, "tested": tested}), flush=True)
            continue
        tracks = survivors + helpers
        open_intervals, open_points = exposures(tracks, radius)
        if open_intervals[()] or open_points[()]:
            raise ArithmeticError("candidate is not an open cover of the whole circle")
        margin = radius/2
        while gaps(tracks, radius-margin):
            margin /= 2
        result = {**scope, "tested": tested, "status": "strict-cover", "radius": str(radius-margin),
                  "runners": [[v, str(p)] for v, p in tracks]}
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result), flush=True)
        return
    print(json.dumps({**scope, "tested": tested, "status": "excluded"}), flush=True)


if __name__ == "__main__":
    main()
