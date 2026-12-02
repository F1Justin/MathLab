# A faster positive square forces an interval of strictly convex Laplace rates

Write \(m_V(s)=\int e^{st}V(t)\,dt\), with Fourier convention \(\widehat V(z)=\int e^{-izt}V(t)\,dt\). The real, even, compactly supported window has positive mass and \(B=V*V\ge0\). We use either of the following regimes as the length \(L\) tends to infinity.

* An \(O(\delta_L)\) repair in \(L^2\) of the canonical cutoff \(b_L\) has support radius at most \(B_0L\) for fixed \(1<B_0<2\).
* A mass-one window of radius \(L\) has \(\|B-A\|_1\le e^{-\gamma L+o(L)}\) for fixed \(\gamma>\rho/2\). The same results hold when its exterior first moment satisfies this bound and its interior error tends to zero, or when its complete normalized WT excess satisfies this bound.

In either regime there are fixed \(\epsilon,c>0\) such that for every sufficiently large length in the sequence,
\[
        \sup_{|z-(y+i\rho)|\le\epsilon}
                  |\widehat V(z)|\le m_V(\rho)e^{-cL}.                  \tag{1}
\]
Here \(\pm y+i\rho\) are the nearest upper branch points of the canonical root. By symmetry the other point has the same bound. This is an exponential relative loss on a whole complex frequency disk, even when \(m_V(\rho)\) itself grows exponentially.

Put \(K_L(s)=\log m_V(s)\). On some fixed open interval \(J\) containing \(\rho\), for every fixed \(h>0\) one has
\[
       K_L(s+h)+K_L(s-h)-2K_L(s)\ \ge\ c_h L
                   \quad(s\in J,\ L\text{ sufficiently large}),         \tag{2}
\]
where \(c_h>0\) can be chosen at least \(c_1e^{-C/h}\) for small \(h\). Every subsequential limit \(k(s)=\lim K_L(s)/L\) is consequently strictly convex on \(J\). Compact-uniform subsequences exist. In particular a function with a corner and two linear branches at \(\rho\) cannot occur as such a limit.

## The spectral estimate after normalization

Since \(B\ge0\), \(|\widehat V(x+is)|^2=|\widehat B(x+is)|\le m_V(s)^2\). The scalar \(m_V(s)\) is positive everywhere by continuity from positive mass and \(m_V(s)^2=\int e^{st}B(t)\,dt>0\). With support radius at most \(bL\), \(K_L\) is convex and \(bL\)-Lipschitz. In the cutoff regime the mass tends to one. In all regimes \(m_V(s)\) is bounded away from zero, since evenness and \(B\ge0\) give \(m_V(s)^2\ge m_V(0)^2\). [Positive-square Laplace inequality and smoothing](single-laplace-exponent.md)

Use the smoothed window \(F=V*\phi_L\) and reference \(S\) of the [cut-removal sign proof](subexponential-tilt-exponent.md). For the cutoff or autocorrelation error the filter is fixed, the cut height and frequency are \(v_L=\rho,\ u_L=y\), and the reference is \(W*\phi\). For the moment and cost use the moving reference, \(v_L\to\rho,\ u_L\to y\); the filter is a fixed smooth density convolved with repeated probability boxes and has support \(o(L)\). Set \(M=m_V(v_L)\). The weighted Plancherel inequality (3) of the single-Laplace theorem gives
\[
                  M^{-1}\int e^{v_Lt}|F(t)|\,dt\le e^{o(L)} .
\]
Normalize the complex measure in that sign proof by this **positive scalar**, namely use the push-forward \(\nu\) of \(M^{-1}e^{(v_L-iu_L)t}F(t)\,dt\) under \(t\mapsto t/L\).

Only the linear moment-recovery stage of the sign proof is needed. Indeed \(2S*F=F*F+S*S-(F-S)*(F-S)\) and \(F*F\ge0\). Divide the resulting lower bound on \(S*F\) by \(M\). The squared approximation error and the exterior error of \(S*S\) remain exponentially small since \(M\) is bounded below. The top-line cut error uses only the tilted variation of \(F/M\), now \(e^{o(L)}\). The high-frequency cut error uses its unweighted norm, also \(e^{o(L)}\) by evenness. Thus the alternating phase tests, finite Taylor removal of the analytic cut density, and analytic continuation of the resulting fractional transform give, with fixed \(c_0,r>0\),
\[
                  \left|\int x^j\,d\nu(x)\right|
                              \le e^{-c_0 L} r^{-j}\qquad(j\ge0).
\]
This is (6) of the cited proof applied to the normalized measure; its subsequent comparison to a lower bound in the core is unnecessary. No approximation estimate on \(F/M-S\) has been used.

Summing the absolutely convergent exponential series now gives
\[
 |\widehat F(u_L+iv_L+z)|/M
          \le e^{-c_0L+|z|L/r}.
\]
The fixed filter transform is nonzero on a common disk at the branch point. In the moving case its box factor is \(f_M(w)^{\lceil C L\rceil}\), with width parameter tending to infinity and \(\log f_M=O(M_{\rm width}^{-2})\) on that disk, in the notation of the moving-reference proof. Thus the reciprocal of the complete filter transform is at most \(e^{o(L)}\) there. Also \(\log(m_V(v_L)/m_V(\rho))=o(L)\) by the support bound. Taking a smaller fixed disk proves (1). [Moving cut and filter bounds](strict-exterior-loss.md)

## From a spectral disk to strict convexity

