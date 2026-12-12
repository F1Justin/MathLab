"""Optional search only. For a solver-free exact check use verify_cone.py."""
from verify_cone import (F,ceil,sys,json,Path,max_reciprocal,coefficients,
                         prefix,children,system,gap,replay)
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
    return proof


def scale(j,K,hi):
    r=F(max(700,ceil(1000*float(hi*3)**(1/j))),1000)
    for i in range(200):
        *_,a=coefficients(j,K,r)
        if a*hi<r**j:return r
        r=F(ceil(r*1010),1000)
    raise ValueError((j,hi))


def plan(j,fac=5):
    K=j*fac
    prefix(j,K)
    start=monotonic()
    attempts=0
    def tree(lo,hi,pattern,goal,R,budget):
        nonlocal attempts
        inputs=(j,K,R,lo,hi,pattern,goal)
        box,rows=system(*inputs,exact=False)
        attempts+=1
        for method in range(2):
            proof=candidate(box,rows,method)
            if proof is None:continue
            if proof and gap(*system(*inputs),proof)>0:return proof
            if proof:break
        if len(pattern)<(fac-2)*j:
            kids=[]
            for p in children(pattern,j):
                child=tree(lo,hi,p,goal,R,budget)
                if child is None:return None
                kids.append(child)
            return {'sign':kids}
        return None
    def interval(lo,hi,goal,depth=0):
        R=scale(j,K,hi)
        data=tree(lo,hi,[],goal,R,depth)
        if data is not None:
            return {'scale':str(R),'node':data}
        if depth==10:raise ValueError(('failed to find proof',j,goal,lo,hi))
        mid=(lo+hi)/2
        return dict(mark=str(mid),a=interval(lo,mid,goal,depth+1),b=interval(mid,hi,goal,depth+1))
    top=max_reciprocal(j)
    sol={'j':j,'K':K}
    for goal in (1,2):
        sol[str(goal)]=interval(F(0),top,goal)
    p=Path(f"cone-{j}.json")
    p.write_text(json.dumps(sol,separators=(',',':'))+'\n')
    print('search',j,attempts,'seconds',round(monotonic()-start,2),'bytes',p.stat().st_size,flush=True)
    replay(p)


if __name__=='__main__':
    print('highspy',hp.Highs().version(),'numpy',np.__version__,flush=True)
    if not sys.argv[1:]:
        raise SystemExit("Pass the requested cutoffs as integers.")
    for v in sys.argv[1:]:
        plan(int(v))
