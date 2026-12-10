"""Check an explicit split octic witness using the quintic's Jacobian ideal."""

from hashlib import sha256
import json
from math import comb
from pathlib import Path
import sys

from flint import nmod_mat

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'phase-eleven/three-columns-and-moment-mesh/cayley'))
from check_cubic_pair import accumulate, derivative, multiply


def monomials(degree, count):
    if count == 1:
        yield (degree,)
    else:
        for first in range(degree+1):
            for tail in monomials(degree-first, count-1):
                yield (first, *tail)


def witness(prime):
    n = 5
    zero = (0,)*n
    units = tuple(tuple(int(i == j) for i in range(n)) for j in range(n))
    coefficients = (2, 3, 5, 7, 11)
    coordinates = [{unit: 1} for unit in units] + [dict(zip(units, coefficients)),
                   dict(zip(units, (-1-a for a in coefficients)))]
    elementary = [{zero: 1}, {}, {}, {}, {}, {}]
    power_sums = [{}, {}, {}, {}, {}, {}]
    for coordinate in coordinates:
        power = {zero: 1}
        for i in range(1, 6):
            power = multiply(power, coordinate, prime)
            accumulate(power_sums[i], power, 1, prime)
        for i in range(5, 0, -1):
            accumulate(elementary[i], multiply(elementary[i-1], coordinate, prime), 1, prime)
    assert not power_sums[1]
    quintic = {}
    accumulate(quintic, multiply(elementary[2], elementary[3], prime), 2, prime)
    accumulate(quintic, elementary[5], -5, prime)
    alternate = {}
    accumulate(alternate, multiply(power_sums[2], power_sums[3], prime), pow(2, -1, prime), prime)
    accumulate(alternate, power_sums[5], -1, prime)
    assert quintic == alternate
    return coefficients, quintic


def main():
    prime = int(sys.argv[1]) if len(sys.argv) > 1 else 101
    coefficients, quintic = witness(prime)
    degree = 5*(4-1)+1
    columns = {monomial: j for j, monomial in enumerate(monomials(degree, 5))}
    shifts = tuple(monomials(degree-4, 5))
    rows = 5*len(shifts)
    matrix = nmod_mat(rows, len(columns), prime)
    for i in range(5):
        partial = derivative(quintic, i, prime)
        for j, shift in enumerate(shifts):
            for term, a in partial.items():
                column = columns[tuple(e+s for e, s in zip(term, shift))]
                matrix[i*len(shifts)+j, column] = a
    rank = matrix.rank()
    print(json.dumps({'prime': prime, 'slice_coefficients': coefficients, 'quintic_terms': len(quintic),
                      'macaulay_degree': degree, 'rows': rows, 'columns': comb(degree+4, 4),
                      'rank': rank,
                      'quintic_sha256': sha256(repr(sorted(quintic.items())).encode()).hexdigest()}), flush=True)
    assert rank == len(columns)


if __name__ == '__main__':
    main()
