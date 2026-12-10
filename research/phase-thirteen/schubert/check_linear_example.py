"""Check the placement comparison and adjacent root order in a weighted example."""
from fractions import Fraction as Q
from itertools import combinations
import json
from math import comb, prod


def placement_weights(rank, heights, weights, width):
    total = [0]*(1 << (rank-1))
    for mask in range(len(total)):
        rows = [j+1 for j in range(rank-1) if mask >> j & 1]
        for k in range(min(len(rows),len(heights))+1):
            for columns in combinations(range(len(heights)),k):
                if all(row <= heights[c] for row,c in zip(rows,columns)):
                    total[mask] += prod(weights[c] for c in columns)*comb(width,len(rows)-k)
    empty = [sum(value for occupied,value in enumerate(total) if not vacant & occupied)
             for vacant in range(len(total))]
    for mask, value in enumerate(empty):
        for j in range(rank-1):
            if mask >> j & 1:
                assert value*(width-rank+1) <= (rank-1)*empty[mask ^ (1 << j)]
    return empty


def path_counts(rank, vacant):
    coefficients = [0]*(rank//2+1)

    def visit(step, level, rises, returned):
        if step == rank:
            assert level == 0
            coefficients[rises] += vacant[returned]
            return
        for delta in (-1,0,1):
            next_level = level+delta
            if next_level < 0 or next_level > rank-step-1:
                continue
            next_mask = returned
            if step+1 < rank and next_level == 0:
                next_mask |= 1 << step
            visit(step+1,next_level,rises+int(delta==1),next_mask)

    visit(0,0,0,0)
    return coefficients


def root_brackets(points, rank, coefficients):
    def value(x):
        y = (x*x-1)/4
        return sum(c*x**(rank-2*i)*y**i for i,c in enumerate(coefficients))

    signs = [value(x) for x in points]
    brackets = [(a,b) for a,b,fa,fb in zip(points,points[1:],signs,signs[1:]) if fa*fb<0]
    brackets += [(point,point) for point, sign in zip(points,signs) if sign == 0]
    assert len(brackets) == rank
    return sorted(brackets)


def main():
    weights, width = [2,0,3,5], 60
    old = placement_weights(5, [1,2,2,4], weights, width)
    new = placement_weights(6, [1,2,2,5], weights, width)
    assert 5*new[0] >= (width-5+1)*old[0]
    points = sorted(
        {Q(i,128) for i in range(-128,129)} |
        {sign*(1-Q(1,10**k)) for k in range(1,19) for sign in (-1,1)}
    )
    combined = sorted(
        [(a,b,rank) for rank, vacant in [(5,old),(6,new)]
         for a,b in root_brackets(points,rank,path_counts(rank,vacant))]
    )
    assert [rank for _,_,rank in combined] == [6,5]*5+[6]
    assert all(a[1] <= b[0] for a,b in zip(combined,combined[1:]))
    print(json.dumps({"ranks":[5,6],"added_columns":width,"old_weights":weights,
                      "placement_weights":[old[0],new[0]],
                      "separated_root_brackets":[[str(a),str(b),r] for a,b,r in combined]}))


if __name__ == "__main__":
    main()
