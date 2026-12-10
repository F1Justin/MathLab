"""Look for old pairs forced equal by two nonadjacent exact attachments."""

import argparse
from collections import defaultdict
import gzip
import heapq
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
import sys
from time import monotonic


sys.dont_write_bytecode = True
N = 1693


def maximum_union(blocked):
    rows = sorted(((row.bit_count(), row) for row in set(blocked)), reverse=True)
    largest = rows[0][0]
    for i, (size, left) in enumerate(rows):
        if 2*size <= largest:
            break
        for j in range(i+1, len(rows)):
            weight, right = rows[j]
            if size+weight <= largest:
                break
            largest = max(largest, (left | right).bit_count())
    return largest


def load(args):
    sys.path.insert(0, str(args.source.resolve()))
    verifier = run_path(str(args.source / "verify-disconnected-triple-terminals.py"))
    helper = run_path(str(args.source / "verify-reduced-terminal-distances.py"))
    seed, extension, old = helper["seed"], helper["extension"], helper["old"]
    with gzip.open(args.source/"seed-amalgam-colourings.json.gz", "rt") as stream:
        placement = next(row["placements"] for row in json.load(stream)["amalgams"]
                         if row["points"] == N)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placement)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (N, 10182)
    bank = verifier["read_bank"](args.source, old, args.more)
    masks = old["double_new"].old_color_masks(points, edges, bank)
    steps = set(extension.all_steps())
    assert len(steps) == 294
    old_points = {extension.packed(p): i for i,p in enumerate(points)}
    contacts = defaultdict(list)
    for x, i in old_points.items():
        for step in steps:
            y = x+step
            if y not in old_points:
                contacts[y].append(i)
    contacts = {x: tuple(sorted(row)) for x,row in contacts.items() if len(row) >= 5}
    assert len(contacts) == 2744
    full = (1 << len(bank))-1
    sites = tuple(sorted(contacts))
    blocked = []
    for x in sites:
        used = full
        for c in range(5):
            used_here = verifier["bit_union"](masks[i][c] for i in contacts[x])
            used &= used_here
        blocked.append(used)
    iso = verifier["IsolatedSites"](sites, blocked, steps, len(bank))
    return verifier, helper, points, bank, masks, contacts, iso, full


def probes(iso, required, pivot, indices, max_size):
    available_at_pivot = iso.columns[pivot]
    for a in indices(available_at_pivot):
        need = required & ~iso.blocked[a]
        if need.bit_count() > max_size:
            continue
        opposite = iso.covering_sites(need)
        if opposite:
            opposite &= ~iso.forbidden_sites(iso.sites[a])
            opposite &= ~(available_at_pivot & ((1 << (a+1))-1))
            for b in indices(opposite):
                yield tuple(sorted((a,b)))


def describe(a, b, u, v, support, points, bank, contacts, iso, helper):
    x, y = iso.sites[a], iso.sites[b]
    row = bank[(support & -support).bit_length()-1]
    assert row[u] == row[v]
    cx = min(set("01234")-{row[i] for i in contacts[x]})
    cy = min(set("01234")-{row[i] for i in contacts[y]})
    exact = helper["seed"].squared_modulus(helper["seed"].difference(points[u], points[v]))
    assert y-x not in iso.unit_steps
    return {"type": "two-old", "shape": "independent-double", "try_relation": "different",
            "new_points": [helper["unpack"](x), helper["unpack"](y)], "new_edges": [],
            "endpoints": [u,v], "squared_distance_at_scale_343": exact,
            "opposite_witnesses": support.bit_count(), "ordinary_opposite_colours": row+cx+cy}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=1000)
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must be nonnegative")
    start = monotonic()
    verifier, helper, points, bank, masks, contacts, iso, full = load(args)
    indices = verifier["indices"]
    all_sites_max = maximum_union(iso.blocked)
    universal = full ^ iso.all_blocked
    ordered_bits = sorted(((iso.columns[k].bit_count(), 1 << k, k) for k in range(len(bank))))
    max_size = max(b.bit_count() for b in iso.blocked)
    assert all_sites_max >= max_size and all_sites_max < len(bank)
    print(f"{len(bank)} verified bottom colourings, {len(iso.sites)} isolated sites, "
          f"pair exclusion ceiling {all_sites_max}, universal models {universal.bit_count()}.", flush=True)
    tested = 0
    gaps = 0
    queue = []
    for u, v in combinations(range(N), 2):
        ru, rv = masks[u], masks[v]
        same = (ru[0] & rv[0]) | (ru[1] & rv[1]) | (ru[2] & rv[2]) | (ru[3] & rv[3]) | (ru[4] & rv[4])
        diff = full ^ same
        assert diff
        count = diff.bit_count()
        if count > all_sites_max or diff & universal:
            continue
        tested += 1
        pivot = next(k for _, bit, k in ordered_bits if bit & diff)
        for a, b in probes(iso, diff, pivot, indices, max_size):
            gaps += 1
            support = full ^ (iso.blocked[a] | iso.blocked[b])
            assert support and support & diff == 0
            item = (count, support.bit_count(), -gaps, a, b, u, v, support)
            if args.limit and len(queue) < args.limit:
                heapq.heappush(queue, item)
            elif queue and item[:3] > queue[0][:3]:
                heapq.heapreplace(queue, item)
        if tested % 2500 == 0:
            print(f"{tested:,} possible old terminal masks tested, {gaps:,} gaps after "
                  f"{monotonic()-start:.1f}s (latest pair {u},{v}).", flush=True)
    candidates = [describe(*entry[3:], points, bank, contacts, iso, helper)
                  for entry in sorted(queue, reverse=True)]
    report = {"summary": {"bank": len(bank), "old_pairs": N*(N-1)//2, "probed_masks": tested,
                          "no_bank_witness": gaps, "seconds": monotonic()-start},
              "candidates": candidates}
    args.output.write_text(json.dumps(report)+"\n")
    print(json.dumps(report["summary"], sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
