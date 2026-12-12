"""Charge the missing literal 7 also when an extra first-trit label is active."""
from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import COUNTS
from prepare_no45_all_disjoint import calibrated
from prepare_no45_eight_ternary_tail import SCALE,ceil,reserve
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_no45_eight_group_second_anchor import deep_average
from verify_no45_eight_without_five import PROFILES
from verify_no45_fourteen_without_five_fifteen import price
from verify_no45_seven_group_shape import bounds,matchings

MAXIMUM = 14
SEVEN = F(3,14)


def fees(rank,s,l,p,cap,anchor):
    w,gate,common,state_one = rank
    paired = False
    if anchor == "short" and l:
        l -= 1
        paired = True
    elif anchor == "long" and s:
        s -= 1
        paired = True
    if w == SEVEN:
        extra = ((1-p) if l else p if s else F(0))
        return w*(s*p+l*(1-p)-max(F(0),extra-cap/9))
    return price(w,gate,common,s,l,p,cap)+(p*state_one if paired else 0)


def tables(ranks,p,cap):
    result = []
    for anchor in ("short","long"):
        tail = [price(F(2,998),[F(0)]*3,[F(0)]*3,s,l,p,cap) for s,l in COUNTS]
        grid = [None]*(MAXIMUM+1)
        for j in reversed(range(len(ranks))):
            row = [fees(ranks[j],s,l,p,cap,anchor) for s,l in COUNTS]
            tail = [max(a,b) for a,b in zip(row,tail)]
            if j <= MAXIMUM:
                grid[j] = row if j==0 else tail
        result.append(grid)
    return result


def averaged(tab,p,mode,t):
    mix = matchings(mode,t)
    short,ordinary,paired = bounds(p,mix,tab[0])
    long,_,_ = bounds(p,mix,tab[1])
    primes = [max(a,b) for a,b in zip(short,long)]
    return [max(sum(primes[:n]),sum(primes[1:n+1])) for n in range(MAXIMUM+1)],ordinary,paired


def options(mode):
    if mode == "short":
        return [F(t,100) for t in (48,54,57,59,61,64,66,68,72,76)]
    return [F(1,4)]


def assess(ranks,comp,deep,case,cap,mode):
    name,low,high,base = PROFILES[case]
    endpoints = [low+(high-low)*k/3 for k in range(4)]
    tables_by_p = {p:tables(ranks,p,cap) for p in endpoints}
    curves = {(p,t):averaged(tables_by_p[p],p,mode,t) for p in endpoints for t in options(mode)}
    reserve_by_p = {p:(reserve(cap,p) if case==3 else base)+cap/42 for p in endpoints}
    best = {}
    for np in range(MAXIMUM+1):
        for nc in range(MAXIMUM+1-np):
            for nd in range(max(0,10-np-nc),MAXIMUM+1-np-nc):
                required = np+nc+nd
                excess = []
                for begin,end in zip(endpoints,endpoints[1:]):
                    tests = []
                    for t in options(mode):
                        primary,secondary = [],[]
                        for p in (begin,end):
                            shallow,ordinary,paired = curves[p,t]
                            value = shallow[np]+ordinary*sum(comp[:nc])-reserve_by_p[p]
                            primary.append(value+ordinary*sum(deep[1:nd])+paired*sum(deep[:min(1,nd)]))
                            if t==F(59,100) and case:
                                secondary.append(value+deep_average(p,deep[:nd]))
                        tests.append(max(primary))
                        if secondary:
                            tests.append(max(secondary))
                    excess.append(min(tests))
                profile = np,nc,nd
                if required not in best or best[required][0] < max(excess):
                    best[required] = max(excess),profile
    print(name,mode,"upper excess at scale",SCALE,flush=True)
    print(" ".join(f"{k}: {ceil(value)} {typ}" for k,(value,typ) in sorted(best.items())),flush=True)
    return best


def main():
    if len(argv) != 2:
        raise SystemExit("supply the full suffix moment table")
    ranks = calibrated(Path(argv[1]))
    prime,comp = cofactor_types(18)
    weights = cofactor_weights(28)
    deep = sorted((w/3**j for w in weights for j in range(1,7)),reverse=True)
    assert deep[MAXIMUM-1] > max(weights[-1]/3,weights[0]/3**7)
    assert prime[:MAXIMUM+1] == [w for w,_,_,_ in ranks[:MAXIMUM+1]]
    assert prime[0] == SEVEN > prime[1]
    best = {}
    for case,cap in enumerate((F(18,11),F(54,29),F(2),F(2))):
        for mode in ("short","long","both"):
            trial = assess(ranks,comp,deep,case,cap,mode)
            for k,(value,shape) in trial.items():
                if k not in best or best[k][0] < value:
                    best[k] = value,case,mode,shape
    for k,(value,case,mode,shape) in sorted(best.items()):
        print("budget",k,"worst excess",ceil(value),"at",case,mode,shape,flush=True)
    assert best[10][0] < 0


if __name__=="__main__":
    main()
