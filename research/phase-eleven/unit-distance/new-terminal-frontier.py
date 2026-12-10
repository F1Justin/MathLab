"""Geometry, colour-mask projections, and witness output for three-point checks."""

from collections import Counter, defaultdict
from functools import lru_cache
import gzip
import heapq
from itertools import combinations, product
import json
from runpy import run_path
import sys


sys.dont_write_bytecode = True
COLORS = range(5)
PAIRS = {pair: i for i, pair in enumerate(combinations(COLORS, 2))}
MORE = (
    "disconnected-extra-colourings.json.gz",
    "disconnected-one-edge-colourings.json.gz",
    "disconnected-third-colourings.json.gz",
    "disconnected-fourth-colourings.json.gz",
)


def indices(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask ^= low


def union(rows):
    result = 0
    for value in rows:
        result |= value
    return result


def other_colors(palette):
    return tuple(palette.nonempty & ~only for only in palette.singleton)


def one_relation(available, old_masks):
    same = different = 0
    for a,b in zip(available, old_masks):
        same |= a & b
        different |= a & ~b
    return same, different


def two_relations(available, other):
    same = different = 0
    for a,b,c in zip(available, other.allowed, other.singleton):
        same |= a & b
        different |= a & ~c
    return same, different & other.nonempty


def edge_support(a, b):
    return a.nonempty & b.nonempty & ~union(x & y for x,y in zip(a.singleton,b.singleton))


def edge_avoiding(a, b):
    """For each removed colour, test both ends of an edge."""
    results = []
    for c in COLORS:
        conflict = 0
        for i in COLORS:
            if i != c:
                p = PAIRS[min(i,c),max(i,c)]
                conflict |= a.allowed[i] & a.confined[p] & b.allowed[i] & b.confined[p]
        results.append(a.nonempty & b.nonempty & ~(a.singleton[c] | b.singleton[c] | conflict))
    return tuple(results)


def edge_end_projection(center, leaf):
    return tuple(a & b for a,b in zip(center.allowed, other_colors(leaf)))


def midpoint_projection(left, right):
    return tuple(a & b for a,b in zip(other_colors(left),other_colors(right)))


def except_colour(available):
    return tuple(union(other for i,other in enumerate(available) if i != c) for c in COLORS)


class Geometry:
    def __init__(self, source, inputs, additions):
        sys.path.insert(0, str(source.resolve()))
        self.helper = run_path(str(source / "verify-reduced-terminal-distances.py"))
        verifier = run_path(str(source / "verify-disconnected-triple-terminals.py"))
        self.seed, self.ext, top = self.helper["seed"], self.helper["extension"], self.helper["old"]
        self.unpack = self.helper["unpack"]
        self.bank = verifier["read_bank"](source, top, [source / name for name in MORE])
        assert len(self.bank) == 984
        if additions:
            self.bank = verifier["read_bank"](source, top, [source / name for name in MORE]+additions)
        with gzip.open(source / "seed-amalgam-colourings.json.gz", "rt") as stream:
            placed = next(row["placements"] for row in json.load(stream)["amalgams"]
                          if row["points"] == 1693)
        self.points = self.seed.point_set(self.seed.read_seeds(inputs), 3, placed)
        edges = self.seed.edge_set(self.points, 3, 2)
        assert (len(self.points), len(edges)) == (1693,10182)
        self.full = (1 << len(self.bank))-1
        self.rows = top["double_new"].old_color_masks(self.points, edges, self.bank)
        self.old = {self.ext.packed(p): i for i,p in enumerate(self.points)}
        self.unit = set(self.ext.all_steps())
        self.two = set(top["double_new"].added.length_two_directions())
        assert (len(self.unit), len(self.two)) == (294,882)

        contacts = defaultdict(list)
        for x,i in self.old.items():
            for step in self.unit:
                y = x+step
                if y not in self.old:
                    contacts[y].append(i)
        self.contacts = {x: tuple(sorted(row)) for x,row in contacts.items()}
        self.third = {x for x,row in self.contacts.items() if len(row) >= 3}
        self.fourth = {x for x in self.third if len(self.contacts[x]) >= 4}
        self.fifth = {x for x in self.fourth if len(self.contacts[x]) >= 5}
        assert (len(self.third),len(self.fourth),len(self.fifth)) == (11832,5426,2744)
        self.cache = {}

    def palette(self, x):
        row = self.contacts.get(x, ())
        if row not in self.cache:
            self.cache[row] = self.helper["three_points"].list_masks(row, self.rows, self.full)
        return self.cache[row]

    def old_terminals(self, minimum):
        terminal = defaultdict(list)
        for p,i in self.old.items():
            for step in self.two:
                x = p+step
                if x not in self.old and len(self.contacts.get(x, ())) >= minimum:
                    terminal[x].append(i)
        return {x: tuple(sorted(vs)) for x,vs in terminal.items()}

    def edges(self, sites):
        for x in sorted(sites):
            for step in self.unit:
                y = x+step
                if x < y and y in sites:
                    yield x,y


class Covers:
    def __init__(self, blocked, bank_count):
        self.blocked = tuple(blocked)
        self.maximum = max(mask.bit_count() for mask in self.blocked)
        self.world = (1 << len(blocked))-1
        self.diff = union(blocked)
        columns = [bytearray((len(blocked)+7)//8) for _ in range(bank_count)]
        for i,row in enumerate(blocked):
            for k in indices(row):
                columns[k][i//8] |= 1 << (i % 8)
        self.columns = [int.from_bytes(column, "little") for column in columns]
        self.order = sorted(range(bank_count), key=lambda k: self.columns[k].bit_count())
        self.first = tuple((1 << k,k) for k in self.order[:48])
        self.covers = lru_cache(maxsize=16384)(self.covers)

    def covers(self, required):
        if required.bit_count() > self.maximum or required & ~self.diff:
            return 0
        possible = self.world
        for bit,k in self.first:
            if bit & required:
                possible &= self.columns[k]
                if not possible:
                    return 0
                required ^= bit
        for k in indices(required):
            possible &= self.columns[k]
            if not possible:
                return 0
        return possible

    def pairs(self, required, eligible):
        """Unordered index pairs of admissible isolates covering a required mask."""
        if required & ~self.diff or required.bit_count() > 2*self.maximum:
            return
        if not required:
            values = tuple(indices(eligible))
            yield from combinations(values, 2)
            return
        pivot = next(k for k in self.order if required & (1 << k))
        first = self.columns[pivot] & eligible
        for i in indices(first):
            second = self.covers(required & ~self.blocked[i]) & eligible
            second &= ~(first & ((1 << (i+1))-1))
            for j in indices(second):
                yield min(i,j),max(i,j)


class Report:
    def __init__(self, geometry, limit):
        self.geometry = geometry
        self.tested = Counter()
        self.gaps = Counter()
        self.queue = []
        self.limit = limit
        self.number = 0

    def check(self, shape, triple, links, ends, supported):
        self.tested[shape] += 1
        assert supported[0] or supported[1]
        if not supported[0]:
            self.gap(shape, triple, links, ends, "equal", supported[1])
        if not supported[1]:
            self.gap(shape, triple, links, ends, "different", supported[0])

    def gap(self, shape, triple, links, ends, missing, opposite):
        assert opposite
        self.gaps[shape, missing] += 1
        self.number += 1
        rank = opposite.bit_count(), -self.number
        if self.limit and (len(self.queue) < self.limit or rank > self.queue[0][0]):
            row = rank, shape, triple, links, ends, missing, opposite
            if len(self.queue) < self.limit:
                heapq.heappush(self.queue, row)
            else:
                heapq.heapreplace(self.queue, row)

    def materialize(self, shape, triple, links, ends, missing, opposite):
        geometry = self.geometry
        n = len(geometry.points)
        u,v = ends
        assert len(set(triple)) == 3 and not set(triple) & geometry.old.keys()
        assert tuple((i,j) for i,j in combinations(range(3),2)
                     if triple[j]-triple[i] in geometry.unit) == links
        seed_points = [geometry.ext.packed(geometry.points[i]) if i < n else triple[i-n]
                       for i in ends]
        assert seed_points[1]-seed_points[0] in geometry.two
        row = geometry.bank[(opposite & -opposite).bit_length()-1]
        lists = [{str(c) for c in COLORS}-{row[i] for i in geometry.contacts.get(x, ())} for x in triple]
        chosen = next("".join(cs) for cs in product(*map(sorted, lists))
                      if all(cs[i] != cs[j] for i,j in links) and
                      ((row+"".join(cs))[u] == (row+"".join(cs))[v]) == (missing == "different"))
        return {"shape": shape, "type": "two-new" if u >= n else "one-new",
                "endpoints": ends, "try_relation": missing,
                "new_points": [geometry.unpack(x) for x in triple], "new_edges": links,
                "opposite_witnesses": opposite.bit_count(), "ordinary_opposite_colours": row+chosen}

    def finish(self, output, expected, elapsed):
        summary = {"bank": len(self.geometry.bank), "tests": dict(sorted(self.tested.items())),
                   "gaps": {"/".join(k): v for k,v in sorted(self.gaps.items())}}
        if output:
            cases = [self.materialize(*entry[1:]) for entry in sorted(self.queue, reverse=True)]
            output.write_text(json.dumps({"summary": summary, "candidates": cases})+"\n")
        print(json.dumps(summary, sort_keys=True), flush=True)
        print(f"Exact check took {elapsed:.2f} seconds.", flush=True)
        if expected and self.gaps:
            raise SystemExit("At least one required terminal relation still needs a witness.")
