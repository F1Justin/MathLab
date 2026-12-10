"""Verify arbitrary unequal endpoint pairs containing a new point."""

import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path
from runpy import run_path
import sys
from time import perf_counter


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
helper = run_path(str(HERE / "verify-reduced-terminal-distances.py"))
seed, extension, old = helper["seed"], helper["extension"], helper["old"]
pack, union = helper["pack"], helper["union"]
three = helper["three_points"]


def free(modes):
    seen = 0
    for current in modes:
        if seen & current:
            return True
        seen |= current
    return False


def check_old_sites(modes, masks):
    assert all(any(a & ~b for a, b in zip(modes, row)) for row in masks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    time = perf_counter()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placed = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    positions = {pack(a): i for i, a in enumerate(points)}
    steps = set(extension.all_steps())
    assert len(steps) == 294
    contacts = defaultdict(list)
    for x, i in positions.items():
        for step in steps:
            if x+step not in positions:
                contacts[x+step].append(i)
    third = {x: row for x, row in contacts.items() if len(row) >= 3}
    fourth = {x for x in third if len(third[x]) >= 4}
    fifth = {x for x in fourth if len(third[x]) >= 5}
    assert (len(third), len(fourth), len(fifth)) == (11832, 5426, 2744)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    bank = old["read_bank"]()
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1
    options = {x: three.list_masks(row, masks, full) for x, row in third.items()}
    wide = {x: options[x].nonempty & ~union(options[x].singleton) for x in fourth}
    Wy = {x: options[x].nonempty for x in fifth}
    minima = three.inclusion_minima(Wy.values())
    assert all(wide.values())
    risky = [x for x, enough in wide.items() if any(not enough & w for w in minima)]
    assert len(risky) == 17
    print(f"{len(risky)} out of {len(fourth)} positions require a restrictive partner check.", flush=True)
    count_ind, count_adj = 0, 0
    for x in risky:
        for y, models_y in Wy.items():
            if x == y or y-x in steps or wide[x] & models_y:
                continue
            assert three.pair_models(options[x], options[y])
            count_ind += 1
            check_old_sites([a & models_y for a in options[x].allowed], masks)
    other_than = {x: [union(m for j, m in enumerate(options[x].allowed) if j != i)
                      for i in range(5)] for x in fourth}
    for x in third:
        for d in steps:
            y = x+d
            if y not in fourth:
                continue
            modes = [a & b for a, b in zip(options[x].allowed, other_than[y])]
            if free(modes):
                continue
            count_adj += 1
            check_old_sites(modes, masks)
    assert (count_ind, count_adj) == (676, 14)
    print(f"Verified the {count_ind} restrictive nonadjacent pairs as double-new endpoints "
          "and against all old endpoints.")
    print(f"Verified all old endpoints for the {count_adj} restrictive adjacent pairs.")
    print(f"Finished in {perf_counter()-time:.2f}s.")


if __name__ == "__main__":
    main()
