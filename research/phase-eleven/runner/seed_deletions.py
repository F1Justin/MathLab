"""Remove one track, or remove a ranked pair and complete it with one track."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path

from one_track_surgery import allowed_phase
from verify_cover import gaps, load_tracks


def exposed_mass(tracks, radius):
    events = defaultdict(list)
    events[Q(0)] = []
    events[Q(1)] = []
    for speed, phase in tracks:
        phase %= 1
        for k in range(speed + 2):
            left = max(0, (k-phase-radius)/speed)
            right = min(1, (k-phase+radius)/speed)
            if left < right:
                events[left].append(speed)
                events[right].append(speed)
    uncovered = defaultdict(Q)
    active = set()
    previous = Q(0)
    for time in sorted(events):
        if len(active) <= 2 and previous < time:
            uncovered[tuple(sorted(active))] += time - previous
        for speed in events[time]:
            active.symmetric_difference_update((speed,))
        previous = time
    if active:
        raise ArithmeticError("unbalanced interval sweep")
    return uncovered


def save(tracks, removed, radius, path):
    if gaps(tracks, radius):
        raise ArithmeticError("independent exact cover check failed")
    data = {"n": len(tracks), "radius": str(radius), "removed": list(removed),
            "runners": [[v, str(s)] for v, s in tracks]}
    path.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"found": True, "n": len(tracks), "radius": str(radius), "removed": removed}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--pair-limit", type=int, default=12)
    args = parser.parse_args()
    tracks = load_tracks(args.input)
    n = len(tracks)-1
    radius = Q(200, 200*(n+1)+1)
    masses = exposed_mass(tracks, radius)
    speeds = {v for v, _ in tracks}

    def cost(group):
        return sum(masses[sub] for i in range(len(group)+1) for sub in combinations(group, i))

    ordered = sorted(speeds, key=lambda speed: (cost((speed,)), speed))
    best = cost((ordered[0],))
    if best == 0:
        save([track for track in tracks if track[0] != ordered[0]], (ordered[0],), radius, args.output)
        return

    pairs = sorted(combinations(sorted(speeds), 2), key=cost)
    for a, b in pairs[:args.pair_limit]:
        core = [track for track in tracks if track[0] not in (a, b)]
        holes = sorted(gaps(core, radius), key=lambda ab: ab[0]-ab[1])
        if not holes:
            save(core + [(a, Q(0))], (a, b), radius, args.output)
            return
        vmax = int(2*radius/(holes[0][1]-holes[0][0]))
        used = speeds - {a, b}
        for v in range(1, vmax+1):
            if v in used:
                continue
            phase = allowed_phase(v, radius, holes)
            if phase is not None:
                save(core + [(v, phase)], (a, b), radius, args.output)
                return
    print(json.dumps({"found": False, "n": n, "radius": str(radius),
                      "best_deletion": ordered[0], "deletion_uncovered_time": float(best),
                      "best_pair": pairs[0], "best_pair_uncovered_time": float(cost(pairs[0])),
                      "pairs_checked": min(args.pair_limit, len(pairs))}))


if __name__ == "__main__":
    main()
