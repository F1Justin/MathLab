"""Verify a length-two table and its sharp proper colouring with integer coordinates."""
from itertools import combinations
import sys

def delta(x,y):
    a,b = x[0]-y[0],x[1]-y[1]
    return a*a+15*b*b

def plus(x,y):
    return (x[0]+y[0],x[1]+y[1])

def run(sign,base):
    return [plus(base,(-17*(i//2)-61*(i%2),sign*(-7*(i//2)+5*(i%2)))) for i in range(33)]

# Vertices are (a+b*sqrt(-15))/64.
def construct():
    first = run(1,(0,0))
    second = run(-1,(96,-224))
    table = [(first[0],first[8])]
    chain = [0]
    def shift(points):
        assert table[-1] == (points[0],points[8])
        for i in range(1,25):
            table.extend(((points[i],points[i+7]),(points[i],points[i+8])))
            if not i%8:
                chain.append(len(table)-1)
    def bend(middle,step):
        z = table[-1][1]
        table.extend(((z,plus(z,middle)),(z,plus(z,step))))
        chain.append(len(table)-1)
    shift(first)
    for _ in range(4):
        bend((112,16),(128,0))
        bend((-112,-16),(-68,-28))
    bend((112,16),(128,0))
    bend((-112,16),(-68,28))
    shift(second)
    for _ in range(4):
        bend((112,-16),(128,0))
        bend((-112,16),(-68,28))
    assert len(table) == 133 and len(chain) == 25
    assert all(delta(x,y)==4*64**2 for x,y in table)
    for p,q in zip(table,table[1:]):
        assert len(set(p)&set(q))==1 and delta(*(set(p)^set(q))) == 64**2
    assert all(not i%2 for i in chain)
    assert all(table[i][1]==table[j][0] for i,j in zip(chain,chain[1:]))
    assert table[0][0]==(0,0) and table[-1][1]==(64,0)
    vertices = sorted(set(x for p in table for x in p))
    edges = [(x,y) for x,y in combinations(vertices,2) if delta(x,y)==64**2]
    return vertices,edges,table,chain

def check(vertices,edges,table,word):
    assert len(word) == len(vertices)
    c = dict(zip(vertices,word))
    assert all(c[x]!=c[y] for x,y in edges)
    same = [i for i,(x,y) in enumerate(table) if c[x]==c[y]]
    assert len(same)==66
    print("equal",same)
    print("word",word,"used","".join(sorted(set(word))))


if __name__ == "__main__":
    if sys.flags.optimize:
        raise RuntimeError("Assertions are required.")
    vertices,edges,table,chain = construct()
    assert len(vertices)==98 and len(edges)==160
    assert len({frozenset(p) for p in table}) == len(table)
    print("vertices",len(vertices),"unit_edges",len(edges),"chain",chain)
    word = "10201121100120001122101101200120110010220101111002010211001100220011110020111200002110102110001010"
    assert set(word)==set("012")
    check(vertices,edges,table,word)
    cycle = run(1,(0,0))[:5]
    assert all(delta(cycle[j-1],cycle[j])==64**2 for j in range(5))
    equality = [j for j,(x,y) in enumerate(table)
                if word[vertices.index(x)]==word[vertices.index(y)]]
    assert equality==list(range(2,133,2))
    print("odd_cycle",cycle,"maximum_monochromatic","66/133")
