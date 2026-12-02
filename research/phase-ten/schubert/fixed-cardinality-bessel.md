# A one-variable test for any fixed number of full-height exceptions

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

The [finite cardinality formula](terminal-cardinality-transfer.md) expresses \(W_{d,k}\) by an alternating sum of \(q=m+1\) positive-length excursion convolutions, with weight \(\binom{k}m/\binom{d-1}m\). When \(d\to\infty,\ u\to0,\ du\to X\in(0,\infty)\), the semicircle integral gives \(p_i=e^{ii\theta}g(i\theta)+o(1)\) uniformly through \(d\). Multiplying the simplex sum by \(u^q\) turns it into the integral \(H_q(X)\). Consequently \(uW_{d,k}\to L_k(X)\).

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
