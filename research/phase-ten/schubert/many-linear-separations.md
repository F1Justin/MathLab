# Uniform successive height ratios for any fixed number of long columns

**Theorem.** For every integer \(m\ge3\) there is a constant \(C_m\) such that, whenever \(3\le h_1\le h_2\) and \(h_{i+1}\ge C_m h_i\) for \(2\le i<m\), every rank \(n>h_m\) and every independent finite nonnegative weighting of \(1^p,2^q,h_1,\dots,h_m\), with arbitrary \(p,q\ge0\), give exactly \(n\) simple negative roots. The same height list has strict free signs on all of \([0,1]\). The constants depend only on the number of long columns; the first two heights have no separation requirement.

For a set of \(d\) selected long columns with heights \(h_1\le\cdots\le h_d\), define the scales for the empty and decorated short groups by
\[
       W_0=\min(h_1^2,u^{-2})\prod_{i=2}^d h_i,\qquad
       W_+=\prod_{i=1}^d h_i,\qquad u=\sqrt{1-r^2}.
\]
At \(u=0\) use \(\min(h_1^2,u^{-2})=h_1^2\). In fact for fixed \(d\ge3\) there are absolute-in-the-heights \(C_d,c_d>0\) such that each present selected coefficient satisfies \(Q\ge c_d W_0\) or \(c_d W_+\) on the asserted hierarchy, in the true or free model. This quantitative scale is what passes to the next column.

It suffices to exclude sequences with all ratios \(h_{i+1}/h_i\to\infty,\ i\ge2\), for which one present normalized quotient tends to zero or has nonpositive upper bound. Equivalently we prove a positive lower limit along every such sequence, passing to subsequences as required. All \(O_d\) constants below are independent of the integer heights. Write \(K=h_d,\ L=h_{d+1}\). During an extension \(K/n\to0\) since \(L/K\to\infty,\ L<n\). At \(d=2\) this last short-proportion hypothesis is used for the starting margin at actual nodes.

## Starting scale and number of allowed choices

For the two-column base both normalized quotients have positive lower limit under \(n/K\to\infty\) at finite nodes, or everywhere in the free model. If \(K\) stays bounded this is [full free strictness](free-angular-interpolation.md) and convergence of the fixed-degree finite polynomials. When \(K\to\infty\) the free unscaled \(Q^*\ge\gamma K\) is the [uniform double starting margin](iterated-separated-flags.md). Where \(u\) is bounded below this suffices for empty, since \(W_0=O(K)\), and for decorated with \(h_1\) bounded. For decorated with \(h_1\to\infty\), at \(r\le1/2\) the [central drift lower bound](free-frequency-cutoff.md) is
\[
 (K-h_1-1)h_1/8+(h_1-2)(h_1-1)/4-7h_1-258
\]
after diagonal reduction. This exceeds a positive multiple of \(Kh_1\) eventually. The [finite central error](finite-central-cutoff.md) is \(O((h_1+1)K/n)\) for decorated and \(O((1+\sqrt{h_1})K/n)\) for empty. At \(r\ge1/2,\ u\) bounded below, every raw decorated drift is positive and uniformly bounded away from zero: its three free values are \(1,2(1-5u^2/4),1-u^2/2\). The two single corrections total \(O(K)\) and the triple \(O(1)\) by their summed masks. There are \(\gg Kh_1\) allowed pairs as \(h_1\to\infty\). The [whole-quotient incidence bound](free-all-to-finite.md) preserves all these starting orders.

At \(u\to0\), every decorated raw pair has its uniform [strict margin](free-outer-decorated-pairs.md) also at \(K/n\to0\). If \(h_1u\to0\), an empty pair with first long row \(j\le h_1\) is \(\ge c j\) at all its possible second rows, by the first-quadrant and covariance estimates. Otherwise the full free Bessel limits give \(\liminf u^2 Q^*/K>0\) exactly as in the [three-column proof](three-linear-separation.md). Its true loss is \(O((1-K/n)^{-3}-1)\) on this scale. These facts give the two stated base lower orders.

We shall use a simple count for a fixed short mask ending at \(s\le2\), with \(s=0\) for empty. If \(s<t_1<\dots<t_d,\ t_i\le h_i\) is feasible, the number of such tuples is \(\asymp_d\prod_i h_i\). For empty, their total first row \(\sum t_1\) is \(\asymp_d h_1\prod_i h_i\). To prove the lower bounds use \(s+i\) at every initial height \(h_i<8(d+2)^2\), feasible since \(h_i\ge s+i\). For each subsequent height use independently \((i-1)h_i/d<t_i\le i h_i/d\). At \(i=1\), retain only \(h_1/(2d)<t_1\le h_1/d\). Each large interval has \(\gg_d h_i\) integer points, is above all the preceding fixed rows, and precedes the next chosen interval. The bounded initial heights cost only constants depending on \(d\). If \(h_1\) is bounded the factor \(h_1\) in the empty first-row estimate also costs at most such a constant. The upper bounds follow directly. For a combined group sum its feasible original masks separately.

## Controlling every shorter terminal prefix

