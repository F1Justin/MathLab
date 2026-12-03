"""Fourth-node signed sums from three terminal sections and Hermite interpolation."""

import argparse
from math import comb, factorial

from check_full_second import arb, bessel_value as g, ctx, phase_nine, root


ZERO = arb(0)
ONE = arb(1)
Z_KNOTS = (0, 2, 4)
MESH = 128


def jets(x):
    return tuple(g(x, k) for k in range(5))


def primitive(a, ga, b, gb):
    total = a+b
    a_ratio, b_ratio = a/total, b/total
    A = a_ratio*b_ratio*(a-b)
    B, D = -2*a_ratio**3, 2*b_ratio**3
    cross = ga[0]*gb[0]-ga[1]*gb[1]
    value = A*cross+B*ga[1]*gb[0]+D*ga[0]*gb[1]
    derivative = ((a_ratio*(a-2*b)/total-2*A/total)*cross
                  + A*(ga[0]*gb[1]-ga[1]*gb[2])
                  - 3*B/total*ga[1]*gb[0]+B*ga[1]*gb[1]
                  + 6*a_ratio*b_ratio**2/total*ga[0]*gb[1]
                  + D*ga[0]*gb[2])
    return value, derivative


def singles(a, ga, b, gb, anchor):
    value, derivative = primitive(a, ga, b, gb)
    return value-2*anchor[1], ga[0]*gb[0]-anchor[0]+derivative-2*anchor[2]


def product_derivative(left, reflected, order):
    return sum((comb(order, p)*(-1)**(order-p)*left[p]*reflected[order-p]
                for p in range(order+1)), ZERO)


def controls(left, right):
    sides = []
    for jet, orientation in ((left, 2), (right, -2)):
        sides.append([sum((comb(k, r)*orientation**r*factorial(9-r)
                           *jet[r]/factorial(9) for r in range(k+1)), ZERO)
                      for k in range(5)])
    return sides[0]+sides[1][::-1]


def split(coefficients):
    left, right = [], []
    while len(coefficients) > 1:
        left.append(coefficients[0])
        right.append(coefficients[-1])
        coefficients = [(a+b)/2 for a,b in zip(coefficients, coefficients[1:])]
    return left+coefficients, coefficients+right[::-1]


def quarters(coefficients):
    first, second = split(coefficients)
    return (*split(first), *split(second))


def scalar_knot_data(c, anchor):
    result = []
    for knot in Z_KNOTS:
        z, y = arb(knot), c-knot
        gz, gy = jets(z), jets(y)
        source = singles(y, gy, z, gz, anchor)
        L = [anchor[1]*y-source[1]]
        for order in range(4):
            dt = (anchor[1] if order == 0 else ZERO)-product_derivative(
                gy[1:], gz, order)
            L.append((-1)**(order+1)*dt)
        result.append((z, y, gz, gy, source, L))
    return result


def row_controls(s, c, anchor, knots):
    gs, reflected = jets(s), jets(c-s)
    source_s = singles(s, gs, c-s, reflected, anchor)
    by_group = [[], []]
    for z, y, gz, gy, source_y, _ in knots:
        gap = jets(y-s)
        convolution = -2*reflected[1]-primitive(z, gz, y-s, gap)[0]
        for group in (0, 1):
            early = (anchor[1] if group else ZERO)-gs[group]*reflected[0]
            row = [(y-s)*early-source_y[group]+source_s[group]
                   + gs[group]*convolution]
            for order in range(4):
                dt = ((early if order == 0 else ZERO)
                      - product_derivative(gy[group:], gz, order)
                      + gs[group]*product_derivative(gap, gz, order))
                row.append((-1)**(order+1)*dt)
            by_group[group].append(row)
    return [[controls(jets_at[0], jets_at[1]), controls(jets_at[1], jets_at[2])]
            for jets_at in by_group]


def quadratic_cost(x, y, group, local):
    h = arb(8)/1000
    area = x*(y-x/2)
    if group == 0:
        bulk = (arb(694)/1000+arb(15)/100*x)*x*x if local else arb(266)/10
        edges = ((arb(156)/100+arb(401)/1000*x+arb(42)/1000*x*x)*x
                 if local else 3*(y-x)+arb(236)/100)
        return h*(bulk+edges/2)+h*h*(10*area+6*x)
    bulk = (arb(36)/10+arb(55)/100*x)*x if local else arb(36)
    edges = ((arb(57)/100+arb(43)/100*x+arb(6)/1000*x*x)*x
             if local else arb(116)/100*(y-x)+3)
    return h*(bulk+edges/2+arb(25)/10)+h*h*(23*area+6*x)


def main():
    from compute_guard import require_worker
    require_worker()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quadratic", action="store_true",
                        help="use the quadratic transfer at theta up to 0.008")
    args = parser.parse_args()
    ctx.prec = 96
    c = root(4)
    anchor = list(jets(c))
    anchor[0] = ZERO
    knots = scalar_knot_data(c, anchor)
    Lmin = min(v.lower() for i in (0, 1)
               for piece in quarters(controls(knots[i][-1], knots[i+1][-1]))
               for v in piece)-arb(512)/factorial(10)
    print("fourth terminal dL lower", Lmin)
    assert Lmin > arb(21)/100

    h = ONE/MESH
    theta = arb(12)/10000
    sums = [[[ZERO for _ in range(10)] for _ in range(2)] for _ in range(2)]
    minima = [None, None]
    for k in range(13*MESH):
        middle = (arb(k)+ONE/2)*h
        row = row_controls(middle, c, anchor, knots)
        x = (k+1)*h
        for group in (0, 1):
            for band in (0, 1):
                totals = sums[group][band]
                for i in range(10):
                    totals[i] += h*row[group][band][i]
                if k+1 < (MESH//4 if args.quadratic else MESH//8):
                    continue
                # One-sided bounds at each lattice site imply the entire next
                # cell by linear interpolation, with a uniform curvature debit.
                debit = x*h*h*140/24+71*h*h/8+x*arb(1024)/factorial(10)
                modes = (3, 4) if args.quadratic else ((0, 1) if group == 0 else (2,))
                for mode in modes:
                    if mode == 0 and k+1 > MESH+2:
                        continue
                    if mode == 1 and k+1 < MESH-1:
                        continue
                    if mode == 3 and k+1 > 3*MESH:
                        continue
                    if mode == 4 and k+1 < 3*MESH:
                        continue
                    adjusted = []
                    for i, total in enumerate(totals):
                        y = c-(2*band+arb(2*i)/9)
                        if args.quadratic:
                            cost = quadratic_cost(x, y, group, mode == 3)
                        else:
                            cost = theta*(26*x*x if mode == 0 else
                                          x*((arb(526)/100 if mode == 1 else 8)*(y-x/2)
                                             +(arb(15)/10 if mode == 1 else arb(29)/10)))
                        adjusted.append(total-cost-debit)
                    for part, piece in enumerate(quarters(adjusted)):
                        # Include both endpoints whenever the intervening
                        # x-cell has a physical point for this z range.
                        if x-h+2*band+arb(part)/2 > c:
                            continue
                        value = min(item.lower() for item in piece)
                        if minima[group] is None or value < minima[group][0]:
                            minima[group] = (value, k+1, mode, band, part)
    print("three terminal sections; X panels", 13*MESH, "signed lower slacks", minima)
    assert all(entry[0] > 0 for entry in minima)


if __name__ == "__main__":
    main()
