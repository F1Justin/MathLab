"""Exact small-degree function and derivative envelopes on 0 <= r <= 1/2."""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import json
import sys

sys.dont_write_bytecode = True
from flint import fmpq_poly, fmpz_poly
from check_height_range import positive, require


def run():
    x=fmpq_poly([0,1])
    y=(x*x-1)/4
    b=x*x+y
    a=[fmpq_poly([1]),x]
    total=leaves=depth=0
    for j in range(2,64):
        a.append(((2*j+1)*x*a[-1]-(j-1)*a[-2])/(j+2))
        first=a[j]-x*a[j-1]
        for expr in (first,first+a[j]-b*a[j-2],first-y*a[j-2]):
            for p in (49-j**3*expr**2,81-j*expr.derivative()**2):
                raw=p.numer().coeffs()
                require(all(v==0 for v in raw[1::2]),"even envelope")
                raw=raw[::2]
                poly=fmpz_poly([v*4**(len(raw)-1-i) for i,v in enumerate(raw)])
                parts,dmax=positive(poly)
                total+=1
                leaves+=parts
                depth=max(depth,dmax)
    return {"j":[2,63],"strict_polynomial_envelopes":total,"leaves":leaves,
            "max_subdivision_depth":depth}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
