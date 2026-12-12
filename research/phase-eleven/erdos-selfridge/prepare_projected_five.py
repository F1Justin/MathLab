"""Compute normalized physical caps and separate projection fees."""
from fractions import Fraction as F
from pathlib import Path
from sys import argv

from prepare_no45_all_disjoint import calibrated
from prepare_no45_calibrated_roots import PRIMES as CAPS
from verify_no45_fourteen_without_five_fifteen import price


SCALE = 10**9


def ceiling(x):
    return -(-SCALE*x.numerator//x.denominator)


def main():
    rows = calibrated(Path(argv[1]))
    by_weight = {w:price(w,gate,common,0,1,F(1,3),F(2))+zero/3
                 for w,gate,common,zero in rows}
    assert len(rows) == len(by_weight)
    fees = {p:by_weight[c/p] for p,c in CAPS.items()}
    fees[3] = F(2,3)
    branch = {w:price(w,gate,common,0,1,F(1,3),F(2))
              for w,gate,common,zero in rows}
    narrow = {p:branch[c/p] for p,c in CAPS.items()}
    rates = {q:c/q for q,c in CAPS.items()}
    rates[3] = F(2,3)
    for p in (3,7,11,13,17,19,23,29,31,37,41,43,47,53,59):
        rate = max(F(2,998), *(v for q,v in rates.items() if q>=p))
        c = p*rate
        fee = max(F(2,998), *(v for q,v in fees.items() if q>=p))
        assert 0 < fee <= rate
        extra = max(F(2,998), F(3,14)*rate, *(v for q,v in narrow.items() if q>=p))
        print(ceiling(c),ceiling(fee),ceiling(extra))


if __name__ == '__main__':
    main()
