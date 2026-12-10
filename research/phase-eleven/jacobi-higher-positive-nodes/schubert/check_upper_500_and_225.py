"""Exact arithmetic for the upper Jacobi frequency bounds 500 and 225."""

from fractions import Fraction as Q
from itertools import zip_longest
from math import comb, prod


def f(value):
    return Q(str(value))


def add(a, b):
    return [x + y for x, y in zip_longest(a, b, fillvalue=Q(0))]


def scale(a, c):
    return [c*x for x in a]


def product(a, b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def bernstein(poly, lo, hi):
    degree = len(poly)-1
    coefficients = [
        sum(poly[k]*comb(k,j)*lo**(k-j)*(hi-lo)**j for k in range(j,degree+1))
        for j in range(degree+1)
    ]
    return [
        sum(coefficients[j]*Q(comb(i,j),comb(degree,j)) for j in range(i+1))
        for i in range(degree+1)
    ]


def positive(coefficients, depth=0):
    if min(coefficients) > 0:
        return 1, depth
    assert depth < 10 and coefficients[0] > 0 and coefficients[-1] > 0
    levels = [coefficients]
    while len(levels[-1]) > 1:
        row = levels[-1]
        levels.append([(x+y)/2 for x,y in zip(row,row[1:])])
    first = [row[0] for row in levels]
    second = [row[-1] for row in reversed(levels)]
    leaves_a, depth_a = positive(first,depth+1)
    leaves_b, depth_b = positive(second,depth+1)
    return leaves_a+leaves_b, max(depth_a,depth_b)


def free_first_cuts():
    forward = [[Q(1)], [Q(0), Q(1)]]
    reverse = [[Q(0)], [Q(1)]]
    b = [Q(-1,4),Q(0),Q(5,4)]
    y = [Q(-1,4),Q(0),Q(1,4)]
    totals = [[Q(0)] for _ in range(3)]
    leaves = depth = checks = 0
    for h in range(2,18):
        forward.append(scale(add(scale([Q(0)]+forward[-1],2*h+1),
                                 scale(forward[-2],1-h)),Q(1,h+2)))
        reverse.append(add(scale([Q(0)]+reverse[-1],2),scale(reverse[-2],-1)))
        first = add(forward[h],scale([Q(0)]+forward[h-1],-1))
        two = add(forward[h],scale(product(b,forward[h-2]),-1))
        both = add(first,scale(product(y,forward[h-2]),-1))
        increments = [([Q(1)],first), ([Q(1)],first), ([Q(0)],[Q(0)])]
        if h >= 3:
            increments[1] = (add([Q(1)],scale(b,2)),add(first,two))
            increments[2] = (add([Q(1)],scale(y,2)),both)
        for group, (drift, mask) in enumerate(increments):
            term = product(mask,reverse[h])
            assert term[0] == 0
            totals[group] = add(totals[group],add(drift,term[1:]))
            if h == 2:
                continue
            margin = add(totals[group],[-Q(h,5)])
            assert not any(margin[1::2])
            count, levels = positive(bernstein(margin[::2],Q(1,4),Q(1)))
            checks += 1
            leaves += count
            depth = max(depth,levels)
    assert checks == 45
    return checks, leaves, depth


def small_fejer_masses():
    def rising(x, n):
        return prod(x+k for k in range(n))

    for height, expected in ((3,Q(55,32)), (4,Q(103,64)), (5,Q(231,128))):
        total = height+1
        d = height//2
        masses = [
            comb(total,m)*rising(Q(3,2),m-1)*rising(Q(3,2),total-m)
            / rising(3,total-1)
            for m in range(d+1,total+1)
        ]
        assert (d+1)*masses[0]+sum(masses[1:]) == expected > Q(7,5)
    assert Q(2,3)+Q(6,8) > Q(7,5)
    assert Q(2,3)+(6+Q(2,3))/9 > Q(7,5)


U = f(.867)
GAMMA = f(2.83)
STATE = f(3.4)
MASK = f(1.6)
MASK_MASS = f(21.1)
MASS = f(5.2)
FIRST_MOMENT = f(4.5)
SLOPE = f(3.657)
SQRT2 = f(1.414)
SQRT3 = f(1.732)
SQRT45 = f(2.121)
SQRT8 = f(2.82)
SQRT45_UPPER = f(2.122)


def short_state(nu):
    assert f(3.2)+7*U/nu < f(3.3)
    assert f(3.3)/(1-f(1.65)/nu) < STATE
    assert GAMMA*(1+f(1.7)/nu)<f(2.9)
    assert (1-8/nu)**(-3) < (1+MASK*8/nu)**2


def first_cut_loss(nu, sqrt_twelfth, sqrt_quarter):
    assert sqrt_twelfth**2 < nu/12
    assert sqrt_quarter**2 < nu/4
    assert (1-Q(1,12))**(-3) < (1+f(1.68)/12)**2
    assert (1-Q(1,4))**(-3) < (1+f(2.16)/4)**2
    error = 2*GAMMA*STATE
    small = 2*MASK*f(.8)*(8+U)/nu+error*f(.8)*(8+U)/nu**2+4/nu
    large = [
        (2*slope*22/nu+error*22/nu**2)/root+4/nu
        for slope,root in ((f(1.68),SQRT8),(f(2.16),sqrt_twelfth),(SLOPE,sqrt_quarter))
    ]
    return max([small]+large)


def common_empty_prefix(nu, sqrt_nu, sqrt_half):
    assert sqrt_nu**2 < nu
    assert sqrt_half**2 < nu/2
    x = f(1.5)
    assert f(.35)*(x/8-x**3/384) > f(.0613)
    assert f(.35)*(1-2/(3*SQRT3))/f(3.5) > f(.0613)
    assert f(.35)*(1-2/(3*SQRT3)) > f(.215)
    assert f(.0613)-f(6.4)/nu-87/(nu**2*f(1.2)) > f(.0467)
    assert f(.215)-f(6.4)*f(4.5)/nu-87*SQRT45_UPPER/nu**2 > f(.15)
    assert (1-f(4.5)/nu)**(-3) < f(1.016)**2
    assert f(3.35)*f(1.016)/SQRT45 < f(1.61)
    assert f(3.35)*GAMMA/sqrt_half < f(1.61)
    assert (2-f(1.61)-5/nu-87/(SQRT2*nu*sqrt_nu))/2 > f(.185)


def check_forward():
    nu = f(450)
    y = f(225)
    sqrt_y = f(15)
    sqrt_nu = f(21.21)
    short_state(nu)
    common_empty_prefix(nu,sqrt_nu,f(14.99))
    reverse = 1+f(1.7)/nu
    triple_small = reverse*(MASS+SLOPE/nu*(MASS*f(4.5)+FIRST_MOMENT*sqrt_y))
    triple_large = reverse*(MASS**2+SLOPE*MASS*FIRST_MOMENT/sqrt_y)
    assert triple_small < 6 and triple_large < 33
    assert Q(5,8)*(y-f(.85)) > 71
    assert f(.1)*f(.85)*(y-f(1.5)-U) > 6
    assert f(.0467)*(y-f(3.5)-U) > 6
    assert f(.15)*(y-f(4.5)-U) > 6*f(4.5)
    assert f(.185)*(y-U) > 33

    assert first_cut_loss(nu,f(6.12),f(10.60)) < Q(1,5)-Q(1,8)
    assert f(12.6)+f(17.4)/y < 13
    second_loss = (GAMMA*13/sqrt_y+f(14.2)*MASK*(4+U)/nu+75/sqrt_nu
                   +2*GAMMA*STATE*22/(SQRT2*nu*sqrt_nu))
    assert second_loss < f(6.3)
    x_turn = MASK_MASS/MASK
    triple = 2*reverse*MASK*(MASS+SLOPE/nu*(MASS*x_turn+FIRST_MOMENT*sqrt_y))
    assert triple < f(20.3)
    assert y/8-(Q(1,8)+Q(3,4))*U-f(6.3)-f(20.3) > f(.766)


def check_reflected():
    nu = f(500)
    n_min = f(576)
    sqrt_nu = f(22.36)
    sqrt_nu_upper = f(22.37)
    sqrt_half = f(15.81)
    sqrt_half_upper = f(15.82)
    assert nu/U > n_min
    assert sqrt_nu_upper**2 > nu and sqrt_half_upper**2 > nu/2
    assert (Q(1,3)-1/n_min)**(-3) < f(5.4)**2
    assert (Q(1,3)-2/n_min)**(-3) < 28
    assert f(5.5)+28*(1+3/(n_min/3-2)) < 34
    assert f(5.4)/(1-f(7.2)*(Q(2,3)+2/n_min)/nu) < f(5.5)
    assert f(3.3)/(1-f(3.3)*(Q(1,2)+2/n_min)/nu) < STATE
    assert (1-f(4.8)/nu)**(-1) < 1+f(4.9)/nu
    short_state(nu)
    common_empty_prefix(nu,sqrt_nu,sqrt_half)
    for factor,e_cap,b_cap,step_cap in (
        (1-3/n_min,f(3.2),7,f(3.3)),
        (Q(2,3)-3/n_min,f(7.1),22,f(7.2)),
    ):
        q_scale = 3/factor**2
        q = q_scale/n_min**2
        assert (1-q)**(-3) < f(1.01)**2
        assert f(1.01)*q_scale < e_cap
        assert 6/(factor**3*(1-q)) < b_cap
        assert e_cap+b_cap*U/n_min < step_cap

    error = 87/(SQRT2*nu*sqrt_nu)
    assert (1+f(3.2)/nu)*(1+STATE/nu**2)*5/SQRT3 < f(2.92)
    assert f(.9)+Q(3,7)+f(6.4)*2/nu+87*f(1.415)/nu**2 < f(2.92)
    assert 2+2*MASK*f(3.5)/nu+f(3.35)*4/sqrt_nu+error < f(2.92)
    assert (4-24/nu-f(2.92))/2 > f(.51)
    assert f(12.90)**2 < nu/3
    assert (2-f(3.35)*GAMMA/f(12.90)-5/nu-error)/2 > f(.62)
    reverse = 1+f(4.9)/nu
    triple_small = 2*reverse*(MASS+f(6.3)/nu*(MASS*f(4.5)+FIRST_MOMENT*sqrt_nu_upper))
    triple_base = reverse*(MASS**2+2*f(6.3)*MASS*FIRST_MOMENT/sqrt_nu)
    assert triple_small < f(13.7)
    assert 2*triple_base < 82 and 3*triple_base < 123
    assert Q(5,8)*(nu-f(.85)) > 274
    assert f(.1)*f(.85)*(nu-f(1.5)-U) > f(13.7)
    assert f(.0467)*(nu-f(3.5)-U) > f(13.7)
    assert f(.15)*(nu-f(4.5)-U) > f(13.7)*f(4.5)
    assert f(.185)*(nu-U) > 82
    assert f(.51)*(nu-U) > 123

    assert STATE*(Q(1,2)+2/n_min) < f(1.72)
    assert (Q(1,2)-1/n_min)**(-3) < f(2.85)**2
    assert (Q(1,2)-1/n_min)**(-5) < (9/f(1.5))**2
    state_shift = f(1.72)+f(3.3)*(1+f(1.72)/nu)/n_min
    assert f(2.85)*state_shift+9*(1+f(1.72)/nu) < 14
    assert 3*14+9*U+U/4*(f(2.85)*f(1.72)+18*U) < 55
    assert (1-2/nu)**(-3) < f(1.0061)**2
    assert f(13.75)*f(1.0061)/SQRT2 < f(9.8)
    assert f(13.75)*GAMMA/sqrt_half < f(9.8)
    large_reflected = (f(5.5)*U+f(9.8)+f(15.77)*MASK*(2+U)/nu
                       +f(13.75)*f(1.155)*4/sqrt_nu+572/nu)
    assert large_reflected+37/nu < f(18.8)
    assert 11*(1+f(3.2)/nu)+(572+37)/nu < f(18.8)
    assert first_cut_loss(nu,f(6.45),f(11.18)) < Q(1,5)-Q(11,80)
    assert f(.6)-(f(1.2)*U+f(18.8))*2/nu > Q(11,80)
    x_turn = MASK_MASS/MASK
    triple = 4*reverse*MASK*(MASS+f(6.3)/nu*(MASS*x_turn+FIRST_MOMENT*sqrt_half_upper))
    assert max(triple,8040*3/nu) < f(48.3)
    assert Q(11,80)*nu-(Q(11,80)+Q(3,4))*U-f(18.8)-f(48.3) > f(.88)


def main():
    for root, radicand in ((SQRT2,2),(SQRT3,3),(SQRT45,f(4.5)),
                            (SQRT8,8),(f(1.2),f(1.5))):
        assert root**2 < radicand
    assert SQRT45_UPPER**2 > f(4.5) and f(1.415)**2 > 2
    assert f(1.155)**2 > Q(4,3)
    n, leaves, depth = free_first_cuts()
    small_fejer_masses()
    check_forward()
    check_reflected()
    print(f"Strict H/5 free first-cut signs: {n} polynomials, {leaves} leaves, depth {depth}.")
    print("All rational comparisons for K*u >= 225 with K <= n/2 hold.")
    print("All rational comparisons for K*u >= 500 with K > n/2 hold.")


if __name__ == "__main__":
    main()
