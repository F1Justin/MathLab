# The endpoint exponent for the truncated Gaussian construction

Put \(B=1599/800\). For every sufficiently large window radius \(R\) there is a real even bounded window \(V_R\) of mass one and energy \(4/3\), supported in \([-R,R]\). Its square \(S=V_R*V_R\) is nonnegative at every lag. With \(A=W*W\), write \(\varepsilon=\|S-A\|_1+\|S-A\|_\infty\) and \(T=\int_1^\infty tS(t)\,dt\). Then
\[
 \varepsilon\asymp R^{-1/2}e^{-\rho R/B},\qquad
 T\asymp\inf_{\text{WT tables for }V_R}\Delta
      \asymp R^{1/2}e^{-\rho R/B}.
\]
A deterministic symmetric compact table of declared radius \(O(R)\) attains the upper order and satisfies both covers. The common exponential rate exceeds \(\rho/2\) by exactly \(\rho/3198\). For every sufficiently large hard-cut radius \(s\) the corresponding \(L^1+L^2\) repair of size \(O(\delta_s)\) can be made within radius
\[
                 Bs+(B/\rho)\log s+O(1),\qquad
                 \delta_s=s^{-3/2}e^{-\rho s}.
\]

Use the notation of the [Gaussian construction](subdoubling-gaussian-window.md). Use its three summands \(J_a=C_a+pP_a\), the [wide-ray correction](wide-cut-interpolation.md) for \(C_a=b_a+E_a\), and set
\[
  H=5/4,\quad d=1/800,\quad v=(B-H)^2/(2(\rho+d)),
  \qquad p=K a\delta_a=K a^{-1/2}e^{-\rho a}.
\]
The constant \(K\) is fixed below. Two sharpened Gaussian lower bounds keep the endpoint exponential rate despite the power of \(a\).

First, for any \(0\le x\le Ha\), intersect \([-Ha,Ha]\) with \([x-2\sqrt a,x+2\sqrt a]\). It contains an interval of length \(\sqrt a\) within distance \(2\sqrt a\) of \(x\), uniformly to the plateau boundary. The shifted Fourier estimate (5) of the Gaussian construction, integrated over this interval against the uniform density, gives
\[
               W*G_a(x)\ge c/a-Ce^{-18va}.
\]
Outside that interval its global lower estimate pays only the displayed exponential error. Second, \(G_a(y)\ge c/a\) whenever \(|y|\le Ha+\sqrt a\). Indeed at least \(\sqrt a\) of the plateau is within \(2\sqrt a\) of \(y\), where the Gaussian density exceeds \(c/\sqrt a\). If \(0\le x\le 2Ha\), integrate \(P_a(t)P_a(x-t)\) on \(|t-x/2|\le\sqrt a\). Both arguments obey this bound and the cutoff at \(Ba\) is inactive. Consequently
\[
                     P_a*P_a(x)\ge c a^{-3/2}.
\]

For \(0\le x\le Ha\), Cauchy–Schwarz gives \(C_a*C_a\ge A-C_0\delta_a\). The mixed-term error is bounded by \(O(p(\delta_a/a+e^{-(\rho+d)a}))\) in (7) of the Gaussian construction. Thus \(2p(W*G_a)\) absorbs the core deficit if \(K\) is fixed sufficiently large. A positive lower bound \(c'p/a\) remains on this whole interval for large \(a\).

On \(Ha\le x\le2Ha\), the squared core error \(O(\delta_a^2)\) and the mixed-term error \(O(p\delta_a/a)\), divided by \(p^2a^{-3/2}\), are \(O(a^{-1/2}/K^2)\) and \(O(a^{-1/2}/K)\), respectively. The two errors \(O(pe^{-(\rho+d)a}+pe^{-18va})\) are exponentially smaller because \(18v>\rho+d\). This leaves a fixed positive fraction of the shoulder square throughout. Write \(\xi=x/a\). On \(H\le\xi\le13/8\) the positive mixed term, of exponential rate \(\rho+I(\xi)\), dominates \(2|W*C_a|\) by the margin \(1/4-1/10-7/800>0\) in the wide-ray calculation. On \(13/8\le\xi\le2\) the margin is at least \(9/1000-7/800>0\). On \(2\le\xi\le2H\) the latter cut estimate is already exponentially smaller than \(p^2a^{-3/2}\).

For \(2H\le\xi\le B+6/5\) the comparison of the mixed term against the shoulder square uses \(F(\xi)=\rho(\xi-H)-v\rho^2/2-\rho-D(\xi)\), with the two strict positive endpoint bounds in the Gaussian construction. Its concavity supplies a common positive margin. The exterior correction against the shoulder has margin at least \(3/100\) because \(I(\xi-6/5)\ge2D(\xi)\). The additional powers of \(a\) in \(p\) cannot erase either margin. Beyond \(B+6/5\) only the positive shoulder square remains. Reflection gives the opposite lags.

Mass normalization, smoothing over radius at most \(p\) with error at most \(p\) in each window norm, and a mass-preserving energy dilation of factor \(1+O(p)\) now preserve a macroscopic interval of length comparable to \(a\) at lag comparable to \(a\) with density at least \(c'p/a\). The final radius is at most \(Ba+O(ap)+O(p)\), and the window has distance \(O(p)\) to \(W\) in \(L^1+L^2\). The interval supplies the lower bounds \(c p\) and \(c ap\) for \(\varepsilon,T\); Young's inequality and \(T\le2R\varepsilon\) supply the upper bounds. The [first-moment table theorem](../../phase-nine/wt/moment-cost.md) with \(q=\lceil\log_2(1/p)\rceil\) gives both covers and \(4T/3\le\Delta\le C(\varepsilon+T+2^{-q})\). Take \(a=(R-1)/B\) for the radius claim. For the sharp-size repair, take \(a=s+\rho^{-1}\log s\), so \(p\le K\delta_s\), and use \(\|W-b_s\|_1+\|W-b_s\|_2=O(\delta_s)\). The known negative dip of \(b_s*b_s\) gives the matching \(L^2\) lower order.
