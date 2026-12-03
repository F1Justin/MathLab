# Central finite-rank convolutions as a sum over the possible long gaps

Let \(A_n(r)=0,\ 0<r=\cos\theta\le1/2,\ u=\sin\theta,\ z=e^{i\theta}\) and \(p_j=A_j(r)z^j\). Fix \(m\ge1\) and a finite set of nonnegative integer shifts \(v\). Let \(\Omega_v\) be the integer points of any convex polytope in positive gap lengths \(a_0,\ldots,a_m\) with \(\sum a_i=n-v\). For each shift let \(t_v(r)\) be real, with \(|t_v|+|t_v\sin(v\theta)/(ru)|\) uniformly bounded. Then
\[
\begin{aligned}
 \frac{1}{rA_{n-1}}\sum_v t_v\sum_{\Omega_v}\prod_{i=0}^m A_{a_i}
   =\sum_{i=0}^m\frac1r\sum_v t_v\sum_{\Omega_v}
               U_{n-a_i-1}(r)\prod_{h\ne i}A_{a_h}
       +O_m(n^{-1/2}).
\end{aligned}                                                    \tag{1}
\]
The constant may depend on the fixed shifts and their bounds. It is uniform in the polytope and in the central positive node, including nodes approaching zero. Thus any true finite interval or truncated simplex of marked Jacobi gaps has a uniform free Chebyshev approximation, simultaneously reversing every possible long gap.

## A signed tail on intervals and polytopes

The central Jacobi energy gives \(\sum |p_j|<3.8\) and \(\sum_{j\ge L}|p_j|=O(L^{-1/2})\). For a consecutive interval \(J\subseteq\{j\ge L\}\) one also has
\[
 \left|\sum_{j\in J}\frac{\Im p_j}{ru}\right|=O(L^{-1/2}).
 \tag{2}
\]
Indeed the sum is the difference of two empty single prefixes \(S_D^*\), and \(|S_D^*-2/u^2|<12/\sqrt D\) uniformly. Initial indices use the boundedness of every central \(S_D^*\). The bound holds for infinite terminal intervals by convergence. [Empty-prefix estimate](finite-central-cutoff.md)

For a subset of the free \(m\)-dimensional lattice whose coordinate-line sections are intervals, restrict to the points having at least one coordinate \(\ge L\). Partition by the first such coordinate \(e\). This keeps every coordinate-line section an interval. In
\[
 \Im\prod_{j=1}^m p_{a_j}
   =\sum_i(\Im p_{a_i})\prod_{j<i}p_{a_j}\prod_{j>i}\overline{p_{a_j}}
\]
sum the marked coordinate \(i\) on its interval first. If \(i=e\), (2) gives the full \(O(L^{-1/2})\) gain. Otherwise use the unrestricted form of (2) and sum the \(e\)-th coordinate with its absolute tail. The remaining factors have bounded absolute masses. For a shifted term \(t_vz^v\prod p_{a_j}\), its additional real-product contribution divided by \(ru\) is bounded by the hypothesis on \(t_v\sin(v\theta)/(ru)\). We have proved
\[
 \frac1{ru}\left|\sum t_v\,\Im\left(z^v\prod_j p_{a_j}\right)\right|
       =O_m(L^{-1/2})                                                \tag{3}
\]
on each such large-coordinate part. Coordinate order inside the displayed telescoping identity only fixes a choice of conjugations. The bounds are unchanged for any coordinate order.

## Proof of the finite-rank approximation

Partition \(\Omega_v\) according to the first largest gap \(a_i\), breaking ties in a fixed order. On this part \(a_i\ge(n-v)/(m+1)\). Put \(d=n-a_i=v+\sum_{h\ne i}a_h\). The backwards orthonormal recurrence supplies
\[
 A_{a_i}/A_{n-1}=\gamma_d(U_{d-1}+E_d),\qquad
 |E_d|=O_m(d/n^2),\quad 1\le\gamma_d=O_m(1),\quad
 \gamma_1=1,\quad 0\le\gamma_h-\gamma_{h-1}=O_m(n^{-1})
\]
through this range. The last bound follows by logarithmic differentiation of the exact amplitude. In the normalized sum the residual contributes \(O_m(n^{-1/2})\), since \(1/r\le n+3/2\), each free absolute mass is bounded, and \(\sum_{j\le n}j|A_j|=O(\sqrt n)\). All constants can be enlarged to cover the finitely many initially excluded ranks. [Longest-gap recurrence and residual](finite-central-convolution.md)

