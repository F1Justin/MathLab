"""Check the sharp-mesh construction on a profile with three active plateaus."""

from fractions import Fraction as Q
from math import comb
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "phase-eleven/wide-board-interlacing/overlap"))
from check_plateau_averages import scores


def moment(wave, order):
    mesh = len(wave)
    return sum(x * Q((i+1)**(order+1)-i**(order+1), (order+1)*mesh**(order+1))
               for i, x in enumerate(wave))


def pairing(p, q):
    return sum(x*(sum(q[:i])+q[i]/2) for i, x in enumerate(p))/len(p)**2


def run(order):
    r = order + 1
    mesh = order + 3
    p = tuple(Q((-1)**i*comb(r, i)) for i in range(r+1)) + (Q(0),)
    q = (Q(0),) + p[:-1]
    cross = pairing(p, q)
    assert cross == Q(-comb(2*r, r+1), 2*r*mesh**2)
    q = tuple(x/cross for x in q)
    base = [Q(x, 3) for x in (0, 2, 2, 3, 2, 0)]
    free = {i for i, x in enumerate(base) if 0 < x < 1}
    waves = {i: tuple(256*Q(4)**(-i)*x+Q(4)**i/256*y for x, y in zip(p, q))
             for i in free}
    assert all(moment(wave, j) == 0 for wave in waves.values() for j in range(order+1))
    assert all(sum(a*b for a, b in zip(x, y)) > 0 for x in waves.values() for y in waves.values())
    scale = Q(1, 100000)
    refined = [value+scale*x for i, value in enumerate(base)
               for x in waves.get(i, (Q(0),)*mesh)]
    assert all(0 <= x <= 1 for x in refined)
    before, after = scores(base, 1), scores(refined, mesh)
    peak = max(before.values())
    active = [k for k, value in before.items() if value == peak]
    assert all(after[mesh*k] < peak for k in active)
    changes = {}
    for k in active:
        if k+1 not in active:
            continue
        average = sum((after[mesh*k+j]+after[mesh*k+j+1])/2 for j in range(mesh))/mesh
        target = sum(pairing(waves[i], waves[j]) * (int(i-j == k)-int(i-j == k+1))
                     for i in free for j in free)
        assert peak-average == scale**2*target > 0
        changes[k] = str(peak-average)
    assert len(changes) == 3
    print(json.dumps({"moments_through": order, "mesh": mesh, "active_integers": active,
                      "plateau_decreases": changes, "old_peak": str(peak),
                      "refined_peak": str(max(after.values()))}), flush=True)


if __name__ == "__main__":
    for d in (1, 2, 3, 7):
        run(d)
