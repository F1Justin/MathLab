"""Compare the clique-column formula with direct closed-neighborhood search."""

from itertools import combinations, product

from check_pendant_corona_product import cartesian, corona, domination, graph


def clique_formula(order, core, leaves):
    full = (1 << order) - 1

    def cost(columns):
        total = 0
        for q, column in enumerate(columns):
            if column == full:
                total += order
            elif column:
                total += leaves[q] + column.bit_count()
            else:
                available = 0
                for neighbour in core[q]:
                    available |= columns[neighbour]
                total += max(leaves[q], order - available.bit_count())
        return total

    return min(map(cost, product(range(1 << order), repeat=len(core))))


def main():
    point = graph(1, [])
    edge = graph(2, [(0, 1)])
    path = graph(3, [(0, 1), (1, 2)])
    isolated_edge = graph(3, [(0, 1)])
    cases = [
        (1, path, (1, 3, 1)), (2, point, (1,)), (3, point, (1,)),
        (3, point, (3,)), (3, edge, (2, 3)), (3, path, (2, 1, 3)),
        (3, isolated_edge, (3, 1, 2)), (4, edge, (3, 4)),
    ]
    for order, core, leaves in cases:
        clique = graph(order, list(combinations(range(order), 2)))
        actual = domination(cartesian(clique, corona(core, leaves)), order * len(core))
        assert actual == clique_formula(order, core, leaves)
        print(f"clique K_{order}, core order {len(core)}, leaf counts {leaves}: {actual}")

    cycle = graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    assert domination(cartesian(cycle, corona(edge, (3, 3))), 8) == 8
    assert domination(cartesian(cycle, corona(edge, (2, 3))), 8) == 7
    print("C_4 at and immediately below the saturation threshold: 8, 7")


if __name__ == "__main__":
    main()
