"""Search a rational residual by exact finite point covers and gap cuts."""

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "phase-eleven/runner"))
from verify_cover import gaps, load_tracks


def phase_cells(probes, radius, speeds):
    """Return one phase per covered-point mask per speed, including ties."""
    unit = lcm(radius.denominator, *(p.denominator for p in probes))
    time = [int(p * unit) for p in probes]
    width = int(radius * unit)
    by_mask = {}
    for speed in speeds:
        events = {}
        active = 0
        for i, point in enumerate(time):
            left = (-speed * point - width) % unit
            right = (-speed * point + width) % unit
            bit = 1 << i
            if left > right:
                active |= bit
            events[left] = events.get(left, 0) | bit
            events[right] = events.get(right, 0) | bit
        coords = sorted(events)
        coords.append(coords[0] + unit)
        cells = {}
        for left, right in zip(coords, coords[1:]):
            changed = events[left]
            tied = active | changed
            if tied:
                cells.setdefault(tied, (0, 2 * left))
            active ^= changed
            if active and (right - left) > cells.get(active, (0, 0))[0]:
                cells[active] = (right - left, (left + right) % (2 * unit))
        for mask, (length, midpoint) in cells.items():
            by_mask.setdefault(mask, []).append((speed, midpoint, length))
    return by_mask, unit


def finite_cover(probes, radius, speeds, count):
    by_mask, unit = phase_cells(probes, radius, speeds)
    masks = sorted(by_mask, key=int.bit_count, reverse=True)
    support = [[] for _ in probes]
    for mask in masks:
        members = mask
        while members:
            bit = members & -members
            support[bit.bit_length() - 1].append(mask)
            members ^= bit

    @lru_cache(maxsize=65536)
    def search(uncovered, used, left):
        if not uncovered:
            return ()
        if not left or not masks or uncovered.bit_count() > masks[0].bit_count() * left:
            return None
        bits = [i for i in range(len(probes)) if (uncovered >> i) & 1]
        anchor = min(bits, key=lambda i: len(support[i]))
        needed = uncovered.bit_count()
        for mask in support[anchor]:
            if left == 1 and uncovered & ~mask:
                continue
            if mask.bit_count() + (left - 1) * masks[0].bit_count() < needed:
                break
            # If more than count distinct speeds realize one mask, any count
            # suffice for the finite cover. Keep the widest phase cells first.
            for v, phase, _ in by_mask[mask]:
                if v in used:
                    continue
                extension = search(uncovered & ~mask, tuple(sorted((*used, v))), left-1)
                if extension is not None:
                    return ((v, Fraction(phase, 2 * unit)), *extension)
        return None

    for variants in by_mask.values():
        variants.sort(key=lambda item: item[2], reverse=True)
        del variants[count:]
    return search((1 << len(probes)) - 1, (), count)


def cut_search(residual, radius, speeds, count, rounds):
    probes = {a for a, _ in residual} | {b for _, b in residual}
    for iteration in range(rounds + 1):
        if not probes:
            return (), "covered", iteration, 0
        tracks = finite_cover(sorted(probes), radius, speeds, count)
        if tracks is None:
            return None, "point-obstruction", iteration, len(probes)
        holes = intersect(residual, gaps(tracks, radius))
        if not holes:
            return tracks, "covered", iteration + 1, len(probes)
        probes.update((a + b) / 2 for a, b in holes)
    return None, "round-limit", rounds + 1, len(probes)


def intersect(first, second):
    result = []
    i = j = 0
    while i < len(first) and j < len(second):
        a, b = first[i]
        c, d = second[j]
        if max(a, c) < min(b, d):
            result.append((max(a, c), min(b, d)))
        if b <= d:
            i += 1
        else:
            j += 1
    return result