For the amplitude difference expand \(\gamma_d-1=\sum_{h=2}^d(\gamma_h-\gamma_{h-1})\). In the restricted sum \(d\ge h\), at least one remaining coordinate is \(\ge(h-v)/m\). Eliminating \(a_i\) leaves affine inequalities; the longest-gap part and the new cutoff each preserve the interval sections. Formula (3) therefore gives a free suffix bound \(O_m((1+h)^{-1/2})\), also at the bounded initial \(h\). Its sum times \(O_m(n^{-1})\) is \(O_m(n^{-1/2})\). This proves the free approximation using only the assigned longest-gap term on each part. Every additional term reversing \(a_j\) there, \(j\ne i\), retains a forward gap \(a_i\ge(n-v)/(m+1)\). Formula (3) bounds its entire sum by \(O_m(n^{-1/2})\). Summing over the fixed possible choices proves (1).

## Explicit short-mask and two-column boundary terms

For one original short mask \(S\), write \(s=\max S,\ D_{j,S}=\sum_vt_v A_{j-v}\) on \(j>s\), and \(P_S(z)=\sum_vt_vz^v\). For the empty mask take \(s=0,\ D_{j,S}=A_j,\ P_S=1\). Put
\[
 G_{S,H}(z)=\sum_{s<j\le H}D_{j,S}z^j,\qquad
 L_d(z)=\sum_{l\ge d}A_lz^l=A(z)-\sum_{l=0}^{d-1}A_lz^l .
\]
The shift hypothesis holds for every raw Schubert mask; the sole odd shift has coefficient \(-r\). Apply (1) at \(m=1\) to obtain
\[
 C_{S,H,n}=C_{S,H}^*
   +\frac{\Im[P_S(z)L_{n-H}(z)]}{ru}+O(n^{-1/2}).                  \tag{4}
\]
In the reflected term \(l=n-j\) ranges from \(n-H\) through \(n-s-1\). Replacing the latter endpoint by infinity costs \(O(n^{-1/2})\) by (3); an empty raw domain changes only a terminal tail of this size. Together with [the exact free saturation constants](saturated-short-prefixes.md), (4) gives uniform two-sided central asymptotics through the entire height range. At \(H=n-1\) the full raw corrections for \(S=1,2,12\) are respectively \(1,\ 4+2b,\ 2+2y\), up to \(O(n^{-1/2})\), with \(b=1-5u^2/4,\ y=-u^2/4\). The empty full prefix tends uniformly to \(4/u^2\), consistent with its exact reflection identity. The physical one-height-two-short-column group adds the first two raw corrections.

