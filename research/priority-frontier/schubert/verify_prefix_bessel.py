"""Strict enclosures for Bessel convolution at positive J_1 zeros below 320.

Requires python-flint. The analytic interpolation and quadrature errors are
proved in wide_ferrers_prefix.md. Every pass/fail comparison uses Arb.
"""

from flint import arb, ctx

ctx.prec = 128
MESH = 32
ARBITRARY_ROOT_BOUND = 320


def root_bracket(index):
    pi = arb.pi()
    left = (index + arb(3) / 20) * pi
    right = (index + arb(7) / 20) * pi
    orientation = (-1) ** (index - 1)
    assert orientation * left.bessel_j(1) > 0
    assert orientation * right.bessel_j(1) < 0
    for _ in range(70):
        midpoint = (left + right) / 2
        value = orientation * midpoint.bessel_j(1)
        if value > 0:
            left = midpoint
        else:
            assert value < 0
            right = midpoint
    return left.union(right)


def g(value):
    if value == 0:
        return arb(1)
    return 2 * value.bessel_j(1) / value


def verify():
    # One final endpoint outside the comparison range is covered by the last cell.
    cached = [g(arb(i) / (2 * MESH)) for i in range((ARBITRARY_ROOT_BOUND + 3) * MESH)]
    cells = 0
    for index in range(1, 103):
        c = root_bracket(index)
        assert c > arb("3.8")
        if c > ARBITRARY_ROOT_BOUND:
            assert index == 102
            break
        # At J_1(c)=0 the normalization is -g'(c)=-2J_0(c)/c.
        denominator = -2 * c.bessel_j(0) / c
        assert abs(denominator) > 0
        total = arb(0)
        prev = cached[0] * g(c)
        mesh_cells = int((c * MESH / 2).upper().ceil().unique_fmpz())
        for i in range(1, mesh_cells + 1):
            midpoint = cached[2 * i - 1] * g(c - arb(2 * i - 1) / (2 * MESH))
            end = cached[2 * i] * g(c - arb(i) / MESH)
            total += (prev + 4 * midpoint + end) / (6 * MESH)
            prev = end
            if i >= MESH:
                value = total / denominator
                error = arb(i) / MESH * 16 / (180 * (2 * MESH)**4 * abs(denominator))
                assert value - error > arb(1) / 8, (index, i, value, error)
                assert value + error < 4 - arb(1) / 8, (index, i, value, error)
            cells += 1
    assert arb(2).bessel_j(0)**2 + arb(2).bessel_j(1)**2 < (arb(63) / 100)**2
    assert 0 < arb(2).cos() * arb(2).bessel_j(0) + arb(2).sin() * arb(2).bessel_j(1)
    print(f"Certified 101 Bessel zeros with {cells} Simpson cells.")


if __name__ == "__main__":
    verify()
