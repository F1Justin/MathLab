# Reflected Jacobi convolutions on the full high-frequency spectrum

For \(m\ge1\) fixed let the positive physical gaps be \(j,a_1,\ldots,a_m\) of sum \(n\), in any convex lattice polytope \(\Omega\). The first factor is \(D_{j,S}\), with its original domain \(j>s=\max S\); use \(D_{j,\varnothing}=A_j,\ s=0\). Each other factor is \(A_{a_i}\). Define \(\mathcal T\) to be the sum of their products, divided by \(r A_{n-1}\), at a genuine positive Jacobi node \(r=\cos\theta,\ u=\sin\theta,\ z=e^{i\theta}\). Put \(a=0\) for the empty mask and \(a=1\) for a nonempty mask. Let \(\mathcal T_i^*\) denote the free reversal at the \(i\)-th physical gap. At gap \(a_i,\ i>0\), replace \(A_{a_i}/A_{n-1}\) by \(U_{n-a_i-1}\). At the first gap, use
\[
 D_{j,S}/A_{n-1}\ \longmapsto\
      \frac{\Im[z^{\,n-j}P_S(z)]}{u},
 \qquad D_{j,S}=\sum_{v=0}^s t_v A_{j-v},\quad P_S(z)=\sum_v t_vz^v.
\]
All definitions extend additively to the physical height-two short group, with its distinct raw row domains. Uniformly for \(nu\ge1\),
\[
 u^{m+1-a}\left|\mathcal T-\sum_{i=0}^m\mathcal T_i^*\right|
                      \le C_m(nu)^{-1/2}.                              \tag{1}
\]
In particular this single comparison applies at every sequence of true nodes with growing angular frequency, including nodes whose angular distances from the endpoint tend to zero.

## Truncation on the angular length scale

The [central theorem](central-reflected-convolutions.md) proves (1) at \(r\le1/2\), where \(u\ge\sqrt3/2\). Below \(r\ge1/2\). The ordinary and marked Jacobi envelopes give, for \(F_l=A_l\) or \(D_{l,S}\) on its raw domain and corresponding \(a=0,1\),
\[
 |F_l|\le C u^a(1+lu)^{-3/2},\qquad
 \sum_{l\ge L}|F_l|\le C u^{a-1}(1+Lu)^{-1/2},\qquad
 \sum_{l\le n}l|F_l|\le C u^{a-2}(nu)^{1/2}.
 \tag{2}
\]
Use the first bound up to and beyond \(lu=64\), enlarging the constant on the bounded interval; the last two follow by summation. The condition \(nu\ge1\) suffices for the last bound. Also \(|P_S(z)|\le C u^a\). For a nonempty mask the polynomials are \(1-rz,\ 1-bz^2,\ 1-rz-yz^2\): here \(|1-rz|=u,\ |1-z^2|=2u,\ |1-b|=5u^2/4,\ |y|=u^2/4\). [Jacobi and raw mask estimates](free-frequency-cutoff.md)

When a free reversal leaves some forward gap \(\ge L\), absolute summation by (2) costs at most \(C_m u^{-(m+1-a)}(1+Lu)^{-1/2}\). For the reversal of the first marked gap the gain \(u^a\) comes from \(P_S(z)\); in all others it comes from the marked forward mass. This estimate allows every further restriction of the summation domain.

## Propagating a finite marked shift

Partition by the first largest **physical** gap, before expanding the shifts, so its length is at least \(n/(m+1)\). Write \(d=n-\text{(that length)}\). For each necessary index through \(d+s\) the monic reverse factorization \(V_h=\gamma_h W_{h-1}\) satisfies
\[
 \gamma_h=O_m(1),\quad 0\le\gamma_{h+1}-\gamma_h=O_m(1/n),\quad
 W_{k+1}=2rW_k-(1-\delta_k)W_{k-1},\quad \delta_k=O_m(n^{-2}).
\]
Take \(n\) large compared with fixed \(m\); any remaining admissible ranks have finitely many nodes and can be included by increasing the constant. For \(X_h=(rW_{h-1}-W_{h-2},uW_{h-1})\), \(W_{-1}=0\), the free step is rotation by \(\theta\). The true step adds \(\delta_{h-1}W_{h-2}(r,u)\), with zero correction at the first step. Its magnitude is at most \(C_m\|X_h\|/(n^2u)\). The product bound for \(nu\ge1\) yields
\[
 \|X_h\|\le C_m,\qquad
 \|X_h-(\cos h\theta,\sin h\theta)\|\le C_m h/(n^2u),\qquad
 \|X_{h+v}-\operatorname{Rot}(v\theta)X_h\|\le C_m/(n^2u)
                                                               \tag{3}
\]
for each bounded shift \(0\le v\le s\). [Exact monic recurrence](reverse-chebyshev-measure.md)

