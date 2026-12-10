"""Verify the finite prism construction and the additive interval witnesses."""

from collections import Counter
import sys

sys.dont_write_bytecode = True

from verify import ZERO, difference, linear_combination, multiply, power, squared_modulus


DELTA7 = (-1, 3, 2, 0, 1, -4, 1, 3, 3, -4, -5, -2)
MOD_TWO = (
    (0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1),
    (1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1),
)
MOD_SIX = (1, 1, 1, 1, 5, 4, 5, 4, 5, 5, 2, 2)


def scale(row, factor):
    return tuple(factor*a for a in row)


def add(left, right):
    return tuple(a+b for a, b in zip(left, right))


def dot(left, right):
    return sum(a*b for a, b in zip(left, right))


def walks():
    a = tuple(scale(power(6*j), 7) for j in range(7))
    b = tuple(multiply(DELTA7, power(6*j)) for j in range(7))
    omega = power(14)
    result = [a, b]
    result.extend((x, multiply(x, omega), multiply(x, power(28))) for x in a)
    for j in range(7):
        result.append((b[j], scale(b[(j+1) % 7], -1), scale(a[(j+4) % 7], -1),
                       *(multiply(omega, a[(j+k) % 7]) for k in (1, 3, 5, 0))))
    assert len(result) == 16
    return result


def triangle(center, step):
    return {center, add(center, step), add(center, multiply(step, power(7)))}


def prism_points():
    points = set()
    directions = set()
    for walk in walks():
        directions.update(walk)
        prefix = [ZERO]
        for step in walk:
            prefix.append(add(prefix[-1], step))
        assert prefix[-1] == ZERO
        for j, step in enumerate(walk):
            if step not in walk[j+1:]:
                for p in prefix[:j+1]:
                    points.update(triangle(p, step))
    for step in directions:
        points.update(triangle(ZERO, step))
        points.update(triangle(scale(step, -1), step))
    return sorted(points)


def check_small_graph():
    steps = {scale(power(j), 7) for j in range(42)} | {
        multiply(DELTA7, power(j)) for j in range(42)}
    assert len(steps) == 84
    assert all(squared_modulus(s) == (49,) + ZERO[1:] for s in steps)
    points = prism_points()
    codes = {x:tuple(dot(row, x) % 2 for row in MOD_TWO) for x in points}
    assert all(any(dot(row, s) % 2 for row in MOD_TWO) for s in steps)
    edges = set()
    for i, p in enumerate(points):
        for j, q in enumerate(points[:i]):
            if difference(p, q) in steps:
                edges.add((i, j))
                assert codes[p] != codes[q]
    assert (len(points), len(edges), len(set(codes.values()))) == (420, 1217, 4)

    # Coefficients of b_j in terms of a_(j+i), and the three normalized patterns.
    coeff = (2, 1, 1, 0, 1, 0, 0)
    assert tuple((coeff[i]-coeff[i-1]) % 3 for i in range(7)) == (2, 2, 0, 2, 1, 2, 0)
    for h, j in enumerate((3, 1, 1), 1):
        a = [1 if i in (0, h) else -1 for i in range(7)]
        assert sum(coeff[i]*a[(i+j) % 7] for i in range(7)) % 3 == 0
    print("420 points and 1,217 unit edges; four-color witness and the three modular cases verified.")


def check_interval_maps():
    a = (1, 1, -1, -1, -1, -1, -1)
    assert sum(a) % 3 == 0
    f3 = tuple((-1)**i*a[(6*i) % 7] for i in range(12))
    assert all(dot(f3, power(j)) % 3 for j in range(42))

    bar = linear_combination(DELTA7, [power(-i) for i in range(12)])
    directions = [bar, power(0), DELTA7, multiply(DELTA7, DELTA7)]
    # 7 is a unit and equals 1 modulo 6; scaled numerators give the same phase.
    assert all(dot(MOD_SIX, multiply(step, power(j))) % 6
               for step in directions for j in range(42))
    print("The single-layer three-character and the four-layer six-character separate all steps.")


if __name__ == "__main__":
    pi = difference(power(0), power(6))
    rhs = linear_combination((7, -7, -7, -7, -7),
                             [power(24)] + [power(14+6*j) for j in (0, 1, 3, 5)])
    assert multiply(DELTA7, pi) == rhs
    check_small_graph()
    check_interval_maps()
