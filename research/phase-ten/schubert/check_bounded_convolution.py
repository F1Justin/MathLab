"""All first heights at a bounded second height, using true-node convolutions.

Low ranks use the original four marked pair sums at dyadic Jacobi brackets.
High ranks use the rational Newton identities of check_bounded_double.
"""

import argparse
import json
from math import isqrt

from check_bounded_double import SCALE, cleared_row, isolated_brackets, jacobi, positive, require


def infinite_ranks(second, floor):
    samples = [cleared_row(floor+i, second) for i in range(second)]
    count = leaves = depth = 0
    for key in samples[0]:
        values = [sample[key] for sample in samples]
        while values:
            polynomial = values[0]
            require(bool(polynomial), ("vanishing Newton coefficient", second, key))
            try:
                added, level = positive(polynomial.numer())
            except ArithmeticError as error:
                raise ArithmeticError(("Newton sign", second, floor, key, len(values))) from error
            leaves += added
            depth = max(depth, level)
            count += 1
            values = [b-a for a,b in zip(values, values[1:])]
    return dict(newton_coefficients=count, positive_leaves=leaves, max_depth=depth)


def actual_components(n, second, left, right):
    x, width = (left+right)//2, (right-left)//2
    require(left == x-width and right == x+width, "dyadic midpoint")
    A = jacobi(n, x)
    min_u = isqrt(SCALE*SCALE-right*right)
    error = 4*n + (n*width*SCALE + min_u-1)//min_u + 3*width+5
    require(100*error < SCALE, "product error")
    drift = x*A[n-1]//SCALE
    require(abs(drift) > error, "anchor orientation")
    orientation = 1 if drift > 0 else -1
    y = (x*x-SCALE*SCALE)//(4*SCALE)
    b = (5*x*x-SCALE*SCALE)//(4*SCALE)
    alpha_b = (2*n+1)*b//(n-1)
    alpha_y = (2*n+1)*y//(n-1)
    row_drifts = (0, drift, drift*alpha_b//SCALE, drift+drift*alpha_y//SCALE)
    starts = (1, 2, 3, 3)
    masks = [[0]*(second+1) for _ in starts]
    for j in range(1, second+1):
        masks[0][j] = A[j]
        if j >= 2:
            masks[1][j] = A[j]-x*A[j-1]//SCALE
        if j >= 3:
            masks[2][j] = A[j]-b*A[j-2]//SCALE
            masks[3][j] = masks[1][j]-y*A[j-2]//SCALE
    return A, masks, row_drifts, starts, error, orientation


def actual_node(n, second, left, right):
    A, masks, row_drifts, starts, error, orientation = actual_components(
        n, second, left, right)

    # All four masks share the last convolution. It is computed before the
    # mask sums and keeps both forward factors at their full integer precision.
    conv = [sum(A[k-j]*A[n-k] for k in range(j+1, second+1))
            for j in range(second+1)]
    prefix = [[0]*(second+1) for _ in starts]
    for group, (start, mask, raw_drift) in enumerate(zip(starts, masks, row_drifts)):
        total = suffix = 0
        single = [mask[j]*A[n-j] for j in range(second+1)]
        suffix = sum(single[start+1:])
        for j in range(start, second+1):
            pairs = second-j
            total += (pairs*(raw_drift*SCALE + single[j]) + suffix)*SCALE - mask[j]*conv[j]
            prefix[group][j] = total
            if pairs:
                suffix -= single[j+1]
    checked = 0
    worst = None
    # 100 error units for each unordered pair covers even the two-mask sum.
    debit_per_pair = 100*error*SCALE*SCALE
    for height in range(3, second+1):
        count = height*second-height*(height+1)//2
        exact_bound = count*debit_per_pair
        for group, candidate in enumerate((prefix[0][height], prefix[1][height],
                                           prefix[1][height]+prefix[2][height],
                                           prefix[3][height])):
            if group == 3 and second == 3:
                continue
            margin = orientation*candidate-exact_bound
            require(margin > 0, ("finite node", n, second, height, group))
            worst = margin if worst is None else min(worst, margin)
            checked += 1
    return checked, worst


def finite_ranks(second, floor):
    nodes = signs = 0
    worst = None
    for n in range(second+1, floor):
        for _, left, right, _ in isolated_brackets(n):
            checked, margin = actual_node(n, second, left, right)
            signs += checked
            nodes += 1
            worst = margin if worst is None else min(worst, margin)
    return dict(positive_nodes=nodes, mixed_signs=signs,
                minimum_scaled_margin=None if worst is None else str(worst),
                margin_denominator=str(SCALE**3))


def main():
    from compute_guard import require_worker
    require_worker()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--second", type=int, required=True)
    parser.add_argument("--floor", type=int, required=True)
    parser.add_argument("--part", choices=("both", "finite", "infinite"), default="both")
    args = parser.parse_args()
    if not 4 <= args.second < args.floor:
        parser.error("require 4 <= second height < rank floor")
    result = dict(second=args.second, floor=args.floor)
    if args.part in ("both","infinite"):
        result.update(infinite_ranks(args.second, args.floor))
    if args.part in ("both","finite"):
        result.update(finite_ranks(args.second, args.floor))
    print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
