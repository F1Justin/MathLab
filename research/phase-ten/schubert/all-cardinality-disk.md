# All terminal Bessel cardinalities

For every integer \(k\ge0\) and every \(X>0\), the [terminal Bessel primitive](fixed-cardinality-bessel.md) satisfies
\[
            \Re L_k(X)>0,\qquad
            0<\Im L_k(X)\le 3+2/\pi<4.                              \tag{1}
\]
In particular there is \(d_*\) such that for every fixed \(d\ge d_*\) there is \(N_d\) with the following property. For \(n\ge N_d\), any number of columns of each of heights \(1,2,n-1-d,n-1\), with any finite nonnegative column weights, gives exactly \(n\) simple negative roots. For each nonempty feasible selection of long columns, every present signed group has its strict sign at every positive Jacobi node. The empty selection contributes the original short board. Both thresholds are existential.

## A Poisson kernel on the disk tangent to the spectral endpoint

In the simplex representation of \(L_k/X\), term \(m\) has coefficient \((-1)^m\binom km\) and is the Fourier integral of \(b x\) at frequency \(2X\), with measure \(b^m\,db\, [x(1-x)]^{m+1/2}dx/B(m+3/2,m+3/2)\) on the unit square. This follows from formula (3) of the [Bessel reduction](fixed-cardinality-bessel.md). Under \(u=bx\) its density is
\[
 f_m(u)=\frac{u^m}{B(m+3/2,m+3/2)}
                 \int_0^{1-u} y^{m+1/2}(1-y)^{-1/2}\,dy .
\]
Here \(y=1-u/b\). The beta prefactor equals \((8/\pi)4^m(m+1)(1)_m/(3/2)_m\). The last ratio is the \(m\)-moment of the density \(dx/(2\sqrt{1-x})\). Introducing this beta variable and setting \(p=yx\) gives
\[
 f_m(u)=\frac8\pi(4u)^m\int_0^{1-u}(m+1)p^m
                        \arccos\sqrt{\frac u{1-p}}\,dp .
\]
Indeed the inner integral is \(\tfrac12\int_p^{1-u}[(1-y)(y-p)]^{-1/2}dy\). Integrate by parts and sum in \(m\) to obtain the positive frequency density for \(L_k/X\),
\[
 f^{[k]}(u)=\frac{4\sqrt u}{\pi}\int_0^{1-u}
        \frac{p(1-4up)^k}{(1-p)\sqrt{1-u-p}}\,dp
   =\frac2\pi\int_0^{4u(1-u)}
        \frac{t(1-t)^k\,dt}{(4u-t)\sqrt{4u(1-u)-t}} .                \tag{2}
\]
The last variable is \(t=4up\). At fixed \(t\), set \(v=\sqrt{1-t}\) and \(2u=1+v\cos\theta\). The conditional measure on \(0<\theta<\pi\) is the Poisson kernel
\[
      \frac{1-v^2}{1+2v\cos\theta+v^2}\frac{d\theta}{\pi}.
\]
In particular the underlying mixing variable \(t\) has uniform measure \(dt\), weighted by \((1-t)^k\). Restoring the full circle gives an area integral over \(|z-1|<1\),
\[
 \frac{L_k(X)}{X}=\frac1\pi\iint
  e^{iX\Re z}|z-1|^{2k}\frac{1-|z-1|^2}{|z|^2}\,dA(z).
\]
Write \(z=r e^{i\theta}\), \(c=\cos\theta\), and then \(r=2c s\). The radial Jacobian absorbs the boundary singularity and yields
\[
 \frac{L_k(X)}X=\frac4\pi\int_{-\pi/2}^{\pi/2}c^2
            T_{c^2,k}(2Xc^2)\,d\theta,\qquad
 T_{a,k}(y)=\int_0^1(1-s)[1-4a s(1-s)]^k e^{iys}\,ds .              \tag{3}
\]

## The real and imaginary parts of a one-sided Fejér integral

For every \(0\le a\le1\), the periodic extension of \(1-4a s(1-s)\) from \([0,1]\) has Fourier coefficients
\[
        p_0=1-2a/3,\qquad p_m=2a/(\pi^2m^2)\quad(m\in\mathbb Z\setminus\{0\}).
\]
These follow by two integrations by parts. They are nonnegative, sum to one, are symmetric, and decrease with \(|m|\). So do the coefficients \(p^{*k}_m\) of the power, taking \(p^{*0}=\delta_0\). Indeed any symmetric unimodal probability is a mixture of uniform probabilities on \([-M,M]\cap\mathbb Z\), with masses \((2M+1)(p_M-p_{M+1})\). The convolution of two such uniforms is symmetric unimodal by counting the intersection length of their translated intervals.

