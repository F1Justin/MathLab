"""Compare the order-statistic law with direct Motzkin path enumeration."""

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def direct(n):
    counts=Counter()
    def walk(i, height, up, positive, first):
        if i == n:
            if height == 0:
                counts[up, positive, first] += 1
            return
        for step in (-1, 0, 1):
            h=height+step
            if 0 <= h <= n-i-1:
                walk(i+1, h, up+(step == 1), positive+(h > 0),
                     h > 0 if i == 0 else first)
    walk(0, 0, 0, 0, False)
    return counts


def audit(n):
    tally=direct(n)
    for p in range(1, n//2+1):
        total=comb(n, 2*p)*comb(2*p, p)//(p+1)
        for h in range(1, n):
            expected=Fraction(total*(n-h)*comb(h-1,p-1), comb(n,p+1))
            if expected != tally[p,h,False]+tally[p,h,True]:
                raise ArithmeticError(("all",n,p,h,expected,tally))
            ratio=1-Fraction(n-2*p,n-p-1)*(1-Fraction(1,n-h))
            if expected*ratio != tally[p,h,True]:
                raise ArithmeticError(("first",n,p,h,expected*ratio,tally))
    if tally[0,0,False] != 1:
        raise ArithmeticError("Missing horizontal path.")
    return dict(rank=n, excursions=sum(tally.values()), occupied_classes=len(tally))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--last",type=int,default=10,choices=range(3,13))
    args=parser.parse_args()
    require_worker()
    print(json.dumps([audit(n) for n in range(3,args.last+1)]))


if __name__ == "__main__":
    main()
