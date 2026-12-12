"""Check common local laws and directed terminal bounds on the 1693-point seed."""

import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path
from runpy import run_path
import sys


HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True

# Row order is fixed by verify-disconnected-triple-terminals.py and the four
# additional archives, in the order given in load_seed below.
WEIGHTS = (
    "0000000000000000000000000000000000000001000000000000000000000000000000000000000000"
    "0000000000000000000001000000000000000000000000000000000000000000000002000000000000"
    "0000000100000000000000300200000000000000000000100000030000000000000000000010000000"
    "0000000000000000000000003000000000000000000000000100000000000000000000000000000030"
    "0000000000000000000100000002010000002000000000000202000003000000052300000000000004"
    "0000000000000000000000000000000100000000000000000000000000000010000100000300000000"
    "0000000000000000000000000000000000000000000000000000000000000300000000200000000300"
    "0000000000000000000000000000001000000010000000000000000000000000000030000000000400"
    "0100000000000000000000000010010000000000000201000000000000000000000000000000000000"
    "0000000000000000100000010000000000000000000000000000000000002400163022023616100465"
    "0464106222011210105010011372001000321203440810303200020120202235000402220150011305"
    "1022052021710140056003003711002003401140101021021132000010830334112320220002172100"
)
TABLES = {
    4: (76070, (
        (37192, "0101232404133242"),
        (3479, "0102231440303241"),
        (8508, "0101232410133424"),
        (7171, "0102231404031324"),
        (11304, "0101232401034342"),
        (8416, "0101232414303242"),
    )),
    5: (60856, (
        (2810, "0101223401421300324114323"),
        (12610, "0101223201043241201234234"),
        (47, "0123423401401231234034012"),
        (18269, "0101223234404011212334340"),
        (2355, "0101223401423430120143423"),
        (24765, "0101223203014142020113434"),
    )),
}


def check_fields(source):
    base = run_path(str(source / "verify-two-field-colour-law.py"))
    for shape in (base["WHEEL"], base["TRIANGLE"]):
        distributions = []
        for m, (denominator, table) in TABLES.items():
            assert sum(w for w, _ in table) == denominator
            total = 12*m*m*denominator
            histogram = Counter()
            for w, word in table:
                assert w > 0 and len(word) == m*m and set(word) <= set("01234")

                def at(x, y):
                    return word[(x % m)*m + y % m]

                for positions in base["images"](shape):
                    for x in range(m):
                        for y in range(m):
                            for u, v in base["orbit"](m, (1, 0)):
                                assert at(x, y) != at(x+u, y+v)
                            key = base["partition"](at(x+u, y+v) for u, v in positions)
                            histogram[key] += w
            assert sum(histogram.values()) == total
            for i, (x, y) in enumerate(shape):
                for j, (u, v) in enumerate(shape[:i]):
                    k = base["norm"](x-u, y-v)
                    hits = sum(c for key, c in histogram.items() if key[i] == key[j])
                    assert 40*hits == {1: 0, 3: 9, 4: 12}[k]*total
            distributions.append((total, histogram))
        (d4, h4), (d5, h5) = distributions
        assert h4.keys() == h5.keys()
        assert all(h4[k]*d5 == h5[k]*d4 for k in h4)
        print("shape", len(shape), "partitions", len(h4), "weights", d4, d5)


def union(masks):
    result = 0
    for m in masks:
        result |= m
    return result


def load_seed(source, inputs):
    sys.path.insert(0, str(source.resolve()))
    verifier = run_path(str(source / "verify-disconnected-triple-terminals.py"))
    helper = run_path(str(source / "verify-reduced-terminal-distances.py"))
    seed, extension, old = helper["seed"], helper["extension"], helper["old"]
    unpack, pack = helper["unpack"], extension.packed
    with gzip.open(source / "seed-amalgam-colourings.json.gz", "rt") as f:
        placement = next(row["placements"] for row in json.load(f)["amalgams"]
                         if row["points"] == 1693)
    points = seed.point_set(seed.read_seeds(inputs), 3, placement)
    edges = seed.edge_set(points, 3, 2)
    sites = {pack(p): i for i, p in enumerate(points)}
    unit = set(extension.all_steps())
    a = seed.difference(seed.power(14), seed.power(28))
    sqrt3 = {pack(seed.multiply(a, unpack(s))) for s in unit}
    diameters = set(old["double_new"].added.length_two_directions())
    assert (len(sites), len(edges), len(unit), len(sqrt3), len(diameters)) == (
        1693, 10182, 294, 294, 882)
    for k, directions in ((1, unit), (3, sqrt3), (4, diameters)):
        assert all(seed.squared_modulus(unpack(s)) == (k*343**2,)+seed.ZERO[1:]
                   for s in directions)

    more = [source / f"disconnected-{name}-colourings.json.gz"
            for name in ("extra", "one-edge", "third", "fourth")]
    bank = verifier["read_bank"](source, old, more)
    assert len(bank) == len(WEIGHTS) == 984
    assert sum(map(int, WEIGHTS)) == 400 and len(WEIGHTS)-WEIGHTS.count("0") == 159
    assert all(len(c) == 1693 and set(c) <= set("01234") for c in bank)
    assert all(c[u] != c[v] for c in bank for u, v in edges)
    masks = old["double_new"].old_color_masks(points, edges, bank)
    full = (1 << len(bank))-1

    def equality_masks(directions):
        pairs = sorted((i, sites[x+s]) for x, i in sites.items() for s in directions
                       if x+s in sites and i < sites[x+s])
        return [union(a & b for a, b in zip(masks[i], masks[j])) for i, j in pairs]

    short = equality_masks(sqrt3)
    long = equality_masks(diameters)
    assert (len(short), len(long)) == (454, 237)

    contacts = defaultdict(list)
    for y, i in sites.items():
        for s in unit:
            if y+s not in sites:
                contacts[y+s].append(i)
    eligible = []
    for x in sorted(x for x in contacts if len(contacts[x]) >= 5):
        possible = union(full ^ union(masks[i][k] for i in contacts[x]) for k in range(5))
        assert possible
        eligible.append(possible)
    assert len(eligible) == 2744
    return short, long, eligible, full


