# A single full-height exception at every selection density

There is \(d_*\) such that for every fixed \(d\ge d_*\) there is \(N_d\) with the following property. For all \(n\ge N_d\), arbitrarily many long physical columns of height \(n-1-d\), at most one additional full column of height \(n-1\), arbitrary numbers of both short columns, and any finite nonnegative column weights give \(n\) simple negative roots. More generally all four present strict actual-node signs hold for any selected list whose terminal family is \(|D|\le1\) on its last \(d\) rows. The [finite-profile theorem](terminal-cardinality-certificate.md) also covers every \(d\le8\). The proof here gives no explicit \(d_*\).

Write \(W=W_{d,1}\), \(I=\Im W/(ru)\), \(\gamma=(d-1)\tau^2/(1+(d-1)\tau)\) as in the [single-ceiling transfer](terminal-cardinality-transfer.md). For each full group the limiting numerator divided by \(J>0\) is
\[
               V=1+\gamma\Re W+\gamma(\Re T/J)I,\qquad
               \Re T/J\ge-(1+\tau)u^2/(4\tau).                       \tag{1}
\]
The free double-column theorem gives \(I>0\) for \(d\ge3\). We exclude a sequence of nonpositive \(V\)'s with \(d\to\infty\). A positive limiting \(\tau\) was handled in the single-ceiling transfer, so take \(\tau\to0\).

On every strip \(u\ge u_0>0\), the two-fold convolution bounds there yield \(\Re W=O(1)\), and \(u^2I=u^2 S_d^*+O_{u_0}(1/d)\). The [uniform Fejér bound](growing-terminal-deficit.md) gives \(0\le u^2 S_d^*<3.54\). As \(\gamma\le\tau\), (1) gives a positive lower limit.

Suppose \(u\to0\) and put \(L=\min(d,1/u)\), taking \(L=d\) at zero. The transfer gives \(I\ge cL^2\) and \(|W|=O(L)\). If \(\tau L\to\infty\), then \(u=o(\tau)\), \(d\tau\to\infty\), and \(\gamma\sim\tau\). On this range \(\Re T/J\ge c\tau\) for every full group. Indeed the empty case has \(\Re T\sim\tau^2,\ J\asymp\tau\). The remaining multipliers \(M\) have positive real endpoint values in \([\tau,3\tau]\) and angular changes \(O(u)\), uniformly, by their explicit polynomials. Thus \(\Re T\ge c\tau^3\). The normalized imaginary group polynomial is \(O(\tau^3+u^2)=O(\tau^2)\), by its order-three endpoint and bounded derivative in \(u^2\). Hence the positive term in (1) dominates the possible loss \(O(\tau L)\). [Full-group polynomials](positive-density-full-columns.md)

We can now take \(\tau L=O(1)\). If \(du\to\infty\), then \(u^2I\to2\) by the free double-column limit. In addition \(\Re W=o(1/u)\). Indeed the real part of \(Z_d=\sum_{\ell=0}^d a^\ell A_\ell\) differs from \(2=\Re(4/(1-a^2))\) by \(O(1/(u\sqrt{du}))\), from the oscillatory beta-tail estimate for \(\mathbb E[(1-T+Ta^2)^{d+1}/T]\). The subtracted two-fold triangular sum divided by \(d-1\) costs \(O(1/(du^2))\). Thus \(\gamma\Re W=o(1)\) and (1) gives \(V\ge1/2-o(1)\). [Beta-tail and Jacobi envelope](free-frequency-cutoff.md)

If \(du\to0\), then \(\Re W/d\to1/2\), since all \(a^\ell A_\ell\to1\) uniformly on \(\ell\le d\). Further \(I=O(d^2)\): each single summand has normalized imaginary part at most \(\ell/r\), and a double summand at most \((i+j)/r\), by \(|\sin(k\theta)|\le k\sin\theta\) and \(|A_i|\le1\). The negative contribution in (1) is \(O((du)^2)=o(1)\).

## The remaining simultaneous limit

