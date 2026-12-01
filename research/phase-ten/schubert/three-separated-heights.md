# A third column with an unrestricted intermediate height

**Theorem.** For every fixed \(0<a<1\) there are \(\epsilon(a)>0\) and integers \(B(a),N(a)\) such that, for every \(n\ge N(a)\),
\[
 1\le H\le K\le L<n,\qquad H\le\epsilon(a)n,\qquad
 K\ge B(a),\qquad L\ge an,
\]
the weighted board \(1^p,2^q,H,K,L\) has \(n\) simple negative \(Z\)-zeros for every \(p,q\ge0\) and every assignment of independent nonnegative finite weights. In particular the middle height may grow arbitrarily slowly compared with either \(n\) or the final height. The constants are existential.

Failure of the asserted quantifiers yields a sequence with \(H/n\to0\), \(K\to\infty\), \(L/n\to\ell\ge a\). Every one- or two-long-column subset is covered by the [single](../../phase-nine/schubert/all-heights.md) and [double](double-large-height.md) theorems; in the two-column subsets the larger height is at least \(K\). When \(H=1,2\) it may be absorbed into the short columns. Assume \(H\ge3\). If \(K/n\) tends to a positive limit on a subsequence, the [short-first insertion theorem](one-short-many-full.md) applies at every frequency. We now treat \(K=o(n)\).

At a positive Jacobi node write \(r=\cos\theta, u=\sin\theta, V_i=A_{n-i}/A_{n-1}, R=rA_{n-1}\). For an original short mask \(S\), and marked rows \(s_0=\max S<j\le H, j<k\le K\), put
\[
 D_i^{j}=F_{i,S}-F_{j,S}A_{i-j},\qquad
 F_{i,S\cup\{j,k\}}=D_i^{j}-D_k^{j}A_{i-k}\quad(i>k).
\]
Set \(s_0=0\) for an empty mask. If \(b_{jk}=-F_{n,S\cup\{j,k\}}/R\), the third mixed quotient for this mask is exactly
\[
   \sum_{j,k}(L-k)b_{jk}
    +\sum_{j,k}\sum_{k<i\le L}(D_i^{j}-D_k^{j}A_{i-k})V_i/r.          \tag{1}
\]
For a grouped mask the same equations are summed over its original masks. Let \(Q_2(h,k)\) be the grouped double quotient. The first term in (1), after grouping, equals
\[
 (L-K)Q_2(H,K)+\sum_{d=1}^{K-1}Q_2(\min(H,d),d).                      \tag{2}
\]
This is summation by parts in the second marked row. All terms of the latter sum above an absolute \(K_0\) have the correct sign by the double theorem. Terms at the finitely many low \(d\)'s are bounded uniformly in \(n,r,H\) along the sequence: every apparent division by \(r\) is removable by parity, and each bounded collection of reverse polynomial coefficients is bounded by the recurrence. Absent groups contribute zero. Thus (2) is at least \((L-K)Q_2(H,K)-O(1)\).

## Bounded total frequency

