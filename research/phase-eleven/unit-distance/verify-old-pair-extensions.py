"""Check every old distance-two terminal relation after any one-point extension."""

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


def local_module(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


added = local_module("added_point", "verify-added-point-terminals.py")
terminals = local_module("terminals", "verify-length-two-terminals.py")
seed = added.seed
COLORS = "01234"


def remaining_after_direct_models(models, neighbours, old_pairs):
    total = len(neighbours)
    remaining = {(i, j, same): (1 << total)-1
                 for i, j in old_pairs for same in (False, True)}
    for model in models:
        can_extend = sum(1 << i for i, row in enumerate(neighbours)
                         if len({model[j] for j in row}) < 5)
        for i, j in old_pairs:
            relation = model[i] == model[j]
            remaining[i, j, relation] &= ~can_extend
    by_added_vertex = defaultdict(set)
    for triple, mask in remaining.items():
        while mask:
            first = mask & -mask
            by_added_vertex[first.bit_length()-1].add(triple)
            mask ^= first
    return by_added_vertex


def permitted_flips(neighbours, colors, pair, component):
    outside = set(COLORS) - set(pair)
    if any(all(colors[j] != c for j in neighbours) for c in outside):
        return ({},)
    forced = {}
    for j in neighbours:
        if j in component:
            label = colors[j] == pair[0]
            group = component[j]
            if group in forced and label != forced[group]:
                return ()
            forced[group] = label
    return forced, {group: not label for group, label in forced.items()}


def can_realize(i, j, same, colors, component, forced):
    initially_same = colors[i] == colors[j]
    if i not in component or j not in component or component[i] == component[j]:
        return initially_same == same
    first, second = forced.get(component[i]), forced.get(component[j])
    return first is None or second is None or (initially_same ^ first ^ second) == same


def cover_by_swaps(models, graph, neighbours, remaining):
    for model in models:
        for pair in combinations(COLORS, 2):
            component = terminals.two_color_components(graph, model, *pair)
            for x, pending in remaining.items():
                if not pending:
                    continue
                modes = permitted_flips(neighbours[x], model, pair, component)
                covered = {(i, j, same) for i, j, same in pending
                           if any(can_realize(i, j, same, model, component, mode) for mode in modes)}
                pending.difference_update(covered)
        if not any(remaining.values()):
            return
    raise AssertionError("Some old-pair extension conditions were not witnessed")


def models_from_frozen_files():
    with gzip.open(HERE / "length-two-terminal-colourings.json.gz", "rt") as file:
        models = set(json.load(file)["amalgam-1693"])
    models.update(json.loads((HERE / "one-point-colourings.json").read_text())["models"])
    with gzip.open(HERE / "added-point-terminal-colourings.json.gz", "rt") as file:
        models.update(json.load(file))
    assert len(models) == 60
    raw = (HERE / "old-pair-extension-colourings.json.gz").read_bytes()
    assert sha256(raw).hexdigest() == "c40da54ff168e7b93f219dcad237bfdf56a9860b012878afb153c72e714d2280"
    models.update(json.loads(gzip.decompress(raw)))
    assert len(models) == 181
    return sorted(models)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placement = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placement)
    unit = seed.edge_set(points, 3, 2)
    step_groups = terminals.length_two.length_two(tuple(terminals.strip.step_vectors()))
    old_pairs = terminals.length_two.packed_edges(points, set.union(*step_groups))
    assert (len(points), len(unit), len(old_pairs)) == (1693, 10182, 237)
    contacts, _ = added.pairs_requiring_checks(list(map(added.extension.packed, points)))
    neighbours = [row for _, row in sorted(contacts.items()) if len(row) >= 5]
    assert len(neighbours) == 2744
    graph = [set() for _ in points]
    for i, j in unit:
        graph[i].add(j)
        graph[j].add(i)

    models = models_from_frozen_files()
    for model in models:
        seed.check_colours(model, len(points), unit)
    pending = remaining_after_direct_models(models, neighbours, old_pairs)
    assert sum(map(len, pending.values())) == 298
    cover_by_swaps(models, graph, neighbours, pending)
    print("Verified all 1,300,656 old-pair conditions at the 2,744 high-degree extension points.")
    print("181 base colorings cover all but 298 directly; component flips cover those 298.")


if __name__ == "__main__":
    main()
