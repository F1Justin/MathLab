"""Lower the first two seven-stage costs by explicit positive suffix differences."""
from fractions import Fraction as F
from pathlib import Path
from sys import argv

import verify_no45_no7_disjoint as previous
from prepare_no45_all_disjoint import calibrated
from prepare_no45_eight_ternary_tail import ceil, reserve
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import SCALE, backwards, caps, distant_cubic, odd_primes_through

BOUND = 512
DEPTH = 16
OLD = previous.fees


def lower(parameters):
    values = [0]*(BOUND+1)
    for q,c in reversed(list(parameters.items())):
        if q <= 7 or q>997:
            continue
        v = q-1
        step = [0]
        t,h = c.numerator,c.denominator
        log = 10 if q < 29 else 5
        divisor = q**log
        weights = [v*q**(log-i) for i in range(2,log+1)]
        for x in range(1,BOUND+1):
            a,b = (t,h) if t*(v-x)<=h*v else (v,v-x)
            direct = SCALE*max(0,t*x+(h-t)*v)//(h*v)
            total = sum(w*values[min(BOUND,i*x)] for i,w in enumerate(weights,2))
            step.append(direct+((q*b-a)*values[x]*(divisor//q)+a*total)//(b*divisor))
        values = step
    return values


def gains():
    primes = list(odd_primes_through(10**7))
    parameters = caps(primes)
    del parameters[7]
    grid,above,*_ = backwards(parameters,distant_cubic(primes))
    assert grid[:2] == [1,2]
    below = lower(parameters)
    result = []
    for x,factor in ((1,F(6,5)-F(42,41)),(2,F(3,2)-F(21,17))):
        moment = sum(F(6,7**k)*max(0,below[x*k]-above[x-1]) for k in range(2,DEPTH+1))/SCALE
        print("x",x,"moment lower",int(10**8*moment),"scale 10^8",flush=True)
        value = F(int(10**8*factor*min(moment,F(2,3))),10**8)
        print("gain",value,flush=True)
        result.append(value)
    return result


def main(path):
    a,b = gains()
    def payment(rank,s,l,p,cap,anchor):
        original = OLD(rank,s,l,p,cap,anchor)
        if rank[0] != previous.SEVEN:
            return original
        paired = False
        if anchor=="short" and l:
            l -= 1
            paired = True
        elif anchor=="long" and s:
            s -= 1
            paired = True
        mass = (1-p) if l else p if s else cap/9
        return original+(a*p if paired else 0)+b*(mass-cap/9)

    previous.fees = payment
    previous.reserve = lambda cap,p: reserve(cap,p)+p*a+(1-p-cap/9)*b
    ranks = calibrated(path)
    _,comp = cofactor_types(18)
    weights = cofactor_weights(28)
    deep = sorted((w/3**j for w in weights for j in range(1,7)),reverse=True)
    upper = previous.assess(ranks,comp,deep,3,F(2),"short")
    print("M=14",ceil(upper[14][0]),flush=True)
    assert upper[13][0] < 0


if __name__=="__main__":
    main(Path(argv[1]))
