"""Run bounded CaDiCaL search on the pinned 3,462-point five-color CNF."""

import argparse
import hashlib
from pathlib import Path
from random import Random
from time import monotonic

from pysat.formula import CNF
from pysat.solvers import Solver


CNF_DIGEST = "e1e99fda491837c27884a7cccc4886393c712179914181da0caffdce64b05dfd"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cnf", type=Path)
    parser.add_argument("--solver", choices=("cadical195", "cadical300", "glucose4"),
                        default="cadical195")
    parser.add_argument("--seconds", type=float, default=60)
    parser.add_argument("--chunk", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--phases", type=Path, help="Optional 3462-character string using 0–4 and ?")
    parser.add_argument("--proof", type=Path, help="Write a DRAT proof if the solver returns UNSAT")
    args = parser.parse_args()
    if args.seconds <= 0 or args.chunk <= 0:
        parser.error("The time and conflict limits must be positive.")
    if hashlib.sha256(args.cnf.read_bytes()).hexdigest() != CNF_DIGEST:
        parser.error("The input differs from the pinned 3462-point five-color CNF.")
    cnf = CNF(from_file=str(args.cnf))
    assert (cnf.nv, len(cnf.clauses)) == (17310, 149615)
    phase = args.phases.read_text().strip() if args.phases else "?" * 3462
    assert len(phase) == 3462 and set(phase) <= set("01234?")
    rng = Random(args.seed)
    initial = [int(c) if c != "?" else rng.randrange(5) for c in phase]
    print(f"c {args.solver}, seed {args.seed}, seconds {args.seconds}, chunk {args.chunk}", flush=True)

    with Solver(name=args.solver, bootstrap_with=cnf.clauses, with_proof=args.proof is not None) as s:
        s.set_phases([5*i+c+1 if c == label else -(5*i+c+1)
                      for i, label in enumerate(initial) for c in range(5)])
        start = monotonic()
        answer = None
        while answer is None and monotonic()-start < args.seconds:
            s.conf_budget(args.chunk)
            answer = s.solve_limited()
            elapsed = monotonic()-start
            print(f"c {elapsed:.3f}s {s.accum_stats()}", flush=True)
        if answer is True:
            model = s.get_model()
            literals = set(model)
            assert all(any(lit in literals for lit in clause) for clause in cnf.clauses)
            print("s SATISFIABLE")
            for i in range(0, len(model), 32):
                terminator = [0] if i+32 >= len(model) else []
                print("v", *model[i:i+32], *terminator)
        elif answer is False:
            if args.proof:
                proof = s.get_proof()
                assert proof and proof[-1].strip() == "0"
                with args.proof.open("w") as file:
                    file.writelines(row + "\n" for row in proof)
                print(f"c Proof written to {args.proof}")
            print("s UNSATISFIABLE")
        else:
            print("s UNKNOWN")


if __name__ == "__main__":
    main()
