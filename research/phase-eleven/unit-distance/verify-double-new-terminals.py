"""Verify both colour relations when both length-two terminals are newly added."""

import argparse
import gzip
import importlib.util
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("three_points", HERE / "verify-three-point-extensions.py")
three_points = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = three_points
spec.loader.exec_module(three_points)
two_points = three_points.two_points
added = two_points.old_pairs.added
extension = added.extension
seed = extension.seed


def contacts_from_points(points):
    packed = [extension.packed(point) for point in points]
    contacts, _ = added.pairs_requiring_checks(packed)
    return contacts


def bank_from_files():
    rows = two_points.old_pairs.models_from_frozen_files()
    with gzip.open(HERE / "three-point-extension-colourings.json.gz", "rt") as file:
        rows.extend(json.load(file))
    assert len(set(rows)) == len(rows) == 222
    return rows


def old_color_masks(points, edges, bank):
    masks = [[0]*5 for _ in points]
    for index, row in enumerate(bank):
        seed.check_colours(row, len(points), edges)
        for i, label in enumerate(row):
            masks[i][int(label)] |= 1 << index
    return masks


def verify_pairs(palettes, contacts):
    steps = set(added.length_two_directions())
    assert len(steps) == 882
    checked = 0
    for x, left in palettes.items():
        if len(contacts[x]) < 3:
            continue
        for step in steps:
            y = x+step
            if y not in palettes or (len(contacts[y]) >= 3 and x >= y):
                continue
            right = palettes[y]
            assert any(a & b for a, b in zip(left.allowed, right.allowed))
            assert three_points.pair_models(left, right)
            checked += 1
    assert checked == 30790
    print(f"Verified both terminal relations on all {checked:,} finite distance-two pairs.")


def verify_avoidance(palettes, contacts, masks):
    checked = 0
    for x, palette in palettes.items():
        if len(contacts[x]) < 4:
            continue
        forced_only = 0
        for mask in palette.singleton:
            forced_only |= mask
        if palette.nonempty & ~forced_only:
            continue
        for row in masks:
            assert any(available & ~old for available, old in zip(palette.allowed, row))
        checked += 1
    assert checked == 7
    print("Each of the seven singleton-list exceptions can take a colour different from any given old point.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placed = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    unit = seed.edge_set(points, 3, 2)
    assert (len(points), len(unit)) == (1693, 10182)
    contacts = contacts_from_points(points)
    bank = bank_from_files()
    masks = old_color_masks(points, unit, bank)
    palettes = {x: three_points.list_masks(row, masks, (1 << len(bank))-1)
                for x, row in contacts.items()}
    verify_pairs(palettes, contacts)
    verify_avoidance(palettes, contacts, masks)


if __name__ == "__main__":
    main()
