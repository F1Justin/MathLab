# Positive-proportion cardinality ceilings at the original discrete deficit

**Joint theorem.** There is \(K_0\) such that for **every** pair of integers \(k\ge K_0,\ d>k\) the limiting four actual-node tests for the terminal rule \(|D|\le k\) are strictly positive throughout the angular and positive-density domains. At each fixed such \(d\), all sufficiently large actual ranks satisfy the four strict signs for every such \(k\) and every selection density. The proof includes \(k/(d-1)\to0\) below. In particular the required deficit can be arbitrarily close to the selected ceiling. An unknown finite set of small ceilings remains when applying this test to arbitrary physical selections.

For every \(\delta>0\) there is \(d_\delta\) such that for every fixed \(d\ge d_\delta\) all selected terminal rules \(|D|\le k\) with \(\delta(d-1)\le k\le d-1\) have the four strict actual-node signs for all sufficiently large ranks, at every selection density. The rank floor for each \(d\) is uniform in these \(k\). This gives a joint large-\(d,k\) regime, including \(k/(d-1)\to1\).

Write \(N=d-1,\ p=k/N,\ a=r+iu=e^{i\theta}\), and \(p_\ell=a^\ell A_\ell(r)\). In the two-coordinate convention \(I=\Im W_{d,k}/(ru)\), the following discrete asymptotics imply the theorem. Along \(p\to p_0\in(0,1]\),
\[
\begin{aligned}
 W_{d,k}&\longrightarrow
 \frac{1+2ir/u}{1+p_0(1+2ir/u)}
 &&\text{on }u\ge u_0>0\text{ in both coordinates},\\
 \Re W_{d,k}&=\frac d{k+1}+O(u)+o(1),\\
 I&=\frac{d(d+1)}{(k+1)(k+2)}
 \left(1-\frac{u}{4r}\Im\sum_{\ell=0}^d p_\ell\right)+o(1)
 &&\text{if }u\to0 .
\end{aligned}                                                        \tag{1}
\]
In the first line convergence means uniform difference from the function on the right evaluated at the varying angle. At the small-angle end the error in the third line is uniform even for \(du\to0\).

## The exact binomial transform

Let \(P(z)=\sum_{\ell\ge0}p_\ell z^\ell\) and write \(W_{\lambda,d}\) for the sum through degree \(d\) of the series
\[
      Q_\lambda(z)=\frac{P(z)-1}{1+\lambda(P(z)-1)} .
\]
The [single-ceiling identity](terminal-cardinality-transfer.md) implies the exact polynomial identity in \(t\)
\[
     \sum_{k=0}^{N}\binom Nk W_{d,k}t^k
       =(1+t)^N W_{\lambda_t,d},\qquad \lambda_t=\frac t{1+t}.
 \tag{2}
\]
Indeed the binomial probability average of \(\binom{k}{m}/\binom{N}{m}\) is \(\lambda^m\); the finite coefficient sum of the geometric convolution resolvent gives \(W_{\lambda,d}\).

There is a global bound for extracting (2) on \(|t|=t_0=k/(N-k)\). Let \(L\) be multiplication by \(a(r+iuV)\) in centered semicircle \(L^2\), and \(P_0\) the orthogonal projection onto the constant vector \(\mathbf1\). Then \(L\) is a contraction and \(p_\ell=\langle L^\ell\mathbf1,\mathbf1\rangle\) with inner product linear in its first argument. Applying \((1+t)I-tP_0\) between successive \(L\)'s in an excursion and multiplying by the remaining \((1+t)^{d-\ell}\) realizes exactly the right side of (2), by expanding the projection and splitting the moments at chosen cuts. This intermediate operator has norm \(\max(1,|1+t|)\). Hence the right side has modulus at most \(d\max(1,|1+t|)^N\). A first angular derivative or difference from the value at \(\theta=0\) costs respectively \(O(d^2)\) or \(O(d^2u)\) in place of \(d\), the latter near zero, by telescoping the \(L\) factors.

