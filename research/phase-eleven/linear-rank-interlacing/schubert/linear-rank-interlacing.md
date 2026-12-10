# A linear rank threshold for adjacent double-column Schubert rows

**Theorem.** There is an absolute constant \(C\) such that, whenever \(1\le H\le K<n\) and \(n\ge CK\), the rank-\(n\) Schubert board \(1^p,2^q,H,K\) strictly interlaces its empty-row extension. Both \(Z\)-polynomials have simple negative roots. The row difference \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces \(Z_n\). The conclusion is uniform over \(p,q\) and finite nonnegative column weights.

The same proof allows one nonnegative weight on each selected column set, shared by all of its feasible rook placements, with empty-set weight one. In particular, the rank can be a fixed sufficiently large multiple of the second height. This improves the [quadratic rank threshold](../../short-height-interlacing/schubert/short-height-interlacing.md).

## Comparison of adjacent ranks

Write \(x=\cos\theta\), \(u=\sin\theta\), \(a=e^{i\theta}\), \(h=\max(K,2)\), and \(A_m=P_m^{(1,1)}(x)/(m+1)\). Use \(D_m=uA_m'(x)/m\) and \(U_m=A_m+iD_m\). Let \(B_{m,0}=1,B_{m,1}=a\), with the backward Jacobi recurrence in the second index. Thus \(A_{m-j}=\Re(U_m\overline{B_{m,j}})\). In the cut expansion of the row, replace each last factor \(A_{m-j}\) by \(B_{m,j}\). This gives the complex amplitude \(L_m\) with \(F_m=\Re(U_m\overline{L_m})\). The free amplitude \(L\) uses \(a^j\) in place of \(B_{m,j}\). In terms of the groups of rook placements,
\[
 L_m=1+\sum_G w_G L_{m,G},\qquad L=1+\sum_G w_G H_G(a^2).
\]
Heights one and two are absorbed into the short-column families. Every mask then has at most four marks, and there are finitely many group types independent of \(p,q,n\). All estimates below use absolute implicit constants.

At an old root with \(L_n,L_{n+1}\ne0\), the ratio of the two complex values defining the rows is
\[
 Z=a(1-\epsilon q)\rho,\qquad
 \epsilon=\frac3{n+3},\quad q=\frac{iD_n}{U_n},\quad
 \rho=\frac{\overline{L_{n+1}}}{\overline{L_n}} .
\]
The rank-step identity gives \(|q|\le1,\ 0\le\Re q\le1\), and \(|a(1-\epsilon q)|\le1\). If \(L_n=C_0-iD_0\), the old root gives \(\Im q=C_0D_0/(C_0^2+D_0^2)\). It suffices to show that \(\Im Z>0\) at a first shared root as all group weights are scaled from zero. The phase identities, first-collision argument, and parity reduction to \(x\ge0\) are as in the quadratic-rank proof.

## Transfer estimates by cut length

Suppose \(n\ge10h\). Denote either \(B_{n,j}-a^j\) or \(B_{n+1,j}-B_{n,j}\) by \(E_j\), and put \(e_n=1/n\) or \(1/n^2\), respectively. The backward transfer is a product of rotations and independent stretches \(1+3/(n-j)\). Telescoping its first \(j\) factors bounds \(|\partial_\theta^k E_j|\ll j^{k+1}e_n\) for \(0\le k\le2\). The consecutive-rank difference uses the same product bound with stretch difference \(O(n^{-2})\). Since \(E_j(0)=0\) and \(E_j(-\theta)=\overline{E_j(\theta)}\), we get
\[
 |E_j|\ll e_n j\min(1,ju),\qquad
 |\Im E_j|\ll e_n j^2u,\qquad |\Re E_j|\ll e_n j^3u^2.              \tag{1}
\]

For a mask with first mark \(t\), the coefficient of the cut at \(t\) is \(-A_t\). At a later mark \(j\) the coefficient is \(-F_{j,J_{<j}}\). Two bounds on the latter coefficient will be used. Pairing the terms with and without the first cut \(t\) gives a factor \(A_v-A_tA_{v-t}\) in each pair, with \(v\le j\). The elementary semicircle covariance estimate is \(O(tv u^2)\), so \(|F_{j,J_{<j}}|\ll tju^2\). On \(x\ge0\) we also have \(|F_{j,J_{<j}}|\ll t/j\), by the Jacobi envelope and the long-segment argument in the [quadratic-rank proof](../../short-height-interlacing/schubert/short-height-interlacing.md#transfer-uniform-in-the-weights).

## Endpoint control at linear rank

Put \(S=\sum_{J\ne\varnothing}w_J\min J\) and \(Y=uS\), where the mask weights aggregate placements. For \(u\le c_0/h\), the free amplitude of a mask starting at \(t\) is \(-iut+O(thu^2)\). The first cut at \(t\) contributes a transfer error at most \(O(e_n t^3u^2)\) in the real part and \(O(e_n t^2u)\) in the imaginary part. For a later cut \(j\), multiply (1) by \(O(tju^2)\). Since \(ju\le c_0\), the respective errors are \(O(e_n t h^2u^2)\) and \(O(e_n t h u)\). Summing over the masks gives
\[
\begin{aligned}
 C_0&=1+O(huY),& D_0&=Y[1+O(hu+h/n)],\\
 \Delta C_0&=O(h^2 uY/n^2),& \Delta D_0&=O(hY/n^2).
\end{aligned}                                                       \tag{2}
\]
For \(c_0\) small and \(n/h\) sufficiently large, \(C_0^2+D_0^2\asymp1+Y^2\). Thus
\[
\begin{aligned}
 \Im q&\le\frac{Y}{1+Y^2}+O\!\left(hu+\frac hn\,\frac{Y}{1+Y^2}\right),\\
 |\rho-1|&=O(h/n^2),\\
 |\Im\rho|&=O\!\left(\frac{h}{n^2}\frac{Y}{1+Y^2}+\frac{h^2u}{n^2}\right).
\end{aligned}
\]
The numerator for the last estimate is \(\Delta D_0 C_0-\Delta C_0D_0\).

At a first collision with \(x>0\) there is also the paired root \(-x\). The logarithmic derivative at one satisfies \(2/u^2\le n(n+3)/4+nS/2\). As in the previous endpoint proof this yields \(3Y/[nu(1+Y^2)]\le9/10\) for \(n\ge30\), uniformly in the weights. It follows that
\[
 \Im\bigl(a(1-\epsilon q)\bigr)\ge \frac{n}{10(n+3)}u-O(hu/n),
 \qquad |\Im\rho|=O(hu/n).
\]
This excludes an endpoint collision for a sufficiently large absolute \(n/h\). The argument applies even when the extreme roots move to angles much smaller than \(1/n\).

## A transfer bound relative to each free group

Away from the endpoint take \(u\ge c_0/h\). First restrict to \(x\ge x_0>0\), with \(x_0\) chosen below. Write \(I_G=-\Im H_G(a^2)=xu Q_G^*\), where \(Q_G^*\) is the free quotient. We prove that the absolute error in each group, for the two choices of \(E_j\), is \(O(e_n h I_G)\).

If a group contains a short-column decoration, the first mark is at most two. By the \(O(t/j)\) cut coefficient bound, each placement has error \(O(e_n)\). The group has \(O(1)\), \(O(H)\), or \(O(HK)\) placements according to the number of selected long columns. Its free quotient is bounded below by an absolute constant times the same respective scale. For no long column this is explicit, and for one it is the [decorated single-column margin](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut). For two, use the three cases in the [double-column margin proof](../../../phase-ten/schubert/iterated-separated-flags.md#a-uniform-double-column-starting-margin). Bounded first height reduces to its uniform \(Q_G^*/K\) bound. For unbounded first height with \(Hu\to\infty\), the positive drift times \(KH-H(H+1)/2\) dominates the \(o(HK)\) error. For unbounded first height with \(Hu\) bounded, the free per-pair sign is uniformly bounded below as \(u\to0\). These cases give \(Q_G^*\gg HK\) including the finitely many small heights. The ratio of the error to \(I_G\) is \(O(e_n/u)=O(e_n h)\).

For an undecorated single-column group of height \(H\), the [free prefix estimates](../../short-height-interlacing/schubert/short-height-interlacing.md#the-rest-of-the-spectrum) give \(I_G\gg u\min(H^2,u^{-2})\) on \(x\ge x_0\). If \(Hu\le1\), summing the first bound in (1) costs \(O(e_n uH^3)\), which is \(O(e_n H I_G)\). If \(Hu\ge1\), the [Jacobi envelope](../../../phase-nine/schubert/large-rank-theorem.md#3-growing-heights-outside-the-bounded-index-upper-edge) gives
\[
 \sum_{j=1}^H j|A_j|\ll \sqrt H\,u^{-3/2}\le H/u.
\]
This again gives \(O(e_n H I_G)\).

For two undecorated long columns the same [free group estimates](../../short-height-interlacing/schubert/short-height-interlacing.md#the-rest-of-the-spectrum) give \(I_G\gg uK\min(H^2,u^{-2})\). A placement uses marks \(i<j\), \(i\le H,j\le K\), with bounded multiplicity. Its two coefficients are \(-A_i\) and \(-(A_j-A_iA_{j-i})\).

When \(Hu\le1\), the first coefficients across the group contribute \(O(e_n uKH^3)\). The second satisfy
\[
 |A_j-A_iA_{j-i}|\ll i u(1+ju)^{-3/2}.
\]
For \(j\ge2i\) this follows from telescoping the Jacobi difference and the envelope. For \(j<2i\) use the direct semicircle bound \(O(iu)\) and \(ju\le2\). The second coefficients therefore cost \(O(e_n uH^2K^2)\), using \(|E_j|\ll e_n j\). Both costs are \(O(e_n K I_G)\).

When \(Hu\ge1\), let \(b_j=(1+ju)^{-3/2}\). The envelope and \(|E_j|\ll e_n j\) bound the total error by
\[
 O\!\left(e_n \sum_{i=1}^H\sum_{j=i+1}^K
             [i b_i+j b_j+j b_i b_{j-i}]\right).
\]
The first two sums are \(O(K^{3/2}u^{-3/2})\) by \(\sum_{j\le K}j b_j\ll \sqrt K\,u^{-3/2}\). The convolution sum is \(O(\sqrt K\,u^{-5/2})\) by writing \(j=i+(j-i)\) and using \(\sum b_j=O(1/u)\). Both estimates are \(O(K^2/u)\), since \(Ku\ge1\). This completes the group error bound.

Every \(I_G\) is positive in this angular range. Hence \(\sum_G w_G I_G=|\Im L|\le|L|\), and the group estimates give
\[
 |L_n-L|\ll(h/n)|L|,\qquad |L_{n+1}-L_n|\ll(h/n^2)|L|.
\]
They remain valid if all the nonempty weights vanish, when \(L=1\).

For \(0\le x\le x_0\), use the [free real-part bound at the center](../../short-height-interlacing/schubert/short-height-interlacing.md#the-rest-of-the-spectrum). One can choose \(x_0>0\) absolute so that each mask has real part at least \(1/4\). The direct error \(O(e_n h)\) per mask then gives the same two estimates, now relative to \(\Re L\). In both regions \(L_n\ne0\) and \(\rho=1+O(h/n^2)\) when \(n/h\) is large. The rank-step ratio has \(\Im Z\ge u-O(n^{-1}+h/n^2)>0\) since \(u\ge c_0/h\).

The absence of any first collision proves strict interlacing. The row-difference conclusion follows by evaluating at the old roots and using its degree at most \(n-1\). A possible numerical value of \(C\) has not been extracted. Nonempty appended rows and general relative heights with \(n/K\) near one are outside this theorem.
