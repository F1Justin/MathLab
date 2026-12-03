"""Largest Jacobi node signs for any prescribed number of chosen long columns."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from check_dyck_gap_cone import MASKS, bernstein_matrix, relative_tail, require_worker, sign_cone, spectral_bound, step


def occupied_time(states, band, flags, depth):
    after = defaultdict(int)
    for (up, down, marks), count in states.items():
        if marks < band - 1:
            continue
        for du, dd in ((1,0), (0,1), (0,0)):
            a, b = up+du, down+dd
            if a > depth or b > a:
                continue
            if du + dd:
                after[a,b,marks] += count
            if marks < flags and a > b:
                after[a,b,marks+1] += count
    return after


def moment_tables(mask, flags, depth):
    tables = [defaultdict(int) for _ in range(depth + 1)]
    states = {(0,0,0): 1}
    for time in range(1, max(mask,default=0) + 1):
        states = step(states, 'short', time in mask, depth)

    def bands(band, initial, occupied):
        if band > flags:
            for (up, down, marks), count in initial.items():
                if marks != flags:
                    continue
                for p in range(max(up,1), depth+1):
                    left = 2*p-up-down
                    add_up = p-up
                    ways = comb(left,add_up) - (comb(left,add_up-1) if add_up else 0)
                    tables[p][occupied + (left,)] += count * ways
            return
        current = {state:count for state,count in initial.items() if state[2] >= band-1}
        length = 0
        while current:
            bands(band+1, current, occupied+(length,))
            current = occupied_time(current, band, flags, depth)
            length += 1

    bands(1, states, ())
    return tables


def evaluate_counts(tables, mask, heights, n):
    previous = max(mask, default=0)
    gaps = []
    for h in (*heights, n):
        gaps.append(h-previous)
        previous = h
    result = [0] * len(tables)
    for p in range(1,len(tables)):
        for keys, count in tables[p].items():
            for gap, k in zip(gaps,keys):
                if k > gap:
                    break
                count *= comb(gap,k)
            else:
                result[p] += count
    return result


def direct_counts(mask, heights, n, depth):
    result = [0] * (depth+1)
    for rows in combinations(range(max(mask,default=0)+1, heights[-1]+1),len(heights)):
        if any(j>h for j,h in zip(rows,heights)):
            continue
        marked = {*rows, *mask}
        states = {(0,0): 1}
        for time in range(1,n+1):
            current = defaultdict(int)
            for (level,up),count in states.items():
                for move in (-1,0,1):
                    end = level + move
                    pairs = up + (move == 1)
                    if end >= 0 and pairs<=depth and (time not in marked or end > 0):
                        current[end,pairs] += count
            states = current
        for p in range(1,depth+1):
            result[p] += states.get((0,p),0)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--flags', type=int, default=3)
    parser.add_argument('--mask', choices=[*MASKS,'all'], default='empty')
    parser.add_argument('--floors', help='comma-separated translations of the integer gaps')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    require_worker()
    if args.flags < 1:
        parser.error('at least one chosen physical column is required')
    floors = tuple(map(int,args.floors.split(','))) if args.floors else (0,)*(args.flags+1)
    if len(floors) != args.flags+1 or min(floors)<0:
        parser.error('need one nonnegative origin per gap')
    depth, lo, hi = 8, Fraction(14), Fraction(15)
    floor = max(20, 4 + sum(floors))
    bracket = [spectral_bound(floor, lo, True), spectral_bound(floor, hi, False)]
    tail = relative_tail(Fraction(4), depth)
    if tail >= Fraction(1,60000):
        raise ArithmeticError('insufficient Dyck truncation')
    matrix = bernstein_matrix(lo,hi)
    controls = [([3]*args.flags, 7), (list(range(3,3+args.flags)), args.flags+5)]
    reports = []
    for name in (MASKS if args.mask=='all' else [args.mask]):
        data = [(mask,moment_tables(mask,args.flags,depth)) for mask in MASKS[name]]
        for mask,tables in data:
            for heights,n in controls:
                if direct_counts(mask,heights,n,depth) != evaluate_counts(tables,mask,heights,n):
                    raise ArithmeticError(('time recursion disagrees', name,mask,heights,n))
        result = sign_cone(data, floors, matrix, 1, floor)
        result['mask'] = name
        result['proved_at_actual_nodes'] = all(bracket) and result['failing_after_rank_elevation']==0
        reports.append(result)
    out = dict(flags=args.flags, gap_floors=floors, actual_rank_floor=floor,
               spectral_interval=[str(lo),str(hi)], jacobi_interval_tests=bracket,
               relative_tail_upper=str(tail), depth=depth, direct_count_controls=controls, results=reports)
    encoded=json.dumps(out,indent=2)+'\n'
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded,end='')


if __name__=='__main__':
    main()
