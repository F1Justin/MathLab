"""Exact closed-neighborhood checks for the diameter-two seeds. Standard Python."""
from fractions import Fraction
from itertools import combinations, product


def neighborhoods(point_count, blocks):
    clique = (1 << point_count) - 1
    result = [clique for _ in range(point_count)]
    for block in blocks:
        vertex = len(result)
        result.append((1 << vertex) | sum(1 << point for point in block))
        for point in block:
            result[point] |= 1 << vertex
    return result


def plane(q):
    # Projective points, and line covectors, with leading nonzero entry one.
    coords = [(1, a, b) for a, b in product(range(q), repeat=2)]
    coords += [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    return [[i for i, point in enumerate(coords) if sum(x*y for x, y in zip(point, line)) % q == 0]
            for line in coords]


def check(point_count, blocks, gamma):
    closed = neighborhoods(point_count, blocks)
    full = (1 << len(closed)) - 1
    for count in range(1, gamma + 1):
        dominating = any(union(selected) == full for selected in combinations(closed, count))
        assert dominating == (count == gamma)
    assert all(a & b for a, b in combinations(closed, 2))

    # Enumerate all feasible multisets of vertices, including repeated vertices.
    def packing(start, once, twice):
        best = 0
        for vertex in range(start, len(closed)):
            zone = closed[vertex]
            if not zone & twice:
                best = max(best, 1 + packing(vertex, once | zone, twice | (zone & once)))
        return best

    rho2 = packing(0, 0, 0)
    assert rho2 == gamma
    print(f"vertices={len(closed)}, gamma={gamma}, rho=1, integer two-packing={rho2}")
    return (len(blocks), max(sum(p in block for block in blocks) for p in range(point_count)), gamma)


def union(subsets):
    answer = 0
    for subset in subsets:
        answer |= subset
    return answer


def check_fractional(groups):
    # Duplicated four-sets and one fresh point for each qualifying pair.
    blocks = []
    system = []
    selected = []
    for i in range(len(groups)):
        atoms = [set(range(6*i,6*i+6)) - {6*i+j,6*i+j+1} for j in (0,2,4)]
        for quartet in combinations(range(6*i,6*i+6),4):
            if set(quartet) in atoms:
                selected.append(len(blocks))
            blocks.extend([set(quartet), set(quartet)])
            system.extend([i,i])
    old_points = 6*len(groups)
    point = old_points
    for left,right in combinations(range(len(blocks)),2):
        a,b = system[left],system[right]
        if a != b and groups[a] == groups[b]:
            blocks[left].add(point)
            blocks[right].add(point)
            point += 1
        assert bool(blocks[left] & blocks[right]) == (groups[a] == groups[b])
    assert all(len(block & set(range(old_points))) == 4 for block in blocks)
    assert len(selected) == 3*len(groups)
    assert all(sum(p in blocks[i] for i in selected) <= 2 for p in range(point))
    print(f"fractional construction: {len(groups)} systems, {len(set(groups))} groups, {point} points")


if __name__ == "__main__":
    seeds = [check(5, list(combinations(range(5), 3)), 3), check(13, plane(3), 4)]
    for (v, deg, g), (w, other_deg, h) in product(seeds, repeat=2):
        assert Fraction(v*w, max(deg, other_deg)*g*h) >= Fraction(65, 36)

    for groups in ([0], [0,0], [0,1]):
        check_fractional(groups)
