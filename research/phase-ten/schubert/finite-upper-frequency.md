# A uniform finite-rank cutoff on the upper Jacobi spectrum

Let \(r=\cos\theta\ge1/2\) be any positive zero of \(A_n\), \(u=\sin\theta\), and \(1\le H\le K<n\). If
\[
                              K u\ge 10^6,                          \tag{1}
\]
then every present mixed group of \(1^p,2^q,H,K\) has its strict outward node sign, for every choice of short columns and independent finite nonnegative weights. In particular no lower bound on the first frequency \(Hu\) is required. Together with the [finite central theorem](finite-central-cutoff.md), this excludes every node of every second height in (1): when \(r\le1/2\), (1) already implies \(K\ge30\,000\).

Put \(\nu=nu\), which exceeds \(10^6\) under (1). The [Jacobi envelopes](free-frequency-cutoff.md) are \(\sum_{j\ge1}|A_j|<5.2/u\), \(|A_j|\le(9/4)(ju)^{-3/2}\), and \(\sum_{j\ge1}|D_{j,1}|<13\) from the [single-column estimates](../../phase-nine/schubert/short-prefix.md). The identities \(D_{j,2}=D_{j,1}+rD_{j-1,1}+u^2A_{j-2}/4,\ D_{j,12}=D_{j,1}+u^2 A_{j-2}/4\) imply that the sum of absolute values of each grouped \(F_j\) at its admitted rows is below 41, including the first-mask-only row \(j=2\). Indeed the bound for the combined group is \(3\cdot13+(u^2/4)(1+5.2/u)<41\).

## Reverse states and the empty single cuts

Use \(V_d=A_{n-d}/A_{n-1}=\gamma_d(U_{d-1}+E_d)\) in the [orthonormal recurrence](../../phase-nine/schubert/central-all-ranks.md). Its state step differs from rotation by an operator of norm at most \(b_k+e_k r/u\), \(k=n-d\). For \(d\le n/2\), the bounds \(e_k<3.2/n^2,\ b_k<7/n^3\) imply an error \(<3.3/(n^2u)\) per step. Telescoping the product, with norm at most \(\exp(3.3d/(n^2u))\), gives
\[
 \gamma_d<2.83,\quad \gamma_{d+1}-\gamma_d\le9/n,\quad
 |E_d|<3.4d/(n^2u^2),\quad u|V_d|<2.9 \qquad(d\le n/2).
\]
Through \(d\le2n/3+2\) one instead has \(\gamma_d<5.4,\ e_k<7.1/n^2,\ b_k<22/n^3\), by the [longest-piece argument](finite-central-convolution.md), which depends only on the index. This yields \(u|V_d|<5.5\) since the stretch product has norm at most \(\exp(7.2d/(n^2u))\). On the same range the unnormalized state \((rV_d-V_{d-1},uV_d)\) has norm below 28 by the [exact stretch product](angular-two-cut.md). The recurrence
\[
 V_{d+1}=r V_d+(1+3/(n-d))(rV_d-V_{d-1})
\]
therefore gives \(|V_{d+1}-V_d|<34\) and \(|W_d|=|V_d-rV_{d+1}|<34\) whenever these indices are used. Here \((1-r)/u\le1\) and \(u^2|V_d|\le5.5\).

With \(S_{D,n}=\sum_{j\le D} A_j V_j/r\) as before, at every \(D\) with \(Du\ge17/20\),
\[
                              u^2 S_{D,n}>0.0035 .                   \tag{2}
\]
It suffices first to compare the forward half with \(S_D^*\). Its free error about two satisfies \(|u^2 S_D^*-2|<7.3/\sqrt{Du}\): use the absolute integration-by-parts bound \(8\sqrt2/(\pi r\sqrt{Du})\) in the [free formula](free-frequency-cutoff.md) for \(Du\ge1\), and \(0\le u^2 S_D^*\le4\) below one. As in the [central summation by parts](finite-central-cutoff.md), inserting \(\gamma_i-1\) costs at most \(198\sqrt{Du}/\nu\). The \(E_i\) contribution is below \(87\sqrt{Du}/\nu^2\), since \(r^{-1}\le2\) and \(\sum_{i\le D}i|A_i|<4.5\sqrt D/u^{3/2}\). Hence
\[
             |u^2(S_{D,n}-S_D^*)|<199\sqrt{Du}/\nu\qquad(D\le n/2).
\]
For \(17/20\le Du\le22\), the free Fejér lower bound is at least \(\min\{(Du)^2/(16\pi^2),3/40\}\) for \(D\ge2\). After subtracting \(199\sqrt{22}/10^6\) it still exceeds \(0.0035\). If \(D=1\), \(S_{1,n}=1\) exactly. For \(Du\ge22\), the free lower bound \(2-7.3/\sqrt{22}\) exceeds \(0.44\); the loss is at most \(199/\sqrt{2\nu}<0.141\).

For \(D>n/2\) use exact reflection, including the empty prefix at zero. The Fejér formula gives \(u^2 S_j^*<3.54\) at every short cutoff. Indeed for \(\phi=2\theta\le2\pi/3\) the normalized sine ratio, whenever negative, has magnitude at most \(4/(3\sqrt3)\), since \((m+1)\phi>\pi\) and \(\sin\phi/\phi\ge3\sqrt3/(4\pi)\). The total Fejér weight is at most four. The reflected prefix thus has normalized value below \(3.54+0.141\), while the full value exceeds \(4-24/n\). This proves (2).

## Empty pairs when the first frequency tends to zero

