"""Exact margins in ordered-direct.md and gamma-direct.md.

These are the numerical sufficient conditions in the proofs. All comparisons
are at the indicated endpoint using nonnegative upper bounds in 1/j and 1/r.
The induction on sign runs, including the passage to all row indices, is in
the text. No polynomial roots or rounded transcendental values are used.
"""
from fractions import Fraction as Q
from math import factorial
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exp_bracket(x):
    """Taylor through degree 24 with a geometric upper tail for 0 <= x <= 2."""
    assert 0 <= x <= 2
    s = sum(x**i / factorial(i) for i in range(25))
    return s, s + x**25 / factorial(25) / (1 - x/26)


def factorial_tail(first):
    """Upper bound for sum_{i>=first} 2^i P_i via P_i <= 1.45/(i+1)!."""
    return Q('1.45') * Q(2**first, factorial(first+1)) / (1-Q(2, first+2))


def shared_bounds():
    x = Q('.7')
    el, eu = exp_bracket(x)
    assert sum(x**i / factorial(i) for i in range(1, 5)) > 1
    assert x/(eu-1) > Q('.69')
    assert x/(1-1/el) < Q('1.4')
    assert 1/Q('.69') < Q('1.45') and x*Q('1.4')/2 < Q('.5')
    # For k>=1, sum x^k/(k+1)!; then discard the first two summands.
    s1 = (eu-1-x)/x
    s3 = s1-x/2-x*x/6
    assert s1 < Q('.45') and s3 < Q('.017')
    # Extra factor (1+k/j) in the Gamma short forcing.  k/(k+1)! <= 1/k!.
    assert s1+eu/10**8 < Q('.451') and s3+eu/10**8 < Q('.017')
    # Two local comparisons in the final short history.
    assert 2/Q('.999')**32 < Q('2.07')
    assert Q('2.07')*Q('.4') + Q('.001') < Q('.85')
    assert Q('.69') - Q('.001')/Q('.15') > Q('.5')
    assert Q('.69')*Q('.999') > Q('.5')
    return s3


def ordered(s3):
    # For j>=J take r=floor(j/32), j/33 <= r <= j/32.  Bernoulli gives
    # (1-.2/j)^j >= .8, so the following is a uniform geometric bound.
    J, K = 10**8, 10**4
    t, q, d = Q(1, J), Q(1, 16), Q(1, 10)
    rr, rinv = Q(1, 32), 33*t
    assert 32*33 <= J and rinv < Q(1, 64)
    assert 1/Q('.8')/(1-t/(1-Q('.2')*t)) < Q('1.3')
    assert Q('1.3')*Q('.1') < Q('.2') and Q('.4')/Q('.8') < 1
    assert 1+2*Q('.4') == Q('1.8') and K*t*t < 1
    # (2), short run. The final leakage uses j*10^(-j) <= 32*10^(-32)
    # since (j+1)/(10j) <= 1/5.  Also jb>.1.
    assert 2/(1-d)+2*d*K < 2003 < K
    assert 2/(1-t)+2*K*t < Q('2.01')
    assert Q('2.01')/Q('.69') < 3
    assert 6/(1-d)**2 + 20*K*32*d**32 < 8
    # (4)-(5): old leakage and one or two initial blocks, normalized by R.
    leak = 4*K*t*t/(1-4*t)
    assert leak < Q('.001') and 1-leak > Q('.99')
    first = 2*(rr+t)/(1-rr-4*t)
    two = 2*(2*rr+t)/(1-2*rr-4*t)
    assert first < Q('.07') and two < Q('.14')
    assert first/(1-t)+leak < Q('.08')
    assert 1-Q('.08')/Q('.99') > Q('.90')
    assert 1+leak/Q('.99') < Q('1.1')
    assert 1-(two/(1-t)+leak)/Q('.99') > Q('.80')
    assert Q('.90')/(2*Q('1.8')) > q and Q('.8')/Q('1.1') > q
    # (7)-(8): 16^ceil(l/r) <= 16*2^l and r>=64.
    assert 2**64 >= 16
    assert K*16*(2*d)**64 < 1
    assert 16/((1-d)*(1-16*d**64))+1 < 20
    # sum_{l>r} 16*2^l sum_{i>=l} P_i <= 32 sum_{i>r}2^i P_i
    assert 32*factorial_tail(65) < 1 and 16*Q('.5')+1 < 10
    assert 2*rr+40*t < 1 and Q('.5')+Q('1.4') < 4
    assert Q('1.4')/(q-10*rinv) < 24
    assert 4/(1-q) < 5
    # The 31 full blocks and one last block fit since 32*r <= j.
    block_required = Q('1.4')*q**31+360*rinv
    block_available = Q('.1')/33
    assert block_required < block_available
    # (9)-(10): direct loss per step and factorial right tail.
    early = 2*t/(1-rr-4*t)/(1-t) + 2*K*t*t/(1-4*t)
    assert early/Q('.89') < Q('.001')
    assert Q('.90')*Q('.99') >= Q('.89')
    assert 1+20*t < Q('1.01')
    late = Q('1.01')*24*rinv
    assert late < Q('.001') and 16/Q('.999')**2 < 32
    assert 32*factorial_tail(33) < Q('.001')
    assert 1/(Q('.999')*Q('.15')) < 8 and Q('1.8')*2 < 8
    assert 20*8 == 160 and 2+160*d == 18
    assert 160/(1-10*t) < 161 and 2+160*t < Q('2.01')
    assert 2*(3/(1-d)+161*d/(1-d)) < 43
    assert 18*10*32*d**31 < 1 and 43+1 < 100
    # New run forcing.  The tail before u has multiplier 10 K j^(-k-1).
    z = Q('2.01')
    assert 2+10*K*t < z
    assert 1-10*K*t*t-z*Q('.7')/2 > Q('.28')
    assert Q('.5')-10*K*t**3-z*Q('.7')**2/6 > Q('.32')
    assert 10*K*t**4/(1-t)+z*s3 < Q('.04')
    assert (Q('.69')-Q('.5'))*Q('.60') > Q('.04')
    assert Q('.69')-Q('.04')/Q('.30') > Q('.5')
    assert 100 < K*Q('.28') and K*t < 1
    print(json.dumps(dict(
        ordered_j=J, minimum_r_over_j='1/33', small_jb='1/10',
        first_failure_required_b_r_upper=str(block_required),
        first_failure_available_b_r_lower=str(block_available),
        loss_per_step_upper=str(late), loss_budget='1/1000')))


