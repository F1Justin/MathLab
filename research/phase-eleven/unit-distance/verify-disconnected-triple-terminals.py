"""Replay all old distance-two constraints on the disconnected three-point extensions."""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
from hashlib import sha256
import heapq
from itertools import combinations, product
import json
from pathlib import Path
from runpy import run_path
import sys
from time import perf_counter


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ARCHIVE = "connected-triple-terminal-colourings.json.gz"
ARCHIVE_HASH = "bd393b34196d8a3ac98ea7569d639d91f5b1bb31d9c061806997edeab0715063"


def indices(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask ^= low


def bit_union(masks):
    value = 0
    for mask in masks:
        value |= mask
    return value


def support_of_edge(left, right):
    same_singleton = bit_union(a & b for a, b in zip(left.singleton, right.singleton))
    return left.nonempty & right.nonempty & ~same_singleton


class IsolatedSites:
    def __init__(self, sites, blocked, unit_steps, bank_count):
        self.sites = sites
        self.blocked = blocked
        self.lookup = {x: i for i, x in enumerate(sites)}
        self.unit_steps = unit_steps
        self.columns = [0]*bank_count
        self.all_sites = (1 << len(sites))-1
        for i, mask in enumerate(blocked):
            for k in indices(mask):
                self.columns[k] |= 1 << i
        self.rare_bits = sorted(range(bank_count), key=lambda k: self.columns[k].bit_count())[:64]
        self.covering_sites = lru_cache(maxsize=32768)(self.covering_sites)
        self.forbidden_sites = lru_cache(maxsize=None)(self.forbidden_sites)
        # A model outside this union can colour every isolated site.
        self.all_blocked = bit_union(blocked)

    def covering_sites(self, wanted):
        result = self.all_sites
        # Hit the sparsest columns first whenever they occur in the request.
        for k in self.rare_bits:
            bit = 1 << k
            if wanted & bit:
                result &= self.columns[k]
                if not result:
                    return 0
                wanted ^= bit
        for k in indices(wanted):
            result &= self.columns[k]
            if not result:
                return 0
        return result

    def forbidden_sites(self, x):
        bad = 0
        if x in self.lookup:
            bad = 1 << self.lookup[x]
        for step in self.unit_steps:
            if x+step in self.lookup:
                bad |= 1 << self.lookup[x+step]
        return bad

    def mask_classes(self, relation):
        groups = defaultdict(int)
        for i, blocked in enumerate(self.blocked):
            groups[blocked & relation] |= 1 << i
        return sorted(((mask.bit_count(), mask, members) for mask, members in groups.items()),
                      reverse=True)


def independent_cases(isolated, relation, classes):
    """Yield each geometric independent triple whose three masks cover relation."""
    if relation & ~isolated.all_blocked:
        return
    size = relation.bit_count()
    suffix = [0]*(len(classes)+1)
    for j in range(len(classes)-1, -1, -1):
        suffix[j] = suffix[j+1] | classes[j][2]
    for i, (first_size, first, first_sites) in enumerate(classes):
        if 3*first_size < size:
            break
        for j in range(i, len(classes)):
            second_size, second, second_sites = classes[j]
            if first_size+2*second_size < size:
                break
            remaining = relation & ~(first | second)
            if remaining.bit_count() > second_size:
                continue
            third_sites = isolated.covering_sites(remaining) & suffix[j]
            if not third_sites:
                continue
            for a in indices(first_sites):
                x = isolated.sites[a]
                nonadjacent = ~isolated.forbidden_sites(x)
                after_a = ~((1 << (a+1))-1) if i == j else -1
                for b in indices(second_sites & nonadjacent & after_a):
                    y = isolated.sites[b]
                    earlier_in_same_class = second_sites & ((1 << (b+1))-1)
                    eligible = third_sites & nonadjacent & ~isolated.forbidden_sites(y)
                    for c in indices(eligible & ~earlier_in_same_class):
                        yield tuple(sorted((x, y, isolated.sites[c])))


def one_edge_cases(isolated, relation, classes, edges):
    """Yield each edge-plus-isolate triple whose two masks cover relation."""
    max_isolated = classes[0][0]
    size = relation.bit_count()
    for global_size, blocked, x, y in edges:
        if global_size+max_isolated < size:
            break
        remaining = relation & ~blocked
        if remaining.bit_count() > max_isolated:
            continue
        eligible = isolated.covering_sites(remaining)
        if eligible:
            eligible &= ~(isolated.forbidden_sites(x) | isolated.forbidden_sites(y))
            for k in indices(eligible):
                yield tuple(sorted((x, y, isolated.sites[k])))


def shape_cases(isolated, relation, edges, edge_union):
    # A model that works on every edge and isolated site settles both shapes.
    if relation & ~(isolated.all_blocked | edge_union):
        return
    classes = isolated.mask_classes(relation)
    for shape, cases in (("independent", independent_cases(isolated, relation, classes)),
                         ("one-edge", one_edge_cases(isolated, relation, classes, edges))):
        for patch in cases:
            yield shape, patch


def read_bank(source, old, more):
    bank = old["read_bank"]()
    adjacent = json.loads((source / "adjacent-attachment-inequality-colouring.json").read_text())
    bank.append(adjacent["colours"][:1693])
    raw = (source / ARCHIVE).read_bytes()
    assert sha256(raw).hexdigest() == ARCHIVE_HASH
    bank.extend(json.loads(gzip.decompress(raw)))
    assert len(set(bank)) == len(bank) == 802
    for extra in more:
        bank.extend(json.loads(gzip.decompress(extra.read_bytes())))
    return list(dict.fromkeys(bank))


def load(source, inputs, more):
    sys.path.insert(0, str(source.resolve()))
    helper = run_path(str(source / "verify-reduced-terminal-distances.py"))
    seed, extension, old = helper["seed"], helper["extension"], helper["old"]
    with gzip.open(source / "seed-amalgam-colourings.json.gz", "rt") as stream:
        placement = next(row["placements"] for row in json.load(stream)["amalgams"]
                         if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(inputs), 3, placement)
    edges = seed.edge_set(points, 3, 2)
    assert (len(points), len(edges)) == (1693, 10182)
    old_points = {extension.packed(x): i for i, x in enumerate(points)}
    unit = set(extension.all_steps())
    length_two = set(old["double_new"].added.length_two_directions())
    assert (len(unit), len(length_two)) == (294, 882)

    bank = read_bank(source, old, more)
    row_masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1
    pairs = {(i, old_points[x+d]) for x, i in old_points.items() for d in length_two
             if x+d in old_points and i < old_points[x+d]}
    assert len(pairs) == 237
    relations = defaultdict(list)
    for u, v in sorted(pairs):
        eq = bit_union(a & b for a, b in zip(row_masks[u], row_masks[v]))
        assert eq and eq != full
        relations[eq].append((u, v, "equal"))
        relations[full ^ eq].append((u, v, "different"))

    contacts = defaultdict(list)
    for x, i in old_points.items():
        for step in unit:
            if x+step not in old_points:
                contacts[x+step].append(i)
    contacts = {x: tuple(sorted(row)) for x, row in contacts.items() if len(row) >= 4}
    palettes = {x: helper["three_points"].list_masks(row, row_masks, full)
                for x, row in contacts.items()}
    isolated = sorted(x for x, row in contacts.items() if len(row) >= 5)
    assert (len(contacts), len(isolated)) == (5426, 2744)
    isolated = IsolatedSites(isolated, [full ^ palettes[x].nonempty for x in isolated], unit, len(bank))
    new_edges = []
    for x in contacts:
        for step in unit:
            y = x+step
            if x < y and y in contacts:
                blocked = full ^ support_of_edge(palettes[x], palettes[y])
                new_edges.append((blocked.bit_count(), blocked, x, y))
    assert len(new_edges) == 18432
    new_edges.sort(reverse=True)
    return helper, bank, contacts, palettes, unit, isolated, new_edges, relations


def describe(shape, patch, u, v, mode, support, bank, contacts, unit, unpack):
    links = [(i, j) for i, j in combinations(range(3), 2) if patch[j]-patch[i] in unit]
    assert len(links) == (shape == "one-edge")
    assert len(set(patch)) == 3
    assert all(len(contacts[x])+sum(i in edge for edge in links) >= 5 for i, x in enumerate(patch))
    row = bank[(support & -support).bit_length()-1]
    allowed = [sorted(set("01234")-{row[i] for i in contacts[x]}) for x in patch]
    tail = next(chosen for chosen in product(*allowed) if all(chosen[i] != chosen[j] for i, j in links))
    assert (row[u] == row[v]) == (mode == "different")
    return {"shape": shape, "type": "two-old", "try_relation": mode, "endpoints": [u, v],
            "opposite_witnesses": support.bit_count(), "ordinary_opposite_colours": row+"".join(tail),
            "new_points": [list(unpack(x)) for x in patch], "new_edges": links}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, default=HERE)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--more", type=Path, action="append", default=[])
    parser.add_argument("--limit", type=int, default=1200, help="maximum number of distinct gaps to save")
    parser.add_argument("--expect-closed", action="store_true")
    parser.add_argument("--require-unequal", action="store_true",
                        help="replay just the unequal relations and require every one to hold")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must be nonnegative")
    start = perf_counter()
    helper, bank, contacts, palettes, unit, isolated, new_edges, relations = load(args.source,
                                                                                  args.inputs, args.more)
    counts = Counter()
    queue = []
    serial = 0
    if args.require_unequal:
        relations = {r: [case for case in cases if case[-1] == "different"]
                     for r, cases in relations.items() if any(case[-1] == "different" for case in cases)}
        assert sum(map(len, relations.values())) == 237
    print(f"{len(bank)} verified seed models, {len(relations)} distinct relation masks "
          f"for {sum(map(len, relations.values()))} terminal constraints.", flush=True)
    ordered = sorted(relations, key=lambda r: (r.bit_count(), relations[r]))
    edge_union = bit_union(edge[1] for edge in new_edges)
    for number, relation in enumerate(ordered, 1):
        for shape, patch in shape_cases(isolated, relation, new_edges, edge_union):
            support = palettes[patch[0]].nonempty
            support &= palettes[patch[1]].nonempty & palettes[patch[2]].nonempty
            if shape == "one-edge":
                (x, y), = ((x, y) for x, y in combinations(patch, 2) if y-x in unit)
                support &= support_of_edge(palettes[x], palettes[y])
            assert support and not support & relation
            for u, v, mode in relations[relation]:
                counts[shape, "two-old", mode] += 1
                if args.output and args.limit:
                    serial += 1
                    rank = (support.bit_count(), relation.bit_count(), -serial)
                    item = (rank, shape, patch, u, v, mode, support)
                    if len(queue) < args.limit:
                        heapq.heappush(queue, item)
                    elif item[0] > queue[0][0]:
                        heapq.heapreplace(queue, item)
        if number % 25 == 0:
            print(f"{number}/{len(ordered)} relation masks, {sum(counts.values())} gaps "
                  f"in {perf_counter()-start:.1f}s.", flush=True)
    report = {"bank": len(bank), "relations": sum(map(len, relations.values())),
              "unique_relation_masks": len(relations),
              "one_edges": len(new_edges), "isolated_sites": len(isolated.sites),
              "no_bank_witness": {"/".join(tag): count for tag, count in sorted(counts.items())}}
    if args.output:
        candidates = [describe(*item[1:], bank, contacts, unit, helper["unpack"])
                      for item in sorted(queue, reverse=True)]
        args.output.write_text(json.dumps({"summary": report, "candidates": candidates})+"\n")
    print(json.dumps(report, sort_keys=True), flush=True)
    if (args.expect_closed or args.require_unequal) and counts:
        raise SystemExit("At least one checked disconnected triple and relation still needs a witness.")


if __name__ == "__main__":
    main()
