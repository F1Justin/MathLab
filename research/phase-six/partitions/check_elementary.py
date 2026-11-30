"""Exact checks for the scope of two proposed elementary conditions."""

from fractions import Fraction
from math import factorial, prod

from flint import fmpq, fmpq_mat, fmpq_series


def first_hermite_minors(n, j, rank):
    m, residue = divmod(n, j)
    last = 2 * rank - 2
    precision = residue + j * last + 1
    small = fmpq_series([0] + [fmpq(1, factorial(h)) for h in range(1, j)], prec=precision)
    large = fmpq_series([fmpq(factorial(j), factorial(j + h)) for h in range(precision)],
                        prec=precision)
    small = small.exp()
    q = [(small * large**(m - h))[residue + j*h] * prod(range(m-h+1, m+1))
         for h in range(last + 1)]
    # Newton sums for the roots of P(j! t), obtained from m - z Q'(z)/Q(z).
    sums = [fmpq(m)]
    for k in range(1, last + 1):
        sums.append(-(k*q[k] + sum(q[i]*sums[k-i] for i in range(1, k))) / q[0])
    return [fmpq_mat([[sums[i+k] for k in range(size)] for i in range(size)]).det()
            for size in range(1, rank + 1)]


def main():
    # Degrees and values at 1 are those of the (n,p)=(8,6) column for r=3.
    z = -51
    lower = lambda t: 49 + 3*t
    upper = lambda t: 10 + 4010*t + 120*t*t
    old_root = Fraction(-49, 3)
    assert upper(old_root) < 0 and lower(z) + 2*(1-z) == 0
    assert upper(z) + 10*(1-z)*lower(z) == 53540
    assert Fraction(240, 4010) < Fraction(3, 49) < Fraction(4010, 10)
    print("Qualitative interlacing, Bell totals and likelihood-ratio bounds fail to close deactivation.")

    minors = first_hermite_minors(18420, 9, 12)
    if any(minor <= 0 for minor in minors):
        raise ArithmeticError("A leading Hermite minor was expected to be positive")
    print("n=18420, j=9: the leading Hermite minors of orders 1 through 12 are all positive.")


if __name__ == "__main__":
    from flint import ctx

    if not __debug__:
        raise SystemExit("Run without -O.")
    ctx.cap = 205
    main()
