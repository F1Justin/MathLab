"""Check larger cofactor partitions after the direct five-fibre reduction."""

from argparse import ArgumentParser

from verify_five_groups import SCALE, divisor_closed_sets, intersection_bound, weight

THRESHOLD = 1307*SCALE//5000


def candidate_partition(cofactors):
    if sum(map(weight,cofactors)) < 4*THRESHOLD:
        return None
    count = 1 << len(cofactors)
    sums = [0]*count
    subsets = [()]*count
    for mask in range(1,count):
        bit = mask & -mask
        d = cofactors[bit.bit_length()-1]
        sums[mask] = sums[mask^bit]+weight(d)
        subsets[mask] = (d,*subsets[mask^bit])

    def search(remaining, needed, previous):
        if sums[remaining] < needed*THRESHOLD:
            return None
        if needed == 1:
            group = subsets[remaining]
            for other in previous:
                if intersection_bound(1,(other,group)) < THRESHOLD:
                    return None
            groups = (*previous,group)
            return groups if intersection_bound(1,groups) >= THRESHOLD else None
        first = remaining & -remaining
        chosen = remaining
        while chosen:
            rest = remaining^chosen
            if (chosen & first and sums[chosen] >= THRESHOLD
                    and sums[rest] >= (needed-1)*THRESHOLD):
                group = subsets[chosen]
                if all(intersection_bound(1,(other,group)) >= THRESHOLD for other in previous):
                    result = search(rest,needed-1,(*previous,group))
                    if result is not None:
                        return result
            chosen = (chosen-1) & remaining
        return None

    return search(count-1,4,())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('size', type=int, choices=range(11,14), nargs='?', default=11)
    args = parser.parse_args()
    ideals = divisor_closed_sets(args.size)
    for i, divisors in enumerate(ideals):
        if i%64 == 0:
            intersection_bound.cache_clear()
        groups = candidate_partition(divisors[1:])
        if groups is not None:
            raise ArithmeticError((divisors,groups,intersection_bound(1,groups)))
    print('cofactors', args.size, 'divisor-closed sets', len(ideals),
          'every four-group intersection below', THRESHOLD, '/', SCALE, flush=True)


if __name__ == '__main__':
    main()
