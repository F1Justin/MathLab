# A full fixed-cutoff window for bounded exponents

**Theorem.** Fix \(j\ge4\) and \(A_0>0\). Write
\[
 X_\lambda(z)=\sum_{m=1}^{j-1}\lambda^{m-1}z^m/m!,\qquad
 U_j(z)=\sum_{m\ge0}j!z^m/(j+m)!,
 \qquad P_n(x)=[z^n](1-X_\lambda(z)-xz^jU_j(\lambda z))^{-a}.
\]
There is \(n_0(j,A_0)\) such that for every \(n\ge n_0\),
\(1\le k\le j,\ 0<a\le A_0,\ 0\le\lambda\le1\), the two rows
\(P_n,P_{n+k}\) have simple negative roots and strictly interlace.
At equal degree the earlier row has the leftmost root, and at a
degree jump the later row has the leftmost root.

The parameters vary independently. The ordered case \(a=\lambda=1\)
is covered by [Schubr's fixed-cutoff theorem](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks).
We prove a common inner-root geometry for the full interval of
tail scales. The fixed-cutoff exterior argument and the small-scale
rod window then suffice.

## Geometry of the negative ray

For \(0<\lambda\le1\), use \(w=\lambda z,\ c=1+\lambda\), and put
\[
 Y(w)=\sum_{m\ge j} w^m/m!=w^j U_j(w)/j!,\qquad
 G(w)=\frac{e^w-c}{Y(w)} .
\]
At \(x=-b,\ b\ge0\), the denominator multiplied by \(\lambda\)
is \(c-e^w+dY(w)\), with \(d=1+bj!\lambda^{1-j}\ge1\).
Define \(R\in(0,1)\) by \(e^R(1-R/4)=c\). This is possible since
the left side increases from 1 to \(3e/4>2\).

We first prove the following circle comparison. For \(0<r\le R\),
\[
 |G(re^{i\phi})|>|G(re^{i\theta})|
 \quad\text{if}\quad 0\le\theta\le\pi/4,\quad\theta<\phi\le\pi .
 \tag{1}
\]
Moreover the angular derivative of \(|G|\) is strictly positive
on \(0<\theta\le\pi/4\).

For the numerator set \(y=\sin\theta,\ t=\cos\theta\).
The angular derivative of \(|e^{r e^{i\theta}}-c|^2\) has the sign of
\[
 c F_r(\theta)-1,\qquad
 F_r(\theta)=e^{-rt}\frac{\sin(\theta+ry)}y
            =1-\int_0^r e^{-st}\frac{\sin(sy)}y\,ds .
\]
The identity follows by differentiation in \(r\). The integrand
increases strictly in \(\theta\in(0,\pi)\) for \(0<s\le1\).
Its logarithmic derivative is
\(sy-(t/y)(1-sy\cot(sy))>0\), using
\(0\le1-v\cot v\le v^2/2\) for \(0<v\le1\).
Thus the squared modulus first increases and can then only decrease.
On \(0<\theta\le\pi/4\),
\[
 F_r(\theta)>1-r^2/2\ge1-r/2\ge 1/c .
\]
Indeed \(c\ge e^r(1-r/4)\) and
\(e^r(1-r/4)(1-r/2)\ge1\) by log concavity and the endpoint values
on \([0,1]\).

It remains to compare the endpoints \(\pi/4,\pi\). Set
\(q=1/\sqrt2,\ A=e^{qr},\ B=e^{-r}\). The strict inequality
\(|A e^{iqr}-c|<c-B\) is equivalent to
\[
               \frac{A+B}{2c}+\frac{1-\cos(qr)}{1-B/A}<1 .
\]
By convexity on \(0\le r\le1\), use
\(e^{-(1-q)r}\le1-r/4,\ e^{-2r}\le1-6r/7\)
in the first term. It is at most
\(1-(17/28)r/(2-r/2)\). The second is at most
\(r^2/4+3r/20\) since \(1/(1-e^{-v})\le1+1/v\).
Now \((r/4+3/20)(2-r/2)\le3/5<17/28\).

For the denominator, \(U_j(w)=j\int_0^1(1-s)^{j-1}e^{sw}\,ds\)
has positive real part on the disk and positive imaginary part on
its upper half. In particular it never vanishes there. Its modulus strictly
decreases in \(\theta\) on \((0,\pi)\). To see this, put
\(u_m=j!r^m/(j+m)!,\ a_h=\sum_{m\ge0}u_m u_{m+h}\).
The derivative of the squared modulus equals
\(-2\sum_{h\ge1}h a_h\sin(h\theta)\).
For \(h\ge2\), \(a_h/a_1\le(1/6)(1/7)^{h-2}\), and
\[
 \sum_{h\ge2}h^2(1/6)(1/7)^{h-2}=77/81<1.
\]
Apply \(|\sin(h\theta)|\le h\sin\theta\). This finishes (1).

## The fold and its continuation

On \((\log c,R]\) the logarithmic derivative of \(G(r)\) in
\(\log r\) is the difference of
\[
 m(r)=\frac{r e^r}{e^r-c},\qquad \ell(r)=\frac{rY'(r)}{Y(r)} .
\]
The first decreases strictly from infinity to 4, since
\(c(1+r)\ge e^r(1-r/4)(1+r)>e^r\). The second exceeds \(j\)
and increases strictly, its logarithmic-radius derivative being a
positive variance. Thus there is a single strictly quadratic maximum
at \(r_*\in(\log c,R)\), of value \(d_*>1\). Indeed
\(G(R)=e^R R/(4Y(R))\ge j!/(4R^{j-1})>1\).

For \(1\le d<d_*\) the solution in \((\log c,r_*)\) is the unique
least-modulus zero. At \(d=1\) this follows by the triangle inequality
for the positive short polynomial. Along the increasing branch no
other zero can match its modulus by (1). At \(d_*\) the sole
least-modulus zero is double. Immediately above \(d_*\) it splits
into a simple conjugate pair, with upper member in the region
\[
                     0<|w|<R,\qquad 0<\arg w<\pi/j .               \tag{2}
\]

The upper branch cannot leave (2). The real boundary is excluded
by the maximum and the angular boundary by the opposite imaginary
signs of \(e^w-c\) and \(Y(w)\). On the outer boundary \(r=R\)
we claim
\[
                 \arg(e^{r e^{i\theta}}-c)<4\theta
                      \qquad(0<\theta<\pi/4).                       \tag{3}
\]
In fact for \(V=(e^{r e^{i\theta}}-c)/(r e^r)\),
\[
       \Re V\ge1/4-\theta^2,\qquad \theta/2\le\Im V\le\theta .
\]
For the real part use \(1-e^{-v}\cos u\le v+u^2/2\) with
\(v=r(1-\cos\theta),\ u=r\sin\theta\). For the imaginary lower
bound use \(e^{-v}\ge1-v\ge1/\sqrt2\) and
\(\sin t/t\ge1-t^2/6\) for both sine ratios.
If \(0<\theta<\pi/8\), then
\(\theta\cot(4\theta)\le1/4-4\theta^2/3\). This follows by
differentiating \((1-t^2/3)\sin t-t\cos t\) on \([0,\pi/2]\).
If \(\pi/8\le\theta<\pi/4\), then
\(-\cot(4\theta)\ge4\theta-\pi/2\), and
\(\theta^2-\pi\theta/4+1/4>0\).
In either case \(\Re V>\Im V\cot(4\theta)\), proving (3).
But the phase \(j\theta+\arg U_j(w)\) of \(Y(w)\) lies strictly
between \(4\theta\) and \(3\pi/2\) for \(0<\theta<\pi/j\), so the
two phases cannot agree there.

Equation (1) with its strict derivative prevents both a nonsimple
zero in (2) and a distinct nonconjugate competitor of equal modulus.
The origin cannot be a limit for bounded \(d\), since \(c>1\).
Compactness, continuation and the argument principle now give for
every \(d>d_*\) exactly the conjugate pair as nearest zeros.

## Excluding a common negative mark

For \(\lambda\) sufficiently close to zero, uniformly for
\(0<a\le A_0\), all rows already have strict windows by the
[rod exponent theorem](../../../phase-ten/ordered/rod-exponent-strip.md).
It therefore suffices to consider
\(\lambda\in[\lambda_0,1]\) for a fixed \(\lambda_0>0\).
Suppose that common negative marks occur along \(n\to\infty\),
and take subsequences with \(a,\lambda\) convergent, \(k\) fixed,
and \(b\to b_*\in[0,\infty]\).

For \(b_*<\infty\) the geometry just proved gives one simple
positive nearest zero or a nearest cluster of two zeros counted
with multiplicities, with a fixed gap in modulus to all others
at the limit. Enclose this set in a slightly larger circle with
the same count along the sequence. In the two-root case the zeros
are either real positive or conjugate with angles bounded strictly
below \(\pi/j\). Apply the [bounded-exponent contour argument](gamma-poles.md)
in \(v=\log w\), replacing \(N,h\) there by \(n,k\), and \(D(v)\)
by the new denominator evaluated at \(e^v\). The change of scale
of each coefficient is positive. To detail the hypotheses, the outer
vertical pieces now have bounded length \(2\pi\) and uniform distance
from zeros. The one or two factors \(v_i-v\) leave analytic cofactors
bounded with their reciprocals on the required horizontal paths by
the same compactness argument. The shift \(k\) is bounded, so the
scaled difference multiplier still converges to \(-s\) and its
variation on a separated detour is \(O_j(|s|/n)\). In the separated
conjugate case \(\sin(k\theta)/k\ge c_*\theta\) on the compact
angular range at hand for some \(c_*>0\) depending on the limiting parameters of this subsequence. Thus the same Hankel
formulas (3)–(5) and the beta differential equation exclude a
common zero, including when \(a\to0\).

For \(b_*=\infty\) and \(\lim a>0\), the
[fixed-cutoff exterior window](../../../phase-ten/ordered/exterior-interlacing-window.md)
applies directly with shape parameter \(\kappa=\lambda\) and mark
\(-bj!\lambda^{1-j}\). The old exterior scale is \(u_{\rm old}=\lambda b^{-1/j}\), so \(g_{\rm old} u_{\rm old}=(1+\lambda/(j+1))b^{-1/j}\). Its compact positive ranges include this
subsequence. If \(a\to0\), use the vanishing-exponent extension in
[the small-shape proof](../../../phase-ten/ordered/small-shape-all-fixed-cutoffs.md#the-unbounded-negative-marking).
For clarity, after putting \(u=b^{-1/j}\) the denominator is
\(1-X_\lambda(uz)+z^j U_j(\lambda uz)\). The \(j\) simple branches
start at \(\omega^j=-1\) and satisfy
\[
 \zeta_\omega=\omega(1-g\omega u/j+O(u^2)),\qquad
                 g=1+\lambda/(j+1).
\]
All these estimates and the separation are uniform on the present
compact interval. In the exterior slit expansion subtract 1 from
the generating function and from each singular model, leaving
positive-degree coefficients unchanged. On the outer arcs this
gives \(O(a)\), while after subtraction of the constant and linear
terms of the analytic local multiplier the singular remainder
has the extra factor \(O(a|1-z/\zeta_\omega|^2)\). Hence the
normalized two-term expansion (4) of the exterior window remains
uniform by \((a)_n/n!\asymp a n^{a-1}\). At bounded \(nu\) the
disjoint simple exponential sections exclude the shifts below
\(j\), and the normalized sum (5) there gives the nonzero scaled
derivative at shift \(j\). If \(nu\to\infty\) the nearest pair
dominates. At shift \(j\), the sum of the normalized rows cancels
all other branches to \(O(u e^{-\epsilon nu})\), since
\(1+(|\zeta_+|/\zeta_\omega)^j=O(u)\) for every branch. The
remaining \(O(1/n)=o(u)\) cannot cancel the principal sine, of
order \(u\). For smaller shifts the sine stays bounded away from
zero. This exhausts the possibilities.

For each sufficiently large row pair start at \(\lambda=0\)
with its strict rod order and increase \(\lambda\) at fixed \(a\).
The degrees and positive leading and constant coefficients persist.
At a first failure of strict interlacing a common negative root is
forced, since any two merging roots of one row enclose a root of
the other. The preceding exclusion proves the theorem.
