"""Check the remaining mixed lengths in two-point extensions of the seven-gon seed."""

import argparse
from collections import Counter, defaultdict
from functools import cache
import gzip
import json
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import sys
from time import perf_counter


sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
old = run_path(str(HERE / "verify-old-pair-double-extensions.py"))
seed, extension = old["seed"], old["extension"]
pack = extension.packed
three_points = old["double_new"].three_points
power, multiply, subtract, square = seed.power, seed.multiply, seed.difference, seed.squared_modulus
ZERO = seed.ZERO
CONJUGATES = tuple(k for k in range(1, 42) if gcd(42, k) == 1)
SCALE = 343


@cache
def galois(row, k):
    return tuple(sum(a * power(k*i)[j] for i, a in enumerate(row)) for j in range(12))


def galois_product(row, indices):
    value = power(0)
    for k in indices:
        value = multiply(value, galois(row, k))
    return value


def divide(row, value):
    assert all(x % value == 0 for x in row)
    return tuple(x//value for x in row)


def scale(row, value):
    return tuple(x*value for x in row)


def valuation_representatives(row, norm):
    if norm in (7**3, 7**6):
        return (row,), 3 if norm == 7**3 else 6
    if norm in (7*337, 7*421):
        return (row, galois(row, -1)), 1
    assert norm == 7*43**2
    roots = [k for k in CONJUGATES
             if sum(x*pow(3, k*i, 43) for i, x in enumerate(row)) % 43 == 0]
    assert len(roots) == 2 and all((-k) % 42 not in roots for k in roots)
    beta = (1, -1, 0, 1) + ZERO[4:]
    assert sum(x*pow(3, 31*i, 43) for i, x in enumerate(beta)) % 43 == 0
    assert galois_product(beta, CONJUGATES) == (43,) + ZERO[1:]
    reps = [row]
    for k in roots:
        beta_k = galois(beta, 31*pow(k, -1, 42) % 42)
        ratio = multiply(galois_product(beta_k, CONJUGATES[1:]), galois(beta_k, -1))
        reps += [divide(multiply(r, ratio), 43) for r in reps]
    return reps, 1


def distance_steps():
    for prime in (43, 337, 421):
        assert prime % 42 == 1 and all(prime % d for d in range(2, isqrt(prime)+1))
    assert pow(3, 42, 43) == 1 and all(pow(3, 42//p, 43) != 1 for p in (2, 3, 7))
    eta = tuple(sum(power(6*j)[i] for j in (1, 2, 4)) for i in range(12))
    conjugate = galois(eta, -1)
    assert multiply(eta, conjugate) == (2,) + ZERO[1:]
    factors = ((2,) + ZERO[1:], multiply(eta, eta), multiply(conjugate, conjugate))
    residues = {subtract(power(14+6*j), a) for j in range(7) for a in factors}
    distances = {square(c) for c in residues}
    assert len(distances) == len(residues) == 21
    assert power(0) not in distances
    delta = {k: seed.delta_power_numerator(k) for k in range(-9, 10)}
    pi3 = seed.power_of_pi(3)
    by_distance = defaultdict(set)
    measured_norms = Counter()
    for row in sorted(residues):
        norm = galois_product(row, CONJUGATES)
        assert norm[1:] == ZERO[1:]
        measured_norms[norm[0]] += 1
        reps, contribution7 = valuation_representatives(row, norm[0])
        for rep in reps:
            assert square(rep) == square(row)
            for k in range(-3-contribution7, 4+contribution7):
                value = multiply(rep, delta[k])
                if abs(k) <= 3:
                    value = scale(value, 7**(3-abs(k)))
                else:
                    denominator = 7**(abs(k)-3)
                    if any(t % denominator for t in value):
                        continue
                    value = divide(value, denominator)
                if any(t % SCALE for t in multiply(value, pi3)):
                    continue
                assert square(value) == scale(square(row), SCALE**2)
                by_distance[square(row)].update(multiply(value, power(j)) for j in range(42))
    assert measured_norms == {7**6: 1, 7**3: 2, 7*337: 6, 7*421: 6, 7*43**2: 6}
    directions = set.union(*by_distance.values())
    assert len(directions) == sum(map(len, by_distance.values())) == 17514
    print(f"Exact terminal displacements: {len(directions):,} over {len(by_distance)} squared distances.")
    return directions


def unpack(number):
    base = extension.RADIX
    entries = []
    for _ in range(12):
        number, digit = divmod(number + base//2, base)
        entries.append(digit - base//2)
    assert number == 0
    return tuple(entries)


def residue(row):
    return tuple(c % SCALE for c in row)


def minus_mod(a, b):
    return tuple((x-y) % SCALE for x, y in zip(a, b))


def distance_pairs(first, second, dir_by_residue, symmetric=False):
    result = []
    for cls, xs in first.items():
        for target, ys in second.items():
            if symmetric and cls > target:
                continue
            moves = dir_by_residue.get(minus_mod(target, cls), ())
            if not moves:
                continue
            same_class = cls == target and symmetric
            if len(ys) < len(moves):
                result.extend((x, y) for x in xs for y in ys
                              if (not same_class or x < y) and y-x in moves)
            else:
                if same_class:
                    moves = [d for d in moves if d > 0]
                result.extend((x, x+d) for x in xs for d in moves if x+d in ys)
    return result


def positions_by_residue(coordinates):
    groups = defaultdict(set)
    for point in coordinates:
        row = unpack(point)
        assert pack(row) == point
        groups[residue(row)].add(point)
    return groups


def union(masks):
    result = 0
    for mask in masks:
        result |= mask
    return result


def check_new_new(pairs, palettes):
    missing = [(x, y) for x, y in pairs
               if not three_points.pair_models(palettes[x], palettes[y])]
    assert not missing
    print(f"Verified unequal colouring for {len(pairs):,} double-new endpoint pairs.")


def check_old_new(pairs, old_points, palettes, neighbours, fourth, fifth, masks, bank_size):
    minima = three_points.inclusion_minima(palettes[x].nonempty for x in fifth)
    counts = [(w.bit_count(), w) for w in minima]
    other_than = {x: [union(m for j, m in enumerate(palettes[x].allowed) if j != i)
                      for i in range(5)] for x in fourth}
    missed_adjacent, missed_independent = [], []
    n_adjacent = n_independent = 0
    for old_point, x in pairs:
        index = old_points[old_point]
        separate = [a & ~b for a, b in zip(palettes[x].allowed, masks[index])]
        for y in neighbours[x]:
            n_adjacent += 1
            if not any(a & b for a, b in zip(separate, other_than[y])):
                missed_adjacent.append((old_point, x, y))
        if x not in fourth:
            continue
        n_independent += 1
        adequate = union(separate)
        upto = bank_size - adequate.bit_count()
        for size, w in counts:
            if size > upto:
                break
            if adequate & w:
                continue
            for y in fifth:
                if y != x and y not in neighbours[x] and not adequate & palettes[y].nonempty:
                    missed_independent.append((old_point, x, y))
            break
    assert (n_adjacent, n_independent) == (119699, 10482)
    assert not missed_adjacent and not missed_independent
    print(f"Old and new endpoints: {n_adjacent:,} adjacent attachment checks "
          f"and {n_independent:,} independent-attachment endpoint pairs.")


def check_old_old(pairs, old_points, palettes, neighbours, fourth, fifth, masks, full):
    required = set()
    for a, b in pairs:
        req = full ^ union(x & y for x, y in zip(masks[old_points[a]], masks[old_points[b]]))
        required.add(req)
    req_minima = three_points.inclusion_minima(required)
    adjacent = set()
    edges = 0
    for x in fourth:
        for y in neighbours[x]:
            if x < y:
                compatible = three_points.pair_models(palettes[x], palettes[y])
                adjacent.add(compatible)
                edges += 1
    assert edges == 18432
    adjacent_min = three_points.inclusion_minima(adjacent)
    attach_min = three_points.inclusion_minima(palettes[x].nonempty for x in fifth)
    assert (len(req_minima), len(adjacent_min), len(attach_min)) == (1153, 9934, 2077)
    for req in req_minima:
        upto = full.bit_count()-req.bit_count()
        for co in adjacent_min:
            if co.bit_count() > upto:
                break
            assert req & co
    excluded = [0] * full.bit_count()
    for i, aset in enumerate(attach_min):
        for j in range(len(excluded)):
            if not aset & (1 << j):
                excluded[j] |= 1 << i
    pool = (1 << len(attach_min))-1
    for req in req_minima:
        available = [req & aset for aset in attach_min]
        least = min(m.bit_count() for m in available)
        assert least > 0
        if 2*least > req.bit_count():
            continue
        above = pool
        for i, sub in enumerate(available):
            above ^= 1 << i
            if least + sub.bit_count() > req.bit_count():
                continue
            survivors = above
            while survivors and sub:
                bit = sub & -sub
                survivors &= excluded[bit.bit_length()-1]
                sub ^= bit
            assert not survivors
    print(f"Verified all {len(pairs):,} old endpoint pairs with every relevant "
          f"adjacent or nonadjacent attachment.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    time = perf_counter()
    directions = distance_steps()
    steps = set(extension.all_steps())
    assert len(steps) == 294 and not steps & {pack(p) for p in directions}
    with gzip.open(HERE / "seed-amalgam-colourings.json.gz", "rt") as file:
        placed = next(row["placements"] for row in json.load(file)["amalgams"] if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(args.inputs), 3, placed)
    old_points = {pack(p): i for i, p in enumerate(points)}
    contacts = defaultdict(list)
    for x, i in old_points.items():
        for s in steps:
            if x+s not in old_points:
                contacts[x+s].append(i)
    third = {x: row for x, row in contacts.items() if len(row) >= 3}
    fourth = {x for x, row in third.items() if len(row) >= 4}
    fifth = {x for x in fourth if len(third[x]) >= 5}
    assert (len(points), len(third), len(fourth), len(fifth)) == (1693, 11832, 5426, 2744)
    olds = positions_by_residue(old_points)
    new3 = positions_by_residue(third)
    new4 = positions_by_residue(fourth)
    by_residue = defaultdict(set)
    for row in directions:
        by_residue[residue(row)].add(pack(row))
    assert (len(olds), len(new3), len(new4), len(by_residue)) == (15, 122, 75, 685)
    oo = distance_pairs(olds, olds, by_residue, symmetric=True)
    on = distance_pairs(olds, new3, by_residue)
    nn = distance_pairs(new4, new4, by_residue, symmetric=True)
    assert (len(oo), len(on), len(nn)) == (1174, 21577, 17236)
    edges = seed.edge_set(points, 3, 2)
    assert len(edges) == 10182
    bank = old["read_bank"]()
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1
    palettes = {x: three_points.list_masks(row, masks, full) for x, row in third.items()}
    neighbours = {x: {x+s for s in steps if x+s in fourth} for x in third}
    check_new_new(nn, palettes)
    check_old_new(on, old_points, palettes, neighbours, fourth, fifth, masks, len(bank))
    check_old_old(oo, old_points, palettes, neighbours, fourth, fifth, masks, full)
    print(f"Finished in {perf_counter()-time:.2f}s.")


if __name__ == "__main__":
    main()
