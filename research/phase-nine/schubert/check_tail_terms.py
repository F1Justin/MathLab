"""Certify the short reflected cuts at all ranks in the last tenth."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import json
import sys

sys.dont_write_bytecode = True
from math import prod
from flint import fmpq_poly, fmpz_poly
from check_height_range import positive, require


def run():
    x=fmpq_poly([0,1])
    y=(x*x-1)/4
    b=x*x+y
    a=[fmpq_poly([1]),x]
    for j in range(1,64):
        a.append(((2*j+3)*x*a[-1]-j*a[-2])/(j+3))
    polys=leaves=depth=0
    for l in range(1,64):
        first=max(257,10*l)
        samples=[[] for _ in range(3)]
        for n in range(first,first+l+2):
            v=[fmpq_poly([]), fmpq_poly([1])]
            for j in range(1,l+2):
                v.append(((2*(n-j)+3)*x*v[-1]-(n-j+3)*v[-2])/(n-j))
            m1=v[l]-x*v[l+1]
            m2=m1+v[l]-b*v[l+2]
            m12=m1-y*v[l+2]
            denominator=4**(l+2)*prod(n-i for i in range(1,l+2))
            for arr,mask in zip(samples,(m1,m2,m12)):
                term=a[l]*mask
                require(term[0]==0,"parity")
                p=denominator*(3-term.right_shift(1))
                require(p.denom()==1 and all(p[i]==0 for i in range(1,len(p),2)),
                        "integer square polynomial")
                coeff=p.numer().coeffs()[::2]
                arr.append(fmpz_poly([v*4**(l+1-i)
                                      for i,v in enumerate(coeff)]))
        for group in samples:
            while group:
                num,maxdepth=positive(group[0])
                polys+=1
                leaves+=num
                depth=max(depth,maxdepth)
                group=[q-p for p,q in zip(group,group[1:])]
    return {"cut_distances":[1,63],"rank_from":"max(257,10*l)",
            "positive_difference_polynomials":polys,"leaves":leaves,
            "max_subdivision_depth":depth,"upper_bound_per_group":3}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
