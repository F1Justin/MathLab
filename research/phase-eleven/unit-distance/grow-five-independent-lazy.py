"""Refine a small independent-cover selector before asking for true five-colourings."""

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
base = run_path(str(HERE/"grow-independent-cegis.py"))
four = run_path(str(HERE/"verify-four-independent-cover.py"))
OLD = base["OLD"]


def minimal_columns(columns):
    minima = []
    for column in sorted(set(columns),key=lambda s:(s.bit_count(),s)):
        if not any(other & column == other for other in minima):
            minima.append(column)
    return minima


def clause(column):
    return [i+1 for i in base["indices"](column)]


def pick_uncovered(columns,chosen,batch):
    eligible = [column for column in columns if not column & chosen]
    selected = []
    hit = 0
    for _ in range(min(len(eligible),batch)):
        next_column = min(eligible,key=lambda c:((c&hit).bit_count(),c.bit_count(),c))
        selected.append(next_column)
        eligible.remove(next_column)
        hit |= next_column
    return selected


def geometry_formula(geo,sites,contacts,anchor,old_edges):
    flags = 5*(OLD+len(sites))+1
    rows = [c for i in range(OLD) for c in base["vertex_clauses"](i)]
    rows.extend(c for a,b in sorted(old_edges) for c in base["edge_clauses"](a,b))
    rows.extend([base["lit"](i,c)] for c,i in enumerate(anchor))
    for j,near in enumerate(contacts):
        vertex = OLD+j
        rows.extend([-(flags+j),*c] for c in base["vertex_clauses"](vertex))
        rows.extend([-(flags+j),*c] for i in near for c in base["edge_clauses"](i,vertex))
    return rows,flags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--seconds",type=float,default=100)
    parser.add_argument("--select-seconds",type=float,default=12)
    parser.add_argument("--candidate-seconds",type=float,default=12)
    parser.add_argument("--proof-seconds",type=float,default=25)
    parser.add_argument("--check-seconds",type=float,default=20)
    parser.add_argument("--chunk",type=int,default=7000)
    parser.add_argument("--initial",type=int,default=24)
    parser.add_argument("--batch",type=int,default=6)
    parser.add_argument("--iterations",type=int,default=1500)
    parser.add_argument("--drat-trim",type=Path)
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    parser.add_argument("--prove-bound",action="store_true")
    args = parser.parse_args()
    assert min(args.seconds,args.select_seconds,args.candidate_seconds,args.proof_seconds,
               args.check_seconds,args.chunk,args.initial,args.batch,args.iterations)>0
    from pysat.card import CardEnc,EncType
    from pysat.solvers import Solver

    geo = four["frontier"]["Geometry"](args.source,args.inputs,[])
    sites,_,incompatible,columns = four["data"](geo)
    contacts = tuple(geo.contacts[x] for x in sites)
    minima = minimal_columns(columns)
    active = set(minima[:args.initial])
    edge_clauses = [[-i-1,-j-1] for i,row in enumerate(incompatible)
                    for j in base["indices"](row & ~((1<<(i+1))-1))]
    cap = CardEnc.atmost(lits=list(range(1,len(sites)+1)),bound=5,encoding=EncType.seqcounter)
    structure = edge_clauses+cap.clauses
    args.work.mkdir(parents=True,exist_ok=True)
    print(json.dumps({"bank":len(geo.bank),"columns_after_subsumption":len(minima),
                      "initial_clauses":len(active),"sites":len(sites)}),flush=True)
    old_edges = geo.seed.edge_set(geo.points,3,2)
    anchor = base["triangle_of"](old_edges)
    hot = base["normalize"](tuple(map(int,geo.bank[-1])),anchor)
    graph,flags = geometry_formula(geo,sites,contacts,anchor,old_edges)
    args.terminals = None
    args.target = "ordinary"
    records = Counter()
    learned = []
    deadline = monotonic()+args.seconds
    state = "TIME_OR_ITERATION_LIMIT"
    with (
        Solver(name=args.solver,bootstrap_with=structure+[clause(c) for c in sorted(active)]) as choose,
        Solver(name=args.solver,bootstrap_with=graph) as test,
    ):
        for attempt in range(1,args.iterations+1):
            if monotonic()>=deadline:
                break
            possible = base["decide"](choose,[],min(deadline,monotonic()+args.select_seconds),args.chunk)
            if possible is not True:
                state = "SELECTOR_UNKNOWN" if possible is None else "SELECTOR_UNSAT_UNVERIFIED"
                if possible is False and args.prove_bound:
                    state = base["prove"](args.work/"selector.cnf",
                                          structure+[clause(c) for c in sorted(active)],args,Solver)
                break
            chosen = tuple(sorted(i for i in choose.get_model() if 0<i<=len(sites)))
            mask = sum(1<<(i-1) for i in chosen)
            assert len(chosen)<=5 and all(mask & incompatible[i-1]==1<<(i-1) for i in chosen)
            assert all(mask & column for column in active)
            additions = pick_uncovered(minima,mask,args.batch)
            if additions:
                for column in additions:
                    assert column not in active
                    active.add(column)
                    choose.add_clause(clause(column))
                records["relaxed_models"] += 1
                if attempt%100==0:
                    print(f"{attempt} relaxed candidates and {len(active)} active model clauses.",flush=True)
                continue
            assert len(chosen)==5 and all(mask & column for column in columns)
            records["full_bank_blockers"]+=1
            _,phase = base["local_phases"](hot,chosen,contacts)
            test.set_phases(phase)
            result = base["decide"](test,[flags+i-1 for i in chosen],
                                    min(deadline,monotonic()+args.candidate_seconds),args.chunk)
            if result is not True:
                if result is False:
                    state=base["static_candidate"](args,geo,sites,chosen,geo.points,anchor,contacts,
                                                   Solver,[],hot)
                else:
                    state="CANDIDATE_UNKNOWN"
                    (args.work/"undecided-points.json").write_text(
                        json.dumps([geo.unpack(sites[i-1]) for i in chosen])+"\n")
                print(json.dumps({"attempt":attempt,"ordinary_five":state}),flush=True)
                break
            model = test.get_model()
            word = base["decode"](model,OLD)
            assignment = {v for v in model if v>0}
            for j in chosen:
                c, = (i for i in range(5) if base["lit"](OLD+j-1,i) in assignment)
                assert all(word[i]!=c for i in contacts[j-1])
            geo.seed.check_colours("".join(map(str,word)),OLD,old_edges)
            learned.append("".join(map(str,word)))
            hot = word
            blocker = sum(1<<(i-1) for i in base["blocked_sites"](word,contacts))
            assert not blocker & mask and blocker not in active
            columns.append(blocker)
            minima = minimal_columns([*minima,blocker])
            active.add(blocker)
            choose.add_clause(clause(blocker))
            records["sat_verified"]+=1
            print(json.dumps({"attempt":attempt,"ordinary_five":"SAT_VERIFIED",
                              "new_clause_sites":blocker.bit_count()}),flush=True)
    output = {"status":state,"counts":dict(records),"active_clauses":len(active)}
    (args.work/"colours-next.json.gz").write_bytes(gzip.compress(json.dumps(learned).encode(),mtime=0))
    (args.work/"active-model-clauses.json").write_text(
        json.dumps([clause(c) for c in sorted(active)])+"\n")
    (args.work/"selection-result.json").write_text(json.dumps(output,sort_keys=True)+"\n")
    print(json.dumps(output,sort_keys=True),flush=True)


if __name__=="__main__":
    main()
