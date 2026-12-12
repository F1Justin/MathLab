# Strict row interlacing at the critical block threshold

Write \(r=W(n)\), \(re^r=n\). For an integer \(j\ge2\) let
\[
 P_{v,j}(c,t)=v![z^v]\exp\left(cz+\sum_{2\le h<j}z^h/h!
                         +t\sum_{h\ge j}z^h/h!\right).
\]
Write \(x_{v,i}\) for the magnitudes of its negative roots, in
increasing order, at fixed \(c,j\). In the ordinary case \(c=1\) put
\[
 a_{v,k}=[y^k]P_{v,j}(1,1+y)/v!,\qquad R_{v,i}=a_{v,i-1}/a_{v,i}.
\]

**Local theorem.** Suppose \(c=1\), \(j/r^{3/2}\to b\in(0,\infty)\)
and \(j/r\bmod1\to\alpha\) on the circle. Put
\(\beta=\operatorname{dist}(\alpha,\mathbb Z)\). If
\(b^2>\beta(1-\beta)\), eventually all rows from \(n\) to \(n+j\)
have only simple negative roots. Every \(n\le v<w\le n+j\) satisfies
\[
 x_{w,i}<x_{v,i}<x_{w,i+1},                                      \tag{1}
\]
where each comparison is required when both indices exist.
Uniformly over these pairs and every rank present in the older row,
\[
 \log\frac{x_{v,i}}{x_{w,i}}
      =(1+o(1))\log\frac{R_{v,i}}{R_{w,i}}.                       \tag{2}
\]
The same conclusions hold if \(j/r^{3/2}\to\infty,\ j=o(\sqrt n)\).

**Prefix theorem.** Put
\[
 H_*=\frac{\pi^2}{6}-\frac14+\frac34\log\frac32,\qquad
 J_H(r)=\tfrac12 r^{3/2}-\tfrac38\sqrt r\log r+H\sqrt r.
\]
For each fixed \(H>H_*\), all sufficiently large \(N\) and every
integer \(J_H(W(N))\le j\le N\), all rows through \(N\) have exactly
\(\lfloor v/j\rfloor\) simple negative roots and satisfy (1) at every
distance \(1\le w-v\le j\), for every \(c\ge1\). At \(c=1\), (2)
holds uniformly for **every** \(j\le v<w\le N\), without a restriction
on \(w-v\).

The constant \(H_*\) in this uniform prefix assertion is sharp. The
[upper-envelope theorem](../../../phase-eleven/row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md)
gives nonreal last rows on a subsequence at every fixed constant
below \(H_*\), up to integer rounding. To contradict a proposed
smaller upper threshold choose an intermediate constant. In
particular the prefix assertion holds with the simpler lower bound
\(j\ge W(N)^{3/2}/2\). The local phase hypothesis alone concerns
only the specified window.

We prove the assertions at \(c=1,\ j=o(\sqrt n)\) first. In addition
to the local hypotheses we allow \(j\ge J_H(r)\) with fixed
\(H>H_*\). The proof uses the
[two insertions](../../../priority-frontier/partitions/coefficient_row_shifts.md)
on both the central and the competing angular periods of the
coefficient integral. The extra comparison at the old zero needs
an error small relative to a row difference. Its required scale
will be explicit below.

The prior [window theorem](../../../priority-frontier/partitions/logarithmic_window_interlacing.md)
covers the two ends in the supercritical range. The
[inner displacement theorem](ordinary-transition-inner.md)
also gives the inner motion there. The additions here are the
motion at the outer ranks, control of the weighted differences
where angular periods compete, and the sharp prefix constant.

## Two displacements and the inner ranks

Let \(L=\log n,\ d_0=n(1+r)/j^2\). Throughout this part
\(j\ge c_1 L^{3/2}\) for some fixed \(c_1>0\), and
\(d_0/L\to\infty\). Work at the shifted magnitudes
\(p_{v,i}=1+x_{v,i}\). We shall show
\[
 \log(p_{n,i}/p_{n+1,i})\sim\log(R_{n,i}/R_{n+1,i})>0,\qquad
 p_{n+j,i+1}>p_{n,i}.                                           \tag{3}
\]
For outer ranks \(i/d_0\to\infty\) the second comparison will also
give
\[
 \log(p_{n+j,i+1}/p_{n,i})\sim\log(R_{n+j,i+1}/R_{n,i})>0.        \tag{4}
\]

