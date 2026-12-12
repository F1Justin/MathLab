"""Exact constants and multiplier inequalities for ordered-medium.md."""
from fractions import Fraction as F
from math import factorial
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

lo, hi = F(".69314718"), F(".69314719")
x, eta, tau = F(".694"), F(".4"), F(".05")
beta = F(".48")
minimum_j, maximum_j = 15, 59


def upper_sum(z, start=0, shift=0):
    """Upper bound for sum z**i/(i+shift)! from i=start."""
    return (sum(z**i / factorial(i+shift) for i in range(start, 25))
            + z**25 / factorial(25+shift) / (1-z/(26+shift)))


assert upper_sum(lo) < 2
assert sum(hi**i / factorial(i) for i in range(15)) > 2
assert upper_sum(x, 1, 1) < F(".45")
assert x * upper_sum(x) < F("1.40")
assert hi * upper_sum(hi) < F("1.39")
assert lo * sum(lo**i / factorial(i) for i in range(14)) > F("1.386")
assert hi**2 * upper_sum(hi) / 2 < F(".49")
assert upper_sum(2*x) < 5
assert upper_sum(x/eta) < 9
assert upper_sum(x, 3, 1) < F(".017")

# The renewal bounds use the exceptional term D_0 and the saving at D_1.
D = [F(1)]
for n in range(1, 6):
    D.append(sum(x**h / factorial(h) * D[n-h] for h in range(1, n+1)))
    assert D[n] < F(".73")
assert F(".27") * x/6 < F(".73") - x

d = x/(minimum_j+1)
assert x+d < F(".8") and F(".73")/(1-d)+F(".27")*d**2 < F(".8")
assert 2/F(minimum_j+1) < lo
assert F(".693") - eta == F(".293")
assert F(".293") * F("3.42") > 1
assert eta > tau
assert 1 / (1-d/eta) < F("1.13")
assert F("1.13") / (eta-tau*F("1.13")) < F("3.4")
assert 1-x/(2*eta) >= F(".132")
assert eta-x*x/(6*eta) >= F(".199")
assert F(".017")/eta + F("3.4")*tau**3/(1-tau) < F(".043")
assert x**3/(24*eta) + F("3.4")*tau**3 < F(".036")
assert F(".043") < F(".13")*F(".331")
assert F(".693") - F(".13") > F(".56")
assert F(".693") - F(".036") / (F(".56")*F(".331")) > eta
assert F(".56")*(minimum_j-3)-tau/(1-tau) > F("2.42")


def retention(length, h):
    prefix = F(".8")*h+F(".2")
    suffix = F(".56")*(length-h)
    assert 1 <= h < length
    assert tau**h / (1-tau) <= suffix / prefix
    return suffix/(suffix+prefix)


def multiplier(j):
    """Construct exact interval bounds and the rational part of B."""
    r, N = j-3, 2*j-2
    p_lo = [lo**k/factorial(k) for k in range(j)]
    p_hi = [hi**k/factorial(k) for k in range(j)]
    q_lo = [F(1)]
    for i in range(1, N):
        q_lo.append(q_lo[-1]*lo/(j+i))
    low, high = [], []
    for n in range(N+j-1):
        def short(p, a):
            return sum(p[h]*a[n-h] for h in range(1, min(j-1,n)+1))
        if n < r:
            low.append(eta**n + short(p_lo, low))
            high.append(eta**n + short(p_hi, high))
        elif n == r:
            low.append(F(0))
            high.append(F(0))
        else:
            delay = beta/j * sum(q_lo[k]*low[n-j-k] for k in range(n-j+1))
            need = short(p_hi, high) - delay
            if n >= N:
                assert need <= 0, (j, n, str(need))
            value = eta**n + max(F(0), need)
            low.append(value)
            high.append(value)
    assert low[r+1]-eta**(r+1) > F(".3")
    assert (eta-tau)*lo > tau**2
    assert (eta-tau)*F(".3") > eta**(r+1)
    assert beta/j > 9*eta**j
    return max(k for k in range(N) if high[k] > eta**k)


records = []
for j in range(minimum_j, maximum_j+1):
    c, dj = F(j-1,j), x/(j+1)
    # Small marks. At the first delayed step use W_j=1-b.
    assert F(1)-F(".307")/c > F(".671")
    assert 1-F(".671")*F(".386") < F(".742")
    assert upper_sum(x/c, 1, 1) < 1
    B = F(".742")/(1-dj/c) + F(".258")*(dj/c)**2
    assert B >= x+dj/c
    assert beta*B < c**(j-1), j
    # Pre-run tails.
    assert 5*j/(beta*2**j) + 2*dj/(1-2*dj) < 1
    theta = 2*x/(2*j+1)
    assert theta < F(".05")
    assert x/(j+2)/(1-2*theta) < tau
    # Prefix and suffix comparisons on the first two blocks.
    assert F(".87")*retention(j, 1)*F("1.31") > 1
    assert F("1.31")*(dj**(j-1)+dj**j) < F(".001")
    S = sum(retention(j, h) for h in range(1, j-2))
    T = sum(retention(j-1, h) for h in range(1, j-2))
    first = (F(".87")*S-F(".49"))/F("1.39")-tau/(1-tau)
    next_one = (T-F(".49")*F("1.31"))/(F("1.39")*F("1.001"))-tau/(1-tau)
    assert first > F("2.42") and next_one > F("2.42"), j
    records.append((j, multiplier(j), first, next_one, beta*B/c**(j-1)))

print(json.dumps(dict(minimum_j=minimum_j, maximum_j=maximum_j,
                      first_mass_lower=str(min(v[2] for v in records)),
                      second_mass_lower=str(min(v[3] for v in records)),
                      small_mark_loss=str(max(v[4] for v in records)),
                      last_excess_by_j=[v[1] for v in records])))
