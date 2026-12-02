# A single limit for the first interlacer failure when both heights are small relative to rank

Take two ordinary constant-weight columns, of heights \(H,K\), at rank \(n\). Assume \(K\to\infty,\ H/K\to0,\ K/n\to0\), and let the first column weight \(W\) satisfy \(WH^3/K^2\to\infty\). There is no restriction on how slowly either ratio tends to zero. Let \(b_*\) be the first nonnegative second-column weight at which strict interlacing with the ordinary Jacobi critical points fails. Put
\[
 D_H=\frac{10H+14}{3},\qquad
 C_*=\min_{\{s>0:\ I(s)>0\}}\frac{s^2}{I(s)},\qquad
 I(s)=\int_0^s g'(v)\cos v\,dv,\quad g(v)=2J_1(v)/v .
\]
Then
\[
                     \frac{8K^2 b_*}{D_H}\longrightarrow C_*.
\]
If \(x=\cos\phi\ge0\) is any first-failing critical point, its index from the right has order \(n/K\), and \(K\phi\) approaches the compact set of minimizers in the sense of distance. This strengthens the [successive small-height-fraction limit](truncated-column-critical-phase.md). The second column's critical total activity \(Kb_* /(1+b_*)\) thus has order \(H/K\). Meanwhile along every such sequence the physical polynomial itself has all its zeros simple and negative for **every** pair of nonnegative weights, by the [large rank/height theorem](free-all-to-finite.md).

## Reverse propagation at a true critical point

Write \(u=\sin\phi,\ x=\cos\phi,\rho=1-x\). At an ordinary critical point put \(R_j=A_{n-j}/A_n\), \(R_0=1,R_1=x\). For \(j\ge1\) set \(p_j=(xR_j-R_{j-1})/u\); the initial two-coordinate vector is \((x,-u)\). The reverse recurrence gives exactly, for \(j\ge2\),
\[
 \binom{R_j}{p_j}
 =\begin{pmatrix}x&u\\-u&x\end{pmatrix}
  \begin{pmatrix}1&0\\0&1+3/(n-j+1)\end{pmatrix}
  \binom{R_{j-1}}{p_{j-1}} .
\]
The first matrix is orthogonal. Telescoping its perturbed products bounds the Euclidean difference from \((\cos j\phi,-\sin j\phi)\) by \(\prod_{l=2}^j(1+3/(n-l+1))-1=O(K/n)\), uniformly through \(j\le K\) at **all** critical points in this regime. In particular no division by a small \(\sin\phi\) occurs in the error.

Write \(S_i=1-A_iR_i\) and take the uniform mean over \(1\le i\le H\). By the exact admissible two-cut rule the row sign relative to \(HW A_n\) is the sign of \(P+b Q\), where
\[
 P=\frac1{HW}+\langle S_i\rangle,\qquad
 Q=\frac1{HW}\sum_{k=1}^K S_k+
 \left\langle(K-i)S_i+\sum_{k=i+1}^K(A_iA_{k-i}-A_k)R_k\right\rangle. \tag{1}
\]
The sign at \(b=0\) is always positive by the finite one-cut theorem.

## Frequencies on the second-height scale

First suppose \(K\phi\to s\in(0,\infty)\). The [short-prefix recurrences](strong-column-interlacer-threshold.md) give
\[
 S_i=\rho(5i^2+3i)/4+O(\rho i^3/n+\rho^2i^4)
    =\frac{s^2}{8K^2}(5i^2+3i)+o(i^2/K^2)
                         \qquad(1\le i\le H).
\]
Indeed their bootstrap requires \(H/n=o(1)\) and \(\rho H^2=o(1)\), both available here. For the forward factors the finite ordinary and raised Mehler transforms evaluated at degrees \(l\le K\) give \(A_l=g(sl/K)+o(1)\), \(B_l=q(sl/K)+o(1)\), \(q(t)=8J_2(t)/t^2\), uniformly. The finite-difference identity \(A_{l-1}-A_l=\rho A_{l-1}+(l-1)u^2 B_{l-2}/4\) yields \(K(A_{l-1}-A_l)=-sg'(sl/K)+o(1)\). Telescoping through \(i\) terms now gives \(K(A_iA_{k-i}-A_k)/i=-sg'(sk/K)+o(1)\) uniformly, since \(K(1-A_i)/i=O(H/K)=o(1)\). The reverse two-coordinate estimate supplies \(R_k=\cos(sk/K)+o(1)\) uniformly. The Riemann sum in (1) consequently equals \(-i I(s)+o(i)\) before averaging.

