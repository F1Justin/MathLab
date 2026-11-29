"""Exact searches over all proper six-character fibres and all 49 translates of O."""
from itertools import islice, product
from math import gcd, prod
import numpy as np

from heptagon import build, coordinates, phi


def rows_mod(rows, p):
    return np.array([[int(a.p)*pow(int(a.q), -1, p) % p for a in row] for row in rows],
                    dtype=np.int16)


def zero_masks(rows, p):
    maps = np.empty((p**12, 12), dtype=np.int16)
    serial = np.arange(p**12, dtype=np.int32)
    for j in range(12):
        maps[:, j] = serial % p
        serial //= p
    zeros = np.empty(len(maps), dtype=np.uint64)
    for start in range(0, len(maps), 32768):
        end = min(start+32768, len(maps))
        bits = (maps[start:end] @ rows.T) % p == 0
        zeros[start:end] = np.packbits(bits, axis=1, bitorder='little').view('<u8')[:, 0]
    return maps, zeros


def six_representatives(rows):
    binary, zero2 = zero_masks(rows, 2)
    ternary, zero3 = zero_masks(rows, 3)
    proper = set()
    for w, mask in zip(binary, zero2):
        for v in ternary[(mask & zero3) == 0]:
            proper.add(tuple(((3*w+4*v) % 6).tolist()))
    assert len(proper) == 8568
    coefficients = [int(phi.nth(i)) for i in range(12)]
    reps, sizes = [], []
    while proper:
        w = min(proper)
        sequence = list(w)
        for k in range(12, 42):
            sequence.append(-sum(a*b for a,b in zip(coefficients, sequence[k-12:k])) % 6)
        orbit = {tuple(sequence[(a*i+s) % 42] for i in range(12))
                 for a in range(42) if gcd(a, 42) == 1 for s in range(42)}
        assert orbit <= proper
        reps.append(w)
        sizes.append(len(orbit))
        proper -= orbit
    assert sorted(sizes) == [252]*2+[504]*16
    return reps


def normalized_profile(h):
    return min(tuple(c*(h[(t+s) % 6]-h[s]) % 5 for t in range(6))
               for s in range(6) for c in range(1, 5))


def check_six(rows, jumps, profiles):
    total = 0
    for h in profiles:
        allowed = [sorted(set(range(5)) - {(h[t]-h[(t+b) % 6]) % 5 for t in range(6)})
                   for b in range(6)]
        basis = [allowed[b] for b in jumps[:12]]
        total += prod(map(len, basis))
        lookup = np.zeros((6, 5), dtype=bool)
        for b, residues in enumerate(allowed):
            lookup[b, residues] = True
        order = sorted(range(12, len(rows)), key=lambda i: len(allowed[jumps[i]]))
        candidates = product(*basis)
        while chunk := list(islice(candidates, 65536)):
            maps = np.array(chunk, dtype=np.int16)
            for i in range(0, len(order), 6):
                indices = order[i:i+6]
                values = (maps @ rows[indices].T) % 5
                maps = maps[lookup[jumps[indices], values].all(axis=1)]
                if not len(maps):
                    break
            assert not len(maps), (h, maps[0].tolist())
    return total


def potential_table():
    potentials = np.array([(0,)+h for h in product(range(5), repeat=6)], dtype=np.int32)
    masks = np.zeros(len(potentials), dtype=np.int32)
    for jump in (1, 2, 3):
        differences = (np.roll(potentials, -jump, axis=1)-potentials) % 5
        masks |= np.bitwise_or.reduce(1 << (5*(jump-1)+differences), axis=1)
    allowed = np.zeros(1 << 15, dtype=bool)
    allowed[masks] = True
    for bit in range(15):
        halves = allowed.reshape(-1, 2, 1 << bit)
        halves[:, 1, :] |= halves[:, 0, :]
    return allowed


def check_translates(rows, scaled):
    allowed = potential_table()
    axes = []
    for i, value in enumerate((5, 3), start=1):
        shifts = np.array([sum(v*pow(value, k, 7) for k,v in enumerate(step)) % 7
                           for step in scaled], dtype=np.int32)
        assert set(np.flatnonzero(shifts)) == set(range(21*i, 21*(i+1)))
        jumps = shifts[21*i:21*(i+1)]
        signs = np.where(jumps > 3, -1, 1)
        jumps = (signs*jumps) % 7
        axes.append((5*(jumps-1), signs[:, None]*rows[21*i:21*(i+1)]))
    counts = np.zeros(4, dtype=np.int64)
    suffix = np.array(list(product(range(1,5), repeat=8)), dtype=np.int16)
    for prefix in product(range(1,5), repeat=3):
        maps = np.empty((len(suffix), 12), dtype=np.int16)
        maps[:, :4] = (1, *prefix)
        maps[:, 4:] = suffix
        maps = maps[np.all((maps @ rows[:21].T) % 5 != 0, axis=1)]
        feasible = []
        for offsets, axis in axes:
            bits = offsets + (-maps @ axis.T) % 5
            forbidden = np.bitwise_or.reduce(1 << bits, axis=1)
            feasible.append(allowed[((1 << 15)-1) ^ forbidden])
        counts += [len(maps), feasible[0].sum(), feasible[1].sum(),
                   np.count_nonzero(feasible[0] & feasible[1])]
    assert counts[0] == 358071 and counts[3] == 0
    print('49 translates, good on U, each axis, both axes:', *counts, flush=True)


if __name__ == '__main__':
    _, units, scaled = build()
    rational = [coordinates(f) for orbit in units for f in orbit[:21]]
    rows = rows_mod(rational, 5)
    assert np.array_equal(rows[:12], np.eye(12))
    indices = [42*j+k for j in range(3) for k in range(21)]
    check_translates(rows, [scaled[i] for i in indices])
    rows6 = rows_mod(rational, 6)
    reps = six_representatives(rows6)
    profiles = sorted({normalized_profile((0,)+h) for h in product(range(5), repeat=5)})
    assert len(profiles) == 138 and profiles[0] == (0,)*6
    total = sum(check_six(rows, (rows6 @ w) % 6, profiles if i == 0 else profiles[1:])
                for i,w in enumerate(reps))
    assert total == 94663216
    print('8568 proper six-characters, 18 symmetry orbits,', total, 'basis tuples, no five-colouring')
