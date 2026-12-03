# A growing terminal deficit for dense equal-height selections

For each \(\delta>0\) there exist \(c_\delta>0\) and \(n_\delta\) such that for all \(n\ge n_\delta\), all integers \(0\le d\le c_\delta\sqrt n\), and every specified set of \(m\ge\delta(n-1)\) columns of the common height \(n-1-d\), all four present grouped coefficients have the strict outward sign at every positive Jacobi node. Short-column counts and nonnegative column weights are arbitrary. This concerns each specified large selected subset; smaller selected subsets remain separate coefficients of the board. The integer deficit can grow without any additional rank threshold depending on its value.

## A lower bound independent of the terminal length

Use \(q=1-\tau,\ x=r^2,\ u=\sqrt{1-x},\ a=r+iu,\ w=(1+ra)/2,\ e=(1+\tau)/2\) from the [terminal formula](terminal-deficits.md). In that formula put \(Z_d=\sum_{\ell=0}^d a^\ell A_\ell\), \(B=\Re Z_d,\ P=(u/r)\Im Z_d\). For each of the four combined multipliers \(M\) write \(T=(r\tau+iue)^2 M,\ J=\Im T/(ru)\). After addition of the terminal segment the limiting numerator is
\[
 J(q+\tau B)+\tau (\Re T/u^2)P .
\]
Its denominator is \(|1-qw|^4\). On \(\tau\in[\delta,1]\) the full-height factors \(J\) have a common positive lower bound by the [four explicit numerators](positive-density-full-columns.md).

The Fejér square yields \(B\ge b_0(d)/2\). The sine factor \(P\) is exactly \(u^2 S_d^*\). The [central parity bound](finite-central-cutoff.md) and the [upper-angle sine bound](finite-upper-frequency.md) therefore give \(0\le P<3.54\) throughout. At the same time, with the beta law \(T_0\sim{\rm Beta}(3/2,3/2)\),
\[
 4-b_0(d)=\mathbb E[(1-T_0)^{d+1}/T_0]
       \le \frac8{\sqrt{\pi(d+1)}} .
\]
Here \(b_0=\mathbb E[(1-(1-T_0)^{d+1})/T_0]\) by geometric summation; integrate \(8t^{-1/2}\exp(-(d+1)t)/\pi\) for the bound. Thus \(b_0>3.8\) at \(d\ge600\). The [terminal multiplier inequality](terminal-deficits.md) gives \(\Re T/u^2\ge-(1+\tau)J/(4\tau)\). If this real part is negative, the numerator is at least
\[
 J\left[(1+\tau)(1-3.54/4)-\tau(4-b_0)/2\right]>0.11J.
\]
If the real part is nonnegative, \(B\ge1.9\) suffices directly. The endpoint values follow by continuity for each \(d\). The finitely many \(d<600\) have positive minima on \([0,1]\times[\delta,1]\) by the fixed-deficit theorem. Since \(|1-qw|^4\le16\), these arguments give one positive lower bound \(m_\delta\) for every \(d\) and every group.

## Contours for a variable deficit

Write \(N=d+1\). For each raw short mask \(S\) the generating function of the marked paths is \(B_S(z)E_d(z;q)/(1-qC(z))\). Its coefficient of the formal variable \(q^k\) comes from
\[
 B_S C^k+\sum_{\ell=1}^d A_\ell z^\ell B_S
       \bigl(C^k-\mathbf1_{k\ge1}C^{k-1}\bigr).
\]
Let \(P_{k,S,d}(z)\) be the signed radical coefficient of this expression and \(b_{k,S,d}^{[p]}\) its contracted reverse coefficient of order \(v^p,\ v=1/n\), including the divisor \(r\). Uniformly for \(p\ge0\),
\[
 |b_{k,S,d}^{[p]}|\le C_\delta N^2(k+1)(1+\epsilon)^k
                       [C_\delta\max(1,p)N]^p,                    \tag{1}
\]
where \(\epsilon>0\) can be chosen so that \((1-\delta)(1+\epsilon)<1\).

Here are the contour bounds proving (1). For \(r\ge1/2\), take the oriented boundary of the union of disks of radius \(\lambda=c/N\) about \(a,\bar a\), with \(c>0\) sufficiently small in terms of \(\epsilon\). For \(r\le1/2\) these disks stay separated. On all contours the two branch values \(C_\pm(z)=(1+rz\pm\sqrt{1-2rz+z^2})/2\) have modulus at most \(1+\epsilon\): their value at a disk center has modulus at most one and its variation is \(O(\sqrt c)\). The divided difference for \(B_SC^k\) consequently costs at most \(C(k+1)(1+\epsilon)^k\), also at \(k=0\). As \(|A_\ell(r)|\le1,\ |z|^\ell\le(1+\lambda)^d\le e^c\), the terminal polynomial costs at most an additional factor \(C N\).

