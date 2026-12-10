"""Seven-group endpoint tables with certified low-prime suffix moments."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv, stderr

from prepare_no45_absorbed_roots import HIGH, LOW, RESERVE, SCALE, ceilings
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import SCALE as MOMENT_SCALE, caps, odd_primes_through
from verify_no45_seven_group_shape import bounds, envelope, matchings
from verify_no45_ten_without_five import LAST_COUNT, TERNARY, extend


PRIMES = caps(list(odd_primes_through(997)))


def calibrated_costs(moment_path):
    rows = [tuple(map(int,line.split())) for line in moment_path.read_text().splitlines()]
    expected = {(q,x) for q in PRIMES if q <= 97 for x in range(2,LAST_COUNT+1)}
    moment = {(q,x): F(v,MOMENT_SCALE) for q,x,v in rows}
    assert set(moment) == expected and len(rows) == len(expected)
    assert min(moment.values()) >= 0
    full = [F(0),F(1)]+[F(0)]*(LAST_COUNT-1)
    result = []
    for q,cap in PRIMES.items():
        weight = cap/q
        delta = 1-1/cap
        loss = lambda a: cap*max(F(0),a-delta)
        density = lambda a: cap if a >= delta else 1/(1-a)
        savings = [[F(0)]*3 for _ in range(LAST_COUNT+1)]
        for x in range(2,LAST_COUNT+1):
            a = F(x,q-1)
            future = min(1/cap,moment.get((q,x),1/cap))
            for m in (1,2):
                b = a+F(m,q)
                saving = m*weight-(loss(b)-loss(a))-(density(b)-density(a))*future
                assert 0 <= saving <= m*weight
                savings[x][m] = saving if x == 2 else min(savings[x-1][m],saving)
        gate = [sum(full[i]*savings[2*i][m] for i in range(1,LAST_COUNT//2+1))
                for m in range(3)]
        common = [sum(TERNARY[t]*full[i]*savings[t*i][m]
                      for t in range(3,LAST_COUNT+1) for i in range(1,LAST_COUNT//t+1))
                  for m in range(3)]
        result.append((weight,gate,common))
        full = extend(full,q,cap)
    return sorted(result,reverse=True)


def prefix_difference():
    # Lower bound for F(2)-F(1) using the prefix terms and common cap-one kernels.
    product = [F(0),F(1)]+[F(0)]*22
    mean = F(1)
    result = F(0)
    for q,cap in PRIMES.items():
        if q > 47:
            break
        threshold = (q-1)*(1-1/cap)
        assert threshold.denominator == 1 and threshold < len(product)
        t = threshold.numerator
        difference = mean+sum((max(0,t-2*x)-max(0,t-x))*product[x] for x in range(1,t))
        result += cap*difference/(q-1)
        product = extend(product,q,F(1))
        mean *= F(q,q-1)
    return result


def geometry(mode):
    if mode == "one-deep":
        return LOW,HIGH,RESERVE,lambda d: d == 1
    if mode == "81-long":
        return F(29,81),HIGH,RESERVE+F(2,81)*prefix_difference(),lambda d: d >= 1
    if mode == "general":
        return LOW,HIGH,RESERVE,lambda d: d >= 1
    raise ValueError(f"unknown mode {mode}")


def save(mode, ranks, prime, composite, deep):
    low,high,reserve,allowed = geometry(mode)
    endpoints = [low+(high-low)*i/4 for i in range(5)]
    table = {p: envelope(ranks,p,F(2),7) for p in endpoints}
    profiles = set()
    for left,right in zip(endpoints,endpoints[1:]):
        midpoint = (left+right)/2
        data = matchings("short",(1-midpoint)/(3*midpoint))
        for p in (left,right):
            shallow,usual,paired = bounds(p,data,table[p])
            for n_prime in range(2,8):
                for n_composite in range(8-n_prime):
                    n_deep = 7-n_prime-n_composite
                    if not allowed(n_deep):
                        continue
                    payment = sum(shallow[:n_prime])+usual*sum(composite[:n_composite]+deep[1:n_deep])
                    if n_deep:
                        payment += paired*deep[0]
                    if payment >= reserve:
                        profiles.add((n_prime,n_composite,n_deep))
    print(mode,"types",sorted(profiles),"reserve",reserve,file=stderr)
    with Path(mode+".txt").open("w") as out:
        preserve = reserve.numerator*SCALE//reserve.denominator
        print(low.numerator,low.denominator,high.numerator,high.denominator,preserve,file=out)
        print(len(profiles),file=out)
        for p,c,d in sorted(profiles):
            print(p,c,d,file=out)
            print(*(ceilings(w) for w in prime[:p]+composite[:c]+deep[:d]),file=out)
            for endpoint in (low,high):
                for row in table[endpoint][:p]:
                    print(*(ceilings(v) for v in row),file=out)


def main():
    if len(argv) < 3:
        raise SystemExit("expected suffix-moment file followed by mode names")
    ranks = calibrated_costs(Path(argv[1]))
    prime,composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1,7)),reverse=True)
    assert deep[6] > max(weights[-1]/3,weights[0]/3**7)
    assert prime[:7] == [w for w,_,_ in ranks[:7]]
    for mode in argv[2:]:
        save(mode,ranks,prime,composite,deep)


if __name__ == "__main__":
    main()
