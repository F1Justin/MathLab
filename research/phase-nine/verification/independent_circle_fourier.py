"""Independent finite checks for the Gamma circle limit and Fourier separator.

Dependencies: python-flint (Arb) and SymPy. Does not import either original checker.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import argparse
import json
from pathlib import Path

def audit_fourier():
    import flint
    from flint import arb, ctx
    ctx.prec=160
    unit=10**12
    def lower(v):
        return int((v.lower()*unit).floor().unique_fmpz())
    def upper(v):
        return int((v.upper()*unit).ceil().unique_fmpz())
    eta=arb(139)/10000
    vec=[14,-48,85,-100,85,-48,14]
    den=sum(map(abs,vec))**2
    # Full ordered-pair expansion before combining +/- frequencies.
    w=[arb(0)]*7
    for a in range(7):
        for b in range(7):
            d=abs(a-b)
            w[d]+=arb(vec[a]*vec[b])/den
    const=w[0]
    slopes=[]
    for j in range(1,7):
        t=arb(16*j)/5
        # Real, imaginary components from the original ramp transform.
        re=2*(1-t.cos())/t**2
        im=2*(t-t.sin())/t**2
        g=(re**2+im**2).sqrt()
        if j%2:
            s=(g**2+eta).sqrt()+(g**2-eta).sqrt()
            const+=w[j]*s/2
            slopes.append(w[j]/s)
        else:
            const+=w[j]*g
            slopes.append(w[j]/(2*g))
    steps=8192
    h=arb.pi()/steps
    d2=sum(abs(s)*j*j for j,s in enumerate(slopes,1))
    # The linear interpolation error on any angle interval is <= h^2 sup|K''|/8.
    envelope=d2*h**2/8
    lo,hi=None,None
    for i in range(steps+1):
        theta=i*h
        val=sum(s*(j*theta).cos() for j,s in enumerate(slopes,1))
        l,r=lower(val-envelope),upper(val+envelope)
        lo=l if lo is None else min(lo,l)
        hi=r if hi is None else max(hi,r)
    center=const+eta*arb(hi-lo)/(2*unit)
    unc=const+eta*sum(map(abs,slopes))
    direct=const+eta*arb(max(abs(lo),abs(hi)))/unit
    assert center < -arb(4146177)/unit
    assert unc>0 and direct>0
    return {'arb_version':flint.__version__,'angular_subintervals':steps,'precision':ctx.prec,
            'scale_denominator':unit,'kernel_range_scaled':[lo,hi],
            'centered_upper_scaled':upper(center),'uncentered_supnorm_majorant_scaled':
            [lower(direct),upper(direct)],
            'separate_frequency_majorant_scaled':[lower(unc),upper(unc)]}

def audit_circle():
    import sympy as sp
    x=sp.Symbol('x')
    count=0
    pair_count=0
    for j in range(2,12):
        hist={}
        paths=[sp.Poly(1,x) for i in range(j)]
        for n in range(1,45):
            if n>=j:
                paths.append(paths[n-1]+sp.Poly(x,x)*paths[n-j])
                circle=paths[n]+(j-1)*sp.Poly(x,x)*paths[n-j]
                assert circle.diff()==n*paths[n-j]
            else: circle=paths[n]
            coeff=[sp.Rational(n,n-(j-1)*k)*sp.binomial(n-(j-1)*k,k) for k in range(1+n//j)]
            assert circle==sp.Poly(sum(c*x**k for k,c in enumerate(coeff)),x)
            roots=circle.intervals(eps=sp.Rational(1,10**12))
            assert len(roots)==n//j and all(mult==1 and hi<0 for (lo,hi),mult in roots)
            nn=[ab for ab,_ in reversed(roots)]
            hist[n]=nn
            for m in range(max(1,n-j),n):
                mm=hist[m]
                assert len(mm)<=len(nn)<=len(mm)+1
                assert all(nn[k][0]>edge[1] for k,edge in enumerate(mm))
                assert all(old[0]>nn[k+1][1] for k,old in enumerate(mm) if k+1<len(nn))
                pair_count+=1
            count+=1
    M,j=18429,9
    D=M//j
    E=1+2*D*((2*D-1).bit_length()+M*(1+2*(M-1).bit_length())+(M-1).bit_length())
    assert E==2339008645
    return {'rows':count,'ordered_shift_pairs':pair_count,'thresholds':[2,11],
            'row_range':[1,44],'isolation_precision':'1/10^12','strong_mixing_exponent':E}

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=json.dumps({'circle':audit_circle(),'fourier':audit_fourier()},indent=2)+'\n'
    if args.output: args.output.write_text(result)
    print(result,end='')
