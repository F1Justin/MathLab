"""Search and independently replay the two-sided three-layer list reduction."""

import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
from shutil import copyfileobj
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "strip_lists", HERE / "verify-strip-list-propagation.py"
)
closed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(closed)

COLORS = range(5)
FULL = (1 << len(COLORS)) - 1
BASE_DIGEST = "ce8f364e6874237fc1b9f21960120954ed79358e813a4cc37ecc4cbde128a58d"


def literal(vertex, color):
    return len(COLORS) * vertex + color + 1


class StripProblem:
    def __init__(self, inputs):
        self.points, self.voltages = closed.strip.voltage_graph(closed.strip.seed.read_seeds(inputs))
        self.order = len(self.points)
        within = sorted((i, j) for i, j, k in self.voltages if not k)
        cross = sorted((i, j) if k == 1 else (j, i) for i, j, k in self.voltages if k)
        self.within = closed.adjacency(self.order, within)
        self.triples = list(closed.triangles(self.within, set(range(self.order))))
        self.cross = [[set() for _ in self.points] for _ in (0, 1)]
        for i, j in cross:
            self.cross[0][i].add(j)
            self.cross[1][j].add(i)
        self.middle = list(closed.closed_list_formula(self.order, within, cross, self.triples))
        # The canonical formula first lists the ordinary five-color clauses for one layer.
        self.outer = self.middle[:11*self.order + 5*len(within)]
        self.strip_edges = closed.strip.slab_edges(self.voltages, 3)

    def normalized(self, colors):
        old = [colors[i] for i in self.triples[0]]
        if len(set(old)) != 3:
            raise ValueError("The middle symmetry triangle repeats a color")
        old.extend(sorted(set(COLORS) - set(old)))
        relabel = {color: i for i, color in enumerate(old)}
        return [relabel[color] for color in colors]

    def banned(self, side, colors):
        allowed = {
            i: FULL ^ sum(1 << color for color in {colors[j] for j in neighbours})
            for i, neighbours in enumerate(self.cross[side])
        }
        domains = closed.closure(allowed, self.within)
        if domains is None or any((domains[i] | domains[j] | domains[k]).bit_count() < 3
                                  for i, j, k in self.triples):
            raise ValueError("The middle candidate violates the closed-list formula")
        return [(i, c) for i in range(self.order) for c in COLORS if not (domains[i] >> c) & 1]

    def checked_coloring(self, colors):
        closed.strip.seed.check_colours(colors, self.order * 3, self.strip_edges)

    def cut_clause(self, side, banned):
        return [-literal((side+1)*self.order+i, c) for i, c in banned]


def dimacs(path, variables, clauses):
    with path.open("w") as file:
        print(f"p cnf {variables} {len(clauses)}", file=file)
        for clause in clauses:
            print(*clause, 0, file=file)


def atomically_write(path, text):
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(text)
    temp.replace(path)


def check_drat(checker, cnf, proof, seconds):
    if seconds <= 0:
        raise TimeoutError("The proof-checking budget is exhausted")
    result = subprocess.run([str(checker), str(cnf), str(proof), "-i"], text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=seconds)
    if result.returncode != 0 or "s VERIFIED" not in result.stdout.splitlines():
        raise ValueError(f"DRAT verification failed for {proof.name}\n{result.stdout}")


def core_formula(problem, banned):
    return problem.outer + [[-literal(i, c)] for i, c in banned]


def checked_cores(problem, work, checker, seconds):
    ledger = work / "list-cores.json"
    records = json.loads(ledger.read_text()) if ledger.exists() else []
    with TemporaryDirectory(prefix="mathlab-strip-check-") as temp:
        outer_cnf = Path(temp) / "outer.cnf"
        seen = set()
        for number, record in enumerate(records, 1):
            side = record["side"]
            banned = [tuple(pair) for pair in record["banned"]]
            if (side not in (0, 1) or not banned or banned != sorted(set(banned)) or
                any(not (0 <= i < problem.order and c in COLORS) for i, c in banned)):
                raise ValueError(f"Invalid core coordinates in record {number}")
            key = side, tuple(banned)
            if key in seen:
                raise ValueError(f"Repeated outer core in record {number}")
            seen.add(key)
            dimacs(outer_cnf, 5*problem.order, core_formula(problem, banned))
            check_drat(checker, outer_cnf, work / f"outer-{number:05d}.drat", seconds)
    return records