def check_seed(short, long, eligible, full):
    weights = list(map(int, WEIGHTS))
    levels = [sum(((w >> j) & 1) << i for i, w in enumerate(weights))
              for j in range(max(weights).bit_length())]
    # Each target is a lower bound: equal on a short pair, unequal on a long pair.
    events = short + [full ^ s for s in long]
    terms = [[event & m for m in levels] for event in events]

    def mass(mask):
        total = sum((mask & v).bit_count() << i for i, v in enumerate(levels))
        counts = [sum((mask & v).bit_count() << i for i, v in enumerate(row))
                  for row in terms]
        return total, counts

    def worst(counts):
        a = min(range(len(short)), key=counts.__getitem__)
        b = min(range(len(short), len(events)), key=counts.__getitem__)
        return a, b

    total, counts = mass(full)
    a, b = worst(counts)
    assert (total, counts[a], total-counts[b]) == (400, 102, 97)
    print("base weight", total, "minimum short", counts[a], "maximum long", total-counts[b])

    def add_restrictions(mask):
        n, hits = mass(mask)
        assert n > 0
        n *= 10**9
        hits = [h*10**9 for h in hits]
        for iteration in range(81):
            a, b = worst(hits)
            low, high = 9*n-40*hits[a], 28*n-40*hits[b]
            if max(low, high) <= 0:
                return iteration
            if iteration == 80:
                return None
            i, target, deficit = (a, 9, low) if low > high else (b, 28, high)
            # Add a positive integer multiple of the original distribution
            # restricted to allowed rows satisfying the most deficient event.
            m, extra = mass(mask & events[i])
            if m == 0:
                return None
            need = deficit + n*(40-target)//200
            factor = 1 + need//((40-target)*m)
            assert factor > 0
            n += factor*m
            hits = [h+factor*e for h, e in zip(hits, extra)]

    index = [[i for i in range(len(weights)) if (s >> i) & 1] for s in short+long]

    def rescale(mask):
        w = [(40*v+1)*100000 if (mask >> i) & 1 else 0 for i, v in enumerate(weights)]
        for iteration in range(100):
            total = sum(w)
            changes = 0
            for i, row in enumerate(index):
                same = sum(map(w.__getitem__, row))
                is_short = i < len(short)
                target = 9 if is_short else 12
                if (40*same >= target*total if is_short else 40*same <= target*total):
                    continue
                aim = 100*target + (1 if is_short else -1)
                num, den = aim*(total-same), (4000-aim)*same
                assert den > 0
                for j in row:
                    z = w[j]*num//den
                    total += z-w[j]
                    w[j] = z
                changes += 1
            if not changes:
                assert sum(w) == total > 0
                assert all(v >= 0 and (v == 0 or (mask >> i) & 1) for i, v in enumerate(w))
                assert all(40*sum(map(w.__getitem__, r)) >= 9*total for r in index[:len(short)])
                assert all(40*sum(map(w.__getitem__, r)) <= 12*total for r in index[len(short):])
                return iteration
            if total > 10**13:
                w = [v*10**11//total for v in w]
        raise AssertionError("No verified distribution for this added point")

    first, second = [], []
    for mask in eligible:
        steps = add_restrictions(mask)
        if steps is None:
            second.append(rescale(mask))
        else:
            first.append(steps)
    print("eligible", len(eligible), "additive", len(first), "max steps", max(first, default=0),
          "rescaled", len(second), "max sweeps", max(second, default=0))


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--source", type=Path, default=HERE)
    parser.add_argument("--fields", type=Path, default=HERE)
    args = parser.parse_args()
    check_fields(args.fields)
    check_seed(*load_seed(args.source, args.inputs))


if __name__ == "__main__":
    main()
