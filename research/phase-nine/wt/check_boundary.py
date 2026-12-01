"""Exact finite checks for the window and table arguments.

Uses rational cell masses for a signed even continuous window whose square
is nonnegative at all lags by linear interpolation. This finite check
illustrates the shoulder repair and separated-tail cost; the asymptotic
theorems are proved in the accompanying notes.
"""
from fractions import Fraction as Q
from math import comb
import json


def require(ok, description):
    if not ok:
        raise ArithmeticError(description)


def mass_correlation(masses):
    return {k: sum(value * masses.get(i + k, 0)
                   for i, value in masses.items())
            for k in range(min(masses) - max(masses),
                           max(masses) - min(masses) + 1)}


def main():
    # 4*u*(L-u)+(2*u-L)^2=L^2, as coefficients of u^2,u*L,L^2.
    require(tuple(x + y for x, y in zip((-4, 4, 0), (4, -4, 1))) ==
            (0, 0, 1), "derivative of the overlap primitive")
    # Choose K=k*rho; both Gaussian exponents divided by rho meet here.
    a, K = Q(1, 5), Q(6, 5)
    mixed, exterior = a - 2*a*a/K, (1-a)**2/(4*K)
    require(K == 1+a and mixed == exterior == Q(2, 15), "Gaussian slopes")
    # The binomial moment cancellation holds coefficient by coefficient.
    for ell in range(1, 128):
        coeff = [Q((-1)**k * comb(ell, k), 2**ell) for k in range(ell+1)]
        require(sum(abs(v) for v in coeff) == 1 and sum(coeff) == 0,
                "normalized alternating binomial weights")
        require(abs(coeff[ell//2]) >= Q(1, ell+1), "central weight")
        for t in (Q(2, 3), Q(98, 99)):
            require(sum(c * t**k for k, c in enumerate(coeff)) ==
                    ((1-t)/2)**ell, "alternating moment")

    p = {8+i: Q(v, 9) for i, v in enumerate((1, 4, -1, 4, 1))}
    corr = mass_correlation(p)
    h = Q(3, 4)*sum(v*v for v in p.values())
    require(sum(p.values()) == 1 and min(p.values()) < 0, "signed mass one")
    require(sum(v*v for v in p.values())/h == Q(4, 3), "actual energy")
    require(min(corr.values()) >= 0 and sum(corr.values()) == 1,
            "nonnegative interpolated autocorrelation")

    # At shift k*h a piecewise constant shoulder has cover sum p_i*P[k+i].
    # The full translated window and support are centered at m*h/2.
    m, s0, defect_cell = 21, 6, 14
    require(all(p.get(m-1-i, 0) == v for i, v in p.items()), "symmetry")

    def preliminary(j):
        return Q(9, 10) if j == defect_cell else Q(1)

    def cover(profile, k):
        return sum(w * profile(k+i) for i, w in p.items())

    knots = range(m+2)
    deficit = max(1-cover(preliminary, k) for k in knots)
    require(deficit == Q(2, 45), "uncorrected deficit")

    def payment(j):
        return 2*deficit * sum(w for i, w in p.items() if -2 <= j-i <= s0+2)

    def corrected(j):
        return preliminary(j) + payment(j)

    require(min(p)-2 >= 0 and max(p)+s0+2 < m, "payment support")
    require(sum(v for k, v in corr.items() if abs(k) <= 2) > Q(1, 2),
            "mass used in repair")
    for k in knots:
        paid = sum(v for lag, v in corr.items() if -2 <= k-lag <= s0+2)
        require(cover(corrected, k) - cover(preliminary, k) ==
                2*deficit*paid, "shoulder convolution identity")
    require(min(cover(corrected, k) for k in knots) == 1,
            "cover between all knots by interpolation")
    # Two mirrored shoulders of length m*h and the central plateau.
    alpha = h*(2*sum(corrected(j)**2 for j in range(m)) - m)
    require(Q(4, 3)*alpha > Q(8, 9), "positive finite surplus")

    # Distinct translated autocorrelations have disjoint support for L>10.
    L, escaped = 36, Q(1, 50)
    lifting = {-L: escaped/2, 0: 1-escaped, L: escaped/2}
    separated = mass_correlation(lifting)
    c = separated[0]  # energy dilation of this disjoint-support example
    require(c == (1-escaped)**2+escaped**2/2 and c*(L-5)*h > 1,
            "outer interval beyond the ramp")
    outer_first_moment = sum(c*k*h*v for k, v in separated.items() if k > 0)
    require(outer_first_moment == c*L*h*(escaped*(1-escaped)+escaped**2/2),
            "exterior first moment after energy dilation")
    return {
        "hard_cutoff_primitive_polynomial_identity": True,
        "gaussian_exponent_over_rho": str(mixed),
        "alternating_binomial_orders": [1, 127],
        "rational_signed_window": {
            "mesh": str(h), "energy": "4/3",
            "autocorrelation_knot_mass_numerators": [int(81*corr[j])
                                                      for j in sorted(corr)],
            "before_repair_max_deficit": str(deficit),
            "after_repair_minimum_cover": "1",
            "actual_table_surplus": str(alpha),
            "displaced_mass": str(escaped),
            "weighted_positive_exterior_mass_lower_bound": str(outer_first_moment),
        },
    }


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
