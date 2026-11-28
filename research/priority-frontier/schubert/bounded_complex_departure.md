# A uniform bound on the total conformal distance of Schubert zeros from the negative axis

For any positive Schubert shape of any rank \(n\ge2\), use the conformal distances \(g_j\) and angles \(\phi_j\) of its \(n\) complex zeros as defined in the [finite-rank concentration theorem](finite_zero_concentration.md). There is an **absolute** constant \(H\), independent of the rank, shape and nonnegative placement weights, such that
\[
          \sum_{j=1}^n g_j\le H,\qquad
 \sup_{I\subseteq[0,\pi]\ {\rm interval}}
 \left|\#\{j:\phi_j\in I\}-n|I|/\pi\right|\le(8/\pi)\sqrt{2Hn}.
\]
As in the elementary theorem, the empty placement has positive weight. A compact subset of the complex \(t\)-plane disjoint from the nonpositive real axis contains at most a constant number of roots, uniformly for all ranks. Indeed the conformal distance is bounded below on such a set, allowing its value \(+\infty\) at \(t=1\). Moreover, any compact interval in \(0<t<\infty\) and any compact arc of the unit circle avoiding \(-1\) have fixed open neighborhoods free of zeros for **every** rank and shape. The constant in this strengthening uses norm-controlled inversion. The elementary theorem gives \(H\le\log(8n^{3/2})\) as an alternative numerical bound at each specified degree.

Normalize the transformed \(F_n(x)=Z(t)/(1-t)^n\) to a convex average over placements and set
\[
  p_n(s)=z^nF_n((z+z^{-1})/2),\qquad s=z^2 .
\]
It is a polynomial in \(s\) by parity. For any single required set \(J\) of positive path heights, set \(q_i=0\) on \(J\) and \(q_i=1\) elsewhere in \([1,n]\), in particular \(q_n=1\). Each path contributing to \(p_{n,J}\) is a unique concatenation of first returns. Hence \(p_{n,J}(s)\) is exactly the \((0,n)\) entry of \((I-K_s Q)^{-1}\) in the [arbitrary-return estimate](unrestricted_bulk_density.md#a-quantitative-uniform-count), where \(Q=\operatorname{diag}(q_i)\) and \(K_s\) is the strictly upper triangular first-return convolution. The terminal return is allowed. The coefficient identity uses only finitely many increasing return times. The cited proof applies [Gröchenig and Klotz, Theorem 1.2](https://arxiv.org/abs/1211.2974) to obtain absolute \(C,B\) with
\[
           |p_n(s)|\le C(1+|1-s|^{-1})^B(1+n)^{-3/2}
                \qquad (|s|\le1,\ s\ne1).
\]
Convex averaging preserves the bound. By the full-height path leading coefficient in the elementary theorem, \(p_n(0)\ge(8n^{3/2})^{-1}\). The reciprocal polynomial \(p_n(z^2)/p_n(0)\) is monic with constant one. Its circle mean positive logarithm is therefore bounded by
\[
   H=\frac1{2\pi}\int_0^{2\pi}
       \log^+\!\big[8C(1+|1-e^{2i\theta}|^{-1})^B\big]\,d\theta<\infty .
\]
Jensen's formula and [Soundararajan's Theorem 2](https://arxiv.org/abs/1802.06506) give exactly the stated distance and angular bounds. The integrable logarithmic singularities at the endpoints incur a cost independent of the rank.

For the zero-free neighborhood assertion, fix a compact real interval \(K\subset(-1,1)\) in the \(s\) coordinate. For real \(s\in K\), the step weights after multiplying by \(z^n\) are \((1+s)/2\) for a horizontal step and \((1-s)^2/16\) for each matched pair. Every path has nonnegative weight. Every mask permits all paths positive at each interior time. Thus
\[
       p_n(s)\ge (1-s)^2 D_{n-2}(s)/16,\qquad
       D_m(z^2)=z^m A_m((z+z^{-1})/2).
\]
Uniformly on \(K\), \(D_m(s)\ge c_K(1+m)^{-3/2}\). In fact the Gegenbauer generating function gives
\[
 D_m(s)=\binom{m+2}{2}^{-1}\sum_{l=0}^m c_lc_{m-l}s^l,\qquad
 c_l=(3/2)_l/l!.
\]
Inside any fixed smaller disk, the sum divided by \(c_m\) tends uniformly to \((1-s)^{-3/2}\) by dominated convergence, because \(c_{m-l}/c_m\le1\) and tends to one for each fixed \(l\). Finally \(c_m\asymp\sqrt{1+m}\), and the finitely many initial polynomials are positive on \(K\) by the unrestricted path formula. Thus \((1+n)^{3/2}p_n\) has a uniform positive lower bound on \(K\) and, by the inverse-entry estimate, a uniform upper modulus bound on a complex neighborhood. Cauchy's derivative inequality supplies one fixed smaller neighborhood of \(K\) free of zeros.

With the principal square root, \(s=((\sqrt t-1)/(\sqrt t+1))^2\) is real in \([0,1)\) on \(0<t<\infty\), and is real in \((-1,0]\) when \(|t|=1,\ t\ne-1\). The image of either prescribed compact set lies in a compact real subinterval of \((-1,1)\). Continuity gives the claimed form in the \(t\)-plane. At \(t=1\) the original polynomial is strictly positive and \(s=0\).
