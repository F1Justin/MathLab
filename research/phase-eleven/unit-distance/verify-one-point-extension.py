"""Check all one-point extensions in M_3 using the verified coloring bank."""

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
RADIX = 2**40


def packed(point):
    assert max(map(abs, point)) < RADIX//4
    return sum(a*RADIX**i for i, a in enumerate(point))


def all_steps():
    for k in range(-3, 4):
        scaled = tuple(7**(3-abs(k))*a for a in seed.delta_power_numerator(k))
        for j in range(42):
            yield packed(seed.multiply(scaled, seed.power(j)))


def check_extensions(points, models):
    order = len(points)
    edges = seed.edge_set(points, 3, 2)
    assert (order, len(edges)) == (1693, 10182)
    assert len(models) == 10
    point_indices = {packed(p):i for i, p in enumerate(points)}
    directions = set(all_steps())
    assert len(directions) == 294
    assert all(-d in directions for d in directions)
    initial = models[0]
    seed.check_colours(initial, order, edges)
    seen = {}
    for p, index in point_indices.items():
        color = 1 << int(initial[index])
        for s in directions:
            q = p+s
            seen[q] = seen.get(q, 0) | color
    locked = {q:tuple(point_indices[q-s] for s in directions if q-s in point_indices)
              for q, mask in seen.items() if mask == 31 and q not in point_indices}

    counts = []
    for color in models:
        seed.check_colours(color, order, edges)
        locked = {q:neighbours for q, neighbours in locked.items()
                  if len({color[i] for i in neighbours}) == 5}
        counts.append(len(locked))
    assert counts == [278, 53, 20, 7, 6, 4, 3, 2, 2, 0]
    print("Initially blocked frontier vertices after each coloring:", *counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        samples = json.load(file)["amalgams"]
    placed = next(sample for sample in samples if sample["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed["placements"])
    bank = json.loads((HERE / "one-point-colourings.json").read_text())
    check_extensions(points, bank["models"])

    extended = sorted(set(points) | {tuple(p) for p in bank["pair"]})
    edges = seed.edge_set(extended, 3, 2)
    assert (len(extended), len(edges)) == (1695, 10205)
    seed.check_colours(bank["joint_model"], len(extended), edges)
    print("The two specified points can also be added together and five-colored.")


if __name__ == "__main__":
    main()