Pass to \(du\to X\in(0,\infty)\), \(d\tau\to Y\in[0,\infty)\). The elementary semicircle moment gives \(a^\ell A_\ell=e^{i\ell\theta}g(\ell\theta)+o(1)\) uniformly for \(\ell\le d\), \(g(t)=2J_1(t)/t\), by expanding the logarithm of \(\cos\theta+iV\sin\theta\). Thus the one- and two-dimensional Riemann sums in \(W\) give
\[
  \frac{\Re W}{d}\longrightarrow F(X)/X,\qquad
  u^2I\longrightarrow P(X),
\]
\[
 \begin{split}
 C(X)&=\int_0^X g(t)\cos t\,dt,\qquad S(X)=\int_0^X g(t)\sin t\,dt,\\
 F(X)&=C(X)+\frac4X[g(X)\cos X-1+S(X)],\\
 P(X)&=S(X)+\frac4X[g(X)\sin X-C(X)].
 \end{split}                                                         \tag{2}
\]
The triangular exponential term uses the ordinary convolution \(g*g=-4g'\). For example the \(q=2\) Jacobi convolution identity in the preceding transfer, divided by its number of summands and sent to this bounded Bessel scale, gives \((g*g)(t)=8J_2(t)/t=-4g'(t)\). Integration by parts gives (2).