def middle_cnf(problem, records):
    return problem.middle + [problem.cut_clause(r["side"], r["banned"]) for r in records]


def assignment(model, order):
    selected = set(model)
    return [next(c for c in COLORS if literal(i, c) in selected) for i in range(order)]


def phase(solver, colors):
    solver.set_phases([literal(i, c) if c == color else -literal(i, c)
                       for i, color in enumerate(colors) for c in COLORS])


def read_middle(problem, work):
    phases = work / "middle-colours.txt"
    if phases.exists():
        colors = [int(c) for c in phases.read_text().strip()]
        if len(colors) != problem.order or any(c not in COLORS for c in colors):
            raise ValueError("Invalid middle phase checkpoint")
        return problem.normalized(colors)
    witness = json.loads((HERE / "strip-colourings.json").read_text())["2"]["model"]
    initial = [list(map(int, witness[t::2])) for t in range(2)]
    best = min(initial, key=lambda row: sum(len({row[j] for j in neighbours}) == 5
                                           for side in problem.cross for neighbours in side))
    return problem.normalized(best)


def solve(solver, deadline, chunk, assumptions=(), *, report=None):
    while monotonic() < deadline:
        solver.conf_budget(chunk)
        decision = solver.solve_limited(assumptions=assumptions)
        if report:
            print(f"c {report}: {solver.accum_stats()}", flush=True)
        if decision is not None:
            return decision
    return None


def prove_static(Solver, solver_name, clauses, deadline, chunk, proof_path, colors=None, report=None):
    if monotonic() >= deadline:
        return None, None
    with Solver(name=solver_name, bootstrap_with=clauses, with_proof=True) as solver:
        if colors is not None:
            phase(solver, colors)
        decision = solve(solver, deadline, chunk, report=report)
        if decision is True:
            return decision, solver.get_model()
        if decision is False:
            # PySAT 1.9.dev27 stores the CaDiCaL proof in an open binary file.
            # Stream its bytes rather than decode the entire proof into memory.
            import pysolvers
            backend = solver.solver
            pysolvers.flushpr(backend.prfp)
            backend.prfile.seek(0)
            with proof_path.open("wb") as output:
                copyfileobj(backend.prfile, output)
        return decision, None


def prove_middle(Solver, problem, records, args, deadline):
    cnf = args.work / "middle.cnf"
    clauses = middle_cnf(problem, records)
    dimacs(cnf, 25*problem.order, clauses)
    digest = hashlib.sha256(cnf.read_bytes()).hexdigest()
    if not records and digest != BASE_DIGEST:
        raise ValueError("The base middle formula differs from the frozen DIMACS")
    print(f"c Static middle CNF SHA-256 {digest}; {len(clauses)} clauses.", flush=True)
    pending = args.work / "middle.pending.drat"
    answer, model = prove_static(Solver, args.solver, clauses, deadline, args.chunk, pending,
                                 read_middle(problem, args.work), report="middle proof")
    if answer is True:
        state = assignment(model, problem.order)
        atomically_write(args.work / "middle-colours.txt", "".join(map(str, state)) + "\n")
        print("c The middle relaxation has a model. The strip still needs both outer extensions.")
    if answer is False:
        check_drat(args.drat_trim, cnf, pending, args.check_seconds)
        pending.replace(args.work / "middle.drat")
    return "UNSATISFIABLE" if answer is False else "UNKNOWN"


def certify_cut(Solver, problem, records, side, banned, args, deadline):
    clauses = core_formula(problem, banned)
    number = len(records) + 1
    pending = args.work / f"outer-{number:05d}.pending.drat"
    answer, _ = prove_static(Solver, args.solver, clauses, deadline, args.chunk, pending)
    if answer is None:
        return False
    if answer is True:
        raise ValueError("The outer solver's core is colorable when replayed with unit clauses")
    with TemporaryDirectory(prefix="mathlab-strip-check-") as temp:
        cnf = Path(temp) / "outer.cnf"
        dimacs(cnf, 5*problem.order, clauses)
        check_drat(args.drat_trim, cnf, pending, args.check_seconds)
    pending.replace(args.work / f"outer-{number:05d}.drat")
    records.append({"side": side, "banned": banned})
    atomically_write(args.work / "list-cores.json", json.dumps(records, indent=2) + "\n")
    return True


