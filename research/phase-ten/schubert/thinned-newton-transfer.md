# Exact thinning of the reverse Jacobi transfer by rank differences

Let \(d=K-1,\ D(n)=\prod_{h=1}^d(n-h)\). For a mixed group \(Q(n,r)\), viewed as the rank-rational polynomial obtained after imposing the anchor relation, the normalized Newton coefficient
\[
 {\cal N}_j Q=\frac{\Delta^j(DQ)(N,r)}{\Delta^jD(N)},\qquad 0\le j\le d,\quad N>K ,
\]
is an average of reverse Jacobi transfers with at most \(t=d-j\) stretches. The sum of all order-\(s\) perturbation weights is exactly the elementary symmetric function of \(1/(N-1),\ldots,1/(N-t)\). In particular the full absolute rotation error is bounded as though the reverse sequence had only \(t\) links. This identity gives explicit all-height, all-order Newton tails without evaluating the differences.

Each reverse link at location \(h\) rotates by \(\theta\) after applying \(I+3P/(n-h)\), where \(P\) projects onto the first coordinate. Its initial vector is \((r,u)\), \(u=\sin\theta\). The only separate rank correction is the drift \(3/(n-1)\). Thus each summand in \(Q\) is square-free in the \(1/(n-h)\); the drifts enter additively. Write \(D_{-S}=\prod_{h\notin S}(n-h)\) and \(L_j(S)=\Delta^j D_{-S}(N)/\Delta^j D(N)\). These numbers are nonnegative. To see the actual mixture, set \(n=N+m\) and give slot \(h\) either one of \(N-h\) base labels or one of the \(m\) further labels. The \(j\)-th forward difference of the count at \(m=0\) counts assignments using every one of \(j\) specified further labels. With such an assignment sampled uniformly, let \(B\) be the set of slots using any base label. Then
\[
 |B|\le t,\qquad
 L_j(S)=\mathbb E\!\left[{\boldsymbol1}_{S\subseteq B}
                              \prod_{h\in S}(N-h)^{-1}\right].
\]
Indeed the favorable assignments have cardinality \(\Delta^jD_{-S}(N)\prod_{h\in S}(N-h)\). Each monomial in \(Q\) therefore has precisely its normalized Newton expectation if only slots in \(B\) keep their original \(N\)-rank stretch or drift. The same \(B\) works simultaneously in every reverse prefix.

The residual cardinality in this random representation has a sharper exact consequence. Since \(\sum_{|S|=s}D_{-S}=D^{(s)}/s!\) and \(\Delta^j D(N)=d_{\underline j}(N-1)_{\underline t}\), ordinary differentiation in \(N\) gives
\[
    \sum_{|S|=s}L_j(S)=e_s(1/(N-1),\ldots,1/(N-t)).
\]
For the separate drift the consecutive product starting at \(h=2\) gives \(L_j(\{1\})=t/[d(N-1)]\), including \(j=d\). Writing \(w_i\) for the thinned transfer and \(w_i^*=(\cos(i\theta),\sin(i\theta))\) gives
\[
 \mathbb E\|w_i-w_i^*\|\le E,\quad
 E=\prod_{h=1}^{t}(1+3/(N-h))-1
   =\frac{N(N+1)(N+2)}{(N-t)(N-t+1)(N-t+2)}-1 .
\]
In the expansion each order-\(s\) marked rotation product has norm at most \(3^s\) before the weights \(L_j(S)\) are attached. Its angular derivative costs at most \(i\) times this bound, by differentiating one of the \(i\) rotations including the initial vector. The respective expected derivative error is therefore at most \(iE\). A thinned path also satisfies the pointwise first-quadrant comparison \(V_i\ge U_{i-1}\) when \(i\theta\le\pi/2\): the forcing terms in the reverse recurrence stay nonnegative when any subset of its nonnegative stretches is retained. [Exact reverse rotation](angular-two-cut.md) · [Rank polynomial and Newton expansion](double-large-height.md)

## Uniform consequences

