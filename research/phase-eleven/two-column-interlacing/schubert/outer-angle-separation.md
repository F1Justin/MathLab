# An explicit upper angular bound for adjacent two-column Schubert rows

**Theorem.** There is an absolute integer \(N\) such that, for \(n\ge N\), a pair of adjacent two-column Schubert rows cannot have a common real zero with \(n\theta\ge192\), where \(\theta=\arccos |(1+t)/(1-t)|\). This holds for all heights \(1\le H\le K<n\), each admissible appended row, and finite nonnegative selected-column-set weights shared by the two ranks.

The existing [localization theorem](../../angular-localization/schubert/mixed-extreme-interlacing.md) gives an unspecified upper endpoint. The proof here bounds the limiting Bessel vectors for every \(T=n\theta\ge192\) by the same type of separating functional at all heights. A small directed certificate covers a fixed free-oscillator triangle independently of \(T\).

## Physical cut lengths and the functional

Put \(g(x)=2J_1(x)/x\), \(g(0)=1\), \(W(x)=(g(x),g'(x))\), and let \(T\ge192\). Write \(a=g(T), b=g'(T)\), \(\beta=3/(2T)\) and \(\Omega=a^2+2\beta ab+b^2\). Use the linear functional with row vector
\[
 \lambda=\Omega^{-1}(a+(2\beta+2)b,\ b-2a),\qquad
 q(s)=\lambda W(T-s).
\]
By the Bessel equation \(g''+3g'/x+g=0\), one has \(q(0)=1,\ q'(0)=-2\). The pair of limiting row values is expressed in the coordinates of the [endpoint certificate](../../first-edge-separation/schubert/first-edge-separation.md) with the second component divided by \(T\). After changing the cut coordinates to physical lengths, the empty, singleton and pair components become \(1\), \(A(s)\) and \(P(s,t)\) under this functional, where
\[
 A(s)=1-g(s)q(s),\qquad
 C(s,t)=g(t)-g(s)g(t-s),\qquad
 P(s,t)=A(s)-C(s,t)q(t).
\]
The singleton is integrated over \(0\le s\le X\), and the pair over \(0\le s\le X,\ s\le t\le Y\), where \(0<X\le Y\le T\). We will use \(m(s)=\min(s,1)\) to retain a lower bound at a vanishing first height.

## Norm and convolution bounds

For \(f(x)=x^{3/2}g(x)\) the equation is \(f''+V f=0\), \(V=1-3/(4x^2)\). On \(x\ge1\), \(E=f'^2+V f^2\) increases and \(E/V\) decreases, by differentiation. Both converge to \(8/\pi\) by the first-order Bessel asymptotic. In particular \(\|W(x)\|\le1.6(1+3/(2x))V(x)^{-1/2}x^{-3/2}\). Also \(\|W\|\le1\) from \((g^2+g'^2)'=-6g'^2/x\). Parseval in \(e^{ix\sin u}\), using \(xg=2J_1(x)\) and \(xg'=-2J_2(x)\), gives \(x\|W(x)\|\le\sqrt2\). [Bessel asymptotic](https://dlmf.nist.gov/10.17) · [Energy comparisons](../../../phase-ten/schubert/fifty-interior-nodes.md)

These estimates imply the following numerical inequalities, all used as upper bounds.
\[
\begin{array}{c|c}
\text{Quantity}&\text{Bound}\\ \hline
 |g(x)| & 2x^{-3/2}\ (x>0),\quad 1.63x^{-3/2}\ (x\ge5)\\
 \|W(x)\| & 3x^{-3/2}\ (x>0),\quad 1.66x^{-3/2}\ (x\ge48)\\
 |g'(x)| & 1.9x^{-3/2}\ (x\ge9)\\
 \int_0^\infty |g| &4.1\\
 \int_0^\infty \|W\| &5.2\\
 T^{-3/2}\|\lambda\| &1.45
\end{array}
\]
For the global bound on \(g\), use \(|g|\le1\) through \(2^{2/3}\), and \(1.6/\sqrt{V(x)}<2\) beyond it. For the global bound on \(W\), use \(\sqrt2/x\) up to \(9/2\) and the energy bound beyond it. To bound \(\int|g|\), use \(0\le g(x)\le1-x^2/8+x^4/192\) up to 3 by the alternating series, and \(1.68x^{-3/2}\) afterwards. To bound \(\int\|W\|\), integrate \(\min(1,\sqrt2/x)\) up to 4 and then \(1.6(1+3/8)V(4)^{-1/2}x^{-3/2}\). For \(T\ge192\), the lower bound \(E(T)\ge(8/\pi)V(T)\) and the transform \(f'=T^{3/2}(g'+\beta g)\) give \(\|W(T)\|\ge1.58T^{-3/2}\). Use \(\Omega\ge(1-\beta)\|W(T)\|^2\) and the numerator bound \((\sqrt5+2\beta)\|W(T)\|\) in \(\lambda\).

