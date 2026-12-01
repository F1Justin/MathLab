"""A width-j differential recurrence for the whole labelled Gamma row.

The optional local coefficient cache is for exploration. Final checks regenerate
the row using Arb interval arithmetic, without trusting serialized coefficients.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

from collections import deque
from math import comb
import argparse
import gzip
import json
from pathlib import Path
from flint import arb, arb_poly, ctx

def gamma_row(n, j, shape):
    if not (n >= 0 and j >= 2 and isinstance(shape, int) and shape > 0):
        raise ValueError("Require n>=0, j>=2 and a positive integer shape.")
    history = deque([arb_poly([1])],maxlen=j)
    inverse_shape=arb(1)/shape
    for m in range(n):
        current=history[-1]
        numerator=(shape+m)*current + (shape+1)*current.derivative().left_shift(1)
        for h in range(1,min(m,j-2)+1):
            numerator += (shape*comb(m,h)+comb(m,h+1))*history[-h-1]
        if m >= j-1:
            old=history[0]
            d=old.derivative().left_shift(1)
            newly_marked=(shape*old+d).left_shift(1)-d
            numerator += comb(m,j-1)*newly_marked
        history.append(numerator*inverse_shape)
    return history[-1]

def save_cache(path, poly, n, j, shape):
    def encode(v):
        return [[int(z) for z in b.man_exp()] for b in (v.mid(),v.rad())]
    with gzip.open(path,'wt') as f:
        json.dump(dict(n=n,j=j,shape=shape,precision=ctx.prec,
                       coeffs=[encode(v) for v in poly.coeffs()]),f,separators=(',',':'))

def load_cache(path):
    with gzip.open(path,'rt') as f:
        data=json.load(f)
    return arb_poly([arb(tuple(m),tuple(e)) for m,e in data['coeffs']])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--row',type=int,default=18420)
    parser.add_argument('--threshold',type=int,default=9)
    parser.add_argument('--shape',type=int,default=2_000_000)
    parser.add_argument('--bits',type=int,default=7400)
    parser.add_argument('--cache',type=Path)
    args=parser.parse_args()
    ctx.prec=args.bits
    p=gamma_row(args.row,args.threshold,args.shape)
    if p.degree()!=args.row//args.threshold or not all(a>0 for a in p.coeffs()):
        raise ArithmeticError("Degree or coefficient positivity was not certified.")
    if args.cache:
        save_cache(args.cache,p,args.row,args.threshold,args.shape)
    print(json.dumps(dict(n=args.row,j=args.threshold,shape=args.shape,precision=ctx.prec,
                          degree=p.degree(),min_relative_bits=min(a.rel_accuracy_bits() for a in p.coeffs()))))
