"""Check a four-point attachment with a two-old-contact hub plus an isolated point."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from runpy import run_path


def model_sets(frontier,hub,leaves,edges,full):
    # Every leaf must avoid the hub colour.
    avoiding = [frontier["other_colors"](leaf) for leaf in leaves]
    if not edges:
        return frontier["union"](a & b & c & d for a,b,c,d in zip(hub.allowed,*avoiding))
    if len(edges)==1:
        a,b = edges[0]
        lone = 3-a-b
        pair = frontier["edge_avoiding"](leaves[a],leaves[b])
        return frontier["union"](h&p&i for h,p,i in zip(hub.allowed,pair,avoiding[lone]))

    assert len(edges)==2
    middle, = set(edges[0]) & set(edges[1])
    left,right = (leaves[i] for i in range(3) if i!=middle)
    middle = leaves[middle]
    support = 0
    for c,h in enumerate(hub.allowed):
        for d,v in enumerate(middle.allowed):
            if c!=d:
                mask = frontier["PAIRS"][min(c,d),max(c,d)]
                support |= h & v & full & ~(left.confined[mask]|right.confined[mask])
    return support


def audit(geo,frontier,gap_limit):
    contacts = {x:r for x,r in geo.contacts.items() if len(r)>=2}
    degree = {x:len(r) for x,r in contacts.items()}
    hubs = sorted(x for x,d in degree.items() if d==2)
    isolates = sorted(geo.fifth)
    covers = frontier["Covers"]([geo.full^geo.palette(x).nonempty for x in isolates],len(geo.bank))
    counts = Counter()
    failures = []
    for h in hubs:
        near = sorted(x for d in geo.unit if (x:=h+d) in contacts)
        for a,b,c in combinations(near,3):
            leaves = (a,b,c)
            if any(x<h and degree[x]==2 for x in leaves):
                continue
            ab,ac,bc = a-b in geo.unit,a-c in geo.unit,b-c in geo.unit
            if degree[a]+ab+ac<4 or degree[b]+ab+bc<4 or degree[c]+ac+bc<4:
                continue
            shape = [(x,y) for yes,x,y in ((ab,0,1),(ac,0,2),(bc,1,2)) if yes]
            counts[f"leaf_edges_{len(shape)}"]+=1
            support = model_sets(frontier,geo.palette(h),[geo.palette(x) for x in leaves],shape,geo.full)
            assert support
            group = (h,*leaves)
            for i in frontier["indices"](covers.covers(support)):
                z = isolates[i]
                if z not in group and all(z-y not in geo.unit for y in group):
                    failures.append({"scale":343,"points":[geo.unpack(x) for x in (*group,z)],
                                     "old_contacts":[contacts[x] for x in (*group,z)],
                                     "new_edges":[(0,1),(0,2),(0,3),*((a+1,b+1) for a,b in shape)]})
                    if gap_limit and len(failures)>=gap_limit:
                        return {"complete":False,"counts":dict(counts),"failures":failures}
    assert counts=={"leaf_edges_0":73289,"leaf_edges_1":37932,"leaf_edges_2":85}
    return {"complete":True,"counts":dict(counts),"failures":failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--gap-limit",type=int,default=32)
    parser.add_argument("--expect-closed",action="store_true")
    args = parser.parse_args()
    assert args.gap_limit>=0
    frontier = run_path(str(args.source/"new-terminal-frontier.py"))
    geo = frontier["Geometry"](args.source,args.inputs,[])
    result = {"bank":len(geo.bank),**audit(geo,frontier,args.gap_limit)}
    args.output.write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({**result,"failures":len(result["failures"])},sort_keys=True),flush=True)
    if args.expect_closed:
        assert result["complete"] and not result["failures"]


if __name__=="__main__":
    main()
