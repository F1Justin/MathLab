"""All physical two-cut group signs at the fourth node by streaming column prefixes."""

import json

from check_bounded_convolution import actual_components
from check_bounded_double import SCALE, isolated_brackets, require


def certify(n):
    # Exhausting the brackets accounts for every positive root of this row.
    brackets = list(isolated_brackets(n))
    index, left, right, _ = brackets[3]
    require(index == 4 and len(brackets) == n//2, ("fourth index", n))
    A, masks, drifts, starts, error, sign = actual_components(n, n-1, left, right)
    totals = [[0]*n for _ in starts]
    scale2 = SCALE*SCALE
    singles = [[mask[j]*A[n-j]*SCALE for j in range(n)] for mask in masks]
    scaled_drift = [drift*scale2 for drift in drifts]
    debit = 100*error*scale2
    floors = [None]*4
    checked = pairs = 0
    for second in range(2, n):
        prefix = [0]*4
        for first in range(1, second):
            paired = A[second-first]*A[n-second]
            for group, start in enumerate(starts):
                if first >= start:
                    prefix[group] += (scaled_drift[group]+singles[group][first]
                                      +singles[group][second]-masks[group][first]*paired)
                totals[group][first] += prefix[group]
            pairs += 1
        for group in range(4):
            totals[group][second] = totals[group][second-1]
        for first in range(1, second+1):
            count = first*second-first*(first+1)//2
            candidates = (totals[0][first], totals[1][first],
                          totals[1][first]+totals[2][first], totals[3][first])
            for group, candidate in enumerate(candidates):
                start = (1, 2, 2, 3)[group]
                if min(first, second-1) < start:
                    require(candidate == 0, ("absent group", n, first, second, group))
                    continue
                margin = sign*candidate-count*debit
                require(margin > 0, ("indeterminate", n, first, second, group, margin))
                record = (margin, n, first, second)
                if floors[group] is None or record < floors[group]:
                    floors[group] = record
                checked += 1
    return pairs, checked, floors


if __name__ == "__main__":
    from compute_guard import require_worker
    require_worker()
    first_rank, last_rank = 27, 133
    totals = [0, 0]
    minima = [None]*4
    for rank in range(first_rank, last_rank+1):
        pairs, cases, floors = certify(rank)
        totals[0] += pairs
        totals[1] += cases
        for group, record in enumerate(floors):
            if minima[group] is None or record < minima[group]:
                minima[group] = record
    print(json.dumps({"ranks":[first_rank,last_rank], "index":4, "row_pairs":totals[0],
                      "physical_group_signs":totals[1], "margin_denominator":str(SCALE**3),
                      "lower_numerators_and_locations":minima}, sort_keys=True))