The absolute Cauchy weight \(|1+t_0e^{iv}|^N/(\binom Nk t_0^k)\) has uniformly bounded integral. In fact the binomial mass at its mean is \(\gg(1+Np(1-p))^{-1/2}\) by Stirling, while the modulus of the normalized characteristic function is \((1-4p(1-p)\sin^2(v/2))^{N/2}\). For \(p\) in a compact subinterval of \((0,1)\), arcs outside any fixed neighborhood of zero have exponentially small contribution even with the preceding \(O(d^2)\) bound, and the Cauchy weight concentrates at zero. The arcs where \(|1+t|<1\) use the same statement with \(1^N\) in the numerator and \((1+t_0)^N\) dominating it. If \(p\to1\) and \(k<N\), then \(\lambda_t=1+o(1)\) uniformly on the entire circle, and the bounded absolute integral suffices. At \(k=N\) one simply uses \(W_{1,d}\).

## Fixed angular strips

On \(u\ge u_0\), \(W_{\lambda,d}\) and its angular derivative converge to \(Q_\lambda(1)\) and its derivative, uniformly for real \(\lambda\) on any compact subinterval of \([0,1]\) and in a sufficiently small complex neighborhood thereof. For detail, the algebraic semicircle series is
\[
       P(z)=\frac{2}{1-ra z+\sqrt{(1-z)(1-a^2z)}}.
\]
The two possible singularities on the unit circle, \(1,a^{-2}\), are separated by at least \(2u_0\); the formula at each has nonzero denominator. The moment representation gives \(\Re P(z)\ge1/2\) on the closed disk, by continuity from the open disk. Hence \(1+\lambda(P-1)\) is uniformly separated from zero there for the stated parameters. The same statements hold on a slightly larger angular interval around the center \(\theta=\pi/2\).

Here is a boundary-coefficient argument for derivative uniformity. At each branch point subtract from \(Q_\lambda(z)\) its two half-integral terms of powers \(1/2,3/2\), expressed as constants times \((1-z/z_*)^{1/2},(1-z/z_*)^{3/2}\). The amplitudes and their parameter derivatives are bounded by local analytic expansions with a common radius. The remainder has an integrable third angular derivative on the unit circle, as its first remaining nonintegral power is \(5/2\). Differentiating in the external angle \(\theta\) leaves a remainder with two integrable circle derivatives even at the moving branch point. Integration by parts thus gives remainder coefficients \(O(\ell^{-3})\) and external derivatives \(O(\ell^{-2})\). The only nonsummable absolute contribution to the differentiated series is proportional to \(\ell(-1)^\ell\binom{1/2}\ell a^{2\ell}\). The real scalar amplitude is eventually of one sign, decreases to zero in absolute value, and is \(O(\ell^{-1/2})\) by its consecutive ratio or Stirling. Its tails are \(O_{u_0}(d^{-1/2})\) by the geometric partial-sum bound. The \(3/2\) contribution and the fixed branch cause no such term. This proves the asserted two uniform convergences.

At \(z=1\), \(P(1)-1=1+2ir/u\). Extracting (2) on the central arc as above now yields the first line of (1), uniformly also in its ordinary angular derivative. To get the normalized imaginary coordinate near \(r=0\), note that both the true polynomial and the proposed limit are real at \(\theta=\pi/2\). Integration of the derivative difference gives an \(o(r)\) imaginary difference. Away from that point direct absolute convergence suffices.

## The small-angle Schur complement

