# Every fixed Gamma shape eventually has the full threshold-two interlacing window

For every finite \(K>0\) there exists a single \(N(K)\) such that simultaneously for every \(n\ge N(K)\) and every \(0<\kappa\le K\), the rows \(R_{n,2}^{(\kappa)},R_{n+1,2}^{(\kappa)},R_{n+2,2}^{(\kappa)}\) are simple negative-rooted and every two strictly interlace. In particular **every fixed finite shape** has eventual full-window interlacing at threshold two. The conclusion is uniform at shapes tending to zero and on every bounded part of the positive axis. It gives no row floor independent of arbitrarily large upper shape bounds.

We extend the [two-parameter denominator theorem](quadratic-all-shapes-asymptotic.md) and [two-shift comparison](quadratic-unit-shape-interlacing.md) to arbitrary compact rectangles \(a\in[a_0,A]\), \(\eta\in[\eta_0,M]\) of positive exponents and positive tail scales. The two distinct obstacles when \(a>1\) are the nonintegrable singularities in the cut formula and a changed low-angle phase. Both have uniform replacements.

## A cut contour with small circles

The factorization \(D(hz)=Q_\theta(z)H(z)\), the spectral gap to all other zeros and its compactness depend only on \(\eta\). Thus the zero-free common disk and its analytic cofactor are available without changing the proof. On a smaller disk the functions \(H^{-a}\) and their first derivative are uniformly bounded, with \(H^{-a}\) bounded away from zero. Write \(\zeta=e^{i\theta}\), \(\bar\zeta=e^{-i\theta}\), \(d=2\sin\theta\), and \(F(z)=H(z)^{-a}(1-z/\bar\zeta)^{-a}\). Use \(n d\ge8\) and fix a circle \(1<q\) within this disk. From each of the two root points draw a radial slit to that circle. When deforming the coefficient contour, omit a circle of radius \(1/n\) about each root (for \(n\) sufficiently large). The circles are disjoint and the factors use their branch from the unit disk. For integer exponent the slit jumps vanish and the circles simply enclose the poles.

Subtract from the generating function the two model terms
\[
 F(\zeta)(1-z/\zeta)^{-a}
       +\overline{F(\zeta)}(1-z/\bar\zeta)^{-a}.
\]
Their degree-\(n\) coefficients are explicit. On the upper slit and small circle the conjugate model term is analytic and has zero contribution: its boundary values agree on the slit and its integral on the little circle is zero, including the factor \(z^{-n-1}\). The remaining local integrand apart from this coefficient factor is
\((1-z/\zeta)^{-a}(F(z)-F(\zeta))\). On the small circle the difference is \(O(n^{-1}d^{-a-1})\) by the derivative bound, since the other root is at distance at least \(d-1/n\). On \(z=\zeta(1+t)\), \(1/n\le t\le q-1\), the difference is \(O(td^{-a-1})\) by \(|1-(1+t)e^{2i\theta}|^2=t^2+(1+t)d^2\). The branches of this other factor agree on the two banks. These estimates are uniform on the rectangle. The small circle has length \(2\pi/n\) and \(|z|^{-n-1}=O(1)\). On the banks use \((1+t)^{-n-1}\le e^{-c_q nt}\), which gives
\[
 \int_{1/n}^{q-1} t^{1-a}e^{-c_qnt}\,dt
     \le n^{a-2}\int_1^\infty v^{1-a}e^{-c_qv}\,dv
     =O(n^{a-2}).
\]
The constants are bounded for \(a\in[a_0,A]\). The outer-circle error is \(O(q^{-n}(1+d^{-a}))\) since the model constants have modulus \(O(d^{-a})\).

In particular there exist conjugate cut amplitudes \(M_n,\bar M_n\) such that
\[
 C_n=2b_n(a)\operatorname{Re}(\zeta^{-n}M_n)
           +O(q^{-n}(1+d^{-a})),\qquad
 M_n=F(\zeta)+O(d^{-a}/(nd)).                                      \tag{1}
\]
Here \(M_n\) is \(F(\zeta)\) plus the just bounded upper contribution with \(\zeta^{-n}b_n(a)\) removed. The gamma ratio gives \(b_n(a)\asymp n^{a-1}\) uniformly on each compact interval in \(a>0\), by Stirling's formula. The phase of the main term is the same \(n\theta+a(\theta-\pi/2)+a\operatorname{Im}\log H(\zeta)\) as in the single-row proof.

