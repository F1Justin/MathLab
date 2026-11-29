"""Reconstruct the heptagon directions over Q and check their colourings.

python heptagon.py [path/to/G449.k21] [--enumerate]
Requires SymPy. The optional independent F5 enumeration also requires NumPy.
"""
import argparse
from hashlib import sha256
from functools import cache
from itertools import combinations, product
from pathlib import Path

import sympy as sp

x = sp.symbols("x")
phi = sp.Poly(sp.cyclotomic_poly(42, x), x, domain=sp.QQ)


def reduced(f):
    return sp.Poly(f, x, domain=sp.QQ).rem(phi).as_expr()


def inverse(f):
    return sp.Poly(f, x, domain=sp.QQ).invert(phi).as_expr()


@cache
def power(k):
    return reduced(x**(k % 42))


def coordinates(f):
    poly = sp.Poly(f, x, domain=sp.QQ)
    return tuple(poly.nth(i) for i in range(12))


def integral(f):
    vec = coordinates(f)
    assert all(c.q == 1 for c in vec)
    return tuple(map(int, vec))


def conjugate(f):
    return sum(c*power(-i) for i,c in enumerate(coordinates(f))).expand()


def build():
    pi7 = 1 - power(6)
    p = inverse(power(24) - power(-24))
    q = reduced(power(14) * inverse(power(6) - power(-6)))
    r = reduced(power(28) * inverse(power(12) - power(-12)))
    d = reduced(q-p)
    dc = inverse(d)
    assert dc == conjugate(d)
    turns = [power(i) for i in range(42)]
    units = [[reduced(f*t) for t in turns] for f in (1, d, dc)]
    assert len(set().union(*units)) == 126
    # Reconstruct all 21 seed points and all of their directed unit edges.
    vertices = [reduced(f*t) for f in (p, q, r) for t in turns[::6]]
    differences = {reduced(a-b) for a in vertices for b in vertices if a != b}
    seed_arcs = {v for v in differences if reduced(v*conjugate(v)) == 1}
    assert seed_arcs == set(units[0]+units[1])
    scaled = [integral(reduced(pi7*v)) for orbit in units for v in orbit]
    w6 = (4,0,4,1,4,4,0,2,0,3,0,2)
    w28 = (-11,2,9,-3,-10,2,9,-13,18,2,-2,15)
    residues = lambda w, n: {sum(a*b for a,b in zip(w,v)) % n for v in scaled}
    assert residues(w6, 6) == set(range(1,6))
    circle = residues(w28, 28)
    assert min(circle) == 5 and max(circle) == 23
    print("84 seed arcs, 126 reflected directions, proper Z/6 and (28,5) colourings")
    return pi7, units, scaled


