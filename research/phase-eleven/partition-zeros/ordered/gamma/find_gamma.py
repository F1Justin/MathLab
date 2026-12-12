from verify_gamma import *
import numpy as np
import highspy as hp
from time import monotonic


def candidate(box,rows,method=0):
    # Add one slack for all rows. Only the proposed row multipliers
    # are retained; even their signs are checked by the exact verifier.
    h=hp.Highs()
    h.setOptionValue('output_flag',False)
    h.setOptionValue('threads',1)
    h.setOptionValue('presolve','off')
    h.setOptionValue('solver','simplex')
    h.setOptionValue('simplex_strategy',1 if not method else 4)
    h.setOptionValue('small_matrix_value',1e-12)
    h.setOptionValue('primal_feasibility_tolerance',1e-10)
    h.setOptionValue('dual_feasibility_tolerance',1e-10)
    n=len(box)
    B=np.asarray(box+[(-1,2)],dtype=float)
    h.addVars(n+1,B[:,0],B[:,1])
    h.changeColCost(n,1.)
    rhs=[];offset=[0];cols=[];values=[]
    for a,b in rows:
        rhs.append(b)
        cols.extend(a.keys())
        values.extend(a.values())
        cols.append(n);values.append(1.)
        offset.append(len(cols))
    h.addRows(len(rows),np.asarray(rhs),np.full(len(rows),hp.kHighsInf),
              len(cols),np.asarray(offset,dtype=np.int32),np.asarray(cols,dtype=np.int32),np.asarray(values))
    h.run()
    if h.getModelStatus()!=hp.HighsModelStatus.kOptimal:return None
    dual=h.getSolution().row_dual
    proof=[]
    for i,t in enumerate(dual):
        z=round(t*10**20)
        if z>0:proof.extend((i,z))
    if not proof or h.getObjectiveValue() < 1e-12:return []
    if numeric_gap(box,rows,proof)<1e7:return []
    return proof


def numeric_gap(box,rows,proof):
    w=[0.]*len(box)
    rhs=0.
    for k,t in zip(proof[::2],proof[1::2]):
        v,b=rows[k]
        rhs+=b*t
        for i,c in v.items():w[i]+=t*c
    return rhs-sum(x*(b if x>=0 else a) for x,(a,b) in zip(w,box))



def scale(j,K,M,u,v,hi):
    r=F(max(700,ceil(1000*float(hi*3)**(1/j))),1000)
    for i in range(120):
        if r>=j+1:return None
        data=coefficients(j,K,M,r,u,v)
        if not data:return None
        if hi*data[-2]<r**j:return r
        r=F(ceil(r*1020),1000)


def try_case(j,u,v,fac=5,mul=8,depth0=6,goals=(1,),strict=False):
    K=j*fac
    M=j*mul
    start=monotonic()
    attempts=0
    def tree(lo,hi,pattern,goal,R):
        nonlocal attempts
        inputs=(j,K,M,R,u,v,lo,hi,pattern,goal)
        box,rows=system(*inputs,exact=False)
        attempts+=1
        for method in range(2):
            proof=candidate(box,rows,method)
            if proof is None:continue
            if proof and (not strict or gap(*system(*inputs),proof)>0):return proof
            if proof:break
        if len(pattern)<(fac-2)*j:
            kids=[]
            for p in children(pattern,j):
                child=tree(lo,hi,p,goal,R)
                if child is None:return None
                kids.append(child)
            return {'sign':kids}
        return None
    def interval(lo,hi,goal,depth=0):
        R=scale(j,K,M,u,v,hi)
        if R is None:raise ValueError(('scale',j,u,v,hi))
        data=tree(lo,hi,[],goal,R)
        if data is not None:return {'scale':str(R),'node':data}
        if depth==depth0:raise ValueError(('failed',j,goal,float(lo),float(hi),float(R)))
        mid=(lo+hi)/2
        return dict(mark=str(mid),a=interval(lo,mid,goal,depth+1),b=interval(mid,hi,goal,depth+1))
    top=max_reciprocal(j,u,v)
    sol={'j':j,'K':K,'M':M,'u':str(u),'v':str(v)}
    try:
        for goal in goals:
            sol[str(goal)]=interval(F(0),top,goal)
    except ValueError as e:
        print("bad",j,u,v,attempts,e,flush=True)
        return None
    print('search',j,u,v,attempts,'seconds',round(monotonic()-start,2),'bytes',len(json.dumps(sol)),flush=True)
    return sol



def plan(j):
    pieces=[]
    def piece(u,v,depth=0):
        fac=5 if j<=6 or j>=10 else 4
        sol=try_case(j,u,v,fac=fac)
        if not sol and depth>=2 and j<10:
            sol=try_case(j,u,v,fac=fac+1)
        if not sol:
            if depth>=4:raise ValueError((j,u,v))
            mid=(u+v)/2
            piece(u,mid,depth+1)
            piece(mid,v,depth+1)
        else:
            pieces.append(sol)
    cuts=[F(0),F(1,8),F(1,4),F(3,8),F(1,2),F(5,8),F(3,4),
          F(13,16),F(7,8),F(15,16),F(1)]
    if j>5:cuts=[F(k,8) for k in range(9)]
    if j>=10:cuts=[F(k,32) for k in range(33)]
    for u,v in zip(cuts,cuts[1:]):piece(u,v)
    path=Path(f'gamma-{j}.json')
    path.write_text(json.dumps(pieces,separators=(',',':'))+'\n')
    print('size',j,path.stat().st_size,flush=True)
    if j<=9:replay(path,j)


if __name__=='__main__':
    if not sys.argv[1:]:
        raise SystemExit('Pass the cutoffs, e.g. 4 5')
    print('highspy',hp.Highs().version(),'numpy',np.__version__,flush=True)
    for t in sys.argv[1:]:plan(int(t))
