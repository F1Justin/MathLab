"""Certify the two-column edge signs and the finite rank-42 interlacer obstruction."""

from flint import arb, ctx


def edge_signs():
    ctx.prec = 112
    pi = arb.pi()

    def g(x):
        return arb(1) if x == 0 else 2 * x.bessel_j(1) / x

    def dg(x):
        return arb(0) if x == 0 else -2 * x.bessel_j(2) / x

    def root(index):
        lo = (index + arb(1) / 2) * pi
        hi = (index + arb(3) / 4) * pi
        orientation = (-1) ** (index - 1)
        assert orientation * lo.bessel_j(2) > 0
        assert orientation * hi.bessel_j(2) < 0
        for _ in range(72):
            mid = (lo + hi) / 2
            sign = orientation * mid.bessel_j(2)
            if sign > 0:
                lo = mid
            else:
                assert sign < 0
                hi = mid
        return lo.union(hi)

    grid = 1024
    smallest = arb(1)
    count = 0
    for index in range(1, 162):
        c = root(index)
        if c > 500:
            break
        count += 1
        panels_per_cell = int((8*c/grid).upper().ceil().unique_fmpz())
        panels = grid * panels_per_cell
        width = c / panels
        first, second = arb(0), arb(0)
        left_f = g(c)
        left_d = dg(c)
        for j in range(1, panels + 1):
            y = j * width
            mid = y - width / 2
            mid_g, end_g = g(mid), g(y)
            middle_f, middle_d = mid_g*g(c-mid), mid_g*dg(c-mid)
            if j == panels:
                right_f, right_d = end_g, arb(0)
            else:
                right_f, right_d = end_g*g(c-y), end_g*dg(c-y)
            first += width * (left_f + 4*middle_f + right_f) / 6
            second += width * (left_d + 4*middle_d + right_d) / 6
            left_f, left_d = right_f, right_d
            if j % panels_per_cell or 4*j < panels:
                continue
            a = arb(j) / panels
            error = 16*y*(width/2)**4/180
            enclosure = (a-a*a/2)*g(c) - (1-a)*first/c - 4*second/c**2
            enclosure += arb(0, ((1-a)/c + 4/c**2)*error)
            if index == 1:
                if 4*j == panels:
                    assert enclosure*c**(arb(3)/2) > arb(1)/20
                continue
            signed = (-1)**index * enclosure*c**(arb(3)/2)
            assert signed > arb(1)/10, (index, j, signed)
            smallest = smallest.min(signed)
    assert count == 158
    assert arb(2).bessel_j(1) > arb(57) / 100
    print("Certified", count, "Bessel extrema. Minimum signed mesh value times c^(3/2):", smallest)


def finite_rank():
    from sympy import Poly, QQ, Rational, symbols

    x = symbols('x')
    X = Poly(x, x, domain=QQ)
    n = 42
    polys = [Poly(1, x, domain=QQ), X]
    for m in range(2, n + 1):
        polys.append(((2*m+1)*X*polys[-1] - (m-1)*polys[-2]).mul_ground(Rational(1, m+2)))
    base = polys[n]
    single = [base-polys[j]*polys[n-j] for j in range(n)]
    board = base + sum(single[1:11]) + sum(single[1:42])
    for i in range(1, 11):
        for k in range(i+1, 42):
            board += single[i] + single[k] - base + polys[i]*polys[k-i]*polys[n-k]

    lo, hi = Rational(993034374, 10**9), Rational(993034375, 10**9)
    assert base.diff().eval(lo) < 0 < base.diff().eval(hi)

    def positive_on(poly):
        shifted = poly.shift(lo)
        error = sum(abs(value)*(hi-lo)**power[0]
                    for power, value in shifted.terms() if power[0] > 0)
        return poly.eval(lo) > error

    assert positive_on(-base) and positive_on(board)
    intervals = board.intervals(inf=-1, sup=1)
    assert len(intervals) == n and all(multiplicity == 1 for _, multiplicity in intervals)
    print("Certified all 42 simple real zeros and the opposite Jacobi critical-point signs.")


if __name__ == '__main__':
    edge_signs()
    finite_rank()
