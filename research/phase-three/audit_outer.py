"""Compare compactified Arb coefficients against the original integer row recurrence."""
from collections import deque
from math import comb, factorial

from flint import arb, ctx, fmpq, fmpz_poly

from outer_roots import DEGREE, PRECISION, coefficient_rows


def check(j):
    base = 2000 // j
    degrees = (base, base+1, 2*base)
    samples = {j*m+s for m in degrees for s in range(j)}
    rows = deque([fmpz_poly([1])], maxlen=j)
    exact = {}
    for n in range(max(samples)):
        new = rows[-1] + rows[-1].derivative().left_shift(1)
        for h in range(1, min(j-2,n)+1):
            new += comb(n,h)*rows[-1-h]
        if n >= j-1:
            new += comb(n,j-1)*rows[-j].left_shift(1)
        rows.append(new)
        if n+1 in samples:
            exact[n+1] = new
    c = fmpq(factorial(j), (j+1)**j)
    for s, polys in coefficient_rows(j, base):
        for m in degrees:
            n = j*m+s
            row = exact[n]
            scale = fmpq(factorial(m)*factorial(j)**m, factorial(n))*fmpq(j+1,m)**s
            y = arb(base)/m
            for ell, p in enumerate(polys):
                target = row[m-ell]*scale / (c*m**(j+1))**ell
                assert p(y).contains(target), (j,s,m,ell)
    print(f"j={j}: exact normalization for {len(samples)} rows and {DEGREE+1} coefficients per row")


if __name__ == "__main__":
    ctx.prec = PRECISION
    for j in range(5,9):
        check(j)
