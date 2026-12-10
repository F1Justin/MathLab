"""Endpoint data for eight groups with a prescribed missing or long pure class."""

from fractions import Fraction as F
from pathlib import Path
from sys import argv, stderr

from prepare_no45_absorbed_roots import COUNTS
from prepare_no45_calibrated_roots import calibrated_costs
from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_folded_pure_three_shape import HIGH_HEAD, LOW_HEAD, TAIL
from verify_no45_eight_group_second_anchor import deep_average
from verify_no45_fourteen_without_five_fifteen import price
from verify_no45_seven_group_shape import bounds, envelope, matchings


GROUPS = 8
SCALE = 10**8
SPLIT_HEAD = F(708924144,10**9)
GEOMETRIES = {
    "no81": (F(162,83),F(29,83),F(30,83)),
    "81-long": (F(2),F(29,81),F(10,27)),
    "no243": (F(486,245),F(83,245),F(84,245)),
    "81-short": (F(2),F(1,3),F(28,81)),
}


def reserve(cap, p):
    full = (cap-F(6,5))/F(4,5)
    split = F(27,2)*(cap/3-1+p)
    assert 0 <= split <= full <= 1
    return 1-TAIL-((1-full)*LOW_HEAD+(full-split)*HIGH_HEAD+split*SPLIT_HEAD)


def ceil(w):
    return -(-w.numerator*SCALE//w.denominator)


def possible_types(ranks, composite, deep, cap, low, high):
    phases = [low+(high-low)*j/4 for j in range(5)]
    profiles = [(u,v,GROUPS-u-v) for u in range(2,GROUPS+1) for v in range(GROUPS+1-u)]
    result = set()
    for begin,end in zip(phases,phases[1:]):
        centre = (begin+end)/2
        theta = (F(54,100),F(57,100),F(59,100),F(61,100),F(64,100),(1-centre)/(3*centre))
        old = {p: [] for p in (begin,end)}
        new = {}
        for p in (begin,end):
            grid = envelope(ranks,p,cap,GROUPS)
            for a in theta:
                old[p].append(bounds(p,matchings("short",a),grid))
            new[p] = bounds(p,matchings("short",F(59,100)),grid)
        for u,v,d in profiles:
            if any(all(sum(row[:u])+normal*sum(composite[:v]+deep[1:d])
                       +(paired*deep[0] if d else 0) < reserve(cap,p)
                       for p,(row,normal,paired) in ((p,old[p][j]) for p in (begin,end)))
                   for j in range(len(theta))):
                continue
            if all(sum(new[p][0][:u])+new[p][1]*sum(composite[:v])
                   +deep_average(p,deep[:d]) < reserve(cap,p) for p in (begin,end)):
                continue
            result.add((u,v,d))
    return sorted(result)


def main():
    if len(argv) != 3 or argv[2] not in GEOMETRIES:
        raise SystemExit(f"expected the moment table and one of {', '.join(GEOMETRIES)}")
    ranks = calibrated_costs(Path(argv[1]))
    prime,composite = cofactor_types(12)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1,7)),reverse=True)
    assert deep[GROUPS-1] > max(weights[-1]/3,weights[0]/3**7)
    assert prime[:GROUPS] == [w for w,_,_ in ranks[:GROUPS]]
    cap,low,high = GEOMETRIES[argv[2]]
    profiles = possible_types(ranks,composite,deep,cap,low,high)
    print(argv[2],profiles,"reserve",reserve(cap,low),reserve(cap,high),file=stderr)
    table = [envelope(ranks,p,cap,GROUPS) for p in (low,high)]
    for p,rows in zip((low,high),table):
        for j in range(2):
            rows[j] = [price(*ranks[j],s,l,p,cap) for s,l in COUNTS]
    print(low.numerator,low.denominator,high.numerator,high.denominator,
          int(SCALE*reserve(cap,low)),int(SCALE*reserve(cap,high)))
    print(len(profiles))
    for n_prime,n_comp,n_deep in profiles:
        print(n_prime,n_comp,n_deep)
        print(*(ceil(w) for w in prime[:n_prime]+composite[:n_comp]+deep[:n_deep]))
        for rows in table:
            for row in rows[:n_prime]:
                print(*(ceil(v) for v in row))


if __name__ == "__main__":
    main()
