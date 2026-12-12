"""Independent rational audit of constants for the ordered and Gamma windows.

No root approximations. Structural estimates (monotonicity, contour deformation,
and compactness) are proved in the text. The output does not supply an effective
onset for the small-mark Gamma theorems.
"""
from fractions import Fraction as Q
from math import factorial
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def exp_bounds(x):
    x = Q(x)
    assert 0 <= x <= 45
    terms = [x**i/factorial(i) for i in range(141)]
    low = sum(terms)
    return low, low + terms[-1]*x/(141-x)


def low(x):
    return exp_bounds(x)[0]


def high(x):
    return exp_bounds(x)[1]


def check_poles():
    # 3.14 < pi < 22/7 via Machin and the alternating arctangent series
    def atan(d, m):
        return sum(Q((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(m))
    pi = Q(22, 7)
    assert 16*atan(5, 12)-4*atan(239, 11) > Q('3.14')
    assert 16*atan(5, 11)-4*atan(239, 12) < pi
    assert Q(3, 4) + Q(3, 4)**2/2 > 1 and high('1.01')/2 < 2
    assert Q('0.62') < Q(2, 3)
    assert Q('0.99')*2/pi/4/Q('1.6') > Q(1, 40)
    assert Q('0.3')*high('0.9') < Q('0.8')
    assert Q('0.3')*high(1) < Q('0.9')
    for x in (Q('1.9'), Q(2)):
        assert (Q('0.3')*low(x)-Q('0.08'))**2 > x*x+Q('0.01')
        assert Q('0.1')-Q('0.1')/x > Q('0.04')
    assert high(1) < 3
    assert high(1)*pi**2+Q(1, 2) < 28
    assert Q(1, 16)-2*pi/128-Q(1, 128**2) > Q(1, 80)
    # sine chord at 1/1280 and pi-3, as well as the conjugate pair
    assert 4/(pi*1280) > Q(1, 2000)
    z = Q(1, 1280)
    assert 2*(z-z**3/6) > Q(1, 2000)
    assert 4*Q('0.14')/pi > Q(1, 2000)
    assert 1/(5*pi**2) > Q(1, 50)
    assert 9*30+3*3 < 300 and Q(1, 200)-Q(3, 10000) > Q(1, 250)
    assert 30*201 < Q('0.01')*10**6*10**2
    assert Q(1, 40)-Q(2, 200) > Q(1, 100)
    assert 4*3+high(1)*2 < 25
    assert pi*40**2*30 < 160000
    assert 2*40+3*160000 < 500000 and 6*40+160000 < 200000
    osc = 2*120+500000+2*120*40+500000*40+120*200000
    assert osc < 5*10**7
    assert 4*6*250+Q(2*osc+120*80*200*10, 10**3) < 10**8
    assert 1250*10**8 < 10**20
    for B, S, j in ((10**9, 32, 4*10**10), (10**14, 44, 10**14)):
        assert low(S-10) > 2*B and j >= 10**6*S**3
    assert low(Q(400000, 100*32**2)) > 32
    assert low(Q(1, 200)) < Q('1.01') and high(Q(1, 200)) < Q('1.01')
    assert 6*200**3 < 10**9
    print(json.dumps(dict(tail_variation_bound=osc, ordered_N=400000, ordered_S=32,
                          gamma_S=44)))


def check_runs():
    x = Q('.7')
    assert sum(x**i/factorial(i) for i in range(1, 5)) > 1
    assert x/(high(x)-1) > Q('.69')
    assert x/(1-1/low(x)) < Q('1.4') and x*Q('1.4')/2 < Q('0.5')
    total = (high(x)-1-x)/x
    tail = total-x/2-x*x/6
    assert total < Q('.45') and tail < Q('.017')
    assert total+high(x)/10**14 < Q('.451')
    assert tail+high(x)/10**14 < Q('.017')
    error = Q(1, 10**6)
    ordered = Q('2.01')
    assert 1-ordered*x/2-error > Q('.28')
    assert Q('.5')-ordered*x*x/6-error > Q('.32')
    assert ordered*tail+error < Q('.04')
    assert (Q('.69')-Q('.5'))*Q('.60') > Q('.04')
    assert Q('1.5')-Q('.91') >= Q('.15')*Q('3.5')
    assert Q('6')/Q('.9')**2 < 8
    assert Q('.99')*Q('.24')*Q('.095')/Q('1.4') > Q('.004')
    assert Q('3')*63**2 < 12000 == Q('.003')*Q('.004')*10**9
    assert Q(1, 60)+Q('.003') < Q('.021') and 2*Q('.021') < Q('.07')
    print(json.dumps(dict(ordered_run_min_j=10**10, ordered_min_jb=10**9)))


def check_gamma():
    x = Q('.7')
    eps = Q(1, 10**6)
    assert 28*high(1) < 100 and high(Q(100, 10**14)) < Q('1.001')
    assert 2/Q('.69')+eps < Q('2.91')
    # Three alternatives for S0/F. Bounds are on x S0/F, x^2 S0/F,
    # the second normalized delayed entry, and the sum of the old tail.
    for lin, sq, second, tail in (
        (x*Q('2.01'), x*x*Q('2.01'), Q('.499'), Q('.017')*Q('2.01')),
        (Q('2.91')/2, Q('.35')*Q('2.91'), Q('.46'), Q('.017')*Q('2.91')),
        (Q(1), x, Q('.345'), Q('.017')/x)):
        assert 1-lin/2-2*eps > Q('.25')
        assert second-sq/6-2*eps > Q('.21')
        assert tail+eps < Q('.05')
        assert Q('.451')*lin/x < Q('1.4')
    assert Q('.69')*Q('.46')-Q('1.001')*Q('.05') > Q('.58')*Q('.46')
    assert (Q('.69')-Q('.5'))*Q('.58')*Q('.46') > Q('.05')
    assert Q('.58')*Q('.25') > Q('.035')*(Q('1.651')+Q('2.01'))
    assert Q('2.01')*2/Q('.69') < 6
    assert 12/Q('.9')**2 < 16
    assert 30*Q('1.1')/Q('.9')**3 < 50
    assert 50*Q('.69')**3 > 3
    assert Q('1.4')/Q('.34')+1+Q('1.4')/Q('.69') < 8
    assert Q('.5')-Q('4.1')*Q('.04') > Q('.33')
    assert Q('.99')*Q('.28')*Q('.038')/Q('1.4') > Q('.001')
    assert 12*1003**2 < 13*10**6 < Q('.001')**2*10**14
    assert 3*Q('.003') < Q('.03')
    print(json.dumps(dict(gamma_run_min_j=10**14, gamma_min_jb=10**14)))


if __name__ == '__main__':
    check_poles()
    check_runs()
    check_gamma()
