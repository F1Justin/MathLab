"""Search the three-layer unit-distance graph via its two outer list instances."""

import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import sys

from pysat.solvers import Solver

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("line_strip", HERE / "verify-line-strip.py")
strip = importlib.util.module_from_spec(spec)
spec.loader.exec_module(strip)


def within_layer(solver, order, edges, variable):
    for i in range(order):
        solver.add_clause([variable(i, c) for c in range(5)])
        for c, d in itertools.combinations(range(5), 2):
            solver.add_clause([-variable(i, c), -variable(i, d)])
    for i, j in edges:
        for c in range(5):
            solver.add_clause([-variable(i, c), -variable(j, c)])


def lists(order, cross):
    """Middle-layer neighbors of each vertex in the lower and upper layers."""
    neighbours = [[[] for _ in range(order)] for _ in range(2)]
    for i, j in cross:
        neighbours[0][i].append(j)
        neighbours[1][j].append(i)
    return neighbours


def bans_and_hall(solver, ban, middle, neighbours, edges):
    for side, row in enumerate(neighbours):
        for j, linked in enumerate(row):
            for c in range(5):
                solver.add_clause([-ban(side, j, c)] + [middle(i, c) for i in linked])
                for i in linked:
                    solver.add_clause([-middle(i, c), ban(side, j, c)])
            solver.add_clause([-ban(side, j, c) for c in range(5)])
        for i, j in edges:
            for c in range(5):
                solver.add_clause([-ban(side, vertex, d)
                                   for vertex in (i, j) for d in range(5) if d != c])


def initial_middle(witness, neighbours):
    states = [tuple(map(int, witness[t::2])) for t in range(2)]
    def empty_lists(state):
        return sum(len({state[i] for i in linked}) == 5
                   for row in neighbours for linked in row)
    return min(states, key=empty_lists)


def search(order, voltages, witness, rounds, conflicts, core_log):
    edges = sorted((i, j) for i, j, k in voltages if k == 0)
    cross = sorted((i, j) if k == 1 else (j, i) for i, j, k in voltages if k)
    neighbours = lists(order, cross)

    def middle(i, c):
        return 5*i+c+1

    def ban(side, j, c):
        return 5*((side+1)*order+j)+c+1

    def assignment(model):
        selected = {lit for lit in model if lit > 0}
        return [next(c for c in range(5) if middle(i, c) in selected) for i in range(order)]

    with Solver(name="cadical300") as master, Solver(name="cadical195") as outer:
        within_layer(master, order, edges, middle)
        within_layer(outer, order, edges, middle)
        bans_and_hall(master, ban, middle, neighbours, edges)
        warm = initial_middle(witness, neighbours)
        master.set_phases([middle(i, c) for i, c in enumerate(warm)])
        for trial in range(1, rounds+1):
            master.conf_budget(conflicts)
            decision = master.solve_limited()
            if decision is None:
                print(f"c Middle solver exhausted its conflict chunk at iteration {trial}.", flush=True)
                break
            if not decision:
                print("c Middle solver reported UNSAT under the learned core clauses.")
                print("c Independent proofs for the core clauses and the middle formula are needed.")
                break
            model = set(master.get_model())
            states = []
            interrupted = False
            for side in range(2):
                assumptions = [-middle(j, c) for j in range(order) for c in range(5)
                               if ban(side, j, c) in model]
                outer.conf_budget(conflicts)
                result = outer.solve_limited(assumptions=assumptions)
                if result is None:
                    print(f"c Outer solver exhausted its conflict chunk on side {side}.", flush=True)
                    interrupted = True
                    break
                if not result:
                    core = outer.get_core()
                    assert core and all(x in assumptions for x in core)
                    pairs = [divmod(-x-1, 5) for x in core]
                    master.add_clause([-ban(side, j, c) for j, c in pairs])
                    print(f"c Iteration {trial}: side {side}, {len(core)} banned-color literals.",
                          flush=True)
                    if core_log:
                        with core_log.open("a") as file:
                            print(json.dumps({"side": side, "core": pairs}), file=file)
                    break
                states.append(assignment(outer.get_model()))
            if interrupted:
                break
            if len(states) == 2:
                layers = (states[0], assignment(model), states[1])
                colours = "".join(str(layers[t][j]) for j in range(order) for t in range(3))
                strip.seed.check_colours(colours, 3*order, strip.slab_edges(voltages, 3))
                print("s SATISFIABLE")
                variables = [5*i+int(c)+1 for i, c in enumerate(colours)]
                for i in range(0, len(variables), 32):
                    end = [0] if i+32 >= len(variables) else []
                    print("v", *variables[i:i+32], *end)
                return
    print("s UNKNOWN")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--rounds", type=int, default=25)
    parser.add_argument("--conflicts", type=int, default=3000)
    parser.add_argument("--core-log", type=Path)
    args = parser.parse_args()
    reps, voltages = strip.voltage_graph(strip.seed.read_seeds(args.inputs))
    witness = json.loads((HERE / "strip-colourings.json").read_text())["2"]["model"]
    search(len(reps), voltages, witness, args.rounds, args.conflicts, args.core_log)


if __name__ == "__main__":
    main()
