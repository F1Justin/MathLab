"""Replay pairs forming a unit edge disjoint from the fixed three attachments."""

import argparse
import gzip
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
previous = run_path(str(HERE/"verify-pinned-five-terminal-colourings.py"))
TERMINALS = previous["TERMINALS"]


def audit(geo,shortlist,extra,frontier):
    a,b = TERMINALS
    assert tuple(shortlist["terminal_ids"])==TERMINALS and shortlist["scale"]==343
    fixed = tuple(geo.ext.packed(tuple(x)) for x in shortlist["fixed"])
    assert len(fixed)==len(set(fixed))==3 and set(fixed)<=geo.fifth
    assert all(x-y not in geo.unit for x,y in combinations(fixed,2))
    assert geo.ext.packed(geo.points[a])-geo.ext.packed(geo.points[b]) in geo.two
    eligible = {x for x in geo.fourth if all(x!=y and x-y not in geo.unit for y in fixed)}

    def extendable(row):
        return row[a]==row[b] and all(previous["usable"](geo,row,x) for x in fixed)

    base, = (r for r in geo.bank if extendable(r))
    edges = geo.seed.edge_set(geo.points,3,2)
    words = set()
    for row in set([base,*extra]):
        geo.seed.check_colours(row,len(geo.points),edges)
        assert extendable(row)
        words.add(previous["normalized"](row))
    assert len(words)>=115
    masks = [[0]*5 for _ in geo.points]
    for i,word in enumerate(sorted(words)):
        for v,c in enumerate(word):
            masks[v][c] |= 1<<i
    full = (1<<len(words))-1
    palette = {p:geo.helper["three_points"].list_masks(geo.contacts[p],masks,full) for p in eligible}

    considered = checked = 0
    minimum = len(words)
    tightest = None
    gaps = []
    for x,y in geo.edges(geo.fourth):
        considered += 1
        if x not in eligible or y not in eligible:
            continue
        checked += 1
        count = frontier["edge_support"](palette[x],palette[y]).bit_count()
        if count<minimum:
            minimum = count
            tightest = [geo.unpack(x),geo.unpack(y)]
        if count==0:
            gaps.append([geo.unpack(x),geo.unpack(y)])
    assert considered==18432
    return {"models":len(words),"source_edges":considered,"eligible_sites":len(eligible),
            "eligible_edges":checked,"minimum_support":minimum,
            "first_tight_edge_scale_343":tightest,"uncovered_edges":gaps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--shortlist",type=Path,required=True)
    parser.add_argument("--models",type=Path,action="append",required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--expect-closed",action="store_true")
    args=parser.parse_args()
    rows = []
    for p in args.models:
        with gzip.open(p,"rt") as file:
            rows.extend(json.load(file))
    f = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = f["Geometry"](args.source,args.inputs,[])
    result = audit(geo,json.loads(args.shortlist.read_text()),rows,f)
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({**result,"uncovered_edges":len(result["uncovered_edges"])},sort_keys=True),flush=True)
    if args.expect_closed:
        assert not result["uncovered_edges"]


if __name__=="__main__":
    main()
