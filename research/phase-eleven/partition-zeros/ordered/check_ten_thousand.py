"""Rational audit of the sufficient inequalities in gamma-ten-thousand.md.

Use only decreasing functions of j through t=1/10000, the worst allowed
inverse cutoff, and r>=2000, j<=5r+4. The recurrence induction is analytic.
"""
from fractions import Fraction as Q
from math import factorial
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exp_bounds(x):
    x = Q(x)
    assert 0 <= x <= 2
    low = sum(x**k/factorial(k) for k in range(25))
    return low, low+x**25/factorial(25)/(1-x/26)


J, r, K = 10000, 2000, 50
t, d, q = Q(1, J), Q('.1'), Q('.01')
x = Q('.7')
lo, hi = exp_bounds(x)
assert sum(x**k/factorial(k) for k in range(1, 5)) > 1
assert x/(hi-1) > Q('.69') and x/(1-1/lo) < Q('1.4')
assert J == 5*r and 2/(1-2*t) < Q('2.001')
# Weight quotient estimate through n/4; h^2/n^2 <= 1/16.
assert Q(2, 9)/(1-Q(2, 9*16)) < Q('.5')
# The ratio of consecutive terms h^4 2^h/h! is 2(h+1)^3/h^4.
assert 2*(1+Q(1, 2500))**3/2500 < Q('.01')
assert 16*2501**4*Q(2**2501, factorial(2501))/Q('.99') < Q('.001')
assert Q('.5')*Q('1.7')*Q('1.4')+Q('.001') < Q('1.2')
assert 11*exp_bounds(2)[1]+Q('.001') < 82
assert exp_bounds(Q('1.2')*t)[1] < Q('1.001')
# jb<=.1 and the initial growth conditions.
assert 1/(Q('.6')-2*t) < Q('1.7')
assert 2*Q('1.7')*d == Q('.34') < Q('.4') < Q('.6')
assert Q('1.4')/Q('.69') < Q('2.1')
assert Q('1.4')/(1-d)+1 < K*Q('.69')
assert 1+d*K < Q('.4')*K
# (6) The earlier history cost is compared to R>=(j-4)C_{s+1}/2.
assert 40*t*t*K < 1
assert 40*t*K/(1-2*t)*2*t/(1-4*t) < Q('.001')
assert Q('1.2')*Q('2.1')*t < Q('.0003')
assert 1/(1-Q('.0013')) < Q('1.01')
h = Q('.4')+t
assert 4*h/(4*h+1-3*t-h) < Q('.74')
assert 1-Q('1.01')*(Q('.74')/(1-2*t)+Q('.001')) > Q('.10')
assert 2*Q('1.4')/(1-2*t) < 3
assert Q('.69')*(1-3*t-h) > Q('.40')
# Minimum of max(1-3z,.4z-.001).
assert 1-3*Q('1.001')/Q('3.4') > Q('.10')
assert Q('.10')/Q('2.1') > q and Q('.10')/Q('1.01') > q
# (7)-(9). Short errors as a fraction of the maximum in the subsequent steps.
err = Q('1.2')*t+500*82*t*t
assert 1/(1-err) < Q('1.001') and err/(1-err) < Q('.001')
assert Q('.0003')*Q('1.01') < Q('.001')
assert 2**r > 1/q and 1/Q('1.001') > Q('.99')
# (10) and the local estimate. For l>=32 use l*4^l/(l+1)! <= 4^l/l!.
assert 100*Q(4**32, factorial(32))/(1-Q(4, 33)) < Q('.001')
tail_mass = d*(Q('.99')*r-Q('.001'))/(5*r+4)/Q('1.4')
assert tail_mass > Q('.011')
assert Q('2.5')/q <= 500
assert (1/(1-2*d)+(K+10)*(2*d)**128)/q < 150
assert 1+20*t*150 <= Q('1.3')
local_loss = Q('1.3')*2*Q('1.001')*Q('1.4')/((r-32)*q-Q('.001'))
assert local_loss < Q('.29')
early = 4*t/(Q('.8')-4*t)/(1-2*t)+40*t*K*2*t/(1-4*t)
assert early*Q('1.01')/Q('.10') < Q('.29')
# B0/j <= exp(a^2) j^-a decreases on the unit interval.
assert exp_bounds(2)[1] < J
assert exp_bounds(Q('.01'))[1]**10 < Q('.41')**10*J
assert exp_bounds(Q('.09'))[1]**10 < Q('.071')**10*J**3
assert Q('1.4')/(1-2*t) < Q('1.41')
first_losses = []
for p1, a_max, b0 in ((Q('.95'), d, Q(1)), (Q('.85'), Q('.3'), Q('.41')),
                      (Q('.69'), Q(1), Q('.071'))):
    assert b0*(a_max+t) < Q('.13')
    at_zero = Q('1.001')*b0/(b0+p1*(1-4*t))
    upper = Q('1.41')*Q('.13')
    later = Q('1.001')*upper/(upper+p1*(Q('.8')-4*t))
    assert max(at_zero, later) < p1-Q('.4')
    first_losses.append(str(max(at_zero, later)))
# (12)-(13); the exceptional weight at zero is included in the last tail.
assert Q('2.5')+20*t*K == Q('2.6')
assert Q('5.2')/Q('.69') < Q('7.54')
history = Q('2.1')/(1-d)*(Q('7.54')+Q('2.6')*(Q(4, 9)+Q(2, 3)))
# j*10^(2-j) is decreasing for j>=32 by the ratio (j+1)/(10j).
history_tail = K*10*32*d**30
assert history+history_tail < 25
# (14). Worst upper bounds on x Z, x^2 Z, the corresponding lower bound
# on Z2, and the common upper bound on (x/.7)^3 Z.
loss = Q('.000021')
assert 20*t*K*2*t/(1-2*t) < loss
assert 2*(1/Q('.69')+20*t*K) < Q('3.1')
assert Q('3.1')/(1+x) < Q('2.601') and 1/x < Q('2.601')
assert Q('2.6')*(1+t/(1-2*t)) < Q('2.601')
assert Q('.4')*(1-t/(1-t)) > Q('.3999')
for lin, sq, second in ((Q(1), x, Q('.345')),
                        (Q('1.55'), Q('3.1')*Q('.35'), Q('.46')),
                        (x*Q('2.601'), x*x*Q('2.601'), Q('.3999'))):
    assert 1-(1+t)*lin/2-loss > Q('.089')
    assert second-(1+2*t)*sq/6-loss > Q('.186')
assert (hi-1-x)/x-x/2-x*x/6+t*hi < Q('.017')
assert (1+3*t)*x**3/24 < Q('.0144')
assert Q('2.601')*Q('.017')+loss < Q('.045')
assert Q('2.601')*Q('.0144')+loss < Q('.038')
assert Q('.089')+Q('.186') == Q('.275')
assert Q('.69')-Q('1.001')*Q('.045')/Q('.275') > Q('.52')
assert Q('1.001')/Q('.52') < 2
assert Q('.69')-Q('.038')/(Q('.52')*Q('.275')) > Q('.4')
assert K*Q('.089') > Q('2.5') and K*Q('.69') > 1
assert 2*t*K < 1 and 2*t < Q('.69')
print(json.dumps(dict(min_j=J, minimum_r=r, short_error_upper=str(err/(1-err)),
                      first_failure_required_tail_below='11/1000',
                      proved_tail_lower=str(tail_mass), local_loss_upper=str(local_loss),
                      first_delay_losses=first_losses, history_bound=str(history+history_tail))))
