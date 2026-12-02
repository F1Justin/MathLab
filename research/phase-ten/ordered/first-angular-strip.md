# All cutoffs have a strictly ordered first angular strip

Let \(Y_j(w)=e^w-\sum_{k<j}w^k/k!\), \(j\ge2\), and \(r>0\). On the connected initial arc of \(|w|=r\) given by
\[
          w=r e^{it}=x+iy,\qquad 0\le t\le\pi/2,\qquad 0\le y\le\pi ,
\]
the modulus of \(Y_j\) strictly decreases and its continuous argument strictly increases. In particular the principal negative crossing exists, is simple and occurs in the interior of this arc. For \(j\ge4\) every point of the left half-circle has modulus strictly smaller than at that crossing. Thus, at these cutoffs, the only remaining angular competitors to the principal arc are in \(x>0,\ |y|>\pi\). At every \(j\ge2\) all later points of the first strip already have smaller modulus.

Write \(Y_j(w)=w^jF_j(w)/j!\), with \(F_j(w)=\mathbb E e^{wT}\), \(T\sim{\rm Beta}(1,j)\). We prove two elementary facts for an arbitrary positive log-concave density on \((0,1)\), normalized to unit mass. Denote its Laplace transform by \(F\); every real tilt of the density is again log-concave.

First, throughout \(x\in\mathbb R,\ 0<y\le\pi\),
\[
       \partial_x |F(x+iy)|^2>0,\qquad \partial_y |F(x+iy)|^2<0 .
\]
For the second inequality, symmetrize the double integral, obtaining the negative integral of \((u-v)\sin(y(u-v))\) against a positive measure. For the first inequality hold the sum \(s=u+v\) fixed in the double integral for \(\partial_x |F|^2\). Apart from a positive constant its contribution is
\[
       s e^{xs}\int_{-b}^{b}
            f((s+d)/2)f((s-d)/2)\cos(yd)\,dd ,
      \qquad b=\min(s,2-s).
\]
The product density is even and nonincreasing in \(|d|\) by log-concavity, hence an integral of centered interval indicators. The cosine integral on each such \([-h,h]\) is \(2\sin(yh)/y\ge0\), with strict positivity for \(0<h<1\). Integrating over \(0<s<2\) proves the claimed sign. The beta integral has no zero here by its open phase sector. Cauchy–Riemann in particular gives \(\partial_y\arg F=\partial_x\log|F|>0\).

Second, a log-concave variable on \([0,1]\) has variance at most \(1/12\). Choose the exponential density \(g(t)\propto e^{ct}\) with the same mean; its strictly increasing mean takes every value in \((0,1)\). Unless the densities agree, the two equalities for mass and mean and concavity of \(\log(f/g)\) force the sign pattern \(-,+,-\) for \(f-g\), allowing zero intervals. At the two transition points \(a,b\),
\(\int(t-a)(t-b)(f-g)\,dt\le0\), so \({\rm Var}_f T\le{\rm Var}_gT\). For \(c\ne0\) the last variance is \(c^{-2}-[4\sinh^2(c/2)]^{-1}\). The inequality \((1-u^2/3)\sinh^2u\le u^2\) bounds it by \(1/12\). In the even power series on the left the coefficient of \(u^4\) vanishes and all higher coefficients are negative, from the series of \((\cosh(2u)-1)/2\). The uniform density gives equality at \(c=0\).

Let \(V\) be the variance under the tilt by \(x\), and \(\psi(y)=F(x+iy)/F(x)\). The centered real-part estimate gives \(|\psi|\ge1-y^2 V/2\). Centering in the logarithmic derivative gives \(\lvert\partial_x\arg F\rvert\le\sqrt V/|\psi|\). Consequently
\[
          y\lvert\partial_x\arg F\rvert
        \le \frac{\pi/\sqrt{12}}{1-\pi^2/24}<2 .
\]
Along the initial arc, the derivative of the unwrapped argument of \(Y_j\) equals \(j-y\partial_x\arg F+x\partial_y\arg F>0\). Strict decrease of the modulus follows from the two partial derivative signs since \(|w^j|\) is constant. At \(t=\pi/j\) if this is in the strip, or at the earlier positive real-part point \(y=\pi\) otherwise, the unwrapped argument already exceeds \(\pi\), by the [beta phase sector and truncated-polynomial signs](cutoff-nine-global-real.md). This proves the initial-arc statements.

For the left half-circle use \(|F_j(x+iy)|\le F_j(x)\le1\) for \(x\le0\). At the principal negative point, \(y>0\) and \(t<\pi/j\), so \(x>y\cot(\pi/j)\). For \(j\ge4\), \(\cot(\pi/j)/(j+1)\ge1/5\). Indeed \(\cot u\ge(\pi/4)/u\) for \(0<u\le\pi/4\), since \(\tan u/u\) increases. Jensen applied to the untilted beta gives \(F_j(x)\ge e^{x/(j+1)}\). The centered estimate therefore yields
\[
             |F_j(x+iy)|> e^{y/5}(1-y^2/24)>1,\qquad 0<y\le\pi .
\]
For the last inequality its logarithm is concave on \([0,\pi]\), zero at zero and positive at \(\pi\). The endpoint follows already from \(e^{\pi/5}>1+3/5+(3/5)^2/2\) and \(\pi^2<10\). This proves the strict left-half comparison.

