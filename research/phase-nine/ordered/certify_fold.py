"""Isolate one recovery and two losses of real root pairs in the fixed gamma row."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Q
from math import isqrt
from gamma_fourier import A, BASE, MARK, disk, grid, fixed_jet, mag, outward, readable
import argparse
import json
from pathlib import Path

HX = Q(1,10**13)
HY = Q(1,10**12)  # in v=10000*(t-T)
CENTERS = [(Q(85116815642,10**10),Q(-48265844242343,10**14)),
           (Q(31979784026235,10**12),Q(-4842123818946282,10**16)),
           (Q(40716084052897,10**12),Q(-4829978298767885,10**16))]


def midpoint(ab):
    return (ab[0]+ab[1])/2


def nearest(q, denominator):
    return Q(round(q*denominator),denominator)


def sqrt_interval(ab):
    grid=10**14
    ll,rr=ab
    return Q(isqrt((ll*grid**2).__floor__()),grid),Q(1+isqrt((rr*grid**2).__floor__()),grid)


def verify_box(nodes, x, t):
    assert abs(t-BASE)+Q(1,MARK)<Q(21,10000) and 0<x<42
    # A point Newton correction improves the reported center. All acceptance
    # tests below are repeated from scratch and do not trust this suggestion.
    p,d,hh,fx,dyx = map(midpoint,fixed_jet(nodes,disk(x),disk(t)))
    correction=-p/fx
    x=nearest(x+correction,10**19)
    t=nearest(t-(d+dyx*correction)/(hh*MARK),10**23)
    p0,d0,_,_,_ = fixed_jet(nodes,disk(x),disk(t))
    _,_,dyy,dx,dxy = fixed_jet(nodes,disk(x,HX),disk(t,HY/MARK))
    assert abs(t-BASE)+Q(1,MARK)+HY/MARK < Q(21,10000) and x+HX+1 < 43
    assert dx[0]>0
    if dyy[1]<0:
        min_curvature=-dyy[1]
        orientation='two simple real roots for x>x_star locally; nonreal for x<x_star locally'
    else:
        assert dyy[0]>0
        min_curvature=dyy[0]
        orientation='two simple real roots for x<x_star locally; nonreal for x>x_star locally'
    assert mag(d0) + mag(dxy)*HX < min_curvature*HY
    max_d = mag(d0) + mag(dxy)*HX + mag(dyy)*HY
    assert mag(p0) + max_d*HY < dx[0]*HX
    coeff=sqrt_interval((2*dx[0]/mag(dyy),2*dx[1]/min_curvature))
    return {'x_star':outward((x-HX,x+HX),16),
            'kappa_star':outward((A/(x+HX),A/(x-HX)),11),
            't_star':outward((t-HY/MARK,t+HY/MARK),20),
            'center_J':outward(p0,27),'center_Jv':outward(d0,27),
            'box_Jvv':outward(dyy),'box_Jx_fixed_mark':outward(dx),
            'box_Jxv_fixed_mark':outward(dxy),
            'sqrt_unfolding_coefficient_in_t_per_sqrt_abs_delta_x':
                outward((coeff[0]/MARK,coeff[1]/MARK),17),
            'unfolding':orientation}


if __name__ == '__main__':
    if not __debug__: raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    nodes=grid(wide=True)
    folds=[verify_box(nodes,x,t) for x,t in CENTERS]
    report={'row':18420,'threshold':9,'x_definition':'20000000/kappa',
            'normalization':'J=e^(-2285) * 9^18420/18420! * R; v=10000*(t-T)',
            'upper_half_circle_retained':len(nodes),'folds_in_increasing_x':folds}
    result=json.dumps(report,indent=2)+'\n'
    if args.output: args.output.write_text(result)
    print(result,end='')