def exposed_intervals(tracks, radius, count):
    events = defaultdict(list, {Fraction(0): [], Fraction(1): []})
    for speed, phase in tracks:
        phase %= 1
        for k in range(speed + 2):
            a = max(0, (k-phase-radius)/speed)
            b = min(1, (k-phase+radius)/speed)
            if a < b:
                events[a].append(speed)
                events[b].append(speed)
    active = set()
    previous = Fraction(0)
    by_support = defaultdict(list)
    for time in sorted(events):
        if previous < time and len(active) <= count:
            by_support[tuple(sorted(active))].append((previous, time))
        for speed in events[time]:
            active.symmetric_difference_update((speed,))
        previous = time
    if active:
        raise ArithmeticError("unbalanced coverage events")
    return by_support


def subsets(group):
    return (key for size in range(len(group)+1) for key in combinations(group, size))


def residual_for(index, removed):
    residual = []
    for a, b in sorted(interval for key in subsets(removed) for interval in index.get(key, ())):
        if residual and residual[-1][1] == a:
            residual[-1] = residual[-1][0], b
        else:
            residual.append((a, b))
    return residual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--radius", type=Fraction)
    parser.add_argument("--speed-cap", type=int, required=True)
    parser.add_argument("--count", type=int, default=2)
    parser.add_argument("--drop-extra", type=int, choices=(0, 1), default=0)
    parser.add_argument("--rounds", type=int, default=12)
    parser.add_argument("--include", type=int, nargs="+", default=[])
    parser.add_argument("--pool", type=int, nargs="+", default=[])
    parser.add_argument("--limit", type=int)
    args = parser.parse_args()
    original = load_tracks(args.input)
    n = len(original) - args.drop_extra
    radius = args.radius or Fraction(1_000_000, 1_000_000 * (n+1) + 1)
    if not 0 < radius < Fraction(1, n+1):
        parser.error("a positive radius below 1/(n+1) is required")
    if not 1 <= args.count <= n or args.speed_cap < n:
        parser.error("invalid replacement count or speed cap")
    known = {v for v, _ in original}
    if set(args.include + args.pool) - known:
        parser.error("specified removal speeds must occur in the input")
    pool = sorted(set(args.pool) or known)
    removed_count = args.count + args.drop_extra
    index = exposed_intervals(original, radius, removed_count)
    mass = {key: sum(b-a for a, b in intervals) for key, intervals in index.items()}
    cases = (removed for removed in combinations(pool, removed_count)
             if not args.include or set(removed).intersection(args.include))
    cases = sorted(cases, key=lambda removed: sum(mass.get(key, 0) for key in subsets(removed)))
    totals = {}
    samples = cuts = checked = 0
    for removed in cases[:args.limit]:
        core = [(v, p) for v, p in original if v not in removed]
        allowed = [v for v in range(1, args.speed_cap + 1) if v not in known - set(removed)]
        residual = residual_for(index, removed)
        replacement, status, rounds, points = cut_search(
            residual, radius, allowed, args.count, args.rounds)
        totals[status] = totals.get(status, 0) + 1
        cuts += rounds
        samples = max(samples, points)
        checked += 1
        if replacement is not None:
            fresh = [v for v in allowed if all(v != w for w, _ in replacement)]
            extra = [(v, Fraction(0)) for v in fresh[:args.count-len(replacement)]]
            final = sorted([*core, *replacement, *extra])
            if len(final) != n or gaps(final, radius):
                raise ArithmeticError("exact independent merge rejected the result")
            payload = {"n": n, "radius": str(radius), "runners": [[v, str(p)] for v, p in final],
                       "removed": list(removed), "replacement": [v for v, _ in (*replacement, *extra)]}
            args.output.write_text(json.dumps(payload, indent=2) + "\n")
            print(json.dumps({"n": n, "covered": True, "removed": removed, "radius": str(radius),
                              "added": payload["replacement"], "cores": checked,
                              "points": points, "rounds": rounds}), flush=True)
            return
        if status == "round-limit" or checked % 25 == 0:
            print(json.dumps({"n": n, "cores": checked, "last_removed": removed,
                              "last_status": status, "totals": totals}), flush=True)
    print(json.dumps({"n": n, "covered": False, "radius": str(radius), "speed_cap": args.speed_cap,
                      "cores": checked, "eligible_cores": len(cases), "totals": totals,
                      "maximum_points": samples, "cuts": cuts}),
          flush=True)


if __name__ == "__main__":
    main()
