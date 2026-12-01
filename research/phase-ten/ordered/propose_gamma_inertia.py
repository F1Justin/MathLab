"""Propose real marks for a Gamma logarithmic-derivative inertia certificate."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "phase-nine"))
from compute_guard import require_worker


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row",type=int,default=15733)
    parser.add_argument("--threshold",type=int,default=9)
    parser.add_argument("--shape",type=float,default=7138)
    parser.add_argument("--radius",type=float,default=8.48)
    parser.add_argument("--start",type=int,default=-660000)
    parser.add_argument("--end",type=int,default=-606000)
    parser.add_argument("--step",type=int,default=15)
    args=parser.parse_args()
    require_worker()
    import numpy as np
    N=1 << args.row.bit_length()
    theta=np.arange(N//2+1)* (2*np.pi/N)
    z=args.radius*np.exp(1j*theta)
    short=np.zeros(len(z),dtype=complex)
    term=np.ones(len(z),dtype=complex)
    for i in range(1,args.threshold):
        term=term*z/i
        short+=term
    long=np.expm1(z)-short
    phase=-1j*args.row*theta
    weights=np.ones(len(z))*2
    weights[[0,-1]]=1
    wells=[]
    best=None
    for tag in range(args.start,args.end+1,args.step):
        t=tag*1.e-6
        w=-(short+t*long)/args.shape
        exponent=-args.shape*np.log1p(w)
        peak=exponent.real.max()
        active=exponent.real>peak-48
        f=weights[active]*np.exp(exponent[active]-peak+phase[active])
        d=long[active]/(1+w[active])
        center=d[np.argmax(exponent[active].real)].real
        parts=d-center
        v=float(f.real.sum())
        g=float((f*parts).real.sum())
        h=float((f*(parts**2+d**2/args.shape)).real.sum())
        if abs(v)<1.e-11*np.abs(f).sum():
            diagonal=1.0
        else:
            slope=center+g/v
            diagonal=(g/v)**2-h/v
        if diagonal<0:
            candidate=dict(tag=tag,mark=t,slope=slope,diagonal=diagonal)
            if best is None or diagonal<best["diagonal"]:
                best=candidate
        elif best is not None:
            wells.append(best)
            best=None
    if best is not None:
        wells.append(best)
    def matrix(proposals):
        mat=np.eye(len(proposals))
        for i,a in enumerate(proposals):
            for j,b in enumerate(proposals[:i]):
                mat[i,j]=mat[j,i]=-(a["slope"]-b["slope"])/(b["mark"]-a["mark"])/np.sqrt(a["diagonal"]*b["diagonal"])
        return mat
    chosen=[]
    if wells:
        chosen.append(min(wells,key=lambda d:d["diagonal"]))
    while len(chosen)<16:
        available=[item for item in wells if item not in chosen]
        if not available:
            break
        trials=[(float(np.linalg.eigvalsh(matrix([*chosen,entry]))[0]),i) for i,entry in enumerate(available)]
        value,i=max(trials)
        if value<=0.015:
            break
        chosen.append(available[i])
    print(json.dumps(dict(row=args.row,shape=args.shape,denominator=1000000,negative_wells=len(wells),
                          selected=[x["tag"] for x in chosen],
                          proposal_eigenvalues=np.linalg.eigvalsh(matrix(chosen)).tolist(),
                          wells=wells)))


if __name__=="__main__":
    main()
