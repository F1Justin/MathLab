"""Rational numerical inequalities for ordered-sixty.md.

All bounds are monotone in the indicated worst cases j>=60, r>=12,
5r<=j<=5r+4. No row or root sampling.
"""
from fractions import Fraction as Q
from math import factorial
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def factorial_sum(x, first):
    """Upper bound on sum_{i>=first} x^i/(i+1)!."""
    x = Q(x)
    assert 0 <= x < 1
    return (sum(x**i/factorial(i+1) for i in range(first, 20))
            + x**20/factorial(21)/(1-x/22))


J = 60
r = 12
alpha, q, d = Q('.52'), Q('.31'), Q(7, 610)
mu, nu, eps = Q('1.4'), 1/(1-d), Q(1, 10**6)
x = Q('.7')
assert 5*r == J and J-3 == Q('.95')*J
assert sum(x**i/factorial(i) for i in range(1, 5)) > 1
assert 1/(1+factorial_sum(x, 1)) > Q('.69')
e_lower = sum(x**i/factorial(i) for i in range(10))
assert x/(1-1/e_lower) < mu
assert factorial_sum(x, 3) < Q('.017')
# Positivity under the small-mark bound; c^(-j) decreases with j.
c = Q(J-1, J)
assert Q('.35')*c**(-J)/(1-d/c) < 1
assert factorial_sum(x/c, 1) < 1
assert Q('.69') > alpha and Q('.69') > Q('.4')
# Initial comparison through the first and second r-blocks.
assert 150*d*d < 1
leak = 150*d/(1-d)/(alpha*(J-4))
assert leak < Q('.061')
for frac, target in ((Q('.2'), Q('.62')), (Q('.4'), Q('.36'))):
    used = frac/(frac+alpha*(Q('.95')-frac))
    assert 1-nu*used/Q('.939') > target
assert Q('.62')*alpha > q
assert Q('.36')/(1+Q('.061')/Q('.939')) > q
# Transfer coefficients and all endpoints including the negative tail.
assert 2*mu/Q(J+1)/(1-d) < Q('.69')
assert mu/(1-d) < 2
assert q*2**r > 1 and 1/q < 4
assert 8*d*(2*d)**(J-2)/(1-2*d) < eps
assert mu*150*4*2**(r-2)*d**(r+1)/(1-d) < Q('.001')
assert 4*(2*d)**(J-1)/(1-2*d) < Q('.001')
# For all r>=12, K increases from its value here, bounded by 1+qG.
c0, G = Q('.401')+eps/q, 1+q+q*q
assert (1+q*G)/(1+c0/r) > 1
assert G > (1+q*G)*c0/(q*r)
mark_required = mu*(1-(1-q**4)/(1+c0/r))
mark_available = Q('.35')*(r-eps)/(5*r+4)
assert mark_required < Q('.059') < Q('.065') < mark_available
# Local estimate uses the four full blocks and their initial entry.
step_early = nu/(alpha*(Q('.8')*J-4)*Q('.62')*Q('.939'))
step_late = mu*Q('1.001')/((1-eps)*(1+r*(q+q**2+q**3+q**4))-Q('.401')/q)
assert J-2-4*Q('.2')*J > 1
assert 0 < step_early < Q('.29') and 0 < step_late < Q('.29')
assert Q('.69')-Q('.29') == Q('.4')
# At a change of sign, the preceding history is geometrically summable.
k = Q('2.5')
assert k/(1-k*d) < Q('2.58')
assert k*k/(1-Q('.25'))+150 < 159
assert Q('2.58')/Q('.69') < Q('3.74')
end = (Q('3.74')+Q('2.58')/3)/(Q('.9')*alpha)
assert end+150*J*Q(1, 10)**J/Q('.35') < 10
assert d*(k+Q('15.9')) < 1
f1 = 1-159*d**2-Q('.35')*Q('2.58')
f2 = Q('.4')-159*d**3-x*x*Q('2.58')/6
assert f1 > Q('.076') and f2 > Q('.188')
assert 159*d**4/(1-d)+Q('2.58')*Q('.017') < Q('.044')
assert 159*d**4+Q('2.58')*x**3/24 < Q('.037')
assert Q('.076')+Q('.188') == Q('.264')
assert Q('.69')-Q('.044')/Q('.264') > alpha
assert Q('.69')-Q('.037')/(alpha*Q('.264')) > Q('.4')
assert 10 < 150*Q('.076')
print(json.dumps(dict(min_j=J, minimum_r=r, shift_retention=str(q),
                      run_growth=str(alpha), preceding_tail_upper=str(leak),
                      required_b_times_r_minus_eps_upper=str(mark_required),
                      available_b_times_r_minus_eps_lower=str(mark_available),
                      step_loss_upper=str(max(step_early, step_late)),
                      first_forcing_lower=str(f1), second_forcing_lower=str(f2))))
