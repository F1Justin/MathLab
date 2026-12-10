"""Test replacing one frozen track with two tracks of unrestricted speeds."""

import argparse
from fractions import Fraction
from itertools import count
import json
from math import lcm
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/quartic-colouring/runner"))
sys.path.insert(0, str(research / "phase-eleven/runner"))

from multitrack import cut_search, exposed_intervals, residual_for
from verify_cover import gaps, load_tracks


def possible_slow_phase(speed, residual, radius, slack):
    interval = None
    for a, b in residual:
        if b - a <= 2 * slack:
            continue
        length = 2 * radius - speed * (b - a - 2 * slack)
        if length < 0:
            return False
        start = (-speed * (a + slack) - radius) % 1
        if interval is None:
            interval = start, start + length
            continue
        left, right = interval
        start = left + (start - left) % 1
        if start - 1 + length >= left:
            start -= 1
        interval = max(left, start), min(right, start + length)
        if interval[0] > interval[1]:
            return False
    return True


def speed_bounds(residual, radius, forbidden):
    longest = max(b - a for a, b in residual)
    slow_cap = (4 * radius) // ((1 - 4 * radius) * longest)
    slack = longest / 4
    for _ in range(40):
        reduced_cap = min(slow_cap, (2 * radius) // (longest - 2 * slack))
        if not any(
            possible_slow_phase(v, residual, radius, slack)
            for v in range(1, reduced_cap + 1)
            if v not in forbidden
        ):
            ratio = 2 * radius / slack
            fast_cap = (ratio.numerator - 1) // ratio.denominator
            return slow_cap, fast_cap, slack
        slack /= 2
    return slow_cap, None, None


def endpoint_capacity(residual, radius, speeds):
    probes = sorted({t for gap in residual for t in gap})
    period = lcm(radius.denominator, *(t.denominator for t in probes))
    times = [int(t * period) for t in probes]
    length = int(2 * radius * period)
    largest = 0
    for speed in speeds:
        positions = sorted(speed * time % period for time in times)
        lifted = positions + [position + period for position in positions]
        right = 0
        for left, start in enumerate(positions):
            while right < left + len(positions) and lifted[right] - start <= length:
                right += 1
            largest = max(largest, right - left)
    return len(probes), largest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--radius", required=True, type=Fraction)
    parser.add_argument("--phase-half-width", type=Fraction, default=Fraction(0))
    parser.add_argument("--rounds", type=int, default=10)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--remove", type=int, nargs="+", default=[])
    parser.add_argument("--work-cap", type=int, default=150000)
    args = parser.parse_args()
    radius = args.radius
    width = args.phase_half_width
    if not 0 < radius < Fraction(1, 4) or not 0 <= width < Fraction(1, 2) - radius:
        parser.error("invalid radius or phase half width")

    original = load_tracks(args.input)
    if set(args.remove) - {v for v, _ in original}:
        parser.error("every selected removal speed must occur in the input")
    enlarged = radius + width
    index = exposed_intervals(original, enlarged, 1)
    choices = [
        (v, residual_for(index, (v,)))
        for v, _ in original if not args.remove or v in args.remove
    ]
    choices.sort(key=lambda item: (sum(b - a for a, b in item[1]), item[0]))
    terminal = args.offset + args.limit if args.limit is not None else None
    counts = {}
    for removed, residual in choices[args.offset:terminal]:
        survivors = [(v, phase) for v, phase in original if v != removed]
        forbidden = {v for v, _ in survivors}
        record = {"removed": removed, "gaps": len(residual)}
        helpers = None
        if not residual:
            helpers, status = (), "covered"
        else:
            slow_cap, fast_cap, slack = speed_bounds(residual, radius, forbidden)
            record.update(slow_cap=slow_cap, fast_cap=fast_cap, erosion=str(slack))
            if fast_cap is None or fast_cap > args.work_cap:
                status = "cap-not-run"
            else:
                allowed = [v for v in range(1, fast_cap + 1) if v not in forbidden]
                probes, capacity = endpoint_capacity(residual, radius, allowed)
                record.update(probes=probes, endpoint_capacity=capacity)
                if 2 * capacity < probes:
                    status = "point-capacity"
                else:
                    helpers, status, rounds, probes = cut_search(
                        residual, radius, allowed, 2, args.rounds
                    )
                    record.update(rounds=rounds, final_probes=probes)
        if helpers is not None:
            used = forbidden | {v for v, _ in helpers}
            extra = (v for v in count(1) if v not in used)
            helpers = (*helpers, *((next(extra), Fraction(0)) for _ in range(2 - len(helpers))))
            augmented = [*survivors, *helpers]
            if not width and gaps(augmented, radius):
                raise ArithmeticError("exact merge did not verify the proposed cover")
            payload = {
                "n": len(augmented), "radius": str(radius),
                "phase_half_width": str(width), "removed": removed,
                "runners": [[v, str(phase)] for v, phase in augmented],
            }
            args.output.write_text(json.dumps(payload, indent=2) + "\n")
            status = "enlarged-cover" if width else "covered"
            print(json.dumps({**record, "status": status, "added": [v for v, _ in helpers]}), flush=True)
            return
        counts[status] = counts.get(status, 0) + 1
        print(json.dumps({**record, "status": status}), flush=True)
    print(json.dumps({"radius": str(radius), "phase_half_width": str(width),
                      "total": sum(counts.values()), "statuses": counts}), flush=True)


if __name__ == "__main__":
    main()
