"""Check arbitrary old endpoint inequalities for all adjacent attachments."""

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
pack, three = helper["pack"], helper["three_points"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    started = perf_counter()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placed = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)

    sample = json.loads((HERE / "adjacent-attachment-inequality-colouring.json").read_text())
    assert sample["scale"] == 343
    extended = points + list(map(tuple, sample["added_points"]))
    geometry = seed.edge_set(extended, 3, 3)
    assert len(set(extended)) == 1695 and len(geometry) == 10201
    assert (1693, 1694) in geometry and tuple(sample["old_endpoints"]) not in geometry
    row = sample["colours"]
    seed.check_colours(row, len(extended), geometry)
    u, v = sample["old_endpoints"]
    assert row[u] == "2" and row[v] == "4"
    bank = old["read_bank"]() + [row[:1693]]
    assert len(set(bank)) == 700
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1

    old_points = {pack(point): i for i, point in enumerate(points)}
    steps = set(extension.all_steps())
    assert len(steps) == 294
    neighbours = defaultdict(list)
    for x, i in old_points.items():
        for d in steps:
            if x+d not in old_points:
                neighbours[x+d].append(i)
    options = {x: three.list_masks(contacts, masks, full)
               for x, contacts in neighbours.items() if len(contacts) >= 4}
    assert len(options) == 5426
    pair_masks = [three.pair_models(left, options[x+d])
                  for x, left in options.items() for d in steps if d > 0 and x+d in options]
    assert len(pair_masks) == 18432
    minimal = three.inclusion_minima(pair_masks)
    for available in minimal:
        # The fifth label mask is determined by the first four and available.
        signatures = {(a & available, b & available, c & available, d & available)
                      for a, b, c, d, _ in masks}
        assert len(signatures) == len(points)
    print(f"All {len(points):,} old endpoints have distinct established colour signatures "
          f"for the {len(minimal):,} minimal model sets of all {len(pair_masks):,} "
          f"adjacent high-neighbour pairs. Checked in {perf_counter()-started:.2f}s.")


if __name__ == "__main__":
    main()
