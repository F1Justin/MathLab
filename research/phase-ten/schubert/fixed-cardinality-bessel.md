# A one-variable test for any fixed number of full-height exceptions

**Eight full-height exceptions.** There is an integer \(d_8\) such that for every fixed integer \(d\ge d_8\) there is \(N_{d,8}\ge d+4\) with the following property. For every integer \(n\ge N_{d,8}\), take arbitrarily many columns of height \(n-1-d\), at most eight columns of height \(n-1\), and arbitrary numbers of columns of heights one and two. At every assignment of finite nonnegative column weights the Schubert polynomial has exactly \(n\) simple negative roots. All four present signed groups have their strict signs at every positive Jacobi node, for every feasible choice of columns. At each fixed \(d\) the rank floor is independent of the multiplicities, the weights, and the number of selected full-height columns. The proof gives an existential threshold for \(d\), followed by an existential rank floor at each such \(d\). A separate [finite-profile theorem](terminal-cardinality-certificate.md) applies to \(0\le d\le8\) with every mixture of heights from \(n-1-d\) through \(n-1\).

Fix \(k\ge0\). Take a terminal interval of length \(d>k\) with the single constraint \(|D|\le k\). Put \(g(t)=2J_1(t)/t\), \(h_q=g^{*q}\) for ordinary half-line convolution, and
\[
 H_q(X)=\int_0^X e^{it}h_q(t)\,dt,\qquad
 L_k(X)=\sum_{m=0}^k(-1)^m\frac{k^{\underline m}}{X^m}H_{m+1}(X).
 \tag{1}
\]
If \(\Re L_k(X)>0\) and \(0<\Im L_k(X)<4\) for every \(X>0\), then for every sufficiently large fixed \(d\) all sufficiently large ranks have the four strict actual-node signs for this terminal constraint at every selection density. For a board with at most \(k\) physical full-height columns and arbitrarily many of height \(n-1-d\), the tests needed are \(L_0,\ldots,L_k\). These cover arbitrary nonnegative weights and both short-column counts by summing over selections.

For each fixed \(k\) these inequalities hold at both ends \(X\downarrow0,\ X\to\infty\). All remaining tests have **one real variable**, independent of the rank or the deficit. There is an additional comparison valid simultaneously for all \(k\). Write
\[
 L_k(X)=X\sum_{\ell=0}^\infty c_\ell(k)\frac{(iX)^\ell}{\ell!}.
\]
For each fixed \(\ell\), \(k\mapsto c_\ell(k)\) is the moment sequence of a positive measure on \([0,1]\). In particular \(0<c_\ell(k)\le c_\ell(0)\le 2^\ell/(\ell+1)\), and
\[
 c_0(k)=\frac1{k+1},\qquad c_1(k)=\frac1{(k+1)(k+2)}.
 \tag{2}
\]
Thus every Taylor coefficient after removal of the explicit powers of \(i\) is positive, and admitting one more full-height exception strictly decreases it.

## The continuum integral and the coefficient measure

The [finite cardinality formula](terminal-cardinality-transfer.md) expresses \(W_{d,k}\) by an alternating sum of \(q=m+1\) positive-length excursion convolutions, with weight \(\binom{k}m/\binom{d-1}m\). When \(d\to\infty,\ u\to0,\ du\to X\in(0,\infty)\), the semicircle integral gives \(p_\nu=e^{i\nu\theta}g(\nu\theta)+o(1)\) uniformly through \(d\). Multiplying the simplex sum by \(u^q\) turns it into the integral \(H_q(X)\). Consequently \(uW_{d,k}\to L_k(X)\).

