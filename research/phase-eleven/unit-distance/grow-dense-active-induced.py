"""Extend the verified 1747-point colouring while keeping every actual unit edge."""

import argparse
import gzip
import json
from pathlib import Path
from runpy import run_path
from time import monotonic


HERE = Path(__file__).resolve().parent
active = run_path(str(HERE/"continue-dense-active-subgraph.py"))
dense = active["dense"]
OLD = active["OLD"]


def select(full, current_sites, current_word, size):
    old = current_word[:OLD]
    added = dict(zip(current_sites,current_word[OLD:]))
    pool = set(range(len(full.sites)))-set(current_sites)
    order = []
    colors = []
    for _ in range(min(size,len(pool))):
        best = None
        for x in sorted(pool):
            counts = [0]*5
            for neighbour in full.old_neighbours[x]:
                counts[old[neighbour]] += 1
            touching = 0
            for neighbour in full.new_neighbours[x]:
                if neighbour in added:
                    counts[added[neighbour]] += 1
                    touching += 1
            least, label = min((n,i) for i,n in enumerate(counts))
            score = least,touching,len(full.old_neighbours[x]),-x
            if best is None or score>best[0]:
                best = score,x,label
        _,x,c = best
        pool.remove(x)
        added[x] = c
        order.append(x)
        colors.append(c)
    return order,colors


def save_case(folder, data, six, selected, word=None):
    labels,points,edges,_ = data
    folder.mkdir(parents=True,exist_ok=True)
    graph = {"scale":343,"points":points,"edges":edges,"selected":selected}
    (folder/"geometry.json.gz").write_bytes(gzip.compress(json.dumps(graph,sort_keys=True).encode(),mtime=0))
    (folder/"witness-6.txt").write_text("".join(six[i] for i in labels)+"\n")
    if word:
        (folder/"witness-5.txt").write_text(word+"\n")


def solve_batch(full, base_sites, base_word, tail, colors, folder, six, args):
    chosen = base_sites+tail
    data = active["reconstruct"](full,chosen)
    labels,points,edges,_ = data
    problem = active["problem"](full,points,edges)
    problem.check("".join(six[i] for i in labels),6)
    phase = base_word+colors
    assert len({phase[i] for i in full.anchor})==3
    phase = dense["normalize"](phase,full.anchor,5)
    folder.mkdir(parents=True,exist_ok=True)
    (folder/"phase-five.txt").write_text("".join(map(str,phase))+"\n")
    status, word = dense["solve"](problem,folder,5,args,phase)
    result = {"added":len(chosen),"vertices":len(points),"edges":len(edges),"initial_clashes":dense["label_count"](phase,edges),
              "status":status,"sites":chosen}
    print(json.dumps({k:v for k,v in result.items() if k!="sites"},sort_keys=True),flush=True)
    if status=="SAT_VERIFIED":
        save_case(args.work/"latest",data,six,chosen,word)
    else:
        save_case(folder,data,six,chosen)
    (folder/"result.json").write_text(json.dumps(result,sort_keys=True)+"\n")
    return status,word,result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--geometry",type=Path,required=True)
    parser.add_argument("--initial",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--seconds",type=float,default=95)
    parser.add_argument("--stage-seconds",type=float,default=8)
    parser.add_argument("--check-seconds",type=float,default=28)
    parser.add_argument("--chunk",type=int,default=7000)
    parser.add_argument("--steps",type=int,default=24)
    parser.add_argument("--batch",type=int,default=9)
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    parser.add_argument("--drat-trim",type=Path)
    args = parser.parse_args()
    assert min(args.seconds,args.stage_seconds,args.check_seconds,args.chunk,args.steps,args.batch)>0
    full = dense["DenseExtension"](args.source,args.inputs,5,0)
    assert full.geometry_bytes()==gzip.decompress((args.geometry/"geometry.json.gz").read_bytes())
    six = (args.geometry/"witness-6.txt").read_text().strip()
    full.check(six,6)
    geometry = json.loads(gzip.decompress((args.initial/"geometry.json.gz").read_bytes()))
    sites = geometry.get("active_positions",geometry.get("selected"))
    labels,points,edges,_ = active["reconstruct"](full,sites)
    assert [list(x) for x in points]==geometry["points"] and [list(e) for e in edges]==geometry["edges"]
    witness = (args.initial/"witness-5.txt").read_text().strip()
    active["problem"](full,points,edges).check(witness,5)
    word = list(map(int,witness))
    args.work.mkdir(parents=True,exist_ok=True)
    deadline = monotonic()+args.seconds
    records = []
    status = "TIME_OR_STEP_LIMIT"
    for step in range(1,args.steps+1):
        if monotonic()>=deadline or len(sites)==len(full.sites):
            break
        extra, labels = select(full,sites,word,args.batch)
        for width in dict.fromkeys((len(extra),max(1,len(extra)//2))):
            if monotonic()>=deadline:
                break
            args.five_seconds = min(args.stage_seconds,deadline-monotonic())
            folder = args.work/f"step-{step:03d}-{width:02d}"
            case,found,result = solve_batch(full,sites,word,extra[:width],labels[:width],folder,six,args)
            records.append(result)
            if case=="SAT_VERIFIED":
                status = "SAT_TRAJECTORY"
                sites += extra[:width]
                word = list(map(int,found))
                break
            if case!="UNKNOWN":
                status = case
                break
            status = "INDUCED_UNKNOWN"
        if status!="SAT_TRAJECTORY":
            break
    if len(sites)==len(full.sites):
        status = "COMPLETE_SAT_VERIFIED"
    result = {"status":status,"largest_verified_vertices":OLD+len(sites),"steps":records}
    (args.work/"growth-result.json").write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="steps"},sort_keys=True),flush=True)


if __name__=="__main__":
    main()
