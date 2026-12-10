"""Verify all length-two pairs containing a new vertex of the 1693-point amalgam."""

import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("extension", HERE / "verify-one-point-extension.py")
extension = importlib.util.module_from_spec(spec)
spec.loader.exec_module(extension)
seed = extension.seed


def length_two_directions():
    eta = tuple(sum(seed.power(6*j)[i] for j in (1, 2, 4)) for i in range(12))
    conjugate = tuple(sum(seed.power(-6*j)[i] for j in (1, 2, 4)) for i in range(12))
    assert seed.multiply(eta, conjugate) == (2,) + seed.ZERO[1:]
    multipliers = ((2,)+seed.ZERO[1:], seed.multiply(eta, eta), seed.multiply(conjugate, conjugate))
    for k in range(-3, 4):
        numerator = tuple(7**(3-abs(k))*a for a in seed.delta_power_numerator(k))
        for multiplier in multipliers:
            step = seed.multiply(multiplier, numerator)
            for j in range(42):
                row = seed.multiply(step, seed.power(j))
                assert seed.squared_modulus(row) == (4*343**2,) + seed.ZERO[1:]
                yield extension.packed(row)


def pairs_requiring_checks(points):
    by_one = defaultdict(list)
    before = set(points)
    unit_steps = set(extension.all_steps())
    assert len(unit_steps) == 294
    for i, p in enumerate(points):
        for delta in unit_steps:
            candidate = p + delta
            if candidate not in before:
                by_one[candidate].append(i)
    by_one = {p: row for p, row in by_one.items() if len(row) >= 2}
    assert len(by_one) == 31677
    steps = set(length_two_directions())
    assert len(steps) == 882
    by_two = defaultdict(set)
    for i, p in enumerate(points):
        for delta in steps:
            candidate = p + delta
            if candidate in by_one:
                by_two[candidate].add(i)
    assert sum(map(len, by_two.values())) == 7528
    return by_one, by_two


def verify_witnesses(points, edges, models, neighbours, terminals):
    for model in models:
        seed.check_colours(model, len(points), edges)
    assert len(set(zip(*models))) == len(points)
    unresolved = {x: {(i, same) for i in row for same in (False, True)}
                  for x, row in terminals.items()}
    for model in models:
        colors = [1 << int(c) for c in model]
        for x, remaining in unresolved.items():
            if not remaining:
                continue
            forbidden = 0
            for i in neighbours[x]:
                forbidden |= colors[i]
            allowed = 31 ^ forbidden
            covered = {(y, same) for y, same in remaining
                       if allowed & (colors[y] if same else ~colors[y])}
            remaining.difference_update(covered)
    assert not any(unresolved.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        samples = json.load(file)["amalgams"]
    placement = next(row["placements"] for row in samples if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placement)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    neighbours, terminals = pairs_requiring_checks(list(map(extension.packed, points)))
    with gzip.open(HERE / "length-two-terminal-colourings.json.gz", "rt") as file:
        models = set(json.load(file)["amalgam-1693"])
    models.update(json.loads((HERE / "one-point-colourings.json").read_text())["models"])
    raw = (HERE / "added-point-terminal-colourings.json.gz").read_bytes()
    assert sha256(raw).hexdigest() == "a9427bc764fa3d1cc7ab0373dca2363b96eff339fb87f7aa851c0ed6827d6ec8"
    extra = json.loads(gzip.decompress(raw))
    assert len(extra) == 28 and len(models) == 32
    models.update(extra)
    assert len(models) == 60
    verify_witnesses(points, edges, sorted(models), neighbours, terminals)
    print("Verified 60 proper colorings, 1,693 different signatures, and both relations for 7,528 pairs.")


if __name__ == "__main__":
    main()