Write \(g=ra,\ b=a^2u^2/4,\ w=1-\lambda\). The semicircle recurrence is \(P^{-1}=1-gz+b z^2P\). Thus, with \(D=gz-bz^2P\),
\[
                    Q_\lambda=D/(1-wD).
\]
On the central arc choose \(|w|\le q<1\), uniformly when \(p\to p_0>0\); when \(p\to1\) this bound holds on the whole circle. The [absolute Jacobi estimate](free-frequency-cutoff.md) gives \(\|P\|_{\ell^1}\le C/u\). Since \(D-gz=O_{\ell^1}(u)\) and \(\|(1-wgz)^{-1}\|_{\ell^1}\le1/(1-q)\), expansion in the algebra of absolutely summable coefficients gives
\[
 Q_\lambda=\frac{gz}{1-wgz}
      -\frac{bz^2P}{(1-wgz)^2}+O_{\ell^1,q}(u^2).
\]
Put \(D_d(g,w)=\sum_{\ell=1}^d g^\ell w^{\ell-1}\). Through degree \(d\) the second term differs from \(-b(1-wg)^{-2}\sum_{\ell=0}^d p_\ell\) by \(O_q(u^2)\). Indeed for each shift \(j\) one loses at most \(j\) terms of modulus at most one, and the coefficients of \(z^2/(1-wgz)^2\) have uniformly bounded absolute first moment. Expanding the prefactor, using \(g=1+iru-u^2,\ b=u^2(1+O(u))/4\), gives
\[
 W_{\lambda,d}=D_d(1,w)+\lambda^{-2}
       \left(iru-\tfrac14u^2\sum_{\ell=0}^d p_\ell\right)
       +O_q(u^2+u d q^{d-1}).
 \tag{3}
\]
For the first term the derivative of \(D_d\) at \(g=1\) differs from \(\lambda^{-2}\) by \(O_q(dq^{d-1})\), and its second derivative is uniformly bounded.

The coefficient extraction of \(D_d(1,1-\lambda_t)\) in (2) is exactly \(d/(k+1)\), since its numerator is \(((1+t)^d-1)/t\). The \(\lambda_t^{-2}\) factor similarly gives \(\binom{d+1}{k+2}/\binom{d-1}{k}\). For \(p\) bounded away from 1, on the complementary fixed arc subtract the exact \(\theta=0\) term before estimating, so the \(O(d^2u)\) bound in the binomial argument supplies an \(o(u)\) error even at arbitrarily small \(u\). There the restored Laurent factor \(\lambda_t^{-2}\) is bounded on the circle and its scalar coefficient has size \(O(u)\). For \(p\to1\) equation (3) holds on the whole circle. This proves (1), including the continuous endpoint interpretation.

## The four groups

For the strip limit the real coordinate is positive, and the scaled imaginary coordinate is
\[
  u^2I_\infty=\frac{2}{(1+p_0)^2+4p_0^2r^2/u^2}
                   \le\frac{2}{(1+\delta)^2}.
\]
Both coordinates have positive minima on a fixed strip for \(p_0\ge\delta\). At small angles (1) has positive bounded real coordinate and positive bounded \(I\), since the unrestricted [Fejér bound](growing-terminal-deficit.md) gives \(u\Im\sum p_\ell/r<3.54\). For any actual selection density the multiplier is \(1+\gamma W_{d,k}\) with \(0\le\gamma\le\tau\). In the strip the [group inequality](one-exceptional-full-height.md) leaves a lower limit at least \(1-(1+\delta)^{-2}>0\); at the small-angle end its possible negative cost is \(O(u^2)\). Hence a failing sequence with \(d\to\infty,\ k\ge\delta(d-1)\) is impossible. For each such fixed \(d\) the positive-density terminal transfer and the all-profile dilute theorem yield the common actual rank floor for the finite list of ceilings.

## Sparse ceilings and their critical angular scale

Take now \(k\to\infty,\ p=k/(d-1)\to0\). On \(u\ge u_0>0\), \(\lambda_t=o(1)\) on the **entire** coefficient circle. The uniform two-coordinate strip limit and the bounded absolute Cauchy weight give \(\Re W=1+o(1),\ u^2I=2+o(1)\). The group inequality gives
\[
       1+\gamma\Re W+\gamma(\Re T/J)I
             \ge 1-\frac{\gamma}{\tau}\frac{1-\tau}{2}+o(1)
             \ge \tfrac12+o(1).
\]
It remains to take \(u\to0\).

