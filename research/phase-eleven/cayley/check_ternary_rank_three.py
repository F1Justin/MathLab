"""Check the seven-colouring and the heptagon's reduced norm-one spectrum."""

from collections import Counter
from functools import cache
from itertools import combinations, product


TRIPLES = tuple(product(range(3), repeat=3))
COLOURS = "012045362" "360314215" "236451056"
DIRECTIONS = ((1, 0, 0), (1, 1, 0), (1, 2, 0), (0, 0, 1), (1, 1, 1), (2, 1, 1))
PHI_42 = (1, 1, 0, -1, -1, 0, 1, 0, -1, -1, 0, 1, 1)
SEVEN_DELTA = (-1, 3, 2, 0, 1, -4, 1, 3, 3, -4, -5, -2)
F = range(27)
Z, I = (0, 0), (1, 0)


def sub(a, b):
    return tuple((x-y) % 3 for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b)) % 3


def check_small_graph():
    zero = (0, 0, 0)
    conn = set(DIRECTIONS) | {sub(zero, d) for d in DIRECTIONS}
    assert len(conn) == 12 and zero not in conn
    assert all(any(dot(t, step) == 0 for step in conn) for t in TRIPLES)
    vertices = sorted(TRIPLES, key=lambda xyz: xyz[0]+3*xyz[1]+9*xyz[2])
    assert len(COLOURS) == len(vertices) == 27 and len(set(COLOURS)) == 7
    assert all(COLOURS[i] != COLOURS[j] for i, j in combinations(range(27), 2)
               if sub(vertices[i], vertices[j]) in conn)
    print("The six-direction example has a proper seven-colouring and blocks every linear three-colouring.")


@cache
def coeffs(a):
    return a % 3, (a//3) % 3, a//9


def field_element(coefficients):
    return sum(3**j*(value % 3) for j, value in enumerate(coefficients))


@cache
def add(a, b):
    return field_element(x+y for x, y in zip(coeffs(a), coeffs(b)))


def neg(a):
    return field_element(-x for x in coeffs(a))


@cache
def mul(a, b):
    coefficients = [0]*5
    for i, x in enumerate(coeffs(a)):
        for j, y in enumerate(coeffs(b)):
            coefficients[i+j] += x*y
    # In F_27, A^3 = A+1.
    for j in range(4, 2, -1):
        coefficients[j-2] += coefficients[j]
        coefficients[j-3] += coefficients[j]
    return field_element(coefficients[:3])


@cache
def trace(a):
    a3 = mul(mul(a, a), a)
    a9 = mul(mul(a3, a3), a3)
    result = add(a, add(a3, a9))
    assert result < 3
    return result


def lmul(left, right):
    a, b = left
    c, d = right
    return add(mul(a, c), neg(mul(b, d))), add(mul(a, d), mul(b, c))


def lpower(a, power):
    result = I
    for _ in range(power):
        result = lmul(result, a)
    return result


def evaluate(poly, a):
    x, y = Z
    for coefficient in reversed(poly):
        x, y = lmul((x, y), a)
        x = add(x, coefficient % 3)
    return x, y


def check_spectrum():
    assert pow(3, 6, 14) == 1 and all(pow(3, d, 14) != 1 for d in (1, 2, 3))
    units = tuple((x, y) for x, y in product(F, repeat=2)
                  if add(mul(x, x), mul(y, y)) == 1)
    assert len(units) == 28
    root = next(p for p in units if lpower(p, 14) == I and
                lpower(p, 7) != I and lpower(p, 2) != I)
    assert evaluate(PHI_42, root) == Z
    delta = evaluate(SEVEN_DELTA, root)
    assert lpower(delta, 2) == (2, 0)
    assert {lmul(lpower(root, j), lpower(delta, k)) for j in range(14) for k in (0, 1)} == set(units)

    spectrum = Counter()
    for a, b in product(F, repeat=2):
        nzero = sum(trace(add(mul(a, x), mul(b, y))) == 0 for x, y in units)
        twice = 3*nzero-28
        assert twice % 2 == 0
        spectrum[twice//2] += 1
    assert dict(spectrum) == {-8: 112, -5: 84, -2: 168, 1: 84,
                              4: 168, 7: 84, 10: 28, 28: 1}
    print(f"Reduced root {root}, delta {delta}, spectrum {dict(sorted(spectrum.items()))}.")


if __name__ == "__main__":
    check_small_graph()
    check_spectrum()
