"""Check Ma-based phase boxes without prescribing a chain of covering arcs."""

from fractions import Fraction
from math import lcm
from pathlib import Path
import argparse
import json
import sys

from mix_seed_phases import load_seeds, tracks_at
from verify_cover import gaps

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "phase-eleven/row-cones-and-runner-thresholds/runner"))
from phase_sat import Cover


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=Path)
    parser.add_argument("n", type=int)
    parser.add_argument("output", type=Path)
    parser.add_argument("extra_speeds", nargs="+", type=int)
    parser.add_argument("--seconds", type=int, default=40)
    parser.add_argument("--width", type=Fraction, default=Fraction(1, 350))
    parser.add_argument("--threshold-exact", action="store_true")
    parser.add_argument("--receipts", type=Path)
    args = parser.parse_args()
    n = args.n
    seeds = load_seeds(args.seeds)
    width = args.width
    if args.receipts:
        args.receipts.mkdir(exist_ok=True, parents=True)
    core = sorted((set(range(2, 2 * n + 1, 2)) - {8, 32, 96}) | {3, 9})
    core_tracks = tracks_at(core, seeds, Fraction(int(n >= 67)), n)
    assert len(core) == n - 1
    for extra in args.extra_speeds:
        assert extra > 0 and extra not in core
        tracks = core_tracks + [(extra, Fraction(0))]
        widths = [width] * len(core) + [Fraction(1, 2)]
        radius = Fraction(10000, 10000 * (n + 1) + 1)
        if args.threshold_exact:
            phase_lcm = lcm(*(p.denominator for _, p in tracks), *(w.denominator for w in widths))
            speed_lcm = lcm(*(v for v, _ in tracks))
            max_slope = 2 * sum(speed_lcm // v for v, _ in tracks)
            radius = Fraction(1, n + 1) - Fraction(1, (n + 1) * phase_lcm * max_slope)
        print(json.dumps({"event": "begin", "n": n, "extra_speed": extra,
                          "ordinary_width": str(width), "radius": str(radius),
                          "threshold_exact": args.threshold_exact}), flush=True)
        cover = Cover([[track] for track in tracks], radius, Fraction(0), 0, 0, 0, widths)
        result, rounds, solution = cover.solve(args.seconds, 768, 400)
        print(json.dumps({"n": n, "extra_speed": extra, "result": result,
                          "rounds": rounds, "rules": len(cover.checks)}), flush=True)
        if result == "UNSAT" and args.receipts:
            receipt = {"schema": 1, "status": result, "n": n, "extra_speed": extra,
                       "radius": str(radius), "grid": 0, "width": "0",
                       "minimum_changes": 0, "maximum_changes": 0,
                       "option_widths": list(map(str, widths)), "time_scale": cover.period,
                       "menus": [[[v, str(p)]] for v, p in tracks], "checks": cover.checks}
            (args.receipts / f"{n}-{extra}.json").write_text(
                json.dumps(receipt, separators=(",", ":")) + "\n")
        if solution:
            assert not gaps(solution, radius)
            args.output.write_text(json.dumps({
                "n": n, "radius": str(radius),
                "runners": [[v, str(p)] for v, p in solution]
            }, indent=2) + "\n")
            break


if __name__ == "__main__":
    main()
