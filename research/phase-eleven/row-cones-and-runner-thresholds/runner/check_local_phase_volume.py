"""Exact leading coefficients for the local sublevel volumes.

Use integer band endpoints and integrate independent boxes by the largest
remaining delay in each component. All polynomial coefficients are rational.
"""
from fractions import Fraction as F
from math import prod
import json
from pathlib import Path

from check_prime_grid_witnesses import threshold_points


def component_probability(vertices, clauses):
    # Evaluate distribution functions in powers of the displacement from left.
    vertices = sorted(vertices)
    index = {v: 1 << i for i,v in enumerate(vertices)}
    size = 1 << len(vertices)
    tests = [(sum(index[v] for v in a), sum(index[v] for v in b))
             for a,b in clauses]
    valid = [u for u in range(1, size)
             if all((a & u) or (b & u) != b for a,b in tests)]
    nodes = sorted({F(sign,v) for v in vertices for sign in (-1,1)})
    initial = [F(1)] + [F(0)]*(size-1)
    for left,right in zip(nodes,nodes[1:]):
        h = right-left
        mid = (left+right)/2
        active = [(m, F(v,2)) for v,m in index.items() if abs(mid*v)<1]
        polys = [(F(0),)]*size
        polys[0] = (F(1),)
        for u in valid:
            out = [initial[u]] + [F(0)]*u.bit_count()
            for m,density in active:
                if u & m:
                    for i,c in enumerate(polys[u ^ m],1):
                        out[i] += density*c/i
            polys[u] = out
            initial[u] = sum(c*h**i for i,c in enumerate(out))
    assert 0 < initial[-1] <= 1
    return initial[-1]


def split_components(clauses):
    blocks = []
    for a,b in clauses:
        group = a|b
        touched = [s for s in blocks if s & group]
        blocks = [s for s in blocks if not s & group] + [group.union(*touched)]
    for group in sorted(blocks, key=min):
        local = [(a,b) for a,b in clauses if a & group]
        assert all((a|b)<=group for a,b in local)
        yield group, local


def verify(seed, expected):
    n = seed["n"]
    p = n+1
    phases = {v:F(x) for v,x in seed["runners"]}
    assert len(seed["runners"]) == len(phases) == n
    assert min(phases) >= 2 and max(phases) == 128
    assert all((4*p*x).denominator==1 for x in phases.values())
    sites = threshold_points(list(phases.items()), p)
    clauses = set()
    d = F(1,p)
    for t in sites:
        pos = {v:(t*v+s+F(1,2))%1-F(1,2) for v,s in phases.items()}
        assert min(map(abs,pos.values()))==d
        assert all(abs(a)==d or abs(a)>=d+d/4 for a in pos.values())
        a = frozenset(v for v,z in pos.items() if z==d)
        b = frozenset(v for v,z in pos.items() if z==-d)
        assert a and b
        clauses.add((a,b))
    arcs = {(next(iter(a)),next(iter(b))) for a,b in clauses if len(a)==len(b)==1}
    pairs = sorted((u,v) for u,v in arcs if u<v and (v,u) in arcs)
    forced = {v for pair in pairs for v in pair}
    assert len(forced) == 2*len(pairs) == 2*expected
    residual = [(a,b) for a,b in clauses if not any(
        (u,v) in arcs and (v,u) in arcs for u in a for v in b)]
    assert all(not ((a|b)&forced) for a,b in residual)
    volume = F(1)
    print("n",n,"critical",len(sites),"clauses",len(clauses),"pairs",len(pairs),
          "remaining clauses",len(residual))
    for group,local in split_components(residual):
        exact = component_probability(group,local)
        print("component", *sorted(group), "probability", exact)
        volume *= exact
    pair_factor = prod(F(u+v,v) for u,v in pairs)
    print("residual",volume,"pair factor",pair_factor,"constant",volume*pair_factor)
    print("codimension",len(pairs),"dimension",n-len(pairs))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    path = Path(__file__).resolve().parent.parent/"verification/runner/tight-58-to-62.json"
    seeds = json.loads(path.read_text())["cases"]
    assert [s["n"] for s in seeds]==list(range(58,63))
    for seed,count in zip(seeds,(20,8,21,9,7)):
        verify(seed,count)
