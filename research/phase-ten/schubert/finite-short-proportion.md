# An explicit whole-board theorem for two short height proportions

Let \(1\le H\le K<n\), \(n\ge2000K\). For every \(K\ge2\,001\,000\), all \(p,q\ge0\), and every choice of independent finite nonnegative weights, the board \(1^p,2^q,H,K\) has exactly \(n\) simple negative \(Z\)-zeros. There is no lower bound on the first height. At every rank satisfying the same ratio, all present mixed quotients have their strict node sign at any positive Jacobi node with \(\theta\le10^{-3}\), and also at any positive node with \(r=\cos\theta\ge1/2,\ K\sin\theta\ge2000\).

Write \(u=\sin\theta,\ X=Hu,\ Y=Ku\), and let \(V_j=A_{n-j}/A_{n-1}\) at the node. We may assume \(H\ge3\); the lower heights are included in the one-long-column theorem. With \(w_j=(rV_j-V_{j-1},uV_j)\), the [exact reverse transfer](angular-two-cut.md) is an ordinary rotation after stretching the first coordinate by \(1+3/(n-j)\). If \(w_j^*=(\cos(j\theta),\sin(j\theta))\), telescoping the products past one changed stretch at a time gives
\[
 \|w_j-w_j^*\|\le P-1,\quad \|w_j\|\le P,\qquad
 P=(1-K/n)^{-3},\qquad P-1<0.00151 .                              \tag{1}
\]
Indeed the bounds on the marked factors in the product difference sum to the product of the stretches minus one. This estimate holds simultaneously for every \(j\le K\).

## The outer angular interval

Suppose \(\theta\le10^{-3}\). Write \(\Delta^n_k\) for the change in the empty mixed quotient when the second height increases from \(k-1\) to \(k>H\), and \(\Delta^*_k\) for its free counterpart. The raw row formula gives
\[
 |ru\theta(\Delta^n_k-\Delta^*_k)|
 \le (P-1)\left(\theta\sum_{j\le H}|A_j|+
        H\theta |A_k|+\theta\sum_{j\le H}|A_j A_{k-j}|\right)<13(P-1).
\]
Here \(\theta/u<1.001,\ \sum_{j\ge1}|A_j|<5.2/u\) and
\(ku|A_k|\le (9/4)^{2/3}<1.8\) follow from the [Jacobi envelope](free-frequency-cutoff.md). When \(H\theta\ge1\), the [free Bessel increment estimate](free-small-angle.md) gives \(ru\theta\Delta_k^*>0.09-56\theta\ge0.034\), larger than the transfer loss.

When \(H\theta<1\), the same free proof gives \(A_j>11/16,\ U_{j-1}/j>5/6\) for \(2\le j\le H\) with the weak inequalities also sufficient. The finite reverse comparison \(V_j\ge U_{j-1}\) holds in the first quadrant. For every \(k>j\), the [semicircle covariance bound](angular-two-cut.md) gives \(|(A_k-A_jA_{k-j})V_k|\le Pj/2\), strictly smaller than the first term \(A_jV_j\). When \(j=1\), use \(A_1V_1=r>P/2\). This also covers first heights one and two in the empty-group increment induction. The exact diagonal identity and summation of the positive increments prove the strict empty sign at every present pair.

For each of the three nonempty original masks, the free individual pair divided by its limiting multiplicity \(m=1,2,1\) is at least \(1/64-10\theta\), by the [pointwise estimate](free-small-angle.md). The absolute mask values satisfy \(|F_j|/(mu)\le3/7+u/4<0.43\) here. Thus replacing all three free reverse factors with finite ones costs at most \(3(0.43)(P-1)/r<0.002\) per normalized pair. The drift in the first mask is unchanged. The second-mask drift increases because \(b>0\). The two-short drift loses only \(3u^2/[4(n-1)]<10^{-6}\). Every present original pair therefore stays strictly positive.

