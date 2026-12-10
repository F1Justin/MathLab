"""Check all three-point extensions in the localized seven-gon module."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
import gzip
from hashlib import sha256
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("two_points", HERE / "verify-two-point-extensions.py")
two_points = importlib.util.module_from_spec(spec)
spec.loader.exec_module(two_points)
extension, seed = two_points.extension, two_points.seed
COLORS = range(5)
COLOR_PAIRS = tuple(combinations(COLORS, 2))


@dataclass
class Lists:
    allowed: list[int]
    nonempty: int
    singleton: list[int]
    confined: list[int]


def list_masks(neighbours, row_color, all_models):
    allowed = []
    for color in COLORS:
        forbidden = 0
        for i in neighbours:
            forbidden |= row_color[i][color]
        allowed.append(all_models ^ forbidden)
    nonempty = 0
    for value in allowed:
        nonempty |= value
    singleton = []
    for color in COLORS:
        available_elsewhere = 0
        for other in COLORS:
            if other != color:
                available_elsewhere |= allowed[other]
        singleton.append(allowed[color] & ~available_elsewhere)
    confined = []
    for pair in COLOR_PAIRS:
        value = all_models
        for color in COLORS:
            if color not in pair:
                value &= ~allowed[color]
        confined.append(value)
    return Lists(allowed, nonempty, singleton, confined)


def pair_models(left, right):
    fail = 0
    for a, b in zip(left.singleton, right.singleton):
        fail |= a & b
    return left.nonempty & right.nonempty & ~fail


def inclusion_minima(options):
    minima = []
    for value in sorted(set(options), key=lambda mask: (mask.bit_count(), mask)):
        if not any(value & earlier == earlier for earlier in minima):
            minima.append(value)
    return minima


def independent_triple_cases(groups, minima, graph, model_count):
    uncovered = set()
    for i, first in enumerate(minima):
        for j in range(i, len(minima)):
            second = minima[j]
            if first.bit_count()+2*second.bit_count() > 2*model_count:
                break
            common = first & second
            for third in minima[j:]:
                if common.bit_count()+third.bit_count() > model_count:
                    break
                if common & third:
                    continue
                for (a, xs), (b, ys), (c, zs) in product(
                    groups[first].items(), groups[second].items(), groups[third].items()
                ):
                    if a & b & c:
                        continue
                    for x, y, z in product(xs, ys, zs):
                        if (len({x, y, z}) == 3 and y not in graph[x] and
                            z not in graph[x] and z not in graph[y]):
                            uncovered.add(tuple(sorted((x, y, z))))
    return uncovered


def one_edge_cases(graph, palettes, degree_four, groups, minima, model_count):
    uncovered = set()
    checked = 0
    for x in degree_four:
        for y in graph[x] & degree_four:
            if x >= y:
                continue
            checked += 1
            common = pair_models(palettes[x], palettes[y])
            for minimum in minima:
                if common.bit_count()+minimum.bit_count() > model_count:
                    break
                if common & minimum:
                    continue
                for alive, coordinates in groups[minimum].items():
                    if common & alive:
                        continue
                    for z in coordinates:
                        if z not in (x, y) and z not in graph[x] and z not in graph[y]:
                            uncovered.add(tuple(sorted((x, y, z))))
    assert checked == 18432
    return uncovered


def check_paths_and_triangles(graph, palettes, degree_four):
    paths = triangles = 0
    for x, adjacent in graph.items():
        middle = palettes[x]
        for y, z in combinations(sorted(adjacent), 2):
            left, right = palettes[y], palettes[z]
            if z in graph[y]:
                if x > y:
                    continue
                triangles += 1
                failed = 0
                for a, b, c in zip(middle.singleton, left.singleton, right.singleton):
                    failed |= (a & b) | (a & c) | (b & c)
                for a, b, c in zip(middle.confined, left.confined, right.confined):
                    failed |= a & b & c
                assert middle.nonempty & left.nonempty & right.nonempty & ~failed
            elif y in degree_four and z in degree_four:
                paths += 1
                possible_center = 0
                for color in COLORS:
                    possible_center |= middle.allowed[color] & ~left.singleton[color] & ~right.singleton[color]
                assert possible_center & left.nonempty & right.nonempty
    assert (paths, triangles) == (186587, 8460)


def check_supplements(uncovered, neighbours, graph, models):
    for model in models:
        palettes = {x: set("01234") - {model[j] for j in neighbours[x]}
                    for x in {x for triple in uncovered for x in triple}}
        remaining = set()
        for triple in uncovered:
            links = [(i, j) for i, j in combinations(range(3), 2) if triple[j] in graph[triple[i]]]
            if not any(all(row[i] != row[j] for i, j in links)
                       for row in product(*(palettes[x] for x in triple))):
                remaining.add(triple)
        uncovered = remaining
    assert not uncovered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placement = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placement)
    one = seed.edge_set(points, 3, 2)
    assert (len(points), len(one)) == (1693, 10182)
    contacts, _ = two_points.old_pairs.added.pairs_requiring_checks(list(map(extension.packed, points)))
    neighbours = {x: row for x, row in contacts.items() if len(row) >= 3}
    degree_four = {x for x, row in neighbours.items() if len(row) >= 4}
    degree_five = {x for x in degree_four if len(neighbours[x]) >= 5}
    assert (len(neighbours), len(degree_four), len(degree_five)) == (11832, 5426, 2744)
    steps = set(extension.all_steps())
    graph = {x: {x+d for d in steps if x+d in neighbours} for x in neighbours}
    base = two_points.old_pairs.models_from_frozen_files()
    model_colors = [[0]*5 for _ in points]
    for k, row in enumerate(base):
        seed.check_colours(row, len(points), one)
        for j, color in enumerate(row):
            model_colors[j][int(color)] |= 1 << k
    palettes = {x: list_masks(row, model_colors, (1 << len(base))-1)
                for x, row in neighbours.items()}
    minima = inclusion_minima(palettes[x].nonempty for x in degree_five)
    assert len(minima) == 808
    groups = defaultdict(lambda: defaultdict(list))
    for x in degree_five:
        alive = palettes[x].nonempty
        minimum = next(small for small in minima if alive & small == small)
        groups[minimum][alive].append(x)
    independent = independent_triple_cases(groups, minima, graph, len(base))
    one_edge = one_edge_cases(graph, palettes, degree_four, groups, minima, len(base))
    assert (len(independent), len(one_edge)) == (398, 20)
    check_paths_and_triangles(graph, palettes, degree_four)
    raw = (HERE / "three-point-extension-colourings.json.gz").read_bytes()
    assert sha256(raw).hexdigest() == "28c1926a2f1868a4b0892bfb92577417686b7188834f4350003b006ec6b3114b"
    extra = json.loads(gzip.decompress(raw))
    assert len(extra) == 41
    for row in extra:
        seed.check_colours(row, len(points), one)
    check_supplements(independent | one_edge, neighbours, graph, extra)
    print("181 base colorings cover every high-degree path and triangle and leave 418 triples.")
    print("41 additional exact colorings cover all 398 independent triples and all 20 one-edge triples.")


if __name__ == "__main__":
    main()