For \(i=O(d_0)\) we use the
[critical inner theorem](../../../priority-frontier/partitions/critical_lambert_inner.md)
and its [Lambert and Airy proof](../../../priority-frontier/partitions/lambert_inner_circles.md).
Here is the precise extension needed when \(b<1/2\). In units of
\(n/r^2\) the limiting stationary height in period \(h\) at bounded
mark amplitude \(a\) and phase \(\theta\) is
\(-2\pi^2h^2+b^{-2}\Phi_a(\theta+2\pi h\alpha)\), with
\(\Phi_a(\psi)=\Re(Z+Z^2/2),\ Z=W_0(ae^{i\psi})\). Since
\(-\Phi_a'(\psi)=\Im Z\in(0,\psi)\) for \(0<\psi<\pi,\ a>0\),
the advantage over the central period in the \(\Phi_a\) terms is
at most \(2\pi^2\beta_h(1-\beta_h)\), where
\(\beta_h=\operatorname{dist}(h\alpha,\mathbb Z)\).
The [phase inequality](../../../phase-eleven/quartic-colouring/threshold/critical-phase.md)
gives \(\beta_h(1-\beta_h)\le |h|\beta(1-\beta)\). The resulting
strict height gap on each compact amplitude interval is all that
is needed in place of (2) of the critical inner theorem. Even at
equality \(b^2=\beta(1-\beta)>0\) the bound on a positive advantage
is strict at finite amplitude, so compactness over the finitely many
relevant periods gives the gap. This applies in particular to the
limiting half-integer phase at the prefix bound. If \(b=\infty\),
the Lambert proof already gives the required remote-arc estimates.

The gap absorbs all polynomial factors from row insertions, also on
the bounded contour deformations and for compact complex perturbations
in the Airy coordinate. The cited inner proofs therefore give the
absolute ranks, simplicity and both strict comparisons in (3).
We record the displacement, including ranks growing up to \(O(d_0)\).
Put \(B(z)=\sum_{h\ge j}z^h/h!\),
\(g(v)=B(re^{v/j})/B(r)\) and
\[
 f(v)=\{e^{re^{v/j}}-e^r-nv/j\}/d_0,\qquad E=f-a g.
\]
Here \(p=d_0a/B(r)\) is the positive shifted radius on the negative
axis. On compact complex sets \(f\to v^2/2,\ g\to e^v\) with
derivatives. At fixed rank the
[Airy shift calculation](../../../priority-frontier/partitions/growing_inner_airy.md)
gives \(p_{n,i}-p_{n+1,i}\sim 1/(j B(r)g'(u_c))\) and
\(p_{n,i}\sim d_0a_c/B(r)\), where the exact fold satisfies
\(u_c\to1,\ a_c\to1/e\). Thus the logarithmic displacement is
asymptotic to \(1/(jd_0)\).

For \(i\to\infty,\ i=O(d_0)\), use the lower saddle
\(v_-=u(y)-\mathrm i y,\ 0<y\le y_1<\pi\), at the old root.
In the notation of the Lambert proof its phase is
\(G=d_0\Im E(v_-)-\arg E''(v_-)/2\). Then \(d_0 y^3\to\infty\)
and \(G=(i-1/2)\pi+o(1)\). Indeed the count places the root in
its \(i\)-th phase cell, the phase near the fold is
\(O(1+d_0 y^3)\), and the cosine error there is
\(O((d_0y^3)^{-1/2})+o(1)\). The limiting identities
\(u=y\cot y,\ a e^u=y/\sin y\) give
\(-a\Im g(v_-)/y=1+o(1)\), also for \(y\to0\) by differentiated
convergence and conjugation.

Fix \(0<\epsilon<1/2\), take \(q=1\pm\epsilon\) and \(a_1=1/j\).
Evaluating row \(n+1\) at \(1-p_{n,i}e^{-qa_1/d_0}\) amounts to
inserting, up to a positive constant,
\[
 M_q(v)=\exp\{-a_1 v+d_0 a(1-e^{-qa_1/d_0})g(v)\}
\]
in the old integral. In a displaced period the row factor also
carries the usual constant unit phase. Subtract \(\Re M_q(v_-)\)
times the old integral, which vanishes. On dividing the insertion
by \(a_1y\) its lower-saddle value becomes
\(\mathrm i(1-q+o(1))\). Its variation near that saddle is
\(O(|v-v_-|/y)\), since \(M_q'=O(a_1)\) on fixed disks.
The conjugate saddle has the conjugate value. The centered sine
test of the Lambert proof now gives the sign of
\(-(1-q)\sin G+o(1)\). In detail, the Gaussian width
\(O((d_0 y)^{-1/2})\) near the fold gives error
\(O((d_0 y^3)^{-1/2})\), and the centered multiplier on the
remote arcs is \(O(j/y)\), absorbed by the height gap. The new
test radii belong to the same indexed phase cell of row \(n+1\).
Indeed its phase at the old amplitude is \(G+a_1 y\), and changing
\(\log a\) by \(O(a_1/d_0)\) costs \(o(1)\) in phase. The derivative
is \(O(d_0+y^{-2})\) by stationarity and \(da/dy\asymp y\)
near zero, and bounded by \(O(d_0)\) on compact intervals away
from zero. The amplitude change is \(o(y^2)\), so these bounds
hold throughout the change. Opposite test signs show
\[
                  \log(p_{n,i}/p_{n+1,i})\sim 1/(jd_0).           \tag{5}
\]

## Coefficient radii and the end of the row

With \(\mathcal D=z\,d/dz\), use
\[
\begin{gathered}
 H_j(z)=\sum_{h\ge0}\frac{j!z^h}{(j+h)!},\qquad
 C(M,k)=[z^M]\exp(e^z-1)H_j(z)^k,\qquad
 a_{n,k}=\frac{C(n-jk,k)}{k!(j!)^k},\\
 \nu=\mathcal D\log H_j,\quad V=\mathcal D\nu,\quad
 k=i-1,\quad m=n-jk,\quad M=m-j,\\
 se^s+k\nu(s)=m,\qquad \sigma^2=s(1+s)e^s+kV(s),\qquad
 d=\frac{(j+\nu(s))^2}{\sigma^2},\\
 \lambda=\frac{d}{j+\nu(s)},\qquad
 \tau=\lambda\nu(s)+\frac1{k+1}.
\end{gathered}                                                   \tag{6}
\]
For \(s\le r\), \(\nu(s),V(s)\sim s/(j+1)\) uniformly by the
defining series. Thus \(m\ll\sigma^2\ll(1+s)m\). The sequences
\(C(\cdot,k)\) and \(a_{n,\cdot}\) are log-concave, as in the
[coefficient inequalities](../../../priority-frontier/partitions/growing_threshold.md).
At any real saddle of residual \(j/3\le M'\le n\) and \(K\) factors,
write \(S,\sigma_{M',K}^2\) for its radius and variance. The ratio
\[
 J(M',K)=C(M'+1,K)/C(M',K)
       =S^{-1}\left(1+O((1+S)/\sigma_{M',K}^2)\right)             \tag{7}
\]
follows by the Gaussian insertion \(e^{-\mathrm i\theta}\).
The odd linear term integrates to zero against the centered Gaussian.
The error from multiplying that term by the cubic exponent remainder
is \(O((1+S)\sigma_{M',K}^2)\) times the fourth Gaussian moment.
Outside \(|\theta|\le c_0/(1+S)\) the Bell radial loss together with
the zero and one masses of the \(H_j\)-tilt gives
\(\gg M'/(1+S)^2\), which absorbs all powers of \(M'\) since
\(S\le W(M')\). This proves (7), also for \(S\to0\).

Let \(m_a=j^2/(C_0L(1+\log j))\) for a sufficiently large absolute
\(C_0\). Then \(m_a/j\to\infty\). When \(M\ge2m_a\), along the step
\((m-jt,k+t),\ 0\le t\le1\), the log radius has derivative
\(-(j+\nu)/\sigma^2\) at the moving saddle, with relative variation
\(o(1)\) because \((1+\log(2+m))j/m=o(1)\). For the variance use
the third cumulant \(O((1+s)\sigma^2)\). Equation (7) gives
\[
 \log(R_{n,i}/R_{n+1,i})
      =\log\{J(M,i)/J(m,k)\}\sim\lambda.                          \tag{8}
\]
Its errors divided by \(\lambda\) are \(O((1+s)/j)=o(1)\).
At \(i=O(d_0)\), \(m\sim n,\ s\sim r,\ \sigma^2\sim n(1+r)\),
so (8) and (5) give the first equivalence of (3).

If \(M\le2m_a\), use the end brackets in the
[logarithmic-window proof](../../../priority-frontier/partitions/logarithmic_window_interlacing.md).
The required estimates there still hold at \(j\asymp L^{3/2}\).
In each of the three rows, the adjacent coefficient-ratio gaps at
the ranks in (3)–(4) are at least \(n^{30}\), wherever present.
Indeed the integral of \((j+\nu)^2/\sigma^2\) against the triangular
kernel of one step is \(\gg j^2/((M+4j)(1+\log j))\), exceeding
\(40L\) for large enough \(C_0\). The
[entropy estimate](../../../priority-frontier/partitions/uniform_outer_curvature.md)
costs at most \(4L\), including at residual zero. Domination by
the two neighboring terms and geometric tails therefore isolates
these roots with relative error \(O(n^{-30})\) from their respective
\(R\)'s. The ratio \(J\) decreases in its first argument and increases
in the second by log-concavity and convolution with \(H_j\). Compare
\(J(m,k)\) to \(J(M+\lfloor j/2\rfloor,k)\) using (7). Integration
of \(\partial_{M'}\log S=1/\sigma_{M',k}^2\) gives
\(\log(R_{n,i}/R_{n+1,i})\gg j/((M+j)(1+\log j))\), since
\((1+\log j)^2/j=o(1)\). The other ratio
\(R_{n+j,i+1}/R_{n,i}\ge1+1/i\) follows from the monotonicity
of \(C(M',K+1)/C(M',K)\) in the two arguments as in the
two-insertion proof. Both gaps dominate the bracket errors. This
proves (3)–(4) also at the last rank.

## The outer interpolation with two row multipliers

Take \(i/d_0\to\infty,\ M\ge2m_a\). Then \(kd\to\infty\) by
\(\sigma^2\ll nL\), and \(d(\lfloor n/j\rfloor-k)\gg j/(1+s)\).
Use a half-integer
\[
 T=30/d+C_1\sqrt{L/d}+3+O(1)
\]
rounded upward, with \(C_1\) large. Write \(w=1+\log(2+m)\).
The disk for the complex coefficient displacement \(h\) can have
radius any fixed multiple of \(T+2\pi/d\). Indeed
\[
 T=o(k),\qquad jT/m=o(1),\qquad wjT/\sigma^2=o(1).
                                                                    \tag{9}
\]
The last two left sides are
\(O(w/j+j/m+\sqrt{wL/m})\) and
\(O(w/j+wj/m+w\sqrt{L/m})\), respectively. At \(m=m_a\)
the terms \(wj/m\) and \(w\sqrt{L/m}\) are
\(O(L(1+\log j)^2/j)\), which tends to zero already at the
critical scale. If \(m\ge n/2\) then \(\sigma^2\asymp nL\),
so \(dL=o(1)\) and \(T=O(1/d)=o(k)\). Otherwise \(k\asymp n/j\)
and \(\sqrt{L/d}/k\ll L/\sqrt n\), proving (9).

Let \(S(h)\) be the continuation of the positive saddle in (6)
with \((m,k)\) replaced by \((m-jh,k+h)\). On
\(|\theta|\le c_0/(1+s)\), use the coefficient integrand
\[
 \frac{\exp(e^z-1)H_j(z)^{k+h} z^{-m+jh}}
      {2\pi\Gamma(k+h+1)(j!)^{k+h}},\qquad z=S(h)e^{\mathrm i\theta}.
\]
Take the logarithms continued from the center and integrate in
\(\theta\). Write \(A_0(h)=e^{f_0(h)}\) for this central piece,
positive on the real interval for large \(n\). By the
[local interpolation](../../../priority-frontier/partitions/logarithmic_outer_circles.md)
and (9), \(\log(S(h)/s)=O(jT/\sigma^2)=o(1/w)\) and the
variance has relative variation \(o(1)\) on the disk. The third
angular derivative bound \(O((1+s)\sigma^2)\) permits the stated
arc width for sufficiently small fixed \(c_0\). The logarithm
of the angular Gaussian factor after subtraction of its constant
main term is \(o(1)\) uniformly. Cauchy's estimate on a smaller
disk gives second derivative \(o(T^{-2})=o(d)\). The factorial
costs \(O(1/k)=o(d)\). Consequently
\[
 F(h)=f_0(h)-f_0(0)-f_0'(0)h,\qquad F''(h)=-d(1+o(1)).          \tag{10}
\]

The exact multipliers inside the integrand for row \(n+1\) at
index \(k+h\) and row \(n+j\) at index \(k+1+h\) are, after
positive normalizations,
\[
 U_A(z,h)=s/z,\qquad
 U_B(z,h)=\frac{k+1}{k+1+h}\frac{H_j(z)}{H_j(s)}.                 \tag{11}
\]
The normalizations are \(s\) and \((k+1)j!/H_j(s)\), respectively.
Divide each central integral by \(A_0(h)\), obtaining \(W_A,W_B\).
For either multiplier, with \(\omega_A=\lambda,\ \omega_B=-\tau\),
\[
 W(h)=1+\omega h+o(|\omega|(1+|h|)),\qquad
 |\omega|T=o(1),\qquad |\omega|\gg n^{-2}.                        \tag{12}
\]
In fact \(S'(h)/S(h)=-\lambda(1+o(1))\) and
\(\nu(S(h))=\nu(s)(1+o(1))\), by (9) and the leading term of
the series. The angular integration changes the center values
of (11) by \(O((1+s)/\sigma^2)\) and
\(O(\nu(s)(1+s)/\sigma^2)\), respectively. The odd linear term
cancels even for the complex Gaussian, exactly as in (7).
Dividing by the corresponding slope costs \(O((1+s)/j)\).
These estimates prove (12) by integration in \(h\). They also
show for any fixed real \(q\) that
\[
 W(h)e^{-q\omega h}=1+(1-q)\omega h+o(|\omega|(1+|h|)).           \tag{13}
\]
The factor on the left tests a new radius equal to the old one
times \(e^{-q\omega}\), after removing the appropriate center power.

## Which angular remainders can be discarded absolutely

For supported integer \(|h|\le T+2\) use the real circle of
radius \(S(h)\). Both multipliers in (11) are bounded on the
whole circle, and (13) introduces only a bounded factor. Outside
the central arc the unmarked loss \(\mathcal L\) in log modulus,
uniformly over these offsets, satisfies
\[
 \mathcal L\gg \frac{m}{(1+s)^2},\qquad
 \mathcal L\gg\frac{\sigma^2}{(1+s)^3}.                           \tag{14}
\]
The first estimate follows from the radial Bell loss and the first
two \(H_j\) probabilities as in (7), and the second follows from
the first. In particular \(\mathcal L/L\to\infty\), since
\(m/(w^2 L)\gg j^2/(L^2(1+\log j)^3)\to\infty\).
If \(j/r^{3/2}\to\infty\) or \(s/r\to0\), then
\(d\mathcal L\to\infty\) as well. This handles all regimes of
finite positive or infinite limiting \(d\), since a positive lower
bound on \(s/r\) with bounded \(j/r^{3/2}\) would make \(d\)
exponentially small.

Suppose now \(j\asymp r^{3/2},\ s\ge c_2 r\) with \(c_2>0\)
fixed, and \(r-s\ge(9/4)\log r\). Then \(k\sim n/j\),
\(kV(s)\asymp n/r^2\), \(\sigma^2=O(n/r^{5/4})\).
The \(H_j\) factors alone give \(\mathcal L\gg kV(s)/s^2\)
by their first two probabilities. Thus \(d\mathcal L\gg r^{1/4}\).
In every case just treated the omitted arcs cost
\(o(n^{-C}e^{-B/d})\) relative to the central coefficient for all
fixed \(B,C>0\), including the normalizing Gaussian factor. This is
the absolute error estimate used in the logarithmic-window proof.

## Retaining the frequencies on the strict real side

We are left with
\[
 j/r^{3/2}\to b\in(0,\infty),\qquad 0\le r-s\le(9/4)\log r .
                                                                    \tag{15}
\]
Here \(d\) is exponentially small in \(r\), \(T=(30+o(1))/d\),
\(\sigma^2\sim s^2e^s,\ de^s/s\to b^2,\ k/\sigma^2=O(r^{-1/4})\).
Take any tilt \(\gamma=o(1)\) at radius \(e^{-f_0'(0)+\gamma}\)
and \(0\le\theta\le\pi\). The central primary contribution is of
size \(d^{-1/2}\exp(\Re E_\theta)\), with
\[
 E_\theta=F(z_\theta)+(\gamma+\mathrm i\theta)z_\theta,\quad
 F'(z_\theta)+\gamma+\mathrm i\theta=0,\quad
 d\Re E_\theta=(\gamma^2-\theta^2)/2+o(1).
\]
All sums here omit the center power and the common constant
\(A_0(0)\). We compare errors to this single contribution even
where two central terms cancel.

Use the arcs of the
[strict real-region proof](../../../phase-eleven/row-cones-and-runner-thresholds/threshold/strict-real-region.md)
at \(\theta_\ell=2\pi\ell/s,\ |\ell|\le L_0\), of half-width
\(c_0/(1+s)\), with \(L_0\) large and fixed. The complement costs
\(\exp(-90/d)\) relative to the central coefficient at the required
integers. Indeed the radial Bell loss outside the last periods can
be made that large, and between the finitely many arcs the Bell
loss is \(\gg e^s\). Write \(A_\ell^U(h)\) for an arc integral
with multiplier \(1,U_A,U_B\) or a bounded linear combination,
also allowing the factor \(e^{-q\omega h}\) on either insertion.
For \(|h|\le100/d,\ \ell\ne0\), one has the holomorphic bound
\[
 \left|\frac{A_\ell^U(h)e^{-\mathrm i j\theta_\ell h}}{A_0(h)}\right|
 \le\exp(-L_\ell+o(1/d)),\qquad
 dL_\ell\ge2\pi^2\ell^2 b^2+o(1).                                \tag{16}
\]
Here \(L_\ell\) is the unweighted real loss at \(\theta_\ell\)
when \(h=0\). To verify the transfer, all factors in (11) are
holomorphic and bounded on the complex arcs since
\(S(h)/s=1+O(1/j),\ |h|/k=o(1)\) and
\(H_j(z)=1+O(s/j)\) on \(|z|\le2s\). After the indicated frequency
is removed, changing the log integrand difference from \(h=0\)
costs \(O_\ell(e^s/j+k/j^2+|h|/j)\). This uses the
\(O_\ell(e^s)\) derivative in \(\log z\) of the difference of
the two Bell terms, and \(O_\ell(1/j)\) for the difference of
the \(H_j\) logarithms and its derivative. Completing the angular
square around \(\theta_\ell\) costs
\(O_\ell((e^s+k/j)^2/\sigma^2)\). Both bounds are \(o(1/d)\)
by (15), as in (5)–(6) of the strict real-region proof. They are
absolute bounds on the integrand after factoring out the unweighted
action, so they also prove (16) for every multiplier listed above.

Restoring the angular factor of (16) gives the frequency
\(\theta+j\theta_\ell\) modulo \(2\pi\) at integer \(h\). Choose its representative
\(\xi\in[0,2\pi]\). Apply the residue kernel
\((e^{2\pi\mathrm i h}-1)^{-1}\) to the product of the holomorphic
ratio in (16) and \(\exp(F(h)+(\gamma+\mathrm i\xi)h)\).
The vertical sides at \(\pm T\) have a fixed large scaled loss.
At horizontal heights \(\xi/d+1,(\xi-2\pi)/d-1\), (10) and the
extra \(e^{2\pi\Im h}\) from the lower kernel bound the log
modulus of the sum above by
\[
 -L_\ell+
 \frac{\gamma^2-\operatorname{dist}(\theta+j\theta_\ell,
                         2\pi\mathbb Z)^2+o(1)}{2d}.              \tag{17}
\]
The lengths have logarithms \(O(r)\). Since
\(j/s-j/r=O(\log r/\sqrt r)\), the maximum advantage in squared
frequency over the central term is at most
\(4\pi^2\beta_\ell(1-\beta_\ell)+o(1)\). Under the strict local
hypothesis the gap from (16) is at least a fixed positive constant
in scaled units by the phase inequality. Thus all secondary sums
are \(o(n^{-C}e^{\Re E_\theta})\) for every fixed \(C\), including
after subtraction of a bounded real multiple of the old row. In
particular the loss from dividing by a row slope in (12) is harmless.

## The shrinking margin at the upper envelope

For the prefix bound the remaining subsequences have
\(b=1/2,\ j\ge J_H(r)\) and satisfy (15). Put
\[
 t=r-s,\quad c'=t-\tfrac12\log r,\quad
 H_n=(j-\tfrac12r^{3/2}+\tfrac38\sqrt r\log r)/\sqrt r,\quad
 \rho=\psi'(k+1)/d,\quad K=d(1+\rho),
\]
where \(\psi'\) is the trigamma function. Here \(\rho=o(1)\).
Use only tilts \(\gamma=\gamma_0+O(K)\), where
\(\Im E_\pi(\gamma_0)=0\) as a real equality, as required for
the two endpoint circles below.

First suppose \(|c'|\to\infty\) or \(H_n\to+\infty\). For
\(G_*=4K\sigma^2/s^3-1\) we have
\[
 G_*\ge \rho+(1+\rho)
 \left(\frac{3c'+4H}{r}-O((\log r)^2/r^2)
                     +(4+o(1))\frac{H_n-H}{r}\right).
\]
This follows by using \(j+\nu(s)\ge j\), expanding the fixed lower
bound at \(H\) and then adding the increase in \(j^2\).
Also \(\rho\gg e^{-c'}/r\) by \(\sigma^2\ge s(1+s)e^s,\ k\le n/j\).
Hence \(G_*>0\) and \(r^{-1}+\rho^2=o(G_*)\), including when
\(c'\to-\infty\).

Use (1)–(5) of the
[critical endpoint proof](../../../priority-frontier/partitions/critical_endpoint_outer.md).
We give the error comparison to specify the extra precision for
the row differences. At real \(u=Kh,\ |u|\le40\), the log of the
omitted complementary integral divided in modulus by \(A_0(h)\),
multiplied by \(K\), is at most
\[
 -\tfrac{\pi^2}{2}(1+G_*)+O(r^{-1}+|u|/\sqrt r).
\]
This uses the refined loss \(2\pi^2(1-O(r^{-1}))\sigma_h^2/S(h)^3\)
and the variation \(O(|u|/\sqrt r)\) of its logarithm. The estimate
holds with (11), (13) and bounded linear combinations, since all are
bounded on the real circles and \(K\log n=o(r^{-1})\).
On fixed complex disks,
\[
 KF(u/K)=-u^2/2+c_3u^3+O((r^{-1}+\rho^2)|u|^2),\qquad
 c_3\in\mathbb R,\quad c_3=O(r^{-1/2}+\rho^2).
\]
Consequently \(\gamma_0=O(r^{-1/2}+\rho^2)\), and
\(K\Re E_\theta\ge-\pi^2/2-O(r^{-1}+\rho^2)\) for all the tilts
in use. The real cubic at the imaginary leading saddle has zero
real part. Summing absolute errors costs at most
\(O(r^{-1}+\rho^2)\) more in scaled logarithm by maximizing
\(-u^2/4+(|\gamma|+O(r^{-1/2}))|u|\) and allowing
\(O(K\log(1/K))\) for the number of terms. The resulting margin
\(\gg G_*/K\) in unscaled logarithm dominates every fixed multiple
of \(\log n\).

It remains to take bounded \(c',H_n\), with
\(\Delta=\{j/s\}-1/2\to0\), since phases away from \(1/2\) have
the fixed gap of (17). We use the two successive analytic saddles
of the
[upper-envelope calculation](../../../phase-eleven/row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md).
For clarity, the following details justify using its unweighted
action comparison for the row insertions at this precision.

For \(\ell=\pm1\), the exact angular saddle differs in \(\log z\)
from \(\log S(h)+\mathrm i\theta_\ell\) by
\(O((e^s+k/j)/\sigma^2)=O(r^{-2})\) on fixed scaled coefficient
disks. The first derivative at the latter point is \(O(e^s+k/j)\),
the second is \((1+o(1))\sigma^2\), and the third is \(O(r\sigma^2)\).
Moving the arc to this saddle leaves connectors with loss \(\gg e^s\).
The unweighted integral has a nonvanishing analytic Gaussian
approximation there with relative error \(o(1)\). The weighted
integral is bounded by a constant times the magnitude of that same
Gaussian term, since (11) and the factors in (13) remain bounded on
the moved arc and the absolute Gaussian width is \(O(1/\sigma)\).
Thus \(A_\ell^U/A_\ell^1\) is holomorphic and uniformly bounded
on smaller fixed scaled disks, including the disk needed for
the residue rectangle. No division by a possibly vanishing
weighted integral is needed.

After removing the frequency \(j\theta_\ell\), the unweighted
scaled logarithm has second derivative \(-1+o(1)\) in \(u=dh\)
by the angular saddle calculation. Apply the
[two-frequency rectangle](../../../priority-frontier/partitions/discrete_saddle_circles.md)
with heights \(\pm2\pi/d\) at the principal frequency, using
conjugation for a negative frequency. The horizontal integral
with that frequency can be moved through its unweighted stationary
point. The real quadratic loss there bounds the weighted integral
by a constant times the unweighted saddle modulus including its
Gaussian width. The same bound holds for the neighboring frequency.
Near \(\theta=\pi\) the first secondary frequencies
\(\theta-\pi\pm2\pi\Delta\) are near zero and their neighbors
have a fixed scaled loss. Vertical edges and kernel errors also
have fixed losses, as in the two-frequency rectangle. Outside
that neighborhood (17) already gives a fixed gap, as it does for
all higher periods.

Write \(S_0,S_\ell\) for the corresponding stationary actions
multiplied by \(d\). At \(\theta=\pi\) the upper-envelope
calculation, equation (7), gives
\[
 \frac{r}{2\pi^2}\Re(S_0-S_\ell)
 =H_n+\frac34c'+\frac12e^{-c'}
   +(\sqrt r\Delta-\sqrt r B_r)^2-\frac12-\frac{\pi^2}{6}+o(1),
 \qquad B_r=\frac{d e^s}{j+\nu(s)}.                               \tag{18}
\]
Its tilt condition holds for \(\gamma_0\), and changing the tilt
by \(O(K)\) changes scaled actions by \(O(K)=o(1/r)\) by stationarity
and boundedness of the scaled saddles. The derivative of
\(\Re(S_\ell-S_0)\) in \(\theta\) is \(\pi+o(1)\) near the endpoint.
This follows by subtracting the two leading frequency derivatives,
with the differentiated errors of the same analytic calculation.
The right side of (18) is at least \(H-H_*+o(1)\), by minimizing
\(3c'/4+e^{-c'}/2\) at \(c'=\log(2/3)\). The unscaled loss is
therefore \(\gg 1/(rd)\), again dominating \(\log n\). This proves
the required weighted error estimate also at the prefix bound.

The same proof yields a local refinement. If \(H_n\to H'\) and
\(\sqrt r(\{j/r\}-1/2)+\tfrac14\log r\to\tau'\in\mathbb R\), the
local theorem holds whenever
\[
 H'>\frac12+\frac{\pi^2}{6}-
 \min_{u\in\mathbb R}\left\{\frac34u+\frac12e^{-u}
                  +(\tau'+u/2-1/2)^2\right\}.                   \tag{19}
\]
Indeed \(\sqrt r\Delta=\tau'+c'/2+o(1)\) for bounded \(c'\),
\(\sqrt r B_r\to1/2\), and the comparisons outside bounded \(c'\)
only need a fixed lower bound on \(H_n\).
The local result also holds for \(H_n\) bounded and
\(|\sqrt r(\{j/r\}-1/2)+\tfrac14\log r|\to\infty\).
For bounded \(c'\) either (17) separates the frequencies by a
fixed margin or \(\Delta\to0\), in which case the square in
(18) diverges. Indeed bounded \(\sqrt r\Delta\) would force
the same bounded phase parameter by the expansion just used.

## Locating the two new roots

At real offsets \(0,1\), the omitted arcs relative to the central
piece are smaller than any fixed negative power of \(n\) by (14).
Thus (12) gives
\[
 \log(R_{n+j,i+1}/R_{n,i})=\log(W_B(0)/W_B(1))+o(\tau)
                         \sim\tau,                               \tag{20}
\]
and the corresponding formula for \(A\) is (8). We verify the
displacements using (13) with \(q=1\pm\epsilon\) and fixed
\(0<\epsilon<1/2\). At a tilt \(\gamma\) in radius about
\(e^{-f_0'(0)}\), the base summands after removal of the center
power and normalization are
\(\exp(F(h)+(\gamma+\mathrm i\theta)h)\) on the central arc.
The test rows have center powers \(k\) and \(k+1\), respectively.

For \(d\to0\), choose \(\gamma_0,\gamma_1=o(1)\) with
\(\Im E_\pi(\gamma_0)=0,\ \Im E_\pi(\gamma_1)=\pi\).
By (10), \(z_\theta=(\gamma+\mathrm i\theta+o(1))/d\) and
\(\partial_\gamma\Im E_\pi=\Im z_\pi=(\pi+o(1))/d\), so
\(\gamma_1-\gamma_0\sim d\). The central two-frequency integral
has the two leading terms
\[
 \sqrt{2\pi/d}\left[e^{E_\theta}(1+o(1))
                   +e^{E_{\theta-2\pi}}(1+o(1))\right],
\]
with errors negligible relative to the first modulus. At either
endpoint tilt the second exponential is aligned with the first
at \(\pi\), their phase difference modulo \(2\pi\) is \(o(1)\)
for \(\pi-\theta=O(d)\), and their modulus ratio tends to zero for
\((\pi-\theta)/d\to\infty\). Hence the usual right-half-plane
comparison gives counts \(k,k+1\) for the base polynomial.
By (12), \(W_A,W_B\) are \(1+o(1)\) on the same contours at
the original endpoint radii. The angular remainder bounds give
the same counts for \(A\), and \(k+1,k+2\) for \(B\).
The one root in each annulus is simple and real by conjugation
and is negative by positivity. At the old root the tilt
\(\gamma_*\) has \(\Im E_\pi(\gamma_*)=\pi/2+o(1)\), so the
test radii \(p_{n,i}e^{-q\omega}\) lie inside the same annulus
because \(|\omega|/d=o(1)\).

At \(\gamma_*\) subtract the real part of
\(W(z_\pi)e^{-q\omega z_\pi}\) times the old sum, which vanishes.
By (13) the centered multiplier at the upper Fourier saddle is
\[
              \mathrm i\pi(1-q)\omega/d+o(|\omega|/d).
\]
Its normalized Gaussian integral has the same value to that
precision. Cauchy's bound on a disk of radius a fixed multiple
of \(1/d\) gives derivative \(O(|\omega|)\), and the integration
width is \(O(1/\sqrt d)\). The lower frequency is conjugate.
As \(\sin(\Im E_\pi(\gamma_*))\to1\), the sign of the new
centered sum at the test radius is
\(-\operatorname{sgn}((1-q)\omega)\).

For the error at this smaller scale, the centered multiplier is
\(O(|\omega|(1/d+|h|))\) on the residue rectangle by (13).
The horizontal kernel errors and the part of the shifted integrals
outside the saddle neighborhoods acquire at most polynomial
factors in \(1/d\) after removing \(|\omega|/d\), by the real
Gaussian bound from (10). Their fixed exponential losses persist.
The vertical sides and genuine coefficient tails in all three rows
cost \(O(e^{-100/d}n^{-10})\) in the common normalization for
sufficiently large \(C_1\). At the cutoffs the real weight loss is
\((1+o(1))d T^2/2-O(T)\), and the next outward ratios are at most
\(e^{-20}\) by (10). The true ratios have the same bound with
slack by (12) and (14), and log-concavity bounds the remaining
tails, including the extra left term for row \(B\). The vertical
edges satisfy the same estimate using \(|\Im h|\le2\pi/d\).
In (15) the secondary errors were bounded relative to a single
primary modulus by \(o(n^{-C})\) for every fixed \(C\). Elsewhere
the absolute estimate following (14) suffices after summing positive
weights, bounded by \(O((1+1/d)\exp((\gamma_*^2/2+o(1))/d))\)
by (10). Thus (12) permits division by the slope throughout.

For \(d\to d_*\in(0,\infty)\), at tilts \(0,d_*\) the central
bilateral limit is
\[
     \sum_{h\in\mathbb Z}e^{-d_*h^2/2+(\gamma+\mathrm i\theta)h}.
\]
It is positive at tilt zero by Poisson summation and a positive
constant times \(e^{\mathrm i\theta}\) times that function at tilt
\(d_*\). At \(\theta=\pi\) the unique zero between the tilts
is simple at \(d_*/2\) with negative derivative by the Jacobi
triple product, as in the two-insertion proof. This gives the same
endpoint counts and locates the old tilt at \(d_*/2+o(1)\).
At the old zero subtract 1 from (13) and divide by
\((1-q)\omega\). The resulting sum tends to this negative
derivative by Gaussian domination, since the divided multiplier is
\(O_\epsilon(1+|h|)\) up to \(T\) and the true tails are
\(O(n^{-10})\) before division.

For \(d\to\infty\), the terms \(h=0,1\) have equal magnitude at
radius \(R_{n,i}\). At \(0.9 R_{n,i},1.1 R_{n,i}\) they give the
same endpoint counts by monomial dominance. The neighbors cost
\(O(e^{-c_3'd})\) with \(c_3'>0\), by (10), and (12) preserves
the comparison. Hence \(p_{n,i}/R_{n,i}\to1\). At the old zero
subtract the value at 0 of (13) and divide by \((1-q)\omega\).
The \(h=1\) multiplier tends to 1 and its alternating term
tends to \(-1\) in units of the \(h=0\) base term. The other
nonzero offsets through \(T\) are bounded in those units by
\(O_\epsilon(1+|h|)\exp(-c_4'd|h|\,|h-1|)\) for some \(c_4'>0\)
by (10). In these last two regimes the tails are \(O(n^{-10})\)
before division by the choice of \(T\) and log-concavity, and
the angular errors are negligible by (14).

In every case the two test signs are opposite. Their radii
bracket the unique new root in the indexed annulus. Letting
\(\epsilon\) decrease to zero proves
\[
 \log(p_{n,i}/p_{n+1,i})\sim\lambda,\qquad
 \log(p_{n+j,i+1}/p_{n,i})\sim\tau
\]
in the outer range \(M\ge2m_a\). Equations (8) and (20) finish
(3)–(4). This argument uses the sign of a centered insertion at
the old zero, so a relative estimate on a sum of two possibly
canceling saddle contributions is never required.

## Exhaustion and passage to prefixes

Every sequence of ranks has a subsequence with \(i=O(d_0)\)
or \(i/d_0\to\infty\). In both cases the old rank is counted
among all shifted roots with multiplicity. Thus eventually every
rank is simple and negative. In the original variable every real
zero is strictly negative by positivity for \(t\ge0\).
The Airy estimate for the first rank gives
\(p_{n,1}\sim d_0/(eB(r))\to\infty\). Thus replacing \(\log p\)
by \(\log x\) in a displacement changes it by a factor
\(1+o(1)\), by the mean value theorem.

All local hypotheses persist on changing the base row by \(O(j)\).
Indeed \(W(n+O(j))-r=O(j/n)\), and the strict gaps persist,
using a slightly smaller fixed \(H>H_*\) if necessary for a
threshold at the prefix bound. This also preserves the finite
limits in (19), and also the alternative of an escaping phase
by applying the same observation in reverse to any bounded
subsequence of the new phase parameter. Apply (3) at the same rank for consecutive rows
from \(v\) to \(w\), then at rank \(i+1\) from \(w\) to \(v+j\)
whenever that rank exists at \(w\). The distance-\(j\) comparison
in (3) gives (1). Summing the positive adjacent displacements
gives (2) with uniform relative error. This proves the local theorem.

For the prefix theorem \(J_H(r)\) is eventually increasing.
An offending adjacent pair at \(c=1\) with lower row \(n\ge j\)
would have \(n\to\infty,\ j\ge J_H(W(n))\). Pass to a subsequence
where \(j=o(\sqrt n)\) or \(j\ge a\sqrt n\) for some fixed \(a>0\).
The first case has just been proved. The second is the
[square-root transition theorem](ordinary-transition-outer.md)
with upper endpoint \(n+1\) and constant \(a/\sqrt2\).
In that case its (4)–(5) also imply, for \(M=n-ij\),
\[
 \log(R_{n,i}/R_{n+1,i})
 =\log\frac{W(M+1+j)}{W(M+1)}+O_a(1/(M+1)).
\]
The displayed main term dominates the error uniformly. For
\(M+1<L^2\) it tends to infinity, and otherwise the relative
error is \(O_a(L/j+L/(M+1))\) by integrating \((\log W)'\).
The displacement theorem there thus gives (2) on adjacent pairs
in this range as well. All rows below \(j\) are constant and
row \(j\) is linear. The
[prefix and singleton theorem](ordinary-new.md)
now extends adjacency at \(c=1\) to every distance through \(j\)
and every \(c\ge1\). At \(c=1\) summation of the positive adjacent
log differences gives (2) on the entire prefix. The asymptotic
displacement assertions here do not involve changes of \(c\).