## The remaining upper nodes at large second frequency

Suppose \(r\ge1/2,\ Y\ge2000\). When \(X\le17/20\), on the first cut \(r>23/24,\ H\theta<1\). The [short-first proof](free-scaled-polynomials.md) and the reverse comparison give \(A_jV_j\ge5j/8\), including \(j=1\). The same \(Pj/2\) covariance loss shows that every empty pair is strictly positive. For \(X\ge17/20\), write \(S_{D,n}=\sum_{j=1}^D A_j V_j/r\). Equation (1) gives
\[
            ru^2 |S_{D,n}-S_D^*|\le(P-1)\min(Du,5.2),\qquad D\le K .
\]
In particular \(r u^2 S_{K,n}>0.9\) since the [large-frequency free estimate](free-frequency-cutoff.md) is at least \(2r-8\sqrt2/(\pi\sqrt Y)\). For \(17/20\le X\le4\), the free Fejér lower bound is \(\min(X^2/(16\pi^2),3/40)\). On this interval the minimum divided by \(X\) is at least \(0.85/(16\pi^2)\), so \(ru^2 S_{H,n}>0.0038X\). The normalized triple, multiplied by \(ru^3\), costs at most
\[
                   P\min(X,5.2)\cdot5.2 .
\]
This follows by summing the first forward Jacobi factor through \(H\), the other through \(K\), and using \(u|V_k|\le P\). Thus for \(H<K\) the complete empty quotient times \(ru^3\) exceeds \(X[0.0038(K-1)u-5.2P]>0\). When \(X\ge4\) the free lower bound for the first prefix exceeds \(3/40\), and its loss is below \(5.2(P-1)\). The scaled triple costs at most \(P(5.2)^2\); the two singles exceed \(0.067(K-1)u\), again proving strict positivity.

For the grouped decorated masks \(|F_j|\le1.6u\) and \(\sum_j|F_j|<41\) as in the [finite upper bound](finite-upper-frequency.md). Replacing the single free prefix \(B^*_{G,H}>H/8\) by its finite-rank version costs at most \(3.2H(P-1)+4H/n\) by (1) and the change in the raw drifts. Hence \(B_{G,H,n}>H/9\), using \(n\ge6000\). The remaining second prefix corrections cost at most \(83H/u\) by \(r^{-1}\le2\) and \(u|V_j|\le P\). The triple costs at most \(2P(1.6u)H(5.2/u)/u<17H/u\). Counting the residual raw drifts as in the finite upper proof gives
\[
 Q_{G,H,K}>(K-H-1)H/9+(H-2)(H-1)/4-100H/u>0.
\]
The last inequality uses \(Y\ge2000\), and the exact diagonal reduces \(H=K\) to \(H=K-1\).

Finally, at \(K\ge2\,001\,000\) and \(\theta>10^{-3}\) we have \(K\sin\theta>2000\) by \(\sin t\ge t-t^3/6\) at \(t=10^{-3}\). These upper nodes and the small outer angle are now proved. The [finite central theorem](finite-central-cutoff.md) covers \(r\le1/2\). With all present mixed groups strict and the known single-long and short-only signs, the alternating-node count gives the stated full-board root theorem. If all weights vanish, the original Jacobi row gives the same root count.

There is also a height-independent index bound on the remaining upper angular edge. If \(K\ge2\,001\,000\) and a positive node has index \(i\ge1\,000\,000\,001\) from the right, every present sign holds. Indeed \(nu>2in/(n+3/2)>2\cdot10^9\) by the [same-index bracket](dyck-interior-nodes.md) and \(n\ge2i\). If \(Ku<10^6\), this forces \(K/n<1/2000\), covered by the whole-board theorem. The complementary frequencies are covered by the [unrestricted-height finite bound](finite-upper-frequency.md). This implication concerns these specified indices; smaller indices and height pairs outside the proportion theorem retain their separate obligations.
