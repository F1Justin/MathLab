"""Verify line-strip coordinates, edge voltages, and finite coloring witnesses."""

import argparse
from collections import Counter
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


def reduce_line(point):
    level, remainder = divmod(point[5], 343)
    return point[:5] + (remainder,) + point[6:], level


def step_vectors():
    for k in range(-2, 3):
        scaled = tuple(7**(3-abs(k))*a for a in seed.delta_power_numerator(k))
        for j in range(42):
            yield seed.multiply(scaled, seed.power(j))


def voltage_graph(seeds):
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as source:
        dataset = json.load(source)
    placed = next(item for item in dataset["amalgams"] if item["points"] == 1336)
    points = seed.point_set(seeds, 3, placed["placements"])
    assert len(points) == 1336
    pi = seed.power_of_pi(2)
    assert all(all(a % 343 == 0 for a in seed.multiply(p, pi)) for p in points)
    representatives = sorted({reduce_line(p)[0] for p in points})
    assert len(representatives) == 1154
    index = {p:i for i, p in enumerate(representatives)}
    directions = tuple(step_vectors())
    assert len(set(directions)) == 210
    assert all(seed.squared_modulus(s) == (343**2,) + seed.ZERO[1:] for s in directions)
    voltages = set()
    for i, x in enumerate(representatives):
        for s in directions:
            y, k = reduce_line(tuple(a+b for a, b in zip(x, s)))
            j = index.get(y)
            if j is not None and (i < j or (i == j and k > 0)):
                voltages.add((i, j, k))
    assert Counter(k for _, _, k in voltages) == {-1: 284, 0: 5170, 1: 3114}
    return representatives, voltages


def slab_edges(voltages, layers):
    edges = set()
    for i, j, k in voltages:
        for t in range(layers):
            if 0 <= t+k < layers:
                a, b = i*layers+t, j*layers+t+k
                edges.add((min(a, b), max(a, b)))
    assert len(edges) == 8568*layers-3398
    return edges


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--write-cnf", type=Path, help="Export the three-layer five-colorability CNF")
    parser.add_argument("--check-model", type=Path, help="Check a three-layer model in DIMACS v format")
    args = parser.parse_args()
    reps, voltages = voltage_graph(seed.read_seeds(args.inputs))
    print("1154 line representatives, 5170 within-layer edges, 3398 next-layer edges.")
    witnesses = json.loads((HERE / "strip-colourings.json").read_text())
    for layers in (2, 3):
        cert = witnesses[str(layers)]
        points = len(reps)*layers
        edges = slab_edges(voltages, layers)
        seed.check_colours(cert["model"], points, edges, colours=cert["labels"])
        print(f"{points} points, {len(edges)} unit edges; verified {cert['labels']}-coloring.")
    if args.write_cnf:
        seed.candidate_cnf(len(reps)*3, slab_edges(voltages, 3), 5, args.write_cnf)
    if args.check_model:
        seed.check_solver_assignment(args.check_model, len(reps)*3, slab_edges(voltages, 3), 5)


if __name__ == "__main__":
    main()
