"""Six attachments in the double-contact list, with at least one outside M3."""
import argparse
from collections import Counter
from itertools import combinations
import json
from math import comb
from pathlib import Path
from runpy import run_path
import subprocess
import sys
import tempfile


def configurations(pool, root, count):
    """Branch on unsatisfied degrees. Cover a prematurely closed five-set as well."""
    seen = set()

    def visit(chosen):
        if chosen in seen:
            return
        seen.add(chosen)
        left = 6 - len(chosen)
        count[f"size_{len(chosen)}"] += 1
        deficits = [(v, pool.require[v] - len(pool.neighbors(v) & chosen))
                    for v in sorted(chosen)]
        deficits = [(v, k) for v, k in deficits if k > 0]
        if not deficits:
            if left == 0:
                yield tuple(sorted(chosen))
                return
            assert left == 1
            count["closed_five"] += 1
            # A last site may be an isolated component. Include the whole list
            # with >= 5 old contacts, and all neighbours of any chosen site.
            candidates = set(pool.isolated)
            for v in chosen:
                candidates.update(pool.neighbors(v))
            for x in sorted(candidates - chosen):
                if x in pool.outer and x < root:
                    continue
                if pool.require[x] <= len(pool.neighbors(x) & chosen):
                    yield from visit(chosen | {x})
            return
        if any(k > left for _, k in deficits):
            return
        forced = None
        for v, k in deficits:
            if k == left:
                choices = pool.neighbors(v)
                forced = choices if forced is None else forced & choices
        best = None
        for v, k in deficits:
            choices = pool.neighbors(v) - chosen
            if forced is not None:
                choices &= forced
            options = sorted(x for x in choices if x not in pool.outer or x >= root)
            if len(options) < k:
                return
            key = (comb(len(options), k), -k, v)
            if best is None or key < best[0]:
                best = key, k, options
        for extra in combinations(best[2], best[1]):
            yield from visit(chosen.union(extra))

    yield from visit(frozenset((root,)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--executable", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expect-closed", action="store_true")
    args = parser.parse_args()
    assert not sys.flags.optimize
    mod = run_path(str(args.source / "planar-exterior/verify-five-exterior-attachments.py"))
    geo = run_path(str(args.source / "new-terminal-frontier.py"))["Geometry"](
        args.source, args.inputs, [])
    pool = mod["Pool"](geo, args.source / "verification/k-double-contacts.json.gz")
    with tempfile.TemporaryDirectory() as folder:
        images = Path(folder) / "images"
        edges = Path(folder) / "edges"
        pool.export(images)
        subprocess.run([str(args.executable.resolve()), str(images), str(edges)], check=True)
        edge_count = pool.read_edges(edges)
    core = Counter(len(pool.contacts[x]) for x in pool.peel())
    assert core == {2: 1168, 3: 8}
    pool.isolated = {x for x, d in enumerate(pool.require) if d == 0}
    assert len(pool.isolated) == 2744
    count, leaves = Counter(), Counter()
    gaps = []
    for root in sorted(pool.active):
        for group in configurations(pool, root, count):
            assert root == min(set(group) & pool.outer)
            links = [(i, j) for i, j in combinations(range(6), 2)
                     if group[i] in pool.neighbors(group[j])]
            degree = Counter(v for e in links for v in e)
            assert all(degree[i] >= pool.require[x] for i, x in enumerate(group))
            exterior = len(set(group) & pool.outer)
            leaves[(exterior, len(degree) == 6)] += 1
            if not mod["four"]["support"]([pool.palette(x) for x in group], links, geo.full):
                gaps.append(group)
    assert count["closed_five"] == 7
    assert count["size_6"] >= sum(leaves.values())
    report = {"edges": edge_count, "core": dict(core), "models": len(geo.bank),
              "counts": dict(count), "tested": sum(leaves.values()), "gaps": gaps,
              "by_exterior": [{"exterior": k, "no_isolate": dense, "groups": v}
                              for (k, dense), v in sorted(leaves.items())]}
    args.output.write_text(json.dumps(report, sort_keys=True) + "\n")
    print(json.dumps({**report, "gaps": len(gaps)}, sort_keys=True), flush=True)
    if args.expect_closed:
        assert not gaps


if __name__ == "__main__":
    main()
