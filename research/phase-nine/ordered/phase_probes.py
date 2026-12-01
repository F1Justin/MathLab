"""Census of the original Gamma row by dyadic real probes and disjoint complex disks."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
import gzip
import json
from math import ceil
from pathlib import Path
import sys
import time
sys.dont_write_bytecode = True
from flint import acb, acb_poly, arb, arb_poly, ctx
from gamma_rows import gamma_row, load_cache

CENTER_DEN=10**13
RADIUS_UNITS=10


def dyadic(x,keep=56):
    if not x.is_finite() or x<=0:
        return None
    mant,exp=map(int,x.mid().man_exp())
    drop=max(0,mant.bit_length()-keep)
    return mant>>drop,exp+drop


def point(pair):
    return arb(tuple(pair))


def sign(p,x):
    value=p(-x)
    return 1 if value>0 else -1 if value<0 else 0


def count_real_lower(p,probes):
    """Finite alternations, plus the sign at minus infinity."""
    previous=arb(0)
    if not (p[0]>0 and p[p.degree()]>0): return -1
    for k,pt in enumerate(probes,1):
        x=point(pt)
        if not (x>previous and sign(p,x)==(-1)**k):
            return -1
        previous=x
    return len(probes)+int((p.degree()-len(probes))%2)


def select_signs(poly,candidates):
    accepted=[]
    prior=1
    for ab in sorted(set(candidates),key=point):
        cur=sign(poly,point(ab))
        if cur and cur!=prior:
            accepted.append(ab)
            prior=cur
    return accepted


def certify_disks(p,disks):
    if not disks: return True
    q=acb_poly(p.coeffs())
    radius=arb(RADIUS_UNITS)/CENTER_DEN
    for j,(re,im) in enumerate(disks):
        if im<=RADIUS_UNITS: return False
        if any((re-r)**2+(im-i)**2<=4*RADIUS_UNITS**2 for r,i in disks[:j]):
            return False
        center=acb(arb(re)/CENTER_DEN,arb(im)/CENTER_DEN)
        shift=q(acb_poly([center,radius])).coeffs()
        if not (abs(shift[1])>abs(shift[0])+sum(abs(v) for v in shift[2:])):
            return False
    return True


def extra_proposals(p,bad,candidates,disks):
    """Real extrema repair near a close real pair. Quadratic/Newton guesses supply disks."""
    derivative=p.derivative()
    second=derivative.derivative()
    q=acb_poly(p.coeffs())
    dq=q.derivative()
    for ab in bad:
        t=-point(ab)
        a,b,c=p(t),derivative(t),second(t)
        if 0 in c:
            continue
        discriminant=b*b-2*a*c
        if discriminant<0:
            z=acb(t)+(-acb(b)+acb(discriminant).sqrt())/c
            if z.imag<0: z=z.conjugate()
            for _ in range(9):
                u=z-q(z)/dq(z)
                if not u.is_finite(): break
                z=acb(u.real.mid(),u.imag.mid())
            if z.is_finite() and z.imag>0:
                candidate=(round(float(z.real)*CENTER_DEN),round(float(z.imag)*CENTER_DEN))
                if candidate not in disks and certify_disks(p,[candidate]):
                    disks.append(candidate)
        for _ in range(8):
            h=second(t)
            if 0 in h: break
            t=(t-derivative(t)/h).mid()
        ab2=dyadic(-t)
        if ab2:
            candidates.add(ab2)


def propose(poly,steps=18):
    """All Graeffe and Newton numbers are suggestions; the original polynomial decides."""
    degree=poly.degree()
    precision=ctx.prec
    g=poly
    candidates=set()
    disks=[]
    for s in range(1,steps+1):
        with ctx.workprec(max(220,ceil(precision*0.71**(s-1)))):
            cc=[el.mid() for el in g.coeffs()]
            even,odd=arb_poly(cc[::2]),arb_poly(cc[1::2])
            h=even**2-(odd**2).left_shift(1)
            g=arb_poly([el.mid() if k%2==0 else -el.mid() for k,el in enumerate(h.coeffs())])
        if s not in (10,12,14,16,steps):
            continue
        with ctx.workprec(160):
            cc=g.coeffs()
            fresh=[dyadic(abs(cc[k-1]/cc[k+1]).root(2**(s+1))) for k in range(1,degree)]
        ordered=sorted({z for z in fresh if z},key=point)
        candidates.update(ordered)
        if len(ordered)==degree-1 and count_real_lower(poly,ordered)==degree:
            return ordered,[],s
        bad=[z for k,z in enumerate(fresh,1) if z and sign(poly,point(z))!=(-1)**k]
        extra_proposals(poly,bad,candidates,disks)
        good=select_signs(poly,candidates)
        real=count_real_lower(poly,good)
        print(f'Graeffe {s}, {real} separated real roots and {len(disks)} upper-half-plane disks',file=sys.stderr,flush=True)
        if real>=0 and real+2*len(disks)==degree and certify_disks(poly,disks):
            return good,sorted(disks),s
    raise ArithmeticError('The proposed real and complex regions do not exhaust the row.')


def write_probes(path,n,j,shape,pairs,disks):
    record={'n':n,'j':j,'shape':shape,'dyadics':pairs,
            'complex_center_denominator':CENTER_DEN,'complex_radius_units':RADIUS_UNITS,
            'upper_half_plane_disks':disks}
    raw=(json.dumps(record,separators=(',',':'))+'\n').encode()
    path.write_bytes(gzip.compress(raw,mtime=0))


def main():
    if not __debug__: raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--row',type=int,default=18420)
    parser.add_argument('--threshold',type=int,default=9)
    parser.add_argument('--shape',type=int,default=2000000)
    parser.add_argument('--bits',type=int,default=7400)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--propose',type=Path,help='write checked dyadic candidates and complex disks')
    mode.add_argument('--verify',type=Path,help='regenerate original polynomial and check regions')
    parser.add_argument('--cache',type=Path,help='optional input only for proposing')
    parser.add_argument('--output',type=Path,help='write the uncached replay result')
    args=parser.parse_args()
    if args.verify and args.cache: parser.error('Exact replay regenerates the row.')
    if args.output and not args.verify: parser.error('Use --output with --verify.')
    start=time.monotonic()
    ctx.prec=args.bits
    p=(load_cache(args.cache) if args.cache else gamma_row(args.row,args.threshold,args.shape))
    assert p.degree()==args.row//args.threshold
    if args.propose:
        pts,disks,step=propose(p)
        write_probes(args.propose,args.row,args.threshold,args.shape,pts,disks)
        result={'mode':'proposal','last_Graeffe_step':step,
                'interior_dyadics':len(pts),'upper_half_plane_disks':disks,
                'cache_used_for_proposal':bool(args.cache)}
    else:
        data=json.loads(gzip.decompress(args.verify.read_bytes()))
        assert (data['n'],data['j'],data['shape'])==(args.row,args.threshold,args.shape)
        assert data['complex_center_denominator']==CENTER_DEN and data['complex_radius_units']==RADIUS_UNITS
        pts,disks=data['dyadics'],data['upper_half_plane_disks']
        for arr in [pts,disks]:
            assert all(type(z) is list and len(z)==2 and all(type(a) is int for a in z) for z in arr)
        real=count_real_lower(p,pts)
        assert real>=0 and real+2*len(disks)==p.degree() and certify_disks(p,disks)
        result={'mode':'original-row root census','n':args.row,'j':args.threshold,
                'shape':args.shape,'degree':p.degree(),'precision_bits':ctx.prec,
                'interior_dyadics':len(pts),'simple_negative_roots':real,
                'simple_nonreal_pairs':len(disks),'upper_half_plane_centers':disks,
                'complex_center_denominator':CENTER_DEN,'complex_radius_units':RADIUS_UNITS,
                'min_relative_coefficient_bits':min(v.rel_accuracy_bits() for v in p.coeffs()),
                'regenerated_coefficients':True}
    print('actual elapsed seconds:',round(time.monotonic()-start,3),file=sys.stderr)
    content=json.dumps(result,indent=2)+'\n'
    if args.output: args.output.write_text(content)
    print(content,end='')

if __name__=='__main__':
    main()