For \(s=1,2\) the two cut amplitudes may use the *same* small-circle radius \(1/n\) when extracting both \(n\) and \(n+s\) coefficients. Write \(\lambda=b_{n+s}(a)/b_n(a)=1+O(1/n)\). After factoring out the phase, the difference of the unnormalized error contributions acquires the factor \((z/\zeta)^{-s}-\lambda\). It is \(O(1/n)\) on the small circle and \(O(t+1/n)\) on the slit. The model terms cancel exactly in \(M_{n+s}-M_n\). The same contour bounds, now with the additional factor, give
\[
                  |M_{n+s}-M_n|\le C d^{-a}/(n^2d).                   \tag{2}
\]
The choice of a little circle does not affect the local slit-plus-circle integral by contour deformation. Equations (1)–(2) replace both the integrable-cut expansion and its covariance estimate when \(a\) exceeds one.

## Keeping the low-angle count as the exponent changes

The beta-binomial local limit and its first difference remain valid for every \(a>0\). In the [one-row limit](quadratic-all-shapes-asymptotic.md) and [normalized degree difference](quadratic-unit-shape-interlacing.md) all the coefficient ratio bounds were uniform on positive compact intervals: for \(2a\ge1\) the ratios \(b_{n-k}(2a)/b_n(2a)\) are at most one, while for \(2a\le1\) the same telescoping bound applies. The limiting normalized beta transform is \(\Phi_a(t)=\int_{-1}^1(1-v^2)^{a-1}e^{itv}dv/\int_{-1}^1(1-v^2)^{a-1}dv\). Its nonzero real roots are simple by the ordinary differential equation in the two-shift proof.

Uniformly on a compact positive interval, for large real \(t\),
\[
 \Phi_a(t)=c_a t^{-a}\{\cos(t-a\pi/2)+O(1/t)\},\qquad c_a>0
\]
with \(c_a\) continuous. For a direct proof shift the segment \([-1,1]\) vertically up a fixed positive distance inside the rectangle with vertical sides through the two endpoints. Use the analytic branch of \((1-z^2)^{a-1}\) from the interior of the segment. Near the upper continuation of \(+1\) the oriented contribution is \(2^{a-1}e^{i(t-a\pi/2)}\int_0^\delta u^{a-1}(1+O(u))e^{-tu}\,du\). Near \(-1\) it is the conjugate. The horizontal top and remote parts of the sides are exponentially small. The gamma integral and its next absolute moment give the display, uniformly also for \(a<1\) by local integrability.

Enlarge the compact exponent interval to contain 1. For every sufficiently large fixed integer \(L\), the separator \(t_L(a)=(L+a/2)\pi\) has sign \((-1)^L\) for every exponent in the interval. There are exactly \(L\) distinct zeros of \(\Phi_a\) in \((0,t_L(a))\). Indeed \(\Phi_a(0)=1\), all interior zeros are simple, and its first derivative is jointly continuous, so the count is locally constant in \(a\), including the moving upper boundary. At \(a=1\) the transform is \(\sin t/t\) and the count is \(L\). The ordered roots depend continuously on \(a\) and stay separated on the compact interval. Choose separators at zero, the midpoints of successive roots, and \(t_L(a)\). They have uniformly strict alternating signs by compactness.

Apply the single-row proof's first-angle-crossing construction with these \(L+1\) small-angle separators divided by \(n\), starting at the double denominator endpoint. Formula (1) supplies all larger phase crossings once \(L\) is sufficiently large. At the last small separator the phase is \(L\pi+O_L(1/n)<(L+1)\pi\); at the far endpoint it is \(n\pi/2\). The number of intervals is thus exactly \(\lfloor n/2\rfloor\), and the common physical marking gives the all-row-root count at sufficiently large ranks.

## The two shifts

In the small-angle regime the unchanged normalized difference at degrees \(n,n+s\) excludes common zeros by simplicity of the zeros of \(\Phi_a\). Along \(n\sin\theta\to\infty\), (1)–(2) at a common zero give
\[
                    |\sin(s\theta)|\le C/(n^2\sin\theta)+O(q_2^{-n})
\]
at any fixed smaller \(q_2>1\). This excludes the interior and, as in the unit-interval proof, the endpoint \(\theta=\pi/2\): even degrees cannot have a root at distance \(o(1/n)\) by the cosine, and odd-degree physical roots precede the first crossing of \(\lfloor n/2\rfloor\pi\). These arguments only need \(\operatorname{Im}\log H(\zeta)\to0\) there and compactness of \(a\). All sufficiently large rows and both shifts therefore have no common roots on the rectangle. Enlarge the rectangle to contain the known fully interlacing point \((10^{-4},10^{-4})\) and transport their order. The uniform all-row small-shape theorem supplies the remaining diagonal shapes near zero for each \(K\).
