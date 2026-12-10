"""Verify all two-point extensions of the 1693-point amalgam in the localized module."""

import argparse
import gzip
import importlib.util
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("old_pairs", HERE / "verify-old-pair-extensions.py")
old_pairs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old_pairs)
extension = old_pairs.added.extension
seed = extension.seed
COLORS = range(5)


def allowed_and_singletons(neighbours, model_colors, all_models):
    allowed = []
    for color in COLORS:
        forbidden = 0
        for j in neighbours:
            forbidden |= model_colors[j][color]
        allowed.append(all_models ^ forbidden)
    union = 0
    for choices in allowed:
        union |= choices
    singleton = []
    for color in COLORS:
        other = 0
        for c in COLORS:
            if c != color:
                other |= allowed[c]
        singleton.append(allowed[color] & ~other)
    return union, singleton


def check_two_points(points, contacts, models):
    model_colors = [[0]*5 for _ in points]
    for k, row in enumerate(models):
        for j, color in enumerate(row):
            model_colors[j][int(color)] |= 1 << k
    all_models = (1 << len(models))-1
    high = {x: allowed_and_singletons(neighbours, model_colors, all_models)
            for x, neighbours in contacts.items() if len(neighbours) >= 4}
    both_extend = [high[x][0] for x, neighbours in contacts.items() if len(neighbours) >= 5]
    assert len(high) == 5426 and len(both_extend) == 2744
    assert all(first & second for first, second in combinations(both_extend, 2))
    print(f"All {comb(len(both_extend), 2):,} high-degree pairs have a common extendible model.")

    edges = 0
    steps = sorted({step for step in extension.all_steps() if step > 0})
    for x, (x_extendible, x_singletons) in high.items():
        for step in steps:
            y = x + step
            if y not in high:
                continue
            edges += 1
            y_extendible, y_singletons = high[y]
            same_only = 0
            for color in COLORS:
                same_only |= x_singletons[color] & y_singletons[color]
            assert x_extendible & y_extendible & ~same_only
    assert edges == 18432
    print(f"All {edges:,} high-degree adjacent pairs can be extended with distinct colors.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placement = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placement)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    models = old_pairs.models_from_frozen_files()
    for model in models:
        seed.check_colours(model, len(points), edges)
    contacts, _ = old_pairs.added.pairs_requiring_checks(list(map(extension.packed, points)))
    check_two_points(points, contacts, models)


if __name__ == "__main__":
    main()
