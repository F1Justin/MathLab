"""Exact positive-definiteness certificates for the odd fixed-time pencils."""

from math import factorial

from verify import add, derivative, multiply, primitive, scale, trim


def odd_pair(n, z):
    """Return q^{-l} F'_n and q^{-l} (q(q-1) F'_{n-1})'."""
    def operator(poly):
        return multiply([0, -1, 1], derivative(poly))

    f = g = [0, 1]
    for _ in range(n):
        auxiliary = operator(f)
        f = [0] + operator(g)
        g = add(f, scale(auxiliary, z))
    l = n // 2
    f, h = derivative(f), derivative(auxiliary)
    assert not any(f[:l]) and not any(h[:l])
    assert len(f) == len(h) + 1 == 4 * l + 3
    return f[l:], h[l:]


def bezout(f, h):
    d = len(f) - 1
    matrix = [[0] * d for _ in range(d)]
    h = h + [0]
    for i in range(1, d + 1):
        for j in range(i):
            coefficient = f[i] * h[j] - f[j] * h[i]
            for k in range(i - j):
                matrix[i - 1 - k][j + k] += coefficient
    return matrix


def determinant(matrix):
    """Bareiss elimination on the upper triangle, checking every leading minor."""
    if not any(matrix[0]):
        return 0
    d = len(matrix)
    previous = 1
    for k in range(d - 1):
        pivot = matrix[k][k]
        assert pivot > 0
        for i in range(k + 1, d):
            for j in range(i, d):
                value = pivot * matrix[i][j] - matrix[k][i] * matrix[k][j]
                matrix[i][j], remainder = divmod(value, previous)
                assert remainder == 0
        previous = pivot
    assert matrix[-1][-1] > 0
    return matrix[-1][-1]


def interpolate(values):
    """Positive integral multiple of the Newton interpolant on 0,1,...,D."""
    bound = len(values) - 1
    coefficients = []
    factor = factorial(bound)
    for i in range(bound + 1):
        coefficients.append(values[0] * factor)
        values = [b - a for a, b in zip(values, values[1:])]
        factor //= i + 1
    result = []
    for i in range(bound, -1, -1):
        result = add([coefficients[i]], multiply([-i, 1], result))
    return primitive(trim(result))


def translate(coefficients):
    """Ascending coefficients of P(1+t), computed by Horner's rule."""
    result = []
    for coefficient in reversed(coefficients):
        result = add([coefficient], multiply([1, 1], result))
    return result


def certificate(l):
    n = 2 * l + 1
    d = 3 * l + 2
    bound = 2 * l * d

    def sample(z):
        return determinant(bezout(*odd_pair(n, z)))

    values = [sample(z) for z in range(bound + 1)]
    assert (values[1] if bound else sample(1)) > 0
    polynomial = interpolate(values)
    order = next(i for i, coefficient in enumerate(polynomial) if coefficient)
    reduced = polynomial[order:]
    assert min(translate(reduced)) > 0
    assert min(translate(reduced[::-1])) > 0
    return n, d, bound, order, len(reduced) - 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("n   d   bound   order   reduced degree")
    for l in range(7):
        print(*certificate(l))