For \(q\ge1\), write \(Y_q\) for the random variable of density proportional to \((1-y^2)^{q-1/2}\) on \([-1,1]\). Then
\[
 h_q(t)=\frac{2^qqJ_q(t)}{t}
       =\frac{t^{q-1}}{(q-1)!}\mathbb E e^{itY_q}.
 \tag{3}
\]
The second expression follows directly from the \(q\)-fold Jacobi power identity in the finite transfer by taking \(t=\ell\theta\) fixed and dividing by \(\ell^{q-1}\). Terms with zero increments comprise \(O(\ell^{q-2})\) summands for \(q\ge2\). The normalized hyperspherical integral yields the displayed Bessel form. Expanding (1) now gives
\[
 c_\ell(k)=\sum_{m=0}^k(-1)^m\binom{k}m a_\ell(m),\qquad
 a_\ell(m)=\frac{\mathbb E(1+Y_{m+1})^\ell}{m+\ell+1}
 =\frac{2^\ell(m+3/2)_\ell}{(2m+3)_\ell(m+\ell+1)}.
 \tag{4}
\]
Here \((z)_r\) denotes the rising factorial. The last equation uses the symmetric beta variable \((1+Y_{m+1})/2\). For \(\ell=2r\), duplicating the denominator simplifies the last quotient to
\[
 \frac1{m+\ell+1}
 \prod_{b=0}^{r-1}\frac{m+r+3/2+b}{m+2+b}.
\]
For \(\ell=2r+1\) replace \(r+3/2+b\) in the numerator by \(r+5/2+b\). An empty product is one. In every nonempty product each ratio is \(1+\alpha/(m+2+b)\) with \(\alpha>0\). The sequence \(1/(m+c)\) is the \(m\)-moment of \(t^{c-1}\,dt\) on \([0,1]\). Products of such moment sequences correspond to multiplying independent coordinates under their finite positive product measures. Thus \(a_\ell(m)=\int_0^1 t^m\,d\nu_\ell(t)\) for a finite positive measure. Equation (4) gives \(c_\ell(k)=\int_0^1(1-t)^k\,d\nu_\ell(t)\). The factor \(1/(m+\ell+1)\), together with the unit atom term in every ratio, guarantees positive mass throughout \((0,1)\). This proves strict decrease, the bounds, and (2) by direct integration at \(\ell=0,1\).

## Ends and finite-density transfer

Equation (2) and the uniform coefficient bound give \(\Re L_k=X/(k+1)+O(X^3)\) and \(\Im L_k=X^2/((k+1)(k+2))+O(X^4)\). At the other end \(\int_0^\infty |g|<5\) by the [Bessel envelope](../verification/arbitrary-exceptional-height-review.md), so \(|H_q|\le5^q\). The terms with \(m\ge1\) in (1) cost \(O_k(1/X)\), whereas \(\Re H_1\ge X^{-1/2}\) and \(\Im H_1=2+O(X^{-1/2})\) for \(X\ge64\).

For the passage to actual nodes use the [pivotal multiplier](terminal-pivotal-prefix.md) \(E=1+\gamma W_{d,k}\), \(0\le\gamma\le\tau\). At density bounded below and \(d\to\infty\), \(\gamma/\tau\to1\) uniformly: conditional on a Bernoulli sample having size at most \(k\), its size is \(k\) with probability \(1-O_k((1-\tau)/(d\tau))\), and any fixed pivot is then absent with probability \(1-k/d\). At \(\tau=1\) use this terminal limit. Write \(I=\Im W_{d,k}/(ru)\). The full-group normalized expression is \(1+\gamma\Re W_{d,k}+\gamma(\Re T/J)I\), with the [group inequality](one-exceptional-full-height.md) \(\Re T/J\ge -(1+\tau)u^2/(4\tau)\).

On strips \(u\ge u_0>0\) the \(m=0\) term is \(P_d=\sum_{i=1}^dp_i\). There \(\sum |p_i|\le C_{u_0}\). Each \(q\)-fold simplex sum for \(q\ge2\) is bounded absolutely by \(C_{u_0}^q\). Near \(r=0\) the [angular derivative bound](terminal-girth.md) \(|\partial_\theta p_i|\le C(1+i)^{-1/2}\) gives \(O_q(\sqrt d)\) after one derivative of that sum, by summing the other absolute factors independently. Its imaginary part vanishes at \(r=0\) by parity. Dividing by \(ru\) and applying the \(O_k(d^{1-q})\) coefficient makes the correction \(O_{k,u_0}(d^{-1/2})\) in both coordinates. For \(\tau\) bounded below the common-height positive margin transfers. For \(\tau\to0\) use \(0\le u^2\Im P_d/(ru)<3.54\) from the common-height Fejér bound, \(\Re W=O(1)\), and \(|\Re T/J|=O_{u_0}(1/\tau)\) to absorb the same error.

It remains to take \(u\to0\). If \(du\to\infty\), the \(q\ge2\) terms multiplied by \(u\) are \(O_k((du)^{1-q})\), since \(\sum |p_i|\le C/u\). The [one-term limit](one-exceptional-full-height.md) gives \(u\Re W=o(1)\) and \(u^2I\to2\). For bounded \(\tau/u\) the full-group inequality leaves lower limit at least \(1/2\); for \(\tau/u\to\infty\) use \(\Re T/J\ge c\tau\) from the same full-group endpoint estimate. In the latter case \(d\tau\to\infty\), hence \(\gamma/\tau\to1\), and the positive contribution of order \((\tau/u)^2\) dominates the possible real loss \(o(\tau/u)\).

