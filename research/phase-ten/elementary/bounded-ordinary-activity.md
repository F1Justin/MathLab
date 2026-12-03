# Every fixed multiple of the ordinary insertion scale

Fix \(j\ge4\), put \(r=j-1\), and let \(K<\infty\) be any positive constant. There exist \(c_{j,K}>0\) and \(n_{j,K}\) such that
\[
 n\ge n_{j,K},\qquad r\le e\le c_{j,K} n,\qquad
 0<\eta\le1,\qquad \eta(e+1)^r\le K n^{r-1}
 \quad\Longrightarrow\quad U_{n-r,e-r,\eta}\prec U_{n,e,\eta}.
 \tag{1}
\]
The roots of both rows are simple and negative. Every upper root increases strictly along the indicated activity interval. Thus for any prescribed \(M<\infty\), at full activity and threshold four, every \(3\le e\le M n^{2/3}\) is covered for all sufficiently large \(n\) depending on \(M\). More generally the exponent is \((j-2)/(j-1)\). A first failure along \(0<\eta\le1\) at sublinear \(e\) would have to satisfy \(\eta(e+1)^r/n^{r-1}\to\infty\).

Suppose (1) fails for some fixed \(K\). Taking successively smaller density constants and larger starting rows gives failures with \(n\to\infty\), \(e=o(n)\). We can take \(e\to\infty\) by the fixed-tag result. At first loss along the activity path the two polynomials have a common negative root: between two colliding roots of either row there is an intervening root of the other row up to collision. The necessary small positive start is given by the finite high pencil and eventual strict ordinary interlacing. The degrees are fixed, the leading coefficients positive, and the all-singleton term ensures the constant is positive. Write the physical mark as \(t=-u<0\). If \(u/n\to\infty\) the recentered exterior proof excludes a first loss under just \(e=o(n)\), \(0<\eta\le1\). It remains, after passage to a subsequence, to treat \(u/n\le C\) for some fixed \(C\). [Finite start](finite-high-label-deletion.md) · [Exterior coverage and first-loss reduction](../verification/recentered-tags-review.md)

## Exact scalar amplitude

