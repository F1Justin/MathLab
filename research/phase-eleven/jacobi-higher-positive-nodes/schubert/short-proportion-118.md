# Two weighted Schubert columns when the rank is at least 118 times the second height

Let \(1\le H\le K<n\) and \(n\ge118K\). For all \(p,q\ge0\) and all independent finite nonnegative column weights, the board \(1^p,2^q,H,K\) has \(n\) simple negative \(Z\)-zeros. The improved transfer uses the existing exact tests for the compact free angular bands.

The [height-86 theorem](../../short-height-interlacing/schubert/double-through-86.md) covers \(K\le86\). The single-column reduction covers \(H\le2\). At \(0<r\le1/2\), the [central all-rank theorem](central-mid-ranks.md) and its stated adjacent rank ranges give the mixed signs. At \(r\ge63/64\), the [outer proportion theorem](../../../phase-ten/schubert/outer-true-proportion.md) suffices because \(n\ge64K\). Below \(K\ge87\) and \(1/2\le r\le63/64\). Put \(r=\cos\theta,\ u=\sin\theta\), and \(V_j=A_{n-j}(r)/A_{n-1}(r)\) at an actual Jacobi zero.

The [monic reverse comparison](../../../phase-ten/schubert/outer-true-proportion.md) gives, with \(\delta=0.012852\),
\[
                  |uV_j-\sin(j\theta)|<\delta j/K\qquad(1\le j\le K).
 \tag{1}
\]
Indeed \(u>1/6\) and the normalized state error is bounded by \(\epsilon_j/(1-\epsilon_j)\) for \(\epsilon_j=3j/[4u(n-j)^2]\). Here \(\epsilon_j\le(j/K)\epsilon\), with \(\epsilon=4.5/[(117)^2 87]\). The amplitude is at most \(A=(118/117)^{3/2}\). Its difference from one is at most \((j/K)(A-1)\) by convexity of \((1-t)^{-3/2}\). Thus the whole error is at most \((j/K)(A/(1-\epsilon)-1)<\delta j/K\).

## Weighted transfer over the compact bands

