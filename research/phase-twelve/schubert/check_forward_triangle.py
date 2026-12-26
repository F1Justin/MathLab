"""Rational rank-independent bounds at all positive nodes after the 13th."""
from math import isqrt
from functools import lru_cache
W=10**9
P=10**32
STEP=W//50
CUT=W//25
MAX=32*W
START=8*W//10
MIN_T=438*W//10
def ceil(a,b):
    return -(-a//b)
def amp(s,T,two=True):
    num=T
    den=max(T-s,T//2) if two else T-s
    return isqrt((W*W*num**3)//den**3)+1

# Sine and cosine by alternating series on [0,1.05] at scale P.
def trig(t):
    x=t*t
    a,b=P,P*t//W
    c,d=a,b
    for i in range(1,22):
        a=-a*x//(W*W*(2*i-1)*2*i)
        b=-b*x//(W*W*(2*i+1)*2*i)
        c+=a
        d+=b
    return c,d

def discrete(h0,h1):
    h=(h0+h1)//2
    w=h1-h
    r,u=trig(h)
    T=max(MIN_T,545*h0)
    count=MAX//h0+3
    A=[(W,W)]
    Q=[(0,0)]
    R,D=P,0
    C,S=P,0
    for j in range(1,count+1):
        C,S=(r*C-u*S)//P,(u*C+r*S)//P
        B=(j-1)*D//(j+2)
        R,D=(r*R-u*B)//P,(u*R+r*B)//P
        # At the middle angle |A_j|<=1, |dA_j/dh|=j |D|, |d^2A_j/dh^2|<=j^2.
        delta=j*w
        err=2+ceil(delta*abs(D),P)+ceil(delta**2,2*W)
        v=R*W//P
        A.append((max(-W,v-err),min(W,v+err)))
        s=S*W//P
        Q.append(reverse(s-delta-2,s+delta+2,j*h1,T))
    return A,Q

def reverse(l,u,t,T):
    c=amp(t,T)
    e=ceil(101*t*W**2,100*T*max(T-t,t))
    l-=e
    u+=e
    return min(l,l*c//W),max(u,ceil(u*c,W))

# g(v)=2J_1(v)/v and g'(v) at v=m/100.
@lru_cache(None)
def bessel(m):
    if not m:
        return W,0
    f=10**58
    v=f
    w=0
    for i in range(1,101):
        f=-f*m*m//(40000*i*(i+1))
        v+=f
        w+=2*i*f
    return v//10**49,100*w//(m*10**49)
def smooth(l,u):
    # [l,u] in hundredths, Mehler correction <=0.0006 for h<=0.04
    l=max(0,l)
    m=(l+u)//2
    v,d=bessel(m)
    w=u-m
    err=600010+ceil(w*abs(d),100)+ceil(W*w*w,80000)
    return max(-W,v-err),min(W,v+err)

def continuous():
    A=[];Q=[];K=[];V=[];B=[]
    r,u=trig(STEP)
    C,S=P,0
    for i in range(MAX//STEP+6):
        # s in [i/50,(i+1)/50], jh in [s,s+h].
        A.append(smooth(2*i,2*i+12))
        K.append(smooth(2*i,2*i+8))
        # (k-j+1.5)h lies between y-s and y-s+1.5h.
        B.append(smooth(2*i-2,2*i+8))
        s=S*W//P
        V.append(reverse(s-STEP-2,s+STEP+2,(i+1)*STEP,MIN_T))
        Q.append(reverse(s-3*STEP-2,s+3*STEP+2,(i+3)*STEP,MIN_T))
        C,S=(r*C-u*S)//P,(u*C+r*S)//P
    return A,Q,K,V,B

def mul(z,w):
    a,b=z;c,d=w
    return min(a*c,a*d,b*c,b*d)//W,ceil(max(a*c,a*d,b*c,b*d),W)
def low(z,w):
    a,b=z;c,d=w
    return min(a*c,a*d,b*c,b*d)//W

def marked(a,b,A,Q,mode):
    r,u=trig((a+b)//2)
    w=(b-a+1)//2+2
    r=r*W//P; u=u*W//P
    R=(r-w,r+w)
    U=(u-w,u+w)
    y=mul(U,U)
    Y=(-ceil(y[1],4),-y[0]//4)
    B=(W+5*Y[0],W+5*Y[1])
    drift12=low(R,(W+Y[0]*201//100,W))
    drift3=low(R,(W+min(2*B[0],201*B[0]//100),W+3*B[1]))//3
    for typ in range(3):
        start=3 if typ==1 else 2
        S=0
        for j in range(start,24*W//a+1):
            p,q=A[j]
            c,d=mul(R,A[j-1])
            F=(p-d,q-c)
            g=R[0]
            if typ==1:
                e,f=mul(Y,A[j-2])
                F=F[0]-f,F[1]-e
                g=drift12
            if typ==2 and j>=3:
                e,f=mul(B,A[j-2])
                F=(F[0]+p-f)//3,ceil(F[1]+q-e,3)
                g=drift3
            term=g+low(F,Q[j])*W//(U[0] if low(F,Q[j])<0 else U[1])
            S+=term//3 if typ==2 and j==2 else term
            update(('marked',mode,typ),S//(j+1-start),(a,j))

def check(a,b,cont,mode):
    if cont:
        A,Q,K,V,B=continuous()
        L=STEP
    else:
        A,Q=discrete(a,b);K=A;V=Q;B=A
        L=a
    if a>=4*W//10:
        marked(a,b,A,Q,mode)
    pre=[0]
    for i in range(len(A)):
        pre.append(pre[-1]+low(A[i],Q[i]))
    def prefix(i):
        return pre[i+1] if not cont else pre[i]+min(0,pre[i+1]-pre[i])
    t=0 if cont else 1
    for i in range(t,len(A)):
        lo=i*L
        hi=lo+L if cont else i*b
        for d,e in ((80,150),(150,300),(300,600),(600,1200),(1200,1400)):
            if 100*hi>=W*d and 100*lo<=W*e:
                update(('prefix',mode,d),prefix(i)*L//W,(a,i))
    for k in range(START//L if cont else max(87,START//b),MAX//L+1):
        if cont and k<1:
            continue
        c,d=K[k]
        e,f=V[k]
        acc=0
        for j in range(t,k+int(cont)):
            p,q=A[j]
            x,y=B[k-j]
            g,h=p*x,p*y
            l,m=q*x,q*y
            z=c+min(-g,-h,-l,-m)//W
            w=d-min(g,h,l,m)//W
            v=min(z*e,z*f,w*e,w*f)//W
            acc+=v
            if (j+1)*L>=START if cont else j*b>=START:
                # For the last partial cell the *total* increment at a cell is integrated.
                s=pre[j+1]+acc
                if cont:
                    s=min(s,pre[j]+acc-v)
                if s<minima.get(('step',mode,0),(10**25,))[0]:
                    update(('step',mode,0),s,(a,j,k))
def update(key,val,idx):
    if key not in minima or minima[key][0]>val:
        minima[key]=(val,idx)
def record(mode):
    for kind,m,d in sorted(minima,key=str):
        val,idx=minima[kind,m,d]
        if kind=='marked':
            threshold=8
        elif kind=='prefix':
            threshold={80:21,150:50,300:50,600:65,1200:78}[d]
            if mode<=3 and d>=600:
                threshold=125 if d==600 else 141
        else:
            threshold=0
        assert val>threshold*(W//100),(kind,m,d,val,idx)
        print(kind,m,d,val,idx)
    assert all(('prefix',mode,d) in minima for d in (80,150,300,600,1200))
    if mode<=3:
        assert ('step',mode,0) in minima
    else:
        assert all(('marked',mode,d) in minima for d in range(3))
    minima.clear()

def band(T,first,threshold):
    # Coefficients use units 1/W. i represents i/20 up to (i+1)/20.
    def dec(i,m):
        if i<=0:
            return W
        return 1+isqrt((m*W//100)**2*20**3//i**3)
    F=[W//2 if i<80 else dec(i,262) for i in range(641)]
    A=[min(W,dec(i,195)) for i in range(641)]
    G=[reverse(-W,W,(i+1)*(W//20),T)[1] for i in range(641)]
    cost=max(G[i]*F[i]*W+G[k]*(W*F[k]+F[i]*A[max(0,k-i-1)])
             for k in range(first,641) for i in range(k+1))
    assert cost<threshold*(W**3//100)
    print("marked intermediate cost / W",ceil(cost,W*W))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    band(MIN_T,154,96)
    band(8175*(W//100),260,80)
    minima={}
    check(0,CUT,True,0)
    record(0)
    print("continuous done",flush=True)
    a=CUT
    for m,r in enumerate([120,250,400,600,800,1048],1):
        while a<r*(W//1000):
            b=min(r*(W//1000),a+a//220)
            check(a,b,False,m)
            a=b
        record(m)
        print("angle",a,flush=True)