For fixed older heights, let \(Q_s\) denote their entire group with every deadline truncated at \(s\). Uniformly at \(n/K\to\infty\), including all \(1\le s\le K\),
\[
                              |Q_s|\le C_d W.                       \tag{1}
\]
The right side uses the original unrestricted heights and the scale of the original group. In the actual center \(0<r\le1/2\) expand in the long cuts actually imposed by inclusion–exclusion. Fix the omitted physical row values. For \(l\ge1\) imposed long cuts the remaining sum on the ordered integer polytope is bounded by the [central lattice-convolution theorem](many-central-node-signs.md), with constant depending only on \(d\). Each imposed term in the empty group leaves at most \(\prod_{i=2}^d h_i\) choices of omitted rows, and the zero-cut term vanishes. In the decorated group even its bounded constant drift leaves at most \(\prod_{i=1}^d h_i\) choices. Short masks retain their original shifts. Truncation adds linear deadline inequalities to the same polytope. This proves (1) in the center since \(u\ge\sqrt3/2\). It also bounds the free polynomials there by approximating a fixed central angle with genuine nodes at increasing ranks, then taking their fixed-height free limit. The constants from the polytope bounds are uniform in those ranks, and the same-index brackets give the required dense node sequences including \(r=0\).

At \(r\ge1/2\) we have \(|V_i|\le C/u,\ |V_i|\le Ci\) at all old indices, the latter by Volterra comparison through \(K=o(n)\). These also hold for the free reverse state. Let \(t\) be the first old mark, including short rows when present. The semicircle covariance bound \(|A_b-A_t A_{b-t}|\le tu/2\) in the finite marked expansion (1) of the [three-column proof](three-linear-separation.md) gives \(|b_T|\le C_d t\) at every old marked tuple by at most \(d+2\) substitutions. For decorated \(t\le2\), giving (1) directly. For empty with \(h_1u\le1\), summing \(t\) gives (1) by the count above. For empty with \(h_1u\ge1\), expand into \(l\ge1\) imposed cuts. Their forward lengths have summed absolute weights at most \((5.2/u)^l\) and their last reverse factor costs \(O(1/u)\). Their omitted rows give at most \(\prod_{i=l+1}^d h_i\) choices. Each bound is \(O_d(u^{-2}\prod_{i=2}^d h_i)\) because \(h_i u\ge1\). This also bounds any truncated prefix by enlargement of the absolute sums.

At the new last height apply the exact Abel identity to its old first term:
\[
      \sum_T (L-\max T)b_T=(L-K)Q_K+\sum_{s=1}^{K-1}Q_s
                            =LQ_K+O_d(KW).                          \tag{2}
\]
The possibly equal deadlines created by truncation are allowed in (1). The induction uses only the untruncated lower bound for \(Q_K\).

## Appending and preserving the scale

In the center, the remaining term \(\sum_T\sum_{i>\max T} F_{i,T}V_i/r\) has absolute value \(O_d(\prod_{i=1}^d h_i)\), uniformly even when \(L\) approaches the rank. Indeed expand each \(F_{i,T}\) in imposed old cuts, always retaining the new cut \(i\). Fix all omitted old physical rows. At least one cut remains and the central lattice-convolution bound again applies on an ordered convex integer region. The fixed choices number at most \(\prod_{i=1}^d h_i\); no new row was omitted. The original short masks and any shifts are covered by that bound. Free central values obey the same bound by the preceding node approximation. Since \(\prod_i h_i=O_d(KW)\) for either group in the center, (2) yields \(Q_{\mathrm{new}}\ge cLW\) along the sequence.

At \(r\ge1/2\) the two bounds on one continuation used in the [three-column proof](three-linear-separation.md) retain constants depending only on \(d\):
\[
       \sum_{i>\max T}^{L}|F_{i,T}V_i|/r
                    \le C_d\min\{u^{-2},t(u^{-1}+K)\}.
\]
The same induction on at most \(d+2\) old marks gives \(O_d(tKu^2)\) for each later-old-mark coefficient; all reverse reflections use \(n\ge4K\) eventually. Whenever \(Ku\) stays bounded below, the total cost is \(O(KW)\). For decorated use \(t\le2\). For empty at \(h_1u\le1\), sum \(t\), and at \(h_1u\ge1\) use the \(u^{-2}\) bound for each of at most \(\prod h_i\) tuples. Constants may depend on the lower bound for \(Ku\) along the chosen subsequence. Equations (1)–(2) and \(L/K\to\infty\) now preserve the positive lower order \(LW\).

Finally if \(Ku\to0\), for each single old tuple \(b_T/t=1+o(1)\) uniformly. At \(Lu\to\infty\) its new correction is \(o(tL)\). At bounded \(Lu\) telescope the first row and use the consecutive Jacobi–Bessel derivative comparison as before; the later marked coefficients divided by \(tu\) cost \(O_d(Ku)\). The limiting continuation divided by \(tL\) has a positive lower bound \(1/8\) in each restricted or unrestricted Bessel-frequency case, including the \(Lu\to0\) endpoint. These arguments and their true reflected tail bounds are given in the final section of the three-column proof and use only the fixed number of old marks. At \(u=0\) the per-extension value is exactly \(t\). Summing all eligible old tuples gives a positive multiple of \(LW\) by the count above.

Appending multiplies the scales \(W_0,W_+\) exactly by \(L\). This proves the induction from \(d=2\), and the sequential argument supplies a single strictly positive normalized margin and a finite ratio constant for each fixed \(d\ge3\). Every subcollection of at least three physical columns inherits the required successive ratios starting with its third column. Choose \(C_m\) above the finitely many constants for all its subcollections. Pairs ending by the original second height are in the [short-proportion theorem](free-all-to-finite.md) on increasing \(C_m\) to 2000, and pairs ending later have second height above the [absolute all-rank height cutoff](effective-double-height.md) on increasing \(C_m\) once more. In the free case every pair is already covered. Single columns, endpoints and parity then give the full root count for all independent nonnegative weights.