First suppose \(p/u\to0\). Uniformly on the whole coefficient circle \(|\lambda_t|=O(p)\). The resolvent series in \(P-1\) converges absolutely in the coefficient \(\ell^1\) algebra since \(\|\lambda_t(P-1)\|_{\ell^1}=O(p/u)\). Hence \(u(W_{\lambda_t,d}-\sum_{\ell=1}^d p_\ell)=O(p/u)=o(1)\). Here \(du\to\infty\) and so \(uW\to2i\) by the geometric beta remainder and extraction. For bounded \(\tau/u\) the group lower limit is at least \(1/2\). If \(\tau/u\to\infty\), then \(\tau/p\to\infty\). A binomial variable of parameters \(d,\tau\), conditioned to be at most \(k\), equals \(k\) with probability \(1-o(1)\), since the ratios of successive masses going down from \(k\) are \(O(p/\tau)\). Its pivot vacancy has probability \(1-k/d=1-o(1)\). Thus \(\gamma/\tau\to1\) and the [positive group ratio](one-exceptional-full-height.md) \(\Re T/J\ge c\tau\) makes the contribution of order \((\tau/u)^2\) dominate \(o(\tau/u)\).

Next suppose \(p/u\to b\in(0,\infty)\), so \(du\to\infty\). On the fixed central coefficient arc \(|\arg t|\le\theta_0\) for sufficiently small \(\theta_0\), the quantities \(\lambda_t/u\) range in a compact set with strictly positive real part. Uniformly on this arc,
\[
                u(W_{\lambda_t,d}-Q_{\lambda_t}(1))=o(1).              \tag{4}
\]
Here is a proof that permits coalescence of the two spectral branch points. Temporarily write \(\lambda=\lambda_t\), \(c=e^{-u}\). The left primitive corrected by a geometric ramp is generated by
\[
 F(z)=\frac{Q_\lambda(z)-Q_\lambda(1)(1-c)z/(1-cz)}{1-z}.
\]
Its \(d\)th coefficient is \(W_{\lambda,d}-Q_\lambda(1)(1-c^d)\). On each fixed \(|x|\le A\) consider \(z=e^{iux}\). From the square-root expression let
\[
  D=1-ra z+\sqrt{1-z}\sqrt{1-a^2z},\qquad
  (P-1)^{-1}=D/(2-D).
\]
Both square roots take their disk branches with positive real part in the open disk. Then \(D=O_A(u)\) and \(D/u\) is uniformly \(1/2\)-Hölder in \(x\): the normalized arguments \((1-z)/u,(1-a^2z)/u\) are uniformly bounded Lipschitz with nonnegative real part, whose principal square roots are uniformly \(1/2\)-Hölder. Since \(\Re(P-1)\ge-1/2\) and \(|P-1|\gg_A1/u\), one has \(\Re (P-1)^{-1}\ge-C_Au^2\). It follows from \(Q_\lambda^{-1}=\lambda+(P-1)^{-1}\) that \(uQ_\lambda(e^{iux})\) is bounded and uniformly \(1/2\)-Hölder there. These statements apply throughout the disk portion \(|1-z|\le Au\) for the denominator exclusion, using the same \(O_A(u)\) and positivity estimates. On the complementary disk portion \(|1-z|\ge Au\) the moment expression and \(|1-a(r+iuV)|\le 2u\) give \(|P|\le C/|1-z|\); choosing \(A\) large guarantees \(|\lambda(P-1)|<1/2\) there. Hence the displayed coefficient formula has no pole inside or on the circle, except the removable or integrable boundary singularity at \(z=1\).

