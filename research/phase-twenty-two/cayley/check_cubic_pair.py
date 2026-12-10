"""Exact projective-emptiness witness for the cubic-pair obstruction."""

import argparse
from hashlib import sha256
from itertools import combinations
from math import comb
import json

from flint import nmod_mat


FORMS = ((1, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0),
         (1, 0, 0, 1), (1, 1, 2, 3), (1, 4, 5, 7))
DIRECTION = (2, 3, 5, 7)


def accumulate(target, source, scale, prime):
    for term, coefficient in source.items():
        value = (target.get(term, 0) + scale * coefficient) % prime
        if value:
            target[term] = value
        else:
            target.pop(term, None)


def multiply(left, right, prime):
    product = {}
    for a, x in left.items():
        for b, y in right.items():
            term = tuple(i + j for i, j in zip(a, b))
            product[term] = (product.get(term, 0) + x * y) % prime
    return {term: coefficient for term, coefficient in product.items() if coefficient}


def derivative(poly, axis, prime):
    result = {}
    for term, coefficient in poly.items():
        if term[axis]:
            exponent = list(term)
            exponent[axis] -= 1
            value = term[axis] * coefficient % prime
            if value:
                result[tuple(exponent)] = value
    return result


def forms_for_test(prime, direction):
    units = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))
    linear = [dict(zip(units, form)) for form in FORMS]
    polar = {}
    for i, form in enumerate(FORMS):
        evaluated = sum(x * y for x, y in zip(form, direction)) % prime
        assert evaluated
        product = {(0, 0, 0, 0): 1}
        for j, factor in enumerate(linear):
            if i != j:
                product = multiply(product, factor, prime)
        accumulate(polar, product, evaluated, prime)

    integrated = [{} for _ in range(6)]
    for (degree_in_u, *term), coefficient in polar.items():
        integrated[5 - degree_in_u][tuple(term)] = coefficient * pow(
            degree_in_u + 1, -1, prime) % prime
    leading = integrated[0][(0, 0, 0)]
    assert leading != 0
    shift = {term: -coefficient * pow(6, -1, prime) % prime
             for term, coefficient in integrated[1].items()}

    shift_power = [{(0, 0, 0): 1}]
    for _ in range(5):
        shift_power.append(multiply(shift_power[-1], shift, prime))
    depressed = []
    for k in range(6):
        coefficient = {}
        for i in range(k + 1):
            scale = comb(6-i, k-i) * pow(leading, i-1, prime)
            accumulate(coefficient, multiply(integrated[i], shift_power[k-i], prime), scale, prime)
        depressed.append(coefficient)
    assert depressed[0] == {(0, 0, 0): 1} and not depressed[1]

    _, _, a2, a3, a4, a5 = depressed
    quartic, quintic = {}, {}
    accumulate(quartic, multiply(a2, a2, prime), pow(4, -1, prime), prime)
    accumulate(quartic, a4, -1, prime)
    accumulate(quintic, multiply(a2, a3, prime), pow(2, -1, prime), prime)
    accumulate(quintic, a5, -1, prime)
    wx, wy = derivative(quartic, 1, prime), derivative(quartic, 0, prime)
    wy = {term: -coefficient % prime for term, coefficient in wy.items()}
    powers_x = [{(0, 0, 0): 1}]
    powers_y = [{(0, 0, 0): 1}]
    for _ in range(4):
        powers_x.append(multiply(powers_x[-1], wx, prime))
        powers_y.append(multiply(powers_y[-1], wy, prime))
    tangent = [{} for _ in range(5)]
    for (a, b, c), coefficient in quartic.items():
        for i in range(a+1):
            for j in range(b+1):
                base = {(a-i, b-j, c): coefficient * comb(a, i) * comb(b, j)}
                power = multiply(powers_x[i], powers_y[j], prime)
                accumulate(tangent[i+j], multiply(base, power, prime), 1, prime)
    contact = multiply(tangent[3], tangent[3], prime)
    accumulate(contact, multiply(tangent[2], tangent[4], prime), -4, prime)
    return leading, (quartic, quintic, contact)


def monomials(degree):
    return [(a, b, degree-a-b) for a in range(degree+1) for b in range(degree-a+1)]


def macaulay(polynomials, degrees, prime):
    degree = sum(d-1 for d in degrees) + 1
    columns = {term: i for i, term in enumerate(monomials(degree))}
    rows = []
    for poly, d in zip(polynomials, degrees):
        assert poly and all(sum(term) == d for term in poly)
        for shift in monomials(degree-d):
            row = [0] * len(columns)
            for term, coefficient in poly.items():
                row[columns[tuple(a+b for a, b in zip(term, shift))]] = coefficient
            rows.append(row)
    return nmod_mat(rows, prime)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prime", nargs="?", type=int, default=101)
    options = parser.parse_args()
    prime = options.prime
    determinants = [int(nmod_mat(list(rows), prime).det()) for rows in combinations(FORMS, 4)]
    assert all(determinants), determinants
    leading, polynomials = forms_for_test(prime, DIRECTION)
    matrix = macaulay(polynomials, (4, 5, 20), prime)
    rank = matrix.rank()

    # If the integration is the product itself, a grouping of its six planes
    # into two triples supplies a cubic pair. The obstruction must vanish.
    _, control = forms_for_test(prime, (1, 0, 0, 0))
    control_rank = macaulay(control, (4, 5, 20), prime).rank()
    print(json.dumps({
        "prime": prime, "direction": DIRECTION, "leading": leading,
        "determinants": determinants, "matrix": [matrix.nrows(), matrix.ncols()],
        "rank": rank, "product_control_rank": control_rank,
        "polynomials_sha256": sha256(repr([sorted(p.items()) for p in polynomials]).encode()).hexdigest(),
    }), flush=True)
    assert rank == matrix.ncols() and control_rank < matrix.ncols()


if __name__ == "__main__":
    main()
