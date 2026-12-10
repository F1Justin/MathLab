"""Certify the continuous contour and lag inequalities using Arb."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

from flint import arb, ctx

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[2] / "phase-eleven/endpoint-comparison/wt"))
from check_step_density import ball, branch_height, branch_value, primitive


def certify(case):
    ctx.prec = 160
    B, H, s, u0, uc, u1, A, C, e, b, tau = (
        Fraction(case[k]) for k in
        ("B", "H", "s", "u0", "uc", "u1", "A0", "C0", "e", "cut_length", "tau")
    )
    assert 1 < uc < u0 < A < C < u1 < H < s < B < 2

    y_lo, y_hi, y2_lo = map(ball, ("7.46148928", "7.46148930", "13.87905600"))
    rho_lo, rho_hi, rho2_lo = map(ball, ("2.0888430", "2.0888431", "2.6640680"))
    assert branch_value(y_lo) > 0 and branch_value(y_hi) < 0
    assert branch_value(y2_lo) > 0
    assert branch_height(rho_lo) < y_lo**2 and branch_height(rho_hi) > y_hi**2
    assert branch_height(rho2_lo) < y2_lo**2
    assert rho_hi + ball(b) < rho2_lo and rho_hi + ball(b) < (6*arb.pi()).log()
    y = y_lo.union(y_hi)
    rho = rho_lo.union(rho_hi)
    length = ball(case["half_width"])
    h = ball(case["side_height"])
    S = Fraction(case["max_tilt"])
    assert y_hi < length < y2_lo
    assert 0 < h < rho_lo < ball(S)

    v = ball(case["variance"])
    d = arb.pi()/y
    offsets = list(map(ball, case["zero_offsets"]))
    powers = list(map(ball, case["powers"]))
    coefficients = [(d*(rho+offset)).cosh() for offset in offsets]
    assert v > 0 and len(coefficients) == len(powers)
    assert all(weight > ball(".000001") for weight in powers)

    def cumulant(t):
        value = v*t*t/2
        for coefficient, power in zip(coefficients, powers, strict=True):
            value += power*((coefficient+(d*t).cosh())/(1+coefficient)).log()
        return value

    def slope(t):
        value = v*t
        for coefficient, power in zip(coefficients, powers, strict=True):
            value += power*d*(d*t).sinh()/(coefficient+(d*t).cosh())
        return value

    x_star = slope(ball(S))
    rate_star = ball(S)*x_star-cumulant(ball(S))
    side_margin = v*length**2/2-cumulant(h)+h*x_star-rate_star
    assert side_margin > 0

    def cut_margin(left, right):
        def quadratic(t):
            return v*(y*y-t*t)/2+t*x_star-rate_star

        result = min(quadratic(ball(left)).lower(), quadratic(ball(right)).lower())
        for coefficient, power in zip(coefficients, powers, strict=True):
            # The absolute value of a monotone function is largest at an endpoint.
            amplitude = max(abs((coefficient-(d*ball(t)).cosh())/(1+coefficient)).upper()
                            for t in (left, right))
            log_amplitude = amplitude.log()
            if log_amplitude < 0:
                power -= ball(".000001")
            result -= power*log_amplitude
        return result

    cut_smallest = arb(10)
    cut_count = 0
    pending = [(Fraction("2.0888430"), S, 0)]
    while pending:
        left, right, depth = pending.pop()
        margin = cut_margin(left, right)
        if margin > ball(".0001"):
            cut_smallest = min(cut_smallest, margin.lower())
            cut_count += 1
        else:
            assert depth < 18, (left, right, str(margin))
            mid = (left+right)/2
            pending.extend(((left, mid, depth+1), (mid, right, depth+1)))

    density = list(map(ball, case["density"]))
    assert all(0 < value < y_lo/(2*arb.pi()) for value in density)
    cell = (C-A)/len(density)
    bins = [(A+j*cell, A+(j+1)*cell, value) for j, value in enumerate(density)]

    def potential_upper(left, right):
        total = arb(0)
        for lo, hi, level in bins:
            near = min(right, max(left, (lo+hi)/2))
            total += level*(primitive(2*s-left-lo)-primitive(2*s-left-hi)
                            -primitive(hi-near)+primitive(lo-near))
        return total

    gain = potential_upper(-e, -e)
    j_b = ball(b*uc).upper()
    physical_margin = arb(10)
    grown = 0
    pending = [(A, C, 0)]
    while pending:
        left, right, depth = pending.pop()
        loss = potential_upper(left, right)-gain
        physical = rho*ball(left-1)-loss
        cut = ball(b*(B-right)-tau)-loss
        if physical > ball(".00001") and cut > ball(".00001"):
            j_b = max(j_b, (loss+ball(b*right)).upper())
            physical_margin = min(physical_margin, physical.lower())
            grown += 1
        else:
            assert depth < 20, (left, right, str(physical), str(cut))
            mid = (left+right)/2
            pending.extend(((left, mid, depth+1), (mid, right, depth+1)))

    def q_lower_bound(x):
        terms = (gain-ball(b*max(0,s-x)), rho*ball(e), rho*ball(1+u0), ball(b*x)-j_b)
        return min(term.lower() for term in terms)

    def rate_upper(x):
        if x <= 0:
            return arb(0)
        lo, hi = Fraction(0), S
        assert x_star > ball(x)
        for _ in range(46):
            mid = (lo+hi)/2
            if slope(ball(mid)) < ball(x):
                lo = mid
            elif slope(ball(mid)) > ball(x):
                hi = mid
            else:
                break
        return ball(hi*x)-cumulant(ball(lo))

    margins = {
        "smoothing_side": side_margin,
        "smoothing_cut": cut_smallest,
        "saddle_position": x_star-ball(B-H),
        "trim": ball(S*(B-H))-cumulant(ball(S))-rho,
        "physical_coefficients": physical_margin,
        "gain_at_B": q_lower_bound(B)-ball(tau),
        "lag_at_H": rho*ball(H-1)+q_lower_bound(H),
        "lag_at_B": rho*ball(B-1)+q_lower_bound(B)-rate_star,
    }
    if 2*H <= B+u1:
        for i, x in enumerate((2*H, B+u1), 1):
            margins[f"outer_endpoint_{i}"] = (
                rho*ball(x-H-1)-cumulant(rho)-2*rate_upper((x-2*H)/2)
            )
    assert all(value > 0 for value in margins.values()), margins
    return {
        "radius_ratio": str(B),
        "smoothing_width": str(B-H),
        "precision_bits": ctx.prec,
        "source_bins": len(bins),
        "accepted_source_intervals": grown,
        "accepted_slit_intervals": cut_count,
        "margins": {name: str(value.lower()) for name, value in margins.items()},
        "construction_exponent": str(rho/ball(B)),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parameters", type=Path, nargs="?", default=here/"repair-1.9545.json")
    args = parser.parse_args()
    print(json.dumps(certify(json.loads(args.parameters.read_text()))))
