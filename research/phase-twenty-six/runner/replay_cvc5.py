"""Run the exact necessary clauses of a free-roster exclusion through cvc5."""

import argparse

import cvc5


def replay(path, timeout):
    solver = cvc5.Solver()
    solver.setOption("tlimit-per", str(timeout*1000))
    parser = cvc5.InputParser(solver)
    parser.setFileInput(cvc5.InputLanguage.SMT_LIB_2_6, path)
    manager = parser.getSymbolManager()
    answers = []
    while True:
        command = parser.nextCommand()
        if command.isNull():
            break
        result = command.invoke(solver, manager)
        if command.getCommandName() == "check-sat":
            answers.append(result.strip())
    print("cvc5", answers, flush=True)
    assert answers == ["unsat"]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("instance")
    cli.add_argument("--seconds", type=int, default=180)
    args = cli.parse_args()
    replay(args.instance, args.seconds)
