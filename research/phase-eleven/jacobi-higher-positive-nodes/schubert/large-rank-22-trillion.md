# Two weighted long columns at every rank from \(2.25\cdot10^{13}\)

**Theorem.** Let \(n\ge22{,}500{,}000{,}000{,}000\), \(1\le H\le K<n\), and \(p,q\ge0\). For arbitrary independent finite nonnegative column weights, the Schubert board \(1^p,2^q,H,K\) has exactly \(n\) simple negative \(Z\)-roots. Every present mixed group has its strict outward sign at every positive Jacobi node. The theorem also applies at every \(n>K\) if \(K\) is at least this threshold.

The [previous unrestricted-height cutoff](../../../phase-ten/schubert/normalized-edge-slack.md) was \(4\cdot10^{22}\). We use the angular subdivision from the [uniform node cutoff](large-node-index.md) and the [outer node cutoff](outer-node-index.md), then sharpen the weighted transfer at the remaining angles.

## The small-angle domain

Put \(r=\cos\theta\), \(u=\sin\theta\), \(X=H\theta\), and \(Y=K\theta\), and write \(c\) for the positive \(J_1\)-zero of the same index. The [matching comparison](../../../phase-ten/schubert/paired-edge-cutoff.md) gives \(n\theta<c<(n+3/2)\theta\). The central signs, the cases covered by the two cutoff theorems, and the [first twelve positive nodes](enlarged-domain.md) are available. Every remaining node at the stated ranks has \(r>63/64\), \(n\sin\theta<900\), and \(c<906\). Indeed the band \(1/2<r\le63/64\) has \(u>0.176\), so \(n\sin\theta>2650\). In the outer band, \(\theta<0.18\) gives
\[
 c<900/(1-0.18^2/6)+1.5(0.18)<906 .
\]
If \(c<160\), then \(\theta<7.2\cdot10^{-12}\). If \(160\le c<906\), then \(\theta<5\cdot10^{-11}\). We use the [first half-wave](../../../phase-ten/schubert/true-first-half-wave.md) for \(Y<1/3\). In the other cases \(Y\le c\), and both the old weighted state estimates and the lattice comparison apply.

## Weighted errors

