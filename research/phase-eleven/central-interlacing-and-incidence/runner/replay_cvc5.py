"""Replay the same rational phase-box constraints in cvc5."""

from fractions import Fraction
from pathlib import Path
import argparse
import json
import sys

import cvc5

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "phase-eleven/row-cones-and-runner-thresholds/runner"))
from phase_sat import Cover


def as_text(value):
    return value.decode() if isinstance(value, bytes) else value


def replay(path, timeout):
    record = json.loads(path.read_text())
    assert record["schema"] == 1 and record["status"] == "UNSAT"
    menus = [[(v, Fraction(p)) for v, p in menu] for menu in record["menus"]]
    search = Cover(menus, Fraction(record["radius"]), Fraction(record["width"]),
                   record["maximum_changes"], record["minimum_changes"], record["grid"],
                   list(map(Fraction, record["option_widths"])))
    assert search.period == record["time_scale"]
    search.replay_checks(record["checks"])
    assert len(search.checks) == len(record["checks"])
    solver = cvc5.Solver()
    solver.setOption("tlimit-per", str(timeout))
    reader = cvc5.InputParser(solver)
    reader.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,
                          "(set-logic QF_IDL)\n" + search.solver.to_smt2(), path.name)
    manager = reader.getSymbolManager()
    responses = []
    while not reader.done():
        command = reader.nextCommand()
        if not command.isNull():
            response = as_text(command.invoke(solver, manager)).strip()
            if response:
                responses.append(response)
    print(json.dumps({"receipt": path.name, "cvc5_version": as_text(solver.getVersion()),
                      "rules": len(search.checks), "responses": responses}), flush=True)
    return responses == ["unsat"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipts", type=Path, nargs="+")
    parser.add_argument("--timeout-ms", type=int, default=18000)
    args = parser.parse_args()
    results = [replay(p, args.timeout_ms) for p in args.receipts]
    raise SystemExit(0 if all(results) else 1)