On the corresponding reciprocal neighborhoods of radius \(\lambda/8\), put \(Q=1/[\lambda(\lambda+u)]\). The two pole distances give a bound \(C Q\) for the reciprocal of the Jacobi denominator; also \(|r-\xi|\le C(\lambda+u)\). In the [reverse generating function recurrence](sublinear-spectral-bound.md), take \(p+1\) nested disks for order \(p\). A composition block of length \(l\) costs \(C Q(\lambda+u)(Cp/\lambda)^{l-1}\), including the factor \(r-\xi\) inside the differentiated analytic function. Summing the compositions therefore bounds \(\widehat G_p(1/z)\) by \(C Q(Cp/\lambda)^p\) at positive orders and by \(C Q\) at order zero. The original residue integrand is regular at zero. Its contour has length \(O(\lambda)\). For \(r\ge1/2\) we have \(\lambda Q\le1/\lambda\) and \(1/r\le2\), giving (1). For \(c'/N\le r\le1/2\), separation gives \(\lambda Q=O(1)\), compensating the factor \(1/r\le N/c'\).

For \(r<c'/N\), use fixed circles of radius \(\lambda\) about \(+i,-i\) and allow complex \(|r|\le 2c'/N\), with \(c'\) small compared with \(c\). The reciprocal denominators have modulus at least a constant times \(\lambda\), since the two poles move only \(O(c'/N)\). On this complex disk the semicircle formula bounds \(|A_\ell(r)|\le(1+C c'/N)^\ell=O(1)\) for \(\ell\le d\). Indeed \(|r+i\sqrt{1-r^2}\,t|\le1+C c'/N\) for \(|t|\le1\). The same undivided bound holds on this disk. Its contraction is an odd polynomial in \(r\), since each shift by \(\ell\) is multiplied by \(A_\ell\) of parity \(\ell\). The maximum modulus principle applied to the quotient costs only \(N/(2c')\). This completes (1) also at \(r=0\).

## Removing the rank and return tails

Write \(L=n-1-d-\max S\) and \(w_k=(L-m)_{\underline{k}}/L_{\underline{k}}\), with \(w_k=0\) past the available count. For present masks \(\tau=m/L\ge\delta\), \(L=n-O_\delta(n^{1/3})\). Take \(K=\lceil C_\delta'\log n\rceil\) sufficiently large. By the unit-disk Schur bound for \(B_SC^k\), each terminal shift changes the absolute unnormalized coefficient bound by at most an absolute constant. The [node Christoffel–Darboux bound](positive-density-full-columns.md) hence gives \(|b_{k,S,d}|\le C N n^6\) for all \(k\). Since \(w_k\le(1-\delta)^k\), the finite return tail beyond \(K\) is \(O_\delta(n^{-3})\).

For \(k\le K\) expand the rational reverse transfer in \(v\) before order \(J=\lceil C'(d+K+\log n+5)\rceil\). The [coefficient-norm Cauchy bound](positive-density-full-columns.md) gives
\[
 C_0^{\,d+k+5}\,[2(d+k+5)/n]^J
\]
for the remainder, for an absolute \(C_0>1\). In detail the largest reverse shift is at most \(d+k+4\). The new multipliers \(A_\ell\) have coefficient norm at most \(3^\ell\) by their three-term recurrence, and there are at most \(2d+1\) contributing shifts. The odd division by \(r\) preserves coefficient norm. These factors are absorbed by the exponential prefactor. Because \(d=O(n^{1/3})\), the bracket is at most \(n^{-1/2}\) for all sufficiently large \(n\). Summing over \(k\le K\) costs \(O_\delta(n^{-3})\) for a sufficiently large fixed \(C'\).

Now \(C_\delta JN/n\to0\) uniformly. With \(w_k\le q^k\), (1) and geometric summation give a total positive-order error \(O_\delta(N^3/n)\). Specifically, if \(B=C_\delta N/n\) and \(JB\le1/2\), then \(\sum_{p=1}^J(pB)^p\le B\sum_{p\ge1}p\,2^{-(p-1)}\). For order zero the replacement by the geometric weight costs \(O_\delta(N^2/n)\), by \(0\le q^k-w_k\le k^2q^{k-1}/(L-k)\) and (1). This bound includes \(q=0\) with \(0^0=1\). The free tail in the order-zero sum costs \(O_\delta(n^{-3})\) by increasing \(C_\delta'\). The infinite geometric contraction is exactly the raw terminal limit \(\Phi_{S,d}\).

For the combined second group the two capacities differ by one. The relative binomial factor of its second mask is exactly the first mask's \(q\). The two \(q\)-values differ by \(O(1/n)\). Differentiating the geometrically weighted order-zero series term by term in (1) bounds \(\partial_q\Phi_{S,d}\) by \(O_\delta(N^2)\), costing \(O_\delta(N^2/n)\) in the common normalization. When the second term is absent the multiplier is zero. These estimates bound the total error in each grouped limit by \(C_\delta''(d+1)^3/n+O_\delta(n^{-3})\), proving the preliminary cube-root range.

## The square-root range

The preceding argument gives \(d\le c_\delta n^{1/3}\) directly. To reach the stated square-root range, retain the angular dependence of the terminal sum in (1). Put
\[
 A(r,N)=1+\min(N^2,u^{-2})\quad(r\ge1/2),\qquad A(r,N)=N\quad(0\le r<1/2).
\]
In (1) the prefactor \(N^2\) can be replaced by \(C_\delta A(r,N)\). On the upper half the absolute terminal shifts cost at most \(C\min(N,1+5.2/u)\) by the real Jacobi envelope, and the contour contributes \(\lambda Q\le C\min(N,1/u)\). On the lower half the separated poles cost \(O(1)\) after integration and at most \(O(N)\) after division by \(r\). The terminal sum there is bounded: on the real axis \(\sum|A_\ell|\le4.8\). For the required complex disk \(|r|\le2c'/N\), the semicircle integral gives, for \(0\le\ell\le d\),
\[
 |A_\ell(r)|\le C[(3/4)^\ell+\mathbb E|V|^\ell],\qquad V\ \text{semicircular}.
\]
In fact \(|r+i\sqrt{1-r^2}\,V|\le |V|+C c'/N\); split at \(|V|=1/2\) and use \((1+C c'/N)^\ell=O(1)\) on the upper part. Also \(\sum_{\ell\ge0}\mathbb E|V|^\ell<\infty\) by integrability of \(\sqrt{1-V^2}/(1-|V|)\). Multiplication by \(|z|^\ell\le e^c\) preserves the bound. Thus only the removable division costs \(O(N)\) on these contours.

For \(r\ge1/2\), each of the four free grouped margins actually exceeds \(c_\delta' A(r,N)\). At \(u=0\) the real multiplier \(T\) equals \(\tau^2 M(1)\), with \(M(1)=1,\tau,\tau,(1+2q)\tau\) for the empty, first, both-short and combined masks. Therefore \(\Re T\ge c_\delta''>0\) once \(u\) is sufficiently small, uniformly at \(\tau\ge\delta\). At such \(u>0\), the [free Fejér lower bound](free-frequency-cutoff.md) gives \(P\ge c\min(1,d^2u^2)\) for \(d\ge2\). The first term of the free numerator remains bounded below since \(B\ge b_0/2\ge1/2\). The positive second term is at least \(c_\delta\min(d^2,u^{-2})\), and \(N\le3d/2\) here. Away from this small-angle region \(A(r,N)\) stays bounded and the preceding uniform margin applies. The two bounded deficits satisfy the same comparison by their positive uniform margins and bounded \(N\).

Set \(d\le c_\delta\sqrt n\), choosing \(c_\delta\le1/8\). The elementary Cauchy truncation still gives \(2(d+K+5)/n\le n^{-1/2}\) for all sufficiently large ranks. The same \(J\) now satisfies \(C_\delta JN/n\le C_\delta C'c_\delta^2+o(1)\), which is below \(1/2\) on reducing \(c_\delta\). The summation from the previous section, including the free \(q\)-derivative for the second capacity, thus gives absolute error \(O_\delta(A(r,N)N/n)+O_\delta(n^{-3})\). On the upper half its ratio to the margin is \(O_\delta(N/n)+O_\delta(n^{-3})\). On the lower half its ratio to the uniform positive margin is \(O_\delta(N^2/n)+O_\delta(n^{-3})\). A sufficiently small \(c_\delta>0\) and then a sufficiently large \(n_\delta\) prove the square-root theorem.
