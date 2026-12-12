"""Directed integer rounding for gamma-bridge.md, 11 <= j <= 199.

Python standard library only. No arguments replays the entire certificate.
Floats are used only to print timings and diagnostics.
"""
import sys
import time
from collections import Counter

if not __debug__:
    raise RuntimeError("Assertions required")
S = 10**22                 # all real variables encoded as multiples of 1/S
def ceil(a,b=S):
    return -(-a//b)
def mul(a,b):
    return a*b//S
def up(a,b):
    return ceil(a*b)
def div(a,b):
    return a*S//b
def qup(a,b):
    return ceil(a*S,b)
def powup(a,n):
    b=S
    for _ in range(n): b=up(a,b)
    return b
def fail(code,*args):
    return (code,*[round(x/S,9) for x in args])
def tails(a):
    t=[0]*len(a)
    for i in range(len(a)-2,-1,-1): t[i]=t[i+1]+a[i+1]
    return t

def base(j,x,upper):
    a=[0,S]
    for h in range(2,j):
        v=a[-1]*x
        a.append(ceil(v,h*S) if upper else v//(h*S))
    return a

def check(j,x,y,eta,trace=False):
    # x <= lambda*rho <= y.  lambda=a.
    assert 11<=j<=199 and 0<=x<y<=694*S//1000
    assert 0<eta<S
    xl,xu=base(j,x,False),base(j,x,True)
    yl,yu=base(j,y,False),base(j,y,True)
    if mul(x,sum(xl))>S: return None   # empty parameter cell
    a=min(S,mul(x,sum(xl)))
    A=min(S,up(y,sum(yu)))
    d=S//4 if 2*a<=S<=2*A else max(up(a,S-a),up(A,S-A))
    rho=div(S,sum(yu))
    R=qup(S,sum(xl))
    if not rho>eta: return fail("rho",rho,eta)
    # P_i = sum_{h>i} p_h increases with x.
    PL=[div(z,sum(xu)) for z in tails(xl)]
    PH=[qup(z,sum(yl)) for z in tails(yu)]
    PL[0]=PH[0]=S
    mu,muh=sum(PL),sum(PH)
    moment=sum(h*v for h,v in enumerate(PH))
    # g_{j,h}-1; p_h<=R y^{h-1}/h!
    e=[0,0]
    def step(n,h):
        t=(n-h-1)*S+a
        return S+ceil(d*h*S*S,t*((n-h)*S+a*h))
    gg=rescaled=S
    geom=extra=0
    for h in range(2,j):
        gg=up(gg,step(j,h-1))
        e.append(up(up(R,yu[h]),gg-S))
        # Form the scaled factorial series directly, before rounding.
        # R*y^(h-1)/h! * sum_{l=1}^{h-1} eta^-l.
        rescaled=ceil(rescaled*y,h*eta)
        geom=S+up(eta,geom)
        extra+=up(up(up(R,rescaled),geom),gg-S)
    E=sum(e)
    if j*E>=S: return fail("E",j*E)
    U=powup(S+E,j)
    D=S-mul(rho,mu-S)
    U1=D+U-S
    I=up(a,D)+up(S-a,muh)
    I0=max(S,I)
    # B_k=g_{k+j,j}: B_0 exact, B_j by product, B_v/B_{v+1} exact.
    B=[0]*(j+1)
    B[0]=j*S
    for h in range(1,j): B[0]=qup(h*B[0],h*S+a)
    B[j]=S
    for h in range(1,j): B[j]=up(B[j],step(2*j,h))
    for v in range(j-1,0,-1):
        err=ceil(d*j*(j-1)*S*S,((v+1)*S+a*j)*(v*S+a)*(v+j))
        B[v]=min(B[0],up(B[v+1],S+err))
    # Lower bound beta <= b_* from test point j/(j-1).
    # (X(z)-1)/(z-1)=sum P_h z^h.
    zlo,zhi=j*S//(j-1),ceil(j*S,j-1)
    zs=S
    pz=S
    for h in range(1,j):
        zs=mul(zs,zlo)
        pz+=mul(zs,PL[h])
    ratio=ceil(y*zhi,(j+2)*S)
    Q=S+ceil(y*zhi,(j+1)*(S-ratio))
    beta=div(pz,(j-1)*up(Q,powup(zhi,j)))
    # 1+sum h p_h 2^h <= 1+2 exp(1.388) < 10 (also checked directly).
    assert (S+sum(h*yu[h]*(1<<h) for h in range(1,j)))*(j-2)<(j-4)*beta*(1<<j)
    tau=ceil(y*(2*j+1),(j+1)*(2*j-3))
    # Lower bound L_{v+1}^+ - theta L_v^+ >= sum q_l V_{v+1-l}
    t=qup(S,j*eta)
    assert t<S
    rpow=S
    drop=0
    for l in range(j-2):
        u=j-2-l
        h=j+l
        loss=ceil(d*h*(h-1)*S*S,(u*S+a*h)*(u+1)*((u+h)*S+a))
        drop+=up(rpow,loss)
        rpow=up(rpow,t)
    drop+=qup(rpow,S-t)
    theta=mul(eta,S-drop)
    if theta<=tau: return fail("theta",theta,tau)
    # Transition cost, in units of b L_{u+1}.
    late,early=qup(y,theta),qup(j*rho,j*rho-S)
    factor=max(late,early)
    pen=[0]
    ca=qup(S,theta-tau)
    term=factor
    powtau=S
    for k in range(1,j):
        powtau=up(powtau,tau)
        if k==1: ratio=S+ceil(S,4*(j-1)*j)
        else: ratio=S+ceil(S*k*(k-1),(j-1)*(j+k-1))
        term=ceil(term,2) if k==1 else ceil(term*y,(k+1)*S)
        pen.append(up(term,ratio)+(up(ca,powtau) if k>=3 else 0))
    f1=S-pen[1]
    ratio2=S+ceil(2*S,(j-1)*(j+1))
    f2=min(theta-up(ceil(late*y,6*S),ratio2),
           (rho-ceil(S,j))//2-up(ceil(early*y,6*S),ratio2))
    if min(f1,f2)<=0: return fail("f12",f1,f2)
    mass=f1+f2
    cost=0
    for k in range(3,j):
        ylbound=mul(rho,mass)-up(U,cost)
        if mul(rho-eta,ylbound)<=pen[k]: return fail("f"+str(k),mul(rho-eta,ylbound),pen[k],f1,f2)
        cost+=pen[k]
    nu=qup(cost,mass)
    alpha=S-nu
    low=rho-up(U,nu)
    if low<=0 or alpha<=0: return fail("init",low,alpha)
    # First two blocks.  Before the first failure, short history uses eta.
    G0=qup(S+extra,S-j*E)
    G1=qup(S,mul(S-tau,S-j*E))
    K=max(qup(G0,rho-eta),G1)-S
    iz=ceil(S,j)
    rz=ceil(y,j)
    # Keep the first extra delayed weight on the summation interval.
    q1=min(x//(j+1),mu-S)
    boundary=up(S+q1,moment)-mul(q1,mu)
    assert boundary>=0
    def enough(area,maximum,L):
        return mul(S+q1,area)-up(boundary,maximum)>up(muh,up(K,L))
    diff=0
    T=S
    for l in range(1,j-1):
        T=up(T,iz)
        diff+=max(0,T-PL[l])
    diff+=qup(up(T,iz),S-iz)
    # L_k^+ on initial run k=0,...,j-1.
    IA=[B[0]]
    old=S
    for k in range(1,j):
        old=I+up(iz,old)
        IA.append(up(B[k],old))
    for initial in (True,False):
        for v in (0,1):
            # lower retentions through the first j-3 steps from g+v
            gamma=[S]
            first=0
            for h in range(1,j-2):
                if initial:
                    first+=IA[v+h-1]
                    last=(j-v-h)*rho
                else:
                    first=qup(up(B[j],h*U1+U-U1),S-rz)
                    last=(j-v-h)*low
                if not initial and G1*first>S*(first+last):
                    gamma.append(0)
                else:
                    gamma.append(max(0,S-ceil(G0*first,first+last)))
            if v==0:
                gamma1=gamma[1]
                for k in range(j):
                    m=j-1-k
                    # direct comparison wholly inside the first block
                    bound=IA[k] if initial else qup(up(B[j],U),S-rz)
                    direct=min(m,j-3)*(rho if initial else low)
                    if direct>up(K,bound): continue
                    if k<2: return fail("direct"+str(int(initial)),k*S,direct,up(K,bound))
                    # Use H_k as unit for later runs, one on the first.
                    maxC=I0 if initial else qup(U,alpha)
                    L=IA[k] if initial else up(B[j],S+up(maxC,diff))
                    retain=S if initial else S-qup(sum(pen[max(3,k+1):]),mul(mass,alpha))
                    area=mul(retain,m*S+sum(gamma[1:j-2-m])) if m<j-3 else mul(retain,(j-3)*S)
                    if not enough(area,maxC,L):
                        return fail("area"+str(int(initial)),k*S,mul(S+q1,area)-up(boundary,maxC),up(muh,up(K,L)),K,low)
            else:
                if gamma1<=0: return fail("gamma1")
                maxC=qup(I0 if initial else qup(U,alpha),gamma1)
                L=up(B[j],S+up(diff,maxC))
                if not enough(sum(gamma[1:]),maxC,L):
                    return fail("area2"+str(int(initial)),mul(S+q1,sum(gamma[1:]))-up(boundary,maxC),up(muh,up(K,L)),K,low)
    # Renewal bound c_n in [D_n,D_n+n U E].  PD=(1-z)^-1.
    r,N=j-3,2*j-2
    CL=[S]
    CH=[S]
    dl=[S]
    dh=[S]
    for n in range(1,r):
        lo=max(rho,S-ceil(sum(PH[h]*dh[n-h] for h in range(1,n+1))))
        hi=min(D,S-sum(PL[h]*dl[n-h] for h in range(1,n+1))//S)
        assert lo<=hi
        dl.append(lo); dh.append(hi)
        CL.append(lo); CH.append(min(U,hi+n*up(U,E)))
    q=[S]
    for l in range(1,N+1): q.append(q[-1]*x//((j+l)*S))
    Z=[S]
    J=[S]
    uppercost=S
    for n in range(1,r):
        Z.append(CH[n]+up(eta,Z[n-1]))
        J.append(CL[n]+mul(theta,J[n-1]))
        uppercost=CH[n]+up(tau,uppercost)
    # Account for the discrepancy Z_{r-1}-J_{r-1} using the same c_n.
    gap=0
    for k in range(1,r+1):
        gap=up(eta-theta,Z[k-1])+up(theta,gap)
    if gap>=mul(eta,rho): return fail("gap",gap)
    Z.append(gap)
    J.append(0)
    uppercost=up(tau,uppercost)
    # P_h increments bound the normalized short average even over a wide cell.
    def short(n):
        t=Z[n-1]*S
        for h in range(1,j-1):
            old=Z[n-h-1] if n-h-1>=0 else 0
            w=old-Z[n-h]
            t+=w*(PH[h] if w>0 else PL[h])
            t+=e[h+1]*old
        return ceil(t)
    def delay(k):
        if k<0: return 0
        if k==N: return mul(beta,J[N])  # q_0 alone scales on the infinite tail
        return beta*sum(q[h]*J[k-h] for h in range(min(k,N)+1))//(S*S)
    etan=powup(eta,r)
    floor=ceil(S,20*j)
    for n in range(r+1,N+j+1):
        etan=up(etan,eta)
        want=etan+short(n)-delay(n-j)
        if n<N:
            z=max(up(eta,Z[n-1]),want,floor,S//5 if n==r+1 else 0)
            c=z-up(eta,Z[n-1])
            cost=z-mul(eta,Z[n-1])
            Z.append(z); J.append(c+mul(theta,J[n-1]))
            uppercost=cost+up(tau,uppercost)
        else:
            c=-up(tau,uppercost) if n==N else 0
            z=mul(eta,Z[n-1])+c
            # From N onward store upper and lower separately.
            if n==N: zlo2=z
            else: zlo2=mul(eta,zlo2)
            # For s=0 one can omit c_N altogether, and take eta in
            # place of theta past r. Store the larger of the two bounds.
            Z.append(up(eta,Z[n-1]))
            J.append(c+mul(theta if n==N else eta,J[n-1]))
            if min(J[-1],zlo2)<0: return fail("terminal_J",J[-1],zlo2)
            if want>zlo2: return fail("terminal"+str(n-N),want,zlo2,Z[N-1],Z[N-2],beta,theta,gap)
    if trace:
        print("profile",j,x/S,y/S,eta/S,"beta",beta/S,"theta",theta/S,
              "gamma",gamma1/S,"K",K/S,"nu",nu/S,"end",Z[N-1]/S,Z[N]/S,flush=True)
    return None

def run(j,depth=11,trace=False):
    nodes=Counter()
    totals=Counter()
    def visit(x,y,l):
        attempts=[]
        for v in (380,390,370,400,360,410,350):
            err=check(j,x,y,v*S//1000,trace)
            if not err:
                nodes[l]+=1;totals[v]+=1
                return None
            attempts.append((v,err))
            if l<2: break
        if l>=depth:
            return ("fail",j,x/S,y/S,attempts)
        z=(x+y)//2
        assert x<z<y
        return visit(x,z,l+1) or visit(z,y,l+1)
    start=time.monotonic()
    bad=visit(0,694*S//1000,0)
    if bad: print(bad,flush=True)
    else: print("j",j,"cells",sum(nodes.values()),"depth",max(nodes),"eta",dict(totals),
               "seconds",round(time.monotonic()-start,3),flush=True)
    return bad is None

if __name__=="__main__":
    js=list(map(int,sys.argv[1:])) or list(range(11,200))
    failures=[]
    for j in js:
        if not run(j): failures.append(j)
    print("unproved",failures,flush=True)
    if failures: raise SystemExit(1)
