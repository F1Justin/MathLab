# Independent review of arbitrarily many near-full flags

The [many-flags proof](../schubert/many-flags.md) establishes its near-full theorem for every **fixed** number \(m\) of long columns, with constants allowed to depend on \(m\). I checked the rook weights, the high-frequency estimates, the complete-simplex inversion, and the two-ended moment recurrence. This review is analytical.

## Counting marks

For a fixed subset of physical columns, reading from right to left gives weakly increasing heights. There is exactly one placement for each allowable increasing list of rows. Repeated heights and different weights on columns of equal height preserve this rule. For a given short mask a specified actual cut factors the excursion, and absent actual cuts retain their ordinary inclusion–exclusion sign. Thus there is no extra factorial for assigning rows to the selected columns. [Published rook convention](../../../papers/editions/schubert-jacobi/schubert.tex)

For the empty short mask the one-cut counts \(w_j\) decrease by the injection replacing \(j+1\) by \(j\) when \(j\) is absent. It is reversible for \(j<H_1\). Hence the Abel measure is nonnegative, supported on \(j\ge H_1\), with total mass \(w_1\ge\binom{H_1-1}{m-1}\). The arbitrary-cut lower bound for \(ju\to\infty\) applies even at \(j=n-1\). For \(t\ge2\) actual cuts, after dividing by the one-cut lower scale \(n^{m-1}/u^2\), the errors are \(O_m((nu)^{1-t})\) for \(r\ge1/2\) and \(O_m(n^{3/2-t})\) centrally. The large segment length is determined by the other \(t\) lengths, and summing over its at most \(t+1\) possible positions costs a fixed factor. In the central region the derivative of its reversed factor is \(O_m(1+\sum i)\) and at most one of the other envelopes loses a power. For a nonempty short mask the grouped drift is of order \(n^m\), and removing the two potentially ineligible initial rows loses \(O_m(n^{m-1})\). These comparisons use a positive fixed lower bound on \(H_1/n\).

Under \(n\theta\to c>0\) and all \(H_i/n\to1\), the first masked segment and node denominator have the limits already proved in the [free-second-height analysis](../../phase-nine/schubert/one-small-double.md). These are uniform in the segment lengths, with \(g'(c)\ne0\). For \(h\) actual cut positions, sum over all choices of their indices among the \(m\) ordered marks. After fixing the actual positions this leaves the full ordered simplex of the \(m-h\) unused points. The total volume is \(c^{m-h}/(m-h)!\). Collisions and the omitted boundary of almost-full flags have vanishing volume. This explains the factor \(e^{cz}\) and the absence of a further binomial multiplicity.

## Inversion at the two endpoints

With \(g(t)=2J_1(t)/t\), \(\widehat g^2=4-4p\widehat g\) gives \(g*g=-4g'\). Consequently \(\mathcal G=e^{cz}g(c)+4z\mathcal D\), and the first term vanishes at the node. The Laplace transform of \(e^{-cz}\mathcal G\) is \((p+z+\widehat g/4)^{-1}\). In its inverse the term of order zero in \(e^{-s\widehat g/4}\) contributes \(e^{-cz}\), including the stated constant 1 after multiplication by \(e^{cz}\). For the other terms the convolution power is \(g^{*k}(t)=2^k kJ_k(t)/t\), obtained by differentiation of the transformed Bessel power with respect to \(p\).

More explicitly, set \(t=c-s\). The Taylor series of \(v^{-1/2}J_1(\sqrt v)\) at \(v=t^2\) gives
\[
 \sum_{l\ge0}\frac{(-s/2)^l}{l!}J_{l+1}(t)
        =\frac{t}{\sqrt{t^2+ts}}J_1(\sqrt{t^2+ts}).
\]
The inverse integrand is this sum times \(-s/(2t)\), hence exactly \(-s g(\sqrt{ct})/4\). The apparent division at \(t=0\) is removable by the Bessel series. The estimate \(|g^{*k}(t)|\le t^{k-1}/(k-1)!\) justifies the series exchanges at large positive Laplace parameter and on compact \(c\)-intervals. This checks the kernel and both endpoint factors in the displayed identity (1) of the proof.

## The node selects a positive decreasing moment solution

From \((s^2\phi')'=-\alpha s\phi\), multiplication by \(s^{j-1}\) and two integrations by parts give \(\alpha M_j=-\phi'(1)-j(j-1)M_{j-1}\) for \(j\ge1\). At 1 this uses \(\phi(1)=0\). At zero the boundary terms vanish by regularity. The moments bound \(b_j=O_c((j+1)^{-1})\), sufficient for \(E_j=(b_j-p_j)/T_j\to0\) at each fixed node.

In detail \(q_j=2j/[\alpha(1+t_j)(1+t_{j+1})]\). Dividing successive \(Q_j=q_j/T_j\) and clearing positive factors gives the sign of
\[
                \alpha^2-\alpha(j-1)-j(j+1)(j-1)^2 .
\]
It decreases strictly for \(j\ge2\), forcing a single maximum or one adjacent pair of equal maxima. On the increasing part the forward alternating sum for \(E_j\) is strictly positive by pairing. Beyond the maximum the boundary at infinity gives the positive backward alternating sum \(Q_{j+1}-Q_{j+2}+\cdots\). A plateau's first index is covered from the left and its second from the right. The same reasoning includes a maximum at the initial index, where \(E_1=Q_1>0\). Hence \(b_j>p_j>0\) and \(b_j-b_{j+1}=(1+t_{j+1})(b_j-p_j)>0\).

Finally, at order \(h\ge1\) the kernel integral is \(-c^{h+2}(M_h-M_{h+1})/(4h!)\). With \(\phi'(1)=c g'(c)/2\) this gives \(c^{h+1}(b_h-b_{h+1})/(2h!)\) for the node-normalized coefficient. The shift by one through \(4z\mathcal D\) supplies the nonempty-mask coefficients. Compactness needs positivity only at the one node along a chosen bounded-frequency subsequence, and there are finitely many subsets of a fixed family of \(m\) columns. It therefore gives the stated \(N_m,\eta_m\) and does not require a positive margin uniform in \(m\).
