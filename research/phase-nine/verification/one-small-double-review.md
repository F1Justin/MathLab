# Independent review of the free second height

The [one-small-height theorem](../schubert/one-small-double.md) covers all integer \(L\le H\le\epsilon n\), \(H\le K<n\), with one pair of absolute existential constants. The endpoint \(K=n-1\) is included. I checked the reduction to a failing sequence against the original two-cut inclusion–exclusion formula and the estimates below. This review uses the previously certified Bessel prefix inequality and adds no numerical computation.

## Reflection near the last row

Write \(A_n(r)=0\), \(r>0\), \(u=\sqrt{1-r^2}\), and \(V_j=A_{n-j}/A_{n-1}\). In a failing sequence we can demand \(H\to\infty\), \(H/n\to0\), and pass to \(K/n\to k_0\). The earlier [double-small theorem](../schubert/double-proportional.md) covers \(k_0=0\). At \(k_0>0\), \(H/K\to0\).

For \(l=n-k\) the three identities needed on the far side of the midpoint are
\[
A_kV_k=A_lV_l,\qquad A_{k-j}V_k=A_lV_{l+j},\qquad
(A_k-A_{k-j})V_k=A_l(V_l-V_{l+j}).
\]
They use the same denominator \(A_{n-1}\), which is nonzero by strict interlacing. In the last-row case \(l=1\). Even at this endpoint \(l+j\le 3n/4\) for large \(n\). Summing the first identity gives \(S_K=S_{n-1}-S_{n-1-K}\), where \(S_0=0\). With \(y=-u^2/4\), the exact coefficient identity \(y[v^n]A(v)^2=A_{n+2}-rA_{n+1}\), the recurrence at \(n,n+1\), and \(A_n=0\) give
\[
S_{n-1}=\frac{[v^n]A(v)^2}{rA_{n-1}}
=\frac{4n(n+1)}{(n+3)(n+4)u^2}.
\]

At \(r\le1/2\) the central triple product after reflection is \(A_j A_l V_{l+j}/r\). An old mask replaces the first factor by \(D_{j,S}\) with the same parity and estimates. Since the numerator is odd, integrate the derivative of one odd factor from zero, using the backward recurrence polynomial for \(V_i\) on the whole central interval. When this factor is \(V_{l+j}\), the differentiated bound is \(C(1+j)^{-3/2}(1+l)^{-3/2}(1+l+j)\). The double sum is \(O(\sqrt{H}+\sqrt{n})\). Either forward derivative gives the same bound by multiplying the summable envelope of the other forward factor by the derivative envelope of order \((1+m)^{-1/2}\). With \(K\asymp n\) this is \(o(K)\). In the decorated drift the two masks of the second group are first added, giving \(1+\alpha b\) except for \(O(K)\) missing initial pairs.

For \(r\ge1/2\) and \(nu\to\infty\), the raw state estimate up to \(3n/4+2\) gives \(|V_i|\le C/u\) and \(|V_{i+1}-V_i|\le C\). The reflected mask factors multiplying \(A_l\) are \(V_l-rV_{l+1}\), \(V_l-bV_{l+2}\), and \(V_l-rV_{l+1}-yV_{l+2}\). Each is \(O(1)\), since \(1-r,1-b,y=O(u^2)\). These identities give the full-height single-mask sums asserted in (1) of the proof. For \(Hu\to0\), telescope the difference \(A_k-A_{k-j}\) through the midpoint. Every forward difference occurs at most \(j\) times and its absolute sum is \(O(1)\). On the other side the reflected contribution is at most \(Cj|A_l|\). The term with \(1-A_j=O(j^2u^2)\) adds \(O(j^2)\) after summing in \(k\). The total error is \(O(H^2/u+H^3)\), whereas the positive first term is asymptotic to \(K H(H+1)/2\). The two relative errors tend to zero since \(Ku\to\infty\) and \(H/K\to0\). At \(Hu\to X>0\) or \(Hu\to\infty\), the previously proved positive short prefix dominates the \(O(u^{-3})\) triple on multiplication by \(u^2/K\). The decorated second-cut and triple error \(O(H/u)\) is \(o(HK)\) throughout this growing-frequency case.

## Uniformity at bounded frequency

If \(nu\) stays bounded, pass to \(n\theta\to c\) with \(g(c)=0, c>0\), where \(r=\cos\theta\), \(g(t)=2J_1(t)/t\), and \(g(0)=1\). At this zero \(g'(c)\ne0\). For \(Z=\cos\theta+iv\sin\theta\), \(|v|\le1\), both \(Z\) and \(e^{iv\theta}\) have modulus at most one and differ by \(O(\theta^2)\). Telescoping their powers gives an error \(O(n\theta^2)=o(1)\) simultaneously at every degree \(0\le m\le n\). The formulas \(A_m=\mathbb E Z^m\) and \(D_{m,1}/u=\mathbb E[ivZ^{m-1}]\) then give the required approximation to \(g(m\theta)\) and \(g'(m\theta)\), also for \(m=1\) in the latter. The shift by one in the derivative costs \(O(\theta)\).

At a node \(rA_{n-1}=-D_{n,1}\), hence
\[
\frac{uV_k}{r}=-\frac{A_{n-k}}{D_{n,1}/u}
=-\frac{g(c-k\theta)}{g'(c)}+o(1)
\]
uniformly for \(0\le k\le n\). The lower bound for the denominator can depend on the extracted \(c\) because the proof excludes each counterexample sequence. No inverse factor involving \(n-k\) occurs.

For the empty pair, summing \(j\) forward differences and dividing by \(ju\) averages their individual errors. The variation of \(g'\) on this interval is \(O(H\theta)\). The correction \(|1-A_j|/(ju)=O((H+1)u)\) tends to zero. The total error is uniform even at \(j=1\) and \(k=n-1\). Thus the pair divided by \(j\) has limit \(P(k\theta)=1-g'(k\theta)g(c-k\theta)/g'(c)\) with a uniform \(o(1)\). For an original nonempty mask \(D_{j,S}/u=o(1)\) on eligible \(j\le H\), since \(g'(0)=0\). Both terms containing this first mask average to zero. The remaining pair is \(m_S P(k\theta)+o(1)\) with multiplicities \(1,2,1\).

Deleting \(k\le j\) changes the normalized mean by \(O(H/K)\), using \(K\sum_{j\le H}j\) for the empty group and \(HK\) for the decorated groups. Deleting the at most two initially ineligible first cuts costs \(O(1/H)\) for a decorated mean. Since \(K\theta\to ck_0>0\), the remaining Riemann mean tends to \((ck_0)^{-1}\int_0^{ck_0}P(t)dt>1/8\). The inherited inequality is stated for every \(0<T\le c\), including the terminal partial quadrature panel for the finite set of smaller \(c\). This checks the quantifier \(k_0\in(0,1]\) and finishes the reduction to the node signs. [Decorated Bessel prefix, equation (5)](../schubert/large-rank-theorem.md)
