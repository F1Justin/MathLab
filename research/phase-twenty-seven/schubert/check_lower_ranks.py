"""Check the true Jacobi nodes below the normalized triangle rank cutoffs."""

from argparse import ArgumentParser
import json
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(research/"phase-ten/schubert"))
from check_bounded_convolution import actual_components
from check_bounded_double import SCALE, isolated_brackets, require

RANK_FLOOR = {5:170, 6:200, 7:230, 8:260}


def certify(n, node):
    index, left, right, _ = node
    A, masks, drifts, starts, error, sign = actual_components(n,n-1,left,right)
    assert sign == (-1)**(index-1)
    scale2 = SCALE*SCALE
    sums = [[0]*n for _ in starts]
    singles = [[mask[j]*A[n-j]*SCALE for j in range(n)] for mask in masks]
    drift = [d*scale2 for d in drifts]
    debit = 100*error*scale2
    worst = [None]*4
    checked_pairs = 0
    for k in range(2,n):
        row = [0]*4
        last = A[n-k]
        for j in range(1,k):
            last_two = A[k-j]*last
            for g,start in enumerate(starts):
                if j >= start:
                    row[g] += (drift[g]+singles[g][j]+singles[g][k]-masks[g][j]*last_two)
                sums[g][j] += row[g]
        for values in sums:
            values[k] = values[k-1]
        if k <= 86:
            continue
        for H in range(1,k+1):
            count = H*k-H*(H+1)//2
            groups = (sums[0][H], sums[1][H], sums[1][H]+sums[2][H], sums[3][H])
            for g, value in enumerate(groups):
                if H < (1,2,2,3)[g]:
                    require(value == 0, ("absent", n,index,H,k,g))
                    continue
                margin = sign*value-count*debit
                require(margin > 0, ("indeterminate", n,index,H,k,g,margin))
                record = (margin,n,H,k)
                if worst[g] is None or record < worst[g]:
                    worst[g] = record
            checked_pairs += 1
    return checked_pairs, worst


def run(indices):
    pairs = {index:0 for index in indices}
    worst = {index:[None]*4 for index in indices}
    for n in range(88, max(RANK_FLOOR[i] for i in indices)):
        nodes = tuple(isolated_brackets(n))
        require(len(nodes)==n//2, ("positive root count",n))
        for index in indices:
            if n >= RANK_FLOOR[index]:
                continue
            node = nodes[index-1]
            assert node[0] == index
            count, minima = certify(n,node)
            pairs[index] += count
            prior = worst[index]
            worst[index] = [record if old is None else min(record,old)
                            for old,record in zip(prior,minima,strict=True)]
        if n%25 == 0:
            print("completed rank",n,flush=True)
    for i in indices:
        print(json.dumps({
            "index":i,"rank_range":[88,RANK_FLOOR[i]-1],
            "second_heights":"87..n-1","height_pairs":pairs[i],
            "denominator":str(SCALE**3),"least_numerators":worst[i],
        }),flush=True)


if __name__ == "__main__":
    sys.path.insert(0,str(research/"phase-nine"))
    from compute_guard import require_worker
    require_worker()
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("indices", nargs="+", type=int, choices=RANK_FLOOR)
    run(cli.parse_args().indices)
