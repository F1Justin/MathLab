# A one-third activity bound for all weighted Schubert boards

For every rank, every finite shape and independent nonnegative weights \(w_e\) on arbitrary board **cells**, put \(T=\sum_e w_e/(1+w_e)\). If \(T\le1/3\), the \(n-1\) ordinary Jacobi critical points strictly interlace the transformed polynomial of degree \(n\). Its \(Z\)-polynomial has exactly \(n\) simple negative zeros. This includes any number of long columns of any heights. The threshold is a sufficient bound. The [two-column weak-weight theorem](all-rank-small-cell-activity.md) separately allows unrestricted short-column weights.

More generally, for a probability law on admissible placements with positive empty mass, let \(D\) count occupied rows. It suffices that
\[
 \mathbb E D+\frac{4\sqrt2}{3}
    \sum_{h\ge2}(h+1)^{3/2}\mathbb E\binom Dh<1 .                     \tag{1}
\]

Let \(M_m=m+3/2,\ u=\sin\phi,\ A_m=P_m^{(1,1)}(\cos\phi)/(m+1)\). With the Jacobi energy of the [preliminary activity estimate](all-rank-small-cell-activity.md), the exact central values give \(9/4\le M_m E_m(\pi/2)\le 8/\pi\). Indeed its even and odd expressions are increasing along their respective parities to \(8/\pi\), and their first values are \(9/4\) and \(5/2\). [Exact central ratios](../../priority-frontier/schubert/single_cut.md)

For every \(m\ge0\),
\[
                    |A_m|\le\min\{1,2(M_m u)^{-3/2}\}.
\]
For \(z=M_m u\le2^{2/3}\) use the absolute bound one. Otherwise the potential is positive, and \(E_m(\phi)\le E_m(\pi/2)\) bounds \(z^3 A_m^2\) by \((8/\pi)/(1-3/(4z^2))<4\), using \(2^{4/3}>9/4,\ \pi>3\).

At any interior critical point of \(A_n\), \(n^2u^2>3\): the normalized \(C_{n-1}^{5/2}\) which vanishes there has derivative bounded by its endpoint derivative \((n-1)(n+4)/6\), by the normalized Gegenbauer integral. Taking \(x\ge0\) by parity gives \(n^2(1-x^2)\ge6n^2/((n-1)(n+4))>3\). If \(z=M_n u\), the energy-to-center inequality \(E_n(\phi)\ge E_n(\pi/2)q(\phi)/q(\pi/2)\), with \(q=M_n^2-3/(4u^2)\), yields
\[
   |A_n|^2\ge \frac{9}{4 z^3}\frac{1-3/(4z^2)}{1+3/(2z^2)}
                \ge\frac9{8 z^3}.
\]
Here the energy at the critical point is \((q+(9/4)\cot^2\phi)u^3 A_n^2\) and \(q(\pi/2)\le M_n^2\). If \(h\) marks split \(n\) into \(h+1\) positive gaps, the largest \(m\) satisfies \(M_n/M_m\le h+1\). Apply the upper bound to that gap and \(|A_l|\le1\) to the others. Dividing by the critical value gives
\[
              \left|\prod_l A_{\mathrm{gap}_l}/A_n\right|
                     \le (4\sqrt2/3)(h+1)^{3/2}.
\]
For \(h=1\) the product is subtracted in the inclusion–exclusion formula. Its signed ratio \(A_i A_{n-i}/A_n\) is strictly less than one at every ordinary critical point, by the [all-rank one-cut inequality](../../priority-frontier/schubert/single_cut.md). Therefore the expected constrained excursion polynomial divided by \(A_n\) is bounded below by one minus the left side of (1). The empty mass supplies the two endpoint signs, so the alternating intervals give all \(n\) roots.

For the activity criterion, simultaneous inclusion of cells in \(S\) has probability at most \(\prod_{e\in S}w_e/(1+w_e)\) by deletion of all subsets of rooks in \(S\). Hence \(\mathbb E\binom Dh\le T^h/h!\). At \(T=1/3\) the first three terms with \(h=2,3,4\) in (1), before the common multiplier, are \(\sqrt3/6,\ 4/81,\ 5\sqrt5/1944\). For \(h\ge5\) the term ratio is at most \((7/6)^{3/2}/18<1/13\); their sum is below \((13/12)6\sqrt6/(243\cdot120)\). Using \(\sqrt2<99/70,\sqrt3<26/15,\sqrt5<9/4,\sqrt6<5/2\) gives a total left side strictly below \(0.985\). This proves the one-third assertion without summing over board shapes or computing any zeros.
