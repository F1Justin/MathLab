"""Verify that a single added vertex cannot force any two vertices to share a colour."""

import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("double_new", HERE / "verify-double-new-terminals.py")
double_new = importlib.util.module_from_spec(spec)
spec.loader.exec_module(double_new)
seed = double_new.seed


def find_missing(contacts, masks, count):
    model_universe = (1 << count)-1
    same_availability = defaultdict(list)
    for x, neighbours in contacts.items():
        if len(neighbours) < 5:
            continue
        available = double_new.three_points.list_masks(neighbours, masks, model_universe).nonempty
        assert available
        same_availability[available].append(x)
    covered = []
    missing = set()
    for available, vertices in sorted(same_availability.items(), key=lambda row: row[0].bit_count()):
        if any(available & witness == witness for witness in covered):
            continue
        groups = defaultdict(list)
        for i, labels in enumerate(masks):
            groups[tuple(value & available for value in labels)].append(i)
        if len(groups) == len(masks):
            covered.append(available)
            continue
        for group in groups.values():
            for i, j in combinations(group, 2):
                missing.update((x, i, j) for x in vertices)
    return missing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placed = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    unit = seed.edge_set(points, 3, 2)
    assert (len(points), len(unit)) == (1693, 10182)
    contacts = double_new.contacts_from_points(points)
    bank = double_new.bank_from_files()
    masks = double_new.old_color_masks(points, unit, bank)
    assert len({tuple(row) for row in masks}) == len(points)
    missing = find_missing(contacts, masks, len(bank))
    assert len(missing) == 34

    raw = (HERE / "one-extension-all-distinct-colourings.json.gz").read_bytes()
    assert sha256(raw).hexdigest() == "733bf78c7b15fef4529e0744d7988806f9283c854a0eea4844e1d17c760c9760"
    extra = json.loads(gzip.decompress(raw))
    assert len(extra) == 17
    for model in extra:
        seed.check_colours(model, len(points), unit)
        missing = {(x, i, j) for x, i, j in missing if model[i] == model[j] or
                   len({model[t] for t in contacts[x]}) == 5}
    assert not missing
    print("The 222 old models leave 34 distinctness obligations; 17 new five-colourings cover them all.")


if __name__ == "__main__":
    main()
