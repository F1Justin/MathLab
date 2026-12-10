"""Test strict runner coverage in rational phase boxes at an exact critical radius."""

import argparse
from fractions import Fraction
import json
from math import lcm
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/row-cones-and-runner-thresholds/runner"))
from phase_sat import Cover, gaps


def smaller_radius(tracks, widths, target):
    speed_lcm = lcm(*(v for v,_ in tracks))
    phase_lcm = lcm(*(p.denominator for _,p in tracks), *(w.denominator for w in widths))
    maximum_slope = 2*sum(speed_lcm//v for v,_ in tracks)
    spacing = Fraction(1,target.denominator*phase_lcm*maximum_slope)
    return target-spacing


def unpack(candidate):
    tracks = [(v,Fraction(p)) for v,p in candidate["runners"]]
    widths = iter(map(Fraction,candidate["odd_phase_halfwidths"]))
    even_width = Fraction(candidate["even_halfwidth"])
    widths = [next(widths) if v%2 else even_width for v,_ in tracks]
    target = Fraction(candidate["target"])
    assert len(tracks)==len({v for v,_ in tracks})==candidate["n"]
    return tracks, widths, target


def nominal_loss(candidate):
    tracks,_,target = unpack(candidate)
    holes = gaps(tracks,target)
    return sum((hi-lo for lo,hi in holes),Fraction(0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--seconds", type=float, default=22)
    parser.add_argument("--cases", type=int, default=24)
    args = parser.parse_args()
    candidates = [candidate for path in args.inputs for candidate in json.loads(path.read_text())]
    for index,candidate in enumerate(sorted(candidates,key=nominal_loss)[:args.cases]):
        tracks,widths,target = unpack(candidate)
        radius = smaller_radius(tracks,widths,target)
        assert radius > 0
        search = Cover([[track] for track in tracks],radius,Fraction(0),0,0,0,widths)
        status,rounds,solution = search.solve(args.seconds,640,220)
        result = {"n":candidate["n"],"index":index,"removed_even":candidate["removed_even"],
                  "odd":[v for v,_ in tracks if v%2],"even_halfwidth":candidate["even_halfwidth"],
                  "status":status,"rounds":rounds,"radius":str(radius),
                  "rule_checks":len(search.checks)}
        if solution is not None:
            assert not gaps(solution,radius)
            result["runners"] = [[v,str(p)] for v,p in solution]
            args.output.write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps(result),flush=True)
        if solution is not None:
            break


if __name__ == "__main__":
    main()
