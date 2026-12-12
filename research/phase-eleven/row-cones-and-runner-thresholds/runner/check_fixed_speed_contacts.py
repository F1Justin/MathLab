"""Exact rephasing minima and moving-contact radii for the five affine seeds."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

from check_prime_grid_witnesses import circle_distance, threshold_points


# n, number of contacts, number of grid indices, number of occupied residues,
# minimum noncontact slack, unrestricted and small rephasing minima,
# best common moving-contact radius, number of eligible pairs.
ROWS = {
    58: (124, 96, 50, F(1,236), 25, 51, F(22,2183), 20),
    59: (60, 32, 16, F(1,120), 2, 17, F(47,4860), 8),
    60: (128, 100, 52, F(1,244), 26, 53, F(46,4697), 21),
    61: (82, 54, 27, F(1,124), 2, 28, F(49,5270), 9),
    62: (88, 60, 33, F(31,2016), 3, 28, F(52,5859), 7),
}

# For each speed, the replacement phase is the numerator divided by 2p.
PHASES = {
    58: {4:91, 10:95, 12:49, 16:29, 30:95, 38:13, 40:3, 42:27, 48:63,
         52:85, 54:15, 56:111, 58:99, 64:77, 76:49, 80:89, 84:75,
         86:47, 88:45, 90:89, 92:61, 94:25, 98:89, 114:87, 116:5},
    59: {60:60, 64:0},
    60: {4:7, 6:33, 26:19, 30:23, 34:65, 40:75, 42:25, 48:93, 52:15,
         56:93, 58:35, 64:49, 70:77, 76:39, 78:19, 80:93, 86:15, 88:99,
         90:55, 92:11, 102:13, 110:109, 112:9, 114:55, 118:107, 120:5},
    61: {62:62, 64:0},
    62: {42:42, 64:0, 84:42},
}


def grid_bound(n, speeds, grid):
    p = n+1
    residues = {k % p for k in grid}

    def arcs(v):
        # A strict window has length four in scaled positions modulo 2p.
        return {frozenset(k for k in grid if (v*k-i) % (2*p) < 4)
                for i in range(2*p)}

    capacities = {v: max(map(len, arcs(v))) for v in speeds}
    if n in (58,60):
        assert {v for v in speeds if v%2} == {3,9}
        assert all(v % p != 0 for v in speeds)

        def complete(a):
            return len(residues - {k % p for k in grid-a})

        first, second = arcs(3), arcs(9)
        assert max(map(complete, first)) == max(map(complete, second)) == 2
        assert max(complete(a|b) for a,b in product(first, second)) == 4
        return (len(residues)+1)//2
    if n in (59,61):
        assert {v for v,c in capacities.items() if c == len(grid)} == {p}
        # One such speed cannot hit both an odd grid point and all off-grid points.
        assert all(k%2 for k in grid)
        assert circle_distance(F(p,64)-F(1,2)) >= F(2,p)
        return 2
    assert n == 62
    pairs = {(u,v) for u in speeds for v in speeds
             if u < v and capacities[u]+capacities[v] >= len(grid)}
    assert pairs == {(42,84)} and max(capacities.values()) < len(grid)
    return 3


def small_witness(contacts, residue_set):
    # Consume all three-residue options and assign remaining residues to
    # distinct even speeds by augmenting paths. Speed 64 takes the odd /64 sites.
    solution = {64:1}
    left = set(residue_set)
    for (v,sign), sites in contacts.items():
        if len(sites)>1:
            assert not v%2 and v not in solution and sites <= left
            left -= sites
            solution[v] = sign
    assigned = {}

    def match(k, used):
        for (v,sign), sites in contacts.items():
            if v%2 or v in solution or v in used or k not in sites:
                continue
            used.add(v)
            if v not in assigned or match(assigned[v][0], used):
                assigned[v] = (k,sign)
                return True
        return False

    for k in sorted(left):
        assert match(k, set())
    solution.update({v:sign for v,(_,sign) in assigned.items()})
    return solution


def verify(seed):
    n = seed["n"]
    p = n+1
    d = F(1,p)
    phases = {v:F(x) for v,x in seed["runners"]}
    assert len(seed["runners"]) == len(phases) == n
    times = threshold_points(list(phases.items()), p)
    grid = {int(2*p*t) for t in times if (2*p*t).denominator == 1}
    residues = {k%p for k in grid}
    outside = times - {F(k,2*p) for k in grid}
    assert outside == {F(j,64) for j in range(1,64,2) if j not in (5,9,23,27)}
    total, size, classes, slack, free, tiny, radius, count = ROWS[n]
    assert (len(times),len(grid),len(residues)) == (total,size,classes)
    assert grid_bound(n, phases.keys(), grid) == free
    trial = {v:F(i,2*p) for v,i in PHASES[n].items()}
    assert len(trial) == free and all((phases[v]-x)%1 for v,x in trial.items())
    assert all(any(circle_distance(t*v+x) < d for v,x in trial.items()) for t in times)

    contacts = {(v,sign):set() for v in phases for sign in (-1,1)}
    best = {}
    minimum = F(1)
    for t in sorted(times):
        delta = {v:(t*v+x+F(1,2))%1-F(1,2) for v,x in phases.items()}
        assert min(map(abs,delta.values())) == d
        hit = {v:u for v,u in delta.items() if abs(u)==d}
        larger = {v:abs(u)-d for v,u in delta.items() if abs(u)>d}
        minimum = min(minimum, min(larger.values()))
        if t in outside:
            assert hit == {64:-d,128:d}
        else:
            for v,u in hit.items():
                contacts[v, -1 if u>0 else 1].add(int(2*p*t)%p)
        if len(hit) == 2:
            end, = (v for v,u in hit.items() if u==d)
            start, = (v for v,u in hit.items() if u==-d)
            fast = max(end,start)
            eta, rival = min((a*fast/(fast+v),v) for v,a in larger.items())
            key = end,start
            best[key] = max((eta,t,rival), best.get(key,(0,0,0)))

    assert minimum == slack and slack <= d
    assert not contacts[64,1] and not contacts[128,-1]
    multi = {v*sign:len(s) for (v,sign),s in contacts.items() if len(s)>1}
    assert multi == ({12:3,24:3,48:3} if n==62 else {})
    assert classes+1-sum(x-1 for x in multi.values()) == tiny
    witness = small_witness(contacts, residues)
    assert len(witness) == tiny
    assert all(any(((v*t+phases[v]+d*sign)%1)==0 for v,sign in witness.items())
               for t in times)
    assert all(any(circle_distance(v*t+phases[v]+slack*sign) < d
                   for v,sign in witness.items()) for t in times)
    pairs = [(min(a[0],best[v,u][0]),u,v,a,best[v,u])
             for (u,v),a in best.items() if u<v and (v,u) in best]
    assert len(pairs) == count
    win,u,v,a,b = max(pairs)
    assert win == radius and d+3*win < F(1,2)
    print("n",n,"contacts",total,"grid",size,"classes",classes,
          "free",free,"small",tiny,"slack",slack)
    print("signed speeds", *sorted(v*sign for v,sign in witness.items()))
    print("pairs",count,"best radius",win,"speeds",u,v,
          "slow ends",a[1],"fast ends",b[1],"rivals",a[2],b[2])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    path = Path(__file__).resolve().parent.parent/"verification/runner/tight-58-to-62.json"
    seeds = json.loads(path.read_text())["cases"]
    assert [s["n"] for s in seeds] == list(ROWS)
    for case in seeds:
        verify(case)
