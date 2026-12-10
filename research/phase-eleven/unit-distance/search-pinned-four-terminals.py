"""Test independent fourth attachments to the last three-point length-two tail."""

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
old_api = run_path(str(HERE/"grow-independent-cegis.py"))
f = run_path(str(HERE/"new-terminal-frontier.py"))
OLD = old_api["OLD"]
COLORS = old_api["COLORS"]
TERMINALS = (980,1006)


def candidates(geo):
    sites = sorted(geo.fifth)
    rank = {x:i for i,x in enumerate(sites)}
    incompatible = [1<<i for i in range(len(sites))]
    for x,y in geo.edges(geo.fifth):
        i,j = rank[x],rank[y]
        incompatible[i] |= 1<<j
        incompatible[j] |= 1<<i
    blocked = [geo.full ^ geo.palette(x).nonempty for x in sites]
    u,v = TERMINALS
    required = f["union"](a&b for a,b in zip(geo.rows[u],geo.rows[v]))
    last = 1<<(len(geo.bank)-1)
    assert len(geo.bank)==984 and required & last
    previous = required ^ last
    covers = f["Covers"]([r & (last-1) for r in blocked],len(geo.bank)-1)
    r = next(j for j in covers.order if previous & (1<<j))
    choices = covers.columns[r]
    tried = 0
    retained = set()
    for i in f["indices"](choices):
        rest = previous & ~blocked[i]
        admissible = covers.world & ~(incompatible[i] | (choices & ((1<<i)-1)))
        for j,k in covers.pairs(rest,admissible):
            if not incompatible[j] & (1<<k):
                kept = tuple(sorted((i,j,k)))
                tried += 1
                retained.add(kept)
    assert tried==len(retained)==1
    fixed, = retained
    assert required & ~f["union"](blocked[i] for i in fixed) == last
    admissible = covers.world & ~f["union"](incompatible[i] for i in fixed)
    additions = sorted((i for i in f["indices"](admissible) if blocked[i]&last),
                       key=lambda i:-len(geo.contacts[sites[i]]))
    return tuple(sites[i] for i in fixed),[sites[i] for i in additions]


def choose_colours(old, tail, contacts):
    added = []
    for x in tail:
        counts = Counter(old[q] for q in contacts[x])
        added.append(min(COLORS,key=counts.__getitem__))
    return (*old,*added)


def static_case(args, geo, tail, edge_set, k, phases, answer, Solver, anchor):
    path = args.work/f"candidate-{k:04}"
    path.mkdir(exist_ok=True)
    allowed = geo.full
    for x in tail:
        allowed &= geo.palette(x).nonempty
    assert allowed
    first = (allowed & -allowed).bit_length()-1
    ordinary = tuple(map(int,geo.bank[first]))
    unconditional = choose_colours(ordinary,tail,geo.contacts)
    assert all(unconditional[a]!=unconditional[b] for a,b in edge_set)
    (path/"geometry.json").write_text(json.dumps({
        "scale":343,"points":[*geo.points,*(geo.unpack(x) for x in tail)],
        "unit_edges":sorted(edge_set),"ordinary_five":"".join(map(str,unconditional)),
        "tested_equal":TERMINALS,
    })+"\n")
    rows = [r for i in range(OLD+4) for r in old_api["vertex_clauses"](i)]
    rows.extend(r for a,b in sorted(edge_set) for r in old_api["edge_clauses"](a,b))
    rows.extend([old_api["lit"](i,c)] for c,i in enumerate(anchor))
    rows.extend(old_api["relation_clauses"](TERMINALS,"equal"))
    cnf = path/"force-equal-five.cnf"
    if answer is False:
        return old_api["prove"](cnf,rows,args,Solver,phases)
    old_api["write_static"](cnf,rows)
    return "UNKNOWN"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--seconds",type=float,default=90)
    parser.add_argument("--per-case",type=float,default=8)
    parser.add_argument("--limit",type=int,default=30)
    parser.add_argument("--chunk",type=int,default=7000)
    parser.add_argument("--proof-seconds",type=float,default=30)
    parser.add_argument("--check-seconds",type=float,default=20)
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    parser.add_argument("--drat-trim",type=Path)
    parser.add_argument("--plan-only",action="store_true")
    args = parser.parse_args()
    assert args.limit>0 and min(args.seconds,args.per_case,args.chunk,args.proof_seconds,args.check_seconds)>0
    geo = f["Geometry"](args.source,args.inputs,[])
    fixed,additions = candidates(geo)
    args.work.mkdir(parents=True,exist_ok=True)
    (args.work/"shortlist.json").write_text(json.dumps({
        "terminal_ids":TERMINALS, "fixed":[geo.unpack(x) for x in fixed],
        "fourth":[geo.unpack(x) for x in additions], "scale":343,
    })+"\n")
    print(f"{len(additions)} exact independent fourth attachments outside the known equality support.",flush=True)
    if args.plan_only or not additions:
        return
    from pysat.solvers import Solver
    old_edges = geo.seed.edge_set(geo.points,3,2)
    anchor = old_api["triangle_of"](old_edges)
    hot = old_api["normalize"](tuple(map(int,geo.bank[-1])),anchor)
    assert hot[TERMINALS[0]]==hot[TERMINALS[1]]
    rows = [r for i in range(OLD+4) for r in old_api["vertex_clauses"](i)]
    rows.extend(r for a,b in sorted(old_edges) for r in old_api["edge_clauses"](a,b))
    rows.extend([old_api["lit"](i,c)] for c,i in enumerate(anchor))
    rows.extend(old_api["relation_clauses"](TERMINALS,"equal"))
    for i,x in enumerate(fixed,OLD):
        rows.extend(r for q in geo.contacts[x] for r in old_api["edge_clauses"](i,q))
    flag = 5*(OLD+4)+1
    for k,x in enumerate(additions):
        rows.extend([-flag-k,*r] for q in geo.contacts[x] for r in old_api["edge_clauses"](OLD+3,q))

    deadline=monotonic()+args.seconds
    records = Counter()
    learned = []
    with Solver(name=args.solver,bootstrap_with=rows) as solver:
        for k,x in enumerate(additions[:args.limit]):
            if monotonic()>=deadline:
                break
            tail = (*fixed,x)
            phases = [old_api["lit"](i,c) for i,c in enumerate(choose_colours(hot,tail,geo.contacts))]
            solver.set_phases(phases)
            status = old_api["decide"](solver,[flag+k],min(deadline,monotonic()+args.per_case),args.chunk)
            coords = [*geo.points,*(geo.unpack(z) for z in tail)]
            edges = geo.seed.edge_set(coords,3,3)
            expected = old_edges | {(j,OLD+i) for i,z in enumerate(tail) for j in geo.contacts[z]}
            assert edges==expected
            if status is True:
                model = old_api["decode"](solver.get_model(),len(coords))
                assert all(model[a]!=model[b] for a,b in edges)
                assert model[TERMINALS[0]]==model[TERMINALS[1]]
                hot = model[:OLD]
                learned.append("".join(map(str,hot)))
                answer = "SAT_VERIFIED"
            else:
                answer = static_case(args,geo,tail,edges,k,phases,status,Solver,anchor)
            records[answer]+=1
            print(json.dumps({"case":k,"status":answer,"verified_unit_edges":len(edges)}),flush=True)
            if status is False:
                break
    (args.work/"projected-colourings.json.gz").write_bytes(
        gzip.compress(json.dumps(learned).encode(),mtime=0))
    (args.work/"result.json").write_text(json.dumps(records,sort_keys=True)+"\n")


if __name__=="__main__":
    main()
