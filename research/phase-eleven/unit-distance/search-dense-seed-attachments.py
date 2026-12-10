"""Build a dense single-step unit-distance extension and check ordinary colours."""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
from heapq import heapify, heappop, heappush
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path
from shutil import copyfileobj
import subprocess
from time import monotonic


ROOT_ORDER = 1693


def literal(vertex, colour, k):
    return k * vertex + colour + 1


def clauses(order, edges, anchor, k):
    colors = range(k)
    rows = []
    for i in range(order):
        variables = [literal(i, c, k) for c in colors]
        rows.append(variables)
        rows.extend([-a, -b] for a, b in combinations(variables, 2))
    rows.extend([-literal(a, c, k), -literal(b, c, k)] for a, b in edges for c in colors)
    rows.extend([literal(i, c, k)] for c, i in enumerate(anchor))
    return rows


def dimacs(path, count, rows):
    with path.open("w") as file:
        print(f"p cnf {count} {len(rows)}", file=file)
        for row in rows:
            print(*row, 0, file=file)


def normalize(word, anchor, k):
    names = [word[i] for i in anchor]
    assert len(set(names)) == len(anchor)
    names.extend(c for c in range(k) if c not in names)
    renaming = {c: i for i, c in enumerate(names)}
    return [renaming[c] for c in word]


def label_count(word, edges):
    return sum(word[a] == word[b] for a, b in edges)


def greedy_new(new_neighbours, old_neighbours, base, k):
    word = [*base, *([-1] * len(new_neighbours))]
    loads = [0] * k
    blocked = [Counter(base[i] for i in ns) for ns in old_neighbours]
    active = [(-len(c), -len(new_neighbours[i]), i) for i, c in enumerate(blocked)]
    heapify(active)
    while active:
        neg_saturation, _, i = heappop(active)
        if word[len(base)+i] >= 0 or neg_saturation != -len(blocked[i]):
            continue
        colour = min(range(k), key=lambda c: (blocked[i][c], loads[c], c))
        word[len(base)+i] = colour
        loads[colour] += 1
        for j in new_neighbours[i]:
            if word[len(base)+j] >= 0:
                continue
            lost = not blocked[j][colour]
            blocked[j][colour] += 1
            if lost:
                heappush(active, (-len(blocked[j]), -len(new_neighbours[j]), j))
    return word


def from_six(word, edges):
    pair_count = Counter(tuple(sorted((word[a], word[b]))) for a, b in edges)
    a, b = min(combinations(range(6), 2), key=lambda pair: (pair_count[pair], pair))
    return [a if c == b else c - (c > b) for c in word]


class DenseExtension:
    def __init__(self, source, inputs, minimum_old, limit):
        frontier = run_path(str(source/"new-terminal-frontier.py"))
        self.geo = geo = frontier["Geometry"](source, inputs, [])
        sites = sorted((x for x, row in geo.contacts.items() if len(row) >= minimum_old),
                       key=lambda x: (-len(geo.contacts[x]), x))
        self.sites = sites[:limit or None]
        self.points = [*geo.points, *(geo.unpack(x) for x in self.sites)]
        self.edges = edges = sorted(geo.seed.edge_set(self.points, 3, 3))
        old_edges = geo.seed.edge_set(geo.points, 3, 2)
        assert len(geo.points) == ROOT_ORDER and len(set(self.points)) == len(self.points)
        assert {pair for pair in edges if pair[1] < ROOT_ORDER} == old_edges
        old_near = [set() for _ in geo.points]
        for a, b in old_edges:
            old_near[a].add(b)
            old_near[b].add(a)
        self.anchor = min((a, b, c) for a, b in old_edges for c in old_near[a] & old_near[b] if c > b)
        self.old_neighbours = [geo.contacts[x] for x in self.sites]
        assert {pair for pair in edges if pair[0] < ROOT_ORDER <= pair[1]} == {
            (i, ROOT_ORDER+j) for j, contacts in enumerate(self.old_neighbours) for i in contacts}
        self.new_neighbours = [[] for _ in self.sites]
        extra_edges = 0
        for i, j in edges:
            if i >= ROOT_ORDER:
                self.new_neighbours[i-ROOT_ORDER].append(j-ROOT_ORDER)
                self.new_neighbours[j-ROOT_ORDER].append(i-ROOT_ORDER)
                extra_edges += 1
        if minimum_old == 5 and not limit:
            assert (len(self.sites), extra_edges) == (2744, 6888)
        self.metadata = {"scale": 343, "vertices": len(self.points), "edges": len(edges),
                         "new_edges": extra_edges, "old_new_edges": sum(map(len, self.old_neighbours)),
                         "attachment_degree_histogram": dict(Counter(map(len,self.old_neighbours))),
                         "minimum_old": minimum_old, "limit": limit}
        self.bank = sorted(geo.bank, key=lambda row: sum(len({row[i] for i in near}) == 5
                                                        for near in self.old_neighbours))

    def geometry_bytes(self):
        return json.dumps({"metadata": self.metadata, "points": self.points, "edges": self.edges,
                           "normalization_triangle": self.anchor}, sort_keys=True).encode() + b"\n"

    def check(self, word, k):
        self.geo.seed.check_colours(word, len(self.points), self.edges, colours=k)

    def phases(self, size, k, prior):
        words = [greedy_new(self.new_neighbours, self.old_neighbours, list(map(int, base)), k)
                 for base in self.bank[:size]]
        if k == 5 and prior:
            words.append(from_six(prior, self.edges))
        best = min(words, key=lambda row: label_count(row, self.edges))
        # The old anchor triangle stays proper for bank starts. It may need
        # relabeling before the merged six-colour phase becomes usable.
        if len({best[i] for i in self.anchor}) != len(self.anchor):
            best = min(words[:-1], key=lambda row: label_count(row, self.edges))
        return normalize(best, self.anchor, k)