We prove \(F(X)>0\) and \(P(X)<4\) for every \(X>0\). Recurrences for \(J_0,J_1\) give
\[
 C=2(J_0\sin X-J_1\cos X),\quad S=2(1-J_0\cos X-J_1\sin X),
 \qquad (XF)'=C-2J_3(X)\cos X.                                     \tag{3}
\]
The last identity uses \(Xg+4g'=-2J_3\). Moreover
\[
 C(X)=\frac2\pi\int_0^2 \sqrt{(2-t)/t}\,\sin(Xt)\,dt>0 .
\]
Pair adjacent half-waves after extending this strictly decreasing positive weight by zero. The same beta transform gives \(S(X)<4\), since the integral of that weight including \(2/\pi\) is \(2\), and \(1-\cos(Xt)<2\) except on a discrete set.

On \(0<X\le\pi/2\), \(g(t)\ge1-t^2/8\) by the variance of the semicircle. Hence \(C\ge(1-\pi^2/32)\sin X>2X/5\), whereas \(2|J_3(X)|\le X^3/24<2X/5\) by its normalized spherical integral. On \(\pi/2\le X\le3\pi/2\), \(J_3(X)>0\) and \(\cos X\le0\). For the former assertion write \(y=X^2/4<6\). The spherical series of \(J_3\), divided by \((X/2)^3/6\), is bounded below by \(1-y/4+y^2/40-y^3/720\). This cubic decreases through \(y=6\), where it equals \(1/10\); the remaining alternating tail starts positive with decreasing terms. Thus (3) proves \(F>0\) up to \(3\pi/2\).

For \(X\ge3\pi/2\) the norm \(D=(J_0^2+J_1^2)^{1/2}\) is at most \(41/100\), since \((D^2)'=-2J_1^2/X\) and \(|J_0(4)|<2/5,\ |J_1(4)|<7/100\). Consequently \(S-1+g\cos X\ge1-2D-2D/X>0\), using \(\pi>31/10\), and (2) gives \(F>0\) there as well.

For \(X\le\pi\), \(g\) is positive throughout \([0,X]\). Indeed its series at \(y=t^2/4\le5/2\) is bounded below by \(1-y/2+y^2/12-y^3/144>0\), using the decreasing cubic and the positive-first alternating tail. Therefore \(g*g\ge0\), and \(P=S-X^{-1}\int_0^X(g*g)(t)\sin t\,dt\le S<4\). For \(X\ge\pi\) the same monotone norm obeys \(D\le1/2\) by \(|J_0(3)|<27/100,\ |J_1(3)|<35/100\). Now \(C>0\), \(S\le3\), \(|g|\le1/X\), so \(P\le3+4/X^2<4\). The four rational bounds at \(3,4\) used here follow by sandwiching each Bessel series \((x/2)^j\sum_{l\ge0}(-x^2/4)^l/(l!(l+j)!)\) between its truncations through \(l=7,8\).

Here \(d\gamma\to Y^2/(1+Y)\), \(\gamma/\tau\to Y/(1+Y)\). Equation (1) gives
\[
 \liminf V\ \ge\ \frac{1+Y(1-P(X)/4)+Y^2 F(X)/X}{1+Y}>0.
\]
This excludes the final regime, and proves a strict limiting sign at every density and angle for every sufficiently large fixed \(d\). For such fixed \(d\), the [common dilute theorem](dilute-mixed-terminal-heights.md) covers sequences of actual ranks with vanishing selected fraction. Every other sequence has a positive limiting density and the fixed-profile transfer applies by continuity. If the exceptional physical column is absent from a choice, use the [common-height theorem](equal-terminal-all-counts.md). The four strict sign groups at the actual nodes yield the asserted whole-board result.

## Allowing the exceptional height to vary

There exist \(\epsilon>0,d_0\) such that, for all fixed \(d\ge d_0\), the same result holds with the exceptional height anywhere in \([n-1-\epsilon d,n-1]\). The common rank threshold at each \(d\) is independent of that height. To prove this stronger quantifier it suffices to exclude failing sequences with \(d\to\infty,\ f/d\to0\), where \(n-1-f\) is the exceptional height.

The first \(f\) reverse terminal positions are forbidden and at most one of the following \(h=d-f\) positions may be occupied. Write \(P_f=\sum_{j=1}^f p_j\), \(C_{f,d}=\sum_{f<i,\ j\ge1,\ i+j\le d}p_i p_j\), \(\gamma_h=(h-1)\tau^2/(1+(h-1)\tau)\). Conditioning on the occupied terminal set gives exactly
\[
 E=1+\tau P_f+\gamma_h(P_d-P_f-C_{f,d}/(h-1))
     =1+(\tau-\gamma_h)P_f+\gamma_h(W+D_f),
\quad D_f=C_{0,d}/(d-1)-C_{f,d}/(h-1).
\]
Indeed every forbidden leading position gives an unrestricted suffix at a pivotal addition; on the active segment a pivot has precisely one other occupied row uniformly among the other \(h-1\) positions. A marked row inside the suffix subtracts the product of the two unrestricted excursions at this cut.

On every \(u\ge u_0>0\), both coordinates of \(C_{f,d}\) are bounded uniformly, including at \(r=0\) by the [central convolution derivative estimate](free-frequency-cutoff.md), with arbitrary lower summation endpoint. At \(\tau\ge\delta>0\), \(E\) tends in both coordinates to the common-height multiplier \(1+\tau P_d\), with an \(O_{u_0}(1/h)\) error. At \(\tau\to0\), its real coordinate tends to 1. Its imaginary coordinate divided by \(r u\tau\) equals
\[
   (1-\gamma_h/\tau)S_f^*+(\gamma_h/\tau)S_d^*+O_{u_0}(1/h).
\]
Multiplying by \(u^2\) puts this convex combination in \([0,3.54]\) up to \(O(1/h)\). Any small negative error has negligible influence since \(|\Re T/J|=O_{u_0}(1/\tau)\); the short groups have positive limiting \(J\) on the strip at \(\tau=0\), and the empty group has \(J\asymp\tau\). Inequality (1) now gives a positive lower limit.

For \(u\to0\), put \(\epsilon_d=f/d\). The elementary Jacobi envelope yields
\[
      |D_f|=O(\epsilon_d L),\qquad
      |\Im D_f|/(ru)=O(\epsilon_d L^2).
\]
For the first inequality, changing the denominator costs \(O(fL^2/d^2)\), and discarding \(i\le f\) costs \(O(\min(f,L)L/d)\). If \(du\ge1\), dividing absolute values by \(ru\) costs \(O(L)\). If \(du<1\), use \(|\sin((i+j)\theta)|\le(i+j)u\) termwise in the same estimates, costing at most \(O(d)=O(L)\). Consequently \(\Im E/(ru)\ge\gamma_h(cL^2-O(\epsilon_d L^2))\), as \(S_f^*\ge0\). Also \(|\Re(E-1)|=O(\tau L)\). This proves positivity when \(\tau L\to\infty\), exactly as above.

If \(\tau L=O(1)\), the real costs \(\gamma_h D_f\) and \((\tau-\gamma_h)P_f\) are \(o(1)\), using \(\tau-\gamma_h\le1/(h-1)\), \(|P_f|\le f\). At \(du\to\infty\) the scaled imaginary coordinate \(u^2\Im E/(ru\tau)\) is a convex combination of \(u^2 S_f^*\) and \(u^2 I+o(1)\to2\); its upper limit is at most \(3.54\). At \(du\to X<\infty\), the bound \(S_f^*\le C f^2\) gives \(u^2 S_f^*\to0\). We also have \(h/d\to1\), whence the same limiting \(\gamma\)-ratios as before. The \(X=0\) and \(0<X<\infty\) arguments above therefore apply without any loss. This exhausts the sequences and proves the claim.
