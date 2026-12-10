"""Use the first-cut mean in the normalized Schubert transfer debit."""

import argparse
from fractions import Fraction as Q
import json
from math import ceil, comb
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(research/"phase-eleven/jacobi-first-cut-normalization/schubert"))

import check_normalized_triangle as previous
from check_normalized_triangle import arb, band_polynomials, ctx, enclose_root, normalized_jets, unit_hermite
from check_lower_ranks import RANK_FLOOR, run as check_low_ranks


EPS = Q(11,10**7)
ORIGINAL_HEIGHT = Q(1,10)
CAPS = (ORIGINAL_HEIGHT,Q(2,25),Q(13,200),Q(1,20))


def power_coefficient(k, power):
    if k < power:
        return Q(0)
    return Q(comb(k,power),comb(12,power))*ORIGINAL_HEIGHT**power


def refined_tensor(polynomials, tile, band, upper_root, orientation, mask):
    tensor = previous.tile_tensor(polynomials,tile,orientation)
    last_forbidden = (0,1,2,2)[mask]
    centre_divisor = 3 if mask == 0 else 2
    offset = Q(3,5) if mask == 0 else Q(1,4)
    fifth = Q(6,25) if mask == 0 else -Q(9,25)*last_forbidden
    for j, slab in enumerate(tensor):
        X=Q(9*tile+j,36)
        for k,line in enumerate(slab):
            h4 = power_coefficient(k,4)
            old_debit = ceil((EPS+20*h4)*previous.SCALE)
            for l in range(10):
                z=band+Q(l,9)
                coefficient=Q(18,25)*(upper_root-z-X/centre_divisor)+offset
                new_debit=EPS+coefficient*h4+fifth*power_coefficient(k,5)
                line[l] += old_debit-ceil(new_debit*previous.SCALE)
    return tensor


def restrict_angle(tensor, cap):
    if cap == ORIGINAL_HEIGHT:
        return tensor
    t=cap/ORIGINAL_HEIGHT
    p,q=t.numerator,t.denominator
    out=[[[0]*10 for _ in range(13)] for _ in range(10)]
    for j, slab in enumerate(tensor):
        for l in range(10):
            line=[coefficients[l] for coefficients in slab]
            for k in range(13):
                out[j][k][l]=line[0]
                line=[((q-p)*a+p*b)//q for a,b in zip(line,line[1:])]
    return out


def certify(index,mask):
    c=enclose_root(index)
    upper=Q(int((c*10**6).upper().ceil().unique_fmpz()),10**6)
    assert c < arb(upper.numerator)/upper.denominator
    tiles=ceil(4*upper)
    bands=int((c-3*arb.pi()).upper().ceil().unique_fmpz())
    assert c-3*arb.pi() < bands
    first_row=(1,2,3,3)[mask]
    orientation=(-1)**index
    kernels=[previous.FiniteKernel(j,120,mask,c) for j in range(13)]
    left=[normalized_jets(kernel,c) for kernel in kernels]
    cap=CAPS[0]
    leaves=0
    worst=None
    for band in range(bands):
        right=[normalized_jets(kernel,c-band-1) for kernel in kernels]
        polys=band_polynomials([unit_hermite(a,b) for a,b in zip(left,right,strict=True)])
        left=right
        for tile in range(tiles):
            if Q(tile,4)+band>upper:
                break
            tensor=refined_tensor(polys,tile,band,upper,orientation,mask)
            while True:
                box=[(Q(tile,4),Q(tile+1,4)),(Q(0),cap),(Q(band),Q(band+1))]
                try:
                    count,lower=previous.prove(restrict_angle(tensor,cap),box,first_row,upper)
                    break
                except ArithmeticError as error:
                    cut=CAPS.index(cap)
                    if cut+1==len(CAPS):
                        raise
                    cap=CAPS[cut+1]
                    print("REFINED ANGLE",index,mask,tile,band,str(cap),error,flush=True)
            leaves+=count
            if lower is not None and (worst is None or lower<worst[0]):
                worst=(lower,tile,band)
        print("band",index,mask,band,leaves,worst,flush=True)
    assert worst is not None
    summary={
        "index":index,"mask":mask,"angle_cap":str(cap),"root_upper":str(upper),
        "rank_floor":ceil(upper/cap),"leaves":leaves,"strips":bands,
        "minimum":worst,"scale":previous.SCALE,
    }
    print("REFINED CERTIFICATE",json.dumps(summary),flush=True)


def check_integer_ranges(log):
    prefix="REFINED CERTIFICATE "
    replays=[json.loads(line.removeprefix(prefix)) for line in log.read_text().splitlines()
             if line.startswith(prefix)]
    indices=list(sorted({r["index"] for r in replays}))
    assert indices and len(replays)==4*len(indices)
    assert {(r["index"],r["mask"]) for r in replays} == {(i,m) for i in indices for m in range(4)}
    for i in indices:
        RANK_FLOOR[i]=max(r["rank_floor"] for r in replays if r["index"]==i)
    check_low_ranks(indices)


if __name__=="__main__":
    from compute_guard import require_worker
    require_worker()
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("index",nargs="?",type=int,choices=(7,8))
    cli.add_argument("mask",nargs="?",type=int,choices=range(4))
    cli.add_argument("--low-from-log",type=Path)
    args=cli.parse_args()
    if args.low_from_log:
        check_integer_ranges(args.low_from_log)
    else:
        if args.index is None or args.mask is None:
            cli.error("supply index and mask, or --low-from-log")
        ctx.prec=416
        previous.fourier.ORDER=previous.DENSITY_ORDER
        certify(args.index,args.mask)
