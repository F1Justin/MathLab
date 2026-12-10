"""Check both terminal relations for every length-two pair in the two exact candidates."""

import argparse
import gzip
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("length_two", HERE / "verify-length-two-directions.py")
length_two = importlib.util.module_from_spec(spec)
spec.loader.exec_module(length_two)
strip = length_two.strip
COLORS = "01234"


def two_color_components(neighbours, colors, first, second):
    index = {}
    allowed = {first, second}
    for leader, color in enumerate(colors):
        if color not in allowed or leader in index:
            continue
        index[leader] = leader
        pending = [leader]
        for i in pending:
            for j in neighbours[i]:
                if colors[j] in allowed and j not in index:
                    index[j] = leader
                    pending.append(j)
    return index


def prove_terminal_flexibility(points, unit, two, witnesses):
    neighbours = [set() for _ in points]
    for i, j in unit:
        neighbours[i].add(j)
        neighbours[j].add(i)
    want_same = set(two)
    want_different = set(two)
    for colors in witnesses:
        strip.seed.check_colours(colors, len(points), unit)
        components = {(a, b): two_color_components(neighbours, colors, a, b)
                      for a, b in combinations(COLORS, 2)}

        def separate_components(i, j, a, b):
            groups = components[tuple(sorted((a, b)))]
            return groups[i] != groups[j]

        want_same = {(i, j) for i, j in want_same
                     if colors[i] != colors[j] and not separate_components(i, j, colors[i], colors[j])}
        want_different = {(i, j) for i, j in want_different
                          if colors[i] == colors[j] and
                          not any(separate_components(i, j, colors[i], other)
                                  for other in COLORS if other != colors[i])}
    assert not want_same and not want_different
    print(f"{len(points)} vertices: all {len(two)} distance-two pairs verified both ways "
          f"from {len(witnesses)} proper colorings and component swaps.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    seeds = strip.seed.read_seeds(args.inputs)
    steps = set.union(*length_two.length_two(tuple(strip.step_vectors())))
    raw = (HERE / "length-two-terminal-colourings.json.gz").read_bytes()
    assert sha256(raw).hexdigest() == "341aff8e1d3d6ae4d9907ebfaa9dee74c57b5e03356277bd0861ad2516f25d23"
    witnesses = json.loads(gzip.decompress(raw))

    reps, voltages = strip.voltage_graph(seeds)
    points = [p[:5]+(p[5]+343*k,)+p[6:] for p in reps for k in range(2)]
    unit = strip.slab_edges(voltages, 2)
    two = length_two.packed_edges(points, steps)
    assert (len(points), len(unit), len(two), len(witnesses["strip-2308"])) == (2308, 13738, 301, 34)
    prove_terminal_flexibility(points, unit, two, witnesses["strip-2308"])

    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placements = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = strip.seed.point_set(seeds, 3, placements)
    unit = strip.seed.edge_set(points, 3, 2)
    two = length_two.packed_edges(points, steps)
    assert (len(points), len(unit), len(two), len(witnesses["amalgam-1693"])) == (1693, 10182, 237, 30)
    prove_terminal_flexibility(points, unit, two, witnesses["amalgam-1693"])


if __name__ == "__main__":
    main()
