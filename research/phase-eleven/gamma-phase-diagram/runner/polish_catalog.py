"""Try full continuous phase boxes around rosters proposed by the catalogue."""
from fractions import Fraction
from math import lcm
from pathlib import Path
import argparse
import json
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/row-cones-and-runner-thresholds/runner"))
from phase_sat import Cover, gaps


def exact_radius(tracks, width):
    n = len(tracks)
    speed_lcm = lcm(*(v for v, _ in tracks))
    phase_lcm = lcm(width.denominator, *(p.denominator for _, p in tracks))
    slope_bound = 2 * sum(speed_lcm // v for v, _ in tracks)
    return Fraction(1, n+1) - Fraction(1, (n+1)*slope_bound*phase_lcm)


def polish(n, source, output, width, seconds):
    scouts = json.loads(source.read_text())
    for index, item in enumerate(scouts, 1):
        tracks = [(v, Fraction(p)) for v, p in item["runners"]]
        if len(tracks) != n:
            continue
        radius = exact_radius(tracks, width)
        solver = Cover([[track] for track in tracks], radius, width, 0, 0, 0)
        print(json.dumps({"event": "begin", "n": n, "index": index, "radius": str(radius),
                          "phase_width": str(width), "seed_gaps": item["gaps"],
                          "seed_open_mass": item["uncovered"]}), flush=True)
        status, rounds, verified = solver.solve(seconds, 800, 500)
        print(json.dumps({"event": "result", "n": n, "index": index, "status": status,
                          "rounds": rounds, "rules": len(solver.checks)}), flush=True)
        if verified:
            assert not gaps(verified, radius)
            output.write_text(json.dumps({
                "n": n, "radius": str(radius),
                "runners": [[v, str(p)] for v, p in verified]
            }, indent=2) + "\n")
            return


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--phase-width", type=Fraction, default=Fraction(1, 350))
    parser.add_argument("--seconds", type=int, default=28)
    args = parser.parse_args()
    polish(args.n, args.source, args.output, args.phase_width, args.seconds)
