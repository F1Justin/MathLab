"""Exact all-rank proof for one or two columns from {n-3,n-2,n-1}.

SymPy performs rational polynomial operations. Large ranks are discharged
by coefficient signs on the two spectral intervals; small ranks use direct
finite double sums and rational Jacobi node isolation.
"""

if __name__ == "__main__":
    from pathlib import Path as _Path
    import sys as _sys
    _sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))
    from compute_guard import require_worker
    require_worker()

import json
import sympy as sp

n, r, d, m, t = sp.symbols("n r d m t")
lam = n*(n+3)
y = (r**2-1)/4
b = r**2+y
masks = {
    "0": (0, (1,), (1,)),
    "1": (1, (1,-r), (1,)),
    "2": (2, (1,0,-b), (1,r)),
    "12": (2, (1,-r,-y), (1,)),
}


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def coefficient(poly, seq, index=0):
    return sum(value*seq[index-j] for j,value in enumerate(poly))


def normalize(expr):
    top,den = sp.fraction(sp.factor(-expr/r))
    def replace_square(poly):
        p = sp.Poly(poly,r)
        require(all(k[0]%2==0 for k in p.monoms()), "parity in node variable")
        return sum(value*(1-d/lam)**(k//2) for (k,),value in p.terms())
    return sp.factor(replace_square(top)/replace_square(den))


def symbolic(flags):
    length = max(max(pair) for pair in flags)
    a = {-1:sp.Integer(1), 0:sp.Integer(0)}
    for i in range(-1,-length-3,-1):
        a[i-1] = sp.factor(((2*(n+i)+3)*r*a[i]-(n+i+3)*a[i+1])/(n+i))
    for i in range(4):
        a[i+1] = sp.factor(((2*(n+i)+3)*r*a[i]-(n+i)*a[i-1])/(n+i+3))
    k2 = {i:sp.factor((a[i+2]-r*a[i+1])/y) for i in range(-length-2,3)}
    k3 = {i:sp.factor((k2[i+2]-a[i+2]-r*k2[i+1])/y) for i in range(-2,1)}
    short = [sp.Integer(1),r]
    for i in range(1,length+1):
        short.append(sp.factor(((2*i+3)*r*short[i]-i*short[i-1])/(i+3)))
    result = {}
    for name,(height,p,q) in masks.items():
        def g(j):
            return coefficient(p,a,j)
        def full_single(j):
            return sp.factor((n+j-height)*g(j)-coefficient(p,k2,j)+coefficient(q,a,j))
        full_double = sp.factor(
            (n-height)*(n-height-1)*g(0)/2 -
            (n-height)*(coefficient(p,k2)-coefficient(q,a)) +
            coefficient(p,k3)-coefficient(q,k2))
        def one(j):
            return g(0)-g(j)*short[-j]
        def prefix(j):
            return full_single(0)-sum(one(k) for k in range(j+1,0))
        def pair(j,k):
            return g(0)-g(j)*short[-j]-g(k)*short[-k]+g(j)*short[k-j]*short[-k]
        for first,second in flags:
            value = full_double
            for k in range(-second+1,0):
                value -= prefix(k-1)-short[-k]*full_single(k)
            for j in range(-first+1,-second):
                for k in range(j+1,-second+1):
                    value -= pair(j,k)
            result[first,second,name] = normalize(value)
        for deficit in sorted({v for flag in flags for v in flag}):
            result[deficit,name] = normalize(prefix(-deficit))
    for key in result:
        if key[-1]=="2":
            result[key] = sp.factor(result[key[:-1]+("1",)] + result[key])
    return result


def positive_coefficients(quotients):
    checks = total = 0
    for key,value in quotients.items():
        top, den = sp.fraction(value)
        denpoly=sp.Poly(den.subs(n,m+20),m,d)
        require(all(v>0 for v in denpoly.coeffs()) and denpoly.eval(m,0).eval(1)>0,
                ("denominator",key))
        f = sp.Poly(top,d)
        degree = f.degree()
        for lo,hi in ((13,15),(30,lam)):
            transformed = sum(f.nth(k)*(lo+hi*t)**k*(1+t)**(degree-k)
                              for k in range(degree+1))
            p = sp.Poly(transformed.subs(n,m+20),m,t)
            require(all(v>0 for v in p.coeffs()) and p.coeff_monomial(1)>0
                    and p.coeff_monomial(t**degree)>0, ("spectral sign",key,lo))
            total += len(p.coeffs())
            checks += 1
    return checks,total


def interval_horner(p,lo,hi):
    low=high=sp.Rational(0)
    for coeff in p.all_coeffs():
        products = [low*lo,low*hi,high*lo,high*hi]
        low,high = min(products)+coeff,max(products)+coeff
    return low,high


def small_ranks(flags):
    nodes = signs = absent = 0
    one=sp.Poly(1,r,domain=sp.QQ)
    x=sp.Poly(r,r,domain=sp.QQ)
    yy=(x*x-one).mul_ground(sp.Rational(1,4))
    bb=x*x+yy
    a=[one,x]
    for j in range(1,19):
        a.append(((2*j+3)*x*a[j]-j*a[j-1]).mul_ground(sp.Rational(1,j+3)))
    for rank in range(3,20):
        zeros=[ab for ab,mult in a[rank].intervals(eps=sp.Rational(1,2**55))
               if ab[0]>0]
        require(len(zeros)==rank//2,"all positive Jacobi nodes")
        nodes+=len(zeros)
        def g(index,mask):
            if mask=="0":
                return a[index]
            if mask=="1":
                return a[index]-x*a[index-1]
            if mask=="2":
                return a[index]-bb*a[index-2]
            return a[index]-x*a[index-1]-yy*a[index-2]
        subsets={(a,) for a in range(1,4) if rank-a>=2}
        subsets.update((a,b) for a,b in flags if rank-a>=2)
        for deficits in sorted(subsets):
            polys={}
            for mask,(start,_,_) in masks.items():
                value=one.mul_ground(0)
                count=0
                for j in range(start+1,rank-deficits[0]+1):
                    cut=g(rank,mask)-g(j,mask)*a[rank-j]
                    if len(deficits)==1:
                        value+=cut
                        count+=1
                    else:
                        for k in range(j+1,rank-deficits[1]+1):
                            value+=cut-(g(k,mask)-g(j,mask)*a[k-j])*a[rank-k]
                            count+=1
                polys[mask]=(value,count)
            p1,n1=polys["1"]
            p2,n2=polys["2"]
            polys["2"]=(p1+p2,n1+n2)
            for mask,(poly,count) in polys.items():
                if count==0:
                    require(poly.is_zero,"absent group")
                    absent+=1
                    continue
                test=(-x*a[rank-1]*poly).rem(a[rank])
                for lo,hi in zeros:
                    require(interval_horner(test,lo,hi)[0]>0,
                            ("direct cut sign",rank,deficits,mask))
                    signs+=1
    return nodes,signs,absent


def run():
    flags=[(a,b) for a in range(1,4) for b in range(1,a+1)]
    quotients=symbolic(flags)
    w,z=sp.symbols("w z")
    f=sp.Rational(1,2)-20*w+192*w*w
    targets={"0":4-48*w,"1":f,"2":3*f-sp.Rational(5,4)*z,
             "12":f-z/4}
    for mask,target in targets.items():
        scaled=quotients[1,1,mask]*(d/(lam*n) if mask=="0" else 1/n**2)
        coeffs=sp.Poly(sp.cancel(scaled*d*d),d)
        expr=0
        for (i,),value in coeffs.terms():
            if i==3:
                expr+=z*sp.limit(lam*value,n,sp.oo)
            else:
                require(0<=i<=2,"Laurent powers")
                expr+=w**(2-i)*sp.limit(value,n,sp.oo)
        require(sp.expand(expr-target)==0,("full triangle limit",mask))
    checks,total=positive_coefficients(quotients)
    nodes,signs,absent=small_ranks(flags)
    return {"allowed_deficits":[1,2,3], "single_flags":3, "double_flags":6,
            "rational_quotients":len(quotients),"spectral_charts":checks,
            "positive_integer_coefficients":total, "symbolic_ranks_from":20,
            "small_positive_nodes":nodes,"direct_small_signs":signs,
            "empty_small_groups":absent, "full_triangle_limit_identities":4}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