For the mixed three-piece term define
\[
 T_{S,H,K,n}=\frac1{rA_{n-1}}
   \sum_{s<j\le H,\; j<k\le K}D_{j,S}A_{k-j}A_{n-k},
\qquad
 T^*_{S,H,K}=\frac1r
   \sum_{s<j\le H,\;j<k\le K}D_{j,S}A_{k-j}U_{k-1}.
\]
For every \(s\le H\le K<n\), writing \(d_1=n-H,\ d_2=n-K\), (1) gives
\[
\begin{split}
 T_{S,H,K,n}=T^*_{S,H,K}
 +\frac1{ru}\Im\!\left[
   G_{S,H}(z)L_{d_2}(z)
   +P_S(z)\sum_{\substack{a\ge1,\ b'\ge d_2\\a+b'\ge d_1}}p_a p_{b'}\right]
 +O(n^{-1/2}).                                                     \tag{5}
\end{split}
\]
The second reversal leaves \(j\) and \(l=n-k\) as free indices with the extra inequality \(j+l\le n-1\). Dropping that upper limit costs \(O(n^{-1/2})\): after the fixed shift at \(j\), at least one coordinate in the omitted set exceeds \((n-v-1)/2\). Reversing the first shifted segment leaves \(a=k-j,\ b'=n-k\), so \(j=n-a-b'\). The upper bound \(a+b'\le n-s-1\) can likewise be dropped. This yields exactly (5), including its two different boundary terms.

In particular \(|T_{S,H,K,n}-T^*_{S,H,K}|=O((n-K)^{-1/2})\) at every height pair. Both reflection terms have a forward coordinate at least \(n-K\) and satisfy (3). When also \(H\to\infty\), the free triangle differs from \(\Im[G_{S,\infty}(z)L_1(z)]/(ru)\) by \(O(H^{-1/2})\), using the complementary regions \(j>H\) and \(j+(k-j)>K\). Thus for \(H,n-K\to\infty\) the true triple is, in raw order empty, first, second, two-short,
\[
 4/u^2,\qquad 2/u^2,\qquad 4/u^2-3/2,\qquad 2/u^2-1/2,
 \quad\text{up to } O(H^{-1/2}+(n-K)^{-1/2}).
\]
Here \(A(z)-1=1+2ir/u\) gives the values directly. At fixed terminal deficits \(d_1,d_2\), (5) is still explicit: the double sum equals \((A(z)-1)L_{d_2}(z)\) minus the finite triangle with \(a+b'<d_1\). These statements concern the three-piece term before recombining its drifts and single-prefix contributions in the board.

## The sign of a true all-cut term at arbitrary fixed order

Let \(m\ge1\) be fixed and impose all \(m\) cuts \(s<j_1<\cdots<j_m<n\), \(j_i\le H_i\) for \(H_1\le\cdots\le H_m\). If \(H_1\) and \(n-H_m\) grow, the actual normalized all-cut term, with its inclusion–exclusion sign omitted, equals
\[
 \frac{\Im[G_{S,\infty}(z)(1+2ir/u)^{m-1}]}{ru}
   + O_m(H_1^{-1/2}+(n-H_m)^{-1/2}).                            \tag{6}
\]
In (1) every reversal except the final gap retains the gap \(n-j_m\ge n-H_m\), hence contributes \(O_m((n-H_m)^{-1/2})\) by (3). For the final reversal extend all \(m\) nonterminal positive gaps to infinity. A missing height condition forces the sum of some initial gaps plus the fixed shift to exceed \(H_1\), hence at least one of them is of order \(H_1/m\). Partitioning by the first violated height gives affine-interval regions, and (3) costs \(O_m(H_1^{-1/2})\). The extended product factors into (6).

Writing \(L=1+2ir/u\), the multipliers \(G_{S,\infty}\) in physical group order are
\[
 L,\qquad 1,\qquad
 \frac32(1+r^2+i r u),\qquad \frac12(1+r^2+i r u).
 \tag{7}
\]
In particular the height-two single-short group has exactly three times the limiting all-cut value of the two-short group, at every fixed number of cuts and every interior central angle.

For the empty mask the sign in (6) is that of \(\sin(m\alpha)\), \(\alpha=\arctan(2r/u)\). It stays positive throughout \(0<r\le1/2\) for \(1\le m\le3\). For **every \(m\ge4\)** it is strictly negative on a nonempty open interval of central nodes. In particular at four cuts the limiting value is \(8(1-5r^2)/u^4\), negative on \(1/\sqrt5<r\le1/2\). The subsequent sign crossings occur at \(\alpha=k\pi/m\) in the open spectral interval. All these sign intervals are attained in the finite problem, for example with every \(H_i=\lfloor n/2\rfloor\) and all sufficiently large \(n\): choose any compact subinterval inside a strict sign region; Sturm comparison for the ordinary Jacobi angular equation puts genuine nodes there, and (6) transfers the sign.

For the first short group the limiting angular factor is instead \(\sin((m-1)\alpha)\). It vanishes identically at \(m=1\), is positive for \(2\le m\le4\), and has a negative region at every \(m\ge5\). The remaining two physical groups have angular factor
\[
 \sin((m-1)\alpha+\delta),\qquad
 \delta=\arctan\!\frac{ru}{1+r^2}.
\]
Both angles increase for \(0<r\le1/2\), since the derivative of the tangent of \(\delta\) has the sign of \(1-3r^2\). At \(r=1/2\), \(\alpha=\arctan(2/\sqrt3)>\pi/4\) and \(3\alpha+\delta<\pi\), as \(\tan(\pi-3\alpha)=10/(9\sqrt3)>\sqrt3/5=\tan\delta\). Thus these groups have positive limiting all-cut terms up to order four and genuine negative regions starting at order five. The complete mixed board quotient also contains lower-cut and drift terms; (6) identifies the exact onset of sign changes in its fully cut contribution.
