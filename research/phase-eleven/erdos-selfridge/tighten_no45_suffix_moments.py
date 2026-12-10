"""Subtract a cap-one lower bound for the omitted zero-increment term."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv

from verify_mixed_fifteen import SCALE, caps, ceil_fraction, odd_primes_through


def lower_suffix(primes, q, x):
    later = [(r,c) for r,c in primes.items() if r > q]
    first, cap = later[0]
    threshold = (first-1)*(1-1/cap)
    payment = cap*max(F(0),x-threshold)/(first-1)
    for r,c in later[1:]:
        threshold = (r-1)*(1-1/c)
        positive = int(threshold/x)+1
        hinge = (x*(positive+F(1,first-1))-threshold)/first**(positive-1)
        payment += c*hinge/(r-1)
    return payment


def main():
    if len(argv) != 2:
        raise SystemExit("expected the original suffix-moment table")
    primes = caps(list(odd_primes_through(997)))
    for row in Path(argv[1]).read_text().splitlines():
        q,x,moment = map(int,row.split())
        tighter = F(moment,SCALE)-lower_suffix(primes,q,x)/q
        assert tighter >= 0
        print(q,x,ceil_fraction(SCALE*tighter))


if __name__ == "__main__":
    main()
