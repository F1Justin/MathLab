"""Verify length-two terminal flexibility with one new and one old endpoint."""

import argparse
from collections import Counter, defaultdict
import gzip
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("double_new", HERE / "verify-double-new-terminals.py")
double_new = importlib.util.module_from_spec(spec)
spec.loader.exec_module(double_new)
seed, extension = double_new.seed, double_new.extension
COLORS = range(5)


def contacts_and_terminals(points, unit):
    old = set(points)
    contacts = defaultdict(list)
    for index, point in enumerate(points):
        for step in unit:
            candidate = point+step
            if candidate not in old:
                contacts[candidate].append(index)
    assert len(contacts) == 423263
    length_two = set(double_new.added.length_two_directions())
    assert len(length_two) == 882
    terminals = defaultdict(list)
    for index, point in enumerate(points):
        for step in length_two:
            candidate = point+step
            if candidate in contacts:
                terminals[candidate].append(index)
    assert sum(map(len, terminals.values())) == 33822
    return contacts, terminals


def palette(neighbours, row_color, all_models):
    allowed = []
    for color in COLORS:
        forbidden = 0
        for i in neighbours:
            forbidden |= row_color[i][color]
        allowed.append(all_models ^ forbidden)
    return allowed


def union(masks):
    result = 0
    for mask in masks:
        result |= mask
    return result


def check_M3(contacts, terminals, unit, row_color, count):
    # Only a nonterminal vertex with at least four (or five if isolated from x)
    # neighbours in H can prevent greedily reusing a one-point colouring.
    high = {y for y, row in contacts.items() if len(row) >= 4}
    heavy = {y for y in high if len(contacts[y]) >= 5}
    assert (len(high), len(heavy)) == (5426, 2744)
    all_models = (1 << count)-1
    high_options = {y: palette(contacts[y], row_color, all_models) for y in high}
    other_than = {y: [union(values[k] for k in COLORS if k != c) for c in COLORS]
                  for y, values in high_options.items()}
    extendible = {y: union(high_options[y]) for y in heavy}
    minima = double_new.three_points.inclusion_minima(extendible.values())
    assert len(minima) == 1145
    groups = defaultdict(lambda: defaultdict(list))
    for y, model_set in extendible.items():
        minimum = next(small for small in minima if small & model_set == small)
        groups[minimum][model_set].append(y)

    adjacent_cases = 0
    uncovered = set()
    for x, ends in terminals.items():
        neighbouring_y = {x+d for d in unit if x+d in high}
        options_x = palette(contacts[x], row_color, all_models)
        for z in ends:
            same = [a & b for a, b in zip(options_x, row_color[z])]
            different = [a & ~b for a, b in zip(options_x, row_color[z])]
            for y in neighbouring_y:
                adjacent_cases += 1
                assert any(a & b for a, b in zip(same, other_than[y]))
                assert any(a & b for a, b in zip(different, other_than[y]))
            if len(contacts[x]) < 2:
                continue
            for equality, modes in ((True, same), (False, different)):
                acceptable = union(modes)
                for small in minima:
                    if acceptable.bit_count()+small.bit_count() > count:
                        break
                    if acceptable & small:
                        continue
                    for models_y, coords in groups[small].items():
                        if acceptable & models_y:
                            continue
                        assert equality
                        uncovered.update((x, y, z) for y in coords if y != x and y not in neighbouring_y)
    assert adjacent_cases == 48764 and len(uncovered) == 147
    return uncovered, high


def check_M4(points, high):
    # Input coordinates have denominator 343; the wedges are constructed at 2401.
    old_scaled = {7*point for point in points}
    high_scaled = {7*point for point in high}
    eta = tuple(sum(seed.power(6*j)[i] for j in (1, 2, 4)) for i in range(12))
    bar = tuple(sum(seed.power(-6*j)[i] for j in (1, 2, 4)) for i in range(12))
    multipliers = ((2,) + seed.ZERO[1:], seed.multiply(eta, eta), seed.multiply(bar, bar))
    witnesses = Counter()
    for k in (-4, 4):
        inverse_root = seed.power(-28 if k > 0 else -14)
        delta = seed.delta_power_numerator(k)
        for j in range(42):
            step = seed.multiply(delta, seed.power(j))
            v = seed.multiply(step, inverse_root)
            y_minus_w = [extension.packed(seed.difference(step, seed.multiply(step, seed.power(6*r))))
                         for r in range(1, 7)]
            for branch, a in enumerate(multipliers):
                z_minus_w = extension.packed(seed.difference(step, seed.multiply(a, v)))
                for w in old_scaled:
                    if w+z_minus_w in old_scaled:
                        witnesses[branch] += 1
                        assert not any(w+d in high_scaled for d in y_minus_w)
    assert witnesses == {1: 64, 2: 72}
    print("No M4 wedge has a second new vertex with the necessary four old neighbours.")


def check_extras(points, edges, contacts, uncovered):
    raw = (HERE / "single-new-double-extension-colourings.json.gz").read_bytes()
    assert sha256(raw).hexdigest() == "172e6037234a1ef2ebbf8eb5bee499351347a004ea35541046d1156213f7fa45"
    models = json.loads(gzip.decompress(raw))
    assert len(models) == 50
    for model in models:
        seed.check_colours(model, len(points), edges)
        uncovered = {(x, y, z) for x, y, z in uncovered
                     if any(model[i] == model[z] for i in contacts[x]) or
                     len({model[i] for i in contacts[y]}) == 5}
    assert not uncovered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placed = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    unit_edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(unit_edges)) == (1693, 10182)
    bank = double_new.bank_from_files()
    with gzip.open(HERE / "one-extension-all-distinct-colourings.json.gz", "rt") as file:
        bank.extend(json.load(file))
    assert len(set(bank)) == len(bank) == 239
    masks = double_new.old_color_masks(points, unit_edges, bank)
    packed = list(map(extension.packed, points))
    steps = set(extension.all_steps())
    contacts, terminals = contacts_and_terminals(packed, steps)
    uncovered, high = check_M3(contacts, terminals, steps, masks, len(bank))
    print("All 48,764 adjacent-attachment cases have both relations. Only 147 nonadjacent equalities need more models.")
    check_M4(packed, high)
    check_extras(points, unit_edges, contacts, uncovered)
    print("The 50 additional exact five-colourings cover all 147 cases.")


if __name__ == "__main__":
    main()