Write \(X=Hu\). If \(X\ge17/20\), the two singles in the empty quotient total at least \(0.0035(K-1)/u^2\) for \(H<K\). For its three-piece term use the [three integer regions](finite-central-convolution.md): the normalized longest piece is bounded by \(5.5/u\), and each of the other two lengths sums absolutely to less than \(5.2/u\). Thus its magnitude is below \(3\cdot2\cdot5.5(5.2)^2/u^3<900/u^3\), which is absorbed under (1).

Suppose \(H\ge3,\ X\le17/20\). We have \(r>23/24,\ H\theta<1\), \(H<n/6\). For every \(j\le H\), \(A_jV_j\ge5j/8\). At \(j\ge2\) the [short-first estimate](free-scaled-polynomials.md) gives \(A_j>3/4,\ U_{j-1}/j>5/6\), and the [first-quadrant reverse comparison](angular-two-cut.md) gives \(V_j\ge U_{j-1}\). At \(j=1\) use \(A_1V_1=r\).

For each fixed \(j\), on \(j<k\le n/2\) telescope \(A_k-A_{k-j}\) into \(j\) first differences. Their total absolute mass over all positive degrees is below 20, using \(A_m-A_{m-1}=D_{m,1}+(r-1)A_{m-1}\), the preceding envelopes and \(1-r\le u^2\). Since \(|V_k|\le2.9/u\), this part costs at most \(58j/u\). On \(k>n/2\) set \(l=n-k\). Then
\[
 (A_k-A_{k-j})V_k=A_l(V_l-V_{l+j}).
\]
Every reverse index is at most \(n/2+H\le2n/3\). The step bound 34 makes this part less than \(177j/u\). By the same split, \(\sum_{j<k\le K}|A_{k-j}V_k|<(2.9+5.5)5.2/u^2<45/u^2\). Using \(|1-A_j|\le j(j+3)(1-r)/4\le j^2u^2\), it follows that
\[
  \sum_{j<k\le K}|(A_k-A_jA_{k-j})V_k|
             <235j/u+45j^2<274j/u .
\]
The positive first term in this same row is at least \(5(K-j)j/8\), and \((K-j)u\ge10^6-17/20\). Division by \(r>0\) preserves the sign. This proves the empty quotient also in the small-first-frequency case.

## All three decorated groups

The actual single correction \(C_{G,D,n}=\sum F_j V_j/r\) has absolute value at most \(1400/u\) at every \(D\). On the first half use \(2(2.9)(41)/u\). On the other half write \(F_j V_j=A_l W_l^{G}\), \(l=n-j\). For the first raw mask \(W_l^G=W_l\). The second and the two-short raw masks give \(W_l+r W_{l+1}+u^2V_{l+2}/4\) and \(W_l+u^2 V_{l+2}/4\) respectively. Thus every grouped modulus is below 104, giving an additional \(2(104)(5.2)/u\).

The full first-cut quotient \(B_{G,H,n}\) exceeds \(H/9\) at every \(H\ge3\). If \(H\le n/2\), its change from the [free bound \(B_{G,H}^*>H/8\)](free-frequency-cutoff.md) costs at most
\[
                   H(738/\nu+790/\nu^2+4/n).
\]
The first term bounds \((\gamma_H-1)\sum|F_j|/(ru)\). The second bounds \(\sum|\gamma_j F_j E_j|/r\) by the uniform half-range estimate. The third is the exact drift change due to \(\alpha-2=3/(n-1)\). If \(H>n/2\), the per-pair constant drifts are \(1,\alpha b,1-\alpha u^2/4\) with \(b=1-5u^2/4\ge1/16\). The grouped total is at least \(0.60(H-2)\), and the loss \(1400/u\) makes no difference to the claimed bound since \(Hu>\nu/2\).

The decorated three-piece term is bounded by \(200H/u\) for every \(H\). For \(H\le n/3\) at fixed \(j\), at least one of \(k-j,n-k\) is at least \(n/3\). Reverse that factor and sum the other forward factor absolutely. The raw or combined mask at \(j\) has magnitude at most \(1.6u\) by \(|D_{j,1}|\le3u/7\) and its exact shifts, including the exceptional second row. Counting both possible large pieces costs at most \(2\cdot2(1.6u)H(5.5/u)(5.2/u)<200H/u\). For \(H>n/3\) choose the first piece among \(j,k-j,n-k\) that is at least \(n/3\). When \(j\) is short its mask sums absolutely to at most 41. When \(j\) is the largest, its reverse mask costs at most 104 and the other two forward pieces sum absolutely. The three regions together cost at most
\[
                 [2\cdot2(41)(5.2)(5.5)+2(104)(5.2)^2]/u^2
                       <11\,000/u^2 < H/u .
\]
The fixed second numerator multiplies the estimate by \(1/r\), already included in the factors 2.

Finally the first singles and their part of the drift give \((K-H-1)B_{G,H,n}\). The remaining drift is at least \((H-2)(H-1)/4\) by the same triangle count as in the [central cutoff](finite-central-cutoff.md), now with positive second-mask drift. The remaining second singles cost at most \(1400H/u\). Every decorated quotient therefore exceeds
\[
       (K-H-1)H/9+(H-2)(H-1)/4-1600H/u>0,
\]
where the final inequality follows from \((H-2)(H-1)/4\ge H^2/9-3H/4\) and (1). The exact equality of the two triangles at \(H=K\) and \(H=K-1\) handles the diagonal. Heights below three are included in the single-long-column theorem. This completes the node-sign proof.
