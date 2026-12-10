"""Verify two finite five-colorable examples displaying every M_2 direction."""

import argparse
import gzip
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("seed_amalgams", HERE / "verify-seed-amalgams.py")
seed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(seed)


def step_vectors():
    for k in range(-2, 3):
        scaled = tuple(7**(3-abs(k))*a for a in seed.delta_power_numerator(k))
        for j in range(42):
            yield seed.multiply(scaled, seed.power(j))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    seeds = seed.read_seeds(args.inputs)
    steps = set(step_vectors())
    assert len(steps) == 210 and seed.ZERO not in steps
    cert = json.loads((HERE / "second-layer-star-colourings.json").read_text())
    points = sorted({tuple(7*a for a in p) for p in seeds[440]} | steps)
    assert seed.ZERO in points
    pairs = seed.edge_set(points, 3, 2)
    assert (len(points), len(pairs)) == (643, 2633)
    seed.check_colours(cert["643"], len(points), pairs)

    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placements = next(row["placements"] for row in json.load(file)["amalgams"]
                          if row["points"] == 1693)
    points = set(seed.point_set(seeds, 3, placements))
    centres = {seed.ZERO} | {tuple(row[3]) for row in placements}
    assert centres <= points
    points.update(tuple(a+b for a, b in zip(centre, step))
                  for centre in centres for step in steps)
    points = sorted(points)
    pairs = seed.edge_set(points, 3, 2)
    assert (len(points), len(pairs)) == (2492, 13028)
    seed.check_colours(cert["2492"], len(points), pairs)
    print("643/2633 and 2492/13028: all 210 directions exhibited, both five-colorings verified.")


if __name__ == "__main__":
    main()