Let \(K\ge34,\ 3\le H\le K\) and consider any present mixed group. On all \(1/2\le r\le1\), \({\cal N}_jQ>0\) whenever
\[
                     N-1\ge (2000K-1)t/d.                             \tag{1}
\]
For \(t>0\) this gives \(t/N\le1/2000\), hence \(E<0.00151\), and the drift weight is at most \(1/(2000K-1)\). In the [uniform upper-band transfer](free-all-to-finite.md) these are exactly the two scalar bounds used: every reverse entry has absolute expected change at most \(E/u\), every first-quadrant comparison holds path by path, and the sole adverse drift is bounded by its value at rank \(2000K\). The free increments, certified free groups, forward factors, and diagonal induction are independent of the rank. The proof therefore gives the stated sign throughout the continuous upper angular interval. At \(r=1\) all nonempty raw forward factors vanish, all their drifts are positive, and the empty pair is its positive early reverse term. At \(t=0\) the expectation is the free row itself.

On the full spectral interval \(0\le r\le1\), a sufficient uniform bound is
\[
                 t/N\le1/(160000\sqrt K).                             \tag{2}
\]
In particular, for every height pair **all** Newton coefficients on the full interval are strictly positive at every integer floor \(N\ge160000(K-1)\sqrt K\). This controls polynomial signs away from the nodes as well. For the actual board the sharper [rank proportion \(n\ge512K\)](short-proportion-512.md) suffices.

To prove (2), first note that on \(0\le r\le1/2\) every free mixed group is greater than \(K/64\). The [central archive and analytic bounds](finite-central-cutoff.md) give \(K/4\) in every individually tested case. For untested empty cases \(K\ge337\), the free lower bound is \(0.23(K-1)+1.27H-71>K/64\). For untested decorated cases through \(749\) it is at least \(16\). At \(K\ge750\), use \((H^2+(K-63)H)/8-241.5\), already above \(K/64\) at \(H=3,K=750\) and increasing faster. Reduce the diagonal in these comparisons.

Since \(u\ge\sqrt3/2\), the averaged reverse difference \(\delta V_i=\mathbb E[(w_i)_2/u]-U_{i-1}\) satisfies \(|\delta V_i|\le2E,\ |\partial_r\delta V_i|\le2(i+1)E\). Apply the rotation derivative estimate above and differentiate the factor \(1/u\). For each admissible raw mask, including empty, use
\[
 |F_i|\le12(i+1)^{-3/2},\quad |F_i'|\le40(i+1)^{-1/2},\quad
 |A_i|\le4(i+1)^{-3/2},\quad |A_i'|\le4(i+1)^{-1/2}.
\]
These [central forward estimates](free-central-blocks.md) hold throughout the interval. Each product before division by \(r\) in a single or triple change is odd, including for thinned transfers by the reverse recurrence. Its quotient is bounded by the supremum of its derivative, including the removable value at zero. Each single change costs at most \(104(i+1)^{-1/2}E\). In the two sums together row \(i\) appears at most \(K-1\) times, giving at most \(208K\sqrt K E\) per raw mask.

For a triple \(F_i A_l\delta V_{i+l}\), let \(v=i+1,w=l+1\). Its derivative costs at most \(E(416 v^{-1/2}w^{-3/2}+192v^{-3/2}w^{-1/2})\) using \(i+l+1\le v+w\). The sum is at most \(2432\sqrt K E\), by the one-dimensional sum bounds \(2\sqrt K\) and \(2\). Each physical group has at most two raw masks. Only one raw drift changes, of magnitude at most \(3L_j(\{1\})/4\) per pair. Since \(E\ge3t/(N-1)\), the drift costs at most \(K^2 E/(8d)\). For \(K\ge34\) all these contributions total less than \(600K\sqrt K E\) when \(E>0\). Under (2), \(E\le(1-t/N)^{-3}-1\le4t/N\le1/(40000\sqrt K)\), so this cost is below \(K/64\). The exact drift bound also gives (1) under (2), directly from \(t/[d(N-1)]\le1/(2000K-1)\). This proves full-interval positivity. The substantially smaller floor \(N=4K\) is presently certified only for individual bounded heights.
