"""Search the two-odd completion family with the additional even multiple retained."""

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-eleven/angular-localization/runner"))
from folded_odd_pair import completion, exact_cover, residual, supercore, support_index


def search(n, phase, width, speed_cap, candidate_limit, outfile):
    radius = Fraction(1,n+1)
    extra = (2*(n+1), phase)
    deletable = supercore(n,"truncated",radius)
    assert extra[0] not in dict(deletable)
    parent = deletable + [extra]
    depth = len(parent)-(n-2)
    unit,index = support_index([(v//2,p) for v,p in parent],radius+width,
                               depth,radius.denominator)
    counts = Counter()
    covers = []
    print(json.dumps({"event":"start","n":n,"retained_speed":extra[0],
                      "multiple_phase":str(phase),"even_halfwidth":str(width),
                      "deletion_patterns":comb(len(deletable),depth),
                      "odd_speed_work_cap":speed_cap}),flush=True)

    def visit(removed, start, remaining):
        counts["visited"] += 1
        required = residual(index,removed)
        pairs,complete = completion(required,radius,unit,speed_cap,all_pairs=bool(width and remaining==0))
        if not pairs and complete:
            counts["pruned"] += 1
            counts["resolved_rosters"] += comb(len(deletable)-start,remaining)
            return False
        if remaining:
            for i in range(start,len(deletable)-remaining+1):
                if visit(removed | (1 << i),i+1,remaining-1):
                    return True
            return False
        counts["terminal"] += 1
        if not complete:
            counts["unresolved"] += 1
        if not pairs:
            return False
        core = [(v,p) for i,(v,p) in enumerate(parent) if not removed & (1 << i)]
        counts["relaxed_rosters"] += 1
        for pair in pairs:
            both = core + [(v,p) for v,p,_ in pair]
            actual = exact_cover(both,radius) if not width else None
            covers.append({"n":n,"target":str(radius),"radius":str(actual) if actual else None,
                           "even_halfwidth":str(width),"extra_speed":extra[0],
                           "removed_even":[v for i,(v,_) in enumerate(deletable) if removed & (1 << i)],
                           "runners":[[v,str(p%1)] for v,p in both],
                           "odd_phase_halfwidths":[str(w) for _,_,w in pair]})
            if actual or len(covers)==candidate_limit:
                return True
        return False

    visit(0,0,depth)
    if covers:
        outfile.write_text(json.dumps(covers,indent=2)+"\n")
    else:
        assert counts["resolved_rosters"]+counts["unresolved"]==comb(len(deletable),depth)
    status = "strict-cover" if covers and not width else "relaxed-candidates" if covers else (
        "undecided" if counts["unresolved"] else "excluded")
    print(json.dumps({"event":status,"n":n,"multiple_phase":str(phase),
                      "even_halfwidth":str(width),"candidate_boxes":len(covers),**counts}),flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, choices=(58,59,60,61,62))
    parser.add_argument("output", type=Path)
    parser.add_argument("--multiple-phase", type=Fraction, default=Fraction(0))
    parser.add_argument("--even-halfwidth", type=Fraction, default=Fraction(0))
    parser.add_argument("--speed-cap", type=int, default=4000)
    parser.add_argument("--candidate-limit", type=int, default=8)
    args = parser.parse_args()
    assert 0 <= args.even_halfwidth < Fraction(1,2)-Fraction(1,args.n+1)
    assert args.speed_cap > 0 and args.candidate_limit > 0
    search(args.n,args.multiple_phase,args.even_halfwidth,args.speed_cap,args.candidate_limit,args.output)


if __name__ == "__main__":
    main()
