"""Look for missing equality at sqrt(3) in the seed and one-point extensions."""

import argparse
from collections import Counter, defaultdict
import gzip
import heapq
import json
from pathlib import Path
from runpy import run_path
import sys


sys.dont_write_bytecode = True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=1000)
    parser.add_argument("--base-only", action="store_true")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("the limit must be nonnegative")
    sys.path.insert(0, str(args.source.resolve()))
    verifier = run_path(str(args.source/"verify-disconnected-triple-terminals.py"))
    helper = run_path(str(args.source/"verify-reduced-terminal-distances.py"))
    seed, extension, old = helper["seed"], helper["extension"], helper["old"]
    indices, union = verifier["indices"], verifier["bit_union"]
    unpack, pack = helper["unpack"], extension.packed
    with gzip.open(args.source/"seed-amalgam-colourings.json.gz", "rt") as stream:
        placement = next(row["placements"] for row in json.load(stream)["amalgams"]
                         if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placement)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    old_sites = {pack(p): i for i,p in enumerate(points)}
    directions = set(extension.all_steps())
    a = seed.difference(seed.power(14), seed.power(28))
    assert seed.squared_modulus(a) == (3,)+seed.ZERO[1:]
    raw_three = [seed.multiply(a, unpack(step)) for step in directions]
    assert all(seed.squared_modulus(row) == (3*343**2,)+seed.ZERO[1:] for row in raw_three)
    steps_three = {pack(row) for row in raw_three}
    assert len(steps_three) == len(directions) == 294
    old_pairs = sorted((i, old_sites[x+step]) for x,i in old_sites.items() for step in steps_three
                       if x+step in old_sites and i < old_sites[x+step])

    bank = verifier["read_bank"](args.source, old, args.more)
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1
    contacts = defaultdict(list)
    if not args.base_only:
        for x,i in old_sites.items():
            for step in directions:
                y = x+step
                if y not in old_sites:
                    contacts[y].append(i)
        checked_new = {(i, x+step) for x,i in old_sites.items() for step in steps_three
                       if len(contacts.get(x+step, ())) >= 2}
        isolated = sorted(x for x,row in contacts.items() if len(row) >= 5)
        assert len(isolated) == 2744
        active_sites = set(isolated) | {x for _, x in checked_new}
        palettes = {x: helper["three_points"].list_masks(contacts[x], masks, full) for x in active_sites}
        blocked = [full ^ palettes[x].nonempty for x in isolated]
        coverage = verifier["IsolatedSites"](isolated, blocked, directions, len(bank))
    shapes = Counter()
    gaps = Counter()
    stored = []
    rarity = []
    number = 0

    def add(kind, ends, new, valid, sure):
        nonlocal number
        gaps[kind] += 1
        number += 1
        if not args.limit:
            return
        score = (sure, valid.bit_count(), -number)
        if len(stored) == args.limit and score <= stored[0][0]:
            return
        row = bank[(valid & -valid).bit_length()-1]
        extra = "".join(min(set("01234") - {row[i] for i in contacts[x]}) for x in new)
        witness = row+extra
        u,v = ends
        assert witness[u] != witness[v]
        case = {"shape": kind, "type": "one-new" if v >= len(points) else "two-old",
                "new_points": [unpack(x) for x in new], "new_edges": [],
                "endpoints": ends, "try_relation": "equal", "opposite_witnesses": valid.bit_count(),
                "ordinary_opposite_colours": witness}
        if len(stored) < args.limit:
            heapq.heappush(stored, (score, case))
        else:
            heapq.heapreplace(stored, (score, case))

    for u,v in old_pairs:
        equal = union(left & right for left,right in zip(masks[u], masks[v]))
        shapes["base"] += 1
        rarity.append((equal.bit_count(), u, v))
        if not equal:
            add("base", (u,v), (), full, len(bank)+1)
            continue
        assert equal != full
        if args.base_only:
            continue
        shapes["old-pair-one-addition"] += len(isolated)
        for k in indices(coverage.covering_sites(equal)):
            x = isolated[k]
            available = palettes[x].nonempty
            assert available and not available & equal
            add("old-pair-one-addition", (u,v), (x,), available, equal.bit_count())
    if not args.base_only:
        for u,x in sorted(checked_new):
            palette = palettes[x]
            assert palette.nonempty
            equal = union(left & right for left,right in zip(palette.allowed, masks[u]))
            shapes["new-terminal-one-addition"] += 1
            if not equal:
                add("new-terminal-one-addition", (u,len(points)), (x,), palette.nonempty,
                    palette.nonempty.bit_count())
    summary = {"bank": len(bank), "constraints": dict(shapes), "missing": dict(gaps),
               "rarest_base_pairs": sorted(rarity)[:12]}
    args.output.write_text(json.dumps({"summary": summary,
                                       "candidates": [case for _,case in sorted(stored, reverse=True)]})+"\n")
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