Write \(I_F(L)=\int_0^{L/2}|F(x)|(1-x/L)^{-3/2}dx\), where \(F\) stands for \(g\) or for the scalar \(\|W\|\). The excess over the unweighted half-line integral is at most \(2\sqrt2\,c_F/\sqrt L\), using \(|F(x)|\le c_Fx^{-3/2}\) and the identity
\[
 \int_0^{1/2} v^{-3/2}[(1-v)^{-3/2}-1]\,dv=2\sqrt2.
\]
For \(L\ge96\) the bounds on these two weighted integrals are \(4.68,6.07\), and for \(L\ge192\) they are \(4.51,5.82\). Split a convolution at \(L/2\), bounding the longer factor by \(1.66x^{-3/2}\). It follows for \(96\le L\le T\) and \(h=g,g'\) that
\[
 \int_0^L |h(x)|\,|\lambda W(L-x)|\,dx
 \le
 \begin{cases}
 26(T/L)^{3/2},&h=g,\\
 30(T/L)^{3/2},&h=g'.
 \end{cases}                                                       \tag{1}
\]
At \(L=T\) the first bound improves to 25, and the part of that integral with \(x\ge T/2\) is below 15. In fact the latter uses just \(1.45\cdot1.66 I_{\|W\|}(T)\). These estimates do not require that \(g(T)\) vanish.

## Before the midpoint

Let \(\psi(s)=\cos s-2\sin s\). We first control the comparison with this free oscillator at short cuts:
\[
                 |q(s)-\psi(s)|\le 6s/T,\qquad 0\le s\le10.           \tag{2}
\]
To see this put \(M_x=\left(\begin{smallmatrix}1&0\\3/(2x)&1\end{smallmatrix}\right)\) and \(\gamma(s)=(T/(T-s))^{3/2}\). The vector \((f,f')\) carries backwards from \(T\) to \(T-s\) by a free rotation through \(s\), with an operator error at most \(e^\eta-1\le2\eta\), \(\eta=3s/[4T(T-s)]\). This follows by variation of constants for the potential \(3/(4x^2)\). Replace \(M_{T-s}^{-1}\) by \(M_T^{-1}\) in the rotation with error at most \(3s/[2T(T-s)]\). The cosine coefficient of the resulting scalar comparison is one, and its sine coefficient is \(-2-\beta+\beta^2\lambda_2 a\). Indeed the derivative of \(M_T^{-1}\operatorname{Rot}(s)M_T W(T)\) at zero is \(-W'(T)-\beta W(T)+\beta^2(0,a)\). Consequently \(q(s)/\gamma(s)\) differs from \(\psi(s)\) by at most
\[
 \frac{1.53}{T}|\sin s|+\frac{8s}{T(T-s)}.
\]
Here \(\| (f(T),f'(T))\|\le1.601\), \(|\lambda_2a|<2.35\) and \(T-s\ge182\). With \((\gamma-1)/(s/T)<1.72\), \(\gamma<1.09\) and \(|\psi|\le\sqrt5\), this proves (2).

The semicircle covariance bound is
\[
 |C(s,t)|\le\sqrt{1-g(s)^2}\sqrt{1-g(t-s)^2}\le\min(1,s/2).
\]
The first inequality uses Cauchy–Schwarz for the centered complex exponentials. The second uses \(1-g(s)\le s^2/8\). When \(s\le1\), the alternating series give
\[
 \frac{1-g(s)\psi(s)}s
 \ge 2+\frac{25}{48}s-\frac7{12}s^2\ge \frac{31}{16}.
\]
Here \(1-g(s)\ge s^2/8-s^4/192\), \(g(s)\ge1-s^2/8\), \(1-\cos s\ge s^2/2-s^4/24\), and \(\sin s\ge s-s^3/6\). Thus the free pair expression is at least \((31/16-\sqrt5/2)s\) for \(s\le1\). For \(1\le s\le t\le10\) it exceeds \(0.9\) by the [directed interval checker](check_rotating_limit.py). That checker evaluates \(g\) at rational midpoints using interval Bessel values and extends each value by the semicircle bound \(|g'|\le1/2\). The trigonometric factors are evaluated on the full intervals. Applying (2) to both terms gives strict positivity for the actual \(P(s,t)\) through \(t=10\), with a positive lower bound times \(m(s)\). In particular, by taking \(t=s\), (2) and \(s|g(s)|\le\sqrt2\) give \(A(s)\ge(3/4)m(s)\) through \(s=10\).

For \(10\le t\le T/2\), \(|q(t)|\le1.45\cdot1.66\,\gamma(t)\). The functions \(t(1-t/T)\) and \((t-1)(1-t/T)\) are increasing there, with lower bounds 9 and 8. Thus for \(10\le s\le T/2\) the single correction \(|g(s)q(s)|\) is below \(1/4\), giving \(A(s)\ge(3/4)m(s)\) on the whole first half. When \(s\ge1\), split the product \(g(s)g(t-s)\) by its longer argument to obtain
\[
 |C(s,t)|\le1.63(1+2^{3/2})t^{-3/2},\qquad |C(s,t)q(t)|<3/4.
\]
When \(s\le1\), telescope the difference \(g(t)-g(t-s)\) and use \(1-g(s)\le s^2/8\) to get
\[
 |C(s,t)|\le(1.9+1.63/8)s(t-1)^{-3/2},\qquad
 |C(s,t)q(t)|<(3/4)s .
\]
All these comparisons have fixed slack after division by \(m(s)\). They give the pair sign whenever \(Y\le T/2\).

## Integrating through the reflected end

If a singleton height exceeds \(T/2\), the bound 25 after (1) gives \(\int_0^X A(s)ds\ge X-25>0\). For pairs take \(Y\ge T/2\).

If \(X\le16\), apply (1) at \(L=T-u\) for \(0\le u\le s\). Then \((T/(T-u))^{3/2}\le(12/11)^{3/2}<1.14\). When \(s\le1\), use
\[
 C(s,t)=s\int_0^1 g'(t-sv)\,dv+(1-g(s))g(t-s);
\]
when \(s\ge1\), bound the two defining terms of \(C\) separately. In the first case \(\int_s^Y|C(s,t)q(t)|dt\le1.14(30+26/8)s\). In the second it is at most \(25+1.14\cdot26<55\). Both are at most \(55m(s)\). Meanwhile \((Y-s)A(s)\ge60m(s)\) since \(Y\ge96\). Integration gives at least \(5\int_0^X m(s)ds\).

If \(X\ge16\), denote \(\int_0^X(Y-s)m(s)ds\) by \(M\). It is at least \(Y(X/2-1/2)\), by \(X\le Y\). The integrated pair contribution has lower bound
\[
 \frac34 M-15(Y-T/2)\mathbf1_{X>T/2}
         -25X-118-150\mathbf1_{X>T/2}.                              \tag{3}
\]
For the first term use \(A(s)\ge3m(s)/4\) at \(s\le T/2\), and at larger \(s\) pay for the single correction with the one-sided integral bound 15 and the weight \(Y-s\le Y-T/2\). The \(g(t)q(t)\) part costs at most \(25X\). In the triple term with \(s\le T/2\), (1) gives cost at most \(26 I_g(T)<118\). With \(s>T/2\), use \(|g(s)|<1.66s^{-3/2}\) and integrate the other two segment lengths \(t-s,T-t\) as independent nonnegative variables. This costs at most \(1.45\cdot1.66\cdot2^{3/2}\cdot4.1\cdot5.2<150\).

For \(X\le T/2\), the first term of (3) is at least \(33.75X\), while \(25X+118\le32.375X\). For \(X>T/2\), use \(Y-T/2\le Y/2\), \(X\ge96\), and \(Y\ge96\). The first two terms of (3) together are at least \(28.125X\), and the costs are at most \((25+268/96)X<28.125X\). The strict lower bounds in all reflected cases persist after normalization by \(M\). They also suffice for columns of vanishing height proportion, since \(m(s)\ge s/T\).

## Returning to finite rank

The preceding functional separates all limiting active groups at each \(T\ge192\), including the continuous boundary limits for a vanishing height. The [uniform divided-difference transfer](../../first-edge-separation/schubert/first-edge-separation.md#transfer-to-every-height) applies at any fixed bounded \(T\). If common roots with \(n\theta\ge192\) occurred along unbounded ranks, the earlier upper localization would give a subsequence with \(n\theta\) tending to a finite \(T\ge192\). The limiting group vectors have a common strict separator and their convex hull excludes zero, a contradiction.
