# A uniform index cutoff for two weighted Schubert columns

Let \(r=\cos\theta>0\) be an actual zero of \(A_n=P_n^{(1,1)}/(n+1)\), counted from the right. Put \(u=\sin\theta\) and \(\nu=nu\). For all \(1\le H\le K<n\), all present mixed groups of \(1^p,2^q,H,K\) have their strict outward signs at this node if \(\nu\ge2650\). The signs therefore hold at every positive node of index at least **1021**, without any restriction on the heights or the independent finite nonnegative weights. The lower indices still require their separate bounds.

The [central theorem](central-mid-ranks.md) covers \(r\le1/2\). For \(r>1/2\), the [high second-frequency theorem](upper-500-and-225.md) covers \(K\le n/2\) with \(Y=Ku\ge225\), and also \(K>n/2\) because \(\nu/2>500\). Thus take \(K\le n/2\) and \(Y\le225\) below. Heights \(K\le86\) and first heights \(H\le2\) are already covered. Write \(X=Hu\).

We use three regions. For \(X\le17/20\) the actual pairs are positive individually. For \(X>17/20\) and \(Y\ge38\) the actual increments in the second height are positive. For the remaining \(Y<38\) use the compact free margins with a transfer error proportional to \(Y/\nu\). This last comparison uses the spectral frequency directly.

## Reverse transfer through the compact frequency range

