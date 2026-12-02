"""Third-wave proof on admissible integer rows and actual angular node bands."""

from functools import lru_cache
from math import isqrt

from check_true_third_wave import HIGH, LOW, TABLE, ThirdSlice
from check_true_second_wave import G, S, STEP, by, minus, plus, times, upper

# Hundreths of n*theta. The last upper endpoint is infinity.
BROAD = (1270, 0)
SPECTRUM = ((1270, 1336), (1580, 1650), (1900, 1964), (2210, 0))


@lru_cache(maxsize=None)
def wave(a, b, hi, bounds):
    n0, n1 = bounds
    gap = n0*G-100*b
    num, den = 770*b*10000*G, 1000*n0*G*gap
    e = upper(S*num, den-num)
    top = isqrt(S*S*(n0*G)**3//gap**3)+1
    bottom = S
    if n1 and a > hi:
        big = n1*G+100*hi
        small = n1*G-100*a+200*hi
        bottom = max(S,isqrt(S*S*big**3//small**3))
    sin = TABLE["sin"].range(a,b)
    low, high = times((bottom,top),(sin[0]-e,sin[1]+e))
    if b <= 402:
        low = max(0,sin[0],low)
    return (low, high), e, top


class TrueSlice(ThirdSlice):
    def __init__(self, lo, hi):
        super().__init__(lo,hi)
        self.T, self.resid = {}, {}
        for kind, num, denom, coeff in ((1,3,12,27),(2,5,12,46)):
            self.T[kind] = (S+num*S*lo*lo//(denom*G*G),
                            S+upper(coeff*S*hi*hi,100*G*G))
            self.resid[kind] = self.error[kind] - num*S*hi*hi//(denom*G*G)

    @lru_cache(maxsize=None)
    def forward(self, kind, a, b):
        g = times(self.T[kind],TABLE[kind].range(max(0,a),max(0,b)))
        error = self.resid[kind]
        return max(-S,g[0]-error),min(S,g[1]+error)

    @lru_cache(maxsize=None)
    def derivative(self, a, b):
        a,b = max(0,a)+3*self.lo//2, b+3*self.hi//2
        g = by(times((a*S//G,b*S//G), TABLE[2].range(a,b)),1,4)
        val = times(self.T[1],(-g[1],-g[0]))
        error = upper(3*self.resid[1],8)
        return val[0]-error,val[1]+error

    def origin(self, c, d, bounds):
        a_floor = S-upper((G+3*self.hi)**2*S,32*G*G)
        sinc_floor = S-upper(S,24)
        return a_floor*sinc_floor//S+times(self.slope(0,G//2,c,d),wave(c,d,self.hi,bounds)[0])[0]

    def empty(self,a,b,c,d,bounds):
        A,late=self.a(a,b),self.a(c,d)
        gl,gh=max(0,c-b),d-a
        D=self.a(gl,gh)
        left=times((a*S//G,b*S//G),self.slope(a,b,c,d))
        right=times((gl*S//G,gh*S//G),self.slope(gl,gh,c,d))
        direct=minus(late,times(A,D))
        half=upper(min(b,gh)*S,2*G)
        cov=max(left[0],right[0],direct[0],-half),min(left[1],right[1],direct[1],half)
        assert cov[0]<=cov[1]
        return plus(times(A,wave(a,b,self.hi,bounds)[0]),
                    times(cov,wave(c,d,self.hi,bounds)[0]))[0]

    def marked(self,a,b,c,d,bounds):
        gl,gh=max(0,c-b),d-a
        A=self.a(gl,gh)
        left,_,_=wave(a,b,self.hi,bounds)
        right,e,top=wave(c,d,self.hi,bounds)
        diff=minus(left,times(A,right))
        # |R_k-R_j| <= gamma_k*(t-s)*(1+E_k)*(1+3/(2(N-t))).
        # Add |1-A_{k-j}| |R_k| to bound the whole early bracket.
        n0=bounds[0]
        modulus=upper(gh*top*(S+e)*(2*(n0*G-100*d)+300*G),
                      G*S*2*(n0*G-100*d))
        defect=upper(gh*(gh+3*self.hi)*S*S,G*G*4*(S+self.r[0]))
        radius=modulus+upper(defect*max(abs(right[0]),abs(right[1])),S)
        diff=max(diff[0],-radius),min(diff[1],radius)
        assert diff[0]<=diff[1]
        result=[]
        for f,h in zip(self.masks(a,b),self.masks(c,d)):
            left_group=plus(times(f,diff),times(h,right))
            right_group=plus(times(f,left),times(minus(h,times(f,A)),right))
            result.append(self.drift+max(left_group[0],right_group[0]))
        return result


def strip(sl,c,d,k,bounds):
    origin=sl.origin(c,d,bounds)
    best=[S,S,S]
    prefix=10**25
    cumulative=0
    if k:
        for j in range(1,k):
            a,b=j*c//k,upper(j*d,k)
            for idx,val in enumerate(sl.marked(a,b,c,d,bounds)):
                if j >= (2 if idx==0 else 3):
                    best[idx]=min(best[idx],val)
            row=sl.empty(a,b,c,d,bounds)
            if b<=G//2 and origin>0:
                row=max(row,origin*a//G)
            cumulative+=row
            prefix=min(prefix,cumulative)
        # Convert the sum into units of theta times the sum when its lower endpoint is positive.
        # For a negative lower endpoint use the upper theta endpoint.
        prefix=prefix*(sl.lo if prefix>=0 else sl.hi)
    else:
        # Here theta <= 1/8. Integrate only as far as H*theta <= t-theta.
        end=d-sl.lo
        for a in range(0,end,STEP):
            b=min(a+STEP,end)
            top=min(b+sl.hi,end)
            for idx,val in enumerate(sl.marked(a,b,c,d,bounds)):
                best[idx]=min(best[idx],val)
            row=sl.empty(a,top,c,d,bounds)
            if top<=G//2 and origin>0:
                row=max(row,origin*a//G)
            cumulative+=(b-a)*row
            if a and a+STEP>G//2-sl.hi:
                prefix=min(prefix,cumulative)
    return [origin,*best,prefix]


def verify():
    slices={}
    def get_slice(lo,hi):
        key=lo,hi
        if key not in slices:
            slices[key]=TrueSlice(lo,hi)
        return slices[key]

    minima=[(10**25,None) for _ in range(5)]
    safe=HIGH
    first_nonpositive=None
    cases=refined=0
    for c in range(LOW,HIGH,STEP):
        d=min(c+STEP,HIGH)
        tasks=[(get_slice(lo,lo+STEP),0) for lo in range(0,G//8,STEP)]
        # k<=25 already has all group signs. k*theta in [c/G,d/G]
        # bounds theta exactly; both enclosing angular grid endpoints are even.
        for k in range(26,upper(d,G//8)+1):
            if d*8 < k*G or c*8 > 3*k*G:
                continue
            lo=max(G//8,2*(c//(2*k)))
            hi=min(3*G//8,2*upper(d,2*k))
            if lo<=hi:
                tasks.append((get_slice(lo,hi),k))
        for sl,k in tasks:
            cases+=1
            broad=strip(sl,c,d,k,BROAD)
            if min(broad)>0:
                result=broad
            else:
                refined+=1
                signs=[strip(sl,c,d,k,bb) for bb in SPECTRUM]
                result=[min(v[i] for v in signs) for i in range(5)]
            for i,v in enumerate(result):
                if v<minima[i][0]:
                    minima[i]=(v,(sl.lo,sl.hi,c,k))
            if min(result)<=0:
                if first_nonpositive is None:
                    first_nonpositive=(c,sl.lo,sl.hi,k,result)
                safe=min(safe,c)
        if ((c-LOW)//STEP+1) % 8 == 0:
            for memo in (TrueSlice.forward,TrueSlice.derivative,TrueSlice.a,
                         TrueSlice.d,TrueSlice.masks,wave):
                memo.cache_clear()
    print("angle-frequency tasks",cases,"refined spectral tasks",refined,"first unproved or endpoint",safe)
    print("origin, first, second, two-short, empty prefix",minima)
    print("first failed task",first_nonpositive,"units",S,G*S)
    assert all(v>0 for v,_ in minima)


if __name__=="__main__":
    verify()
