"""Count signs of A*C on all real anchors by integer Bernstein subdivision."""
import argparse
import json
from math import comb, factorial, gcd

def add(out, row, factor=1, shift=0):
    for k,a in enumerate(row):
        out[k+shift]+=factor*a

def rows(j,stop):
    p=[[1]]
    for m in range(stop):
        out=[0]*(1+(m+1)//j)
        for k,a in enumerate(p[m]):
            out[k]=(k+1)*a
        for h in range(1,min(m,j-1)+1):
            add(out,p[m-h],comb(m,h),int(h==j-1))
        p.append(out)
    return p

def bernstein(p):
    degree=len(p)-1
    return [(-1)**k*a*factorial(k)*factorial(degree-k) for k,a in enumerate(p)]

def halves(values):
    v=values[:]
    d=len(v)-1
    left,right=[],[]
    while v:
        scale=len(v)-1
        left.append(v[0]<<scale)
        right.append(v[-1]<<scale)
        v=[a+b for a,b in zip(v,v[1:])]
    # Remove common content to control the size of the next generation.
    def primitive(t):
        common=gcd(*t)
        return [a//common for a in t] if common>1 else t
    return primitive(left),primitive(right[::-1])

def variations(p):
    nonzero=[a>0 for a in p if a]
    return sum(a!=b for a,b in zip(nonzero,nonzero[1:]))

def sign_on_open(v):
    if min(v)>=0 and max(v)>0:return 1
    if max(v)<=0 and min(v)<0:return -1
    return 0

def signs(f,a,c,depth=0):
    v=variations(f)
    if v==0:return []
    sign=sign_on_open(a)*sign_on_open(c)
    if v==1 and sign:return [sign]
    if depth>=256:raise ArithmeticError("Undecided root or inadequate subdivision.")
    fl,fr=halves(f)
    al,ar=halves(a)
    cl,cr=halves(c)
    middle=[]
    if fl[-1]==0:
        # Nonzero normalization factors preserve the midpoint signs.
        val=al[-1]*cl[-1]
        middle=[(val>0)-(val<0)]
    return signs(fl,al,cl,depth+1)+middle+signs(fr,ar,cr,depth+1)

def run(stop):
    if not __debug__:raise RuntimeError("Run with assertions enabled.")
    p=rows(4,stop)
    results={}
    for eligible,d in [(7,1),(8,4)]:
        count=0
        for n in range(eligible,stop+1):
            a,b,c=p[n],p[n-3],p[n-6]
            f=[0]*max(len(b),len(c)+1)
            add(f,b);add(f,c,-d);add(f,c,d,1)
            while f[-1]==0:f.pop()
            assert f[0]>0 and f[-1]>0
            signs_ac=signs(bernstein(f),bernstein(a),bernstein(c))
            assert len(signs_ac)==len(f)-1,(n,eligible,"missing real roots")
            if any(s>=0 for s in signs_ac):
                raise ArithmeticError((n,eligible,"A*C is nonnegative",signs_ac))
            count+=len(signs_ac)
        results[str(eligible)]=dict(first=eligible,last=stop,negative_products=count)
    return results

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--through',type=int,default=120)
    args=parser.parse_args()
    print(json.dumps(run(args.through),indent=2))