Write \(V_j=A_{n-j}(r)/A_{n-1}(r)=\gamma_j(U_{j-1}+E_j)\), with \(U_{j-1}=\sin(j\theta)/u\). The [reverse bounds](upper-forward-450.md#reverse-states-and-the-legendre-deficit) give
\[
 1\le\gamma_j\le(1-j/n)^{-3/2},\qquad
 |uE_j|<3.4ju/\nu^2 .
\]
Consequently
\[
 \big|uV_j-\sin(j\theta)\big|<c\,ju/\nu\qquad(1\le j\le K),
 \tag{1}
\]
with \(c=1.7\) when \(Y\le225\) and \(c=1.54\) when \(Y\le38\). Indeed the amplitude change is bounded by the secant slope of \((1-t)^{-3/2}\) on \([0,Y/\nu]\) times \(j/n\). The residual adds at most \(3.4 (1-Y/\nu)^{-3/2}/\nu\) to that slope. We will also use
\[
 u|V_k|\le P(ku),\qquad
 P(T)=(1+1.7/\nu)(1-T/\nu)^{-3/2},\quad P(225)<1.15,\quad P(38)<1.023 .
 \tag{2}
\]
The first inequality follows from the reverse state bound since \(k\le n/2\).

For \(r\ge63/64\) and \(Y<38\), \(\nu\ge2650>64Y\) gives the [outer-proportion theorem](../../../phase-ten/schubert/outer-true-proportion.md). In the other angles and with \(K\ge87\), \(Y<38\) leaves only the free bands \([3/4,15/16]\) and \([15/16,63/64]\), because \(87\sqrt{1-(3/4)^2}>38\). We use the functions \(C_A,M_A,C_F,M_F\) of [the rank-118 transfer](short-proportion-118.md#weighted-transfer-over-the-compact-bands). Its discrete moment and mass sums are independent of the rank assumption. In its whole-group error inequality (5), insert the present \(\delta=1.54Y/\nu\). The two error bounds, per unit of \(K\), become
\[
 \frac{1.54}{\nu ru^2}(Y M_A)(1+2C_A/Y),\qquad
 \frac{1.54}{\nu ru}(Y M_F+ M_F C_A+C_F M_A)+\frac{3Y}{8(\nu-u)}.
 \tag{3}
\]
The archived free bounds per unit \(K\) exceed \(0.383\) and \(0.509\) in the respective bands, for \(X>17/20\) and \(Y<38\). The underlying [compact-domain coverage](../../../phase-ten/schubert/free-all-to-finite.md#three-rational-angular-bands) extends to \(Y<128\).

For (3), on a frequency interval \(a\le Y\le b\), use the upper endpoint in \(Y M_A=4\sqrt Y-(4\sqrt2-2)+2u\) and \(Y M_F=2\beta\sqrt Y-2.4T^2+1.6Tu\), where \(T=(\beta/1.6)^{2/3}\). The value of \(\beta\) is 18 in the first band and 11 in the second, as in the rank-118 estimate. Upper-bound \(u\) from the left angular endpoint. The ratio \(C_A/Y\) decreases because its mass integrand decreases. The moments \(M_A,M_F\) also decrease in \(Y\) here at fixed \(K\), since \(Y>9T/4\) and \(\sqrt Y>(4\sqrt2-2)/2\). To bound them uniformly use \(K=87\) in their subleading terms. For the marked expression use the smallest possible \(Y\) in that angular band for both moments, with the mass bounds \(2+2\sqrt2\) and \(\min(4.8T,18)\). The two upper bounds on the marked mass come from the integral for \(C_F\) and [the rank-256 estimates](../../../phase-ten/schubert/short-proportion-256.md#retaining-the-three-piece-triangle). For the empty group split the last angular band at successive frequencies \(25,32,35,75/2\). Taking the smaller endpoint values of \(ru^2,ru\) in each angular band gives the following exact upper comparisons.

| Angular band in \(r\) | Empty transfer per \(K\) | Marked transfer per \(K\) | Free margin per \(K\) |
| --- | ---: | ---: | ---: |
| \([3/4,15/16]\) | \(<0.15\) | \(<0.365\) | \(>0.383\) |
| \([15/16,63/64]\) | \(<0.508\) | \(<0.475\) | \(>0.509\) |

## Short first height

For \(X\le17/20\) and \(H\ge3\) we have \(u\le17/60\) and \(r\ge\sqrt{1-(17/60)^2}\). The [first-quadrant and covariance estimates](upper-forward-450.md#empty-cuts) give \(A_j V_j\ge5j/8\) and \(|A_k-A_jA_{k-j}|\le ju/2\) for \(j\le H\) and \(j<k\). By (2) the latter loses less than \(1.15j/2\) after multiplication by \(V_k\), proving strict empty pair signs.

For each original marked mask, the [short-first margins](short-proportion-118.md#the-short-first-strip-and-the-large-frequency-increments) before division by \(r\) exceed \(0.01848\). They use upper bounds \(Xu/2\) on the early mask and \(0.93u\) on the late one. Write \(T_k=ku\). Through \(T_k=20\), (1) gives total single and triple loss at most
\[
 \frac{1.7}{\nu}\left(\frac{X^2}{2}+(0.93+X/2)T_k\right)
        +\frac{3u^2}{4(n-1)}<0.0177 .
\]
Beyond 20 use the [marked and ordinary tails](upper-forward-450.md#decorated-cuts-and-tails). The two late terms then cost at most
\[
 \frac{1.7}{\nu}\left(\frac{11}{\sqrt{T_k}}+
                \frac{X T_k}{(T_k-X)^{3/2}}\right),
\]
where the ordinary tail is bounded by \(2(T_k-X)^{-3/2}\). Adding the same early and drift bounds gives less than \(0.0021\). This proves the marked pair signs in the entire short-first region.

## Actual increments from second frequency 38

Let \(k>H\) and \(T_k=ku\ge38\). The case \(X\le17/20\) was covered pairwise. In the other cases, the empty increment in units \(ru^2\) is \(ru^2S_{H,n}\) plus the late covariance term. By the [ordinary convolution bounds](short-proportion-118.md#the-short-first-strip-and-the-large-frequency-increments), the absolute late loss is bounded by any applicable expression in
\[
 P(T_k)\,4X/(T_k-X)^{3/2},\quad
 P(T_k)\,(2X+60)/T_k^{3/2},\quad
 P(T_k)\,(2/\sqrt{T_k}+60/T_k^{3/2}).
 \tag{4}
\]
Use the first only for \(X\le8\), so the ordinary tail bound is valid. In (4) the factors \(P(T_k)/(T_k-8)^{3/2}\), \(P(T_k)/T_k^{3/2}\), and \(P(T_k)/\sqrt{T_k}\) decrease through \(T_k=225\), by logarithmic differentiation. Thus one can insert \(T_k=38\) and \(P(38)<1.023\).

For \(17/20<X\le1.5\) the actual prefix exceeds \(X^2/10\) by the [first-quadrant estimate](upper-forward-450.md#empty-cuts). For \(1.5\le X\le3.5\) the free prefix exceeds \(0.0613X\), and for \(3.5\le X\le5\) it exceeds \(0.215\), by the [Fejér bound](upper-500-and-225.md#the-free-first-cut-bounds). Their transfer cost is at most \(6.4X/\nu+87\sqrt X/\nu^2\) in these units. In all three cases the actual prefix exceeds \(0.04X\), whereas the first loss in (4) is below \(0.025X\).

For larger \(X\), the [Legendre deficit and Abel bound](upper-forward-450.md#empty-cuts) give the lower prefix bound
\[
 \tfrac12\left[2-3.35(1-X/\nu)^{-3/2}/\sqrt X -5/\nu-87\sqrt X/\nu^2\right].
\]
The amplitude term decreases up to \(X=225\) since \(X<\nu/4\), and the state error is at most \(1305/\nu^2\). On the four bands \([5,8],[8,12],[12,22],[22,225]\) this gives respective lower bounds \(0.246,0.403,0.51,0.63\). The applicable late losses in (4) are respectively below \(0.200,0.368,0.455,0.596\). Hence the empty increments are strict.

For a marked increment the true first-cut term \(B_{G,H,n}\) is greater than \(0.188H\). To see this start with the [free bound \(H/5\)](upper-500-and-225.md#the-free-first-cut-bounds) and use (1). The [first moments](upper-500-and-225.md#the-forward-range-yge225-kle-n2) bound \(\sum_{j\le H} j|F_j|/H\) by \(0.8(X+u)\) for \(X\le8\), and by \(22/\sqrt X\) otherwise. Multiplying the moment by \(1.7/(r\nu)\) and allowing \(4/n\) per unit of \(H\) for the drift costs less than \(0.012H\).

To bound the late marked difference, split each pair at \(ju=5T_k/8\). At physical frequencies \(su\ge23.75\) the mask admits \(|F_s|/u\le7(su)^{-3/2}\), and at \(su\ge38\) it admits coefficient 6.4. Both follow from the [same derivative and shift bounds](upper-forward-450.md#decorated-cuts-and-tails). For a threshold \(z\), use \(u<0.867\) and \(tu\ge su-2u\) for the shifted degrees \(t\). The common cost is at most
\[
 \left(\frac{z}{z-1.734}\right)^{3/2}
 \left[3\left(\sqrt3+\frac3{z-1.734}\right)+0.867/2\right](su)^{-3/2}
\]
in units of \(u\), covering three first masks and the ordinary shift in the combined group. On the early side of the split use \(|F_j|/u\le1.6\) and \(|A_{k-j}|\le2[(k-j)u]^{-3/2}\). Therefore \(|F_j A_{k-j}|/u\le14.2 T_k^{-3/2}\) on both sides, by \(7/(5/8)^{3/2}<14.2\) and \(3.2/(3/8)^{3/2}<14.2\). The same bounds apply to the exceptional first-mask-only pair of the combined group. The whole late difference thus costs at most
\[
 \frac{(6.4+14.2)P(T_k)}{r T_k^{3/2}}H
 \le\frac{41.2\cdot1.023}{38^{3/2}}H<0.181H .
\]
This is strictly smaller than the actual first-cut contribution.

Starting at \(K\le86\), use the direct compact sign or the short-first sign wherever applicable, and the proved positive increments at all other second heights. The equal-height identity \(Q_{K,K}=Q_{K-1,K}\) covers the diagonal. This gives the strict mixed signs at each tested node.

Finally the [same-index Sturm comparison](../../../phase-ten/schubert/all-order-jacobi-phase.md#one-complex-perturbation-bound-for-every-node) gives \((n+3/2)\theta\ge c_i>i\pi\) for the \(i\)-th positive Jacobi zero, using the positive Sturm potential. For \(r>1/2\), \(\theta<\pi/3\) and \(u/\theta\ge3\sqrt3/(2\pi)\). Thus \(\nu> (3\sqrt3/2)(i-1/2)\), which exceeds 2650 at \(i=1021\). The [rational checker](check_large_node_index.py) verifies the numerical comparisons.
