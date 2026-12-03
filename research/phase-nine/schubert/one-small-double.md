# One small proportional cut and a completely free second cut

**Theorem.** There are absolute constants \(L\in\mathbb N\) and \(0<\epsilon<1\) such that, for every integer \(n\), every pair of integers \(L\le H\le\epsilon n,\ H\le K<n\), all integers \(p,q\ge0\), and all finite nonnegative column weights, the board \(1^p,2^q,H,K\) has \(n\) simple negative \(Z\)-zeros. The second height can range up to \(n-1\), independently of the first. The constants are existential.

Use the [mixed inclusion–exclusion identity](two-flag-theorem.md) and the [all-ratios double-small theorem](double-proportional.md). If the assertion failed, after taking a subsequence one would have \(H\to\infty, H/n\to0\), a failing positive node, and \(K/n\to k_0\in[0,1]\). The case \(k_0=0\) is already covered by the double-small theorem. Hence \(k_0>0\), and in particular \(H/K\to0\). Single-column and short-column groups have their established signs. Write \(r=\cos\theta, u=\sin\theta, \nu=nu\), \(V_j=A_{n-j}/A_{n-1}\), \(S_j=\sum_{i=1}^j A_iV_i/r\).

## Central spectrum

Suppose \(0<r\le1/2\). For all large \(n\), \(H\le n/4\). The [orthonormal prefix estimate (1)](double-proportional.md) gives \(u^2 S_H=2+o(1)\). It also bounds \(S_K=O(1)\) when \(K\le n/2\). Above the midpoint use the exact reflection \(S_K=S_{n-1}-S_{n-1-K}\), since \(A_j V_j=A_{n-j}V_{n-j}\). Here
\[
 S_{n-1}=4n(n+1)/[(n+3)(n+4)u^2]
\]
follows from the coefficient of \(A(v)^2\) and two steps of the Jacobi recurrence. Thus \(S_K=O(1)\) at every cutoff. The empty group has single-cut sum \((K-H-1)S_H+H S_K\). For a triple numerator at \(k>n/2\) put \(l=n-k\) and use the exact product \(A_j A_l V_{l+j}\), where \(l+j\le3n/4\). The reverse factor is bounded with derivative \(O(l+j+1)\) on this interval. Either one forward factor or the reverse one is odd. Integrating its derivative from zero, using \(|A_i|=O((1+i)^{-3/2}), |A'_i|=O((1+i)^{-1/2})\), bounds the sum of absolute divided products by \(O(\sqrt H+\sqrt n)\). For example the derivative on the reverse factor gives the summable product of the two forward envelopes times \(l+j+1\). Before the midpoint the corresponding previous bound is \(O(\sqrt n)\). The empty quotient therefore satisfies \(u^2 Q^{(2)}_{\varnothing}/K\to2\).

For a nonempty original mask \(S\) the same triple estimate applies, replacing \(A_j\) by \(D_{j,S}\), which has the same parity and the same two envelopes. The first single-cut corrections cost \(O(K\sqrt H)\); the remaining single-cut corrections cost \(O(H\sqrt n)\), using the two half-sums of [the Jacobi prefix proof](large-rank-theorem.md). The positive grouped constant drift is of order \(HK\), since omitting at most two initial first cuts costs \(O(K)\). Both errors are \(o(HK)\).

## Upper spectrum with growing frequency

Now \(r\ge1/2,\ \nu\to\infty\), so \(Ku\to\infty\). The raw reverse transfer gives \(|V_i|\le C/u\) for \(i\le3n/4+2\). The associated states also give \(|V_{i+1}-V_i|\le C\) there: the exact difference is \((1+3/(n-i))(rV_i-V_{i-1})+(r-1)V_i\) and \((1-r)/u\le1\). Throughout, \(C\) is absolute. The Jacobi summability estimates \(\sum_{m\ge0}|A_m|\le C/u\), \(\sum |D_{m,S}|\le C\) now give
\[
 \sum_{m<n}|D_{m,S}V_m|\le C/u,\qquad
 \sum_{j<k\le K}|A_{k-j}V_k|\le C/u^2\quad (1\le j\le H),\qquad
 |S_K|\le C/u^2.                                                        \tag{1}
\]
In the middle sum only \(k\) is summed at a fixed \(j\). For the first bound, after \(m=n/2\) use the exact identities \(D_{m,S}V_m=A_{n-m}W_{n-m}\), whose mask parentheses are uniformly \(O(1)\) by the state argument in the Jacobi prefix proof. For the middle bound use the forward estimates through \(n/2\); beyond it write \(A_{k-j}V_k=A_l V_{l+j}\), \(l=n-k\), and sum \(|A_l|\). The last bound follows by reflecting \(A_kV_k\) itself.

First consider the empty group. When \(Hu\to X\in(0,\infty)\), the free-state formula at the short cut gives \(u^2 S_H\to G(X)>0\) with \(G(X)=\int_0^X g(t)\sin t\,dt\), \(g(t)=2J_1(t)/t\). When \(Hu\to\infty\), the orthonormal prefix estimate gives \(u^2S_H\to2\). In either case (1) bounds the triple sum by \(C/u^3\), since \(\sum|A_j|\le C/u\). After scaling by \(u^2/K\) this tends to zero; the term \(H S_K\) is negligible as well. Thus the group is positive.

When \(Hu\to0\), \(A_jV_j/r=j(1+o(1))\) uniformly through \(H\). For the other part of the empty pair we have, uniformly in \(j\le H\),
\[
 \sum_{j<k\le K}|(A_k-A_j A_{k-j})V_k|\le C(j/u+j^2).
\]
Indeed for \(k\le n/2\), telescope \(A_k-A_{k-j}\) using \(A_m-A_{m-1}=D_{m,1}+(r-1)A_{m-1}\); each difference occurs at most \(j\) times in the sum of absolute bounds. For \(k>n/2\) the product of this difference with \(V_k\) equals \(A_l(V_l-V_{l+j})\), bounded by \(Cj|A_l|\). Finally \(|1-A_j|\le j(j+3)(1-r)/4\), so (1) handles its contribution. The first pair term sums to \((1+o(1))K H(H+1)/2\). The displayed total error is negligible because \(Ku\to\infty\) and \(H/K\to0\).

For the nonempty groups let \(c_S=-F_{n,S}/(rA_{n-1})\); for the original masks it takes the values \(1,\alpha b,1+\alpha y\). The first-cut sum is \(\sum_{s<j\le H}(K-j)(c_S+D_{j,S}V_j/r)\), where \(s=\max S\). At \(Hu\to\infty\), its grouped constant contribution is of order \(HK\), and the summed absolute correction is \(O(K/u)=o(HK)\) by (1). At bounded \(Hu\), we have \(r\to1\) and the raw transfer gives \(u|V_j|\le1+o(1)\) through \(H\). The bounds \(|D_{j,1}|\le3u/7,\ |D_{j,2}|\le(6/7+u/4)u,\ |D_{j,12}|\le(3/7+u/4)u\) and \(c_S\to1,2,1\) make every present first-cut factor at least \(1/2\) for large \(n\). The second single-cut corrections cost \(O(H/u)\) by (1). The triple terms cost \(O(H/u)\) too: use the middle bound there and \(\sum_{j\le H}|D_{j,S}|\le C H u\). Both are negligible relative to \(HK\).

## Bounded-frequency nodes and a macroscopic second height

Along the remaining subsequence \(\nu\) stays bounded. The same-index Sturm comparison gives \(n\theta\to c\) after extraction, with \(c>0\) a genuine zero of \(J_1\). The semicircle formulas uniformly yield \(A_i=g(i\theta)+o(1),\ D_{i,1}/u=g'(i\theta)+o(1)\) through degree \(n\). Since \(R=rA_{n-1}=-D_{n,1}\),
\[
 \frac{uV_k}{r}=-\frac{g(c-k\theta)}{g'(c)}+o(1),\qquad 0\le k\le n.
\]
Here \(Hu\to0\). For every empty pair, divide its normalized value by \(j\). The first term is \(A_jV_j/(rj)=1+o(1)\). Uniformly over \(j\le H,\ j<k\le K\),
\[
 \frac{A_k-A_j A_{k-j}}{ju}=g'(k\theta)+o(1).
\]
Telescope \(A_k-A_{k-j}\) as above. The variation of \(g'\) over these \(j\) consecutive sites is \(O(H\theta)=o(1)\), and \(|1-A_j|/(ju)=O(Hu+u)=o(1)\). Thus the empty pair divided by \(j\) has the uniform approximation
\[
 P(k\theta)+o(1),\qquad P(t)=1-g'(t)g(c-t)/g'(c).
\]
The contribution of deleting \(k\le j\) in the full \(k\)-prefix is negligible since \(H/K\to0\) and \(P\) is bounded. Riemann summation gives
\[
 \frac{Q^{(2)}_{\varnothing}}{K H(H+1)/2}\longrightarrow
 \frac1{c k_0}\int_0^{ck_0}P(t)dt>1/8
\]
by the [decorated Bessel prefix bound](large-rank-theorem.md), including \(k_0=1\).

For original nonempty masks, \(D_{k,S}/u=m_S g'(k\theta)+o(1)\), with \(m_S=1,2,1\) for \(\{1\},\{2\},\{1,2\}\), and \(c_S=m_S+o(1)\). At a first cut \(j\le H\) we have \(D_{j,S}/u=o(1)\) since \(g'(0)=0\). Its two terms in the mixed pair are therefore \(o(1)\) uniformly, by boundedness of \(uV_j,uV_k,A_{k-j}\). The constant and second-cut terms give \(m_S P(k\theta)+o(1)\). The same Riemann mean is positive; the at most two missing initial \(j\)'s are negligible since \(H\to\infty\). At \(j\ge3\) the two masks of the combined second group have total multiplicity 3. These arguments exclude every failing sequence. The usual endpoint, parity and node-sign count prove the theorem.

## The entire high-frequency spectral region for two arbitrary heights

**Theorem.** On every sequence of positive Jacobi nodes and arbitrary heights \(H\le K<n\) satisfying \(Hu\to\infty\), all four mixed quotients are eventually positive. Thus in the remaining regime with both heights bounded below by positive multiples of \(n\), an infinite family of failing nodes would have a subsequence with bounded \(nu\).

First, for any cut \(D\) with \(Du\to\infty\), the quantities \(u^2 S_D\) have positive lower limit and are bounded above. For \(D\le n/2\) this is the [orthonormal estimate (1)](double-proportional.md). For \(D>n/2\) use \(u^2S_D=4+o(1)-u^2S_{n-1-D}\). If \((n-1-D)u\to\infty\), the normalized short tail tends to 2. If its length stays bounded, extract a fixed integer \(d\). At any limiting \(r\) the reverse recurrence converges coefficientwise to the free one. The odd numerator of \(S_d\) is divided exactly by \(r\) as a polynomial, giving uniform convergence even there. The finite free bound is \(u^2 S_d^*\le b_0(d)<4\), from the strict beta coefficient bound in [the free-prefix proof](large-rank-theorem.md). If the tail length tends to infinity with bounded product \((n-1-D)u\), then \(u\to0\), \(nu\to\infty\), and the tail length is \(o(n)\). On extracting a limit \(X\ge0\) for its product with \(u\), the free-rotation and semicircle approximations on bounded frequencies give \(u^2 S_{n-1-D}\to G(X)\). At \(X=0\) this is zero by the elementary bound on the summands. At positive finite \(X\), the expectation formula for \(G\) gives \(G(X)<2\mathbb E[1/(1+v)]=4\), since the cosine cannot equal \(-1\) almost surely under a continuous semicircle law. These subsequence alternatives prove the claim.

For the triple terms consider the three segment lengths \(j,k-j,n-k\). One is at least \(n/3\). Normalize that factor by \(A_{n-1}\); the resulting reverse indices are at most \(2n/3+2\). For \(r\ge1/2\), if the large factor is an \(A\), its reverse value is \(O(1/u)\). If it is the nonempty mask \(D_{j,S}\), its reverse parenthesis is \(O(1)\) by the two-step reverse-state identity. The two other indices range over a subset of an integer rectangle, with no multiplicities once they are fixed. Using \(\sum|A_l|=O(1/u), \sum|D_{l,S}|=O(1)\), the summed absolute empty triple is \(O(u^{-3})\), and each nonempty triple is \(O(u^{-2})\). In the center \(r\le1/2\), the reverse factor and its derivative are \(O(1)\) and \(O(i+j'+1)\), where \(i,j'\) are the two remaining lengths. These bounds also apply to the fixed reverse mask shifts. Its two forward factors satisfy the \((1+i)^{-3/2}\) and derivative \((1+i)^{-1/2}\) bounds. The odd-factor integration therefore gives an absolute summed triple bound \(O(\sqrt n)\). If \(K\le n/2\), use the earlier forward-only bound \(O(\sqrt K)\); otherwise \(O(\sqrt n)=O(\sqrt K)\).

Now \(u^2[(K-H-1)S_H+H S_K]/K\) is, to \(o(1)\), a convex combination of the two normalized single prefixes. Their preceding strictly positive sequential lower bounds apply. The empty triple error after scaling is \(O(1/(Ku))\) away from the center and \(O(K^{-1/2})\) in the center. For the nonempty groups the two single-cut errors are \(O((K+H)/u)\) away from the center; in the center they are \(O(K\sqrt H+H\sqrt K)\) by splitting each prefix at \(n/2\) and reflecting if necessary. These and the triple errors are \(o(HK)\). The grouped drifts are positive of order \(HK\). This proves the assertion for the entire high-frequency region.

## Two scalar tests for macroscopic cuts at finite frequency

For the remaining large-rank problem, take \(n\theta\to c\), a positive \(J_1\) zero, with \(H\theta\to X, K\theta\to Y\) and \(0<X\le Y\le c\). Set \(\mathcal T=\{(s,t):0<s<X,\ s<t<Y\}\). The same uniform formulas and double Riemann sums give
\[
 u^3 Q^{(2)}_{\varnothing}\ \longrightarrow\ -\frac1{g'(c)}\int_{\mathcal T}
 [g(s)g(c-s)+g(t)g(c-t)-g(s)g(t-s)g(c-t)]\,ds\,dt .
\]
All three decorated groups, after division by their multiplicities \(m_G=1,3,1\), have the same limit
\[
 \frac{u^2}{m_G}Q^{(2)}_G\ \longrightarrow\ \int_{\mathcal T}
 \left[1-\frac{g'(s)g(c-s)+g'(t)g(c-t)-g'(s)g(t-s)g(c-t)}{g'(c)}\right]\,ds\,dt .
\]
Strict positivity of these two explicit triangular integrals at every \((c,X,Y)\) is sufficient to close the macroscopic large-rank regime. A negative value would instead give a negative mixed node coefficient along the corresponding ranks. A separate argument would be needed to turn such a coefficient into a board with nonreal zeros.
