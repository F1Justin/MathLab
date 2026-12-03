"""Certify a strong-mixing half-line from the exact circle polynomial's sign probes."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
from math import ceil,comb
import json
from pathlib import Path
import sys
sys.dont_write_bytecode=True
from flint import arb,arb_poly,ctx
from phase_probes import dyadic,point,count_real_lower


def verify(n,j,bits):
    if not (n>=j>=2):raise ValueError('Require n>=j>=2.')
    degree=n//j
    ctx.prec=bits
    coefficients=[]
    for k in range(degree+1):
        m=n-(j-1)*k
        q,r=divmod(n*comb(m,k),m)
        assert r==0
        coefficients.append(q)
    p=arb_poly(coefficients)
    g=p
    pts=[]
    for s in range(1,34):
        # Only the original signs enter acceptance.
        with ctx.workprec(max(220,ceil(bits*.71**(s-1)))):
            cc=[a.mid() for a in g.coeffs()]
            even,odd=arb_poly(cc[::2]),arb_poly(cc[1::2])
            h=even**2-(odd**2).left_shift(1)
            g=arb_poly([a.mid() if k%2==0 else -a.mid() for k,a in enumerate(h.coeffs())])
        if s not in [12,16,20,24,28,32,33]:
            continue
        with ctx.workprec(160):
            cc=g.coeffs()
            proposed=[dyadic(abs(cc[k-1]/cc[k+1]).root(2**(s+1))) for k in range(1,degree)]
        if all(v is not None for v in proposed):
            pts=sorted(set(proposed),key=point)
            if len(pts)==degree-1 and count_real_lower(p,pts)==degree:
                break
    else:
        raise ArithmeticError('No complete separated probe set.')
    exponent=(2*n*n).bit_length()
    worst=None
    for ab in pts:
        r=point(ab)
        lhs=abs(p(-r))
        rhs=8*n*n*p(r)
        assert lhs>0 and rhs>0
        if not arb(2)**exponent*lhs>rhs:
            guess=max(exponent+1,ceil(float((rhs/lhs).log()/arb(2).log())))
            while not arb(2)**guess*lhs>rhs: guess+=1
            exponent=guess
            worst=ab
    return {'row':n,'threshold':j,'degree':degree,'circle_simple_negative_roots':degree,
            'dyadic_original_circle_probes':len(pts),'proposal_Graeffe_stage':s,
            'precision_bits':bits,'all_real_for_kappa_at_most_2_to_negative_power':exponent,
            'last_worst_dyadic_probe':worst}


if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--row',default=18421,type=int)
    parser.add_argument('--threshold',default=9,type=int)
    parser.add_argument('--bits',default=6800,type=int)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    report=json.dumps(verify(args.row,args.threshold,args.bits),indent=2)+'\n'
    if args.output: args.output.write_text(report)
    print(report,end='')
