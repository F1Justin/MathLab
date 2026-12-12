"""Intersect the eight-group trit constraints with independently changed low-prime caps."""

from bisect import bisect_right
from fractions import Fraction as F
from pathlib import Path
from sys import argv

import prepare_no45_all_disjoint as trits
from make_no45_full_suffix_moments import COUNT, END, REPORT
from prepare_no45_eight_243_anchors import replace_once
from prepare_no45_eight_ternary_tail import SCALE, ceil, reserve
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import (SCALE as MOMENT_SCALE, backwards, caps, ceil as up, distant_cubic,
                                  interpolate, law, location, odd_primes_through, score)

LOW,HIGH = trits.LOW,trits.HIGH
SHAPES = ((4,1,3),(4,2,2),(5,1,2),(5,2,1))
RECAPS = ({11:F(5,3)}, {13:F(3,2)}, {11:F(5,3),13:F(3,2)}, {17:F(8,5)})


def complete(parameters, data):
    """Use the same common suffix for every low-prime plan."""
    grid, upper, cubic, linear, constant = data
    assert grid[:COUNT] == list(range(1,COUNT+1))
    lower = [0]*len(grid)
    results = []
    for p,cap in reversed(list(parameters.items())):
        n,r = cap.numerator,cap.denominator
        q = p-1
        cutoff = 16 if p < 23 else 8 if p < 997 else 5
        denominator = p**cutoff
        weights = [q*p**(cutoff-d) for d in range(2,cutoff+1)]
        first = cutoff*q+p
        third = (cutoff**3*q**3+3*cutoff**2*p*q*q
                 +3*cutoff*p*(p+1)*q+p*(p*p+4*p+1))
        next_upper,next_lower = [],[]
        for x,high,low in zip(grid,upper,lower):
            mass = sum(w*interpolate(upper,location(grid,x*d),x*d,cubic,linear,constant)
                       for d,w in enumerate(weights,2))
            mass = up(mass*q**3+cubic*x**3*third+linear*x*first*q*q,denominator*q**3)
            if p <= REPORT and x <= COUNT:
                results.append((p,x,mass-low//p))
            k,h = (n,r) if n*(q-x) <= r*q else (q,q-x)
            capped = up((p*r-n)*high+n*p*mass,p*r)
            adapted = up((p*h-k)*high+k*p*mass,p*h)
            saving = (n*h-k*r)*MOMENT_SCALE//(n*h)
            loss = max(0, MOMENT_SCALE*((r-n)*q+n*x))
            next_upper.append(up(loss,r*q)+max(adapted,capped-saving))
            partial = sum(w*lower[bisect_right(grid,x*d)-1] for d,w in enumerate(weights,2))
            value = loss//(r*q)+((p*h-k)*low*(denominator//p)+k*partial)//(h*denominator)
            assert 0 <= value <= next_upper[-1]
            next_lower.append(value)
        upper,lower = next_upper,next_lower
        cubic = up(cubic*(r*q**3+n*(7*p*p-2*p+1)),r*q**3)
        linear = up(linear*(r*q+n)+MOMENT_SCALE*n,r*q)
        constant = up(constant*r+MOMENT_SCALE*(r-n),r)
    return sorted(results), (grid,upper,cubic,linear,constant)


def table(early, suffix, label):
    values,combined = complete(early,suffix)
    path = Path(label+".txt")
    path.write_text("".join(f"{p} {x} {v}\n" for p,x,v in values))
    trits.PRIMES = early
    ranks = trits.calibrated(path)
    assert [w for w,_,_,_ in ranks[:2]] == [early[7]/7,early[11]/11]
    result = []
    for p in (LOW,HIGH):
        row = trits.envelopes(ranks,p,5)
        result.append([row["long"][0],row["long"][1]]+[
            [max(a,b) for a,b in zip(row["short"][j],row["long"][j])] for j in range(2,5)])
    return result,combined


def ternary(p):
    mass,moments3 = law(3,F(2))
    difference = p-F(1,3)
    mass[0] += difference
    mass[1] -= difference
    for i in range(1,len(moments3)):
        moments3[i] -= difference
    return mass,moments3


def tail(early):
    growth = F(1)
    for p,cap in early.items():
        g = F(7*p*p-2*p+1,(p-1)**3)
        growth *= (1+cap*g)/(1+F(10,7)*g)
    return growth*27*F(8082310506662,10**18)


def data():
    primes = list(odd_primes_through(10**7))
    terminal = distant_cubic(primes)
    base = caps(primes)
    earlier = {q:c for q,c in base.items() if q <= END}
    later = {q:c for q,c in base.items() if q > END}
    suffix = backwards(later,terminal)
    assert suffix[0][-1] > max((q-1)*(1-1/c) for q,c in earlier.items())
    rows,original = table(earlier,suffix,"original")
    assert 1-score(original,ternary(LOW),law(5,F(0)))-tail(earlier) >= reserve(F(2),LOW)
    order = sorted(earlier,key=lambda q:earlier[q]/q,reverse=True)
    extras = []
    for index,plan in enumerate(RECAPS,1):
        assert all(q in earlier and earlier[q] < c <= 2 for q,c in plan.items())
        factor = F(1)
        for q,c in plan.items():
            factor *= c/earlier[q]
        early = {**earlier,**plan}
        assert order == sorted(early,key=lambda q:early[q]/q,reverse=True)
        assert suffix[0][-1] > max((q-1)*(1-1/c) for q,c in early.items())
        fees,combined = table(early,suffix,f"plan-{index}")
        reserve_pair = [int(SCALE*(1-score(combined,ternary(p),law(5,F(0)))-tail(early)))
                        for p in (LOW,HIGH)]
        extras.append((reserve_pair,factor,fees))
        print("plan",index,plan,"reserve",reserve_pair,"cofactor factor",factor,flush=True)
    prime,comp = cofactor_types(12)
    cofactor = cofactor_weights(25)
    deep = sorted((w/3**j for w in cofactor for j in range(1,7)),reverse=True)
    assert deep[2] > max(cofactor[-1]/3,cofactor[0]/3**7)
    assert prime[:5] == [earlier[q]/q for q in order[:5]]
    with Path("recap-data.txt").open("w") as out:
        print(LOW.numerator,LOW.denominator,HIGH.numerator,HIGH.denominator,
              int(SCALE*reserve(F(2),LOW)),int(SCALE*reserve(F(2),HIGH)),file=out)
        print(len(SHAPES),file=out)
        for np,nc,nd in SHAPES:
            print(np,nc,nd,file=out)
            print(*(ceil(w) for w in prime[:np]+comp[:nc]+deep[:nd]),file=out)
            for end in rows:
                for row in end[:np]:
                    print(*(ceil(v) for v in row),file=out)
            print(len(extras),file=out)
            for reserves,factor,fees in extras:
                print(*reserves,factor.numerator,factor.denominator,file=out)
                for end in fees:
                    for row in end[:np]:
                        print(*(ceil(v) for v in row),file=out)


def checker():
    code = Path("verify_no45_eight_ternary_fast.cpp").read_text()
    code = replace_once(code,"for (int p25 : {0,3})","for (int p25 : {0})")
    code = replace_once(code,"for (int p75 : {0,1,3,4,5})","for (int p75 : {4})")
    code = replace_once(code,"struct Shape {","""struct Extra {
    Line reserve;
    Q factor;
    std::array<std::array<Line,6>,GROUPS> stage{};
    I64 increase(I64 value) const {
        return (value*factor.num+factor.den-1)/factor.den;
    }
};

struct Shape {
    std::vector<Extra> extras;""")
    code = replace_once(code,'        if (!in) throw std::runtime_error("truncated stage table");',
        """        int count = 0;
        if (!(in >> count) || count<0 || count>16) throw std::runtime_error("invalid plan count");
        extras.resize(count);
        for (auto& option : extras) {
            in >> option.reserve.start >> option.reserve.end >> option.factor.num >> option.factor.den;
            if (!in || option.factor.den<=0 || option.factor.num<option.factor.den ||
                option.factor.num>1'000'000) throw std::runtime_error("invalid inflation");
            for (int i=0; i<prime; ++i) for (auto& v : option.stage[i]) in >> v.start;
            for (int i=0; i<prime; ++i) for (auto& v : option.stage[i]) in >> v.end;
        }
        if (!in) throw std::runtime_error("truncated stage table");""")
    code = replace_once(code,"        const int all_plans=(1 << shape_.prime)-1;",
        """        for (const auto& option : shape_.extras) {
            Line bound=mix(option.increase(short_other-short_saving),
                           option.increase(long_other-long_saving));
            for (int i=0; i<shape_.prime; ++i) {
                const Line paid=option.stage[i][types[i]];
                bound.start+=paid.start;
                bound.end+=paid.end;
            }
            if (!interval.require(bound,option.reserve)) return false;
        }
        const int all_plans=(1 << shape_.prime)-1;""")
    print(code,end="")


if __name__ == "__main__":
    if argv[1:] == ["checker"]:
        checker()
    elif argv[1:] == ["data"]:
        data()
    else:
        raise SystemExit("select checker or data")
