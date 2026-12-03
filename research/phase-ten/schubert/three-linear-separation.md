# A uniform linear separation for the third long column

**Theorem.** There is an absolute constant \(C\) such that for every \(1\le H\le K\), every \(L\ge CK\), every \(n>L\), all integers \(p,q\ge0\) and all independent finite nonnegative column weights, the board \(1^p,2^q,H,K,L\) has exactly \(n\) simple negative \(Z\)-zeros. The three-column list has strict free signs on the entire closed interval \(0\le r\le1\) for every present subset and short group. In particular each such triple may serve as the starting list of the [iterated extension theorem](iterated-separated-flags.md). The value of the common separation constant is existential. The first two heights may coincide and may grow arbitrarily quickly with one another.

Suppose no such \(C\) works. Take \(L/K\to\infty\) and a failing finite-node or free sign, passing to a fixed group and model. Heights one and two can be absorbed into the short families. If \(K\) stays bounded, take the first two heights fixed. Their [full free signs](free-angular-interpolation.md) give the existing extension theorem, which rules this case out. Hence \(K\to\infty\). A subset retaining at most two long columns has its known sign. In the finite model use \(n\ge2000K\) eventually for the first two heights, and the [unrestricted large second height theorem](effective-double-height.md) when the remaining pair contains \(L\). The analogous free signs hold for every double pair. It remains to select all three long columns.

At \(0<r\le1/2\) the [central many-column theorem](many-central-node-signs.md) covers every \(K\) above its fixed three-column cutoff, uniformly at all ranks. It also gives the free signs there including \(r=0\): for fixed \(H,K,L\) the lower bound in the proof is a strictly positive function of the three heights independent of \(n\). Approximate each central point by genuine positive nodes as \(n\to\infty\) using the same-index angle bounds and take the coefficientwise limit of the finitely many reverse entries. At \(r=1\) in the free model every nonempty old marked set with first row \(t\) gives exactly \(t\) for each admissible extension. We now work at \(r\ge1/2,\ 0<u=\sqrt{1-r^2}\le\sqrt3/2\).

## Appending after a fixed old marked set

An old row choice, including its original short mask and the two long columns, has a marked set \(T=\{t=t_1<\dots<t_d=k\}\), with \(d\le4,\ k\le K\). Write \(b_T\) for its old node quotient. Its contribution summed over all placements of the third column is exactly
\[
                   (L-k)b_T+\frac1r\sum_{i=k+1}^L F_{i,T} V_i ,
\]
where \(V_i=A_{n-i}/A_{n-1}\) at the finite node, and \(V_i=U_{i-1}\) in the free model. Here
\[
 F_{i,T}=A_i-A_t A_{i-t}-\sum_{a=2}^d F_{t_a,T_{<a}}A_{i-t_a},\qquad
 b_T=\frac1r\left(A_t V_t+\sum_{a=2}^d F_{t_a,T_{<a}} V_{t_a}\right).
 \tag{1}
\]
The identities hold with a fixed ordering of tied physical heights. In the combined second short group the row \(j=2\) retains only its first original mask. [Ordered marked-row expansion](iterated-separated-flags.md)

For one complete old group, let \(Q_{h,s}\) denote its two-column quotient with heights \(h,s\) and with the same short group. Exact summation by parts gives
\[
        \sum_T (L-\max T)b_T=(L-K)Q_{H,K}+\sum_{s=1}^{K-1}Q_{\min(H,s),s}
                             \ \ge (L-K)Q_{H,K}.                   \tag{2}
\]
Truncating the last old marked time at \(s\) truncates both long-row deadlines as indicated. Every present truncated group at \(s\ge3\) is positive by the [true short-proportion theorem](free-all-to-finite.md), since \(n/K\to\infty\), or by the full free theorem. At \(s=2\) only the empty two-long group occurs, with the positive pair \(1-\alpha_n u^2/4\), \(\alpha_n=(2n+1)/(n-1)\), or the free value \(1-u^2/2\). No pair occurs at \(s=1\).

There is an absolute constant \(C_1\) such that for every such \(T\), uniformly when \(n\ge4K,\ r\ge1/2\),
\[
       \sum_{i=k+1}^L |F_{i,T} V_i|/r
          \ \le C_1\min\{u^{-2},\,t(u^{-1}+K)\}.                  \tag{3}
\]
The constants do not depend on \(n,L\) or the particular old rows. For each shift \(0\le v\le K\) the sum of \(|A_{i-v} V_i|\) is \(O(u^{-2})\). On \(i\le n/2\), use \(|V_i|\le8/u\) and \(\sum_{l\ge0}|A_l|\le1+5.2/u\). On the other half set \(l=n-i\) and use the exact equality \(A_{i-v} V_i=A_l V_{l+v}\). The shifted reverse index is at most \(3n/4\), so \(|V_{l+v}|\le64/u\). For the free model only the first argument is needed at every \(i\). Since the coefficients in (1) have bounded absolute values by at most four recursive applications and \(|A_j|\le1\), this proves the first bound.