Write \(g(t)=2J_1(t)/t\), \(q(t)=-g(c-t)/g'(c)\),
\[
 w(t)=(1+t)^{-3/2},\qquad p_c(t)=c^{3/2}w(c-t).
\]
The Bessel estimates in the [paired-edge transfer](../../../phase-ten/schubert/paired-edge-cutoff.md) give the sharper weighted envelopes
\[
 |g|\le4w,\qquad |g'|\le6w,\qquad |g''|\le12w .
\tag{1}
\]
For \(t\ge2\) use the unweighted envelope constants \(2,3,2+9/t\) times \(t^{-3/2}\). For \(t\le2\), use the semicircle derivative bounds \(3/8,1/4\). To get the ordinary envelope first use \(|g|\le1\) up to \(3/2\). Between \(3/2\) and \(2\) the alternating series gives \(0<g(t)\le1-t^2/8+t^4/192\), a decreasing polynomial bound.

Let \(d_n=D_{n,1}/u\) and \(\widehat q_j=-A_{n-j}/d_n\). Use \(|g'(c)|^{-1}\le c^{3/2}\) and the previous [weighted state bounds](../../../phase-ten/schubert/weighted-edge-transfer.md#forward-and-reverse-entries-with-matching-weights). In particular, \(|d_n-g'(c)|\le130\theta w(c)\), the reflected numerator error is at most \(55\theta w(c-j\theta)\), and the ordinary and normalized marked forward errors are at most \(30\theta w\) and \(100\theta w\). Subtracting the reverse fractions and retaining \(|g|\le4w\) gives
\[
 |\widehat q_j-q(j\theta)|\le580\theta p_c(j\theta),\qquad
 |\widehat q_j|\le5p_c(j\theta).
\tag{2}
\]
In fact the relative denominator loss is at most \(130\theta\), and \((55+4\cdot130)/(1-130\theta)<580\). Also \(|A_j|\le5w(j\theta)\), \(|q|\le4p_c\), and \(|q'|\le6p_c\).

The two continuum integrands are
\[
\begin{split}
e_0(s,t)&=g(s)q(s)+[g(t)-g(s)g(t-s)]q(t),\\
e_1(s,t)&=1+g'(s)q(s)+[g'(t)-g'(s)g(t-s)]q(t).
\end{split}
\]
Write \(E_i(X,Y)\) for their integral over \(0\le s\le X,\ s\le t\le Y\). At each sampled pair the two single product errors have coefficients below \(4000\) times \(\theta w(s)p_c(s)\) and \(\theta w(t)p_c(t)\). This uses \(100(5)+6(580)=3980\). The triple error coefficient is below \(18000\) times \(\theta w(s)w(t-s)p_c(t)\), by \(100(5)(5)+6(30)(5)+6(4)(580)=17320\). These bounds apply to empty and to each raw marked mask. The marked drift has adverse error at most \(2u^2\).

Each partial derivative of either integrand has modulus at most \(340 W(s,t)\), where \(W\) is the sum of those three weights. The largest separate coefficient is \(12(4)(4)+6(6)(4)=336\) for the first variable of the triple. On each mesh rectangle the supremum of a weight is at most \(1.001\) times its value at the sampled upper endpoints. In the scaled lattice sum the two single weights together cost at most \(24Y\), and the triple at most \(8.5Y\), by the [weighted rectangle estimates](../../../phase-ten/schubert/normalized-edge-slack.md#uniform-and-local-transfer-losses). The same diagonal, missing initial-row and drift allowances cost at most \(4000\theta Y\). Thus the total downward error is below
\[
 \theta Y[4000(24)+18000(8.5)+680(1.001)(24+8.5)+4000]
 <280000\,\theta Y .
\tag{3}
\]
For a local comparison the three weights are each at most one, because \(w(s)w(t-s)\le w(t)\) and \(w(t)p_c(t)\le1\). The triangle area is at most \(XY\), the diagonal loss at most \(650 X\theta\le1950 XY\theta\), and the omitted marked rows cost at most \(2600Y\theta\). This gives local downward errors at most \(40000\theta XY\) for empty and \(40000\theta XY+2600\theta Y\) for each marked mask.

## The first few rows

For \(X\le1/5000\), compare individual normalized pairs with \(L'(t)=1+g'(t)q(t)\), \(t=k\theta\). The [paired origin envelope](../../../phase-ten/schubert/interior-triangle.md#a-strip-at-every-node) gives \(|q(t)g^{(a)}(t-\beta)|\le16\) for \(0\le\beta\le X\), \(t\ge X\), and \(0\le a\le2\). We only need it for \(\beta\le s=j\theta<t\), where the cited proof gives the same bound.

For the empty pair divided by \(j\), its early term \(A_j V_j/(rj)\) differs from one by at most \(10X\), by the [short reverse recurrence](../../../phase-ten/schubert/effective-double-height.md). The late coefficient \((A_k-A_j A_{k-j})/(ju)\) is the average of consecutive differences divided by \(u\), plus \((1-A_j)A_{k-j}/(ju)\). Each consecutive difference differs from \(g'(\ell\theta)\) by at most \(120\theta w(t-s)\), by the first-mask estimate and \((1-r)/u\le\theta\). Also \(|1-A_j|/(ju)\le X\) and \(w(t-s)\le1.001w(t)\). The late coefficient therefore has modulus below \(7w(t)\), so replacing the reverse factor by \(q(t)\) costs at most \(4060\theta\). Moving the averaged derivative to \(g'(t)\) costs at most \(16X\) by the paired origin envelope. The extra \(1-A_j\) contribution costs at most \(17X\), since \(|A_{k-j}q(t)|\le16+30(4)(1.001)\theta<17\). The remaining consecutive-difference error costs at most \(120(4)(1.001)\theta\). Together the downward error is below \(50X+5000\theta\).

For a raw marked pair divided by its multiplicity, its early factor is at most \(X/4\) and its reverse companion is at most \(5+25(1.001)\), by (2). The late single and drift cost less than \(4000\theta+5\theta\), so the same downward bound works. In both cases \(L(Y)>Y/8\) by the [Bessel prefix theorem](../../../phase-nine/schubert/large-rank-theorem.md), \(|L'|\le17\), and \(|L''|\le100\) by (1). The right-end sum from \(j+1\) therefore satisfies
\[
 \theta\sum_{k=j+1}^{K}L'(k\theta)\ge Y/8-17X-100Y\theta>0.11Y
\]
for \(Y\ge1/3\). The pair errors above cost less than \(0.011Y\) in this sum. Each admitted row is positive. This includes the extra first-mask-only row of the one-short group.

## Completing the transfer

Take \(X\ge1/5000\). For \(c<160\) the nodes still in question are among indices 13 through 50. At each of those nodes let \(h=1/m\) be the archived mesh size, \(S=2^{20}\), and \(M_0,M_1\) its two minimum vertex slacks. For \(X\ge h\), the [integer triangle comparison](../../../phase-ten/schubert/normalized-edge-slack.md#the-actual-numerical-slack-and-the-first-cell) gives \(E_i\ge M_i/(24m^3 S)\). For \(1/256\le X\le h\) its first diagonal and nonnegative suffix give
\[
 E_0\ge \frac{M_0}{4S}\frac{hX^2}{6},\qquad
 E_1\ge\frac{M_1}{12mS}\frac{hX}{2}.
\]
Here \(Y\ge1/3>h\). The [archived panel counts](../../../phase-ten/verification/all-bessel-triangles.json) bound \(c\) above by the number of panels divided by \(m\). Using the actual slack at each of the 38 nodes gives \(E_i>2.03\cdot10^{-6}Y\) for \(X\ge h\), and the respective bounds \(E_0>5.08\cdot10^{-7}XY\), \(E_1>3.9\cdot10^{-4}XY\) on \(1/256\le X\le h\). For \(1/5000\le X\le1/256\) use the [all-node origin bounds](../../../phase-ten/schubert/interior-triangle.md#a-strip-at-every-node) \(E_0>X^2Y/32,\ E_1>XY/16\). All these lower bounds exceed (3) or its local form with \(\theta\le7.2\cdot10^{-12}\).

For \(c\ge160\), the previous estimates give \(E_1\ge0.0025XY\) and \(E_0\ge Y/3000\) for \(X\ge1\). For \(X\le1\) retain the stronger estimate \(E_0\ge X^2Y/50\). In the forward half the explicit [derivative estimates](../../../phase-ten/schubert/normalized-edge-slack.md#uniform-derivative-margins-for-cge160) yield \(\partial_Y E_0\ge0.07 X^2\). Through \(Y=14\) integrate the lower integrand \(0.14s\) in \(s\). Above 14 the lower derivative coefficient is \(35/96-3(3+1/4)/(2(14-1)^{3/2})>0.07\). Integrate first on the diagonal and then along the second cut, giving \(E_0\ge(0.07/3)X^2Y\). In the reflected half \(Y\ge80\), the earlier bound \([35(Y-X)/96-15]X^2\) is greater than \(X^2Y/50\).

For \(X\ge1/8\), both normalized margins per \(Y\) exceed or equal \(1/3200\), which dominates (3). On \(1/5000\le X\le1/8\) use the local error, with \(\theta\le5\cdot10^{-11}\). Combining the raw masks in their allowed rows gives the physical groups. Finally the inherited short-column and single-column signs, parity and the endpoint signs give the alternating-node count of \(n\) simple negative roots. The scalar comparisons use only rational arithmetic apart from the previously certified slacks. [Verifier](check_large_rank_cutoff.py)