Put \(T(y)=\int_0^1(1-s)e^{iys}\,ds\). Its real part is \((1-\cos y)/y^2\) with value \(1/2\) at zero. Consequently \(\Re T_{a,k}(y)=\sum_m p^{*k}_m\Re T(y+2\pi m)\ge0\), and it is strictly positive whenever \(y\notin2\pi\mathbb Z\). Integration in (3) gives \(\Re L_k(X)>0\).

For the imaginary part set \(I(y)=\Im T(y)=(y-\sin y)/y^2\), with \(I(0)=0\). For every \(M\ge0\) we claim
\[
                    S_M(y)=\sum_{m=-M}^M I(y+2\pi m)>0\qquad(y>0).
                                                                         \tag{4}
\]
The symmetric infinite sum is zero. Indeed its partial sums are the order-\(M\) Fourier sums at zero of the continuous piecewise smooth periodic extension of \((1-s)\sin(ys)\) from \([0,1]\), whose endpoint value is zero. For \(0<x\le2\pi\), the omitted pairs with \(b=2\pi m>x\) have sum
\[
        I(x+b)+I(x-b)=-\frac{2x}{b^2-x^2}
               -\frac{2(x^2+b^2)\sin x}{(b^2-x^2)^2}.
\]
This is strictly negative when \(x\le\pi\). For \(\pi\le x\le2\pi\) and \(b\ge4\pi\) it is again strictly negative, since \(x(b^2-x^2)/(b^2+x^2)\ge3\pi/5>1\). Thus (4) holds for \(0<x\le2\pi\) whenever \(M\ge1\); the case \(M=0\) follows from \(I(x)>0\). For \(y=x+2\pi l\), \(0<x\le2\pi\) and integer \(l\ge0\), shifting a block right by one removes a nonpositive term and adds a positive term while \(l<M\). For \(l\ge M\) each argument is positive. This proves (4) on the entire positive axis. The uniform mixture proves \(\Im T_{a,k}(y)>0\) and hence \(\Im L_k(X)>0\).

## A uniform upper bound

Write \(P(s)=[1-4a s(1-s)]^k\), \(w(s)=(1-s)P(s)\), and \(p=P(1/2)\). On the left half \(P\) is decreasing and convex, so \(g=-w'\) is nonnegative decreasing. For such a \(g\), the lower bound \(\sin h/h\ge-1/\pi\) for \(h\ge0\), integrated against the positive layer weights of initial intervals, gives
\[
       \int_0^{1/2}g(s)\cos(ys)\,ds\ge -\frac1\pi\int_0^{1/2}g(s)\,ds
                                       \ge-1/\pi .
\]
On the right half \(P\) is increasing and convex, and lies below its endpoint chord. Therefore
\[
 \int_{1/2}^1 |w'(s)|\,ds\le
 \int_{1/2}^1(P+(1-s)P')\,ds
   =2\int_{1/2}^1 P\,ds-p/2\le1/2 .
\]
Integration by parts now gives \(y\Im T_{a,k}(y)=1+\int_0^1w'(s)\cos(ys)\,ds\le3/2+1/\pi\). Formula (3) gives the upper bound in (1).

## All selections at every sufficiently large fixed deficit

For each fixed \(k\), (1) verifies the three hypotheses of the [finite-density transfer](fixed-cardinality-bessel.md) for every frequency. It supplies \(d_k\) and an eventual rank floor for the four actual signs at every \(d\ge d_k\). The [joint discrete cardinality theorem](binomial-terminal-cardinality.md) supplies the same signs for every \(d>k\ge K_0\). Choose \(d_*\) above all the finitely many \(d_k\) for \(k<K_0\). At each fixed \(d\ge d_*\), take the maximum of the finite rank floors for \(k=0,\ldots,d-1\). Selecting at least \(d\) full columns leaves the terminal interval unconstrained, giving the unrestricted multiplier one. Summing over all selections yields the stated physical-board theorem with unrestricted multiplicities at both long heights.