def search(Solver, problem, records, args, deadline):
    with Solver(name=args.solver, bootstrap_with=middle_cnf(problem, records)) as master, \
         Solver(name=args.solver, bootstrap_with=problem.outer) as outer:
        phase(master, read_middle(problem, args.work))
        for round_number in range(1, args.rounds+1):
            decision = solve(master, deadline, args.chunk, report=f"middle {round_number}")
            if decision is None:
                return "UNKNOWN"
            if decision is False:
                break
            model = set(master.get_model())
            colors = assignment(model, problem.order)
            atomically_write(args.work / "middle-colours.txt", "".join(map(str, colors)) + "\n")
            layers = []
            for side in (0, 1):
                banned = problem.banned(side, colors)
                assumptions = [-literal(i, c) for i, c in banned]
                result = solve(outer, deadline, args.chunk, assumptions,
                               report=f"outer {side}, round {round_number}")
                if result is None:
                    return "UNKNOWN"
                if result is True:
                    layers.append(assignment(outer.get_model(), problem.order))
                    continue
                core = outer.get_core()
                if not core or not set(core) <= set(assumptions):
                    raise ValueError("The reported outer core is not a nonempty subset of assumptions")
                cut = sorted(divmod(-lit-1, 5) for lit in set(core))
                clause = problem.cut_clause(side, cut)
                if any(lit in model for lit in clause):
                    raise ValueError("The outer core does not exclude the current middle model")
                if not certify_cut(Solver, problem, records, side, cut, args, deadline):
                    return "UNKNOWN"
                master.add_clause(clause)
                print(f"c Certified outer core {len(records)}: side {side}, {len(cut)} bans.", flush=True)
                break
            if len(layers) == 2:
                by_vertex = zip(layers[0], colors, layers[1], strict=True)
                joined = "".join(map(str, itertools.chain.from_iterable(by_vertex)))
                problem.checked_coloring(joined)
                atomically_write(args.work / "five-colours.txt", joined + "\n")
                return "SATISFIABLE"
        else:
            return "UNKNOWN"
    return prove_middle(Solver, problem, records, args, deadline)


def replay(problem, args, records):
    colors = args.work / "five-colours.txt"
    proof = args.work / "middle.drat"
    if colors.exists() and proof.exists():
        raise ValueError("The same output directory contains contradictory verdicts")
    if colors.exists():
        problem.checked_coloring(colors.read_text().strip())
        return "SATISFIABLE"
    if proof.exists():
        with TemporaryDirectory(prefix="mathlab-strip-check-") as temp:
            cnf = Path(temp) / "middle.cnf"
            dimacs(cnf, 25*problem.order, middle_cnf(problem, records))
            check_drat(args.drat_trim, cnf, proof, args.check_seconds)
        return "UNSATISFIABLE"
    return "UNKNOWN"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("search", "prove", "verify"))
    parser.add_argument("inputs", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--drat-trim", type=Path, required=True)
    parser.add_argument("--solver", choices=("cadical195", "cadical300"), default="cadical195")
    parser.add_argument("--seconds", type=float, default=120)
    parser.add_argument("--check-seconds", type=float, default=60)
    parser.add_argument("--chunk", type=int, default=20000)
    parser.add_argument("--rounds", type=int, default=50)
    args = parser.parse_args()
    if min(args.seconds, args.check_seconds, args.chunk, args.rounds) <= 0:
        parser.error("Time, conflict and round limits must be positive.")
    args.drat_trim = args.drat_trim.resolve(strict=True)
    args.work.mkdir(parents=True, exist_ok=True)
    problem = StripProblem(args.inputs)
    records = checked_cores(problem, args.work, args.drat_trim, args.check_seconds)
    cached = replay(problem, args, records)
    if args.mode == "verify" or cached != "UNKNOWN":
        print(f"c Replayed {len(records)} outer cores.")
        print(f"s {cached}")
        return

    from pysat.solvers import Solver

    start = monotonic()
    deadline = start + args.seconds
    run = search if args.mode == "search" else prove_middle
    result = run(Solver, problem, records, args, deadline)
    print(f"c {args.solver}, {monotonic()-start:.3f}s, {len(records)} verified outer cores.")
    print(f"s {result}")


if __name__ == "__main__":
    main()
