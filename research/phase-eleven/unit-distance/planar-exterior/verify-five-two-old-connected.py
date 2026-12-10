"""Audit connected local five-point attachments with an old-degree-two center."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


MODES = ("four-neighbours", "two-shared", "one-shared")
COLORS = range(5)


def witness(palettes, links, full):
    neighbours = [set() for _ in palettes]
    for i, j in links:
        neighbours[i].add(j)
        neighbours[j].add(i)
    order = sorted(range(len(palettes)), key=lambda i: (-len(neighbours[i]), palettes[i].nonempty.bit_count()))
    earlier = [tuple(order.index(i) for i in neighbours[j] if order.index(i) < k)
               for k, j in enumerate(order)]
    chosen = []

    def extend(index, active):
        if index == len(order):
            return active
        forbidden = {chosen[i] for i in earlier[index]}
        for color, bank in enumerate(palettes[order[index]].allowed):
            same_model = active & bank
            if same_model and color not in forbidden:
                chosen.append(color)
                found = extend(index + 1, same_model)
                chosen.pop()
                if found:
                    return found
        return 0

    return extend(0, full)


def one_shared_support(frontier, palettes, leaf_links):
    """Model masks for each prescribed colour of the leaf meeting the fifth point."""
    hub, anchor, b, c = palettes
    union = frontier["union"]
    ab, ac, bc = leaf_links
    other = frontier["other_colors"]
    if not (ab or ac):
        root_compat = (frontier["edge_avoiding"](b, c) if bc else
                       tuple(x & y for x, y in zip(other(b), other(c))))
        active = [x & y for x, y in zip(root_compat, hub.allowed)]
        return tuple(anchor.allowed[d] & union(x for i, x in enumerate(active) if i != d) for d in COLORS)
    result = []
    for attached_color in COLORS:
        all_hub_colors = 0
        for hub_color, active in enumerate(hub.allowed):
            if hub_color == attached_color:
                continue
            active &= anchor.allowed[attached_color]
            if not active:
                continue
            b_colors = tuple(x for i, x in enumerate(b.allowed)
                             if i != hub_color and (not ab or i != attached_color))
            c_colors = tuple(x for i, x in enumerate(c.allowed)
                             if i != hub_color and (not ac or i != attached_color))
            if bc:
                b_indices = [i for i in COLORS if i != hub_color and (not ab or i != attached_color)]
                c_indices = [i for i in COLORS if i != hub_color and (not ac or i != attached_color)]
                support = union(x & y for i, x in zip(b_indices, b_colors)
                                for j, y in zip(c_indices, c_colors) if i != j)
            else:
                support = union(b_colors) & union(c_colors)
            all_hub_colors |= active & support
        result.append(all_hub_colors)
    return tuple(result)


class Audit:
    def __init__(self, geo, frontier, limit):
        self.geo = geo
        self.frontier = frontier
        self.limit = limit
        self.contacts = {x: row for x, row in geo.contacts.items() if len(row) >= 2}
        self.hubs = sorted(x for x, row in self.contacts.items() if len(row) == 2)
        self.old_degree = {x: len(row) for x, row in self.contacts.items()}
        self.near = {x: set() for x in self.contacts}
        for x, y in geo.edges(self.contacts):
            self.near[x].add(y)
            self.near[y].add(x)
        self.counts = Counter()
        self.gaps = []
        self.complete = []

    def stop(self):
        return self.limit and len(self.gaps) >= self.limit

    def report(self, mode, sites):
        links = [(i, j) for i, j in combinations(range(5), 2) if sites[j] in self.near[sites[i]]]
        expected = 4 if mode == "four-neighbours" else 3
        assert sum(i == 0 for i, j in links) == expected
        assert all(self.old_degree[x] + sum(i in pair for pair in links) >= 5 for i, x in enumerate(sites))
        self.gaps.append({"mode": mode, "scale": 343, "new_points": [self.geo.unpack(x) for x in sites],
                          "old_neighbours": [self.contacts[x] for x in sites], "new_edges": links})

    def check(self, mode, sites, links):
        self.counts[(mode, len(links))] += 1
        palettes = [self.geo.palette(x) for x in sites]
        if len(links) == 4:
            avoiding = [self.frontier["other_colors"](p) for p in palettes[1:]]
            found = any(a & b & c & d & e for a, b, c, d, e in zip(palettes[0].allowed, *avoiding))
        else:
            found = witness(palettes, links, self.geo.full)
        if not found:
            self.report(mode, sites)

    def possible_leaves(self, hub, threshold):
        near = self.near[hub]
        return {x for x in near if self.old_degree[x] + len(self.near[x] & near) >= threshold}

    def four_neighbours(self):
        for hub in self.hubs:
            for leaves in combinations(sorted(self.possible_leaves(hub, 4)), 4):
                links = [(i, j) for i, j in combinations(range(4), 2) if leaves[j] in self.near[leaves[i]]]
                if any(self.old_degree[x] + sum(i in edge for edge in links) < 4
                       for i, x in enumerate(leaves)):
                    continue
                self.check("four-neighbours", (hub, *leaves),
                           [(0, j) for j in range(1, 5)] + [(a+1, b+1) for a, b in links])
                if self.stop():
                    return

    def two_shared(self):
        for hub in self.hubs:
            near = self.near[hub]
            ordinary_leaves = self.possible_leaves(hub, 4)
            for a, b in combinations(sorted(self.possible_leaves(hub, 3)), 2):
                fifth = a + b - hub
                if fifth == hub or fifth in near or fifth not in self.geo.third:
                    continue
                assert fifth in self.near[a] and fifth in self.near[b]
                ab = b in self.near[a]
                for c in ordinary_leaves - {a, b}:
                    ac, bc = c in self.near[a], c in self.near[b]
                    if (self.old_degree[a] + ab + ac < 3 or self.old_degree[b] + ab + bc < 3
                            or self.old_degree[c] + ac + bc < 4):
                        continue
                    assert fifth not in self.near[c]
                    links = [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4)]
                    links.extend((i, j) for present, i, j in ((ab, 1, 2), (ac, 1, 3), (bc, 2, 3)) if present)
                    self.check("two-shared", (hub, a, b, c, fifth), links)
                    if self.stop():
                        return

    def one_shared(self):
        avoid = self.frontier["other_colors"]
        for hub in self.hubs:
            near = self.near[hub]
            ordinary_leaves = self.possible_leaves(hub, 4)
            for a in sorted(self.possible_leaves(hub, 3)):
                possible = (self.near[a] & self.geo.fourth) - near - {hub}
                if not possible:
                    continue
                for b, c in combinations(sorted(ordinary_leaves - {a}), 2):
                    ab, ac, bc = b in self.near[a], c in self.near[a], c in self.near[b]
                    if (self.old_degree[a] + ab + ac < 3 or self.old_degree[b] + ab + bc < 4
                            or self.old_degree[c] + ac + bc < 4):
                        continue
                    choices = possible - self.near[b] - self.near[c]
                    if not choices:
                        continue
                    palettes = [self.geo.palette(x) for x in (hub, a, b, c)]
                    support = one_shared_support(self.frontier, palettes, (ab, ac, bc))
                    self.counts[("one-shared", 4+ab+ac+bc)] += len(choices)
                    for fifth in sorted(choices):
                        if not any(x & y for x, y in zip(support, avoid(self.geo.palette(fifth)))):
                            self.report("one-shared", (hub, a, b, c, fifth))
                            if self.stop():
                                return

    def run(self, modes):
        searches = dict(zip(MODES, (self.four_neighbours, self.two_shared, self.one_shared)))
        for mode in modes:
            searches[mode]()
            if self.stop():
                break
            self.complete.append(mode)
            print(json.dumps({"mode": mode, "cases": sum(n for (m, _), n in self.counts.items() if m == mode),
                              "gaps_so_far": len(self.gaps)}), flush=True)
        return {"bank": len(self.geo.bank), "hubs": len(self.hubs), "sites": len(self.contacts),
                "edges": sum(map(len,self.near.values()))//2, "complete": self.complete,
                "counts": [{"mode": mode, "new_edges": degree, "cases": n}
                           for (mode, degree), n in sorted(self.counts.items())], "gaps": self.gaps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", action="append", choices=MODES)
    parser.add_argument("--gap-limit", type=int, default=32)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    assert args.gap_limit >= 0
    frontier = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source, args.inputs, [])
    modes = list(dict.fromkeys(args.mode or MODES))
    result = Audit(geo, frontier, args.gap_limit).run(modes)
    args.output.write_text(json.dumps(result, sort_keys=True)+"\n")
    print(json.dumps({**result, "gaps": len(result["gaps"])}, sort_keys=True), flush=True)
    if args.expect_closed:
        assert result["complete"] == modes and not result["gaps"]


if __name__ == "__main__":
    main()
