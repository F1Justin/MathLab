# SPDX-License-Identifier: MIT
# Copyright (c) 2026 John Akwei
"""Independent exact check of the single signed even WT pair in
C. Fang, "Deterministic symmetric approximation of Sidon window-table witnesses",
Zenodo 10.5281/zenodo.24644408, file reproduce/single-window/certificate.json.

Written from the description in Section 4 of that paper, not from its verify.py.
Exact integer polynomial products via python-flint (fmpz_poly); tested with 0.9.0.
The width-seven reference energies are copied from the Akwei-Williams v05 verification
supplement (10.5281/zenodo.24326518), not from the Fang package.

usage: python3 -I -B check_single_window_flint.py path/to/certificate.json
"""
import json, sys, hashlib
from fractions import Fraction as F
from math import lcm
from decimal import Decimal, getcontext
from flint import fmpz_poly

raw = open(sys.argv[1], 'rb').read()
print("sha256", hashlib.sha256(raw).hexdigest())
d = json.loads(raw)
m, dt = d["cells_per_unit"], d["table_denominator"]
half, edge = d["window_half_masses"], d["right_edge_numerators"]

# Window: trim trailing zeros of the half array and mirror. Cells i = 0..2r-1 on [i/m,(i+1)/m).
r = len(half)
while half[r-1] == 0:
    r -= 1
W = half[:r][::-1] + half[:r]
dw = sum(W)
assert W == W[::-1] and dw > 0
v = F(2*r, m)          # declared width
sigma = 2*v            # covering length
print("m =", m, " r =", r, " width =", v, " negative window cells =", sum(x < 0 for x in W))

# Preliminary right shoulder t0(j) at right-end offsets j.
b = len(edge)//2
def t0(j):
    if j < -b: return F(1)
    if j < b:  return F(edge[j+b], dt)
    return F(0)

# Repair: Q_j = (s^2-j^2)_+^12 / sum, J = [s-1-r, s], T(j) = t0(j) + (Q*1_J)(j) / (2*10^9).
s = 3072
Qraw = [(s*s - j*j)**12 for j in range(-s+1, s)]     # index j+s-1
SQ = sum(Qraw)
pref = [0]
for x in Qraw:
    pref.append(pref[-1] + x)
def Qsum(lo, hi):                                      # sum of Q_l over lo <= l <= hi
    lo, hi = max(lo, -s+1), min(hi, s-1)
    return 0 if lo > hi else pref[hi+s] - pref[lo+s-1]
J0, J1 = s-1-r, s
def T(j):
    return t0(j) + F(Qsum(j - J1, j - J0), SQ * 2*10**9)
assert T(-r-1) == 1 and T(r) == 0                      # shoulder joins the plateau and ends at zero

# Table: centred shoulder on offsets -r..r-1, reflected to the left, 2r ones in the middle.
# Original coordinates: cells n = 0..6r-1 on [(n-2r)/m, (n-2r+1)/m), support [-v, sigma].
shoulder = [T(j) for j in range(-r, r)]
den = 1
for x in shoulder:
    den = lcm(den, x.denominator)
Sh = [int(x*den) for x in shoulder]
table = Sh[::-1] + [den]*(2*r) + Sh
assert len(table) == 6*r and table == table[::-1]

PW = fmpz_poly(W)

# (a) Window autocorrelation: piecewise linear between knots, so all coefficients >= 0 suffices.
ac = [int(c) for c in (PW * fmpz_poly(W[::-1])).coeffs()]
assert min(ac) >= 0
print("window autocorrelation: minimum coefficient", min(ac))

# (b) Cover at x = k/m, 0 <= k <= 4r: (w*t)(k/m) = (1/m) sum_i w_i t_{k+2r-1-i},
#     i.e. coefficient k+2r-1 of the polynomial product. Piecewise linear between knots.
cl = [int(c) for c in (PW * fmpz_poly(table)).coeffs()]
cover = [cl[k + 2*r - 1] for k in range(4*r + 1)]
def direct(k):
    return sum(W[i]*table[k+2*r-1-i] for i in range(2*r) if 0 <= k+2*r-1-i < 6*r)
for k in (0, 1, 2*r, 4*r-1, 4*r):                    # second evaluation order at a few knots
    assert direct(k) == cover[k]
assert min(cover) >= dw*den
print("covered knots:", len(cover), " minimum cover =", F(min(cover), dw*den))

# (c) Costs.
alpha = F(sum(x*x for x in table), m*den*den) - sigma
beta = F(m*sum(x*x for x in W), dw*dw)
aw_a = F(21409305243382221864829885109269486943, 32000000000000000000000000000000000000)
aw_b = F(324366980529321462772881218808329, 244140625000000000000000000000000)
assert 0 < alpha < aw_a and 0 < beta < aw_b and F(8, 9) < alpha*beta

getcontext().prec = 40
dec = lambda x: Decimal(x.numerator) / Decimal(x.denominator)
print("alpha =", dec(alpha), "\nbeta  =", dec(beta))
print("2 sqrt(alpha beta)   =", 2*dec(alpha*beta).sqrt())
print("width-seven minus new =", 2*dec(aw_a*aw_b).sqrt() - 2*dec(alpha*beta).sqrt())

# (d) Sufficient threshold k >= 4(1 + v sqrt(beta/alpha))^2, tested without square roots.
def sufficient(k):
    ratio = v*v*beta/alpha
    g = F(k, 4) - 1 - ratio
    return g >= 0 and g*g >= 4*ratio
k0 = next(k for k in range(1, 10**6) if sufficient(k))
assert not sufficient(k0 - 1)
print("least sufficient integer k =", k0)
print("ALL CHECKS PASSED")
