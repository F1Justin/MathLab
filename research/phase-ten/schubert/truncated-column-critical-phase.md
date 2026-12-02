# Which ordinary Jacobi critical point fails first when the second column is truncated?

Take two ordinary columns of heights \(1\le H\le K<n\), without short decorations, and constant weights \(W,b\) on the two columns. Suppose \(H=o(n)\), \(K/n\to\beta\in(0,1]\), and \(WH^3/n^2\to\infty\). The first column may for instance have weight \(n^3\). Let \(b_*\) be the first \(b\ge0\) at which the ordinary Jacobi critical-point interlacer ceases to be strict. With \(D_H=5(2H+1)/3+3=(10H+14)/3\), one has
\[
 \frac{8n^2 b_*}{D_H}\longrightarrow B(\beta),\qquad
 B(\beta)=\min_{l:\,J_l(\beta)>0}\frac{c_l^2}{J_l(\beta)},\qquad
 J_l(\beta)=\int_0^{\beta c_l}g'(s)\frac{g(c_l-s)}{g(c_l)}\,ds,        \tag{1}
\]
where \(g(s)=2J_1(s)/s\) and \(c_l=j_{2,l}\). The set in (1) is nonempty, and the minimum is positive and attained among finitely many indices. At full limiting height \(B(1)=c_1^2/3\). For \(0<\beta<1\), the admissible high-index denominators tend to one.

There is a unique \(\beta_0\in(1-j_{1,1}/c_1,1)\) such that \(J_1(\beta_0)=0\), writing \(J_l(\beta)\) for the integral in (1). For every \(0<\beta<\beta_0\) the two outermost ordinary critical points keep the correct sign for **all** second weights at all sufficiently large ranks, whereas a more interior point loses its sign at the finite weight (1). For \(\beta>\beta_0\) the outer pair itself has a finite switching weight, with the \(l=1\) asymptotic in (1). The location of the first switch can therefore depend on which portion of the taller column is present.

In fact as \(\beta\downarrow0\),
\[
 \beta^2 B(\beta)\ \longrightarrow\
 \inf_{\substack{s>0\\I(s)>0}}\frac{s^2}{I(s)},\qquad
 I(s)=\int_0^s g'(t)\cos t\,dt.                                        \tag{2}
\]
The infimum is positive and attained. Every minimizing index in (1) has order \(1/\beta\). This is the successive limit, first \(n\to\infty\) at a fixed height fraction, then \(\beta\downarrow0\). The tests measure strict interlacing with the ordinary critical points. The physical polynomials may retain simple negative roots after a switch.

## The switch on each fixed spectral branch

