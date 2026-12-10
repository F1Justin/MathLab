"""Verify the five-way averaged refinement on the three-plateau example."""
from fractions import Fraction as Q
import json


def scores(values, mesh):
    count = len(values)
    return {
        k: sum((values[i]*(1-values[i-k]) for i in range(count) if 0 <= i-k < count), Q(0))/mesh
        for k in range(-count, count+1)
    }


def main():
    mesh = 5
    p = (1,-2,1,0,0)
    q = (0,-25,50,-25,0)
    radical = (2,-3,2,-3,2)
    step = Q(1,10000)
    coarse = [Q(x,3) for x in (0,2,2,3,2,0)]
    base = {1:p, 2:q, 4:tuple(-2*a+3*b for a,b in zip(p,q))}
    refined = []
    for i, value in enumerate(coarse):
        direction = (tuple(x+100*y for x,y in zip(base[i],radical))
                     if i in base else (0,)*mesh)
        assert sum(direction)==0
        assert sum(j*x for j,x in enumerate(direction))==0
        block = [value+step*x for x in direction]
        assert all(0 <= x <= 1 for x in block)
        refined.extend(block)
    before = scores(coarse,1)
    after = scores(refined,mesh)
    peak = max(before.values())
    active = [k for k,v in before.items() if v==peak]
    plateaus = [k for k in active if k+1 in active]
    for k in active:
        assert after[mesh*k] < peak
    for k in plateaus:
        area = sum((after[mesh*k+j]+after[mesh*k+j+1])/2 for j in range(mesh))/mesh
        assert peak-area == step**2
    print(json.dumps({"active_lags": active, "active_plateaus": plateaus,
                      "decrement_per_plateau": str(step**2),
                      "coarse_peak": str(peak), "refined_peak": str(max(after.values()))}))


if __name__ == "__main__":
    main()
