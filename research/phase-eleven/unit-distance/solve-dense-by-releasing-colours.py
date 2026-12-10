"""Search for a five-colouring of the full dense graph by relaxing a verified partial colouring."""

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
active = run_path(str(HERE/"continue-dense-active-subgraph.py"))
dense = active["dense"]


def warm_start(order, edges, present):
    graph = [set() for _ in range(order)]
    for a,b in edges:
        graph[a].add(b)
        graph[b].add(a)
    missing = set(range(order))-present.keys()
    phase = dict(present)
    released = set()
    for x in sorted(missing,key=lambda i:(-len(graph[i]&present.keys()),-len(graph[i]),i)):
        pinned = Counter(present[y] for y in graph[x] if y in present and y not in released)
        any_colour = Counter(phase[y] for y in graph[x] if y in phase)
        color = min(range(5),key=lambda c:(pinned[c],any_colour[c],c))
        phase[x] = color
        released.update(y for y in graph[x] if y in present and present[y]==color)
    priority = {x:len(graph[x]&missing) for x in present}
    return [phase[x] for x in range(order)],released,priority


def unpin(core,pins,priority,maximum):
    assert set(core)<=pins
    ranked = sorted(core,key=lambda lit:(-priority[(lit-1)//5],lit))
    return set(ranked[:maximum or None])


def search(Solver, rows, phase, pins, priority, args):
    records = []
    end = monotonic()+args.seconds
    status = "TIME_OR_PROBE_LIMIT"
    model = None
    with Solver(name=args.solver,bootstrap_with=rows) as solver:
        solver.set_phases([dense["literal"](i,c,5) if phase[i]==c else -dense["literal"](i,c,5)
                           for i in range(len(phase)) for c in range(5)])
        for probe in range(1,args.probes+1):
            if monotonic()>=end:
                break
            result = None
            fixed = sorted(pins)
            budget = min(end,monotonic()+args.probe_seconds)
            while result is None and monotonic()<budget:
                solver.conf_budget(args.chunk)
                result = solver.solve_limited(assumptions=fixed)
            row = {"probe":probe,"pins_before":len(fixed),"answer":result,"stats":solver.accum_stats()}
            if result is True:
                status = "SAT_CANDIDATE"
                model = solver.get_model()
            elif result is False:
                core = solver.get_core() or []
                if core:
                    removed = unpin(core,pins,priority,args.unlock)
                    pins.difference_update(removed)
                    row.update(core_size=len(core),released_for_core=sorted(removed))
                else:
                    status = "UNSAT_NEEDS_UNPINNED_REPLAY"
            elif pins:
                removed = unpin(pins,pins,priority,args.unlock_on_unknown)
                pins.difference_update(removed)
                row["released_after_timeout"] = sorted(removed)
            else:
                status="UNPINNED_UNKNOWN"
            row["pins_after"] = len(pins)
            records.append(row)
            print(json.dumps({k:len(v) if k.startswith("released_") else v for k,v in row.items()},sort_keys=True),flush=True)
            if status!="TIME_OR_PROBE_LIMIT":
                break
    return status,model,records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--geometry",type=Path,required=True)
    parser.add_argument("--initial",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--seconds",type=float,default=92)
    parser.add_argument("--probe-seconds",type=float,default=8)
    parser.add_argument("--five-seconds",type=float,default=24)
    parser.add_argument("--check-seconds",type=float,default=28)
    parser.add_argument("--chunk",type=int,default=7000)
    parser.add_argument("--probes",type=int,default=1500)
    parser.add_argument("--unlock",type=int,default=8)
    parser.add_argument("--unlock-on-unknown",type=int,default=100)
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    parser.add_argument("--drat-trim",type=Path)
    args = parser.parse_args()
    assert min(args.seconds,args.probe_seconds,args.five_seconds,args.check_seconds,args.chunk,args.probes,
               args.unlock_on_unknown)>0 and args.unlock>=0
    from pysat.solvers import Solver
    full = dense["DenseExtension"](args.source,args.inputs,5,0)
    assert full.geometry_bytes()==gzip.decompress((args.geometry/"geometry.json.gz").read_bytes())
    six = (args.geometry/"witness-6.txt").read_text().strip()
    full.check(six,6)
    old_geo = json.loads(gzip.decompress((args.initial/"geometry.json.gz").read_bytes()))
    selected = old_geo.get("selected",old_geo.get("active_positions"))
    labels,points,edges,_ = active["reconstruct"](full,selected)
    assert [list(x) for x in points]==old_geo["points"] and [list(e) for e in edges]==old_geo["edges"]
    old_word = (args.initial/"witness-5.txt").read_text().strip()
    active["problem"](full,points,edges).check(old_word,5)
    present = dict(zip(labels,map(int,old_word)))
    word, released, priority = warm_start(len(full.points),full.edges,present)
    word = dense["normalize"](word,full.anchor,5)
    pinned_vertices = present.keys()-released
    assert all(word[a]!=word[b] for a,b in full.edges if a in pinned_vertices or b in pinned_vertices)
    pins = {dense["literal"](i,word[i],5) for i in pinned_vertices}
    rows = dense["clauses"](len(full.points),full.edges,full.anchor,5)
    args.work.mkdir(parents=True,exist_ok=True)
    (args.work/"phase-five.txt").write_text("".join(map(str,word))+"\n")
    result = {"vertices":len(full.points),"edges":len(full.edges),"partial_witness_size":len(present),
              "initially_released":len(released),"initial_pins":len(pins),
              "initial_clashes":dense["label_count"](word,full.edges)}
    print(json.dumps(result,sort_keys=True),flush=True)
    status,model,records = search(Solver,rows,word,pins,priority,args)
    if status=="SAT_CANDIDATE":
        literals = {i for i in model if i>0}
        witness = "".join(str(next(c for c in range(5) if dense["literal"](i,c,5) in literals))
                          for i in range(len(word)))
        full.check(witness,5)
        (args.work/"witness-5.txt").write_text(witness+"\n")
        status = "SAT_VERIFIED"
    elif status=="UNSAT_NEEDS_UNPINNED_REPLAY":
        status,witness = dense["solve"](full,args.work,5,args,word)
        if witness:
            full.check(witness,5)
            (args.work/"witness-5.txt").write_text(witness+"\n")
    result.update(status=status,probes=len(records),final_pins=len(pins),records=records)
    (args.work/"final-pins.json").write_text(json.dumps(sorted(pins))+"\n")
    (args.work/"release-result.json").write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="records"},sort_keys=True),flush=True)


if __name__=="__main__":
    main()
