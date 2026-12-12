"""Exact, solver-free verification of the two finite terminal tables."""
from itertools import combinations
from pathlib import Path
from runpy import run_path
import sys

U = ((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
S = ((0,0),)+U

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def neg(x):
    return -x[0],-x[1]

def next_direction(x):
    a,b = x
    return -b,a+b

def norm(x):
    a,b = x
    return a*a+a*b+b*b

def eight_times_square(x,y):
    p = add(x[0],neg(y[0]))
    q = add(x[1],neg(y[1]))
    if p[0]*q[1] != p[1]*q[0]:
        return None
    return 8*(norm(p)+norm(q))-7*(norm(add(p,q))-norm(p)-norm(q))

def pair(x,y):
    return tuple(sorted((x,y)))

def graph():
    # The point (p,q) represents p-r*q. Row s includes the centre (s,s).
    wheels = {(s,side):[(add(s,u),s)[::side] for u in U] for s in S for side in (-1,1)}
    vertices = sorted({*((s,s) for s in S),*(x for row in wheels.values() for x in row)})
    unit = {(x,y) for x,y in combinations(vertices,2) if eight_times_square(x,y)==8}
    chords = {(x,y) for x,y in combinations(vertices,2) if eight_times_square(x,y)==24}
    assert (len(vertices),len(unit),len(chords)) == (67,231,84)
    slots = [pair(row[i-1],row[(i+1)%6]) for (s,_),row in wheels.items()
             for i in range(6) for _rep in range(1+(s==(0,0)))]
    assert len(slots)==96 and set(slots)==chords
    diameters = []
    for step in range(3):
        partners = [(S[0],U[step]),(S[0],U[step+3]),(U[step+1],U[step+2]),
                    (U[step-1],U[step-2])]
        assert sorted(p for row in partners for p in row)==sorted(S+(S[0],))
        for a,b in partners:
            for s,t in ((a,b),(b,a)):
                f = wheels[s,1]
                g = wheels[t,-1]
                x,y = pair(f[step],f[step+3])
                u,v = pair(g[step],g[step+3])
                assert eight_times_square(x,y)==eight_times_square(u,v)==32
                assert len({x,y,u,v})==3 and pair(*({x,y}^{u,v})) in unit
                diameters.extend(((x,y),(u,v)))
    assert len(diameters)==48
    return vertices,unit,chords,slots,diameters

def check(word):
    vertices,unit,chords,slots,diameters = graph()
    assert len(word)==len(vertices) and set(word)==set("01234")
    col = dict(zip(vertices,word))
    assert all(col[x]!=col[y] for x,y in unit)
    assert sum(col[x]==col[y] for x,y in slots)==8
    assert sum(col[x]==col[y] for x,y in diameters)==24
    print("vertices",len(vertices),"unit_edges",len(unit),"sqrt3_pairs",len(chords))
    print("weighted_monochromatic",8,"of",len(slots),"diameter_monochromatic",24)
    return col

def image(x,j,reflect,swap):
    def transform(p):
        a,b = p
        if reflect:
            p = (a+b,-b)
        for _ in range(j):
            p = next_direction(p)
        return p
    p,q = x
    return (transform(q),transform(p)) if swap else (transform(p),transform(q))

def optimal_wheel():
    vertices,edges,chords,_,_ = graph()
    counts = {e:0 for e in chords}
    for word in ("2413322430241132024120324303121430241102320421024010341002334433434",
                 "4343214320231432013410413404211340221402120322412434201043120312020"):
        base = check(word)
        for j in range(6):
            for reflect in (False,True):
                for swap in (False,True):
                    c = {image(x,j,reflect,swap):base[x] for x in vertices}
                    assert set(c)==set(vertices)
                    assert all(c[x]!=c[y] for x,y in edges)
                    for x,y in chords:
                        counts[x,y] += c[x]==c[y]
    assert set(counts.values())=={4}
    print("sqrt3_pairs",len(counts),"each_equal",4,"of",48)

def optimal_diameter():
    root = Path(__file__).resolve().parent
    module = run_path(str(root/"verify-diameter-table-98.py"),run_name="__main__")
    vertices,edges,table,_ = module["construct"]()
    data = (root/"diameter-table-98-colours.txt").read_text().splitlines()
    assert len(data)==133
    counts = [0]*len(table)
    for j,word in enumerate(data):
        assert len(word)==len(vertices) and set(word)<=set("0123")
        col = dict(zip(vertices,word))
        assert all(col[x]!=col[y] for x,y in edges)
        actual = {i for i,(x,y) in enumerate(table) if col[x]==col[y]}
        assert actual=={(j+2+2*i)%133 for i in range(66)}
        for i in actual:
            counts[i] += 1
    assert set(counts)=={66}
    print("diameter_pairs",len(counts),"each_equal",66,"of",133)

if __name__ == "__main__":
    if sys.flags.optimize:
        raise RuntimeError("Assertions are required.")
    optimal_wheel()
    optimal_diameter()
