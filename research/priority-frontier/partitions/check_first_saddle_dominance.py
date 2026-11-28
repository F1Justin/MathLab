"""Support inequalities for all radii in the finite part of the first-saddle theorem.

NumPy proposes an angle. Arb checks every inequality that enters the proof.
"""

from math import factorial

import numpy as np
from flint import acb, arb, ctx

ctx.prec = 88
PI, ONE = arb.pi(), arb(1)
RANGES = (0, 2, 4, 6, 8, 12, 20, 36, 80, 160, 256)


def count_boxes(j, r_left, r_right, psi_left, psi_right, depth=0):
    radius = r_left.union(r_right)
    psi = psi_left.union(psi_right) * PI
    p = j - 1

    def small(angle):
        total, weight = arb(0), ONE
        for h in range(1, j):
            total += weight * (h * angle).cos()
            weight *= radius / (h + 1)
        return total

    def large(angle, small_value):
        if r_right <= j:
            total, weight = arb(0), ONE
            for h in range(j, j + 46):
                total += weight * (h * angle).cos()
                weight *= radius / (h + 1)
            tail = weight.upper() / (1 - r_right / (j + 47))
            return total + arb(0, tail)
        return ((radius * (angle.cos()-1)).exp() * (radius * angle.sin()).cos()
                - (-radius).exp() * (1 + radius * small_value))

    cap = min(PI / j, PI / (1 + r_left * (PI / j).cos()))
    assert cap < PI / p
    a_psi = small(psi)
    if small(cap) > a_psi:
        return 1
    b_psi = large(psi, a_psi)

    # Normalize the two approximate margins before ranking proposed test angles.
    r_mid = float(radius.mid())
    psi_mid = float(psi.mid())
    trials = np.linspace(0, float(cap), 201)
    powers = np.arange(1, j)
    weights = r_mid**(powers-1) / np.array([factorial(h) for h in powers], float)
    a_trial = np.cos(trials[:, None] * powers) @ weights
    a_ref = np.dot(np.cos(psi_mid * powers), weights)
    b_trial = (np.exp(r_mid*(np.cos(trials)-1))*np.cos(r_mid*np.sin(trials))
               - np.exp(-r_mid)*(1+r_mid*a_trial))
    b_ref = (np.exp(r_mid*(np.cos(psi_mid)-1))*np.cos(r_mid*np.sin(psi_mid))
             - np.exp(-r_mid)*(1+r_mid*a_ref))
    a_scale = max(1e-20, weights.sum())
    b_scale = max(1e-20, 1 - np.exp(-r_mid)*(1+r_mid*a_scale))
    margins = np.minimum((a_trial-a_ref)/a_scale, (b_ref-b_trial)/b_scale)
    for index in np.argsort(margins)[-6:][::-1]:
        test = arb(float(trials[index]))
        assert 0 <= test < PI/p
        a_test = small(test)
        if a_test > a_psi and large(test, a_test) < b_psi:
            return 1
    if depth >= 28:
        raise ArithmeticError((j, radius, psi))
    if float(r_right-r_left)/max(1, r_mid) > 3*float(psi_right-psi_left):
        mid = (r_left+r_right)/2
        return (count_boxes(j, r_left, mid, psi_left, psi_right, depth+1)
                + count_boxes(j, mid, r_right, psi_left, psi_right, depth+1))
    mid = (psi_left+psi_right)/2
    return (count_boxes(j, r_left, r_right, psi_left, mid, depth+1)
            + count_boxes(j, r_left, r_right, mid, psi_right, depth+1))


def threshold_nine():
    radius, psi = arb('10.76'), arb('.87')

    def quantities(angle):
        s, c = angle.sin_cos()
        z = radius * acb(c, s)
        a = sum(z**h / factorial(h) for h in range(1, 9))
        da = sum(h*z**h / factorial(h) for h in range(1, 9))
        return a, z.exp()-1-a, da, z*z.exp()-da

    remote_a, remote_b, _, _ = quantities(psi)
    low, high = arb('.1455'), arb('.146')

    def values(t):
        a, b, da, db = quantities(t)
        assert db.imag > 0 and da.imag > 0 and t+radius*t.sin() < PI
        x = da.imag / db.imag
        return (da-x*db).real, (remote_a-a-x*(remote_b-b)).real

    assert values(low)[0] < 60000 < values(high)[0]
    for k in range(32):
        a = low + (high-low)*k/32
        b = low + (high-low)*(k+1)/32
        assert values(a.union(b))[1] > 298
    print('threshold 9, row 60000: a remote angle gains more than 298 in logarithmic height')


if __name__ == '__main__':
    for j in range(5, 9):
        total = sum(count_boxes(j, arb(a), arb(b), ONE/(j-1), ONE)
                    for a, b in zip(RANGES, RANGES[1:]))
        print('threshold', j, 'remote boxes', total, flush=True)
    threshold_nine()
