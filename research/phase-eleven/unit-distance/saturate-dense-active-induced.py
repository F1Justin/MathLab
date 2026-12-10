"""Greedily extend a verified dense induced five-colouring without recolouring it."""

import argparse
import gzip
from heapq import heapify, heappop, heappush
import json
from pathlib import Path
from random import Random
from runpy import run_path


HERE = Path(__file__).resolve().parent
grown = run_path(str(HERE/"grow-dense-active-induced.py"))
active = grown["active"]
dense = active["dense"]
OLD = active["OLD"]
PALETTE = 31


def available_for_site(full,index,old,assigned):
    usable = PALETTE
    for v in full.old_neighbours[index]:
        usable &= ~(1<<old[v])
    for v in full.new_neighbours[index]:
        if v in assigned:
            usable &= ~(1<<assigned[v])
    return usable


def saturation(full,start_sites,start_word,seed):
    old = start_word[:OLD]
    assigned = dict(zip(start_sites,start_word[OLD:]))
    pending = set(range(len(full.sites)))-set(start_sites)
    rankings = list(range(len(full.sites)))
    Random(seed).shuffle(rankings)
    allowed = {x:available_for_site(full,x,old,assigned) for x in pending}
    queue = [(m.bit_count(),rankings[x],x) for x,m in allowed.items() if m]
    heapify(queue)
    positions = list(start_sites)
    colors = list(start_word)
    while queue:
        size,_,x = heappop(queue)
        if x not in pending or size!=allowed[x].bit_count():
            continue
        neighbours = [y for y in full.new_neighbours[x] if y in pending]
        def score(c):
            bit = 1<<c
            immediate = sum(allowed[y]==bit for y in neighbours)
            uncertain = sum(bool(allowed[y]&bit) for y in neighbours)
            return immediate,uncertain,c
        color = min((c for c in range(5) if allowed[x]&(1<<c)),key=score)
        pending.remove(x)
        positions.append(x)
        colors.append(color)
        bit = 1<<color
        for y in neighbours:
            if allowed[y]&bit:
                allowed[y] ^= bit
                if allowed[y]:
                    heappush(queue,(allowed[y].bit_count(),rankings[y],y))
    assert all(not allowed[y] for y in pending)
    final = dict(zip(positions,colors[OLD:]))
    assert all(not available_for_site(full,y,old,final) for y in pending)
    return positions,colors,sorted(pending)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--geometry",type=Path,required=True)
    parser.add_argument("--initial",type=Path,required=True)
    parser.add_argument("--work",type=Path,required=True)
    parser.add_argument("--starts",type=int,default=8)
    args = parser.parse_args()
    assert args.starts>0
    full = dense["DenseExtension"](args.source,args.inputs,5,0)
    assert full.geometry_bytes()==gzip.decompress((args.geometry/"geometry.json.gz").read_bytes())
    six = (args.geometry/"witness-6.txt").read_text().strip()
    full.check(six,6)
    initial = json.loads(gzip.decompress((args.initial/"geometry.json.gz").read_bytes()))
    original = initial.get("selected",initial.get("active_positions"))
    _,points,edges,_ = active["reconstruct"](full,original)
    assert [list(x) for x in points]==initial["points"] and [list(e) for e in edges]==initial["edges"]
    word = (args.initial/"witness-5.txt").read_text().strip()
    active["problem"](full,points,edges).check(word,5)
    base = list(map(int,word))
    counts = []
    best = None
    for trial in range(args.starts):
        candidate = saturation(full,original,base,trial)
        counts.append(OLD+len(candidate[0]))
        if best is None or len(candidate[0])>len(best[0]):
            best = candidate
        print(json.dumps({"trial":trial,"vertices":counts[-1],"fixed_colour_blockers":len(candidate[2])}),flush=True)
    sites,colors,remaining = best
    labels,points,edges,contacts = active["reconstruct"](full,sites)
    graph = active["problem"](full,points,edges)
    five = "".join(map(str,colors))
    graph.check(five,5)
    graph.check("".join(six[i] for i in labels),6)
    grown["save_case"](args.work,(labels,points,edges,contacts),six,sites,five)
    result = {"initial_vertices":OLD+len(original),"vertices":len(points),"edges":len(edges),"unadded":remaining,
              "fixed_colour_blockers":len(remaining),"trial_orders":counts,"status":"SAT_VERIFIED"}
    (args.work/"saturation-result.json").write_text(json.dumps(result,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="unadded"},sort_keys=True),flush=True)


if __name__=="__main__":
    main()
