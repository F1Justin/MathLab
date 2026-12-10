"""Cross-check maximal-rank norm differences over small finite fields."""

from itertools import product


def remainder(poly, divisor, p):
    coefficients = [value % p for value in poly]
    for top in range(len(coefficients) - 1, len(divisor) - 2, -1):
        lead = coefficients[top]
        if lead:
            shift = top - len(divisor) + 1
            for i, value in enumerate(divisor):
                coefficients[shift + i] = (coefficients[shift + i] - lead * value) % p
    return tuple(coefficients[: len(divisor) - 1])


def irreducible_polynomial(p, degree):
    divisors = [coefficients + (1,)
                for size in range(1, degree // 2 + 1)
                for coefficients in product(range(p), repeat=size)]
    for coefficients in product(range(p), repeat=degree):
        if coefficients[0]:
            candidate = coefficients + (1,)
            if all(any(remainder(candidate, divisor, p)) for divisor in divisors):
                return candidate
    raise AssertionError((p, degree))


def check_case(p, base_degree, degree):
    q = p ** base_degree
    total_degree = base_degree * degree
    modulus = irreducible_polynomial(p, total_degree)
    zero = (0,) * total_degree
    one = (1,) + zero[1:]
    elements = list(product(range(p), repeat=total_degree))

    def add(a, b):
        return tuple((x + y) % p for x, y in zip(a, b))

    def multiply(a, b):
        coefficients = [0] * (2 * total_degree - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    coefficients[i + j] += x * y
        return remainder(coefficients, modulus, p)

    def power(base, exponent):
        value = one
        while exponent:
            if exponent % 2:
                value = multiply(value, base)
            exponent //= 2
            if exponent:
                base = multiply(base, base)
        return value

    field = {a for a in elements if power(a, q) == a}
    assert len(field) == q
    space = {zero}
    for _ in range(degree - 1):
        next_basis = next(a for a in elements if a not in space)
        line = {multiply(a, next_basis) for a in field}
        space = {add(a, b) for a, b in product(space, line)}
    assert len(space) == q ** (degree - 1)
    offset = next(a for a in elements if a not in space)
    norm_exponent = (q ** degree - 1) // (q - 1)
    norm_values = {x: power(add(offset, x), norm_exponent) for x in space}
    assert zero not in norm_values.values() and set(norm_values.values()) <= field

    def orbit_sums_vanish(step):
        translates = [tuple(scalar * coordinate % p for coordinate in step)
                      for scalar in range(p)]
        for x in space:
            total = zero
            for move in translates:
                total = add(total, norm_values[add(x, move)])
            if total != zero:
                return False
        return True

    valid = {step for step in space if step != zero and orbit_sums_vanish(step)}
    if q == 2 or degree < p - 1:
        assert valid == space - {zero}
    elif p == degree == 2:
        basis = next(a for a in space if a != zero)
        ratio = multiply(offset, power(basis, q ** degree - 2))
        trace = add(ratio, power(ratio, q))
        assert valid == {multiply(trace, basis)}
    else:
        assert not valid, (q, degree, valid)
    print(f"q={q}, d={degree}: {len(valid)}/{len(space) - 1} nonzero directions")


if __name__ == "__main__":
    for p, base_degree, degrees in [(2, 1, (2, 3, 6)), (2, 2, range(2, 7)),
                                     (3, 1, range(2, 8)), (5, 1, (2, 3, 4))]:
        for degree in degrees:
            check_case(p, base_degree, degree)