def check_drat(path, cnf, proof, proof_check_seconds):
    try:
        command = subprocess.run([str(path.resolve()), str(cnf), str(proof), "-i"],
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True, timeout=proof_check_seconds)
    except subprocess.TimeoutExpired:
        return "DRAT_CHECK_TIMEOUT"
    proof.with_suffix(".check.log").write_text(command.stdout)
    if command.returncode or "s VERIFIED" not in command.stdout.splitlines():
        return "DRAT_CHECK_FAILED"
    return "UNSAT_DRAT_VERIFIED"


def solve(problem, work, k, args, phase):
    from pysat.solvers import Solver

    order = len(problem.points)
    rows = clauses(order, problem.edges, problem.anchor, k)
    cnf = work/f"ordinary-{k}.cnf"
    dimacs(cnf, k*order, rows)
    print(json.dumps({"k": k, "cnf_sha256": sha256(cnf.read_bytes()).hexdigest(),
                      "starting_conflicts": label_count(phase, problem.edges)}), flush=True)
    if not label_count(phase, problem.edges):
        word = "".join(map(str, phase))
        problem.check(word, k)
        return "SAT_VERIFIED", word
    duration = args.five_seconds if k == 5 else args.six_seconds
    deadline = monotonic() + duration
    with Solver(name=args.solver, bootstrap_with=rows, with_proof=args.drat_trim is not None) as solver:
        solver.set_phases([literal(i, c, k) if c == colour else -literal(i, c, k)
                           for i, colour in enumerate(phase) for c in range(k)])
        result = None
        while result is None and monotonic() < deadline:
            solver.conf_budget(args.chunk)
            result = solver.solve_limited()
        print(json.dumps({"k": k, "stats": solver.accum_stats(), "solver_answer": result}), flush=True)
        if result is True:
            model = {x for x in solver.get_model() if x > 0}
            labels = [[c for c in range(k) if literal(i, c, k) in model] for i in range(order)]
            assert all(len(row) == 1 for row in labels)
            word = "".join(str(row[0]) for row in labels)
            problem.check(word, k)
            return "SAT_VERIFIED", word
        if result is None:
            return "UNKNOWN", None
        if args.drat_trim is None:
            return "UNSAT_AWAITING_DRAT", None
        import pysolvers
        pysolvers.flushpr(solver.solver.prfp)
        solver.solver.prfile.seek(0)
        proof = work/f"ordinary-{k}.drat"
        with proof.open("wb") as out:
            copyfileobj(solver.solver.prfile, out)
    return check_drat(args.drat_trim, cnf, proof, args.check_seconds), None


def replay(problem, work, args):
    assert gzip.decompress((work/"geometry.json.gz").read_bytes()) == problem.geometry_bytes()
    verdict = {}
    for k in (5, 6):
        colour = work/f"witness-{k}.txt"
        proof = work/f"ordinary-{k}.drat"
        if colour.is_file():
            problem.check(colour.read_text().strip(), k)
            verdict[k] = "SAT_VERIFIED"
        if proof.is_file():
            assert args.drat_trim and k not in verdict
            cnf = work/f"rebuilt-{k}.cnf"
            dimacs(cnf, k*len(problem.points), clauses(len(problem.points), problem.edges, problem.anchor, k))
            assert sha256(cnf.read_bytes()).digest() == sha256((work/f"ordinary-{k}.cnf").read_bytes()).digest()
            verdict[k] = check_drat(args.drat_trim, cnf, proof, args.check_seconds)
    return verdict


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--minimum-old", type=int, default=5)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--mode", choices=("export", "search", "replay"), default="search")
    parser.add_argument("--k", type=int, action="append", choices=(5, 6))
    parser.add_argument("--five-seconds", type=float, default=70)
    parser.add_argument("--six-seconds", type=float, default=24)
    parser.add_argument("--check-seconds", type=float, default=25)
    parser.add_argument("--chunk", type=int, default=7000)
    parser.add_argument("--starts", type=int, default=12)
    parser.add_argument("--solver", choices=("cadical195", "cadical300"), default="cadical300")
    parser.add_argument("--drat-trim", type=Path)
    args = parser.parse_args()
    assert args.minimum_old >= 3 and args.limit >= 0
    assert min(args.five_seconds, args.six_seconds, args.check_seconds, args.chunk, args.starts) > 0
    problem = DenseExtension(args.source, args.inputs, args.minimum_old, args.limit)
    work = args.work
    work.mkdir(parents=True, exist_ok=True)
    geometry = problem.geometry_bytes()
    print(json.dumps({**problem.metadata, "geometry_sha256": sha256(geometry).hexdigest()}), flush=True)
    verdict = {}
    if args.mode == "replay":
        verdict = replay(problem, work, args)
    else:
        (work/"geometry.json.gz").write_bytes(gzip.compress(geometry, mtime=0))
        if args.mode == "search":
            prior = None
            for k in dict.fromkeys(args.k or [6, 5]):
                state, word = solve(problem, work, k, args, problem.phases(args.starts, k, prior))
                verdict[k] = state
                if word:
                    (work/f"witness-{k}.txt").write_text(word+"\n")
                    if k == 6:
                        prior = list(map(int, word))
                print(json.dumps({"k": k, "status": state}), flush=True)
    result = {**problem.metadata, "verdict": verdict}
    (work/f"{args.mode}-result.json").write_text(json.dumps(result, sort_keys=True)+"\n")
    print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
