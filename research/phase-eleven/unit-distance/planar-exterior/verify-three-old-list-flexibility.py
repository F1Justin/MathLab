"""Find three spare colours at each three-contact center and both ends of each center edge."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


CENTERS_SHA = "2f1e45b985042fdc63139b68b582b0523e00143ac4f48d3b1d0b0d22afb74ba2"
HERE = Path(__file__).resolve().parent
exterior = run_path(str(HERE/"verify-exterior-triple-colouring.py"))


def pair_support(rows, a, b):
    return ((rows[a][0]&rows[b][0])|(rows[a][1]&rows[b][1])|(rows[a][2]&rows[b][2])
            |(rows[a][3]&rows[b][3])|(rows[a][4]&rows[b][4]))


def spare_support(rows, neighbours):
    a,b,c = neighbours
    return pair_support(rows,a,b) | pair_support(rows,a,c) | pair_support(rows,b,c)


def witnesses(geo, archive):
    assert sha256(archive.read_bytes()).hexdigest()==CENTERS_SHA
    outer = sorted(exterior["read_exterior"](archive).items())
    mixed, external = exterior["exterior_geometry"](geo,outer)
    local = sorted(geo.third-geo.fourth)
    assert (len(local),len(outer))==(6406,14)
    centres = [*((0,x) for x in local),*((1,i) for i in range(len(outer)))]
    supports = {x:spare_support(geo.rows,geo.contacts[x[1]] if not x[0] else outer[x[1]][1]) for x in centres}
    q_out = exterior["exact"]["q_out"]

    def point(site):
        kind,id = site
        return q_out(outer[id][0] if kind else geo.unpack(id))

    local_edges = [((0,a),(0,b)) for a,b in geo.edges(geo.third-geo.fourth)]
    edge_groups = (local_edges,
                   [((0,x),(1,i)) for i,row in enumerate(mixed) for x in sorted(row) if x not in geo.fourth],
                   [((1,i),(1,j)) for i,row in enumerate(external) for j in sorted(row) if i < j])
    assert tuple(map(len,edge_groups[1:]))==(0,2)
    single_gaps = [point(x) for x in centres if not supports[x]]
    pair_gaps = [[point(x),point(y)] for group in edge_groups for x,y in group if not supports[x]&supports[y]]
    return {"bank":len(geo.bank),"local_centres":len(local),"exterior_centres":len(outer),
            "edges":[len(row) for row in edge_groups],
            "min_single":min(v.bit_count() for v in supports.values()),
            "min_pair":min((supports[x]&supports[y]).bit_count() for row in edge_groups for x,y in row),
            "single_gaps":single_gaps,"pair_gaps":pair_gaps}


def old_pairs(geo, limit):
    rows = geo.rows
    edges = geo.seed.edge_set(geo.points,3,2)
    seen = 0
    gaps = 0
    samples = []
    for a,b in combinations(range(len(geo.points)),2):
        if (a,b) in edges:
            continue
        seen+=1
        if not pair_support(rows,a,b):
            gaps+=1
            if len(samples)<limit:
                step = geo.seed.difference(geo.points[a],geo.points[b])
                samples.append({"old_ids":[a,b],"scaled_step":step,
                                "scaled_squared_distance":geo.seed.squared_modulus(step)})
    return {"old_nonadjacent_pairs":seen,"equal_gap_count":gaps,"equal_gap_examples":samples}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("centers",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--all-old-pairs",action="store_true")
    parser.add_argument("--pair-limit",type=int,default=16)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.pair_limit>=0
    f = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = f["Geometry"](args.source,args.inputs,[])
    output = witnesses(geo,args.centers)
    if args.all_old_pairs:
        output.update(old_pairs(geo,args.pair_limit))
    args.output.write_text(json.dumps(output,sort_keys=True)+"\n")
    summary = {k:len(v) if k in {"single_gaps","pair_gaps","equal_gap_examples"} else v for k,v in output.items()}
    print(json.dumps(summary,sort_keys=True),flush=True)
    if args.expect_closed:
        assert not output["single_gaps"] and not output["pair_gaps"]


if __name__=="__main__":
    main()
