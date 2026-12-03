# Strict marked interlacing through a polynomial ordinary insertion

For every fixed \(j\ge4\), put \(r=j-1\). There exist \(c_j>0,n_j\) such that
\[
 n\ge n_j,\quad r\le e\le c_j n,\quad 0<\eta\le1,\quad
 \eta(e+1)^r\le c_j n^{r-1+1/r}
 \quad\Longrightarrow\quad U_{n-r,e-r,\eta}\prec U_{n,e,\eta}.          \tag{1}
\]
Both rows have simple negative roots and each upper root has strictly positive velocity. At full activity the exponent of \(n\) in the permitted number of labels is \(1-1/r+1/r^2\). In particular threshold four covers \(e\le c n^{7/9}\). The constants are existential and depend only on the fixed threshold.

In a sequence contradicting (1) for every choice of constants, \(n\to\infty,\ e=o(n)\), and a first loss has \(k_n=\eta(e+1)^r/n^{r-1}=o(n^{1/r})\). Bounded \(k_n\) is already covered, so pass to \(k_n\to\infty\). Since \(\eta\le1\), \(e\ge c n^{(r-1)/r}\), and in particular \(k_n=o(e)\) and \(k_n=o(\sqrt n)\). A common negative root at first loss is necessary. The exterior result covers \(u/n\to\infty\) for \(u=-t\) under just \(e=o(n)\). Thus take \(u/n\le C\) on a subsequence. We use the scalar amplitude \(M\) and logarithmic derivative \(H=wM'/M\) of the [bounded ordinary theorem](bounded-ordinary-activity.md), with \(a_1=\binom er\). [Exterior coverage and first loss](../verification/recentered-tags-review.md)

## A growing zero-free disk from the exact Gamma expectation

Write \(J_e(y)=\prod_i(1+b_i y)\) and \(c_i=b_i/a_1\), so \(c_i>0\), \(\sum c_i=1\), \(\max c_i\le C_j/e\) by vertex deletion. Put \(J(w)=J_e(w/a_1)\). If \(T\) has Gamma shape \(n+1\) and scale one, its exact moments give
\[
                  M(w)=\mathbb E J\big(w(n/T)^r\big).                   \tag{2}
\]
For any \(1\le W=o(\min(e,\sqrt n))\), on \(|w|\le 3W\) one has
\[
                M(w)/J(w)=1+O_j(W/\sqrt n)+O_j(e^{-cn}).               \tag{3}
\]
Indeed \(J\) is zero-free on \(|w|\le 3\cdot 2^r W\) and \(|(\log J)'|\le2\) there by its linear factors. On \(T\ge n/2\), the difference of the two logarithms in the ratio is bounded by \(C_j W|T/n-1|\). The Gamma second moment gives \(\mathbb E|T/n-1|^2=O(1/n)\), and the Gamma moment-generating function bounds \(\mathbb E e^{2C_j W|T/n-1|}\) uniformly because \(W=o(\sqrt n)\). Hence the mean absolute difference of the ratio from one on that event is \(O_j(W/\sqrt n)\). For \(T<n/2\) expand the finite polynomial. In each power \(k\), tilting by \((n/T)^{rk}\) shifts the shape to \(n-rk+1\ge n-e+1\) and multiplies the mass by \(n^{rk}(n-rk)!/n!\le\exp(O_j((e+1)^2/n))\). Its lower-tail probability is \(O(e^{-c'n})\). Here \(e=o(n)\), \(J(|w|)\le e^{|w|}\) and \(|J(w)|\ge e^{-2|w|}\), so the exceptional part after division is still \(O(e^{-cn})\). [Factor bound and Gamma estimates](diverging-density-tags.md)

