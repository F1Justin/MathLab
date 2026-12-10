"""Compute independence numbers of every rank-four norm-one quotient."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
FIELD_SIZE = 27
GROUP_SIZE = FIELD_SIZE ** 2
QUOTIENT_SIZE = 81
SEVEN_KERNEL = (0, 30, 60, 82, 112, 142, 164, 194, 224)
SEVEN_COLOURS = ("012134506546062321462354506513062324065321143413654201032354"
                 "506413150206243465650")


def pack(x, y):
    return x + FIELD_SIZE * y


def coordinates():
    return [(x, y) for y, x in product(range(FIELD_SIZE), repeat=2)]


class NormOneQuotients:
    def __init__(self):
        field = run_path(str(HERE / "check_ternary_rank_three.py"))
        add, mul, neg = field["add"], field["mul"], field["neg"]
        xy = coordinates()
        self.sum = [[pack(add(x, a), add(y, b)) for a, b in xy] for x, y in xy]
        self.negative = [pack(neg(x), neg(y)) for x, y in xy]
        self.units = {pack(x, y) for x, y in xy if add(mul(x, x), mul(y, y)) == 1}
        assert len(self.units) == 28

        lmul, power = field["lmul"], field["lpower"]
        generator = next(xy[u] for u in sorted(self.units)
                         if power(xy[u], 14) != (1, 0) and power(xy[u], 4) != (1, 0))
        assert {pack(*power(generator, e)) for e in range(28)} == self.units
        self.rotation = [pack(*lmul(generator, value)) for value in xy]
        self.frobenius = [pack(*power(value, 3)) for value in xy]

    def representatives(self):
        rays = [u for u in range(1, GROUP_SIZE) if u < self.negative[u]]
        assert len(rays) == 364
        kernels = set()
        for a, b in combinations(rays, 2):
            c = self.sum[a][b]
            d = self.sum[a][self.negative[b]]
            kernel = tuple(sorted((0, a, b, c, d, *(self.negative[x] for x in (a, b, c, d)))))
            assert len(set(kernel)) == 9
            kernels.add(kernel)
        assert len(kernels) == 11011

        remaining = {kernel for kernel in kernels if self.units.isdisjoint(kernel)}
        assert len(remaining) == 9408
        representatives = []
        while remaining:
            kernel = min(remaining)
            seen = {kernel}
            queue = [kernel]
            for entry in queue:
                for symmetry in (self.rotation, self.frobenius):
                    image = tuple(sorted(symmetry[x] for x in entry))
                    if image not in seen:
                        seen.add(image)
                        queue.append(image)
            assert seen <= remaining
            remaining.difference_update(seen)
            representatives.append((kernel, len(seen)))
        assert len(representatives) == 143
        assert sum(count for _, count in representatives) == 9408
        return representatives

    def quotient(self, kernel):
        cosets = [-1] * GROUP_SIZE
        representatives = []
        for x, stored in enumerate(cosets):
            if stored != -1:
                continue
            for k in kernel:
                y = self.sum[x][k]
                assert cosets[y] == -1
                cosets[y] = len(representatives)
            representatives.append(x)
        assert len(representatives) == QUOTIENT_SIZE and cosets[0] == 0
        directions = {}
        for u in sorted(self.units):
            directions.setdefault(cosets[u], u)
        assert 0 not in directions
        edges = {(i, cosets[self.sum[x][u]]) for i, x in enumerate(representatives)
                 for u in directions.values() if i < cosets[self.sum[x][u]]}
        assert 2 * len(edges) == len(directions) * QUOTIENT_SIZE
        return edges, cosets


def maximum_independent_set(edges):
    full = (1 << QUOTIENT_SIZE) - 1
    compatible = [full ^ (1 << u) for u in range(QUOTIENT_SIZE)]
    for u, v in edges:
        compatible[u] ^= 1 << v
        compatible[v] ^= 1 << u

    def colour_order(vertices):
        order, bounds = [], []
        colour = 0
        while vertices:
            colour += 1
            available = vertices
            while available:
                bit = available & -available
                vertex = bit.bit_length() - 1
                order.append(vertex)
                bounds.append(colour)
                vertices ^= bit
                available &= vertices & ~compatible[vertex]
        return order, bounds

    best = (0,)
    chosen = [0]

    def expand(vertices):
        nonlocal best
        if len(chosen) > len(best):
            best = tuple(chosen)
        order, bounds = colour_order(vertices)
        for vertex, bound in zip(reversed(order), reversed(bounds)):
            # The still-available prefix uses at most this many complement colours.
            if len(chosen) + bound <= len(best):
                break
            chosen.append(vertex)
            expand(vertices & compatible[vertex])
            chosen.pop()
            vertices ^= 1 << vertex

    # Vertex transitivity allows a maximum independent set through the zero coset.
    expand(compatible[0])
    assert all(tuple(sorted(pair)) not in edges for pair in combinations(best, 2))
    return best


def check_colourings(geometry):
    edges, cosets = geometry.quotient(SEVEN_KERNEL)
    assert len(SEVEN_COLOURS) == QUOTIENT_SIZE and len(set(SEVEN_COLOURS)) == 7
    assert len(edges) == 810 and all(SEVEN_COLOURS[u] != SEVEN_COLOURS[v] for u, v in edges)
    seven = [SEVEN_COLOURS[c] for c in cosets]

    field = run_path(str(HERE / "check_ternary_rank_three.py"))
    trace, add, mul = field["trace"], field["add"], field["mul"]
    nine = [(trace(x), trace(mul(9, add(x, y)))) for x, y in coordinates()]
    assert len(set(nine)) == 9
    unit_edges = 0
    for u, row in enumerate(geometry.sum):
        for step in geometry.units:
            v = row[step]
            if u < v:
                assert seven[u] != seven[v] and nine[u] != nine[v]
                unit_edges += 1
    assert unit_edges == 10206
    print(f"Checked the seven-colouring on all {len(edges)} quotient edges.")
    print(f"Checked the lifted seven-colouring and the additive nine-colouring "
          f"on all {unit_edges} original edges.")


def main():
    geometry = NormOneQuotients()
    orbit_counts, kernel_counts = Counter(), Counter()
    extremizers = []
    for index, (kernel, size) in enumerate(geometry.representatives(), start=1):
        edges, _ = geometry.quotient(kernel)
        independent = maximum_independent_set(edges)
        orbit_counts[len(independent)] += 1
        kernel_counts[len(independent)] += size
        if len(independent) == 13:
            extremizers.append((kernel, tuple(sorted(independent))))
        if index % 20 == 0:
            print(f"Completed {index} orbit representatives.", flush=True)
    assert dict(orbit_counts) == {9: 78, 10: 1, 11: 24, 12: 38, 13: 2}
    assert dict(kernel_counts) == {9: 5481, 10: 84, 11: 1554, 12: 2226, 13: 63}
    print(f"Exact independence numbers by orbit: {dict(sorted(orbit_counts.items()))}.")
    print(f"Exact independence numbers by kernel: {dict(sorted(kernel_counts.items()))}.")
    for kernel, independent in extremizers:
        print(f"Extremizing kernel {kernel}, independent set {independent}.")
    check_colourings(geometry)


if __name__ == "__main__":
    main()