Put \(Y=Ku\), then \(Y\ge87\sqrt{127}/64>15.319\). The [Jacobi envelopes](../../../phase-ten/schubert/free-frequency-cutoff.md#the-empty-increment-above-the-center) give \(|A_i|\le h(iu)\) with \(h(s)=1\) for \(s<2\) and \(h(s)=2s^{-3/2}\) for \(s\ge2\). Define
\[
 C_A(Y)=2+2\sqrt2-\frac4{\sqrt Y},\qquad
 M_A(Y)=\frac4{\sqrt Y}-\frac{4\sqrt2-2}{Y}+\frac2K.
 \tag{2}
\]
Then \(u\sum_{i\le K}|A_i|\le C_A(Y)\) and \(u\sum_{i\le K}(i/K)|A_i|\le M_A(Y)\). The mass bound integrates the decreasing function \(h\). For the moment, \(s h(s)\) increases and then decreases, with supremum two. The right-endpoint sum of this function can exceed its integral by at most \(2u\), by telescoping the positive increments up to the maximum. Dividing by \(Y\) gives (2).

For any decorated group, let \(E_i\) sum the absolute values of the admitted original masks in row \(i\), including just the first mask at row two in the combined group. Use
\[
 E_i/u\le e(iu),\qquad e(s)=\min(1.6,\beta s^{-3/2}),\qquad
 \beta=
 \begin{cases}
 18,&1/2\le r\le15/16,\\
 11,&15/16\le r\le63/64 .
 \end{cases}
 \tag{3}
\]
For the first two bands this is the [pointwise bound of the rank-\(256K\) theorem](../../../phase-ten/schubert/short-proportion-256.md#retaining-the-three-piece-triangle). To get the last band, use \(u\le\sqrt{31}/16<0.348\). When \(s=iu\ge3.61\), the derivative bound for the first mask and its predecessor is
\[
 |\partial_\theta A_t|/(t+3)\le(\sqrt3+3/(tu))(tu)^{-3/2},
 \qquad t=i-1,i-2 .
\]
In terms of \(s\), the loss factors from these shifts are at most \(1.165,1.38\), respectively. Hence
\[
 |D_{i,1}|/u\le1.165(\sqrt3+3/(3.61-0.348))s^{-3/2},\quad
 |D_{i-1,1}|/u\le1.38(\sqrt3+3/(3.61-2(0.348)))s^{-3/2}.
\]
The remaining shift \((u/4)|A_{i-2}|\) costs at most \(0.174(1.38)s^{-3/2}\). Twice the first bound plus the other two is below \(11s^{-3/2}\). Below \(s=3.61\), the bound \(1.6\) suffices because \((11/1.6)^{2/3}>3.61\). These estimates also bound the sum of the absolute original masks in the combined group.

With \(T=(\beta/1.6)^{2/3}\), define
\[
 C_F(Y)=4.8T-\frac{2\beta}{\sqrt Y},\qquad
 M_F(Y)=\frac{2\beta}{\sqrt Y}-\frac{2.4T^2}{Y}+\frac{1.6T}{K}.
 \tag{4}
\]
Integrating \(e\) and \(s e(s)\) gives \(\sum_{i\le K}E_i\le C_F(Y)\) and \(\sum_{i\le K}(i/K)E_i\le M_F(Y)\). The unimodal moment integrand has supremum \(1.6T\). Here \(Y>T\) in every band.

For each physical group, write \(Q^*,Q_n\) for the free and actual mixed quotients. In each original mask, a single index appears at most \(K-1\) times over its two roles in the triangular sum. By (1), the empty two singles thus cost at most \(\delta M_A/(r u^2)\) per unit \(K\). For the three-piece term put \(k=j+\ell\), split the weight \(k/K\) between \(j/K\) and \(\ell/K\), and enlarge the triangle to the rectangle. The resulting bounds on the total downward errors per unit \(K\) are
\[
 \begin{split}
 |Q_n-Q^*|/K&\le\frac{\delta}{r u^2}M_A(Y)(1+2C_A(Y)/Y)
                                      &&\text{for the empty group},\\
 (Q^*-Q_n)/K&\le\frac{\delta}{ru}\left(M_F(Y)
       +\frac{M_F(Y)C_A(Y)+C_F(Y)M_A(Y)}{Y}\right)
       +\frac{3K}{8(n-1)}
                                      &&\text{for a decorated group}.
 \end{split} \tag{5}
\]
The last term accounts for the possible loss from the two-short drift. On this angular interval \(b=1-5u^2/4\ge0\), so the drift change of the second raw mask is nonnegative. The first raw drift is unchanged.

The averages \(C_A(Y)/Y,C_F(Y)/Y\) decrease because their integrands decrease. The other \(Y\)-dependent parts \(M_A(Y),M_F(Y)\) decrease on \(Y\ge15.319\), by differentiating (2) and (4). One may therefore substitute \(K=87\) and \(Y=87\sqrt{1-r_{\rm right}^2}\) into their upper estimates on each band. Both \(r u^2\) and \(ru\) have their minima on each band at an endpoint. Directed rational comparisons give
\[
\begin{array}{c|cc|c}
\text{interval in }r&\text{empty loss}/K&\text{decorated loss}/K
                    &\text{free margin}/K\\ \hline
[1/2,3/4]&<0.023&<0.130&>0.332\\
[3/4,15/16]&<0.091&<0.226&>0.383\\
[15/16,63/64]&<0.5083&<0.387&>0.509 .
\end{array}
\]
The last column uses the [archived exact free comparisons](../../../phase-ten/verification/free-band-proportion.log), with the same [compact-domain coverage](../../../phase-ten/schubert/free-all-to-finite.md#three-rational-angular-bands) as the preceding proportion theorem. This proves the mixed signs whenever \(Hu>0.85\) and \(Ku<128\) in the three bands.

## The short-first strip and the large-frequency increments

If \(X=Hu\le0.85\), the empty raw pair is positive by the first-quadrant lower bound \(A_jV_j\ge5j/8\) and the semicircle covariance bound \(|A_k-A_jA_{k-j}|\le ju/2\), as in the [previous proportion argument](../../../phase-ten/schubert/short-proportion-256.md#retaining-the-three-piece-triangle). Its late loss is at most \((1+\delta)j/2\) by (1).

For the three decorated raw masks use the [free short-first bounds](../../../phase-ten/schubert/free-scaled-polynomials.md#a-pointwise-first-height-strip) with \(4/(3\pi)<0.425\), \(u\le17/60\), and \(r\ge\sqrt{1-(17/60)^2}\). Before division by \(r\), the free pair margins all exceed \(0.01848\). To transfer, the early raw factor is bounded by \(Xu/2\) and the late one by \(0.93u\). Retain \(j/K\le H/K=X/(Ku)\) in the early single and use \(k/K\le1\) in the two late terms. Equation (1) makes the total transfer loss at most
\[
 \delta\left[\tfrac X2(1+X/(Ku))+0.93\right]
            +\frac{3u^2}{4(n-1)}<0.01773 .
\]
This closes the short-first strip for each original mask and hence each physical group.

For the remaining increments, let \(k>H\) and put \(Y_k=ku\ge128\). If \(X\le0.85\) they are already positive by the short-first result. Otherwise (1) implies \(|uV_j-\sin(j\theta)|\le\delta j/k\). The empty first single prefix has downward change at most \(\delta M_A(Y_k)<0.35\delta\) in units \(ru^2\), where the corresponding moment in (2) uses \(k\) in place of \(K\). For \(0.85\le X\le1.5\) its free lower bound is \(X^2/10\) by the [first-quadrant estimate](upper-forward-450.md#empty-cuts), also valid in the free case. For \(1.5\le X\le3.5\) it is \(0.0613X\), and for \(3.5\le X\le5\) it is \(0.215\), by the [stronger Fejér estimate](upper-500-and-225.md#the-free-first-cut-bounds). Thus the free margin is at least \(0.072\) throughout \(0.85\le X\le5\). For \(X\ge5\) the [Legendre deficit](upper-forward-450.md#reverse-states-and-the-legendre-deficit) gives the stronger bound \(1-3.35/(2\sqrt X)>0.25\).

The empty increment's late covariance coefficient is in absolute value at most \(2X(Y_k^{-3/2}+(Y_k-X)^{-3/2})\) for \(X\le5\), or \(2/\sqrt{Y_k}+60/Y_k^{3/2}\) globally, in units of the increment identity after factoring out \(u V_k\). For the latter use \(|A_k|\le2Y_k^{-3/2}\), and split \(\sum_{j\le H}|A_j A_{k-j}|\) at \(k/2\), applying \(\sum_{j\ge1}|A_j|<5.2/u\). Since \(u|V_k|\le1+\delta\), the late loss is below \(0.015\) in the first range and \(0.222\) in the second. Adding the early change preserves both free margins.

For a decorated increment, the [free first-cut term](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut) exceeds \(H/8\). Its actual transfer costs at most \(3.2\delta H+3H/[4(n-1)]\) by \(E_j\le1.6u\), (1), and the adverse drift bound. The same [free-frequency estimate](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut) bounds the remaining coefficient, including \(r^{-1}\) and before multiplication by \(u|V_k|\), by \(54H/Y_k^{3/2}\). The physical grouped mask or exceptional row uses the indicated absolute envelope, and one of \(ju,(k-j)u\) is at least \(Y_k/2\). Hence the total loss is less than \(H/8\), proving strict positivity of every remaining increment.

At each fixed actual node start with \(k\le86\), advance the compact and short-first cases by their direct signs, and elsewhere use the positive increments. For the equal-height case use \(Q_{k,k}=Q_{k-1,k}\). The inherited single-column and short-only signs give the alternating-node root count, including the unperturbed polynomial when all the weights vanish.

All numerical inequalities in (1)–(5) and the omitted-region estimates are checked by [the rational verifier](check_proportion_118.py).
