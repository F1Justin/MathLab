"""Compare core costs and direct domination searches for stars and coronas."""

from itertools import combinations

from check_pendant_corona_product import cartesian, corona, domination, graph


def core_cost(leaves, core, counts):
    vertices = set(range(len(core)))
    best = len(core)
    for size in range(len(core) + 1):
        for selected in combinations(vertices, size):
            covered = set(selected)
            for q in selected:
                covered.update(core[q])
            value = len(vertices - covered)
            value += sum(leaves + 1 - counts[q] for q in selected)
            best = min(best, value)
    return sum(counts) + best


def check(leaves, core, counts, expected_offset=0):
    star = corona(graph(1, []), (leaves,))
    product = cartesian(star, corona(core, counts))
    bound = core_cost(leaves, core, counts)
    actual = domination(product, bound)
    assert actual == bound + expected_offset
    print(f"Star {leaves}, core order {len(core)}, leaf counts {counts}: "
          f"domination {actual}, core cost {bound}")


def main():
    point = graph(1, [])
    edge = graph(2, [(0, 1)])
    path = graph(3, [(0, 1), (1, 2)])
    isolated_edge = graph(3, [(0, 1)])
    for leaves, core, counts in [
        (2, point, (1,)), (2, edge, (1, 2)), (2, path, (2, 3, 5)),
        (3, path, (2, 2, 2)), (3, path, (1, 2, 1)),
        (3, isolated_edge, (2, 1, 5)), (4, edge, (2, 3)),
    ]:
        check(leaves, core, counts)
    sharp_core = graph(5, [(u, v) for u in (0, 1) for v in (2, 3, 4)])
    check(2, sharp_core, (1, 1, 2, 2, 2), expected_offset=-1)


if __name__ == "__main__":
    main()