Shrink \(J\) so that throughout it (1) gives
\[
       |\widehat V(z+i s)|/m_V(s)\le e^{-c_2 L}
                          \qquad(|z-y|\le r_1,\ s\in J)
\]
with fixed \(r_1,c_2>0\). This uses the support Lipschitz bound to relate \(m_V(s)\) and \(m_V(\rho)\). For fixed \(h>0\) let
\[
 b_s=\frac{K_L(s+h)-K_L(s-h)}{2h},\quad
 D_s=\frac{K_L(s+h)+K_L(s-h)}2-K_L(s),\qquad
 f(z)=e^{i b_s z}\widehat V(z+i s)/m_V(s).
\]
On \(|\operatorname{Im}z|\le h\), convexity bounds \(\log|f|\) by \(D_s\) by comparison with the straight line joining the endpoint values. Also \(f(0)=1\), \(|b_s|\le bL\). For all sufficiently small fixed \(h\), \(\log|f|\le-c_2L/2\) on the disk of radius \(h/8\) about \(y\), since \(h/8\le r_1\) and \(b h/8<c_2/2\).

The three-circle theorem enlarges a disk of radius \(h/8\) to \(h/4\) using outer radius \(h/2\), preserving half its logarithmic deficit below \(D_s\). Shift its center toward zero by at most \(h/8\) and repeat. At most \(\lceil8y/h\rceil+1\) steps reach zero; all outer disks are contained in the strip. Since \(\log|f(0)|=0\), this gives \(D_s\ge (c_2/2)2^{-\lceil8y/h\rceil-1}L\). For larger \(h\), use that the symmetric difference of a convex function is nondecreasing in \(h\). This proves (2), uniformly in \(s\in J\). The support Lipschitz bound and bounded \(K_L(0)\) give compact-uniform subsequences. Applying (2) at the midpoint of any two distinct points of \(J\) excludes equality in the convex chord inequality for every limit.

There is a consequence directly in physical lags. For a differentiability point \(s\in J\) of a limiting \(k\), the positive probability measure
\[
       \frac{e^{s t}B(t)\,dt}{m_V(s)^2}
\]
concentrates at \(t/L=2k'(s)\) along that subsequence: every fixed complement \(|t/L-2k'(s)|\ge\delta\) has exponentially small mass. For the upper tail, exponential Markov with increment \(h>0\) gives normalized log upper bound \(2k(s+h)-2k(s)-h(2k'(s)+\delta)\), strictly negative for some small fixed \(h\); the lower tail uses \(-h\). Distinct differentiability points have strictly different slopes by strict convexity. Consequently a faster window has a continuum of distinct preferred macroscopic lags under these nearby positive tilts.

## Locations required in the window itself

Fix a nonnegative smooth compact probability density \(\phi\), independent of \(L\), with support radius \(D\), and put \(F=V*\phi\), \(Z_L(s)=\int e^{st}|F(t)|dt\). Uniformly for \(s\) in any compact real interval,
\[
       m_\phi(s)m_V(s)\le Z_L(s)\le C\sqrt{L+1}\,m_V(s).
\]
The lower estimate follows by retaining the signed integral. For the upper estimate, Plancherel applied to \(e^{st}F\) and \(|\widehat V(x+is)|\le m_V(s)\) gives an \(L^2\) bound \(m_V(s)\|e^{s\cdot}\phi\|_2\). Cauchy–Schwarz on the \(O(L)\) support completes the estimate. Thus \(\log Z_L(s)/L\to k(s)\) on the chosen subsequence. The same exponential Markov argument, now with the positive probability \(e^{st}|F(t)|dt/Z_L(s)\), yields concentration at \(t/L=k'(s)\) for every differentiability point \(s\in J\). This argument allows arbitrary signs and cancellation in the original window and needs no bound on its unweighted variation.

For a sharp cutoff repair with \(L=a,\ R_a\le B_0a\), these locations lie strictly outside the core on a fixed neighborhood \(J_0\) of \(\rho\). Indeed \(k(\rho)>0\) by the [signed Laplace theorem](single-laplace-exponent.md). Shrink \(J_0\) so that \(s>0,\ k(s)\ge k(\rho)/2,\ |s-\rho|<k(\rho)/8\). The core's smoothed absolute tilt has rate at most \(|s-\rho|\), since \(\int e^{\rho t}|b_a(t)|dt=O(1)\); the contribution from \(V-b_a\) to the absolute tilt below \((1+\tau)a\) has rate at most \(s(1+\tau)-\rho\) by \(\|V-b_a\|_1=O(\sqrt a\,\delta_a)\). A sufficiently small fixed \(\tau>0\) puts both rates strictly below \(k(s)\) throughout \(J_0\). The tilted probability below \((1+\tau)a\) is thus exponentially small. Its concentration points \(u=k'(s)\) obey \(u\ge1+\tau\).

For each such \(u\) and sufficiently small fixed \(\delta>0\), along the subsequence the original unsmoothed exterior must satisfy
\[
 \liminf_{a\to\infty}\frac1a\log
   \int_{|t/a-u|\le\delta+D/a}|V(t)|dt
       \ \ge\ k(s)-s(u+\delta),\qquad su-k(s)\ge\rho .
\]
The local lower bound follows from the concentration of \(|F|\), removing the tilt on the indicated interval, and \(|V*\phi|\le |V|*\phi\). For the other inequality the integral is at most \(O(\sqrt a\,\delta_a)\) once the enlarged interval lies beyond the core, and then one sends \(\delta\downarrow0\). Strict convexity of \(k\) forces a continuum of distinct exterior source locations in every sharp repair with a fixed support ratio below two.
