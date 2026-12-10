"""Replay and solve the exact induced graph on an incremental attachment prefix."""

import argparse
import gzip
import json
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
dense = run_path(str(HERE/"search-dense-seed-attachments.py"))
OLD = dense["ROOT_ORDER"]


def reconstruct(full, sites):
    assert len(sites)==len(set(sites)) and all(0<=i<len(full.sites) for i in sites)
    labels = [*range(OLD),*(OLD+i for i in sites)]
    points = [full.points[i] for i in labels]
    rank = {i:j for j,i in enumerate(labels)}
    edges = sorted(full.geo.seed.edge_set(points,3,3))
    assert set(edges)=={tuple(sorted((rank[a],rank[b]))) for a,b in full.edges if a in rank and b in rank}
    contacts = [full.old_neighbours[i] for i in sites]
    return labels, points, edges, contacts


def problem(full, points, edges):
    def check(word,k):
        full.geo.seed.check_colours(word,len(points),edges,colours=k)
    return SimpleNamespace(points=points,edges=edges,anchor=full.anchor,check=check)


def starting_five(candidate, contacts, old_words):
    near = [[] for _ in contacts]
    for a,b in candidate.edges:
        if a>=OLD:
            near[a-OLD].append(b-OLD)
            near[b-OLD].append(a-OLD)
    phases = [dense["greedy_new"](near,contacts,list(map(int,old)),5) for old in old_words]
    winner = min(phases,key=lambda row:dense["label_count"](row,candidate.edges))
    return dense["normalize"](winner,candidate.anchor,5)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--geometry",type=Path,required=True)
    parser.add_argument("--snapshot",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--count",type=int,default=54)
    parser.add_argument("--variant",action="append",choices=("induced","independent"))
    parser.add_argument("--five-seconds",type=float,default=50)
    parser.add_argument("--check-seconds",type=float,default=30)
    parser.add_argument("--chunk",type=int,default=7000)
    parser.add_argument("--solver",choices=("cadical195","cadical300"),default="cadical300")
    parser.add_argument("--drat-trim",type=Path)
    args = parser.parse_args()
    assert min(args.count,args.five_seconds,args.check_seconds,args.chunk)>0
    full = dense["DenseExtension"](args.source,args.inputs,5,0)
    assert full.geometry_bytes()==gzip.decompress((args.geometry/"geometry.json.gz").read_bytes())
    six = (args.geometry/"witness-6.txt").read_text().strip()
    full.check(six,6)
    active = json.loads((args.snapshot/"active-sites.json").read_text())
    assert active["scale"]==343 and args.count<=len(active["positions"])
    sites = active["positions"][:args.count]
    labels,points,edges,contacts = reconstruct(full,sites)
    variants = list(dict.fromkeys(args.variant or ("induced","independent")))

    words = json.loads(gzip.decompress((args.snapshot/"new-bottom-five.json.gz").read_bytes()))
    words.extend([*full.bank[:12],(args.snapshot/"best-bottom-five.txt").read_text().strip()])
    old_edges = [pair for pair in edges if pair[1]<OLD]
    for word in words:
        full.geo.seed.check_colours(word,OLD,old_edges)
    args.work.mkdir(parents=True,exist_ok=True)
    six = "".join(six[i] for i in labels)
    problem(full,points,edges).check(six,6)
    (args.work/"witness-6.txt").write_text(six+"\n")
    serial = json.dumps({"scale":343,"points":points,"edges":edges,"active_positions":sites,
                         "normalization_triangle":full.anchor},sort_keys=True).encode()+b"\n"
    (args.work/"geometry.json.gz").write_bytes(gzip.compress(serial,mtime=0))
    result = {"vertices":len(points),"induced_edges":len(edges),"edges_between_added":sum(a>=OLD for a,b in edges),
              "six":"SAT_VERIFIED","five":{}}
    print(json.dumps(result,sort_keys=True),flush=True)
    for mode in variants:
        retained = [pair for pair in edges if mode=="induced" or pair[0]<OLD]
        candidate = problem(full,points,retained)
        phase = starting_five(candidate,contacts,words)
        out = args.work/mode
        out.mkdir(exist_ok=True)
        (out/"phase-five.txt").write_text("".join(map(str,phase))+"\n")
        state, word = dense["solve"](candidate,out,5,args,phase)
        result["five"][mode] = state
        if word:
            (out/"witness-5.txt").write_text(word+"\n")
        if state=="UNSAT_DRAT_VERIFIED" or (mode=="induced" and state=="SAT_VERIFIED"):
            break
    (args.work/"search-result.json").write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True),flush=True)


if __name__=="__main__":
    main()