def check_g449(path, pi7, scaled):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == "58a45c4e653ff63e0218e1dec988e0a532905969dda3fc7bf84a3c83874a3848"
    header, *rows = data.decode().splitlines()
    assert header == "K21 42 12 49 449" and len(rows) == 449
    columns = [integral(reduced(pi7*x**i)) for i in range(12)]
    vertices = []
    for row in rows:
        *point, colour = map(int, row.split())
        assert len(point) == 12 and 0 <= colour <= 4
        num = [sum(a*v[i] for a,v in zip(point,columns)) for i in range(12)]
        assert all(n % 49 == 0 for n in num)
        vertices.append((tuple(n//49 for n in num), colour))
    assert len({a for a,c in vertices}) == len(vertices)
    steps = set(scaled)
    used = set()
    edges = 0
    for (a, ca), (b, cb) in combinations(vertices, 2):
        delta = tuple(u-v for u,v in zip(a,b))
        if delta in steps:
            assert ca != cb
            used.update((delta, tuple(-u for u in delta)))
            edges += 1
    assert edges == 2198 and used == set(scaled[:84]+scaled[84::3])
    print(f"G449 embeds in M1: {edges} edges, {len(used)} oriented directions, proper published 5-colouring")


def independent_enumeration(units):
    import numpy as np

    def mod5(c):
        return int(c.p)*pow(int(c.q), -1, 5) % 5

    matrices = [np.array([[mod5(c) for c in coordinates(f)] for f in orbit[:21]],
                         dtype=np.int16).T for orbit in units]
    suffix = np.array(list(product(range(1,5), repeat=8)), dtype=np.int16)
    totals = [0,0,0]
    bad_sets = np.zeros(1 << 21, dtype=np.int32)
    example = None
    for head in product(range(1,5), repeat=3):
        maps = np.empty((len(suffix),12), dtype=np.int16)
        maps[:,:4] = (1,*head)
        maps[:,4:] = suffix
        for i, matrix in enumerate(matrices):
            zero = (maps @ matrix) % 5 == 0
            if i == 2:
                bits = zero @ (1 << np.arange(21))
                np.add.at(bad_sets,bits,1)
                actual = maps[~np.any(zero[:,::3],axis=1)]
                if len(actual) and example is None:
                    example = actual[0].tolist()
            maps = maps[~np.any(zero, axis=1)]
            totals[i] += len(maps)
    assert totals == [358071,1890,0]
    print("Normalized five-colour characters:", *totals)
    for k in range(21):
        blocks = bad_sets.reshape(-1, 2, 1 << k)
        blocks[:,1,:] += blocks[:,0,:]
    full = (1 << 21)-1
    graph = sum(1 << k for k in range(0,21,3))
    assert bad_sets[full ^ graph] == 420
    obstructions = [full ^ int(missing) for missing in np.flatnonzero(bad_sets == 0)]
    minimum = min(mask.bit_count() for mask in obstructions)
    smallest = [mask for mask in obstructions if mask.bit_count() == minimum]
    expected = {sum(1 << k for k in range(21) if k%7 not in omitted)
                for omitted in combinations(range(7),2)}
    assert minimum == 15 and set(smallest) == expected
    print("G449-direction witness on the unscaled rational coordinates:", example)
    print(f"Minimum reflected pairs blocking every character: {minimum}, attained by {len(smallest)} subsets")


def quotient_spectrum(units):
    """Diagonalize both residue-field Cayley graphs using every F5-additive character."""
    import numpy as np

    factors = sp.Poly(phi.as_expr(), x, modulus=5).factor_list()[1]
    assert len(factors) == 2 and all(p.degree() == 6 and e == 1 for p,e in factors)
    characters = np.array(list(product(range(5),repeat=6)), dtype=np.int16)[1:]
    for p,_ in factors:
        steps = []
        for orbit in units:
            for f in orbit:
                coeff = [int(c.p)*pow(int(c.q),-1,5) % 5 for c in coordinates(f)]
                poly = sp.Poly.from_list(coeff[::-1],x,modulus=5).rem(p)
                steps.append(tuple(int(poly.nth(i)) % 5 for i in range(6)))
        assert len(set(steps)) == 126 and (0,)*6 not in steps
        gaps = characters @ np.array(steps, dtype=np.int16).T % 5
        count = [(gaps==i).sum(axis=1) for i in range(5)]
        assert np.all(count[1] == count[4]) and np.all(count[2] == count[3])
        # Eigenvalue (A+B sqrt(5))/2. Compare with -9-5 sqrt(5) by squaring integers.
        aa = 2*count[0]-count[1]-count[2] + 18
        bb = count[1]-count[2] + 10
        nonnegative = ((aa>=0)&(bb>=0)) | ((aa>=0)&(aa*aa>=5*bb*bb)) | ((bb>=0)&(5*bb*bb>=aa*aa))
        assert np.all(nonnegative) and np.any((aa==0)&(bb==0))
    print("Both degree-six prime quotients: least eigenvalue -9-5 sqrt(5), chromatic number at least 8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("g449", nargs="?", type=Path)
    parser.add_argument("--enumerate", action="store_true")
    args = parser.parse_args()
    pi7, units, scaled = build()
    if args.g449:
        check_g449(args.g449, pi7, scaled)
    if args.enumerate:
        independent_enumeration(units)
        quotient_spectrum(units)
