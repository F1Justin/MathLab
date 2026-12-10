"""Verify the short outer list obstructions and export a closed-list relaxation."""

import argparse
from collections import deque
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("line_strip", HERE / "verify-line-strip.py")
strip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(strip)


def adjacency(order, edges):
    neighbours = [set() for _ in range(order)]
    for i, j in edges:
        neighbours[i].add(j)
        neighbours[j].add(i)
    return neighbours


def triangles(neighbours, vertices):
    for i in sorted(vertices):
        for j in sorted(neighbours[i] & vertices):
            if i < j:
                for k in sorted(neighbours[i] & neighbours[j] & vertices):
                    if j < k:
                        yield i, j, k


def closure(palettes, neighbours):
    """Propagate single available colors. Return None on an empty list."""
    domains = dict(palettes)
    if not all(domains.values()):
        return None
    queue = deque(i for i, mask in domains.items() if mask.bit_count() == 1)
    while queue:
        i = queue.popleft()
        color = domains[i]
        for j in neighbours[i]:
            if domains.get(j, 0) & color:
                domains[j] ^= color
                if not domains[j]:
                    return None
                if domains[j].bit_count() == 1:
                    queue.append(j)
    return domains


def check_cores(neighbours):
    rows = [json.loads(line) for line in (HERE / "line-strip-list-cores.jsonl").read_text().splitlines()]
    supports = json.loads((HERE / "strip-core-supports.json").read_text())
    assert len(rows) == len(supports) == 25
    singleton_conflicts = 0
    triangle_conflicts = []
    for number, (row, indices) in enumerate(zip(rows, supports)):
        allowed = {i:31 for i in indices}
        for i, color in row["core"]:
            if i in allowed:
                allowed[i] &= ~(1 << color)
        rest = closure(allowed, neighbours)
        if rest is None:
            singleton_conflicts += 1
            continue
        failed = [tr for tr in triangles(neighbours, set(indices))
                  if (rest[tr[0]] | rest[tr[1]] | rest[tr[2]]).bit_count() < 3]
        assert failed
        triangle_conflicts.append((number, failed))
    assert singleton_conflicts == 24
    assert triangle_conflicts == [(2, [(13, 24, 48)])]
    assert min(map(len, supports)) == 3 and max(map(len, supports)) == 30
    print("25 independent list obstructions on 3–30 points: 24 singleton contradictions,")
    print("and one two-color triangle (13, 24, 48) after propagation.")


def closed_list_formula(order, within, cross, triples):
    def mid(i, c):
        return 5*i+c+1

    def ban(side, i, c):
        return 5*((1+side)*order+i)+c+1

    def forced(side, i, c):
        return 5*((3+side)*order+i)+c+1

    colors = range(5)
    for i in range(order):
        yield [mid(i, c) for c in colors]
        for a, b in combinations(colors, 2):
            yield [-mid(i, a), -mid(i, b)]
    for i, j in within:
        for c in colors:
            yield [-mid(i, c), -mid(j, c)]
    for i, j in cross:
        for c in colors:
            yield [-mid(j, c), ban(0, i, c)]
            yield [-mid(i, c), ban(1, j, c)]
    for side in (0, 1):
        for i in range(order):
            yield [-ban(side, i, c) for c in colors]
            for c in colors:
                yield [-ban(side, i, d) for d in colors if d != c] + [forced(side, i, c)]
        for i, j in within:
            for c in colors:
                yield [-forced(side, i, c), ban(side, j, c)]
                yield [-forced(side, j, c), ban(side, i, c)]
        for triangle in triples:
            for a, b in combinations(colors, 2):
                yield [-ban(side, i, d) for i in triangle for d in colors if d not in (a, b)]
    # Any three different labels on this fixed middle triangle can be renamed.
    for c, i in enumerate(triples[0]):
        yield [mid(i, c)]


def write_relaxation(path, order, within, cross, triples):
    clauses = 23*order + 25*len(within) + 10*len(cross) + 20*len(triples) + 3
    actual = 0
    with path.open("w") as file:
        print(f"p cnf {25*order} {clauses}", file=file)
        for clause in closed_list_formula(order, within, cross, triples):
            print(*clause, 0, file=file)
            actual += 1
    assert actual == clauses
    print(f"Middle-layer relaxation: {25*order} variables, {clauses} clauses, {len(triples)} triangles.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--write-cnf", type=Path)
    args = parser.parse_args()
    points, voltages = strip.voltage_graph(strip.seed.read_seeds(args.inputs))
    order = len(points)
    within = sorted((i, j) for i, j, k in voltages if k == 0)
    cross = sorted((i, j) if k == 1 else (j, i) for i, j, k in voltages if k)
    neighbours = adjacency(order, within)
    check_cores(neighbours)
    if args.write_cnf:
        triples = list(triangles(neighbours, set(range(order))))
        write_relaxation(args.write_cnf, order, within, cross, triples)


if __name__ == "__main__":
    main()
