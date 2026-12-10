"""Certify the full Green and Gaussian inequalities for a piecewise constant source."""

from fractions import Fraction
import json

from flint import arb, ctx


def ball(x):
    x = Fraction(x)
    return arb(x.numerator) / x.denominator


def primitive(x):
    if x == 0:
        return arb(0)
    return ball(x) * (ball(abs(x)).log() - 1)


def branch_value(y):
    return y * y.cos() / y.sin() - 1 - (y / y.sin()).log()


def branch_height(rho):
    return (2 * rho).exp() - (1 + rho)**2


def main():
    ctx.prec = 144
    y_lo, y_hi, y2_lo = map(ball, ("7.46148928", "7.46148930", "13.87905600"))
    rho_lo, rho_hi, rho2_lo = map(ball, ("2.0888430", "2.0888431", "2.6640680"))
    cut = ball(".5752")
    assert branch_value(y_lo) > 0 and branch_value(y_hi) < 0
    assert branch_value(y2_lo) > 0
    assert branch_height(rho_lo) < y_lo**2
    assert branch_height(rho_hi) > y_hi**2
    assert branch_height(rho2_lo) < y2_lo**2
    assert rho_hi + cut < rho2_lo and rho_hi + cut < (6 * arb.pi()).log()

    A, C, X, H, s, e, B = map(
        Fraction, ("1.104874264", "1.300593112", "1.912570709",
                   "1.526109136", "1.912568709", ".036452", "1.96355")
    )
    core, start, stop = map(Fraction, ("1.025", "1.104872264", "1.300595112"))
    tau, zeta = map(ball, (".076140329", ".0000002"))
    levels = (
        ".17697973", ".39815090", ".61758592", ".92503237",
        ".61303974", ".50895087", ".45475379", ".42169079",
        ".40025257", ".38622631", ".37764469", ".37312310",
        ".37273609", ".37483323", ".38114169", ".39112342",
        ".40596462", ".42696454", ".45679512", ".50049394",
        ".56928801", ".69517258", "1.03529620", "1.15000000",
    )
    assert 1 < core < start < A < C < stop < H < s < X < B < 2
    assert max(map(Fraction, levels)) == Fraction(23, 20)
    assert ball("1.15") < y_lo / (2 * arb.pi())

    width = (C - A) / len(levels)
    bins = [(A + j * width, A + (j + 1) * width, ball(level))
            for j, level in enumerate(levels)]
    gain = sum(density * (primitive(2*s + e - lo) - primitive(2*s + e - hi)
                          - primitive(e + hi) + primitive(e + lo))
               for lo, hi, density in bins)

    def potential_upper(left, right):
        value = arb(0)
        for lo, hi, density in bins:
            # The numerator is decreasing in x. The negative log-distance
            # integral for a uniform bin attains its maximum at its midpoint.
            closest = min(right, max(left, (lo + hi) / 2))
            value += density * (primitive(2*s - left - lo) - primitive(2*s - left - hi)
                                - primitive(hi - closest) + primitive(lo - closest))
        return value

    v_lo = ball(B - H)**2 / (2 * (rho_hi + zeta))
    v_hi = ball(B - H)**2 / (2 * (rho_lo + zeta))
    cap_cut = cut * ball(X - stop) - tau
    cap_at_h = rho_lo * ball(H - 1)
    cap_at_x = rho_lo * ball(X - 1) - ball(X - H)**2 / (2 * v_lo)
    reserve = ball(".000001")
    largest_loss = arb(0)
    physical_margin = arb(10)
    accepted = 0
    pending = [(A, C, 0)]
    while pending:
        left, right, depth = pending.pop()
        loss = potential_upper(left, right) - gain
        physical = rho_lo * ball(left - 1) - loss
        if (physical > reserve and cap_cut - loss > reserve
                and cap_at_h - loss > reserve and cap_at_x - loss > reserve):
            largest_loss = max(largest_loss, loss.upper())
            physical_margin = min(physical_margin, physical.lower())
            accepted += 1
        else:
            assert depth < 18, (left, right, depth, str(physical), str(cap_cut - loss))
            midpoint = (left + right) / 2
            pending.extend(((left, midpoint, depth + 1), (midpoint, right, depth + 1)))

    outer = B + stop - 2*H
    assert outer > 0
    margins = {
        "gain": gain - tau,
        "left_truncation": rho_lo * ball(e) - tau,
        "upper_contour": cap_cut - largest_loss,
        "physical_cost": physical_margin,
        "reflected_pulses": rho_lo * ball(1 + start) - tau,
        "gaussian_slope": v_lo*(rho_lo + y_lo)**2/2 - rho_hi - zeta,
        "switch": tau - rho_hi*ball(2 - B) - zeta,
        "coarse_at_H": cap_at_h - largest_loss,
        "coarse_at_X": cap_at_x - largest_loss,
        "outer_mixed": cap_at_h - v_hi*rho_hi**2/2 - ball(outer)**2/(4*v_lo),
    }
    assert all(value > 0 for value in margins.values()), margins
    print(json.dumps({
        "radius_ratio": str(B),
        "precision_bits": ctx.prec,
        "source_bins": len(bins),
        "accepted_dyadic_intervals": accepted,
        "tilted_loss_upper": str(largest_loss),
        "margins": {name: str(value) for name, value in margins.items()},
    }), flush=True)


if __name__ == "__main__":
    main()
