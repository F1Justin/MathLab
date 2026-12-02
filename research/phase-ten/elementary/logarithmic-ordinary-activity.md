# A logarithmic gain in the ordinary insertion range

Fix \(j\ge4\) and put \(r=j-1\). There are \(c_j>0\) and \(n_j\) such that
\[
 n\ge n_j,\quad r\le e\le c_j n,\quad 0<\eta\le1,\quad
 \eta(e+1)^r\le c_j n^{r-1}\log n
 \quad\Longrightarrow\quad U_{n-r,e-r,\eta}\prec U_{n,e,\eta}.         \tag{1}
\]
The roots are simple and negative, with strictly positive upper-root velocities. In particular, at full activity threshold four permits \(e\le c n^{2/3}(\log n)^{1/3}\) for all sufficiently large \(n\). The logarithmic factor comes from an explicit growing disk for the finite amplitude and the polynomial size of the ordinary saddle curvatures.

Failure for every choice of constants would give a sequence \(n\to\infty\), \(e=o(n)\), and first-loss activities \(\eta\) with \(k_n=\eta(e+1)^r/n^{r-1}=o(\log n)\). A first loss forces a common negative root. The [bounded ordinary activity theorem](bounded-ordinary-activity.md) excludes bounded \(k_n\) along a subsequence, so assume \(k_n\to\infty\). Then \(e\ge n^{\alpha}\) eventually for a fixed \(0<\alpha<(r-1)/r\), since \(\eta\le1\). The exterior proof remains valid for arbitrary \(e=o(n)\). Pass to a subsequence with physical \(u=-t\le Cn\). We use the same exact scalar amplitude \(M\), \(H=wM'/M\), ordinary contours and first-loss reduction as in the bounded theorem. [Exterior proof and its precise range](../verification/recentered-tags-review.md)

## Quantitative exponential approximation

Let \(c_k=k![w^k]M\). The exact formula is
\[
 c_k=\frac{(e)_{\underline{rk}}}{((e)_{\underline r})^k}
                           \frac{n^{rk}}{(n)_{\underline{rk}}}.
\]
Take \(k\le\lfloor\sqrt e\rfloor\). For large \(e\), all these indices are in the support; expanding the logarithms of the factorial products, where all fractional decrements are at most \(r/\sqrt e\), gives \(|\log c_k|\le C_j k^2/e\). Thus \(|c_k-1|\le C'_j k^2/e\) on this range. For all \(k\), including beyond the support, \(0\le c_k\le\exp(rk)\) by the factorial geometric-mean bound. If \(A_n=o(\log n)\), these estimates give on \(|w|\le A_n+3\)
\[
 |M(w)-e^w|\le \frac{C_j}{e}
        (1+|w|)^2e^{|w|}+\exp[-c_j\sqrt e\log e],                      \tag{2}
\]
The small indices sum the exponential second moment, and for the tail use \(k!\ge(k/\exp(1))^k\), \(A_n=o(\log n)\) and \(e\ge n^\alpha\). Multiplication by \(e^{-w}\) therefore bounds \(|M(w)e^{-w}-1|\) by \(n^{-\alpha+o(1)}\). On the smaller disk the analytic logarithm \(\log M=w+E_n(w)\) exists, and \(E_n\) and its first three derivatives are \(O(n^{-\alpha/2})\) by Cauchy across margins of fixed width. In particular \(H'=1+o(1)\) uniformly and \(\Im H(w)=\Im w\,(1+o(1))\), also for arbitrarily small imaginary parts.

At an ordinary Gaussian radius \(R\) or the Airy fold radius, \(\beta=\eta\binom er(1+u)R^r/n^r=O_{j,C}(k_n)=o(\log n)\). All analytically used values of \(v=z/R\) are in a fixed disk. Choose \(A_n=C'_{j,C}(1+k_n)\) in (2), enlarging the fixed constant to cover that disk and its derivative neighborhoods. The following bounds apply uniformly also at every smaller activity along the path. Write \(B(v)=M(-\beta v^r)\).

## The ordinary circular saddles

For the upper ordinary saddle \(z_+=Re^{iq}\), set \(b_+=B(e^{iq})\), \(w_+=-\beta e^{irq}\), \(y=\Im z_+\). Use the two coefficient insertions
\[
 B(v)/|b_+|,\qquad
 W(v)=\frac{B(v)}{|b_+|}\frac{H(-\beta v^r)-\Re H(w_+)}{\beta\sin(rq)}.
 \tag{3}
\]
Their values at the upper saddle are a complex number of modulus one and \(-i(1+o(1))\) times that number. Their values at the lower saddle are conjugates. Globally \(|B(v)/b_+|\le\exp(C\beta+o(1))=n^{o(1)}\). Since \(H(0)=0\) and \(H'\) is bounded, the centered numerator in (3) has size \(O(\beta)\), and each of its \(z\)-derivatives of first order is \(O(\beta/R)\). Differentiation of the prefactor costs \(O(n^{o(1)}\beta/R)\). Thus the global size of \(W\) is \(n^{o(1)}/\sin(rq)\), and its local arclength derivative on a bounded-radius neighborhood of a saddle is at most \(n^{o(1)}/[R\sin(rq)]\). These estimates retain the factor \(\beta\) for very small activities.

On fixed compact circular radii bounded away from zero the angular curvature has size \(\asymp n\), the third derivative is \(O(n)\) and separated arcs lose \(cn\). The ordinary Gaussian error at a bounded saddle value, and the mean variation from that value for (3), are \(n^{-1/2+o(1)}\) by Gaussian first and third absolute moments. On growing circular radii use the source's real part \(b=\Re z_+\) and parameter \(\Lambda=ue^b\asymp(n-h(b))/b\), where \(h(z)=zS'(z)\). Let \(s\) solve \(h(s)=n\), so \(s\asymp n^{1/r}\). This contour covers \(P\le b\le s-M_0\) with large fixed \(P,M_0\) and \(n-h(b)\ge M_0 h'(b)\). If \(b\le s/2\), each monomial of \(h(b)\) is at most half its value at \(s\), so \(h(b)\le n/2\) and \(\Lambda\gg n/s\). If \(s/2\le b\le s-M_0\), then \(\Lambda\gg h'(b)/b\gg n^{(r-2)/r}\). Thus the curvature parameter is at least \(c n^{(r-2)/r}\) uniformly across this growing interval. The saddle has \(|y-\pi|\le1/2\) and \(R\sin(rq)\asymp_j y\). On the fixed arclength windows the real curvature is at most \(-c\Lambda\), third derivatives are \(O(\Lambda)\), and the inserted mean variation is \(O(n^{o(1)}/\sqrt\Lambda)=o(1)\). Outside the windows the source gives loss at least \(c\sqrt\Lambda\), absorbing the polynomial arc length, \(1/\sin(rq)\), and the factor \(n^{o(1)}\). This justifies both conjugate peak formulas with error \(o(1)\). [Compact and growing circular Gaussian estimates](../../../papers/editions/large-blocks/large-blocks.tex)

## The moving fold and the Airy window

The remaining Gaussian branch has \(R\asymp s\asymp n^{1/r}\), bounded \(y\), and \(L=h'(s)/s\asymp n^{(r-2)/r}\). Its central vertical or tilted arc has bounded arclength. On bounded neighborhoods of either saddle,
\[
 \log B(z/R)-\log B(z_+/R)=O(\beta|z-z_+|/R)
\]
at the upper saddle, with the conjugate estimate below. This follows by differentiation of the analytic logarithm in (2). Hence on these bounded portions \(|B/b_+|\) is uniformly bounded, with derivative \(O(\beta/R)=o(1)\). The centered numerator divided by \(\beta\sin(rq)\) has local size \(O(1+|z-z_+|/y)\) and derivative \(O(1/y)\). The product \(W\) thus has local derivative \(O(1/y)\), with constants independent of the increasing activity scale. On separated portions outside a bounded neighborhood of the positive real fold the scalar loss is \(cL\) or larger. The global factor \(n^{o(1)}R/y\) is absorbed there, since \(Ly^3\) is bounded below on the Gaussian side of the fixed cutoff. Bounded-height connectors with the same loss are covered as well. In the portion close to the pair of saddles, including the tail between them, the actual upper-to-saddle difference is bounded by \(C|z-z_+|/y\). The ordinary tilted-contour Gaussian proof now gives a simultaneous error \(O((Ly^3)^{-1/2})+o(1)\), with an absolute constant depending only on the fixed contour choices and \(j,C\). On the branch with \(y\) bounded away from zero the error is \(o(1)\). Choose the fixed Airy rank large enough for the errors to be below \(1/4\). Two components of a complex number of modulus one cannot both vanish within these errors. This rules out a common root on all the ordinary Gaussian contours. [Tilted local arcs and separated losses](../../../papers/editions/large-blocks/large-blocks.tex)

Finally at the real fold \(a\asymp s\) use the two Airy insertions of the bounded theorem, now dividing both by the positive \(M(-\beta)\). On \(|z-a|\le Y\) for fixed \(Y\), the scalar ratio is bounded by \(\exp(C\beta |z-a|/a)=1+o(1)\). On the Airy disk \(z=a+d w\) the second insertion divided by \(\beta d/a\) tends locally uniformly to \(-r w\), since \(H'(-\beta)=1+o(1)\). On the bounded-height vertical arc it has majorant \(C(1+|\Im z|/d)\) before multiplication by the integrable Airy envelope. On the rest of the contour its bound \(n^{o(1)}a/d\) is absorbed by the separated loss \(cL\). The rescaled integrals therefore tend to \(\operatorname{Ai}(-\xi)\) and \(r(d/d\xi)\operatorname{Ai}(-\xi)\), uniformly on the fixed window from the right cut through the Gaussian join. These have no common zero. At the cut \(\xi=0\) the scalar remains nonzero for the entire path, so all upper roots stay on the side containing the ordinary first Airy zero until a first loss. The bounds on this path apply from \(\eta=0\), using the scalar at the zero-activity endpoint. This finishes the ordinary exclusion and proves (1). [Airy normalization, right cut and continuity](bounded-ordinary-activity.md)
