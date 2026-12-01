"""Finite-rank Jacobi-node signs for any fixed number of marked long columns."""

import argparse
from collections import defaultdict
from fractions import Fraction
import json
from math import comb, lcm
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from check_dyck_gap_cone import MASKS, require_worker, shift_table
from check_dyck_many_heights import moment_tables


def node_count(n, d):
    # Positive row rescalings turn its Jacobi Sturm sequence into integer signs.
    lam = n * (n+3)
    numerator = lam * d.denominator
    denominator = numerator - d.numerator
    prev, cur = 1, 3*denominator
    last, changes = 1, 0
    for j in range(1,n):
        prev, cur = cur, (2*j+3)*denominator*cur - j*(j+2)*numerator*denominator*prev
        if cur:
            state = 1 if cur > 0 else -1
            changes += state != last
            last = state
    return changes, cur == 0


def node_weights(n, index, bits):
    lam = n*(n+3)
    low, high = Fraction(0), Fraction(lam)
    for _ in range(bits):
        mid = (low+high)/2
        larger, exact = node_count(n, mid)
        if exact and larger == index-1:
            low = high = mid
            break
        if larger >= index:
            high = mid
        else:
            low = mid
    if high >= lam:
        raise ArithmeticError(('uncertified positive mark denominator', n,index,high))
    a, b = low/(4*(lam-low)), high/(4*(lam-high))
    den = lcm(a.denominator,b.denominator)
    pmax = n//2
    scale = den**(pmax-1)
    multipliers = [0]
    for p in range(1,pmax+1):
        sign = (-1)**(index+p)
        endpoint = a if sign > 0 else b
        multipliers.append(sign*int(endpoint*den)**(p-1)*den**(pmax-p))
    return scale,multipliers


def grid_values(table, offsets, max_total):
    values = {key:value for key,value in shift_table(table, offsets).items() if sum(key)<=max_total}
    for axis in range(len(offsets)):
        result = defaultdict(int)
        for key,count in values.items():
            degree = key[axis]
            for more in range(max_total-sum(key)+1):
                dest = key[:axis] + (degree+more,) + key[axis+1:]
                result[dest] += comb(degree+more,degree)*count
        values = result
    return values


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--flags',type=int,default=3)
    parser.add_argument('--node',type=int,default=1)
    parser.add_argument('--min-rank',type=int,default=4)
    parser.add_argument('--max-rank',type=int,default=19)
    parser.add_argument('--bits',type=int,default=32)
    parser.add_argument('--mask',choices=[*MASKS,'all'],default='all')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    require_worker()
    start, end = max(args.min_rank,4,2*args.node), args.max_rank
    if start>end or args.flags<1 or args.node<1 or args.bits<1:
        parser.error('invalid rank interval, number of columns, node or precision')
    weights={n:node_weights(n,args.node,args.bits) for n in range(start,end+1)}
    depth=end//2
    total=sum(comb(n-4+args.flags,args.flags) for n in range(start,end+1))
    reports=[]
    for name in (MASKS if args.mask=='all' else [args.mask]):
        lower, first = defaultdict(int),defaultdict(int)
        for mask in MASKS[name]:
            offsets=(3-max(mask,default=0), *((0,)*(args.flags-1)),1)
            tables=moment_tables(mask,args.flags,depth)
            for p in range(1,depth+1):
                rows=grid_values(tables[p],offsets,end-4)
                for key,value in rows.items():
                    n=4+sum(key)
                    if n<start or p>n//2:
                        continue
                    scale,multipliers=weights[n]
                    lower[key]+=value*multipliers[p]
                    if p==1:
                        first[key]+=scale*value
        worst=None
        for key,base in first.items():
            value=lower[key]
            if value<=0:
                raise ArithmeticError(('nonpositive interval bound',name,key,4+sum(key)))
            if worst is None or value*worst[1] < worst[0]*base:
                worst=(value,base,key)
        info=None
        if worst:
            gaps=worst[2]
            heights=[]
            last=3
            for gap in gaps[:-1]:
                last+=gap
                heights.append(last)
            info=dict(rank=4+sum(gaps),heights=heights,ratio=str(Fraction(worst[0],worst[1])))
        reports.append(dict(mask=name,present=len(first),absent=total-len(first),minimum=info))
    out=dict(flags=args.flags,node=args.node,ranks=[start,end],dyck_pairs=depth,sturm_bisections=args.bits,
             height_lists=total,results=reports)
    raw=json.dumps(out,indent=2)+'\n'
    if args.output:
        args.output.write_text(raw)
    else:
        print(raw,end='')


if __name__=='__main__':
    main()
