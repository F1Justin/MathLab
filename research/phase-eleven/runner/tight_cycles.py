"""Certify local phase obstructions at an exact closed cover's exposed junctions."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
import json
from pathlib import Path

from verify_cover import gaps, load_tracks


def exposed_junctions(tracks, radius):
    starts, ends = defaultdict(set), defaultdict(set)
    active = set()
    for v, shift in tracks:
        signed = shift-round(shift)
        if -radius < signed <= radius:
            active.add(v)
        for k in range(v):
            starts[((k-shift-radius)/v) % 1].add(v)
            ends[((k-shift+radius)/v) % 1].add(v)
    edges = defaultdict(dict)
    for time in sorted(starts.keys() | ends.keys()):
        active.difference_update(ends[time])
        if not active and len(ends[time]) == len(starts[time]) == 1:
            a, b = next(iter(ends[time])), next(iter(starts[time]))
            edges[a][b] = time
        active.update(starts[time])
    return edges


def find_cycle(edges):
    seen, path = set(), []

    def visit(v):
        if v in path:
            return path[path.index(v):] + [v]
        if v in seen:
            return None
        seen.add(v)
        path.append(v)
        for w in edges.get(v, {}):
            cycle = visit(w)
            if cycle:
                return cycle
        path.pop()
        return None

    for v in edges:
        cycle = visit(v)
        if cycle:
            return cycle
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    tracks = load_tracks(args.input)
    n = len(tracks)
    radius = Q(1, n+1)
    if gaps(tracks, radius):
        raise ArithmeticError("need an exact closed cover at the target radius")
    edges = exposed_junctions(tracks, radius)
    cycle = find_cycle(edges)
    result = {"n": n, "radius": str(radius), "exposed_edges": sum(map(len, edges.values())),
              "forced_cycle": cycle}
    if cycle:
        bound = min(radius, 1-2*radius)
        junctions = []
        for a, b in zip(cycle, cycle[1:]):
            time = edges[a][b]
            junctions.append(str(time))
            for v, shift in tracks:
                x = v*time+shift
                if v == a and x-round(x) != radius:
                    raise ArithmeticError("end does not match the claimed phase")
                if v == b and x-round(x) != -radius:
                    raise ArithmeticError("start does not match the claimed phase")
                if v not in (a, b):
                    gap = abs(x-round(x))-radius
                    if gap <= 0:
                        raise ArithmeticError("junction has a competing track")
                    bound = min(bound, gap)
        result["junction_times"] = junctions
        result["phase_neighborhood"] = str(bound / (8 * max(v for v, _ in tracks)))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