Fix \(l\) and put \(c=c_l,\gamma=g(c_l)\ne0\). At the corresponding positive critical point \(x\), \(n\arccos x\to c\). Use the [uniform short-cut expansion](strong-column-interlacer-threshold.md), which only requires \(g'(c)=0\). More explicitly, for \(F_i=A_n-A_iA_{n-i}\) and every \(i\le H\),
\[
 F_i=\frac{c^2\gamma}{8n^2}(5i^2+3i)+o(i^2/n^2),\qquad
 \frac{n}{i}(A_iA_{k-i}-A_k)=-cg'(ck/n)+o(1)\quad(i<k\le K).
\]
All remainders here are uniform over the stated cut positions. Multiplying the second relation by \(A_{n-k}\) and summing now only through \(K\) gives
\[
 \sum_{k=i+1}^{K}(A_iA_{k-i}-A_k)A_{n-k}
          =i[-\gamma J_l(\beta)+o(1)] .
\]
The Riemann sums converge uniformly since \(H/n\to0\). Let \(\langle\cdot\rangle\) be the uniform average over \(i\le H\). The value at the node, divided by \(HW\), is \(P+bQ\). Its exact expression is (5) in the [full-height case](strong-column-interlacer-threshold.md) with upper endpoint \(K\) in both \(k\) sums and \(K-i\) in place of \(n-1-i\). It follows that
\[
 P=\frac{\gamma c^2}{8n^2}\langle i\rangle D_H(1+o(1)),\qquad
 Q=\langle i\rangle[-\gamma J_l(\beta)+o(1)] .
\]
Indeed the term with neither column is \(O(1/(HW))=o(H^2/n^2)\) and the sole second-column terms cost \(O(n/(HW))=o(H)\) by the imposed strength assumption. Also \(K\langle|F_i|\rangle=O(H^2/n)=o(H)\). Thus at \(b=tD_H/(8n^2)\), bounded \(t\ge0\), its sign relative to \(A_n\) is determined to leading order by \(c_l^2-tJ_l(\beta)\). If \(J_l(\beta)<0\) the intercept and slope have the same strict sign for all large \(n\).

## No missing switches at moving spectral indices

If \(n\sin\phi\to\infty\) at ordinary critical points, the [strong-column perturbation estimate](distance-weighted-strong-column.md) applies with total weak activity \(T=K b/(1+b)=O(H/n)\) for bounded \(t\). At half the first-column positions \(s_i=\min(1,i\sin\phi)\ge\tfrac12\min(1,H\sin\phi)\). Each compatible second-column partition sum lies between one and two for large \(n\). Consequently the ratio of the weighted second and first moments of \(s_i\) is at least \(\min(1,H\sin\phi)/8\). This dominates the perturbation as \(T/\min(1,H\sin\phi)\to0\). All such nodes retain their strict signs. The [bounded-index compactness argument](strong-column-interlacer-threshold.md) identifies any remaining subsequential node with a fixed \(c_l\) after reflection and taking a subsequence.

For \(0<\beta<1\) set \(f_c(t)=g(c-t)/g(c)\) at each \(c=c_l\). On \(0\le t\le\beta c\) it solves
\[
 f_c''+f_c=\frac3{c-t}f_c',\qquad f_c(0)=1,\quad f_c'(0)=0.
\]
The energy \(E=f_c^2+(f_c')^2\) satisfies \(E'\le6E/(c-t)\), so \(|f_c|,|f_c'|\le(1-\beta)^{-3}\). On every fixed compact interval \(f_c\to\cos\) by the integral equation for this ODE. The envelope \(|g'(t)|=O((1+t)^{-3/2})\) follows from the [Bessel energy bounds](arbitrary-exceptional-height.md). Dominated convergence gives
\[
 J_l(\beta)\to\int_0^\infty g'(t)\cos t\,dt=1 .
\]
For the last equality the Laplace transform of \(g'\) is \(p\,2(\sqrt{p^2+1}-p)-1\); let \(p\to-i\) from the right and take the real part, justified by absolute integrability. At \(\beta=1\), the convolution identity \(g'*g=-4g''-g\) gives \(J_l(1)=3\) for all \(l\). These observations establish the assertions on the minimum in (1).

At any \(t<B(\beta)\) all fixed and moving nodes preserve strict signs for all sufficiently large \(n\), by the two preceding compactness alternatives. At \(t>B(\beta)\) a fixed minimizing node has the wrong sign for all large \(n\). At zero all critical signs are strictly correct, and their normalized values are affine in \(b\). Their common positivity interval, starting at zero, ends at the first sign switch and cannot restart. This proves (1). At the first derivative zero \(g'<0\) on \((0,c_1)\), \(\gamma<0\), and \(g(c_1-s)\) crosses once from negative to positive at \(c_1-j_{1,1}\). Therefore \(J_1\) starts by strictly decreasing, then strictly increases to 3, proving the asserted unique geometric threshold. In particular for every fixed number of outer nodes there is a sufficiently small height fraction where all those nodes have \(J_l<0\).

## The index selected at small height fraction

For \(0<\beta\le1/2\) the energy bound gives \(|f_c|,|f_c'|\le8\) on the whole integral, so \(J_l(\beta)\le8\|g'\|_1\). For \(0<\beta c_l\le1/16\) one has \(f_c>0\) there by its initial value and derivative bound. As \(g'<0\) near zero, these nodes have \(J_l<0\). Whenever \(\beta\to0,\ \beta c_l\to s>0\) bounded, \(c_l\to\infty\) and the compact ODE convergence gives \(J_l(\beta)\to I(s)\). The scaled roots \(\beta c_l\) approach any prescribed \(s>0\): consecutive sufficiently high zeros of \(\sqrt{t}J_2(t)\) have gaps between \(\pi\) and \(\sqrt2\pi\) by Sturm comparison of its potential \(1-15/(4t^2)\) with \(1\) and \(1/2\).

Since \(I(s)\to1\) at infinity and \(I(s)<0\) near zero, there is some finite trial \(s\) with positive denominator. Approximating each such trial by scaled roots gives the upper bound in (2). For any minimizing index the upper bound and \(|J_l|\le8\|g'\|_1\) bound \(\beta c_l\) above, while \(J_l>0\) bounds it below by \(1/16\). Any convergent subsequence then has \(I(s)>0\), since the numerator is bounded away from zero and the minimizing ratios are bounded. Its limit ratio is \(s^2/I(s)\). Compactness gives the lower bound in (2), attainment, and convergence of the minimizing scaled indices to the set of minimizers in the sense of distance. The Sturm gap bounds also give \(l\asymp1/\beta\).

The same constant and optimizing frequencies also govern the simultaneous limit at finite Jacobi rank for every sequence with \(H=o(K), K=o(n), K\to\infty\). [Joint small-height theorem](joint-critical-height-scale.md).
