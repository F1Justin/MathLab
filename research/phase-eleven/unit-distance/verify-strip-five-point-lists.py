"""Reconstruct every five-point list obstruction shape in a line-strip layer."""

import argparse
from collections import defaultdict
from hashlib import sha256
import importlib.util
from itertools import combinations, product
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("five_point_patches", HERE / "verify-strip-triangle-patches.py")
patches = importlib.util.module_from_spec(spec)
spec.loader.exec_module(patches)
COLORS = range(5)
PAIRS = tuple(combinations(COLORS, 2))


def induced_pentagons(neighbours):
    for a, around in enumerate(neighbours):
        for b in sorted(around):
            if b <= a:
                continue
            for c in sorted(neighbours[b] - around):
                if c <= a:
                    continue
                for d in sorted(neighbours[c] - around - neighbours[b]):
                    if d <= a or d == b:
                        continue
                    for e in sorted((neighbours[d] & around) - neighbours[b] - neighbours[c]):
                        if e > b:
                            yield a, b, c, d, e


def induced_bowties(neighbours, triples):
    triangle_wings = defaultdict(list)
    for triple in triples:
        for i in triple:
            triangle_wings[i].append(tuple(j for j in triple if i != j))
    for i, pairs in sorted(triangle_wings.items()):
        for (p, q), (r, s) in combinations(pairs, 2):
            if len({p, q, r, s}) == 4 and not ({r, s} & (neighbours[p] | neighbours[q])):
                yield i, p, q, r, s


def validate_examples(neighbours, pentagons, bowties):
    assert len(pentagons) == len({frozenset(cycle) for cycle in pentagons}) == 8250
    for cycle in pentagons:
        assert all(j in neighbours[i] for i, j in zip(cycle, cycle[1:] + cycle[:1]))
        assert sum(len(neighbours[i] & set(cycle)) for i in cycle) == 10
    assert len(bowties) == len({frozenset(bowtie) for bowtie in bowties}) == 3605
    sample = (1, 2, 3, 45, 72)
    assert sample in bowties
    lists = ((0, 1), (0, 2), (0, 2), (1, 2), (1, 2))
    for row in product(*lists):
        colors = dict(zip(sample, row, strict=True))
        assert any(colors[i] == colors[j] for i, j in combinations(sample, 2) if j in neighbours[i])
    assert (0, 3, 1, 7, 6) in pentagons


def pair_clauses(order, base_variables, triples, pentagons):
    def ban(side, vertex, color):
        return 5*((side+1)*order + vertex)+color+1

    def confined(side, vertex, pair_index):
        return base_variables + len(PAIRS)*(side*order + vertex)+pair_index+1

    for side in range(2):
        for vertex in range(order):
            for k, pair in enumerate(PAIRS):
                yield [-ban(side, vertex, c) for c in COLORS if c not in pair] + [confined(side, vertex, k)]
        for triple in triples:
            for w in triple:
                a, b = [i for i in triple if i != w]
                for k, pair in enumerate(PAIRS):
                    condition = [-confined(side, a, k), -confined(side, b, k)]
                    for color in pair:
                        yield condition + [ban(side, w, color)]
        for cycle in pentagons:
            for k in range(len(PAIRS)):
                yield [-confined(side, vertex, k) for vertex in cycle]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--write-cnf", type=Path)
    args = parser.parse_args()
    lists = patches.strip_lists
    strip = lists.strip
    points, voltages = strip.voltage_graph(strip.seed.read_seeds(args.inputs))
    order = len(points)
    within = sorted((i, j) for i, j, k in voltages if not k)
    cross = sorted((i, j) if k == 1 else (j, i) for i, j, k in voltages if k)
    neighbours = lists.adjacency(order, within)
    triples = list(lists.triangles(neighbours, set(range(order))))
    three_triangle = patches.identify_patches(triples, neighbours)
    pentagons = list(induced_pentagons(neighbours))
    bowties = list(induced_bowties(neighbours, triples))
    validate_examples(neighbours, pentagons, bowties)
    print(f"8250 induced pentagons, 3605 bowties, {len(three_triangle)} induced three-triangle patches.")
    if args.write_cnf:
        clauses = list(lists.closed_list_formula(order, within, cross, triples))
        clauses.extend(patches.patch_clauses(order, three_triangle))
        base_variables = 25*order + 2*len(three_triangle)*60
        clauses.extend(pair_clauses(order, base_variables, triples, pentagons))
        variables = base_variables + 2*order*len(PAIRS)
        assert (variables, len(clauses)) == (52410, 509763)
        with args.write_cnf.open("w") as file:
            print(f"p cnf {variables} {len(clauses)}", file=file)
            for clause in clauses:
                print(*clause, 0, file=file)
        print(f"{variables} variables, {len(clauses)} clauses, SHA-256 "
              f"{sha256(args.write_cnf.read_bytes()).hexdigest()}.")


if __name__ == "__main__":
    main()
