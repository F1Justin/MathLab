"""Verify supplement colourings on the actual 1,699-vertex graph of each gap."""
import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
import sys
import tarfile


def edges_of(geo, sites, group, old_edges):
    assert group == sorted(set(group)) and len(group) == 6
    assert all(0 <= x < len(sites) for x in group)
    items = [sites[x] for x in group]
    edges = set(old_edges)
    for i, v in enumerate(items):
        edges.update((a, 1693+i) for a in geo.contacts[v])
    for i, j in combinations(range(6), 2):
        if items[i]-items[j] in geo.unit:
            edges.add((1693+i, 1693+j))
    return sorted(edges)


def extension(row, edges):
    labels = list(row)
    neighbours = [[] for _ in range(6)]
    for a, b in edges:
        if b >= 1693:
            neighbours[b-1693].append(a)

    def visit(i):
        if i == 6:
            return "".join(labels)
        used = {labels[x] for x in neighbours[i]}
        for c in "01234":
            if c in used:
                continue
            labels.append(c)
            found = visit(i+1)
            if found:
                return found
            labels.pop()
        return None

    return visit(0)


def solve(edges, row):
    from pysat.solvers import Solver

    def literal(i, c):
        return 5*i+1+c

    with Solver(name="cadical300") as engine:
        for i in range(1699):
            engine.add_clause([literal(i, c) for c in range(5)])
            for c, d in combinations(range(5), 2):
                engine.add_clause([-literal(i, c), -literal(i, d)])
        for a, b in edges:
            for c in range(5):
                engine.add_clause([-literal(a, c), -literal(b, c)])
        engine.set_phases([literal(i,c) * (1 if int(x) == c else -1)
                           for i,x in enumerate(row) for c in range(5)])
        engine.conf_budget(150000)
        assert engine.solve_limited() is True
        model = set(engine.get_model())
        return "".join(str(next(c for c in range(5) if literal(i,c) in model)) for i in range(1699))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--count", type=Path, required=True)
    parser.add_argument("--witness", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--make", action="store_true")
    args = parser.parse_args()
    assert not sys.flags.optimize
    record = json.loads(args.count.read_text())
    groups = sorted(record["first_missing"])
    assert len(groups) == record["missing_count"] == len(set(map(tuple, groups)))
    f = run_path(str(args.source / "new-terminal-frontier.py"))
    geo = f["Geometry"](args.source, args.inputs, [args.source / "triple-prefix-extra.json.gz"])
    assert len(geo.bank) == 985
    sites = sorted((p for p, row in geo.contacts.items() if len(row) >= 2),
                   key=lambda p: (-len(geo.contacts[p]), p))
    assert len(sites) == 31677
    old_edges = geo.seed.edge_set(geo.points, 3, 2)
    assert len(old_edges) == 10182
    if args.make:
        with tarfile.open(args.source / "verification/five-fixed-prefix/artifacts.tar.xz") as archive:
            cover = archive.extractfile("result/true-coloured-coverings.json.gz")
            words = json.loads(gzip.decompress(cover.read()))
        old = list(dict.fromkeys(row["colours"][:1693] for row in words))
        for row in old:
            geo.seed.check_colours(row, 1693, old_edges)
        found = []
        for group in groups:
            edges = edges_of(geo, sites, group, old_edges)
            new_edges = [(a,b) for a,b in edges if b>=1693]
            word = next((w for row in old if (w := extension(row,new_edges))), None)
            if not word:
                print("Solve", group, flush=True)
                index = min(range(len(geo.bank)), key=lambda t: sum(
                    len({geo.bank[t][v] for v in geo.contacts[sites[i]]}) == 5 for i in group))
                word = solve(edges, geo.bank[index])
                old.append(word[:1693])
            geo.seed.check_colours(word, 1699, edges)
            found.append({"group":group, "colours":word})
        args.witness.write_bytes(gzip.compress(json.dumps(found,sort_keys=True).encode(),mtime=0))

    rows = json.loads(gzip.decompress(args.witness.read_bytes()))
    assert [r["group"] for r in rows] == groups
    distribution = Counter()
    for row in rows:
        edges = edges_of(geo, sites, row["group"], old_edges)
        new_edges = [(a,b) for a,b in edges if b>=1693]
        assert all(extension(prior,new_edges) is None for prior in geo.bank)
        word = row["colours"]
        assert isinstance(word,str) and len(word)==1699 and set(word)<=set("01234")
        assert all(word[a]!=word[b] for a,b in edges)
        distribution[len(edges)] += 1
    report = {"groups":len(rows), "distinct_old_colourings":len({r["colours"][:1693] for r in rows}),
              "edge_counts":dict(distribution), "models":len(geo.bank),
              "count_sha256":sha256(args.count.read_bytes()).hexdigest(),
              "witness_sha256":sha256(args.witness.read_bytes()).hexdigest()}
    args.report.write_text(json.dumps(report,sort_keys=True)+"\n")
    print(json.dumps(report,sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
