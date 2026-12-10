"""Check both old length-two terminal relations for every relevant connected triple."""

import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
helper = run_path(str(HERE / "verify-reduced-terminal-distances.py"))
seed, extension, old = helper["seed"], helper["extension"], helper["old"]
pack, three, union = helper["pack"], helper["three_points"], helper["union"]


def check_relations(possible, relations, bank_count):
    assert possible
    bound = bank_count-possible.bit_count()
    for size, required in relations:
        if size > bound:
            break
        assert possible & required


def triangle_models(a, b, c):
    failures = union((p & q) | (p & r) | (q & r)
                     for p, q, r in zip(a.singleton, b.singleton, c.singleton))
    failures |= union(p & q & r for p, q, r in zip(a.confined, b.confined, c.confined))
    return a.nonempty & b.nonempty & c.nonempty & ~failures


def path_models(left, middle, right):
    available = union(item & ~left.singleton[c] & ~right.singleton[c]
                      for c, item in enumerate(middle.allowed))
    return left.nonempty & middle.nonempty & right.nonempty & available


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="directory with the fixed G440.k21, G442.k21 and G449.k21")
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as source:
        placements = next(row["placements"] for row in json.load(source)["amalgams"]
                          if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placements)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    old_points = {pack(row): i for i, row in enumerate(points)}
    directions = set(extension.all_steps())
    length_two = set(old["double_new"].added.length_two_directions())
    assert (len(directions), len(length_two)) == (294, 882)
    pairs = {(i, old_points[x+d]) for x, i in old_points.items() for d in length_two
             if x+d in old_points and i < old_points[x+d]}
    assert len(pairs) == 237

    bank = old["read_bank"]()
    extra = json.loads((HERE / "adjacent-attachment-inequality-colouring.json").read_text())
    bank.append(extra["colours"][:1693])
    archive = (HERE / "connected-triple-terminal-colourings.json.gz").read_bytes()
    assert sha256(archive).hexdigest() == "bd393b34196d8a3ac98ea7569d639d91f5b1bb31d9c061806997edeab0715063"
    bank.extend(json.loads(gzip.decompress(archive)))
    assert len(set(bank)) == len(bank) == 802
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1
    relations = sorted((required.bit_count(), required) for required in
                       old["terminal_model_sets"](sorted(pairs), masks, full))
    assert len(relations) == 474

    contacts = defaultdict(list)
    for x, i in old_points.items():
        for step in directions:
            if x+step not in old_points:
                contacts[x+step].append(i)
    contacts = {x: row for x, row in contacts.items() if len(row) >= 3}
    fourth = {x for x, row in contacts.items() if len(row) >= 4}
    assert (len(contacts), len(fourth)) == (11832, 5426)
    palettes = {x: three.list_masks(row, masks, full) for x, row in contacts.items()}
    neighbours = {x: {x+d for d in directions if x+d in contacts} for x in contacts}

    paths, triangles = 0, 0
    for x, cell in neighbours.items():
        middle = palettes[x]
        for y, z in combinations(sorted(cell), 2):
            if z in neighbours[y]:
                if x < y:
                    check_relations(triangle_models(middle, palettes[y], palettes[z]), relations, len(bank))
                    triangles += 1
            elif y in fourth and z in fourth:
                check_relations(path_models(palettes[y], middle, palettes[z]), relations, len(bank))
                paths += 1
    assert (paths, triangles) == (186587, 8460)
    print(f"Both relations for all {len(pairs)} old length-two pairs on each of "
          f"{paths:,} paths and {triangles:,} triangles, with {len(bank)} verified base colourings.")


if __name__ == "__main__":
    main()