Write \(S(z)=\sum_{i=1}^r z^i/i!\), \(T_j=e^z-1-S\), \(a_1=\binom er\), \(m=\lfloor e/r\rfloor\). Define
\[
 M(w)=\sum_{k=0}^{m}\frac{(e)_{\underline{rk}}}{((e)_{\underline r})^k}
              \frac{n^{rk}}{(n)_{\underline{rk}}}\frac{w^k}{k!},
 \qquad H(w)=w\,M'(w)/M(w).
\]
The finite eligible-block expansion gives the exact identity
\[
 \frac{U_{n,e,\eta}(-u)}{n!}
   =[z^n]e^{S(z)-uT_j(z)} M\!\left(-\frac{\eta a_1(1+u)}{n^r}z^r\right). \tag{2}
\]
Each fixed coefficient of \(M\) tends to \(1/k!\). The first factorial quotient is at most 1. The geometric mean of the largest \(rk\) integers among \(1,\ldots,n\) is at least the geometric mean of all \(n\), which is at least \(n/\exp(1)\). Thus the coefficient is bounded by \(\exp(rk)/k!\) throughout its support. Uniformly on every fixed disk, with all fixed derivatives,
\[
                   M(w)\longrightarrow e^w,\qquad H(w)\longrightarrow w.       \tag{3}
\]
For the assertion on \(H\) use the uniform lower bound on \(|M|\) on a larger disk. In particular, for \(w\) on any fixed disk,
\[
       \Im H(w)=\Im w\,(1+o(1)).                                      \tag{4}
\]
Indeed integrate \(H'-1\) on the line segment from \(\bar w\) to \(w\) and use real coefficients. The error is uniform even if \(\Im w\) tends to zero arbitrarily rapidly.

At an ordinary saddle radius \(R\), or at the real fold radius on a bounded Airy window, put
\[
 \beta=\eta a_1(1+u)R^r/n^r,\quad v=z/R,\quad B(v)=M(-\beta v^r).
\]
The ordinary radius estimates give \((1+u)R^r=O_{j,C}(n)\) throughout the required \(0<u\le Cn\) contour ranges. Therefore \(0<\beta\le B_{j,C,K}\) and (3) applies on a common fixed disk containing the images of all the contours, where \(|v|\) is bounded. On that disk \(B\) has uniform upper and lower modulus bounds. Its derivatives in \(v\) are bounded. The actual activity derivative \(\eta\partial_\eta\) inserts \(B(v)H(-\beta v^r)\) in (2); at an actual upper zero one can subtract any real scalar multiple of \(B(v)\) from this insertion. A common zero would make both integrals vanish by \(\partial_\eta U=a_1(t-1)U_{n-r,e-r,\eta}\). [Ordinary radii and deformed contours](../../phase-nine/elementary/all-rank-anchors.md)

## Two Gaussian peaks

Let \(z_+=Re^{iq}\) be the upper ordinary saddle in the oscillating Gaussian ranges, so \(0<q<\pi/j\); let \(z_-=\bar z_+\). Put \(b_+=B(e^{iq})\), \(w_+=-\beta e^{irq}\). Alongside \(B\) use the centered amplitude
\[
 W(v)=B(v)\,\frac{H(-\beta v^r)-\Re H(w_+)}{\beta\sin(rq)}.
\]
It takes values \(-i(1+o(1))b_+\) and its conjugate at the two saddles, by (4). On a bounded neighborhood of the upper saddle it satisfies
\[
 |W(z/R)-W(z_+/R)|\le C_{j,C,K}\frac{|z-z_+|}{R\sin(rq)};
\]
the corresponding bound holds at the lower saddle and its global contour bound is \(C_{j,C,K}/\sin(rq)\). The divisions by \(\beta\) are harmless at small activities: every differentiation of \(H(-\beta v^r)\) brings a factor \(\beta\), and \(H(0)=0\). Also \(R\sin(rq)\asymp_j y=\Im z_+\) throughout the range.

For precision, the ordinary two-peak integral with the same positive peak normalization and phase \(G\) integrates \(B\) to
\(\Re(e^{iG}b_+)+E_0\), and \(W\) to \(\Re(-i e^{iG}b_+)+E_1\). These formulas follow on the actual contours: on fixed compact radii both multipliers have bounded local derivatives and the ordinary Gaussian width tends to zero. On the growing contours and their fold deformation the centered difference from the saddle value is bounded by \(C|z-z_+|/y\). Its Gaussian mean tends to zero off the fold and is \(O_{j,C,K}((Ly^3)^{-1/2})+o(1)\) up to the Airy cutoff, where \(L\) is the ordinary fold scale. The global bound is \(O_{j,C,K}(R/y)\) on the remaining arcs, absorbed by the same scalar tail estimates as for the normalized shift \(((z/R)^r-\cos(rq))/\sin(rq)\). The scalar Gaussian error on the retained arcs is multiplied by a bounded saddle value. This proves precisely these two integral formulas with \(|E_i|=o(1)\) away from the fold and \(|E_i|\le C_{j,C,K}(Ly^3)^{-1/2}+o(1)\) near it. The compact radii stay bounded away from zero since \(u/n\le C\). [Gaussian peak estimates and cutoff](../../../papers/editions/large-blocks/large-blocks.tex) · [Centered-insertion error bounds](../../phase-nine/elementary/all-rank-anchors.md)

Take the fixed Airy rank cutoff large enough that both errors are smaller than one fourth of the uniform lower bound of \(|b_+|\), and then take \(n\) large. The two displayed real parts are the two components of one complex number of modulus \(|b_+|\), so they cannot both vanish after their errors. This excludes a common zero throughout the Gaussian ranges. The phase of \(b_+\) can be large; the argument uses its actual value.

## The remaining Airy window and its right boundary

Let \(a\) be the ordinary real fold radius, \(u_*\) its physical parameter, \(\delta\) its Airy length, \(\Delta=1/(\delta T_j'(a))\). Write \(u=u_*+\xi\Delta\), \(z=a+\delta w\); \(\delta/a\to0\). The chosen cutoff is at a fixed, bounded positive value of \(\xi\), up to \(o(1)\). For \(0\le\xi\) through this cutoff use \(R=a\) in (2). The analytic amplitude gives on bounded \(w\)-sets, uniformly in allowed \(\beta\),
\[
 B(z/a)=M(-\beta)+o(1),\qquad
 B(z/a)\frac{H(-\beta(z/a)^r)-H(-\beta)}{\beta\delta/a}
       =-r M(-\beta)H'(-\beta)w+o(1).                                 \tag{5}
\]
The first formula follows from bounded derivatives. In the second use \((1+(\delta/a)w)^r=1+r(\delta/a)w+O((\delta/a)^2|w|^2)\) and uniform bounds on \(H',H''\). On the bounded-height central contour the divided amplitude is bounded by \(C(1+|\Im z|/\delta)\); on all other arcs it is \(O(a/\delta)\). These are the majorants of the ordinary centered Airy insertion. They give local uniform convergence on bounded \(\xi\)-intervals after Airy normalization: the scalar coefficient is \(M(-\beta)\operatorname{Ai}(-\xi)+o(1)\), and the second insertion in (5) gives
\[
 r M(-\beta)H'(-\beta)\,\frac{d}{d\xi}\operatorname{Ai}(-\xi)+o(1).
\]
The sign follows because the limiting exponent is \(-w^3/3-\xi w\). Both prefactors are bounded away from zero by (3). The Airy function and its derivative do not vanish together, by uniqueness for its second-order differential equation. Hence a common actual zero in this bounded window is impossible. [Airy contour, domination and the first-moment integral](../../phase-nine/elementary/all-rank-anchors.md)

At the right cut \(u=u_*\), \(\operatorname{Ai}(0)>0\). The scalar formula therefore keeps the upper row nonzero there for the entire activity path, uniformly including \(\eta=0\). At the ordinary start all its roots have \(u>u_*\), since the closest ordinary root has first Airy coordinate tending to the first positive Airy zero. At sufficiently small positive activity the bounded roots of the upper row remain on that side and all emerging roots start at \(u\to\infty\). Continuity before a first loss then leaves the interval \(0\le u<u_*\) without an upper root; fixed degree and the nonzero cut preserve this count up to the first loss. This exhausts the ordinary region and proves (1). At any simple upper root, the strictly interlacing lower value has the sign of the physical upper derivative, giving the claimed positive root velocity by the eligible-block identity.
