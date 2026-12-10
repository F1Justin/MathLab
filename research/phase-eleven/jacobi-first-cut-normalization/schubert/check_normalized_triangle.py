"""Directed tests of normalized two-cut sums at a specified Jacobi node."""

import argparse
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(research / "phase-ten/schubert"))

import fourth_fourier_sections as fourier
from check_fourth_fourier_heights import SCALE, fixed, half_cut, interpolation
from fourth_fourier_sections import FiniteKernel, arb, ctx, polysum, root
from flint import arb_poly

MAX_ROOT = 26
DENSITY_ORDER = 168


def enclose_root(index):
    coarse = root(index)
    left, right = coarse.lower(), coarse.upper()
    orientation = (-1)**(index-1)
    assert left >= 13
    assert orientation*left.bessel_j(1) > 0
    assert orientation*right.bessel_j(1) < 0
    for _ in range(296):
        mid = (left+right)/2
        value = orientation*mid.bessel_j(1)
        if value > 0:
            left = mid
        elif value < 0:
            right = mid
        else:
            raise ArithmeticError(("Bessel zero", index, str(mid)))
    result = left.union(right)
    assert coarse.contains(result) and result < MAX_ROOT
    return result


def deflate(poly, anchor):
    """Return the divided difference (p(X) - p(anchor)) / (X - anchor)."""
    running = arb(0)
    coefficients = []
    for coeff in reversed(poly.coeffs()[1:]):
        running = running*anchor+coeff
        coefficients.append(running)
    return arb_poly(coefficients[::-1])


def normalized_jets(kernel, y):
    if kernel.mask == 0:
        return [deflate(deflate(p, arb(0)), -kernel.h) for p in kernel.sections(y)]
    return [deflate(p, kernel.U) for p in kernel.sections(y)]


def unit_hermite(left, right):
    result = []
    for jet, orientation in ((left, 1), (right, -1)):
        result.append([
            polysum(jet[j]*(comb(k,j)*orientation**j*factorial(9-j))
                    for j in range(k+1))*(arb(1)/factorial(9))
            for k in range(5)
        ])
    return result[0]+result[1][::-1]


def band_polynomials(samples):
    return [[polysum(row[z]*w for row,w in zip(samples,weights,strict=True) if w)
             *(arb(1)/den)
             for z in range(10)] for weights,den in interpolation(12)]


def tile_tensor(polynomials, tile, orientation):
    sample_x = [arb(9*tile+j)/36 for j in range(10)]
    out = [[[0]*10 for _ in range(13)] for _ in range(10)]
    for k, row in enumerate(polynomials):
        h4 = Q(comb(k,4),10000*comb(12,4)) if k >= 4 else 0
        debit = (20*h4+Q(11,10**7))*SCALE
        loss = -(-debit.numerator//debit.denominator)
        for z, polynomial in enumerate(row):
            values = [fixed(orientation*polynomial(x)) for x in sample_x]
            for j, (weights, den) in enumerate(interpolation(9)):
                bound = sum(w*v[0 if w >= 0 else 1] for w,v in zip(weights,values,strict=True))//den
                out[j][k][z] = bound-loss
    return out


def prove(tensor, box, first_row, upper, depth=0):
    (x0,x1),(h0,h1),(z0,z1) = box
    if x1 < first_row*h0 or z1 < Q(249,100)*h0 or x0+z0 > upper:
        return 0, None
    floor = min(min(line) for slab in tensor for line in slab)
    if floor > 0:
        return 1, floor
    if depth >= 28:
        raise ArithmeticError(("uncertified", tuple(map(str,box)), floor))
    widths = [x1-x0,h1-h0,z1-z0]
    if x0 < first_row*h1:
        axis = 0 if widths[0] > first_row*widths[1] else 1
    elif z0 < Q(249,100)*h1:
        axis = 2 if widths[2] > Q(249,100)*widths[1] else 1
    elif x1+z1 > upper:
        axis = 2 if widths[2] > widths[0] else 0
    else:
        axis = max(range(3),key=lambda a: widths[a]*(4,10,1)[a])
    low,high = box[axis]
    mid = (low+high)/2
    results = []
    for new, span in zip(half_cut(tensor,axis), ((low,mid),(mid,high)), strict=True):
        child = list(box)
        child[axis] = span
        results.append(prove(new, child, first_row, upper, depth+1))
    finite = [v for _,v in results if v is not None]
    return sum(x for x,_ in results), min(finite) if finite else None


def check_sample(kernel, first, second):
    h = kernel.h
    X, Y = first*h, second*h
    original = kernel.sections(Y)[0]
    normal = normalized_jets(kernel,Y)[0](X)
    if kernel.mask == 0:
        correction = (X/h)*original(-h)
        denominator = X*(X+h)
    else:
        correction = arb(0)
        denominator = X-kernel.U
    numerator = normal*denominator-correction
    discrepancy = abs(numerator-kernel.direct(first,second))
    length = X-kernel.U
    area = length*(Y-(X+kernel.U)/2)
    assert discrepancy < arb(22)/100*h**4*(area+length), (kernel.mask, str(discrepancy))


def certify(index, mask):
    c = enclose_root(index)
    upper = Q(int((c*10**6).upper().ceil().unique_fmpz()),10**6)
    assert c < arb(upper.numerator)/upper.denominator
    tiles = -(-(4*upper).numerator//(4*upper).denominator)
    bands = int((c-3*arb.pi()).upper().ceil().unique_fmpz())
    assert c-3*arb.pi() < bands
    orientation = (-1)**index
    kernels = [FiniteKernel(j,120,mask,c) for j in range(13)]
    for first, second in ((4,108), (34,143)):
        check_sample(kernels[12],first,second)
    left = [normalized_jets(kernel,c) for kernel in kernels]
    leaves = 0
    worst = None
    for band in range(bands):
        right = [normalized_jets(kernel,c-band-1) for kernel in kernels]
        polys = band_polynomials([unit_hermite(a,b) for a,b in zip(left,right,strict=True)])
        left = right
        for tile in range(tiles):
            if Q(tile,4)+band > upper:
                break
            tensor = tile_tensor(polys,tile,orientation)
            box = [(Q(tile,4),Q(tile+1,4)),(Q(0),Q(1,10)),(Q(band),Q(band+1))]
            count, lower = prove(tensor,box,(1,2,3,3)[mask],upper)
            leaves += count
            if lower is not None and (worst is None or lower < worst[0]):
                worst = (lower,tile,band)
        print("band", index, mask, band, "leaves so far", leaves, "minimum", worst, flush=True)
    assert worst is not None
    print("CERTIFIED",index,mask,"largest cut",str(upper),"bands",bands,
          "positive leaves",leaves,"minimum and location",worst,"scale",SCALE,flush=True)


if __name__ == "__main__":
    from compute_guard import require_worker
    require_worker()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index",type=int,choices=range(5,9))
    parser.add_argument("mask",type=int,choices=range(4))
    args = parser.parse_args()
    ctx.prec = 416
    fourier.ORDER = DENSITY_ORDER
    certify(args.index,args.mask)