If \(nu\) is bounded, extract \(n\theta\to c\), an actual Bessel node. Both short heights have angular size tending to zero. For the empty mask, uniformly through \(j<k\le K\),
\[
 b_{jk}/j=1+o(1),\qquad
 \frac{D_i^{j}-D_k^{j}A_{i-k}}{ju}=g'(i\theta)+o(1)\quad(k<i\le L).
\]
Indeed \(A_jV_j/(rj)\to1\), \(|D_k^j|=|A_k-A_jA_{k-j}|\le j(k-j)u^2/4\) by the semicircle covariance bound, and \(|V_k|=O(k)\), so the remaining contribution to \(b_{jk}/j\) is \(O((Ku)^2)\). For the second formula telescope \(A_i-A_{i-j}\) as in the [first-mark insertion](one-short-many-full.md); the additional \(D_k^j/(ju)\) is \(O(Ku)\). For a nonempty mask the corresponding denominators are \(m_S\) and \(m_Su\), respectively, with \(m_S=1,2,1\). Indeed \(F_{j,S}/u,F_{k,S}/u=o(1)\), the drift tends to \(m_S\), and \(F_{i,S}/u=m_Sg'(i\theta)+o(1)\). The node limit supplies \(uV_i/r=q(i\theta)+o(1)\); all errors are uniform. Dividing each fixed-pair contribution in (1) by \(jL\) for the empty mask or by \(m_SL\) for the nonempty mask therefore gives the strictly positive limit
\[
       (c\ell)^{-1}\int_0^{c\ell}[1+g'(t)q(t)]dt>1/8 .
\]
Deleting the first \(k\le K=o(L)\) last-row terms is negligible. Summing over the original admissible pairs preserves strictness.

## Growing total frequency

First suppose \(u\) stays bounded below. The empty \(Q_2(H,K)\) has lower bound \(\gg K\) along the selected sequence. For \(H\to\infty\) this follows from \(u^2Q_2/K\to2\) at sublinear cuts; for bounded \(H\) it follows from the strictly positive fixed-height free quotient in the [bounded-first proof](full-second-boundary.md). The decorated lower bounds are \(\gg HK\), by the corresponding grouped drift estimate for \(H\to\infty\) and the fixed-height result otherwise. Here and below sequential constants can depend on a fixed limiting angle or angular height.

To bound the second term of (1), expand it into the four possible actual-cut products. With no actual cut at \(j,k\), the empty sum in \(i\) is \(S_L-S_k=O(1)\) uniformly, by the forward and reflected prefix bounds from [the free-second proof](../../phase-nine/schubert/one-small-double.md). Thus these terms cost \(O(HK)\). In a nonempty mask the corresponding single-cut absolute sum is \(O(\sqrt n)\), giving \(O(HK\sqrt n)\). When one or both of \(j,k\) are actual cuts, the absolute sum in all actual positions is \(O(\sqrt n)\), with at most \(K\) completions for an unforced short mark. This is the [longest-segment estimate](many-flags.md), using the parity derivative at \(r\le1/2\); on \(r\ge1/2\) with \(u\) bounded below its bound is even \(O(1)\). The total \(O(K\sqrt n)\) is negligible against \(LK\). All errors are smaller than the corresponding lower bound in (2), as \(H=o(n)\) and \(L\ge an\).

Next let \(r\to1, nu\to\infty\), so \(Lu\to\infty\). Every present nonempty double integrand at \(j,k\le K=o(n)\) is at least \(m_S(1/64-o(1))\) by the [free two-cut pointwise sign](../../phase-nine/schubert/double-proportional.md). The first term in (1) is consequently \(\gg LHK\) for each present grouped mask, since \(H\ge3, K\to\infty\) and \(L-K\asymp L\). At a fixed pair the correction is \(O(1/u)\). Indeed \(\sum_i|F_{i,S}V_i|=O(1/u)\); the other terms use \(|F_{j,S}|,|F_{k,S}|=O(u)\) and \(\sum_{i>k}|A_{i-v}V_i|=O(u^{-2})\) for either shift \(v=j,k\). The last bound is uniform through \(v\le K=o(n)\) by splitting at \(n/2\) and reflecting the second half. Thus the correction relative to the leading total is \(O(1/(Lu))\). [Forward and reflected sums](../../phase-nine/schubert/one-small-double.md)

For the empty mask with \(Hu=O(1)\), each fixed pair's correction is \(O( j/u)\), with constant depending only on a bound for \(Hu\). The telescoping estimate gives \(\sum_i|D_i^j V_i|=O(j/u+j^2)\). Also \(|D_k^j|\le C(ju+j^2u^2)=O(ju)\) using the first-difference bound and \(|1-A_j|\le j(j+3)(1-r)/4\), so the other term follows from the shifted sum above. If \(Hu\to0\) the free pair is at least \((5/8-o(1))j\) by the [short angular bound](../../phase-nine/schubert/double-proportional.md). If \(Hu\to X>0\), then \(Q_2(H,K)\gg H^2K\): for \(Ku\to Y<\infty\) its \(u^3\)-scaled limit is the positive free triangle at \((X,Y)\), and for \(Ku\to\infty\) it is asymptotic to \(K G(X)/u^2\), with \(G(X)>0\). In both cases the total correction \(O(H^2K/u)\) is negligible against the leading \(\gg L H^2K\) from (1) or (2).

Finally, for \(Hu\to\infty\) the empty double quotient is asymptotic to \(2K/u^2\) since \(K=o(n)\). The actual final cut alone costs \(O(HK/u^2)\), using \(S_L-S_k=O(u^{-2})\). Terms with two actual cuts and with three actual cuts cost \(O(K/u^3)\) and \(O(u^{-4})\), respectively, by longest-segment summation and the \(K\) possible completions in the first case. Dividing by \(LK/u^2\) leaves quantities tending to zero since \(H/L\to0,\ Lu\to\infty,\ Ku\to\infty\). Equation (2) has the strict sign and dominates. This exhausts the spectral regimes. The grouped signs, parity and the endpoint test prove the stated whole-board theorem.

**Fixed early flags.** There is an absolute \(L_0\) such that whenever \(1\le H\le K\le20\), \(L_0\le L<n\), all the same weighted three-column boards have \(n\) simple negative zeros, with no restriction on \(L/n\). More generally the conclusion holds at any fixed \((H,K)\) at which every present free grouped double quotient is strictly positive on \([0,1]\), with the cutoff on \(L\) allowed to depend on that pair. The [finite-height certificates](double-large-height.md) prove this free strictness through 20 by their top Newton difference, and the \((3,3)\) free limits follow from its displayed formulas.

Indeed, along \(L\to\infty\) with bounded \(H,K\), the first term of (1) divided by \(L\) tends to the free double quotient if \(u\) stays bounded below. The remaining correction is \(O_{H,K}(\sqrt L)\): its leading polynomial at each fixed \(j,k\) has only bounded shifts of \(A_i\). Use the forward envelopes before \(n/2\), then the reflected ones with these bounded shifts. After division by \(r\) one derivative of an odd factor costs \(O_{H,K}((1+\min(i,n-i))^{-1/2})\) in the center, while away from it the bound is summable. The second half contributes only when \(n<2L\). If \(r\to1, Lu\to\infty\), the estimates per pair in (1) give an \(O_{H,K}(1/u)=o(L)\) correction and its first term has a positive limit per present pair. If \(Lu\) stays bounded and \(nu\) stays bounded as well, the bounded-frequency proof above gives the positive mean \(L_c(Y)/Y\) at \(Y=\lim L\theta>0\), or 1 at \(Y=0\). If \(Lu\) stays bounded but \(nu\to\infty\), then \(L=o(n)\) and the last reverse factor has the free sine limit. The normalized integrand per pair is \(1+g'(i\theta)\sin(i\theta)+o(1)\ge5/8-o(1)\) uniformly. Summing only the structurally present groups gives the assertion. The maximum of the cutoffs over the finite set of pairs up to 20 yields the absolute \(L_0\).
