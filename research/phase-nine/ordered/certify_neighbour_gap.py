"""A disconnected real-rooted Gamma shape set for row 18421, cutoff nine."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.dont_write_bytecode = True
from gamma_fourier import A, BASE, MARK, ROW, disk, fixed_jet, grid, mag, outward


def check():
    xx=Q(10)
    hx=Q(1,100000)
    mark=Q(-9729,20000)
    # With a unit radius in the scaled mark for the two Cauchy derivatives,
    # the drop from the -160 baseline cut remains at least 130.
    assert 0<xx-hx and xx+hx<11
    shift=(abs(mark-BASE)+Q(1,MARK))*4500+Q(11*6100**2,2*(A-11*6100))
    assert shift<30
    nodes=grid(wide=True,row=ROW+1)
    p,d,h,_,_=fixed_jet(nodes,disk(xx,hx),disk(mark))
    prod=min(v*w for v in p for w in h)
    assert prod>0 and mag(d)**2 < prod/500
    # A different mark on the exceptional row keeps a Laguerre obstruction
    # across the entire interval [8.50,8.52] containing the recovered fold.
    a,b,c,_,_=fixed_jet(grid(wide=True),disk(Q(851,100),Q(1,100)),disk(Q(-48113,100000)))
    other_product=min(v*w for v in a for w in c)
    assert other_product>0 and mag(b)**2<other_product*Q(51,1000)
    other={'row':ROW,'mark':'-48113/100000','x_interval':['17/2','213/25'],
           'normalized_J':outward(a),'normalized_Jv':outward(b),'normalized_Jvv':outward(c),
           'Laguerre_ratio_upper':outward((0,mag(b)**2/other_product),12)[1]}
    return {'row':ROW+1,'threshold':9,'mark':str(mark),
            'x_interval':[str(xx-hx),str(xx+hx)],
            'kappa_interval':[str(A/(xx+hx)),str(A/(xx-hx))],
            'normalized_J':outward(p),'normalized_Jv':outward(d),
            'normalized_Jvv':outward(h),
            'Laguerre_ratio_upper':outward((0,mag(d)**2/prod),12)[1],
            'retained_upper_half_nodes':len(nodes),'entire_interval_nonreal':True,'exceptional_row_at_its_recovery':other}

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    content=json.dumps(check(),indent=2)+'\n'
    if args.output:args.output.write_text(content)
    print(content,end='')