## The right half-circle up to imaginary part four

At \(j\ge4\) the modulus of \(Y_j\) continues to decrease throughout the right arc \(0<y\le4\). In particular the full angular comparison holds on every circle of radius at most four. On a larger circle a remaining competitor must satisfy \(x>0,\ |y|>4\).

For a fixed two-point sum \(s\), put \(b=\min(s,2-s)\), \(v=b/(2-s)\), and \(m=j-1\). In coordinates \(d=bu\), the even slice weight is proportional to \((1-v^2u^2)^m\) for \(-1<u<1\). The integral of \(d\sin(yd)\) against each such slice is positive whenever \(yb\le4\). Indeed each even decreasing slice is a nonnegative mixture of centered intervals; on the interval of radius \(h\) this integral is \(2(\sin(yh)-yh\cos(yh))/y^2\). The numerator is positive up to four: it increases to \(\pi\), then decreases to its still positive value at four (use \(4-\pi<1\), so \(\sin(4-\pi)<1\) and \(4\cos(4-\pi)>2\)). This proves \(\partial_y|F|^2<0\) on the enlarged strip, also for an arbitrary log-concave density.

The cosine integral of each beta slice is likewise positive. It decreases with its frequency \(Y=yb\le4\) by the preceding sine argument. If \(Y\le\pi\), positivity follows from the interval mixture. Otherwise \(b>\pi/4\), so \(v^2\ge[b/(2-b)]^2>2/5\). The density ratio of \((1-v^2u^2)^m\) to \((1-2u^2/5)^3\) decreases on \(0<u<1\). At frequency four the function \(\cos(4u)\) has exactly one sign change, from positive to negative. Thus positivity of the cosine integral for the latter weight implies it for every such beta slice. Its rational lower bound, using the degree-ten lower Taylor polynomial for cosine, is
\[
 \int_0^1(1-2u^2/5)^3\cos(4u)\,du
 \ \ge\ \sum_{k=0}^{5}\frac{(-1)^k 4^{2k}}{(2k)!}
             \sum_{h=0}^3\binom3h\frac{(-2/5)^h}{2k+2h+1}
 \ >\ \frac1{50}.
\]
Summation of the six displayed rationals gives the last inequality. Hence \(\partial_x|F|^2>0\) on the enlarged strip. Both partial signs give the modulus conclusion, which only uses the already established argument increase before the principal negative crossing.

## The left-half exclusion also holds at cutoff three

At the principal point for \(j=3\) one has \(x>y/\sqrt3\), \(0<y<\pi\). We again prove \(|F_3(x+iy)|>1\). For \(x\ge2\), the centered bound is at least \(F_3(2)(1-\pi^2/24)>1\) since \(F_3(2)>1+1/2+1/5+1/15\). For \(0<x\le1\) it is at least \(e^{x/4}(1-x^2/8)>1\) by Jensen and \(y^2<3x^2\); the logarithm of this lower bound is concave and positive at \(x=1\).

For \(1\le x\le2\) the tilted variance is less than \(2/25\). Both moments \(\alpha(x)=\mathbb E_xT\) and \(m_2(x)=\mathbb E_xT^2\) increase since their derivatives are covariances of increasing functions. The beta differential equation, or logarithmic differentiation of \(Y_3'=Y_3+w^2/2\), gives \(\alpha(x)=1-3/x+3/[xF_3(x)]\) and \(m_2(x)=\alpha(x)+(1-4\alpha(x))/x\). The series \(F_3(x)=\sum_{l\ge0} x^l/(4)_l\) gives \(F_3(1)<300/229,\ F_3(2)<375/209\) by truncating after \(l=7\) and bounding the remaining terms geometrically. Hence \(\alpha(1)>29/100,\ m_2(2)=1/2-\alpha(2)<41/250\), which give the variance bound.

Now \(x>4y/7\). Keeping four positive terms of \(F_3(x)\) in the centered estimate shows that \(|F_3(x+iy)|\) exceeds
\[
        (1+y/7+4y^2/245+8y^3/5145)(1-y^2/25)>1
                         \qquad (0<y\le\pi).
\]
After subtracting one and dividing by \(y\) the resulting polynomial has positive constant term and four negative coefficients. At \(y=22/7\) it is strictly positive by substitution, proving the comparison. All left half-circle points have normalized beta modulus at most one. Together with the initial-strip proof, this confines every remaining competitor for \(j=3\) to \(x>0,\ |y|>\pi\).
