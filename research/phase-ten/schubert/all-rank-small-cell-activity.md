# All ranks and all Schubert heights at bounded total cell activity

Let \(B\) be any rank-\(n\) Ferrers board, with arbitrarily many long columns, and give **each cell** its own finite nonnegative weight \(w_e\). If
\[
              \sum_{e\in B}\frac{w_e}{1+w_e}\le \frac1{1000},
                                                                         \tag{1}
\]
then the weighted Schubert path polynomial has exactly \(n\) simple negative zeros. In the coordinate \(x=(1+t)/(1-t)\), the critical points of the **ordinary** normalized Jacobi row \(A_n\) strictly interlace it. More generally the following condition suffices, permitting correlated or externally specified weights on entire placements. Normalize their weights to a probability law, write \(J\) for the set of occupied rows, and require a positive empty placement weight and
\[
                         288\,\mathbb E(4^{|J|}-1)<1.                    \tag{2}
\]
The number of rows or rooks and the column heights do not enter the constants. In the usual column weighting, the sum in (1) is \(\sum_c H_c w_c/(1+w_c)\). The [sharper critical-point energy comparison](../verification/all-rank-small-cell-activity-review.md) permits \(1/23\) in (1) and \(9\sqrt3/2\) in place of 288 in (2).

## Uniform Jacobi amplitudes

Put \(u=\sin\phi,\ L_m=(1+mu)^{-3/2}\) and \(A_m=P_m^{(1,1)}(\cos\phi)/(m+1)\). For every \(m\), \(|A_m|\le\min(1,24L_m)\). At every interior critical point of \(A_n\) in the \(x\) coordinate,
\[
                           |A_n|\ge L_n/12.                             \tag{3}
\]
Here are explicit constants in the [Jacobi energy argument](../../priority-frontier/schubert/bounded_rook_density.md). By parity take \(0<\phi\le\pi/2\). Set \(Y=u^{3/2}A_m,\ q=(m+3/2)^2-3/(4u^2)\) and \(E=Y'^2+qY^2\), differentiating in \(\phi\). Then \(Y''+qY=0,\ E'=q'Y^2\ge0\). The even central value has magnitude \(\binom{2l}{l}/[4^l(l+1)]\), \(m=2l\), and the odd central \(x\)-derivative has magnitude \(m|A_{m-1}(0)|\). By induction on the central binomial ratio, \((4l+1)^{-1/2}\le4^{-l}\binom{2l}{l}\le(l+1)^{-1/2}\). Since \((m+1)^2\le q(\pi/2)\le(9/4)(m+1)^2\), these formulas give
\[
              \frac1{4(m+1)}\le E(\pi/2)\le\frac{18}{m+1}\quad(m\ge1).
\]
When \(mu\ge1\), \(q\ge(m+1)^2/4\), so \(|A_m|\le\sqrt{72}((m+1)u)^{-3/2}\le24 L_m\). For \(mu<1\) the normalized Gegenbauer integral gives \(|A_m|\le1\); this last bound also holds on the entire interval, including \(m=0\).

At an interior critical point of \(A_n\) one has \(nu\ge1\). In fact its derivative is a positive multiple of \(C_{n-1}^{5/2}\). In the Gegenbauer integral every base \(\cos\phi+i v\sin\phi\), \(-1<v<1\), has argument of magnitude at most \(\phi\); the real part of its \((n-1)\)-st power is positive in the interior when \((n-1)\phi<\pi/2\). Hence \(\phi\ge\pi/(2(n-1))\) at a critical point in the first quadrant, and \(\sin\phi\ge2\phi/\pi\). On the interval from this point to the center \(q>0\), so \(E'/E\le q'/q\) implies \(E(\phi)\ge E(\pi/2)q(\phi)/q(\pi/2)\ge1/[36(n+1)]\). At the critical point \(Y'=(3/2)\cot\phi\,Y\), and \(q+(9/4)\cot^2\phi\le4(n+1)^2\), using \(nu\ge1\). This gives \(|A_n|\ge [12((n+1)u)^{3/2}]^{-1}\ge L_n/12\).

## An interlacer for the entire weighted sum

For a fixed set \(J\) of \(d\) positive-time constraints, the path polynomial is
\[
 F_{n,J}=A_n+\sum_{\varnothing\ne I\subseteq J}(-1)^{|I|}
              \prod_{a=0}^{|I|}A_{i_{a+1}-i_a},\quad i_0=0,\ i_{|I|+1}=n,
\]
with the selected times in increasing order. For \(|I|=h\) at least one gap is at least \(n/(h+1)\). Bound the corresponding factor by \(24(h+1)^{3/2}L_n\), and all others by one. Thus at every Jacobi critical point
\[
    |F_{n,J}/A_n-1|\le 288\sum_{h=1}^d\binom dh(h+1)^{3/2}
                       \le288(4^d-1),
\]
using \((h+1)^{3/2}\le3^h\). Taking expectations under (2) preserves the sign there. At \(x=\pm1\) only the empty placement survives, because any nonempty constraint requires an up/down pair with factor \((x^2-1)/4\). The signs at these two endpoints and all \(n-1\) critical points therefore alternate. There is one zero in each of the \(n\) intervening open intervals; the polynomial has degree at most \(n\), so all are distinct and simple. Mapping back to \(t\) proves the negative-root statement.

For product cell weights the feasible set of placements is closed under deleting rooks. For any fixed set of cells \(S\), its simultaneous inclusion probability is at most \(\prod_{e\in S}w_e/(1+w_e)\). If \(S\) is feasible, keep each outside configuration compatible with the full \(S\), and sum the weights of all subchoices of \(S\) in the denominator; if \(S\) is infeasible the inclusion probability is zero. Expanding \(\prod_e(1+3\mathbf1_{\{e\ {\rm selected}\}})\) gives \(\mathbb E4^{|J|}\le\prod_e(1+3w_e/(1+w_e))\le e^{3/1000}\) under (1). Finally \(288(e^{3/1000}-1)\le864/997<1\), by \(e^x\le1/(1-x)\).

## Two arbitrary long weights with unrestricted short columns

For rank-\(n\) boards \(1^p,2^q,H,K\) there is also an **absolute** finite \(D\) such that every rank and all heights have simple negative zeros whenever the long weights \(a,b>0\) satisfy \(a^{-1}+b^{-1}>D\). Here \(p,q\), all short-column weights and the larger long weight are unrestricted; zero long weights are covered by the single-column theorem.

Indeed all four existing double groups already have strict outward node quotients when the second height is sufficiently large, and for all ranks \(n\ge2000K\). Consequently only finitely many quadruples of rank, height pair and positive Jacobi node remain, each with four groups. Heights below three merge with the short columns. Write the node coefficient of each short group as \(c+aU_H+bU_K+abM\) in the usual outward normalization. The short-only quotients \(c\) are nonnegative, and wherever the double group is present both \(U_H,U_K\) are strictly positive by the [all-height single-column theorem](../../phase-nine/schubert/all-heights.md). If a double group is absent it contributes zero. For the finite exceptional list take \(D\) to be the maximum of \(\max(0,-M)/\min(U_H,U_K)\) over its present groups, or zero on an empty list. Then \(aU_H+bU_K+abM>0\) whenever \(a^{-1}+b^{-1}>D\). This preserves the full Jacobi node count for every choice of the short data. The argument gives no evaluated numerical value for this second constant. [Unrestricted tall second height](double-large-height.md) · [All heights at the finite rank/height ratio](free-all-to-finite.md)
