"""Verify the full 142-pair minimax certificate for the 98-point graph."""
from itertools import combinations
from pathlib import Path
from runpy import run_path
import sys


ROOT = Path(__file__).resolve().parent
core = run_path(str(ROOT/"verify-diameter-table-98.py"))


def models(filename,vertices,edges,all_pairs):
    result = []
    for word in (ROOT/filename).read_text().splitlines():
        assert len(word)==len(vertices) and set(word)<=set("0123")
        colour = dict(zip(vertices,word))
        assert all(colour[x]!=colour[y] for x,y in edges)
        row = tuple(int(colour[x]==colour[y]) for x,y in all_pairs)
        assert sum(row[:133])==66
        result.append(row)
    assert len(result)==133
    return result


def main():
    if sys.flags.optimize:
        raise RuntimeError("Assertions are required.")
    vertices,edges,table,_ = core["construct"]()
    pairs = {frozenset(p) for p in combinations(vertices,2)
             if core["delta"](*p)==4*64**2}
    selected = {frozenset(p) for p in table}
    assert len(selected)==133 and len(pairs)==142 and selected<=pairs
    extra = sorted(tuple(sorted(p)) for p in pairs-selected)
    full = table+extra
    indices = [(vertices.index(x),vertices.index(y)) for x,y in extra]
    assert indices==[(2,25),(3,4),(7,25),(19,58),(21,23),(25,27),(29,58),(41,77),(58,60)]
    a = models("diameter-table-98-colours.txt",vertices,edges,full)
    b = models("diameter-table-142-colours.txt",vertices,edges,full)
    for j,row in enumerate(a):
        assert {i for i,r in enumerate(row[:133]) if r}=={(j+2+2*i)%133 for i in range(66)}
    counts = [sum(col) for col in zip(*b)]
    assert counts[:133]==[66]*133
    assert counts[133:]==[67,67,66,67,67,67,66,67,67]
    print("unit_edges",len(edges),"length_two",len(pairs),"extra_pairs",indices)
    print("matched_occurrences",counts[133:])
    for i,j in ((135,139),(139,135)):
        witnesses = [(u,v) for u,x in enumerate(a) for v,y in enumerate(b)
                     if x[:133]==y[:133] and x[i]>y[i] and x[j]>=y[j]]
        print("exchange",i,"rows",witnesses[:4],flush=True)
        assert witnesses
    print("optimal_weight","1/133 on selected, zero on the remaining 9",flush=True)


if __name__ == "__main__":
    main()
