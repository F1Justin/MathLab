# Independent audit of the all-rank cell-activity theorem

The argument in the [cell-activity theorem](../schubert/all-rank-small-cell-activity.md) proves the stated bound \(1/1000\) for every rank. It also gives **the larger explicit bound \(1/23\)** for arbitrary nonnegative cell weights, as shown below. This audit uses analytic estimates throughout.

For the original mass bound, at a critical point the energy comparison uses a positive potential on the full interval from that point to the center, because \(nu\ge1\). The center upper estimate \(18/(m+1)\) and \(q\ge(m+1)^2/4\) give \(\sqrt{72}[(m+1)u]^{-3/2}\) when \(mu\ge1\); the last quantity is at most \(24L_m\) there. For the lower estimate \(E'/E\le q'/q\) integrates to \(E(\phi)\ge E(\pi/2)q(\phi)/q(\pi/2)\). The sign is in the required direction. The coefficient at an unweighted endpoint of any nonempty placement vanishes also directly by inclusion–exclusion: all gap products at \(x=\pm1\) equal \((\pm1)^n\), and their alternating binomial sum is zero. A positive empty-placement mass gives the original endpoint signs. The strict interior signs and these two endpoint signs give \(n\) disjoint open root intervals, which exhaust the degree bound including multiplicities. Degrees zero and one have no interior critical point to test.

The subset-probability inequality does not require independence of the selected cells under the feasible placement law. For each fixed outside configuration admitting a whole selected set \(S\), deleting arbitrary subsets of \(S\) leaves a feasible placement with the same outside part. These disjoint classes put weight at least \(\prod_{e\in S}(1+w_e)\) times the weight of the compatible outside configurations into the total. The numerator for containing \(S\) puts in exactly \(\prod_{e\in S}w_e\) times that weight. An infeasible \(S\) has zero probability. Occupied cells have distinct rows, so the argument controls the row count in the path expansion. In particular the original loss is at most \(288(e^{.003}-1)\le864/997<1\).

## An improved uniform lower amplitude at every critical point

Let \(n\ge2\), let \(x\ge0\) be a zero of \(A_n'\) and put \(u^2=1-x^2\). The normalized \(C_{n-1}^{5/2}\) vanishes at \(x\), equals one at 1, and its derivative has maximum modulus at most its value at 1 by the raised Gegenbauer integral. That value is \((n-1)(n+4)/6\), using \((C_m^\lambda)'=2\lambda C_{m-1}^{\lambda+1}\). Therefore
\[
        n^2u^2\ge\frac{6n^2}{(n-1)(n+4)}>3.
\]
By parity this covers both signs of \(x\). The central binomial lower bound in the original proof gives \(E_c=E(\pi/2)\ge1/(n+1)\). Indeed for even \(n\),
\[
 E_c\ge \frac{4(n+1)^2}{(2n+1)(n+2)^2}\ge \frac1{n+1},
\]
and for odd \(n\), \(E_c\ge4n^2/[(2n-1)(n+1)^2]\ge1/(n+1)\). Put \(q_c=n(n+3)+3/2\) and \(v=\cot^2\phi\), where \(x=\cos\phi\). Then \(v/q_c<1/3\), \(q=q_c-3v/4\), and at a critical point the exact energy is \((q_c+3v/2)u^3 A_n^2\). The same energy comparison yields
\[
 |A_n|^2\ge\frac{E_c}{q_cu^3}\frac{1-3v/(4q_c)}{1+3v/(2q_c)}
   \ge\frac1{2(n+1)q_cu^3}\ge \frac{L_n^2}{3}.
\]
The last step uses \(q_c\le3(n+1)^2/2\) and \((n+1)u\le1+nu\).

The [central Jacobi energy envelope](../schubert/free-frequency-cutoff.md) gives \(|A_m|\le\min(1,(9/4)(mu)^{-3/2})\) for all \(m\ge1\); its proof from the center is uniform on the full half-interval and the other half follows by parity. The maximum of this envelope divided by \(L_m\) occurs at \(mu=(9/4)^{2/3}<43/25\). Thus \(|A_m|\le (9/2)L_m\), including \(m=0\), since \((68/25)^3<(9/2)^2\).

For a set of \(m\ge1\) cuts one gap has length at least \(n/(m+1)\). The absolute ratio of its complete gap product to \(A_n\) at a critical point is therefore at most \(R(m+1)^{3/2}\), \(R=9\sqrt3/2\). With \(T=\sum_e w_e/(1+w_e)\), summing inclusion probabilities of all size-\(m\) cell subsets costs at most the elementary symmetric function of their activity parameters, hence at most \(T^m/m!\). Thus the loss relative to the ordinary critical-point value is bounded by
\[
 R\sum_{m\ge1}\frac{(m+1)^{3/2}T^m}{m!}.
\]
At \(T=1/23\), the first two terms including \(R\) are \(9\sqrt6/23\) and \(81/(4\cdot23^2)\). The third is below \(64/(6\cdot23^3)\). Since \((m+1)^{3/2}\le3^m\), the remaining tail is below \(8(3/23)^4/[24(1-3/115)]\). Their sum is below 0.999, using \(\sqrt6<49/20\). Hence every board under this explicit activity bound has strict critical-point signs and all \(n\) simple negative zeros. For an arbitrary probability law on placements the same reasoning also reduces the original factor 288 in condition (2) to \(9\sqrt3/2\).

## The two long weights and the four short groups

The four physical totals are \(\varnothing,\{1\},\{1\}+\{2\},\{1,2\}\) with nonnegative short-column coefficients \(1,P,Q,U\), respectively. In particular the height-two group includes the first-mask-only row whenever it is present. The [single-long theorem](../../phase-nine/schubert/all-heights.md) gives positivity for precisely these physical groups at each available single prefix. From any placement of a present mixed group, deleting either long rook while retaining the short rows gives a single placement at the corresponding height. Thus both \(U_H,U_K\) are positive when the mixed group is present, including equal long heights. If it is absent its coefficient is zero. At every positive node the short-only coefficients are nonnegative, with the empty-group short-only coefficient zero. A positive long weight already contributes strictly in the empty short group. This supplies strictness for arbitrary short data.

The finiteness statement uses the [all-height short-proportion theorem](../schubert/free-all-to-finite.md) together with the tall second-height theorem. The earlier partial-frequency short-proportion statement alone has a lower limit on \(K\). Over the finite remaining list, dividing by \(ab>0\) gives \(U_H/b+U_K/a+M\ge\min(U_H,U_K)(a^{-1}+b^{-1})+M\); this proves the stated sufficiency for the existential constant \(D\). A zero long weight reduces to the single-column theorem. These estimates give no numerical value for \(D\).
