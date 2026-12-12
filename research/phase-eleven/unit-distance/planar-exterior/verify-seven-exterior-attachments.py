"""Seven attachments in the double-contact list, with at least one outside M3."""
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
    """Branch on unsatisfied degrees. Return each first completed set of size five, six or seven."""
    seen = set()

    def visit(chosen):
        if chosen in seen:
            return
        seen.add(chosen)
        left = 7 - len(chosen)
        count[f"size_{len(chosen)}"] += 1
        deficits = [(v, pool.require[v] - len(pool.neighbors(v) & chosen))
                    for v in sorted(chosen)]
        deficits = [(v, k) for v, k in deficits if k > 0]
        if not deficits:
            assert len(chosen)>=5
            yield chosen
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


class Extension:
    def __init__(self,pool):
        self.p = pool
        self.count = Counter()
        self.gaps = []
        self.solo = {x: pool.palette(x).nonempty for x in sorted(pool.isolated)}
        self.edges = {}
        for i,d in enumerate(pool.require):
            if d>1:
                continue
            for j in pool.neighbors(i):
                if i<j and pool.require[j]<=1:
                    self.edges[i,j] = pool.front["edge_support"](pool.palette(i),pool.palette(j))
        assert len(self.edges)==18432

    def mask(self,group,full):
        p = self.p
        positions = sorted(group)
        palettes = [p.palette(i) for i in positions]
        edges = [(i,j) for i,j in combinations(range(len(group)),2)
                 if positions[i] in p.neighbors(positions[j])]
        result = 0
        while True:
            part = p.short(palettes,edges,p.geo.full & ~result)
            if not part:
                return result
            assert not part & result
            result |= part
            if not full:
                return result

    def visit(self,group):
        assert len(group)==7
        assert all(self.p.require[i]<=len(group & self.p.neighbors(i)) for i in group)
        if not self.mask(group,False):
            self.gaps.append(sorted(group))

    def finish_one(self,group):
        assert len(group)==6
        p=self.p
        need={i for i in group if p.require[i]>len(group & p.neighbors(i))}
        near=set.union(*(p.neighbors(i) for i in group))-group
        if not need:
            self.count["detached_single_prefix"]+=1
            mask=self.mask(group,True)
            for j,a in self.solo.items():
                if not a & mask and j not in group and j not in near:
                    self.gaps.append(sorted(group | {j}))
        for j in near:
            if p.require[j]>len(group & p.neighbors(j)) or not need<=p.neighbors(j):
                continue
            self.count["incident_last"]+=1
            self.visit(group|{j})

    def complete(self,group):
        p=self.p
        assert all(p.require[i]<=len(group & p.neighbors(i)) for i in group)
        self.count[f"full_{len(group)}"]+=1
        if len(group)==7:
            self.visit(group)
            return
        if len(group)==6:
            self.finish_one(group)
            return
        assert len(group)==5
        near=set.union(*(p.neighbors(i) for i in group))-group
        mask=self.mask(group,True)
        # Neither final site touches the prefix. Test the full superset
        # of all eligible edges, and the superset of all pairs of isolates.
        for (i,j),a in self.edges.items():
            if not a & mask and not ({i,j} & (group|near)):
                self.gaps.append(sorted(group|{i,j}))
        for (i,a),(j,b) in combinations(self.solo.items(),2):
            if mask & a & b:
                continue
            if j not in p.neighbors(i) and not ({i,j} & (group|near)):
                self.gaps.append(sorted(group|{i,j}))
        # At least one site touches the prefix. Its only possible further
        # contribution is from the last site, which may be isolated as well.
        for x in near:
            if p.require[x] <= 1+len(group & p.neighbors(x)):
                self.count["incident_first"]+=1
                self.finish_one(group|{x})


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
    pool.front = run_path(str(args.source / "new-terminal-frontier.py"))
    pool.short = mod["four"]["support"]
    run = Extension(pool)
    for root in sorted(pool.active):
        for group in configurations(pool, root, run.count):
            assert min(group & pool.outer)==root
            run.complete(group)
    report = {"edges": edge_count, "core": dict(core), "models": len(geo.bank),
              "counts": dict(run.count), "gaps": run.gaps}
    gaps = run.gaps
    args.output.write_text(json.dumps(report, sort_keys=True) + "\n")
    print(json.dumps({**report, "gaps": len(gaps)}, sort_keys=True), flush=True)
    if args.expect_closed:
        assert not gaps


if __name__ == "__main__":
    main()
