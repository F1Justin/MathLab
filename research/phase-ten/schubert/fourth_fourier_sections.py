"""Univariate polynomial primitives for the finite fourth-node Fourier reduction."""

from functools import lru_cache
from math import comb, factorial

from check_full_second import arb, ctx, root
from flint import arb_poly


ORDER = 96


def fourth_root():
    # The general checker isolates with 75 bisections. Polynomial translations
    # in several directions also need a narrow radius on this shared constant.
    certified = root(4)
    assert certified > 13 and certified < 14
    lo, hi = arb(13), arb(14)
    for _ in range(min(ctx.prec-40, 260)):
        mid = (lo+hi)/2
        value = mid.bessel_j(1)
        if value < 0:
            lo = mid
        elif value > 0:
            hi = mid
        else:
            raise ArithmeticError("fourth Bessel zero sign")
    refined = lo.union(hi)
    assert certified.contains(refined)
    return refined


def polysum(terms):
    return sum(terms, arb_poly([]))


def affine(poly, constant, slope=1):
    linear = arb_poly([constant, slope])
    result = arb_poly([])
    for coefficient in reversed(poly.coeffs()):
        result = result*linear+coefficient
    return result


def primitive(poly):
    return arb_poly([0]+[a/(i+1) for i, a in enumerate(poly.coeffs())])


def convolution(p, q):
    p = arb_poly([a*factorial(i) for i, a in enumerate(p.coeffs())])
    q = arb_poly([a*factorial(i) for i, a in enumerate(q.coeffs())])
    return arb_poly([0]+[a/factorial(i+1) for i, a in enumerate((p*q).coeffs())])


def derivatives(p, order):
    values = [p]
    for _ in range(order):
        values.append(values[-1].derivative())
    return values


def constant(value):
    return arb_poly([value])


