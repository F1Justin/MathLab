"""Independent harmonic-height certificate, eliminating 1/n rather than the saddle angle."""
import argparse
from collections import Counter
from functools import lru_cache
from math import factorial
from flint import arb, acb, ctx

ctx.prec = 96
Z, O, PI = arb(0), arb(1), arb.pi()
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('threshold', type=int, choices=(5, 6, 7, 8))
parser.add_argument('--first-row', type=int, default=4097)
args = parser.parse_args()
cut = args.threshold
N = args.first_row
assert N >= 4097
h = 3*O/50
J = 62
inds = tuple(range(1, J+1))
co = Counter()

def box(a, b):
    return arb(a).union(arb(b))

# Tail of the normalized exponential series beyond J. The successive
# ratio is at most 9*(1+1/(J+1))**3/(J+2), strictly below one half.
assert 18*(J+2)**2 < (J+1)**3
T = [2*O*factorial(cut) * 9**(J+1-cut) * (J+1)**s / factorial(J+1)
     for s in range(4)]
eps = [arb(0, e.upper()) for e in T]

@lru_cache(maxsize=4096)
def weights(r0, r1):
    # No interval recurrence in R is needed.
    def vals(r):
        r = arb(r)
        return tuple((r**j / factorial(j) if j < cut else
                      factorial(cut)*r**(j-cut) / factorial(j)) for j in inds)
    return tuple(a.union(b) for a,b in zip(vals(r0), vals(r1)))

@lru_cache(maxsize=4096)
def qdata(q0, q1):
    q = box(q0, q1)
    m = arb((q0+q1)/2)
    return (tuple((j*q).cos() for j in inds),
            tuple((j*q).sin() for j in inds),
            tuple((j*m).cos() for j in inds))

@lru_cache(maxsize=4096)
def vdata(level, i):
    # v/pi in [i/2^level,(i+1)/2^level]
    v = PI * arb(2*i+1, 1) / (2**(level+1))
    return v, tuple((j*v).cos() for j in inds)

def meet(a, b):
    lo = max(a.lower(), b.lower())
    hi = min(a.upper(), b.upper())
    if lo > hi:
        return None
    return box(lo, hi)

def certify(r0, r1, q0, q1):
    g = 3*O/2000 if cut == 8 and r1 <= 2 else O/500
    r, q = box(r0, r1), box(q0, q1)
    if q > PI/cut or q + r*q.sin() > PI or r*q.cos() >= 8:
        return "out"
    w = weights(r0, r1)
    cq, sq, cm = qdata(q0, q1)

    def first(trig, a, b):
        return sum((j*w[j-1]*trig[j-1] for j in range(a, b+1)), Z)

    ar, ai = first(cq,1,cut-1), first(sq,1,cut-1)
    br, bi = first(cq,cut,J) + eps[1], first(sq,cut,J) + eps[1]
    # The row constraint is exact even when the real part of DA exceeds N.
    if N-ar > 0:
        hi=(-br/(N-ar)).upper()
        if hi<0: return "out"
        ga=box(Z,hi)
    else:
        # Divide both imaginary derivatives by q. The zero angle is a
        # limiting endpoint; positive q suffices for the true saddle.
        aq=sum((j*j*w[j-1]*(j*q).sinc() for j in range(1,cut)),Z)
        bq=sum((j*j*w[j-1]*(j*q).sinc() for j in range(cut,J+1)),Z)+eps[2]
        if not aq>0: return None
        if (bq/aq).upper()<0:return "out"
        ga=box(Z,(bq/aq).upper())
    if ai>0:
        ga=meet(ga,bi/ai)
        if ga is None:return "out"
    if (N-ar)*ga+br>0:return "out"
    mismatch = ga*ai-bi
    if mismatch > 0 or mismatch < 0:
        return "out"

    L = ga*ar-br
    if L <= 0:
        return "out"
    if not (L > 0 and q > h and q+h < PI):
        return None
    lam = 1/L
    P = tuple((ga*w[j-1] if j < cut else -w[j-1]) for j in inds)
    reC = ((sum((j*j*p*t for j,p,t in zip(inds,P,cq)), Z)
            + eps[2])*lam).lower()

    def majorant(s):
        return ((sum((j**s * abs(p) for j,p in zip(inds,P)), Z)
                 + T[s])*lam).upper()

    c, global_third = majorant(2), majorant(3)
    M=global_third
    if cut==8 and r1>7:
        real=sum((j*j*p*t for j,p,t in zip(inds,P,cq)),Z)+eps[2]
        imag=sum((j*j*p*t for j,p,t in zip(inds,P,sq)),Z)+eps[2]
        c=min(c,(abs(acb(real,imag))*lam).upper())
        upper=[]
        for i in range(-4,4):
            v=q+h*box(i,i+1)/4
            sc=[(j*v).sin_cos() for j in inds]
            re=sum((j**3*p*t[1] for j,p,t in zip(inds,P,sc)),Z)+eps[3]
            im=sum((j**3*p*t[0] for j,p,t in zip(inds,P,sc)),Z)+eps[3]
            upper.append((lam*abs(acb(re,im))).upper())
        M=min(M,max(upper))
    K = (reC-M*h/3).lower()
    if not (K > 0):
        return None
    err = (N*c/(2*PI)).sqrt() * (
        4*M/(6*N*K**2) + 2*(-N*K*h**2/2).exp()/(N*K*h)
        + PI*(-N*g).exp())
    if not (err < 7*O/10):
        return None

    # q midpoint is a valid trial point by the local bound.
    assert arb(q1-q0) < h
    st = [(0,0)]
    while st:
        lev, i = st.pop()
        v, cv = vdata(lev,i)
        dm = abs(v-q).upper()
        if dm <= h or (reC-global_third*dm/3)*h**2/2 > g:
            continue
        delta = sum((p*(t-s) for p,t,s in zip(P,cm,cv)), Z)
        if delta - 2*T[0] > g*L:
            continue
        if lev == 15:
            return None
        st.extend(((lev+1,2*i+1), (lev+1,2*i)))
    return "pass"

def run():
    # All Python float numbers used for partitions are exact dyadics.
    # Multiplying a subdivision weight by 16 only chooses an axis.
    slabs = [(k/4, (k+1)/4) for k in range(1, 36)]
    if cut == 5:
        slabs.insert(0, (3/16, 1/4))
    assert arb(41)/64 > PI/cut and arb(3)/16 < O/5
    for a,b in slabs:
        st = [(a,b,k/64,(k+1)/64,0) for k in range(41)]
        while st:
            r0,r1,q0,q1,depth = st.pop()
            ans = certify(r0,r1,q0,q1)
            if ans is not None:
                co[ans] += 1
                continue
            if depth >= 24:
                raise ArithmeticError(("unresolved", r0, r1, q0, q1, dict(co)))
            co["split"] += 1
            if r1-r0 >= 16*(q1-q0):
                m = (r0+r1)/2
                st.extend(((r0,m,q0,q1,depth+1),(m,r1,q0,q1,depth+1)))
            else:
                m = (q0+q1)/2
                st.extend(((r0,r1,q0,m,depth+1),(r0,r1,m,q1,depth+1)))
    print("bounded-radius certificate complete", cut, N, dict(co))

if __name__ == "__main__":
    run()
