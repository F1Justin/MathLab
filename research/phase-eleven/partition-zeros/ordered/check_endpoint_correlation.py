"""Exact small-composition checks for endpoint-correlation.md."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
import json
from math import comb, factorial


def endpoint_weights(n, j, shape):
    """Enumerate cuts, retaining the endpoint set and the Gamma tilt."""
    aux, gamma = defaultdict(Q), defaultdict(Q)
    for cuts in range(1 << (n-1)):
        sites = set()
        start = count = 0
        weight = tilt = Q(1)
        for end in range(1, n+1):
            if end < n and not (cuts >> (end-1)) & 1:
                continue
            length = end-start
            if length >= j:
                sites.add(end)
            weight /= shape * factorial(length)
            tilt *= (shape + count) / (count + 1)
            count += 1
            start = end
        key = frozenset(sites)
        aux[key] += weight
        gamma[key] += weight * tilt
    return aux, gamma


def gamma_diagonal(n, j, shape):
    """Compute the labelled Gamma row by the differentiated EGF."""
    rows = [[Q(1)]]
    for m in range(1, n+1):
        row = [Q(0)] * (m//j + 1)
        for h in range(1, m+1):
            factor = comb(m-1, h-1) + comb(m-1, h)/shape
            for k, value in enumerate(rows[m-h]):
                row[k + (h >= j)] += factor * value
        rows.append(row)
    return rows[n]


def determinant(matrix):
    value = Q(1)
    for k in range(len(matrix)):
        pivot = next((r for r in range(k, len(matrix)) if matrix[r][k]), None)
        if pivot is None:
            return Q(0)
        if pivot != k:
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            value = -value
        value *= matrix[k][k]
        for r in range(k+1, len(matrix)):
            factor = matrix[r][k] / matrix[k][k]
            for c in range(k+1, len(matrix)):
                matrix[r][c] -= factor * matrix[k][c]
    return value


def inclusion(weights, *sites):
    return sum((mass for key, mass in weights.items() if key.issuperset(sites)), Q(0))


def check_minors(n, j, shape, weights):
    a, b = [Q(1)], [Q(0)]
    for m in range(1, n+1):
        increments = [a[m-h] / (shape * factorial(h)) for h in range(1, m+1)]
        a.append(sum(increments, Q(0)))
        b.append(sum(increments[j-1:], Q(0)))
    assert a[n] == inclusion(weights)
    sites = range(j, n+1)
    count = 0
    for size in range(1, len(sites)+1):
        for indices in combinations(sites, size):
            submatrix = [[a[n-i]*b[k]/a[n] - b[max(0, k-i)]
                          for k in indices] for i in indices]
            assert determinant(submatrix)*a[n] == inclusion(weights, *indices)
            count += 1
    return count


def rayleigh(weights, i, k):
    return (inclusion(weights, i)*inclusion(weights, k)
            - inclusion(weights)*inclusion(weights, i, k))


def check_constants():
    lower, upper = Q("0.69"), Q("0.694")
    first_two = Q(2, 3) + Q(2, 81)
    assert lower < first_two < first_two + Q(2, 5*3**5) / (1-Q(1, 9)) < upper
    assert max(upper, 3*upper**2/2, 13*upper**3/6) < Q("0.725")
    assert 1 - lower - lower**2/2 - lower**3/6 < Q("0.018")
    assert Q("0.725") + Q("0.275") * Q("0.018") < Q("0.73")
    assert 1 + upper/3 + upper**2/(12*(1-upper/5)) < Q("1.279")
    assert upper**2/12 < Q("0.041")
    gap_bound = Q("0.73")*Q("1.279") + Q("0.27")*Q("0.041")
    assert gap_bound == Q("0.94474") < Q(69, 73)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the exact checks")
    check_constants()
    rows = minors = pairs = 0
    for shape in (Q(1, 3), Q(1), Q(5, 2)):
        for n in range(1, 9):
            for j in range(2, n+2):
                aux, gamma = endpoint_weights(n, j, shape)
                row = [Q(0)] * (n//j + 1)
                for sites, mass in gamma.items():
                    row[len(sites)] += factorial(n) * mass
                assert row == gamma_diagonal(n, j, shape)
                rows += 1
                minors += check_minors(n, j, shape, aux)
                if n < 2*j:
                    assert all(len(sites) < 2 for sites in gamma)
                    continue
                slope = -inclusion(gamma, j+1)*inclusion(gamma, j, 2*j)
                assert slope < 0
                delta = rayleigh(gamma, j, 2*j)
                u = 2 + abs(delta/slope)
                tilted = {sites: mass*(u if j+1 in sites else 1)
                          for sites, mass in gamma.items()}
                assert rayleigh(tilted, j, 2*j) == delta+(u-1)*slope < 0
                if shape == 1:
                    for i in range(j, n-j+1):
                        assert rayleigh(gamma, i, i+j) < 0
                        pairs += 1
                    if n == 4 and j == 2:
                        assert delta == Q(-1, 16)
    print(json.dumps({"diagonals": rows, "principal_minors": minors,
                      "ordered_pairs": pairs, "delta_24": "-1/16"}))


if __name__ == "__main__":
    main()
