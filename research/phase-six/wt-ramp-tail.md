# A width lower bound from the tail of the even ramp root

Let \(w_*(x)=2(1-x)\mathbf 1_{[0,1]}(x)\), \(A=w_**\widetilde w_*\), and take Fourier transforms with kernel \(e^{-itx}\). Write \(z_0=-\rho+iy\), \(y>0\), for the first nonzero solution of \(e^{-z}=1-z\) in order of \(|\operatorname{Re}z|\). Thus \(\rho\simeq2.088843\). For any real, even, integrable mass-one window \(V\) supported in \([-R,R]\), there is a constant \(c>0\) independent of \(V\) and \(R\) such that, for all sufficiently large \(R\),

\[
 \|V*V-A\|_1\ \ge\ c e^{-\rho R}R^{-3/2}.
\]

For admissible single-even WT witnesses in the Akwei–Williams energy normalization \(A_V(0)=4/3\), let \(v=2R\) be the normalized declared width, \(\Delta=\alpha\beta-8/9\), and \(L=\log(1/\Delta)\). Their stability estimate now gives

\[
 \rho v\ge L-3\log L-O(1), \qquad
 \liminf_{\Delta\downarrow0}\frac{v}{\log(1/\Delta)}\ge\frac1\rho .
\]

This gives twice the leading lower-bound coefficient of the small-circle argument in the version 1 manuscript. The relevant support bound is that of \(V\) itself. The argument uses the real-frequency branch of the root, then the two nearest square-root singularities to control its physical-space tail. It also gives \(\rho v\ge2\gamma L-3\log L-O(1)\) under a stability estimate \(C\Delta^\gamma\) for any fixed \(\gamma>0\). These are lower bounds within the single-even class. [Akwei–Williams v05, §§4–5](https://doi.org/10.5281/zenodo.24326518) · [Original connection proposed by Akwei](https://github.com/FromAriel/mathis-sidon-frontier/issues/1#issuecomment-7256586925) · [Version 1 manuscript, §5](https://github.com/F1Justin/MathLab/releases/tag/wt-width-v1.0.0)

## The nearest zeros

The bilateral Laplace transform of the ramp is \(2(z-1+e^{-z})/z^2\), with value \(1\) at its removable point. If \(z\ne0\) is a root, then \(\int_0^1 e^{-zt}\,dt=1\). For \(\operatorname{Re}z\ge0\) this equality would force \(e^{-zt}=1\) on the interval, so every nonzero root has negative real part. There is no nonzero real root by strict convexity of \(e^{-z}\) on the real axis.

For an upper-half-plane root \(z=-\rho+iy\) the two real equations are

\[
 e^\rho\sin y=y,\qquad e^\rho\cos y=1+\rho .
\]

Consequently \(y\in(2k\pi,2k\pi+\pi/2)\) and \(\rho=y\cot y-1\). For \(k=0\), \(y\cot y<1\) would give \(\rho<0\). On each interval with \(k\ge1\) the function

\[
 f(y)=y\cot y-1-\log(y/\sin y)
\]

falls strictly from \(+\infty\) to a negative value, because

\[
 f'(y)=-\frac{(y-\sin y\cos y)^2+\sin^4y}{y\sin^2y}<0.
\]

Its one zero in each interval has \(\rho=\log(y/\sin y)>0\). The identity \(y^2=e^{2\rho}-(1+\rho)^2\) is strictly increasing in \(\rho>0\), so the root from \(k=1\) is nearest to the imaginary Laplace axis. At each root \(z\ne0\) the derivative of \(z-1+e^{-z}\) equals \(z\). The other ramp factor at \(-z\) is nonzero since its nonzero roots also lie in the left half-plane. In Fourier coordinates the nearest upper-half-plane zeros of \(\widehat A\) are the two simple zeros \(t_\pm=\pm y+i\rho\). The next ones have strictly larger height. Ehm, Gneiting and Richards already identify the first zero for the one-dimensional spherical correlation, which here is \(3A/4\). [Ehm–Gneiting–Richards, Theorem 2.1(d) and §3.5](https://doi.org/10.1090/S0002-9947-04-03502-0)

## Recovering the root on the real axis

Put \(g(t)=\sqrt{\widehat A(t)}\) on \(\mathbb R\), with \(g(0)=1\). It is positive because the ramp transform has no real Fourier zero. The explicit transform gives \(g(t)\asymp (1+|t|)^{-1}\). If \(\eta=\|V*V-A\|_1\), then \(|\widehat V^2-g^2|\le\eta\) on the real line, with \(\widehat V\) real there. For all small positive \(\eta\), on \(|t|\le c_0\eta^{-1/2}\) with \(c_0\) fixed sufficiently small, \(g(t)\ge2\sqrt\eta\). Thus \(\widehat V\) stays positive there by continuity from zero and

\[
 |\widehat V(t)-g(t)|\le \eta/g(t)\le C(1+|t|)\eta .
\]

Both transforms are uniformly bounded over the whole real line by the square estimate. Choose an even nonnegative smooth probability density \(\psi\) supported in \([-h,h]\) with fixed \(h>0\) small enough that \(\widehat\psi(t_\pm)\ne0\). This follows from \(|\widehat\psi(t_\pm)-1|\le e^{h|t_\pm|}-1\). Rapid decay of \(\widehat\psi\) on the real line bounds the integral outside \(|t|\le c_0\eta^{-1/2}\) by \(O(\eta)\). Inside use the displayed estimate. Fourier inversion yields

\[
 \|V*\psi-\mathcal F^{-1}(g\widehat\psi)\|_\infty\le C\eta .
\]

The zero-error case follows by directly setting \(\widehat V=g\) on the real line, which is impossible for a compact window because of the simple complex zeros.

## The tail beyond the declared support

Choose \(b>\rho\) below the height of the next upper-half-plane roots. Continue \(g\) from the real line to the strip of height \(b\), cut vertically upwards from each \(t_\pm\) to the upper boundary. The square root exists on the slit strip. On either cut, the difference of its two boundary values after multiplication by \(\widehat\psi\) is \(d_\pm s^{1/2}+O(s^{3/2})\) at height \(\rho+s\), with \(d_\pm\ne0\). This is the local square-root expansion of a simple zero, and the two continuations have opposite signs. On bounded-height horizontal strips the ramp transforms grow at most polynomially. Integration by parts gives arbitrary polynomial decay for \(\widehat\psi\) as the real part tends to infinity. Hence for \(x>0\) the real Fourier inversion contour can be moved to height \(b\), with a contribution from each bank of each cut. The small arcs around the branch points have vanishing integrals. Integrating \(e^{-sx}s^{1/2}\) on the cuts gives

\[
 \mathcal F^{-1}(g\widehat\psi)(x)
 =e^{-\rho x}x^{-3/2}
   \big(c_+e^{iyx}+c_-e^{-iyx}+O(x^{-1})\big)
 \quad (x\longrightarrow+\infty),
\]

where \(c_\pm\ne0\). The \(O(x^{-1})\) comes from integrating \(O(s^{3/2})\); the upper line and the cuts away from the branch points contribute exponentially smaller terms. The bracket's two leading terms do not cancel identically. On each full period of length \(2\pi/y\) their sum has maximum modulus bounded below by a positive constant.

Choose such an \(x\) in \([R+h+1,R+h+1+2\pi/y]\). Then \(V*\psi(x)=0\) and the asymptotic and uniform error bound give \(\eta\ge c e^{-\rho R}R^{-3/2}\). In the WT application \(\eta\le55\sqrt\Delta\). If \(\Delta\to0\) then \(v\to\infty\) by the same lower bound at any fixed sufficiently large radius. Taking logarithms gives \(\rho v\ge L-3\log v-O(1)\). When \(v=O(L)\) this implies the stated estimate, and \(v>2L/\rho\) already gives it directly.

The remaining questions are whether this tail gives the exact width rate under the full WT constraints and whether endpoint nonnegativity causes an additional exponential loss, as it does for the two-cell model. This post-release derivation is recorded separately from the frozen edition and has had a local mathematical check.
