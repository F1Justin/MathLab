"""Average the exact cost of pairing two distinct trits at each shallow prime."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_absorbed_roots import COUNTS
from prepare_no45_calibrated_roots import PRIMES
from prepare_no45_eight_ternary_tail import GEOMETRIES, SCALE, ceil, reserve
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import SCALE as MOMENT_SCALE
from verify_no45_eight_group_second_anchor import deep_average
from verify_no45_fourteen_without_five_fifteen import price
from verify_no45_seven_group_shape import bounds, matchings
from verify_no45_ten_without_five import LAST_COUNT, TERNARY, extend


GROUPS = 8
CAP,LOW,HIGH = GEOMETRIES["81-short"]
THETAS = [F(t,100) for t in (48,51,54,57,59,61,64,66,68,71,74,77,80)]


def calibrated(path):
    rows = [tuple(map(int,line.split())) for line in path.read_text().splitlines()]
    moment = {(q,x):F(v,MOMENT_SCALE) for q,x,v in rows}
    expected = {(q,x) for q in PRIMES if q <= 97 for x in range(1,LAST_COUNT+1)}
    assert set(moment)==expected and len(rows)==len(expected) and min(moment.values()) >= 0
    full = [F(0),F(1)]+[F(0)]*(LAST_COUNT-1)
    result = []
    for q,cap in PRIMES.items():
        weight = cap/q
        delta = 1-1/cap
        loss = lambda a: cap*max(F(0),a-delta)
        density = lambda a: cap if a >= delta else 1/(1-a)
        savings = [[F(0)]*3 for _ in range(LAST_COUNT+1)]
        for x in range(1,LAST_COUNT+1):
            a = F(x,q-1)
            future = min(1/cap,moment.get((q,x),1/cap))
            for m in (1,2):
                b = a+F(m,q)
                saving = m*weight-(loss(b)-loss(a))-(density(b)-density(a))*future
                assert 0 <= saving <= m*weight
                savings[x][m] = saving if x == 1 else min(savings[x-1][m],saving)
            assert savings[x][1] <= savings[x][2]
        gate = [sum(full[i]*savings[2*i][m] for i in range(1,LAST_COUNT//2+1))
                for m in range(3)]
        common = [sum(TERNARY[t]*full[i]*savings[t*i][m]
                      for t in range(3,LAST_COUNT+1) for i in range(1,LAST_COUNT//t+1))
                  for m in range(3)]
        zero = weight-sum(full[i]*savings[i][1] for i in range(1,LAST_COUNT+1))
        result.append((weight,gate,common,zero))
        full = extend(full,q,cap)
    return sorted(result,reverse=True)


def cost(w,gate,common,zero,s,l,p,anchor):
    if anchor=="short" and l:
        return price(w,gate,common,s,l-1,p,CAP)+p*zero
    if anchor=="long" and s:
        return price(w,gate,common,s-1,l,p,CAP)+p*zero
    return price(w,gate,common,s,l,p,CAP)


def envelopes(ranks,p,groups):
    values = {}
    for anchor in ("short","long"):
        tail = [price(F(2,998),[F(0)]*3,[F(0)]*3,s,l,p,CAP) for s,l in COUNTS]
        table = [None]*groups
        for j in reversed(range(len(ranks))):
            row = [cost(*ranks[j],s,l,p,anchor) for s,l in COUNTS]
            tail = [max(b,a) for b,a in zip(tail,row)]
            if j < groups:
                table[j] = row if j < 2 else tail
        values[anchor] = table
    return values


def endpoint_means(data,p,theta):
    distribution = matchings("short",theta)
    results = {}
    for anchor in ("short","long"):
        row,ordinary,paired = bounds(p,distribution,data[anchor])
        results[anchor] = row
    return results,ordinary,paired


def main():
    if len(argv) != 2:
        raise SystemExit("supply the full two-sided moment table")
    ranks = calibrated(Path(argv[1]))
    prime,comp = cofactor_types(12)
    cofactor = cofactor_weights(25)
    deep = sorted((w/3**j for w in cofactor for j in range(1,7)),reverse=True)
    assert deep[GROUPS-1] > max(cofactor[-1]/3,cofactor[0]/3**7)
    assert prime[:GROUPS] == [w for w,_,_,_ in ranks[:GROUPS]]
    assert prime[:2] == [F(3,14),F(10,77)]
    data = {p:envelopes(ranks,p,GROUPS) for p in (LOW,HIGH)}
    means = {(p,t):endpoint_means(data[p],p,t) for p in (LOW,HIGH) for t in THETAS}
    print("full grid, first layer, scale",SCALE)
    for i in range(5):
        print("rank",i+1,"first-state cost upper",ceil(ranks[i][3]))
    for a in ("short","long"):
        for b in ("short","long"):
            shapes = []
            best = None
            for np in range(2,GROUPS+1):
                for nc in range(GROUPS-np+1):
                    nd = GROUPS-np-nc
                    tests = []
                    for t in THETAS:
                        primary,secondary = [],[]
                        for p in (LOW,HIGH):
                            rows,ordinary,paired = means[p,t]
                            shallow = rows[a][0]+rows[b][1]+sum(max(rows[z][j] for z in rows)
                                                               for j in range(2,np))
                            base = shallow+ordinary*sum(comp[:nc])-reserve(CAP,p)
                            primary.append(base+ordinary*sum(deep[1:nd])+paired*sum(deep[:min(1,nd)]))
                            if t == F(59,100):
                                secondary.append(base+deep_average(p,deep[:nd]))
                        tests.append(max(primary))
                        if secondary:
                            tests.append(max(secondary))
                    bound = min(tests)
                    if best is None or best[0] < bound:
                        best = (bound,(np,nc,nd))
                    if bound >= 0:
                        shapes.append((np,nc,nd))
            print("21",a,"33",b,"excess upper",ceil(best[0]),"at",best[1],"remaining",shapes,flush=True)
            with Path(f"disjoint-{a}-{b}.txt").open("w") as out:
                print(LOW.numerator,LOW.denominator,HIGH.numerator,HIGH.denominator,
                      int(SCALE*reserve(CAP,LOW)),int(SCALE*reserve(CAP,HIGH)),file=out)
                print(len(shapes),file=out)
                for np,nc,nd in shapes:
                    print(np,nc,nd,file=out)
                    print(*(ceil(w) for w in prime[:np]+comp[:nc]+deep[:nd]),file=out)
                    for p in (LOW,HIGH):
                        rows = data[p]
                        table = [rows[a][0],rows[b][1]] + [
                            [max(u,v) for u,v in zip(rows["short"][j],rows["long"][j])]
                            for j in range(2,np)]
                        for row in table:
                            print(*(ceil(v) for v in row),file=out)


if __name__ == "__main__":
    main()