If \(du\to0\), each product of total length \(\ell\le d\) has real part \(1+o(1)\) and normalized imaginary part \(\ell(1+o(1))\), uniformly, by its real Jacobi factors tending uniformly to one and \(\sin(\ell\theta)/(\ell ru)\to1\). Counting positive compositions in the finite cardinality formula yields \(\Re W/d\to c_0(k)\), \(I/d^2\to c_1(k)\): for \(q=m+1\) the two unweighted sums have leading terms \(d^q/q!\) and \(q d^{q+1}/(q+1)!\), respectively. Thus both coordinates are positive and the negative group contribution costs \(O_k((du)^2)\).

At \(du\to X\in(0,\infty)\), \(u\Re W\to\Re L_k>0,\ u^2I\to\Im L_k\in(0,4)\). For bounded \(\tau/u\), \(\tau\to0\) and the group inequality gives a strictly positive lower limit. For \(\tau/u\to\infty\), the group real ratio is positive, and both coordinates of \(W\) are positive. These contradictions give strictness for every sufficiently large fixed \(d\). At such a \(d\) the [dilute theorem](dilute-mixed-terminal-heights.md) handles vanishing selected density as the actual rank grows, and the positive-density fixed-profile transfer handles the other rank sequences.

## Two uniform ranges for all cardinality ceilings

The three strict inequalities for \(L_k\) hold for all \(k\) when \(0<X\le1\), and when \(X\ge\max(64,8k)\).

For the small range we first sharpen the moment bound to \(c_\ell(k)\le 2^\ell c_1(k)\) for \(\ell\ge1\). For \(\ell=2r\) or \(2r+1\) with \(r\ge1\), write the first numerator factor in (4) as \(m+c\), so \(2<c\le\ell+1\). The product of that first ratio with \(1/(m+\ell+1)\) is a convex combination of \(1/(m+2)\) and \(1/(m+\ell+1)\). Its moment measure has density bounded by \(t\) on \([0,1]\). Multiplying by \(1+\alpha/(m+2+b)\), \(1\le b<r\), multiplies this density bound by at most \(1+\alpha/b\) by the product measure formula, since the negative second moment of the additional measure is \(1+\alpha/b\). Here \(\alpha=r-1/2\) for even \(\ell\) and \(r+1/2\) for odd \(\ell\). Hence the full bound is at most \(t\prod_{b=1}^{r-1}(1+(r+1)/b)=t\binom{2r}{r-1}\le 2^\ell t\). For \(\ell=2,3\) there are no extra factors and \(c_2,c_3\le c_1\). Integration against \((1-t)^k\) proves the claim.

All coefficients have the same positive sign before the powers of \(i\). For \(X\le1\),
\[
 \Re L_k/X\ \ge c_0-c_1\left(\tfrac12+
              \sum_{\ell\ge6}2^\ell/\ell!\right)>0,\qquad
 \Im L_k/X^2\ \ge c_1\left(1-\tfrac16-
              \sum_{\ell\ge7}2^\ell/\ell!\right)>0.
\]
The two series are less than \(1/8,1/25\) respectively by the first term and a geometric bound. Also \(|\Im L_k|\le c_1\sinh(2)<4\).

