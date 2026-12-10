"""Verify triangle patches and export their stronger middle-layer relaxation."""

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import importlib.util
from itertools import combinations, permutations, product
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "strip_lists", HERE / "verify-strip-list-propagation.py"
)
strip_lists = importlib.util.module_from_spec(spec)
spec.loader.exec_module(strip_lists)
COLORS = range(5)


def triangle_components(triangles):
    by_edges = defaultdict(list)
    for triangle in triangles:
        for edge in combinations(triangle, 2):
            by_edges[edge].append(triangle)
    next_to = {t: set() for t in triangles}
    for across_edge in by_edges.values():
        assert len(across_edge) <= 2
        if len(across_edge) == 2:
            a, b = across_edge
            next_to[a].add(b)
            next_to[b].add(a)
    unused = set(triangles)
    while unused:
        root = min(unused)
        pending = [root]
        unused.remove(root)
        for triangle in pending:
            children = next_to[triangle] & unused
            unused.difference_update(children)
            pending.extend(sorted(children))
        yield pending, next_to


def identify_patches(triangles, neighbours):
    totals = Counter()
    patches = []
    for component, next_to in triangle_components(triangles):
        points = {i for triple in component for i in triple}
        edge_count = sum(len(neighbours[i] & points) for i in points) // 2
        totals[len(component), len(points), edge_count] += 1
        if len(component) == 3:
            middle = next(triple for triple in component if len(next_to[triple]) == 2)
            left, right = sorted(map(set, next_to[middle]), key=sorted)
            middle = set(middle)
            pivot, = left & middle & right
            a, = left & (middle - {pivot})
            c, = right & (middle - {pivot})
            p, = left - middle
            q, = right - middle
            patches.append((a, pivot, c, p, q))
    assert totals == {(1, 3, 3): 777, (2, 4, 5): 68, (3, 5, 7): 4}
    patches.sort()
    assert patches == [(198, 501, 236, 451, 571), (398, 492, 628, 299, 726),
                       (465, 378, 785, 157, 738), (1008, 933, 1137, 635, 1119)]
    return patches


def check_sharpness(patches, neighbours):
    for a, b, c, p, q in patches:
        palettes = {a: {0, 1}, b: {0, 2}, c: {1, 2}, p: {0, 2}, q: {0, 2}}
        points = tuple(palettes)
        edges = [(i, j) for i, j in combinations(points, 2) if j in neighbours[i]]
        triples = list(strip_lists.triangles(neighbours, set(points)))
        assert len(edges) == 7 and len(triples) == 3
        assert all(len(palettes[i] | palettes[j] | palettes[k]) == 3 for i, j, k in triples)
        for candidate in product(*(palettes[i] for i in points)):
            colors = dict(zip(points, candidate, strict=True))
            assert any(colors[i] == colors[j] for i, j in edges)


def patch_clauses(order, patches):
    def ban(side, vertex, color):
        return 5*((side+1)*order + vertex)+color+1

    selector = 25*order
    for side in range(2):
        for a, b, c, p, q in patches:
            witnesses = []
            for x, y, z in permutations(COLORS, 3):
                selector += 1
                witnesses.append(selector)
                yield [-selector, -ban(side, a, x)]
                yield [-selector, -ban(side, b, y)]
                yield [-selector, -ban(side, c, z)]
                yield [-selector] + [-ban(side, p, w) for w in COLORS if w not in (x, y)]
                yield [-selector] + [-ban(side, q, w) for w in COLORS if w not in (y, z)]
            yield witnesses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--write-cnf", type=Path)
    args = parser.parse_args()
    strip = strip_lists.strip
    points, voltages = strip.voltage_graph(strip.seed.read_seeds(args.inputs))
    order = len(points)
    within = sorted((i, j) for i, j, k in voltages if not k)
    cross = sorted((i, j) if k == 1 else (j, i) for i, j, k in voltages if k)
    neighbours = strip_lists.adjacency(order, within)
    triples = list(strip_lists.triangles(neighbours, set(range(order))))
    patches = identify_patches(triples, neighbours)
    check_sharpness(patches, neighbours)
    print("925 triangles: 777 triangle components, 68 diamonds, and four five-vertex patches.")
    print("Each five-vertex patch admits a two-item list obstruction passing the old checks.")
    if args.write_cnf:
        clauses = list(strip_lists.closed_list_formula(order, within, cross, triples))
        clauses.extend(patch_clauses(order, patches))
        variables = 25*order + 2*len(patches)*60
        assert (variables, len(clauses)) == (29330, 210683)
        with args.write_cnf.open("w") as file:
            print(f"p cnf {variables} {len(clauses)}", file=file)
            for clause in clauses:
                print(*clause, 0, file=file)
        print(f"{variables} variables, {len(clauses)} clauses, SHA-256 "
              f"{sha256(args.write_cnf.read_bytes()).hexdigest()}.")


if __name__ == "__main__":
    main()