Extend \(u^2 F(e^{iux})\) by zero outside \(|x|\le\pi/u\). It has uniformly integrable bounds \(C|x|^{-1/2}\) near zero and \(C/x^2\) at large \(|x|\). For the first, its numerator after multiplication by \(u\) vanishes at zero and is uniformly \(1/2\)-Hölder, including the geometric ramp. For the second, \(|1-z|\gg u|x|\) and the preceding large-\(A\) bound gives \(|Q_\lambda|\le C/|1-z|\); the subtracted term satisfies the same bound. On all compact intervals avoiding zero these functions are uniformly equicontinuous, including at the moving square-root point. Thus they form a relatively compact family in \(L^1(\mathbb R)\) as \(u\downarrow0\), by compact convergence and the end bounds. The boundary coefficient formula holds by radial approximation, since near \(z=1\) for each fixed \(u,\lambda\) the numerator vanishes there and is \(O_{u,\lambda}(|1-z|^{1/2})\). After the change of variables the coefficient \(u[z^d]F\) is the Fourier coefficient of this \(L^1\) family at frequency \(du\to\infty\), and hence tends uniformly to zero by a finite-net Riemann–Lebesgue argument. Also \(uQ_\lambda(1)c^d=o(1)\). This proves (4).

The exterior coefficient arc in (2) costs \(O(ud\sqrt{k}e^{-c_{\theta_0}k})=o(1)\) after multiplying by \(u\), since \(du\asymp k\). Within the central arc the weight concentrates at zero and \(uQ_{\lambda_t}(1)\) tends there to \(2i/(1+2ib)\). Thus \(uW\to2i/(1+2ib)\) for the actual finite ceiling. Its strictly positive real part and imaginary part in \((0,2)\) exclude bounded \(\tau/u\) by the lower group inequality and unbounded \(\tau/u\) by positivity of the group ratio.

Finally take \(u/p\to0\). On \(|\arg t|\le\pi/3\), \(|1-\lambda_t|\le1-c_0p\) and \(|\lambda_t|\asymp p\). Repeat the small-angle Schur complement, keeping the powers of \(p\). The geometric inverse now costs \(O(1/p)\) in coefficient \(\ell^1\), while \(D-gz=O_{\ell^1}(u)\) (here \(D=gz-bz^2P\) as in that complement). The second-order resolvent remainder is \(O(u^2/p^3)\). The absolute first moment of the coefficients of \(z^2/(1-wgz)^2\) is \(O(p^{-3})\), giving the same error for the end truncation after multiplication by \(b=O(u^2)\). Replacing \((1-wg)^{-2}\) by \(\lambda_t^{-2}\) costs \(O(u/p^3)\) before multiplication by \(b\sum p_\ell=O(u)\). The second \(g\)-derivative of \(D_d(g,w)\) is \(O(p^{-3})\), and the tail after \(d\) in its first derivative is \(O(p^{-2}(1+dp)e^{-c_0dp})\). Thus (3) holds here with total remainder
\[
       O(u^2/p^3)+O\big((u/p^2)(1+dp)e^{-c_0dp}\big)=o(u/p^2).
\]
On the complementary coefficient arc subtract \(D_d(1,w)\) before estimating. The derivative bound in (2) gives \(O(d^2 u\sqrt k\,e^{-c k})=o(u/p^2)\), since \(dp\asymp k\to\infty\). The restored Laurent square has modulus \(O(p^{-2})\) there and its scalar factor is \(O(u)\). The exact binomial coefficients in the two leading terms of (3) consequently give
\[
 \Re W=\frac d{k+1}(1+o(1)),\qquad
 I=\frac{d(d+1)}{(k+1)(k+2)}
          \left(1-\frac{u}{4r}\Im\sum_{\ell=0}^d p_\ell+o(1)\right).
\]
Both are positive by the uniform Fejér bound, including its removable endpoint. Moreover \(u^2I=O((u/p)^2)=o(1)\). The full-group lower inequality again leaves positive margin.

These three sparse regimes and the positive-proportion theorem exclude **every** failing sequence \(k\to\infty,\ d>k\). This is the asserted joint quantifier; the original finite-rank passage is the same as above.
