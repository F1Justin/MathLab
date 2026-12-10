"""Replay both length-two relations with two new terminals and a new midpoint."""

import argparse
from collections import Counter, defaultdict
import gzip
import heapq
from itertools import product
import json
from pathlib import Path
from runpy import run_path
import sys
from time import perf_counter


sys.dont_write_bytecode = True
MORE = (
    "disconnected-extra-colourings.json.gz",
    "disconnected-one-edge-colourings.json.gz",
    "disconnected-third-colourings.json.gz",
    "disconnected-fourth-colourings.json.gz",
)


def union(rows):
    result = 0
    for value in rows:
        result |= value
    return result


def midpoint_support(left, middle, right):
    equal = middle.nonempty & union(a & c & ~only for a, c, only in zip(
        left.allowed, right.allowed, middle.singleton))
    conflicts = union((a & b) | (a & c) | (b & c) for a, b, c in zip(
        left.singleton, middle.singleton, right.singleton))
    conflicts |= union(a & b & c for a, b, c in zip(
        left.confined, middle.confined, right.confined))
    different = left.nonempty & middle.nonempty & right.nonempty & ~conflicts
    return equal, different


def candidate(bank, mask, coordinates, old_contacts, missing, unpack):
    labels = bank[(mask & -mask).bit_length()-1]
    allowed = [sorted(set("01234") - {labels[i] for i in row}) for row in old_contacts]
    colours = next((a,b,c) for a,b,c in product(*allowed)
                   if a != b and b != c and (a == c) == (missing == "different"))
    n = len(labels)
    return {"shape": "midpoint", "type": "two-new", "try_relation": missing,
            "new_points": [unpack(x) for x in coordinates], "new_edges": [[0,1],[1,2]],
            "endpoints": [n,n+2], "opposite_witnesses": mask.bit_count(),
            "ordinary_opposite_colours": labels+"".join(colours)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("the candidate limit must be nonnegative")
    start = perf_counter()
    sys.path.insert(0, str(args.source.resolve()))
    helper = run_path(str(args.source / "verify-reduced-terminal-distances.py"))
    verifier = run_path(str(args.source / "verify-disconnected-triple-terminals.py"))
    seed, extension, old = helper["seed"], helper["extension"], helper["old"]
    unpack, pack = helper["unpack"], extension.packed
    with gzip.open(args.source / "seed-amalgam-colourings.json.gz", "rt") as stream:
        placed = next(row["placements"] for row in json.load(stream)["amalgams"]
                      if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    bank = verifier["read_bank"](args.source, old, [args.source / name for name in MORE])
    assert len(bank) == 984
    if args.more:
        bank = verifier["read_bank"](args.source, old, [args.source / name for name in MORE]+args.more)
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1
    steps = set(extension.all_steps())
    upper = sorted(d for d in steps if d > 0)
    assert len(steps) == 294 and len(upper) == 147 and all(-d in steps for d in steps)
    # Endpoint differences are twice these exact unit steps, and the midpoint
    # is the unique common unit neighbor of distance-two points.
    old_sites = {pack(p): i for i,p in enumerate(points)}
    contacts = defaultdict(list)
    for x,i in old_sites.items():
        for step in steps:
            y = x+step
            if y not in old_sites:
                contacts[y].append(i)
    contacts = {x: tuple(sorted(row)) for x,row in contacts.items()}
    centers = sorted(x for x,row in contacts.items() if len(row) >= 3)
    assert len(centers) == 11832
    palette_cache = {}
    endpoint_counts = Counter()
    gaps = Counter()
    total = 0
    serial = 0
    queue = []

    def palette(site):
        row = contacts[site]
        if row not in palette_cache:
            palette_cache[row] = helper["three_points"].list_masks(row, masks, full)
        return palette_cache[row]

    for center in centers:
        middle = palette(center)
        for direction in upper:
            left, right = center-direction, center+direction
            if left not in contacts or right not in contacts:
                continue
            equal, different = midpoint_support(palette(left), middle, palette(right))
            total += 1
            degrees = tuple(sorted((len(contacts[left]),len(contacts[right]))))
            endpoint_counts[degrees] += 1
            assert equal or different
            if not equal or not different:
                missing = "equal" if not equal else "different"
                support = equal | different
                gaps[missing] += 1
                serial += 1
                rank = support.bit_count(), -serial
                if args.limit and (len(queue) < args.limit or rank > queue[0][0]):
                    row = rank, (left,center,right), missing, support
                    if len(queue) < args.limit:
                        heapq.heappush(queue, row)
                    else:
                        heapq.heapreplace(queue, row)

    report = {"summary": {"bank": len(bank), "midpoints": len(centers), "path_shapes": total,
                          "gaps": dict(gaps), "old_endpoint_degrees": [[*k,v]
                          for k,v in sorted(endpoint_counts.items())]}}
    if args.output:
        report["candidates"] = [candidate(bank, support, triple, [contacts[x] for x in triple],
                                          missing, unpack)
                                for _,triple,missing,support in sorted(queue, reverse=True)]
        args.output.write_text(json.dumps(report)+"\n")
    print(json.dumps(report["summary"], sort_keys=True), flush=True)
    print(f"Exact replay took {perf_counter()-start:.2f} s.", flush=True)
    if args.expect_closed and gaps:
        raise SystemExit("The replay still has an uncovered terminal relation.")


if __name__ == "__main__":
    main()
