"""Decide strict two-helper coverage from endpoint cells and one delay difference."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import count
import json
from math import ceil, floor, lcm
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
for phase in ("phase-eleven", "phase-eleven/quartic-colouring", "phase-eleven/linear-rank-interlacing"):
    sys.path.insert(0, str(research / phase / "runner"))

from multitrack import residual_for
from one_after_two import exposures
from one_to_two import speed_bounds
from verify_cover import gaps, load_tracks


@dataclass(frozen=True)
class Cell:
    speed: int
    left: int
    right: int

    def shifts(self, unit):
        return -Fraction(self.right, unit*self.speed), -Fraction(self.left, unit*self.speed)

    def laps(self, unit, times, radius):
        phase = Fraction(self.left + self.right, 2*unit)
        result = {}
        for time in times:
            position = self.speed*time + phase
            lap = round(position)
            result[time] = lap if abs(position - lap) < radius else None
        return result


def cells_for_speed(speed, moments, unit, half_band):
    events = {0: 0, unit: 0}
    mask = 0
    for j, moment in enumerate(moments):
        left = (-speed*moment - half_band) % unit
        right = (-speed*moment + half_band) % unit
        bit = 1 << j
        events[left] = events.get(left, 0) ^ bit
        events[right] = events.get(right, 0) ^ bit
        if left > right:
            mask |= bit
    positions = sorted(events)
    for left, right in zip(positions, positions[1:]):
        mask ^= events[left]
        yield mask, Cell(speed, left, right)


def intersect_open(current, options):
    pieces = sorted((max(a, c), min(b, d)) for a, b in current for c, d in options
                    if max(a, c) < min(b, d))
    result = []
    for a, b in pieces:
        if result and a < result[-1][1]:
            result[-1] = result[-1][0], max(b, result[-1][1])
        else:
            result.append((a, b))
    return result


def solve_cells(slow, fast, unit, times, required, radius):
    shifts_s = slow.shifts(unit)
    shifts_f = fast.shifts(unit)
    lo, hi = shifts_f[0] - shifts_s[1], shifts_f[1] - shifts_s[0]
    feasible = [(lo, hi)]
    arcs_s = slow.laps(unit, times, radius)
    arcs_f = fast.laps(unit, times, radius)
    v, w = slow.speed, fast.speed
    for a, b in required:
        if a == b:
            continue
        sa, sb = arcs_s[a], arcs_s[b]
        fa, fb = arcs_f[a], arcs_f[b]
        if (sa is not None and sa == sb) or (fa is not None and fa == fb):
            continue
        options = []
        if sa is not None and fb is not None:
            options.append((lo, (sa + radius)/v - (fb - radius)/w))
        if fa is not None and sb is not None:
            options.append(((sb - radius)/v - (fa + radius)/w, hi))
        if fa is not None and fb is not None:
            # A component containing distinct fast arcs needs one slow bridge.
            first_end = (fa + radius)/w
            last_start = (fb - radius)/w
            first_lap = floor(v*(lo + last_start) - radius) + 1
            after_last_lap = ceil(v*(hi + first_end) + radius)
            for lap in range(first_lap, after_last_lap):
                options.append(((lap - radius)/v - first_end, (lap + radius)/v - last_start))
        feasible = intersect_open(feasible, options)
        if not feasible:
            return None
    d = sum(feasible[0])/2
    tau = (max(shifts_s[0], shifts_f[0] - d) + min(shifts_s[1], shifts_f[1] - d))/2
    return [(v, -v*tau), (w, -w*(tau + d))]


def find_helpers(times, required, allowed, slow_cap, radius):
    unit = lcm(radius.denominator, *(time.denominator for time in times))
    points = [int(time*unit) for time in times]
    half_band = int(radius*unit)
    target = (1 << len(points)) - 1
    cells = defaultdict(list)
    for speed in allowed:
        for mask, cell in cells_for_speed(speed, points, unit, half_band):
            cells[mask].append(cell)
    supports = [set() for _ in points]
    for mask in cells:
        bits = mask
        while bits:
            bit = bits & -bits
            supports[bit.bit_length()-1].add(mask)
            bits ^= bit
    tested = 0
    for a_mask, slow_cells in cells.items():
        if not slow_cells or slow_cells[0].speed > slow_cap:
            continue
        missing = target ^ a_mask
        if missing:
            anchor = min((i for i in range(len(points)) if missing & (1 << i)),
                         key=lambda i: len(supports[i]))
            other_masks = supports[anchor]
        else:
            other_masks = cells.keys()
        for b_mask in other_masks:
            if missing & ~b_mask:
                continue
            for slow in slow_cells:
                if slow.speed > slow_cap:
                    break
                for fast in cells[b_mask]:
                    if fast.speed <= slow.speed:
                        continue
                    tested += 1
                    solution = solve_cells(slow, fast, unit, times, required, radius)
                    if solution is not None:
                        return solution, tested, len(cells)
    return None, tested, len(cells)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("removed", type=int, nargs=2)
    parser.add_argument("--work-cap", default=15000, type=int)
    args = parser.parse_args()
    roster = load_tracks(args.input)
    n = len(roster)
    if len(set(args.removed)) != 2 or not set(args.removed) <= {v for v, _ in roster}:
        parser.error("provide two distinct speeds in the input")
    radius = Fraction(1, n+1)
    if radius >= Fraction(1, 4):
        parser.error("the helper arc argument requires radius below one quarter")
    survivors = [(v, p) for v, p in roster if v not in args.removed]
    forbidden = {v for v, _ in survivors}
    intervals, points = exposures(survivors, radius)
    residual = residual_for(intervals, ())
    isolated = [(p, p) for p in points[()] if not any(a <= p <= b for a, b in residual)]
    required = sorted(residual + isolated)
    times = sorted({t for interval in required for t in interval})
    record = {"n": n, "removed": args.removed, "threshold": str(radius),
              "positive_intervals": len(residual), "isolated": len(isolated),
              "required_endpoints": len(times)}
    if not residual:
        # A multiple of the point denominators puts a strict arc at every point.
        denominator = lcm(*(p.denominator for p in times))
        speed = next(denominator*k for k in count(1) if denominator*k not in forbidden)
        other = next(k for k in count(1) if k != speed and k not in forbidden)
        helpers = [(speed, Fraction(0)), (other, Fraction(0))]
    else:
        slow_cap, fast_cap, erosion = speed_bounds(residual, radius, forbidden)
        record.update(slow_cap=slow_cap, fast_cap=fast_cap, erosion=str(erosion))
        print(json.dumps(record), flush=True)
        if fast_cap is None or fast_cap > args.work_cap:
            print(json.dumps({"status": "bound-incomplete"}), flush=True)
            return
        allowed = [v for v in range(1, max(slow_cap, fast_cap)+1) if v not in forbidden]
        helpers, tested, mask_count = find_helpers(times, required, allowed, slow_cap, radius)
        record.update(phase_cell_pairs=tested, endpoint_masks=mask_count)
    if helpers is None:
        print(json.dumps({**record, "status": "excluded"}), flush=True)
        return
    tracks = survivors + helpers
    open_intervals, open_points = exposures(tracks, radius)
    if open_intervals[()] or open_points[()]:
        raise ArithmeticError("candidate is not an open cover of the whole circle")
    margin = radius/2
    while gaps(tracks, radius-margin):
        margin /= 2
    record.update(status="strict-cover", radius=str(radius-margin),
                  runners=[[v, str(p)] for v, p in tracks])
    args.output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record), flush=True)


if __name__ == "__main__":
    main()
