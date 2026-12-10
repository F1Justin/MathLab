"""Check whether a cover of the enlarged core has simultaneous real phases."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[2]
for phase in ("eleven", "thirteen", "fourteen"):
    sys.path.insert(0, str(research / f"phase-{phase}/runner"))

from phase_sat import Cover
from verify_cover import gaps, load_tracks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--free-speed", type=int, required=True, nargs="+")
    parser.add_argument("--width", type=Fraction, required=True)
    parser.add_argument("--margin", type=Fraction, default=Fraction(1, 10**12))
    parser.add_argument("--seconds", type=int, default=60)
    args = parser.parse_args()

    tracks = load_tracks(args.input)
    if set(args.free_speed) - {v for v, _ in tracks}:
        parser.error("every unrestricted speed must occur in the input")
    radius = Fraction(1, len(tracks) + 1) - args.margin
    if args.width < 0 or args.margin < 0 or radius <= 0:
        parser.error("invalid phase width or radius margin")
    menus = [[track] for track in tracks]
    widths = [Fraction(1, 2) if v in args.free_speed else args.width for v, _ in tracks]
    search = Cover(menus, radius, args.width, 0, 0, 0, widths)
    status, rounds, solution = search.solve(args.seconds, 1024, 500)
    print(json.dumps({
        "radius": str(radius), "width": str(args.width), "free_speeds": args.free_speed,
        "status": status, "rounds": rounds, "checks": len(search.checks),
    }), flush=True)
    if solution is not None:
        if gaps(solution, radius):
            raise ArithmeticError("exact merge rejected simultaneous phase solution")
        args.output.write_text(json.dumps({
            "n": len(solution), "radius": str(radius),
            "runners": [[v, str(phase)] for v, phase in solution],
        }, indent=2) + "\n")


if __name__ == "__main__":
    main()
