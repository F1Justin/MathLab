"""Replay all independent pairs extending the fixed three-point terminal case."""

import argparse
import gzip
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


TERMINALS = (980,1006)


def normalized(word):
    classes = {}
    return tuple(classes.setdefault(c,len(classes)) for c in word)


def usable(geo,word,x):
    return len({word[i] for i in geo.contacts[x]})<5


def audit(geo,shortlist,other_rows):
    a,b = TERMINALS
    assert tuple(shortlist["terminal_ids"])==TERMINALS and shortlist["scale"]==343
    fixed = tuple(geo.ext.packed(tuple(row)) for row in shortlist["fixed"])
    assert len(fixed)==len(set(fixed))==3 and set(fixed)<=geo.fifth
    assert all(x-y not in geo.unit for x,y in combinations(fixed,2))
    assert geo.ext.packed(geo.points[a])-geo.ext.packed(geo.points[b]) in geo.two
    bank_fixed = [row for row in geo.bank if row[a]==row[b] and all(usable(geo,row,x) for x in fixed)]
    assert len(bank_fixed)==1
    old_edges = geo.seed.edge_set(geo.points,3,2)
    words = set()
    for row in set(bank_fixed+other_rows):
        geo.seed.check_colours(row,len(geo.points),old_edges)
        assert row[a]==row[b] and all(usable(geo,row,x) for x in fixed)
        words.add(normalized(row))
    words = sorted(words)
    assert len(words)>=115
    sites = sorted(x for x in geo.fifth if all(x!=y and x-y not in geo.unit for y in fixed))
    assert len(sites)==2717
    full = (1<<len(words))-1
    supports = [sum(1<<i for i,row in enumerate(words) if usable(geo,row,x)) for x in sites]
    minimum_single = min(row.bit_count() for row in supports)
    assert minimum_single>0 and all(row&~full==0 for row in supports)

    gaps = 0
    pairs = 0
    minimum_pair = len(words)
    tightest = None
    for i,x in enumerate(sites):
        support = supports[i]
        for j in range(i+1,len(sites)):
            y = sites[j]
            if y-x in geo.unit:
                continue
            pairs+=1
            n = (support & supports[j]).bit_count()
            if not n:
                gaps+=1
            if n<minimum_pair:
                minimum_pair = n
                tightest = [geo.unpack(x),geo.unpack(y)]
    return {"models":len(words),"eligible_sites":len(sites),"independent_pairs":pairs,
            "minimum_single_support":minimum_single,"minimum_pair_support":minimum_pair,
            "first_tight_pair_scale_343":tightest,"uncovered_pairs":gaps}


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
    for path in args.models:
        with gzip.open(path,"rt") as file:
            rows.extend(json.load(file))
    f=run_path(str(args.source/"new-terminal-frontier.py"))
    geo=f["Geometry"](args.source,args.inputs,[])
    result=audit(geo,json.loads(args.shortlist.read_text()),rows)
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True),flush=True)
    if args.expect_closed:
        assert result["uncovered_pairs"]==0


if __name__=="__main__":
    main()