On \(|w|\le W\) differentiate the small analytic logarithm of (3) by Cauchy using the margin of width \(W\). Since
\[
 (\log J)'=\sum_i\frac{c_i}{1+c_iw},\qquad
 (wJ'/J)'=\sum_i\frac{c_i}{(1+c_iw)^2},
\]
we obtain uniformly
\[
 (\log M)'=1+O_j(W/e+n^{-1/2}),\qquad
 H'=1+O_j(W/e+n^{-1/2}).                                                \tag{4}
\]
In the second estimate the additional second derivative is multiplied by \(w\), costing at most \(W\). Consequently \(H(0)=0\), \(|H(w)|\le2|w|\), and \(\Im H(w)=\Im w(1+o(1))\), by conjugation and integration along the segment from \(\bar w\) to \(w\). One may take a sufficiently large fixed multiple of \(1+k_n\) for \(W\), covering all bounded values of \(z/R\) on the ordinary contours because \(\beta=\eta a_1(1+u)R^r/n^r=O_{j,C}(k_n)\). This also covers every smaller activity along the path.

## Circular peak integrals with a growing amplitude

Let \(z_+=Re^{iq}\) be the upper ordinary saddle, \(y=\Im z_+\), \(v=z/R\), \(B(v)=M(-\beta v^r)\), \(b_+=B(e^{iq})\), \(w_+=-\beta e^{irq}\). The two normalized insertions are
\[
 \frac{B(v)}{|b_+|},\qquad
 \frac{B(v)}{|b_+|}\,\frac{H(-\beta v^r)-\Re H(w_+)}{\beta\sin(rq)}.    \tag{5}
\]
At the upper saddle these values are \(b_+/|b_+|\) and \(-i(1+o(1))b_+/|b_+|\) by (4); at the lower saddle they are conjugates. Globally the ratio of scalar amplitudes is at most \(\exp(C\beta)\), the divided multiplier is \(O(1/\sin(rq))\). For an arclength displacement of size \(l\) from the upper peak on a fixed-size window, (4) gives
\[
 |B(v)/b_+|\le e^{C\beta l/R},\qquad
 |B(v)/b_+-1|\le (C\beta l/R)e^{C\beta l/R}.
\]
The centered fraction in (5) changes by at most \(C l/[R\sin(rq)]\asymp_j C l/y\). Thus the differences of the two full normalized insertions from their peak values are bounded by \(C l(\beta/R+1/y)e^{C\beta l/R}\). These estimates depend on the true peak value and remain valid if its modulus is exponentially small.

On fixed compact circular radii away from zero, curvature is of order \(n\), the third derivative is \(O(n)\) and \(R,y\) are bounded away from zero. Under the Gaussian envelope \(e^{-cnl^2}\) the mean of the last error is \(o(1)\) because \(\beta=o(\sqrt n)\). Outside a fixed peak neighborhood the scalar loss \(cn\) absorbs the global \(\exp(C\beta)\).

On the growing circular branch put \(s>0\) such that \(h(s)=n\), \(h(z)=zS'(z)\), and \(b=\Re z_+\). Here \(s\asymp n^{1/r},\ R\asymp b,\ |y-\pi|\le1/2\),
\(P\le b\le s-M_0\) and \(\Lambda=ue^b\asymp(n-h(b))/b\), with \(n-h(b)\ge M_0 h'(b)\). The real curvature on a fixed arclength window is at least \(c\Lambda\) in magnitude and the third derivative costs \(O(\Lambda)\). The source bounds the separated-arc loss below by \(c_j\max(\Lambda/b,b^{r-2})\). Two uniform consequences are
\[
       R\sqrt\Lambda\gg_j\sqrt n,\qquad
       \max(\Lambda/b,b^{r-2})\gg_j n^{(r-2)/r}.                         \tag{6}
\]
For \(b\le s/2\), \(h(b)\le n/2\), so \(b^2\Lambda\gg bn\) and \(\Lambda/b\gg n/s^2\). For \(b\ge s/2\), \(\Lambda\gg h'(b)/b\gg b^{r-2}\), giving both inequalities. Also \(\Lambda\gg n^{(r-2)/r}\) on the whole range. Therefore the Gaussian mean of the local error in (5) tends to zero: after \(l=w/\sqrt\Lambda\), its bound is \(C |w|(\beta/(R\sqrt\Lambda)+1/(y\sqrt\Lambda))e^{C\beta |w|/(R\sqrt\Lambda)}\) against \(e^{-cw^2}\). In the scalar Gaussian approximation the cubic error with bounded center value tends to zero by the ordinary estimates. The global \(\exp(C\beta)/\sin(rq)\), the arc lengths, and reciprocal Gaussian normalization are absorbed by the separated loss in (6), since \(\beta=o(n^{1/r})\) and \(r\ge3\). These arguments give both usual two-peak formulas with additive errors \(o(1)\) in (5). [Circular saddle ranges, curvature and the separated-arc bound](../../../papers/editions/large-blocks/large-blocks.tex)

## Fold and completion

On the remaining moving vertical and tilted contours \(R\asymp n^{1/r}\) and the fold parameter is \(L\asymp n^{(r-2)/r}\). Hence \(\beta/R=o(1)\), \(\beta=o(L)\). On bounded-height portions of these contours, relative to either relevant peak \(|B/b_+|\le\exp(C\beta|z-z_+|/R)\) is uniformly bounded. The first insertion has local derivative \(O(\beta/R)=o(1)\), and the second has derivative \(O(1/y)\) on the bounded arclength neighborhood, because its centered fraction has derivative \(O(1/y)\) and modulus \(O(1+|z-z_+|/y)\). These bounds are independent of \(\beta\). The inherited tilted Gaussian mean and cubic error are \(O((Ly^3)^{-1/2})+o(1)\) until the Airy cut. On separated portions outside the bounded-height core the loss \(cL\) absorbs \(\exp(C\beta)R/y\), with \(Ly^3\) bounded below. On the Gaussian side choose a large fixed Airy rank so the errors in the two peak tests are less than \(1/4\). Their principal values are the real and imaginary components of the same number of modulus one and cannot both vanish. [Fold estimates and centered insertions](logarithmic-ordinary-activity.md)

At the bounded Airy ranks set \(R=a\) equal to the real fold radius, use its Airy length \(d\), and divide by \(M(-\beta)>0\). For bounded heights the scalar ratio is \(1+o(1)\) because \(\beta/R=o(1)\). At \(z=a+d w\), (4) shows that the centered fraction using \(H(-\beta)\), now divided by \(\beta d/a\), tends to \(-r w\) locally uniformly. On the central vertical arc it is bounded by \(C(1+|\Im z|/d)\) times the scalar amplitude ratio, which is bounded there. On the other arcs \(\exp(C\beta)a/d\) is absorbed by \(cL\). This gives the usual limits \(\operatorname{Ai}(-\xi)\) and \(r(d/d\xi)\operatorname{Ai}(-\xi)\), which never vanish together. At the right cut the scalar stays nonzero on the entire activity path because \(\operatorname{Ai}(0)>0\). As in the bounded theorem the upper row starts with no roots on the inner side of the cut; none can enter before the first loss. This exhausts the ordinary region. Continuity and the eligible-block derivative identity conclude (1). [Small-activity start, fold normalization and boundary count](bounded-ordinary-activity.md)
