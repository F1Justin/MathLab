# The central Jacobi spectrum from ranks 513 through 1500

At every positive zero \(0<r\le1/2\) of \(A_n=P_n^{(1,1)}/(n+1)\), for \(513\le n\le1500\), every present physical mixed group of \(1^p,2^q,H,K\) has the strict outward sign. The argument permits independent nonnegative finite weights. The [height-86 theorem](../../short-height-interlacing/schubert/double-through-86.md) and the one-long-column theorem supply \(K\le86\) and \(H\le2\). For \(H=K\), use the exact triangle for \(H=K-1\). Below we prove the remaining ordered cases \(3\le H<K\), \(87\le K\le1499\).

## Reverse coefficients at the smaller ranks

Retain the notation of the [central Legendre proof](central-prefix-legendre.md), with \(u=\sqrt{1-r^2}\), \(V_d=\gamma_d(U_{d-1}+E_d)\) and \(g_D(M)=(M/(M-D+1))^{3/2}\). At every positive central node \(1/r\le n+3/2\). For \(n\ge513\), the step bounds become
\[
 |E_d|/r\le L_d(n)d/n^2,
 \qquad
 L_d(n)=\begin{cases}14,&2d\le n+28,\\36,&2d>n+28,\end{cases}
 \qquad 3d\le2n+6.
\]
Indeed, for the short range \(k=n-d\ge n/2-14\) the recurrence formulas give \(e_k<3.4/n^2,\ b_k<7.2/n^3\). In the longer range \(k\ge n/3-2\) they give \(e_k<7.1/n^2,\ b_k<22/n^3\). One can check both sets using \(e_k\le q_k/(1-q_k)^2\), \(b_k\le(q_k-q_{k+1})/[2(1-q_k)]\) and their exact denominators. With \(u>0.866\), the norm of the per-step perturbation is less than \(11.2r/n^2\) and \(30.5r/n^2\), respectively. The accumulated values of the step bound times \(d\) are smaller than \(0.006\) and \(0.020\). Telescoping the product and using \(e^t\le(1-t)^{-1}\) in the resulting error gives the stated constants. The verifier checks these numerical inequalities directly. [Reverse state normalization](../../../phase-nine/schubert/central-all-ranks.md#L7-L25) · [Node distance and recurrence formulas](../../../phase-ten/schubert/finite-central-convolution.md)

## Sharper lower bounds for the single prefixes

For the empty group, let \(s_D=u^2S_D^*\) be the free prefix, and write its deficit as \(2-s_D\). For \(D\le28\) we bound this deficit using Bernstein lower bounds for the exact even polynomial \(s_D\) on \(r^2\in[0,1/4]\). Otherwise the Legendre argument gives \(2-s_D\le5.4\sqrt{2/(3D+2)}\). For \(D\le n/2\), summation by parts gives
\[
 u^2 S_{D,n}\ge2-\gamma_D(2-s_D)-14\gamma_D(4.32)\sqrt D/n^2.
\]
The positive differences of \(\gamma_j\) multiply nonnegative free deficits. For reflection we use the [exact identity](central-prefix-legendre.md) with total \(4n(n+1)/[(n+3)(n+4)]\). The first-half upper bound is \(2+21.6/\sqrt n+172\sqrt{n/2}/n^2\), so every reflected prefix is larger than \(0.98\) at \(n\ge513\).

For an adorned group the free correction \(C_G^*\) lies in \([-11/2,22/3]\). To see the sharper upper endpoint, the combined correction is \(C_1^*+Q_0^*-1-bD^*\). Here \(|C_1^*|\le4\), \(Q_0^*\le8/3\) by the Legendre bound, \(0\le D^*\le20/3\), and \(-1/4\le b\le1/16\). The one-mark and two-mark corrections satisfy the same common interval. Its width is less than 13, so Abel summation and the central mask estimate \(|F_j|\le7j^{-3/2}\) give the change bound
\[
 e_D(M)=13(g_D(M)-1)+14 L_D(M)g_D(M)\sqrt D/M^2
\]
for every \(n\ge M\) with \(3D\le2M+6\). For the dressed first cut this gives \(B_{G,H,n}\ge b_H-e_H(M)-H/M\) on the forward range, taking \(M\ge2H\). Here \(b_H\) is the same free first-cut bound as in the [directed height comparison](central-prefix-legendre.md#directed-height-comparison-from-rank-1501). In the reflected range use \(0.49(H-2)-31\), as shown next. [Free correction formulas and bounds](../../../phase-nine/schubert/central-all-ranks.md#bounded-free-partial-sums)

To bound \(C_{G,K,n}\) for \(K>n/2\), subtract the reflected prefix of length \(D=n-1-K\) from the positive full correction. In the notation of the [reflected single-column calculation](../../../phase-nine/schubert/central-all-ranks.md#the-actual-finite-prefixes), the free reflected prefix uses \(T_D,L_D,P_D\). With \(0\le T_D\le8/3\), \(-1\le L_D\le13/3\), \(-2\le P_D\le14/3\), its three grouped partial sums lie in \([-29/6,15/2]\). The common \(\gamma_l\) multiplier therefore costs at most \((37/3)\gamma_D-29/6\). For the shifts, \(\gamma_{l+i}-\gamma_l\) is nonnegative and increasing in \(l\), since \(\log\gamma_l\) is convex and increasing. As \(D+2\le n/2+1\), its maximum is bounded by \(9i/n\). The widths \(16/3\) and \(20/3\) of the free \(L_D\) and \(P_D\) bounds give a total shift cost at most \(78/n\), including the factor \(|b|,|y|\le1/4\). The short reverse error adds at most
\[
 14(11/4)\gamma_{D+2}(4.32\sqrt D+7.6)/n^2.
\]
These estimates imply \(C_{G,K,n}>-31\). If \(3K>2n+6\), then \(D+2<n/3\) so \(\gamma_{D+2}<1.84\), improving the lower bound to \(-19\). If \(K\le n/2\), the negative part is at most \(11/2+e_K(M)\) for a rank floor \(M\ge2K\). That bound is also less than 31. Thus 31 can be used across the forward–reflected boundary.

## The three-piece term and the height scan

The longest-piece argument of the Legendre proof uses three regions. At \(n\ge513\), the bounds \(\gamma_d<5.4\) and \(L_d\le36\) give absolute three-piece bounds of 331 for the empty group and 1259 for the adorned groups. For each region the error costs at most \(195(33\sqrt n+29)/n^2\) per unit shift. The free region bounds are \(304/15\) and \(77.4\), and the total adorned shift coefficient is at most \(11/4\). If \(3K\le2n+6\), we instead retain \(n-k\) as the reversed piece throughout. This uses a single lattice region, and the same bounds use \(g_K(M)\), \(L_K(M)\) and \(33\sqrt K+29\) at the rank floor \(M\).

For \(H\le28\), use the grouped \(F_j\) without expanding shifts. At each \(j\), define \(M_j\) and \(J_j\) as Bernstein upper bounds on \(|F_j|\) and \(|F_j U_{j-1}/r|\), respectively. The latter is an even polynomial; for the former, an odd mask is bounded by half the maximum of the even polynomial \(F_j/r\). The free interval over any consecutive lengths \(l\) costs at most
\[
 \tfrac83 M_j+\tfrac{19}5 J_j.
\]
This follows by separating \(\Im p_l\) and \(\Re p_l\) in \(\Im(z^j p_l)\), with \(p_l=z^l A_l\). The free prefix bound gives the interval bound \(8/3\) for the normalized imaginary part and \(\sum |A_l|<19/5\) for the real part. A monotone amplitude multiplier costs at most its last value times this bound. If the last factor is retained, there is one interval per row. The error adds at most \(L_K(M)g_K(M)K(19/5)M_j/M^2\). Otherwise select the longer of \(k-j,n-k\) as the reversed factor, cutting the row at \(k=(n+j)/2\). The two ranges are intervals with reversed index \(d\le(n+j)/2\le n/2+14\), and amplitude less than 3.1. Their sum costs at most
\[
 2(3.1)\left(\tfrac83 M_j+\tfrac{19}5 J_j+\frac{14(M+H)}{2M^2}\tfrac{19}5 M_j\right).
\]
Summing over rows gives the alternative bounds for the actual three-piece term. The verifier keeps the smaller applicable bound, denoted \(T\).

For each \((H,K)\), use the lower rank \(M_0=\max(513,K+1)\). For \(n\ge\max(M_0,\lceil(3K-6)/2\rceil)\) keep the last factor if useful. For ranks between \(M_0\) and that threshold, use the general three-piece and reflected bounds. Within each case, monotonicity of the amplitudes in the rank gives upper error bounds at the corresponding rank floor. Forward first cuts are evaluated at least at rank \(2H\), combining with the reflected bound when both ranges are possible.

The empty group has lower bound \((K-H-1)S_{H,n}+H S_{K,n}-T\), using the positive lower bounds already obtained for \(u^2 S_{H,n},u^2 S_{K,n}\). In every other group, the remaining drift after extracting the first cut is at least \((1/4-3/[8(M-1)])(H-2)(H-1)\). The common raw drift on the two-mark or combined triangle is at least \(1-\alpha/4\), with \(\alpha=2+3/(n-1)\). The weights of the remaining negative corrections sum to at most \(H-1\), including the exceptional first-mask row. Hence the adorned lower bound is
\[
 (K-H-1)\underline B_H+\left(\tfrac14-\tfrac3{8(M-1)}\right)(H-2)(H-1)
    -(H-1)S_K^{\rm neg}-T.
\]
The checker evaluates these bounds on all \(1,116,270\) height pairs. It rounds amplitudes, square roots and Bernstein upper bounds upward to a common integer scale of \(10^{12}\); the bounds for free first cuts and the remainder drift are rounded downward. All required lower bounds are strictly positive. [Directed integer checker](check_central_mid_ranks.py)

Combining this proof with the [all-node result through rank 512](finite-all-angular.md) and the [central result from rank 1501](central-prefix-legendre.md) gives the strict mixed sign at every central positive Jacobi node in every admissible rank. In the newly checked range, the four least certified lower bounds were \(153/25\), \(19412015917583/10^{12}\), \(16026327159223/10^{12}\), and \(24490549055121/10^{12}\) in physical group order. [Guarded replay](../verification/central-mid-rank-kanako.log)
