"""Pair and cofactor lower bounds using disjoint first-trit indicators."""
from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_all_disjoint import PRIMES, calibrated
from verify_no45_fourteen_without_five_fifteen import price

RESERVE = 1-F(19*738582927+8*738824658,27*10**9)
SCALE = 10**12
LIMIT = 320
DEPTH = 6


def ceil(w):
    return -(-SCALE*w.numerator//w.denominator)


def composite_weights():
    prime,comp = [],[]
    for p,c in PRIMES.items():
        powers = [c/p**e for e in range(1,6)]
        comp = sorted(comp+powers[1:]+[w*f for w in prime+comp for f in powers],
                      reverse=True)[:LIMIT]
        prime.append(c/p)
    assert len(comp)==LIMIT and len(prime)==len(set(prime))
    return sorted(prime,reverse=True),comp


def sorted_data(ranks,comp,no7,base):
    branch = F(2,3) if base==1 else F(1)
    threshold = max(F(10,7*998),F(2,7**6),comp[-1])
    assert F(3,14)/4**DEPTH < threshold
    groups,clusters = [],[]
    for w,gate,common,zero in ranks:
        same = price(w,gate,common,0,1,F(1,3),F(2))
        value = max(same,zero/3) if base==1 else same+zero/3
        if no7 and w == F(3,14):
            value = w*F(2,9)
        assert 0 <= value <= branch*w
        groups.append((value,branch*w))
    groups.extend((branch*w,branch*w) for w in comp)
    clusters = sorted((ceil(a+w/3) for a,w in groups),reverse=True)
    rows = [(ceil(a),*(ceil(w/4**j) for j in range(1,DEPTH+1))) for a,w in groups]
    missing = ceil(branch*threshold)
    cluster_missing = ceil(4*branch*threshold/3)
    return rows,clusters,missing,cluster_missing


def count(sorted_values,missing,target):
    total = index = 0
    while total < target:
        v = max(missing,sorted_values[index] if index<len(sorted_values) else 0)
        total += v
        index += 1
    return index,total-v,v


def result(ranks,comp,no7,base):
    rows,clusters,missing,cluster_missing = sorted_data(ranks,comp,no7,base)
    labels = sorted((w for row in rows for w in row),reverse=True)
    target = int(SCALE*base*(RESERVE+(F(1,21) if no7 else F(0))))
    pairs,before,last = count(labels,missing,target)
    cofactors,total,end = count(clusters,cluster_missing,target)
    print(f"digits={base} missing-seven={int(no7)} target={target}",flush=True)
    print(f"pairs>={pairs} before={before} next={last} missing-cap={missing}",flush=True)
    print(f"cofactors>={cofactors} before={total} next={end} missing-cap={cluster_missing}",flush=True)
    # For every cutoff lambda the unused contribution of each cofactor is
    # at most the sum of positive excesses over lambda in its own row.
    tests = {missing,*[v for v in labels if v>missing]}
    trade = {k:(pairs,0) for k in range(cofactors,pairs)}
    for v in tests:
        remainder = sorted((sum(max(0,u-v) for u in row) for row in rows),reverse=True)
        partial = 0
        for d in range(1,pairs):
            partial += remainder[d-1] if d <= len(remainder) else 0
            if d >= cofactors:
                guess = (target-partial+v-1)//v
                if guess > trade[d][0]:
                    trade[d] = guess,v
    frontier = []
    old = 0
    for d,(number,v) in trade.items():
        if number != old:
            frontier.append((d,number,v))
            old = number
    print("frontier (cofactors, pairs lower bound, cutoff)",frontier,flush=True)
    return pairs,cofactors


def main():
    if len(argv) != 2:
        raise SystemExit("supply the full suffix moment table")
    ranks = calibrated(Path(argv[1]))
    prime,comp = composite_weights()
    assert prime == [w for w,_,_,_ in ranks]
    assert prime[0]==F(3,14) and comp[0] < prime[0]
    print("scale",SCALE,flush=True)
    for no7 in (False,True):
        for base in (1,2,3,4,5):
            m,d = result(ranks,comp,no7,base)
            assert m >= 2 and d >= 2
            if base >= 4:
                assert m > 19 and d > 9


if __name__ == "__main__":
    main()
