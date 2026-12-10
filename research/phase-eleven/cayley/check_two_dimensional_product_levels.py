"""Enumerate independent subspaces for every two-dimensional level in small fields."""

from collections import Counter


class Field:
    def __init__(self, characteristic, modulus):
        self.p = characteristic
        self.modulus = modulus
        n = len(modulus)
        self.order = characteristic**n
        self.places = [characteristic**i for i in range(n)]
        self.digits = [tuple(x // place % characteristic for place in self.places)
                       for x in range(self.order)]
        self.exponents, self.logarithms = self.multiplicative_table()
        self.negative = [sum(-digit % self.p * place
                             for digit, place in zip(row, self.places))
                         for row in self.digits]

    def add(self, a, b):
        if self.p == 2:
            return a ^ b
        return sum((x + y) % self.p * place for x, y, place
                   in zip(self.digits[a], self.digits[b], self.places))

    def polynomial_multiply(self, a, b):
        n = len(self.modulus)
        coefficients = [0] * (2*n - 1)
        for i, x in enumerate(self.digits[a]):
            for j, y in enumerate(self.digits[b]):
                coefficients[i+j] += x*y
        for d in range(2*n-2, n-1, -1):
            lead = coefficients[d] % self.p
            for i, lower in enumerate(self.modulus):
                coefficients[d-n+i] -= lead * lower
        return sum(coefficients[i] % self.p * place for i, place in enumerate(self.places))

    def multiplicative_table(self):
        for candidate in range(2, self.order):
            logarithms = {}
            exponents = []
            value = 1
            while value and value not in logarithms:
                logarithms[value] = len(exponents)
                exponents.append(value)
                value = self.polynomial_multiply(value, candidate)
            if value == 1 and len(exponents) == self.order-1:
                return exponents, logarithms
        raise ValueError(f"No full multiplicative cycle for {self.p}, {self.modulus}")

    def multiply(self, a, b):
        if not a or not b:
            return 0
        return self.exponents[(self.logarithms[a] + self.logarithms[b]) % (self.order-1)]

    def inverse(self, a):
        return self.exponents[-self.logarithms[a] % (self.order-1)]

    def subfield(self, order):
        result = {0}
        result.update(x for x, log in self.logarithms.items() if log*(order-1) % (self.order-1) == 0)
        assert len(result) == order
        return frozenset(result)


def pivot_rank(field, base, level):
    """Maximum dimension through (1,1), using only the product constraints."""
    add, multiply = field.add, field.multiply
    units = base - {0}
    candidates = []
    seen = set()
    for x in range(field.order):
        if x in base:
            continue
        for total in sorted(level):
            y = add(total, field.negative[x])
            if y in base or (x, y) in seen or multiply(x, y) not in level:
                continue
            candidates.append((x, y))
            # A single representative per line of the quotient by (1,1) is enough.
            seen.update((add(multiply(a, x), b), add(multiply(a, y), b))
                        for a in units for b in base)

    scaled = {value: tuple(multiply(a, value) for a in units)
              for point in candidates for value in point}
    best = 1

    def expand(start, basis, first_projection, second_projection):
        nonlocal best
        best = max(best, 1 + len(basis))
        for i in range(start, len(candidates)):
            x, y = candidates[i]
            if x in first_projection or y in second_projection:
                continue
            if any(add(multiply(x, v), multiply(y, u)) not in level for u, v in basis):
                continue
            first = first_projection | {add(a, b) for a in scaled[x] for b in first_projection}
            second = second_projection | {add(a, b) for a in scaled[y] for b in second_projection}
            expand(i+1, (*basis, (x, y)), first, second)

    expand(0, (), base, base)
    return best


def check(field, base_order, extension_degree):
    base = field.subfield(base_order)
    assert field.order == base_order**extension_degree
    planes = {frozenset(field.add(a, field.multiply(b, z)) for a in base for b in base)
              for z in set(range(field.order)) - base}
    ranks = {plane: pivot_rank(field, base, plane) for plane in planes}
    assert len(planes) == (field.order-base_order)//(base_order**2-base_order)
    subfield = field.subfield(base_order**2) if extension_degree % 2 == 0 else None
    distribution = Counter()
    for plane in planes:
        # Scaling by a nonzero pivot product accounts for independent spaces missing (1,1).
        normalizations = [frozenset(field.multiply(s, field.inverse(product)) for s in plane)
                          for product in plane - {0}]
        rank = max(ranks[normalization] for normalization in normalizations)
        predicted = 4 if plane == subfield and extension_degree % 4 == 0 else 2
        assert rank == predicted, (base_order, field.order, plane, rank)
        distribution[rank] += 1
    print(f"F={field.order}, K={base_order}, normalized planes={len(planes)}, "
          f"independent ranks={dict(sorted(distribution.items()))}", flush=True)


def main():
    cases = (
        (2, (1, 1), ((2, 2),)),
        (2, (1, 1, 0), ((2, 3),)),
        (2, (1, 1, 0, 0), ((2, 4), (4, 2))),
        (2, (1, 0, 1, 0, 0), ((2, 5),)),
        (2, (1, 1, 0, 0, 0, 0), ((2, 6), (4, 3))),
        (2, (1, 1, 0, 1, 1, 0, 0, 0), ((2, 8), (4, 4))),
        (3, (1, 0), ((3, 2),)),
        (3, (1, 2, 0), ((3, 3),)),
        (3, (2, 1, 0, 0), ((3, 4), (9, 2))),
        (3, (2, 1, 0, 0, 0, 0), ((3, 6), (9, 3))),
    )
    for characteristic, modulus, extensions in cases:
        field = Field(characteristic, modulus)
        for base_order, extension_degree in extensions:
            check(field, base_order, extension_degree)


if __name__ == "__main__":
    main()