The remaining slope terms are \(O(K/(HW))+O(H^2/K)=o(H)\), by \(|S_k|\le3\) for large \(n\). The unchosen first column at the intercept costs \(o(H^2/K^2)\). Therefore, for bounded \(t\ge0\),
\[
 \frac{8K^2}{\langle i\rangle D_H}
      \left(P+\frac{tD_H}{8K^2}Q\right)=s^2-t I(s)+o(1).              \tag{2}
\]

Every fixed \(s>0\) occurs as such a limit along the given sequence of ranks and heights. The critical polynomial is \(P_{n-1}^{(2,2)}\). After multiplication by \(\sin^{5/2}\phi\) its equation has potential \((n+3/2)^2-15/(4\sin^2\phi)\). In a neighborhood of \(\phi=s/K\) of width \(4\pi/n\) this is greater than \(n^2/2\) for all sufficiently large \(n\). Sturm comparison there puts an actual critical point within \(O(1/n)\) of \(s/K\).

## The two omitted frequency ranges

If \(K\phi\to0\), every mixed and single contribution in (1) has the ordinary sign for all \(b\). Indeed \(S_i>0\), and \(R_k>0\) through \(K\) by the uniform reverse estimate. Also \(A_i A_{k-i}> A_k\) for \(1\le i<k\le K\) in this range. The [finite raised covariance formula](true-second-wave.md) expresses this difference as a positive multiple of a positive weighted sum of the \(B_{k-2r-2}\) at nonnegative indices. These normalized raised factors are all positive when \(K\phi\) tends to zero, for example by their Gegenbauer integral and \((k-2r-2)\phi<\pi/2\). This proves all the asserted strict signs, including \(i=K\) if its empty sum is interpreted directly.

If \(K\sin\phi\to\infty\), the [conditional strong-column bound](distance-weighted-strong-column.md) gives a perturbation at most \(O(T)\) times the first moment of \(\min(1,i\sin\phi)\), where \(T=Kb/(1+b)=O(H/K)\) for the proposed bounded values of \(t\). The ratio of the weighted second moment to that first moment is at least \(\min(1,H\sin\phi)/8\). Dividing shows \(T/\min(1,H\sin\phi)\to0\), so every such node has strict positive normalized sign. These arguments cover the entire positive half spectrum, since \(2\phi/\pi\le\sin\phi\le\phi\) there.

The [one-dimensional minimum](truncated-column-critical-phase.md) is finite, positive and attained away from zero and infinity. At any \(t<C_*\) a violating subsequence would admit a further subsequence in one of the three frequency ranges. The first and last have strict signs, and in the middle (2) is strictly positive, a contradiction. At any \(t>C_*\), approximate a minimizer by actual critical points as above and apply (2) with its strictly negative limit. The values at every node are affine in \(b\) and positive at zero. Thus their common sign interval has endpoint \(b_*\) and the claimed limit follows. At any sequence of first-failing nodes, the two omitted regimes are excluded by the same uniform estimates. Every limit of \(K\phi\) is a minimizer by (2), giving the localization assertion including compactness. Finally, the angular equation bounds the number of roots before \(\phi\) by \(O(n\phi+1)\) from above using constant potential \((n+3/2)^2\) for zero gaps. On \([\phi/2,\phi]\) the potential exceeds \(n^2/2\), giving \(\gg n\phi\) roots by comparison when \(n\phi\to\infty\). Since \(\phi\asymp1/K\), the index of each first-failing node is \(\asymp n/K\).