For an ordinary reversed gap (3) gives \(V_d=\gamma_dU_{d-1}+O_m(d/(n^2u^2))\). If the reversed gap is the marked first one, applying the shift polynomial to the rotations as a single operator is essential. Under the complex identification of the plane, \(\sum_v t_v\operatorname{Rot}(v\theta)\) is multiplication by \(P_S(z)\), hence has norm \(O(u)\) for the nonempty raw masks. In the second coordinate, use (3), divide by \(u\), and change each \(\gamma_{d+v}\) to \(\gamma_d\) at cost \(O_m(1/(nu))\). This proves
\[
 \sum_vt_v V_{d+v}
 =\gamma_d\,\frac{\Im[z^d P_S(z)]}{u}
       +O_m\!\left(\frac{d}{n^2u}
                   +\frac1{n^2u^2}+\frac1{nu}\right).                \tag{4}
\]
Thus the small factor of the marked shift is retained also when acting on the propagated state error.

For an ordinary reversal, inserting the first-moment bound from (2) in its residual gives a scaled cost \(O_m((nu)^{-3/2})\). For a reversed nonempty mask there are \(m\) ordinary forward factors. Their total absolute mass is \(O_m(u^{-m})\) and their first total moment is \(O_m(u^{-m-1}\sqrt{nu})\). In (4) these give a scaled residual \(O_m((nu)^{-3/2}+(nu)^{-2}+(nu)^{-1})\). Removing \(\gamma_d-1\) costs at most
\[
 \frac{C_m}{n}\sum_{h\le n}(1+hu)^{-1/2}=O_m((nu)^{-1/2})
\]
in scaled units, since in a suffix \(d\ge h\) one remaining physical gap is at least \(h/m\). Finally every reversal on a part assigned to another largest gap retains a forward gap \(\ge n/(m+1)\), and hence has the same scaled upper bound by (2). This gives (1).

## The limiting angular phase on all cuts

For cuts \(s<j_1<\cdots<j_m,\ j_i\le H_i\) with nondecreasing heights, (1) and its free forward tails imply
\[
 \left|
 u^{m+1-a}\mathcal T-
     \frac{u^{m-a}}{r}\Im\!\left[G_{S,\infty}(z)(1+2ir/u)^{m-1}\right]
 \right|
 \le C_m\big[(1+H_1u)^{-1/2}+(1+(n-H_m)u)^{-1/2}\big].
 \tag{5}
\]
The central signed-interval estimate supplies the same bound when \(r\le1/2\). For \(r\ge1/2\), every nonfinal reversal retains a terminal gap at least \(n-H_m\); extending the final free reversal to the complete product omits only tuples with some gap at least \(H_1/m\). The expressions \(G_{S,\infty}\) are exactly [the four physical constants](central-reflected-convolutions.md). In particular as \(r\to1\), when \(H_1u,(n-H_m)u\to\infty\), the scaled limits are
\[
 2^m\sin(m\pi/2)\quad\text{for the empty group},\qquad
 M_S\,2^{m-1}\sin((m-1)\pi/2)\quad\text{for the marked groups},
\]
where \(M_S=1,3,1\) in physical order.

The first vanishing angular orders also have an explicit true limit. Suppose \(u\to0\) and \(\min(H_1,n-H_m)u^3\to\infty\). Then the error in (5) is \(o(u)\). For even \(m=2p\) the empty group satisfies
\[
 u^m\mathcal T\longrightarrow (-1)^{p-1}m2^{m-1}.
\]
For odd \(m=2p+1\ge3\), its three marked counterparts satisfy, in physical order,
\[
 u^{m-1}\mathcal T\longrightarrow
 (-1)^{p-1}2^{m-2}\,(m-1,\;3(m-2),\;m-2).
\]
Indeed \(\Im(1+2ir/u)^{2p}\) starts with \(2p(-1)^{p-1}(2r/u)^{2p-1}\). Each factor \(G_{12}=(1+r^2+iru)/2\) introduces the additional term \((ru/2)(-1)^p(2r/u)^{2p}\). These yield the displayed constants and their signs without suppressing a zero leading sine.

Across the full open angular spectrum the empty all-cut term first attains a negative limiting sign at **three cuts**: its value then is \((6-14r^2)/u^4\), negative for \(r>\sqrt{3/7}\). At one and two cuts its values are \(2/u^2,4/u^2\). The three physically marked groups first admit a negative region at **four cuts**. At three cuts the first equals \(4/u^2\), and the other two are respectively \(3(1+4/u^2)/2\) and \((1+4/u^2)/2\) by their exact multipliers. At one and two cuts their values are nonnegative by (7) of the central theorem, with the first group equal to zero at one cut. At four cuts each is strictly negative near the outer angular edge by (5). For every higher order the continuous phases \(\alpha=\arctan(2r/u)\) and \((m-1)\alpha+\arg G_{S,\infty}\) likewise pass through a strictly negative sine interval for the corresponding groups. Strict interior signs occur at genuine nodes for all sufficiently large ranks when, for example, all \(H_i=\lfloor n/2\rfloor\). These are signs of the individual all-cut terms; the full-board quotient sums the other cut contributions.
