"""Rational margins for fixed-shapes.md and finite-reduction.md."""
from fractions import Fraction as Q
from math import factorial
import json

if not __debug__:
    raise RuntimeError("Assertions are required")


def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(21))


e = exp_lower(Q(1))
assert 3*e/8 > 1
qmax = Q(708, 1000)
assert 2*qmax**2 > 1 and exp_lower(1-qmax) > Q(4, 3)
assert exp_lower(Q(2)) > 7 and 1/(4*(1+Q(7, 10))) < Q(3, 20)
assert (Q(1, 4)+Q(3, 20))*Q(3, 2) == Q(3, 5) < Q(17, 28)
t = Q(1, 7)
coef = (t*(1+t)/(1-t)**3+4*t/(1-t)**2+4/(1-t))/6
assert coef == Q(77, 81) < 1
# exp(-v) >= cos(theta) >= 1/sqrt(2), two sinc factors.
assert 2*Q(7, 10)**2 < 1
assert Q(7, 10)*(1-Q(1, 12))*(1-Q(22, 7)**2/96) > Q(1, 2)
assert Q(22, 7)**2 < 16
# log 2 = 2 atanh(1/3).
log_lower = 2*sum(Q(1, (2*k+1)*3**(2*k+1)) for k in range(4))
assert Q(7, 4)*log_lower-1 > Q(1, 5)
print(json.dumps({"coefficient_tail": str(coef), "comparison_margin": str(Q(17, 28)-Q(3, 5)),
                  "log_two_lower": str(log_lower)}))
