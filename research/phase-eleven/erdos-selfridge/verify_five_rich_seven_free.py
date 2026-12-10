"""Seven-free five-multiples of valuation one in the no-15 branch."""

from fractions import Fraction as F
from math import comb

from verify_five_mixed_support import backwards_fixed_five, grid_data, size_constant, stage_data
from verify_folded_prime_cutoffs import cubic_losses
from verify_mixed_fifteen import (
    HEIGHT_BREAKPOINTS, SCALE, backwards, caps, ceil, ceil_fraction, law, location,
    odd_primes_through, score,
)

LAST = 100_000
CUTOFF = 10**6


def terminal_after(primes):
    moment,tail = SCALE,0
    for p in primes:
        if p <= LAST:
            continue
        q = p-1
        tail += ceil(4000*moment,1701*q**3)
        moment = ceil(moment*(7*q**3+10*(7*p*p-2*p+1)),7*q**3)
    b = len(primes)
    assert b == 664578 and 11**13 < b*4**13
    return tail+ceil(4000*moment,1701*b*b*13**2*14)


def shifted_moments(moments, shift):
    return [sum(comb(j,i)*moments[i]*shift**(j-i) for i in range(j+1)) for j in range(4)]


def poly_expectation(poly, x_moments, d_moments):
    # The variable after the prime 7 is D(X+1)-1.
    shifted = shifted_moments(x_moments,1)
    moved = shifted_moments([x*d for x,d in zip(shifted,d_moments)],-1)
    return sum(a*m for a,m in zip(reversed(poly),moved))


def activated_score(grid, data, cap):
    p,q,stop = 7,6,16
    table,(cubic,quadratic,linear,constant),global_constant = data
    global_poly = cubic,quadratic,linear,global_constant
    _,raw_d = law(p,cap)
    d_moments = shifted_moments(raw_d,1)
    conditional_d = shifted_moments((1,F(7,6),F(56,36),F(546,216)),stop)

    def at(x):
        k,right,left = location(grid,x)
        if k < 0:
            return ((cubic*x+quadratic)*x+linear)*x+constant
        return table[k] if left == 0 else ceil(right*table[k]+left*table[k-1],right+left)

    def upper(x_moments):
        return poly_expectation(global_poly,x_moments,d_moments)+SCALE*cap*(x_moments[1]+1)/q

    def exact_grid_upper(x):
        # The directionally convex bound from the suffix is evaluated at routed weights.
        mass = sum(F(q,p**d)*at(d*(x+1)-1) for d in range(2,stop+1))
        mass += poly_expectation(global_poly,[x**j for j in range(4)],conditional_d)/p**stop
        a = F(x+1,q)
        kappa = 1/(1-a) if a < 1-1/cap else cap
        g = max(F(0),1-cap+cap*a)
        # At D=1 the suffix state is unchanged.
        base = at(x)
        adapted = (1-kappa/p)*base+kappa*mass
        capped = (1-cap/p)*base+cap*mass-SCALE*(cap-kappa)/cap
        return SCALE*g+max(adapted,capped)

    three,raw_three = law(3,F(2))
    extra,raw_extra = law(5,F(1))  # T5-1 conditional on T5 >= 1.
    probabilities = [sum(three[i]*extra[j-i] for i in range(j+1)) for j in range(len(three))]
    m3 = shifted_moments(raw_three,1)
    x_moments = [sum(comb(j,i)*m3[i]*raw_extra[j-i] for i in range(j+1)) for j in range(4)]
    result = upper(x_moments)
    for x,w in enumerate(probabilities,1):
        result += w*(exact_grid_upper(x)-upper([x**j for j in range(4)]))
    return result/SCALE


def third_moment(cap, p):
    return 1+cap*F(7*p*p-2*p+1,(p-1)**3)


def main():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    original = parameters.copy()
    last_base = max(parameters)
    parameters.update({p:F(10,7) for p in primes if last_base < p <= LAST})
    parameters.update({p:F(p-1,p-1-t) for p,t in HEIGHT_BREAKPOINTS.items()})
    terminal = terminal_after(primes)
    base = score(backwards(parameters,terminal),law(3,2),law(5,0))
    print('T5 = 0 loss <=',ceil_fraction(base*10**9),'/ 10^9',flush=True)
    later = {p:c for p,c in parameters.items() if p > 7}
    grid,places = grid_data(later)
    suffix = backwards_fixed_five(grid,places,list(stage_data(later)),terminal,1)
    loss = F(11,15)*base+F(4,15)*activated_score(grid,suffix,parameters[7])
    print('activated seven loss <=',ceil_fraction(loss*10**9),'/ 10^9',flush=True)
    old_losses,old_tail = cubic_losses(primes)
    height_ratio = F(1)
    for p in HEIGHT_BREAKPOINTS:
        height_ratio *= third_moment(parameters[p],p)/third_moment(original[p],p)
    tail = F(old_tail-sum(a for p,a in old_losses if p <= CUTOFF),SCALE)*height_ratio*F(587,372)
    assert parameters[11]/11 == F(10,77) and parameters[13]/13 == F(3,26)
    assert parameters[17]/17 < F(3,26) and F(2,19) < F(3,26)
    heaviest = F(4,15)*parameters[11]*parameters[13]/(11*13)
    assert heaviest == F(4,1001)
    size_constant(parameters)  # Check the same factor 11/10 for these caps.
    assert 247134**11 < 860000**10 and 860000*F(8,23) < 300000
    assert 1460000000**6 < 10**55
    margin = 1-loss-tail-heaviest-F(300000,1460000000)
    assert margin > 0
    print('P+ <=',CUTOFF,'m <= 10^55, at least 2; margin >=',
          margin.numerator*10**9//margin.denominator,'/ 10^9',flush=True)


if __name__ == '__main__':
    main()