def bessel_polynomial():
    coefficients = [arb(0)]*(ORDER+1)
    for k in range(ORDER//2+1):
        coefficients[2*k] = arb((-1)**k)/(4**k*factorial(k)*factorial(k+1))
    return arb_poly(coefficients)


class FiniteKernel:
    def __init__(self, numerator, denominator, mask, c):
        h = self.h = arb(numerator)/denominator
        start = self.start = (0, 1, 2, 2)[mask]
        self.U = start*h
        self.c = c
        self.mask = mask
        g = bessel_polynomial()
        base = g+(7*g+g.derivative().derivative())*(h*h/24)
        xi = c if numerator == 0 else c+3*(1-h*h.cos()/h.sin())/(8*c)
        long = affine(base, 3*h/2)
        if mask == 0:
            forward = long
        elif numerator == 0:
            forward = g.derivative()
        else:
            first = (long-affine(base, h/2)*h.cos())*(1/h.sin())
            both = first+affine(base, -h/2)*(h.sin()/4)
            forward = (first if mask == 1 else both if mask == 3
                       else (both+affine(first, -h)*h.cos())*(arb(1)/2))
        reverse = affine(base, xi, -1)
        self.b = derivatives(long, 7)
        self.f = derivatives(forward, 5)
        self.r = derivatives(reverse, 5)
        self.single = derivatives(forward*reverse, 5)
        self.drift = arb(0) if mask == 0 else forward(xi-3*h/2)

    def sections(self, y):
        h = self.h
        coefficients = (arb(1), h/2, h*h/12)
        reflection = affine(self.r[0], y, -1)
        late = []
        for shift in range(3):
            late.append(affine(convolution(self.b[shift], reflection), y, -1))
        left = polysum(coef*self.f[k] for k, coef in enumerate(coefficients))
        single = polysum(coef*self.single[k] for k, coef in enumerate(coefficients))
        single_integral = primitive(self.single[0])
        row = ((constant(self.drift)-single)*arb_poly([y, -1])
               -constant(single_integral(y))+single_integral
               + left*late[0]-(self.f[0]*(h/2)+self.f[1]*(h*h/6))*late[1]
               + self.f[0]*(h*h/12)*late[2])

        at_y = [affine(v, y, -1) for v in self.b]
        by0 = [v(arb(0)) for v in self.b]
        ry = [v(y) for v in self.r]
        fyry = [v(y) for v in self.single]

        @lru_cache(None)
        def part(i, j, diagonal):
            value = constant(self.drift if i == j == 0 else 0)
            if j == 0:
                value -= self.single[i]
            if i == 0:
                value -= self.single[j] if diagonal else constant(fyry[j])
            for a in range(i+1):
                for b in range(j+1):
                    gap_order, end_order = i-a+b, j-b
                    term = (self.f[a]*self.r[end_order]*by0[gap_order] if diagonal else
                            self.f[a]*at_y[gap_order]*ry[end_order])
                    value += term*(comb(i, a)*comb(j, b)*(-1)**(i-a))
            return value

        # Integrate L_t by parts. L_s acts with the lower endpoint held fixed.
        for j, coef_t in ((0, h/2), (1, h*h/12)):
            row += polysum(coef_s*coef_t*(part(i,j,False)-part(i,j,True))
                           for i, coef_s in enumerate(coefficients))
        row -= polysum(coef_t*((h/2)*part(0,j,True)
                              +(h*h/12)*(2*part(1,j,True)+part(0,j+1,True)))
                       for j, coef_t in enumerate(coefficients))
        result = [row]
        for r in range(1, 5):
            result.append(polysum((-1)**r*cs*ct*part(i, r-1+j, False)
                                  for i, cs in enumerate(coefficients)
                                  for j, ct in enumerate(coefficients)))
        part.cache_clear()
        at_cut = []
        for item in result:
            integrated = primitive(item)
            at_cut.append(integrated-constant(integrated(self.U)))
        return at_cut

    def direct(self, first, second):
        h = self.h
        A = [self.b[0](j*h) for j in range(second+1)]
        F = [self.f[0](j*h) for j in range(second+1)]
        R = [self.r[0](j*h) for j in range(second+1)]
        return h*h*sum((self.drift-F[j]*R[j]-(F[k]-F[j]*A[k-j])*R[k]
                        for j in range(self.start+1, first+1)
                        for k in range(j+1, second+1)), arb(0))


def check_samples(only_mask=None):
    from check_fourth_sections import jets, row_controls, scalar_knot_data
    ctx.prec = 256
    c = fourth_root()
    masks = range(4) if only_mask is None else (only_mask,)
    zero_step_masks = [mask for mask in masks if mask in (0, 1)]
    if zero_step_masks:
        anchor = list(jets(c))
        anchor[0] = arb(0)
        old = row_controls(arb(1), c, anchor, scalar_knot_data(c, anchor))
        for mask in zero_step_masks:
            kernel = FiniteKernel(0, 1, mask, c)
            for knot in (0, 2, 4):
                value = kernel.sections(c-knot)[0].derivative()(arb(1))
                reference = old[mask][0 if knot < 4 else 1][0 if knot == 0 else -1]
                assert abs(value-reference) < arb(1)/10**9
    for mask in masks:
        kernel = FiniteKernel(1, 12, mask, c)
        x, y = 12*kernel.h, 140*kernel.h
        result = kernel.sections(y)[0](x)
        direct = kernel.direct(12, 140)
        length = x-kernel.U
        area = length*(y-(x+kernel.U)/2)
        assert abs(result-direct) < arb(22)/100*kernel.h**4*(area+length)
        print("finite Fourier row mask", mask, "surrogate", result,
              "direct lattice discrepancy", abs(result-direct))


if __name__ == "__main__":
    import argparse
    from compute_guard import require_worker
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mask", type=int, choices=range(4),
                        help="check only this raw short mask")
    args = parser.parse_args()
    require_worker()
    check_samples(args.mask)
