"""Verify 3-colour availability at pairs and edge-containing triples of 3-contact points."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('inputs',type=Path)
parser.add_argument('--source',type=Path,required=True)
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--expect-closed',action='store_true')
args=parser.parse_args()
assert __debug__
three=run_path(str(args.source/'planar-exterior/verify-three-old-list-flexibility.py'))
f=run_path(str(args.source/'new-terminal-frontier.py'))
geo=f['Geometry'](args.source,args.inputs,[])
archive=args.source/'verification/planar-circle-complete.json'
assert sha256(archive.read_bytes()).hexdigest()==three['CENTERS_SHA']
outer=sorted(three['exterior']['read_exterior'](archive).items())
local=sorted(geo.third-geo.fourth)
assert (len(local),len(outer))==(6406,14)
contacts=[geo.contacts[p] for p in local]+[row for _,row in outer]
supports=[three['spare_support'](geo.rows, row) for row in contacts]
count=0
missing=[]
minimum=len(geo.bank)+1
attainer=None
for i,a in enumerate(supports):
    for j,b in enumerate(supports[:i]):
        count+=1
        n=(a&b).bit_count()
        if n<minimum:
            minimum=n
            attainer=[j,i]
        if n==0: missing.append([j,i])
assert count==len(supports)*(len(supports)-1)//2
report={"models":len(geo.bank), "positions":len(supports),"pairs":count,"minimum":minimum,
        "attainer":attainer,"missing":missing}
local_index = {p:i for i,p in enumerate(local)}
mixed, external = three['exterior']['exterior_geometry'](geo,outer)
assert all(p in geo.fourth for row in mixed for p in row)
edges = [(local_index[x],local_index[y]) for x,y in geo.edges(local_index)]
assert len(edges) == 12948
edges += [(len(local)+i,len(local)+j) for i,near in enumerate(external) for j in near if i<j]
assert len(edges) == 12950 and len(set(edges)) == 12950
print("Checked pair minimum", minimum, "and edges", len(edges),flush=True)


def triple_minimum():
    low = len(geo.bank)+1
    attaining = None
    for i,j in edges:
        together = supports[i]&supports[j]
        for k,mask in enumerate(supports):
            n = (together & mask).bit_count()
            if n < low and k not in (i,j):
                low = n
                attaining = [i,j,k]
    return low,attaining


low, att = triple_minimum()
report["anchored_triples"] = len(edges)*(len(supports)-2)
report["triple_minimum"] = low
report["triple_attainer"] = att
args.output.write_text(json.dumps(report,sort_keys=True)+"\n")
print(json.dumps({**report,"missing":len(missing)},sort_keys=True))
if args.expect_closed: assert minimum>0 and low>0