For the second, the independent-copy semicircle covariance and double differencing give
\[
   |A_b-A_t A_{b-t}|\le t(b-t)u^2/4,\qquad |1-A_t|\le t^2u^2 .
\]
The latter follows from the normalized Jacobi derivative at one. Thus recursive substitution into (1) yields
\(|F_{t_a,T_{<a}}|\le C tK u^2\) for each \(a\ge2\). Their total cost and that from the factor \(1-A_t\) are \(O(tK)\). It remains to sum \((A_i-A_{i-t})V_i\). On the forward half telescope over the \(t\) neighboring indices. The total absolute forward first differences are below 20 by the [summable difference estimate](finite-upper-frequency.md), so the cost is \(O(t/u)\). On the reflected half the term equals \(A_l(V_l-V_{l+t})\). Every reverse first difference through index \(3n/4\) is bounded by an absolute constant: the exact state gives \(|rV_j-V_{j-1}|\le64,\ |V_j|\le64/u\) and \(1-r\le u^2\) in its one-step recurrence. Thus the reflected difference is \(O(t)\) and its sum is again \(O(t/u)\). This proves (3).

## Upper spectrum and the two early heights

When \(u\) stays bounded below, every complete old free group is bounded below by \(\gamma K\) for an absolute \(\gamma>0\) along the sequence, by the [uniform double starting margin](iterated-separated-flags.md). The incidence bounds (3)–(4) of the [finite transfer](free-all-to-finite.md) apply at every \(r\ge1/2\). They show that the finite loss is \(O((P-1)K+K^2/n)=o(K)\) here, with \(P=(1-K/n)^{-3}\). There are at most \(2HK\) old choices. By (3) the new correction is \(O(K^2)\), smaller than the \((L-K)Q_{H,K}\) of (2).

Suppose \(u\to0,\ Ku\) stays bounded below. For a nonempty original short mask the first \(t\) is 1 or 2. The [raw pair margin](free-outer-decorated-pairs.md) is bounded away from zero uniformly in the free and finite models when \(K/n\to0\). Thus \(Q_{H,K}\) is at least an absolute positive constant times the number of admitted old choices, retaining both masks where applicable. By (3), each correction costs \(O(u^{-1}+K)=O(K)\) and (2) absorbs the result.

For the empty group, if \(Hu\to0\), each old pair \(j<k\) has quotient at least a positive absolute constant times \(j=t\), by the small-first covariance and first-quadrant reverse bound. Here the second entry is arbitrary. Again (3) costs only \(O(Kt)\) per old pair, and (2) proves positivity. If \(Hu\) stays bounded below, pass to limits \(Hu\to X>0,\ Ku\to Y\ge X\), allowing infinite endpoints. In each case
\[
                        \liminf u^2Q^*_{H,K}/K>0 .
\]
At \(X=\infty\) this expression tends to two. At \(0<X<\infty=Y\) it tends to \(\int_0^Xg(s)\sin s\,ds>0\), \(g(s)=2J_1(s)/s\). At \(0<X\le Y<\infty\) its limit is the strictly positive free Bessel triangle divided by \(Y\). These are the free limits in the [double-column uniform-margin proof](iterated-separated-flags.md). The incidence bound (3) of the finite transfer costs \(O(P-1)=o(1)\) after multiplication by \(u^2/K\), so the finite group retains the same lower order. The absolute corrections from (3) total \(O(HK/u^2)\), since each costs \(O(u^{-2})\). This is \(o(LQ_{H,K})\).

## The remaining boundary \(Ku\to0\)

Here positivity is obtained for each summed extension of a single old choice. Uniformly in \(T\), (1) gives \(b_T/t=1+o(1)\). Indeed \(A_t=1+O(K^2u^2)\), \(V_t/t=1+O(K^2u^2+K/n)\) by the sine comparison and the Volterra reverse formula, and \(|V_v|=O(K)\) for \(v\le K\). The additional coefficients \(O(tK u^2)\) from (1) thus cost \(O(tK^2u^2)\). At \(Lu\to\infty\) the second bound in (3) is \(o(tL)\). This proves the strictly positive continuation sum.

Otherwise take \(L\theta\to Y<\infty\). Uniformly over \(i>k,\ i\le L\),
\[
                           F_{i,T}/(tu)=g'(i\theta)+o(1).
\]
Telescope \(A_i-A_{i-t}\) over its \(t\) consecutive first differences. Each difference divided by \(u\) differs by \(O(\theta)\) from \(g'\) at its angle by the [forward derivative comparison](free-small-angle.md); the common shift to \(i\theta\) costs at most \(K\theta/4\). The remaining terms in (1), after division by \(tu\), cost \(O(Ku)=o(1)\). At bounded \(n\theta\), pass to an actual positive Bessel node \(c\) and use the uniform reverse limit \(uV_i/r\to q_c(i\theta)=-g(c-i\theta)/g'(c)\) in the sense of a uniform vanishing difference. At \(n\theta\to\infty\) we have \(L/n\to0\) and the state gives \(uV_i/r=\sin(i\theta)+o(1)\). The same sine factor applies to the free model.

For \(Y>0\) the continuation divided by \(tL\) therefore tends to the average over \(0\le s\le Y\) of \(1+g'(s)q_c(s)\) or \(1+g'(s)\sin s\), deleting \(k/L=o(1)\) initial entries. The first average exceeds \(1/8\) by the [genuine-node Bessel prefix theorem](../../phase-nine/schubert/large-rank-theorem.md); the second is at least \(5/8\). At \(Y=0\) the limit is one in both models. All estimates are uniform over the old choices along the chosen subsequence. Hence every extension sum here is positive.

These alternatives exclude every failure sequence with \(L/K\to\infty\), proving one absolute linear separation constant. The Jacobi endpoints, single-column signs and parity give the asserted root count at every rank in its range.
