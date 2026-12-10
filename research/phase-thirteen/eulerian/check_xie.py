"""Reproduce selected Eulerian-square checks for Zenodo 24630779, v1."""
from functools import lru_cache
from math import comb, factorial, sqrt

from flint import acb, arb, ctx, fmpz_poly


def eulerian_rows(through):
    row = [0, 1]
    yield row
    for n in range(2, through + 1):
        row = [0] + [
            j * row[j] + (n + 1 - j) * row[j - 1]
            for j in range(1, n)
        ] + [1]
        yield row


def square_entry(row, j):
    # Eulerian inclusion-exclusion in each summand.
    total = 0
    for offset in range(j):
        base = j - offset
        subtotal = 0
        power = 1
        for k, entry in enumerate(row):
            if k >= j:
                subtotal += entry * comb(k + 1, offset) * power
            power *= base
        total += (-1)**offset * subtotal
    return total


@lru_cache(maxsize=5000)
def eulerian_entry(n, j):
    return sum((-1)**i * comb(n + 1, i) * (j - i)**n for i in range(j))


def top_defect(n, d):
    return sum(
        eulerian_entry(n, r + 1) * eulerian_entry(n - r, d - r + 1)
        for r in range(d + 1)
    )


def bulk_samples():
    ctx.prec = 128
    for n in (100, 200, 400):
        row = list(eulerian_rows(n))[-1]
        coeff = [row[k] * factorial(k) for k in range(1, n + 1)]
        largest = arb(0)
        for step in range(-13, 21):
            u = arb(step) * arb(n).sqrt() / 10
            scale = 1 + u.exp()

            def numerator(m):
                pole = acb(scale) / acb(-u, (2*m + 1) * arb.pi())
                value = acb(0)
                for c in reversed(coeff):
                    value = value * pole + c
                return abs(value * pole**2)

            dominant = numerator(0)
            partial = sum(numerator(m) / dominant for m in range(1, 9))
            if partial > largest:
                largest = partial
            if partial > arb(1) / 5:
                print("LEMMA_6_3_DIRECT_FAILURE", n, step, partial, flush=True)
        print("FINITE_POLE_SAMPLE", n, largest, flush=True)


def main():
    n, j = 2500, 27
    for row in eulerian_rows(n):
        pass
    left, right = square_entry(row, j-1), square_entry(row, j+1)
    assert right * 25**135 > left * 68**135
    print("LEMMA_6_2_SEAM_FAILURE", n, j, "e<68/25",
          "25^135*c[n,j+1] > 68^135*c[n,j-1]",
          "ratio lower bound implies -log(tau)>67.5", flush=True)

    for n in (100, 200, 400, 1000, 2000, 5000, 9000, 9999):
        maximum = min(n-2, int(1.2 * sqrt(n)) + 1)
        values = [top_defect(n, d) for d in range(maximum+2)]
        violations = []
        for d in range(1, maximum+1):
            if values[d]**2 >= 4 * values[d-1] * values[d+1]:
                continue
            # Approximation is only used for discovery. Each reported witness
            # gets the sign of its log-radius comparison certified by Arb.
            u = (arb(values[d+1]).log() - arb(values[d-1]).log()) / 2
            cutoff = arb(19) * arb(n).sqrt() / 10
            if u > cutoff:
                violations.append((d, str(u), str(cutoff)))
        print("LEMMA_7_1_FINITE_CHECK", n, maximum, violations, flush=True)

    rows = list(eulerian_rows(13))
    coefficients = [
        sum(entry * 50**(j - 1) for j, entry in enumerate(rows[k - 1]) if j > 0)
        * rows[-1][k]
        for k in range(1, 14)
    ]
    polynomial = fmpz_poly(list(reversed(coefficients)))
    roots = polynomial.complex_roots()
    nonreal = sum(multiplicity for root, multiplicity in roots
                  if not root.imag.contains(0))
    assert nonreal >= 2
    print("PROPOSITION_9_1_LIFT", "nonreal lower bound", nonreal, flush=True)
    bulk_samples()


if __name__ == "__main__":
    main()
