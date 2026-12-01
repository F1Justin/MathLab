"""Evaluate the Gamma discriminant exactly and remove the forced negative factors."""
import argparse
import json
import sys
from math import comb, factorial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def count_table(j, last):
    rows = [{(0, 0): 1}]
    for n in range(1, last + 1):
        current = {}
        for size in range(1, n + 1):
            choices = comb(n - 1, size - 1)
            for (b, k), count in rows[n - size].items():
                key = b + 1, k + (size >= j)
                current[key] = current.get(key, 0) + choices * count
        rows.append(current)
    return rows


def exact_row(n, j, counts, poly):
    d = n // j
    degree = (d - 1) * (2 * (n - 1) - (j - 1) * d)
    weights = [poly([1])]
    for b in range(n):
        weights.append(weights[-1] * poly([1, b]))
    coefficients = [poly([]) for _ in range(d + 1)]
    for (b, k), count in counts.items():
        coefficients[k] += weights[b] * count

    def disc(beta):
        p = poly([a(beta) for a in coefficients])
        lead = int(p.leading_coefficient())
        num = int(p.resultant(p.derivative())) * (-1) ** (d * (d - 1) // 2)
        q, rem = divmod(num, lead)
        assert not rem
        return q

    # Integer coefficient polynomials have k! dividing the kth forward
    # difference at zero. The Newton basis then reconstructs the exact D.
    differences = [disc(b) for b in range(degree + 1)]
    base = poly([1])
    value = poly([])
    for k in range(degree + 1):
        part, rem = divmod(differences[0], factorial(k))
        assert not rem
        value += part * base
        differences = [b - a for a, b in zip(differences, differences[1:])]
        base *= poly([-k, 1])
    assert value.degree() == degree and value(degree + 1) == disc(degree + 1)

    multiplicities = []
    remainder = value
    for m in range(1, d - 1):
        linear = poly([1, m])
        order = 0
        while True:
            quot, residual = divmod(remainder, linear)
            if residual:
                break
            remainder = quot
            order += 1
        assert order >= d - m - 1
        resonant = n % j == 1 and m * (d + j + 1) == d * (j + 1)
        if resonant:
            assert order > d - m - 1
        if m <= 2 and n % j in (0, 1) and not resonant:
            assert order == d - m - 1
        multiplicities.append(order)
    signs = [int(x > 0) - int(x < 0) for x in remainder.coeffs() if x != 0]
    variations = sum(a != b for a, b in zip(signs, signs[1:]))
    return dict(n=n, j=j, d=d, degree=degree, negative_orders=multiplicities,
                reduced_degree=remainder.degree(), positive_variations=variations,
                constant_sign=signs[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--j-min", type=int, default=2)
    parser.add_argument("--j-max", type=int, default=5)
    parser.add_argument("--d-min", type=int, default=4)
    parser.add_argument("--d-max", type=int, default=6)
    args = parser.parse_args()
    require_worker()
    from flint import fmpz_poly
    if not 2 <= args.j_min <= args.j_max or not 2 <= args.d_min <= args.d_max:
        parser.error("Use ordered threshold and degree intervals starting at two.")
    output = []
    for j in range(args.j_min, args.j_max + 1):
        last = (args.d_max + 1) * j - 1
        counts = count_table(j, last)
        for n in range(args.d_min * j, last + 1):
            output.append(exact_row(n, j, counts[n], fmpz_poly))
    print(json.dumps(dict(rows=output), separators=(",", ":")))


if __name__ == "__main__":
    main()
