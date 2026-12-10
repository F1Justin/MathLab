"""Exhaustive phase-box search with integer arc endpoints and difference bounds."""
import argparse
from bisect import bisect_right
from fractions import Fraction
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "phase-eleven/runner"))
from verify_cover import gaps, load_tracks


class SearchLimit(Exception):
    pass


def arc_gaps(intervals, period):
    right = 0
    for a, b in sorted(intervals):
        if a > right:
            if right < period:
                yield right, min(period, a)
            if a >= period:
                return
        right = max(right, b)
        if right >= period:
            return
    if right < period:
        yield right, period


def extended(matrix, edges):
    """Close the graph after each new edge. None signals a negative cycle."""
    result = matrix
    for i, j, weight in edges:
        if result[j][i] + weight < 0:
            return None
        if result[i][j] <= weight:
            continue
        outgoing = result[j]
        updated = []
        for row in result:
            left = row[i] + weight
            updated.append([min(a, left + b) for a, b in zip(row, outgoing)])
        result = updated
    return result


def permits(matrix, edges):
    if not edges:
        return True
    if any(matrix[j][i] + weight < 0 for i, j, weight in edges):
        return False
    indices = sorted({v for i, j, _ in edges for v in (i, j)})
    renumber = {v: i for i, v in enumerate(indices)}
    return extended(
        [[matrix[i][j] for j in indices] for i in indices],
        ((renumber[i], renumber[j], weight) for i, j, weight in edges),
    ) is not None


class PhaseBox:
    def __init__(self, tracks, radius, width, node_limit):
        self.anchor = len(tracks)
        self.speeds = [v for v, _ in tracks]
        self.speed_lcm = lcm(*self.speeds)
        self.period = self.speed_lcm * lcm(
            radius.denominator, width.denominator, *(p.denominator for _, p in tracks)
        )
        self.nodes = 0
        self.node_limit = node_limit
        self.bounds = []
        self.arcs = []
        cores = []
        for i, (v, phase) in enumerate(tracks):
            phase %= 1
            unit = self.period // v
            shift = int(width * unit)
            self.bounds.append(shift)
            for k in range(-1, v + 2):
                left = int((k - phase - radius) * unit)
                right = int((k - phase + radius) * unit)
                if left - shift <= self.period and right + shift >= 0:
                    self.arcs.append((i, left, right))
                    if left + shift <= right - shift:
                        cores.append((left + shift, right - shift))
        self.components = list(arc_gaps(cores, self.period))
        self.starts = [a for a, _ in self.components]
        self.bounds.append(0)
        self.box = [
            [a + b if i != j else 0 for j, b in enumerate(self.bounds)]
            for i, a in enumerate(self.bounds)
        ]
        self.clauses = {}

    def center(self, matrix):
        """A feasible potential nearest the nominal center in weighted sup norm."""
        # In this denominator, the weight of shift i is speed_lcm / speed_i.
        weights = [self.speed_lcm // v for v in self.speeds] + [0]
        num, den = 0, 1
        for i, row in enumerate(matrix):
            for j, bound in enumerate(row):
                weight = weights[i] + weights[j]
                if -bound * den > num * weight:
                    num, den = -bound, weight
        left = [-num * weight for weight in weights]
        right = [-value for value in left]
        potential = []
        for i in range(self.anchor):
            lower = max(left[j] - den * matrix[i][j] for j in range(self.anchor + 1))
            upper = min(right[j] + den * matrix[j][i] for j in range(self.anchor + 1))
            potential.append(lower + upper)
        return potential, 2 * den

    def options(self, left, right):
        candidates = [
            (i, a, b) for i, a, b in self.arcs
            if a - self.bounds[i] <= right and b + self.bounds[i] >= left
        ]
        if len(candidates) > 28:
            raise SearchLimit("component arc limit")
        anchor = self.anchor
        choices = set()
        visited = 0

        def walk(index, edges, used):
            nonlocal visited
            visited += 1
            if visited > 30000 or len(choices) > 1500:
                raise SearchLimit("component chain limit")
            i, _, end = candidates[index]
            last = (i, anchor, end - right)
            terminal = edges + (last,)
            if permits(self.box, terminal):
                needed = frozenset(e for e in terminal if self.box[e[0]][e[1]] > e[2])
                choices.add(tuple(sorted(needed)))
            if self.box[i][anchor] <= end - right:
                return
            for next_index, (j, start, stop) in enumerate(candidates):
                if next_index in used:
                    continue
                if stop + self.box[i][j] <= end or start - self.box[j][i] > end:
                    continue
                link = edges + ((i, j, end - start), (j, i, stop - end))
                if permits(self.box, link):
                    walk(next_index, link, used | {next_index})

        for index, (i, a, b) in enumerate(candidates):
            first = ((anchor, i, left - a), (i, anchor, b - left))
            if permits(self.box, first):
                walk(index, first, {index})
        return sorted(choices)

    def search(self, matrix):
        self.nodes += 1
        if self.nodes > self.node_limit:
            raise SearchLimit("branch limit")
        shifts, scale = self.center(matrix)
        missing = arc_gaps(
            ((a * scale + shifts[i], b * scale + shifts[i]) for i, a, b in self.arcs),
            scale * self.period,
        )
        found_gap = False
        split = None
        for a, b in missing:
            found_gap = True
            index = bisect_right(self.starts, Fraction(a + b, 2 * scale)) - 1
            assert index >= 0 and a + b < 2 * scale * self.components[index][1]
            if index not in self.clauses:
                try:
                    self.clauses[index] = self.options(*self.components[index])
                except SearchLimit:
                    self.clauses[index] = None
            choices = self.clauses[index]
            if choices is None:
                continue
            compatible = [choice for choice in choices if permits(matrix, choice)]
            if not compatible:
                return None
            if split is None or len(compatible) < len(split):
                split = compatible
        if not found_gap:
            return [Fraction(value, scale * self.period) for value in shifts]
        if split is None:
            raise SearchLimit("component chain limit")
        for choice in split:
            assert any(matrix[i][j] > bound for i, j, bound in choice)
            branch = extended(matrix, choice)
            assert branch is not None
            answer = self.search(branch)
            if answer is not None:
                return answer
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seed", type=Path)
    parser.add_argument("ratios", type=Fraction, nargs="+")
    parser.add_argument("--threshold", action="store_true")
    parser.add_argument("--limit", type=int, default=2000)
    args = parser.parse_args()
    tracks = load_tracks(args.seed)
    radius = Fraction(1, len(tracks) + 1)
    if not args.threshold:
        radius -= Fraction(1, 10**11)
    for ratio in args.ratios:
        width = radius * ratio
        if width < 0 or radius + width >= 1:
            parser.error("require a nonnegative width and radius plus width below 1")
        box = PhaseBox(tracks, radius, width, args.limit)
        try:
            shifts = box.search(box.box)
        except SearchLimit as error:
            print("INCOMPLETE", args.seed.name, radius, ratio, box.nodes, str(error), flush=True)
            continue
        if shifts is None:
            print("EXCLUDED", args.seed.name, radius, ratio, box.nodes, flush=True)
        else:
            result = [(v, p - v*delay) for (v, p), delay in zip(tracks, shifts, strict=True)]
            assert all(abs(v * delay) <= width for (v, _), delay in zip(tracks, shifts, strict=True))
            assert not gaps(result, radius)
            print("COVER", args.seed.name, radius, ratio, box.nodes, flush=True)
            for v, p in result:
                print(v, p % 1)


if __name__ == "__main__":
    main()
