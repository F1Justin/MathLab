"""Count five-multiples with at least two other prime factors, in the no-15 branch."""

from fractions import Fraction as F
from math import comb

from verify_folded_prime_cutoffs import cubic_losses
from verify_mixed_fifteen import (
    SCALE, caps, ceil, ceil_fraction, distant_cubic, law, location, odd_primes_through,
)
from verify_smooth_support import small_prime_caps

THREE_CAP = F(2)
FIVE_CAP = F(4,3)
FIVE_LIMIT = 8
LOSS_CAP = F(87221,100000)
LINEAR_FIVE_LOSS_CAP = F(92358,100000)


def grid_data(parameters):
    top = 2+int(max((p-1)*(1-1/cap) for p,cap in parameters.items()))
    grid = [1]
    while grid[-1] < top:
        x = grid[-1]
        grid.append(min(top,x+max(1,x//40)))
    locations = {x: tuple((location(grid,x*d),x*d) for d in range(2,17)) for x in grid}
    return grid, locations


def stage_data(parameters):
    for p,cap in reversed(list(parameters.items())):
        n,r = cap.numerator,cap.denominator
        q = p-1
        stop = 16 if p < 23 else 8 if p < 997 else 5
        weights = [q*p**(stop-d) for d in range(2,stop+1)]
        # Given D > stop, its law is stop plus a geometric variable on 1,2,... .
        first = stop*q+p
        second = stop**2*q*q+2*stop*p*q+p*(p+1)
        third = stop**3*q**3+3*stop**2*p*q*q+3*stop*p*(p+1)*q+p*(p*p+4*p+1)
        yield p,q,n,r,p**stop,weights,first,second,third


def backwards_fixed_five(grid, locations, stages, terminal, t):
    cubic, quadratic, linear, constant = terminal,3*terminal*t,3*terminal*t*t,terminal*t**3
    global_constant = constant
    table = [terminal*(x+t)**3 for x in grid]
    for p,q,n,r,power,weights,first,second,third in stages:
        q2,q3 = q*q,q**3

        def at(place, x):
            k,right,left = place
            if k < 0:
                return ((cubic*x+quadratic)*x+linear)*x+constant
            if left == 0:
                return table[k]
            return ceil(right*table[k]+left*table[k-1],right+left)

        following = []
        for x,same in zip(grid,table):
            weighted = sum(w*at(place,z) for w,(place,z) in zip(weights,locations[x]))
            mass = ceil((weighted+global_constant)*q3+cubic*x**3*third
                        +quadratic*x*x*second*q+linear*x*first*q2,power*q3)
            k,h = (n,r) if n*(q-x-t) <= r*q else (q,q-x-t)
            capped = ceil((p*r-n)*same+n*p*mass,p*r)
            adapted = ceil((p*h-k)*same+k*p*mass,p*h)
            saving = ((n*h-k*r)*SCALE)//(n*h)
            loss = max(0,ceil(SCALE*((r-n)*q+n*(x+t)),r*q))
            following.append(loss+max(adapted,capped-saving))
        table = following
        cubic = ceil(cubic*(r*q3+n*(7*p*p-2*p+1)),r*q3)
        quadratic = ceil(quadratic*(r*q2+n*(3*p-1)),r*q2)
        linear = ceil(linear*(r*q+n)+SCALE*n,r*q)
        constant = ceil(constant*r*q+SCALE*((r-n)*q+n*t),r*q)
        global_constant = ceil(global_constant*r*q+SCALE*n*t,r*q)
    return table,(cubic,quadratic,linear,constant),global_constant


def conditional_score(grid, data, probabilities, shifted_moments):
    table,(a,b,c,d),upper_d = data
    result = a*shifted_moments[3]+b*shifted_moments[2]+c*shifted_moments[1]+upper_d
    for x,w in enumerate(probabilities,1):
        k,right,left = location(grid,x)
        if k < 0:
            result += w*(d-upper_d)
        else:
            upper = table[k] if left == 0 else ceil(right*table[k]+left*table[k-1],right+left)
            result += w*(upper-(((a*x+b)*x+c)*x+upper_d))
    return result/SCALE


def omitted_five_loss(stages, terminal, three_moments):
    # The unrestricted comparison is an upper bound for the restricted one.
    cubic,linear = terminal,0
    for p,q,n,r,*_ in stages:
        cubic = ceil(cubic*(r*q**3+n*(7*p*p-2*p+1)),r*q**3)
        linear = ceil(linear*(r*q+n)+SCALE*n,r*q)
    geometric = (F(1),F(5,4),F(30,16),F(230,64))
    five_moments = [sum(comb(j,i)*FIVE_LIMIT**(j-i)*geometric[i] for i in range(j+1))
                    for j in range(4)]
    first = three_moments[1]+five_moments[1]
    third = sum(comb(3,i)*three_moments[i]*five_moments[3-i] for i in range(4))
    return FIVE_CAP/5**(FIVE_LIMIT+1)*(cubic*third+linear*first)/SCALE


def restricted_loss(parameters, terminal):
    grid,locations = grid_data(parameters)
    stages = list(stage_data(parameters))
    three,raw_moments = law(3,THREE_CAP)
    shifted = [sum(comb(j,i)*raw_moments[i] for i in range(j+1)) for j in range(4)]
    assert shifted == [F(1),F(2),F(5),F(31,2)]
    # The t=0 row is the existing independently verified no-five comparison.
    total = (1-FIVE_CAP/5)*F(738582927,10**9)
    linear_five = total
    for t in range(1,FIVE_LIMIT+1):
        data = backwards_fixed_five(grid,locations,stages,terminal,t)
        loss = conditional_score(grid,data,three,shifted)
        print('T5 =',t,'loss <=',ceil_fraction(loss*10**9),'/ 10^9',flush=True)
        total += FIVE_CAP*4/5**(t+1)*loss
        if t == 1:
            # Conditional on T5 >= 1, the extra active weight is T5-1.
            extra,extra_moments = law(5,F(1))
            convolved = [sum(three[i]*extra[j-i] for i in range(j+1)) for j in range(len(three))]
            moments = [sum(comb(j,i)*shifted[i]*extra_moments[j-i] for i in range(j+1))
                       for j in range(4)]
            linear_five += FIVE_CAP/5*conditional_score(grid,data,convolved,moments)
    return total+omitted_five_loss(stages,terminal,shifted),linear_five


def ranked_weights(parameters, max_five_exponent=4, count=180):
    one,two = [],[]
    for p,cap in parameters.items():
        if p > 997:
            break
        factors = [cap/p**e for e in range(1,5)]
        two = sorted([*two,*(w*f for w in [*one,*two] for f in factors)],reverse=True)[:count]
        one = sorted([*one,*factors],reverse=True)[:count]
    ranked = sorted((FIVE_CAP*w/5**e for w in two for e in range(1,max_five_exponent+1)),
                    reverse=True)[:count]
    assert ranked[-1] > max(FIVE_CAP/5*max(F(2,998),F(2,7**5))*F(3,14),
                            FIVE_CAP/5**5*F(3,14)**2)
    return ranked


def high_tail(primes, parameters, cutoffs):
    losses,total = cubic_losses(primes)
    ratio = F(587,372)  # E(D3+T5)^3 / E D3^3
    tails = {b:ratio*F(total-sum(v for p,v in losses if p <= b),SCALE)
             for b in cutoffs if b <= 10**6}
    change = F(1)
    for p,c in parameters.items():
        if p > 997:
            break
        f = F(7*p*p-2*p+1,(p-1)**3)
        change *= (1+c*f)/(1+F(10,7)*f)
    tails[10**7] = ratio*change*F(8082310506662,10**18)
    return tails


def size_constant(parameters):
    previous = small_prime_caps()
    for p,c in [(5,FIVE_CAP),*((p,c) for p,c in parameters.items() if p <= 997)]:
        assert c <= F(11,10)*previous.get(p,F(2*(p-1),p-2))
    assert F(10,7) < F(11,10)*F(25,19)
    assert 1461297**11 < 6100000**10 and F(7,2)**6 < 5**5
    assert 6100000*F(8,23) < 2122000
    return 2122000


def main():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    loss,linear_five = restricted_loss(parameters,distant_cubic(primes))
    assert loss < LOSS_CAP and linear_five < LINEAR_FIVE_LOSS_CAP
    print('restricted loss <=',ceil_fraction(loss*10**9),'/ 10^9',flush=True)
    print('restricted loss for exact exponent one <=',
          ceil_fraction(linear_five*10**9),'/ 10^9',flush=True)
    weights = ranked_weights(parameters)
    linear_weights = ranked_weights(parameters,max_five_exponent=1)
    tails = high_tail(primes,parameters,(10**4,10**5,10**7))
    constant = size_constant(parameters)
    windows = ((10**4,None,32,5),(10**5,None,97,32),(10**7,54,100,33),(10**7,66,104,35))
    for cutoff,size,count,linear_count in windows:
        size_tail = F(0) if size is None else F(constant,10**(size//6))
        margin = 1-loss-tails[cutoff]-size_tail-sum(weights[:count-1])
        linear_margin = 1-linear_five-tails[cutoff]-size_tail-sum(linear_weights[:linear_count-1])
        assert min(margin,linear_margin) > 0
        print('P+ <=',cutoff,'size exponent',size,'at least',count,'positive margin >=',
              margin.numerator*10**9//margin.denominator,'/ 10^9',
              '; exact exponent one at least',linear_count,'positive margin >=',
              linear_margin.numerator*10**9//linear_margin.denominator,'/ 10^9',flush=True)


if __name__ == '__main__':
    main()
