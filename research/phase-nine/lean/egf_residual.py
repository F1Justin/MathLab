"""A scalar EGF residual certificate for the original unordered threshold-nine row.

Arb only proposes a polynomial. The acceptance path verifies integer products,
a finite residual and the Laguerre witness. --write-tape and --read-tape work on
the same signed coefficient integers. No Fourier samples enter this computation.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
import gzip
import json
import sys
import time
from pathlib import Path
from flint import arb, arb_series, ctx, fmpz_poly
from egf_majorant import majorant

MARK_NUM, MARK_DEN = -60293, 125000


def input_series(n, precision):
    t = 1 << precision
    lo = hi = t
    short_bound = long_bound = long_error = multiplier_error = 0
    exponent, derivative, long = [0], [0], [0]
    for k in range(1, n + 1):
        lo = 9*lo // k
        hi = -((-9*hi) // k)
        long.append(lo if k >= 9 else 0)
        if k < 9:
            left, right = lo, hi
            short_bound += hi
        else:
            long_bound += hi
            long_error += hi - lo
            left = MARK_NUM*hi // MARK_DEN
            right = -((-MARK_NUM*lo) // MARK_DEN)
        exponent.append(left)
        derivative.append(k*left)
        multiplier_error += k*(right-left)
    lbound = (long_bound + t - 1) // t
    bbound = (short_bound*MARK_DEN - MARK_NUM*long_bound + t*MARK_DEN-1) // (t*MARK_DEN)
    return exponent, derivative, long, multiplier_error, long_error, lbound, bbound


def propose(exponent, coeff_bits, input_bits, arb_bits):
    n = len(exponent) - 1
    with ctx.workprec(arb_bits):
        old_cap = ctx.cap
        try:
            ctx.cap = n+1
            scale = arb(1) / (1 << input_bits)
            b = arb_series([arb(x)*scale for x in exponent], prec=n+1)
            f = b.exp()
            q = arb(1 << coeff_bits)
            return [int((f[i].mid()*q).floor().unique_fmpz()) for i in range(n+1)]
        finally:
            ctx.cap = old_cap


def save_tape(path, integers, coeff_bits, input_bits):
    with gzip.open(path, 'wt') as out:
        print(coeff_bits, input_bits, file=out)
        for v in integers:
            print(format(v, 'x'), file=out)


def load_tape(path, coeff_bits, input_bits):
    with gzip.open(path, 'rt') as src:
        if list(map(int, src.readline().split())) != [coeff_bits, input_bits]:
            raise ValueError('Coefficient scale mismatch')
        return [int(line, 16) for line in src]


def check(data, p, coeff_bits, input_bits):
    n = len(p)-1
    q, t = 1 << coeff_bits, 1 << input_bits
    if p[0] != q or len(data[0]) != len(p):
        raise ArithmeticError('Constant coefficient or length')
    _, derivative, long, derr, lerr, lbound, bbound = data
    poly = fmpz_poly(p)
    dprod = fmpz_poly(derivative).mul_low(poly, n+1)
    res = sum(abs(i*t*p[i]-int(dprod[i])) for i in range(1,n+1))
    pnorm = sum(map(abs,p))
    res += derr*pnorm
    # The finite geometric supersolution acts on a uniform residual bound.
    # All three represented errors use Q*T^2 units.
    amplification, slopes = majorant(n)
    err = (res*t) << amplification
    lprod = fmpz_poly(long).mul_low(poly,n+1)
    second = sum(int(lprod[n-i])*z for i,z in enumerate(long) if z)
    low_lost = lerr*pnorm*t
    if lerr > t:
        raise ArithmeticError('Long-series error exceeds one')
    centers = [p[-1]*t*t, int(lprod[n])*t, second]
    radii = [err, lbound*err+low_lost, lbound**2*err + (2*lbound+1)*low_lost]
    boxes = [(x-r,x+r) for x,r in zip(centers,radii)]
    pbox,dbox,hbox = boxes
    if not pbox[1]<0 or not hbox[1]<0:
        raise ArithmeticError('The value and second derivative are not strictly negative')
    num, den = max(map(abs,dbox))**2, pbox[1]*hbox[1]
    if 1_000_000*num >= 38162*den:
        raise ArithmeticError('Terminal bound on the original polynomial failed')
    return dict(row=n, threshold=9, mark=[MARK_NUM,MARK_DEN],
                polynomial_coefficients=len(p), coefficient_scale_bits=coeff_bits,
                exponent_scale_bits=input_bits, polynomial_total_magnitude_bits=sum(abs(x).bit_length() for x in p),
                max_coefficient_bits=max(abs(x).bit_length() for x in p),
                jet_common_denominator_exponent=coeff_bits+2*input_bits,
                exponent_norm_integer_bound=bbound, long_series_norm_bound=lbound,
                amplification_power_of_two=amplification, geometric_blocks=len(slopes), exact_residual_numerator_bits=res.bit_length(),
                jet_relative_error_bits=[abs(x).bit_length()-r.bit_length()-1 for x,r in zip(centers,radii)],
                laguerre_ratio_upper_millionths=(1_000_000*num+den-1)//den,
                p_and_h_negative=True)


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--row',type=int,default=18420)
    parser.add_argument('--coefficient-bits',type=int,default=3750)
    parser.add_argument('--input-bits',type=int,default=7700)
    parser.add_argument('--arb-bits',type=int,default=17500)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--write-tape',type=Path)
    mode.add_argument('--read-tape',type=Path)
    args=parser.parse_args()
    if not 0 < args.row <= 18420 or not 0<args.coefficient_bits<=args.input_bits:
        parser.error('Require 0 < row <= 18420 and 0 < coefficient bits <= input bits')
    begin=time.monotonic()
    data=input_series(args.row,args.input_bits)
    if args.read_tape:
        p=load_tape(args.read_tape,args.coefficient_bits,args.input_bits)
    else:
        p=propose(data[0],args.coefficient_bits,args.input_bits,args.arb_bits)
    print('proposal complete, seconds', round(time.monotonic()-begin,2),file=sys.stderr,flush=True)
    if args.write_tape:
        save_tape(args.write_tape,p,args.coefficient_bits,args.input_bits)
    result=check(data,p,args.coefficient_bits,args.input_bits)
    print(json.dumps(result,indent=2))
    print('integer verification complete, seconds',round(time.monotonic()-begin,2),file=sys.stderr)
