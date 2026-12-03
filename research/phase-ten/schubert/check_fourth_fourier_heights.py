"""Directed polynomial tests for the intermediate fourth Jacobi ranks."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, lcm

from fourth_fourier_sections import FiniteKernel, arb, ctx, fourth_root, polysum


SCALE = 1 << 50


def normalized(weights):
    denominator = lcm(*(w.denominator for w in weights))
    return [w.numerator*(denominator//w.denominator) for w in weights], denominator


@lru_cache(None)
def interpolation(degree):
    # Inverting the Bernstein evaluation matrix over Q preserves both endpoints.
    size = degree+1
    matrix = []
    for j in range(size):
        basis = [F(comb(degree, k)*j**k*(degree-j)**(degree-k), degree**degree)
                 for k in range(size)]
        matrix.append(basis+[F(k == j) for k in range(size)])
    for k in range(size):
        pivot = next(j for j in range(k, size) if matrix[j][k])
        matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
        scale = matrix[k][k]
        matrix[k] = [q/scale for q in matrix[k]]
        for j in range(size):
            if j != k and matrix[j][k]:
                scale = matrix[j][k]
                matrix[j] = [a-scale*b for a, b in zip(matrix[j], matrix[k])]
    return [normalized(row[size:]) for row in matrix]


def hermite(left, right):
    sides = []
    scale = arb(1)/factorial(9)
    for jet, width in ((left, 2), (right, -2)):
        sides.append([polysum(jet[r]*(comb(k,r)*width**r*factorial(9-r))
                              for r in range(k+1))*scale for k in range(5)])
    return sides[0]+sides[1][::-1]


def section_polynomials(mask, c):
    sampled = []
    for j in range(13):
        kernel = FiniteKernel(j, 120, mask, c)
        jets = [kernel.sections(c-z) for z in (0, 2, 4)]
        sampled.append([hermite(jets[k], jets[k+1]) for k in range(2)])
    return [[[polysum(sampled[j][band][z]*w for j,w in enumerate(weights) if w)*(arb(1)/den)
              for z in range(10)] for weights, den in interpolation(12)]
            for band in range(2)]


def fixed(v):
    scaled = v*SCALE
    return (int(scaled.lower().floor().unique_fmpz()),
            int(scaled.upper().ceil().unique_fmpz()))


def tile_tensor(polynomials, tile):
    samples = [(arb(9*tile+j)/36) for j in range(10)]
    out = [[[0]*10 for _ in range(13)] for _ in range(10)]
    for k, row in enumerate(polynomials):
        # The quartic h debit in the degree-12 Bernstein basis on [0,.1].
        h4 = F(comb(k, 4) if k >= 4 else 0, 10000*comb(12, 4))
        for z, polynomial in enumerate(row):
            values = [fixed(polynomial(x)) for x in samples]
            for j, (weights, den) in enumerate(interpolation(9)):
                bound = sum(w*v[0 if w >= 0 else 1] for w,v in zip(weights,values))//den
                x = F(9*tile+j, 36)
                debit = (F(982,100)*h4+F(64,100000))*x+F(1,10**7)
                out[j][k][z] = bound-(-(-debit.numerator*SCALE//debit.denominator))
    return out


def half_cut(tensor, axis):
    dimensions = (10,13,10)
    first = [[[0]*10 for _ in range(13)] for _ in range(10)]
    last = [[[0]*10 for _ in range(13)] for _ in range(10)]
    others = [v for v in range(3) if v != axis]
    for i in range(dimensions[others[0]]):
        for j in range(dimensions[others[1]]):
            index = [0,0,0]
            index[others[0]], index[others[1]] = i,j
            line = []
            addresses = []
            for m in range(dimensions[axis]):
                index[axis] = m
                x,h,z = index
                addresses.append((x,h,z))
                line.append(tensor[x][h][z])
            ends = []
            while len(line)>1:
                ends.append((line[0],line[-1]))
                line = [(a+b)//2 for a,b in zip(line,line[1:])]
            lef = [v[0] for v in ends]+line
            rig = line+[v[1] for v in reversed(ends)]
            for (x,h,z), a,b in zip(addresses,lef,rig):
                first[x][h][z], last[x][h][z] = a,b
    return first,last


def prove(tensor, box, first_row, depth=0):
    (x0,x1),(h0,h1),(z0,z1) = box
    if x1 < first_row*h0 or z1 < F(249,100)*h0 or x0+z0 > F(13324,1000) or z0 > F(39,10):
        return 0, None
    if x1 <= F(1,4) and h1 <= F(8,1000):
        return 0, None
    floor = min(min(line) for slab in tensor for line in slab)
    if floor > 0:
        return 1, floor
    if depth >= 24:
        raise ArithmeticError(("uncertified polynomial cell", tuple(map(str,box)), floor))
    widths = [x1-x0,h1-h0,z1-z0]
    if x0 < first_row*h1:
        axis = 0 if widths[0] > first_row*widths[1] else 1
    elif z0 < F(249,100)*h1:
        axis = 2 if widths[2] > F(249,100)*widths[1] else 1
    elif x1+z1 > F(13324,1000):
        axis = 2 if widths[2] > widths[0] else 0
    else:
        axis = max(range(3),key=lambda a: widths[a]*(4,10,F(1,2))[a])
    low,high = box[axis]
    mid = (low+high)/2
    results = []
    for new, span in zip(half_cut(tensor,axis), ((low,mid),(mid,high))):
        child = list(box)
        child[axis] = span
        results.append(prove(new, child, first_row, depth+1))
    finite = [v for _,v in results if v is not None]
    return sum(x for x,_ in results), min(finite) if finite else None


def main():
    from compute_guard import require_worker
    require_worker()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mask", type=int, choices=range(4), required=True)
    parser.add_argument("--first-tile", type=int, default=0)
    parser.add_argument("--last-tile", type=int, default=53)
    args = parser.parse_args()
    if not 0 <= args.first_tile <= args.last_tile <= 53:
        parser.error("use a closed tile interval in 0..53")
    ctx.prec = 320
    c = fourth_root()
    polynomials = section_polynomials(args.mask, c)
    faces, worst = 0, None
    for tile in range(args.first_tile, args.last_tile+1):
        for band in range(2):
            tensor = tile_tensor(polynomials[band], tile)
            box = [(F(tile,4),F(tile+1,4)),(F(0),F(1,10)),(F(2*band),F(2*band+2))]
            count, lower = prove(tensor,box,(1,2,3,3)[args.mask])
            faces += count
            if lower is not None and (worst is None or lower < worst[0]):
                worst = (lower,tile,band)
    print("physical fourth Fourier mask",args.mask,"tiles",args.first_tile,args.last_tile,
          "positive leaves",faces,"minimum numerator and tile",worst,"scale",SCALE)


if __name__ == "__main__":
    main()