At the other end, let \(D=(J_0(X)^2+J_1(X)^2)^{1/2}\le1.1/\sqrt X\) and \(z=e^{iX}g(X)\). With \(H_0=1\), the convolution identity \(h_2=-4g'\) and the Bessel recurrence give
\[
 H_2=4+4iH_1-4z,\qquad
 H_{q+2}=4H_q+4iH_{q+1}-4e^{iX}h_{q+1}(X)\quad(q\ge1).
\]
Indeed \(h_{q+2}=4h_q-4h'_{q+1}\), and \(h_{q+1}(0)=0\) for \(q\ge1\). Therefore \(d_q=H_q/(2i)^q-1\) starts at \(d_0=0,\ |d_1|=D\). Its second difference at indices \(l-1,l,l+1\) is bounded by \(2l|J_l(X)|/X\le 2l/X\), including \(l=1\). The last bound follows from the integer-order Fourier integral. Summing the second differences twice gives
\[
 |d_q|\le qD+(q^3-q)/(3X).
\]
Put \(v=2k/X\le1/4\). In (1) the terms with \(m\ge2\) have total absolute value at most
\[
 \frac{2v^2}{1-v}+
 \frac{2Dv^2(3-2v)}{(1-v)^2}
 +\frac{4v}{X}\left((1-v)^{-4}-1\right)<\frac65v \quad(v>0).
\]
This follows by elementary geometric differentiation and the bounds \(D\le11/80,\ X\ge64\); after dividing by \(v\), each term increases with \(v\). Also \(|H_2+4|\le8D+4|g(X)|\le8D+8X^{-3/2}<6/5\). Hence \(-\Re H_2>14/5\). The \(m=1\) term alone supplies positive real part greater than \(7v/5\), and \(\Re H_1>0\). Its imaginary contribution has absolute value less than \(3v/5\), so the total change from \(\Im H_1\) is less than \(9v/5\). Since \(\Im H_1\in[2-2D,2+2D]\), this proves both imaginary inequalities. At \(k=0\) the \(H_1\) estimates suffice.

## The limit of many allowed exceptions at bounded frequency

Uniformly for \(X\) on compact real intervals,
\[
 \frac{kL_k(X)}X\longrightarrow1,\qquad
 \frac{k^2\Im L_k(X)}{X^2}
   \longrightarrow \frac12+\frac12\,\mathbb E\frac{\sin(XY)}{XY},
 \tag{5}
\]
where \(Y/2\) has the arcsine distribution on \([0,1]\) and both ratios have their removable values at zero. The second limit is at least \((1-1/\pi)/2\) for \(X\ge0\), since \(\sin s/s\ge-1/\pi\). Thus for any fixed bounded frequency interval, the three strict tests hold on its positive part for all sufficiently large \(k\).

To see (5), (4) has only distinct simple poles at negative integers when \(\ell\ge1\). For \(\ell\ge2\) the coefficient of \(1/(m+2)\) is the limit of \((m+2)a_\ell(m)\) at \(m=-2\). In the beta quotient the single vanishing denominator factor is \(2(m+2)\), and this residue is
\[
 A_\ell=\frac{2^{\ell-2}(1/2)_{\ell-1}}{(\ell-1)!}
       =\tfrac12\,\mathbb E Y^{\ell-1}.
\]
The other poles have indices \(a>2\), giving \(k^2 B(a,k+1)\to0\) in the binomial difference. Thus \(k^2 c_\ell(k)\to A_\ell\) for \(\ell\ge2\), while \(k^2c_1(k)\to1\). The sharpened bound above gives \(k^2c_\ell(k)\le2^\ell\), justifying compact uniform termwise limits. Summing the odd terms gives the sinc in (5).

## Directed compact test

The [checker](check_fixed_cardinality_bessel.py) encloses the real, imaginary and complementary imaginary components at the endpoints and midpoint of each cell by 160-bit ball arithmetic using the recurrence for \(H_q\). In the unit-simplex expression from (3), each summand is
\[
 (-1)^m\binom km X\int_0^1 t^m\mathbb E e^{iXt(1+Y_{m+1})}\,dt .
\]
Consequently the third derivative of any component has absolute value at most \(2^k(8X+12)\). On a cell of width \(h\) with upper endpoint \(b\), the quadratic interpolation error is at most \(2^k(8b+12)h^3/48\), because \(|s(s-1/2)(s-1)|\le1/8\) on \([0,1]\). The three Bernstein coefficients of that interpolant are its endpoint values and twice its midpoint value less half the sum of its endpoints. A lower bound for the smallest coefficient, less the rounded-up interpolation error, applies to every point in the cell. Each ceiling is decided separately. A negative upper bound at a sampled point separately records a strict violation of the tested sufficient inequality.

The [directed Kanako result](../verification/fixed-cardinality-bessel-8.json) at mesh \(1/64\) gave strictly positive cell bounds for all three components and each \(k=2,\ldots,8\) on \([1,64]\). Its smallest bound including interpolation was \(81268483/8589934592\), for the imaginary component at \(k=8\) on \([1,65/64]\). The process exited successfully and peaked at \(41807872\) bytes. The two uniform ranges above complete the positive-frequency axis for each of these seven ceilings. The cases zero and one were proved in the [common-height theorem](equal-terminal-all-counts.md) and the [one-exception theorem](one-exceptional-full-height.md). Taking the maximum of their finitely many threshold and rank requirements gives the physical-board statement.