def gamma():
    # exp(a^2) j^(-a) falls on [0,1] because j>exp(2). For a>=.05
    # evaluate at a=1/20, using the twentieth power to certify j^(-1/20).
    J, K = 10**100, 10**20
    threshold = Q(1, 20)
    assert J > exp_bracket(Q(2))[1] and J == (10**5)**20
    assert exp_bracket(threshold**2)[1] < Q('1.01')
    b0 = Q('1.01')/10**5
    t, q, d = Q(1, J), Q(1, 10**7), Q(1, 10)
    rr, rinv = Q(1, 64), 65*t
    tiny, eps = Q(1, 10**50), Q(1, 10**20)
    assert J*t >= 1 and 64*65*t < 1 and rinv < Q(1, 128)
    # (2): second plus third raw moments of the exponential series.
    assert 4*7*exp_bracket(Q(1))[1] < 100
    assert 4*(6+22)*exp_bracket(Q(2))[1] < 10**4
    assert exp_bracket(100*t)[1] < Q('1.001')
    # (4)-(5): total B <= 2j*d_j/d_{2j} <= 4j.
    assert 2*2 == 4 and 20*t < 1
    assert (1/Q('.9'))/(1-2*t/Q('.9')) < 2
    assert 8*Q('.001') < Q('.1') and Q('.4')/Q('.9') < 1
    assert Q('1.4')/Q('.69') < Q('2.1') and 1+Q('2.1')*Q('.4') < 2
    # Initial comparison around g. R contains at least B_{s+1} C_{s+1}.
    assert 40*K*t*t < 1 and 40*K*t/(1-2*t) < tiny
    assert 100*Q('2.1')*t < tiny and 1/(1-2*tiny) < Q('1.01')
    assert 2*(2*rr+t)/(1-2*rr-4*t) < Q('.07')
    assert 2*Q('.07')/(1-2*t)+tiny < Q('.15')
    assert 1-Q('.15')*Q('1.01') > Q('.8')
    assert Q('.69')*(1-3*t) > Q('.68')
    assert Q('1.4')**2 == Q('1.96')
    assert Q('1.96')*Q('1.01')/Q('.68') < 3
    assert Q('1.4')*(1+4*t)*4 < 6
    assert Q('.69')*(1-2*rr-4*t) > Q('.65')
    # max(1-6z,.65 z-2 tiny) is least at the two lines' intersection.
    assert 1-6*(1+2*tiny)/Q('6.65') > Q('.09')
    assert Q('.09')/(2*Q('2.1')) > q and Q('.09')/Q('1.01') > q
    # (8)-(16). The extra factor two permits the last comparison at u+1.
    assert q*2**128 > 1
    short = 2*10**4*t/q
    assert short/(1-short) < eps and 1/(1-short) < Q('1.000001')
    # Geometric backward tail and additional initial weight, for p-s>=128.
    assert (1/(1-2*d)+(K+10)*(2*d)**128)/q < 10**8
    # sum_{d>=1}2^d sum_{i>=d}P_i <= 2 sum_{i>=1}2^i P_i
    boundary = 2*factorial_tail(1)/q
    assert boundary+Q('.5') < 10**9
    assert Q('1.4')*(1+eps) < Q('1.41')
    assert Q('1.41')/(1-10**9*rinv/q) < 2
    assert 1/Q('1.000001') > Q('.99')
    block_available = Q('.001')/65
    block_loss = 2*10**9*rinv/q
    assert (Q('.99')*block_available-block_loss)/Q('1.4') > q+eps
    # (17): late and early parts of a long run.
    assert Q('1.4')*Q('1.01')/(1-10**9*rinv/q) < 2
    assert 1+20*t*10**8 < Q('1.001')
    assert Q('1.001')*2*2*rinv/q < Q('.001')
    early = 4*t/(1-rr-4*t)/(1-2*t)+40*K*t
    assert early*Q('1.01')/Q('.09') < Q('.001')
    assert 3*Q('1.41')*(1+2*65)*t/Q('.09') < Q('.001')
    at_power = 3*Q('1.41')*b0/Q('.09')
    assert at_power < Q('.001')
    # (18)-(20): allow a factor twenty at the initial jump.
    assert Q('2.1')/Q('.999')**32 < Q('2.17')
    assert 1/Q('.999') < 2
    assert 2*factorial_tail(33)/q < Q('.001')
    assert 1/(1-threshold/2) < Q('1.026')
    assert Q('.09')-Q('1.026')*Q('.026') > Q('.063')
    assert Q('.69')/Q('1.96') > Q('.09')
    assert Q('1.026')/Q('.063') < 20
    assert 2*20 <= 50 and 50*10**8 < 10**10
    # (21): geometric history and backward propagation.
    assert 3*(20+20*t*10**10)/Q('.69') < 100
    assert 20*t*K <= 1
    assert 1+2/(1-2*t) < 4
    assert 4*50*(1/(1-4*t)+1)/q < 10**10
    assert Q('2.1')*(100+10**10*4*d/(1-4*d))/(1-d) < 10**12-1
    # Even after the factor 1/b <= 1000j, j*10^(1-j) is decreasing.
    assert K*1000*128*d**127 < 1
    assert 2*(2/(1-2*t)+40*t*K) < Q('4.1')
    assert Q('4.1')/Q('.69') < 6 and 12/(1-d)**2+1 < 16
    assert 3*d/Q('.69')**3 < 10**12
    assert 4/Q('.69')**2 < 10
    assert 50*(1+d)/(1-d)**3+1 < 100
    # (22), normalized by F.  For the k>=3 old tail use
    # .017 (x/.7)^3 S_0/F, and charge all older positions separately.
    err = Q(1, 10**6)
    assert 20*t*K*(2*t)/(1-2*t) < err
    assert 2*(1/Q('.69')+20*t*K) < Q('2.91')
    assert (2+20*t*K)*(1+t/(1-2*t)) < Q('2.01')
    assert (20+20*t*K)*(1+t/(1-2*t)) < Q('20.01')
    assert (1-t/(1-2*t))*Q('.5') > Q('.499')
    assert (1-t/(1-2*t))/20 > Q('.049')
    for lin, sq, main2, tail in (
        (Q(1), Q('.7'), Q('.345'), Q('.017')/Q('.7')),
        (Q('2.91')/2, Q('.35')*Q('2.91'), Q('.46'), Q('.017')*Q('2.91')),
        (Q('.7')*Q('2.01'), Q('.49')*Q('2.01'), Q('.499'), Q('.017')*Q('2.01'))):
        f1 = 1-(1+t)*lin/2-err
        f2 = main2-(1+2*t)*sq/6-err
        assert f1 > Q('.25') and f2 > 0 and f1+f2 > Q('.46')
        assert tail+err < Q('.05')
    assert 1-(1+t)*Q('20.01')*threshold/2-err > Q('.49')
    assert Q('.049')-(1+2*t)*Q('20.01')*threshold**2/6-err > Q('.04')
    assert Q('20.01')*Q('.017')*(threshold/Q('.7'))**3+err < Q('.001')
    assert Q('.69')-Q('1.001')*Q('.05')/Q('.46') > Q('.58')
    assert Q('1.001')/Q('.58') < 2
    assert Q('.69')-Q('.05')/(Q('.58')*Q('.46')) > Q('.5')
    assert K*Q('.25') > 10**12 and K*Q('.69') > 1
    assert 2*(1+d*K) < K and 2*K*t < 1 and 2*t < Q('.69')
    print(json.dumps(dict(
        gamma_j="10^100", minimum_r_over_j='1/65',
        small_jb='1/1000', initial_jump_shape=str(threshold),
        B0_over_j_upper_for_larger_shapes=str(b0),
        initial_loss_at_power=str(at_power), loss_budget='1/1000',
        first_failure_available_b_r_lower=str(block_available),
        first_failure_q=str(q), first_failure_error_upper=str(block_loss))))


if __name__ == '__main__':
    ordered(shared_bounds())
    gamma()
