# The quadratic WT cost conversion is attained by complete finite tables

There are bounded real even windows \(V\), of mass one, energy \(4/3\), and support radius \(r\), with \(A_V=V*V\ge0\) pointwise, for which
\[
 \varepsilon=\|A_V-A\|_1+\|A_V-A\|_\infty\longrightarrow0,\qquad
                 \inf_{\rm admissible\ tables}\Delta\asymp\varepsilon^2 .
\]
The upper bound is achieved to within constants by deterministic symmetric tables satisfying both WT covers and of declared radius \(O(\log(1/\varepsilon))\). Given any fixed \(N>2\), the examples can have exterior first moment \(T=\int_1^\infty x A_V(x)dx=O_N(\varepsilon^N)\). The lower bound uses the actual \(L^1\) error, which is comparable to \(\varepsilon\) in these examples. It matches the quadratic term permitted by the Akwei–Williams normalized stability inequality. This is a statement about cost versus error; it does not identify the largest autocorrelation exponent in window radius.

## Interior deformations and their exact reciprocal shoulders

Choose a nonzero real even test function \(E\in C_c^\infty(-1,1)\) with \(E(0)=\int E=0\). For example, take two disjointly supported even pairs of bumps away from zero and subtract their separately normalized densities. For all sufficiently small \(\eta>0\),
\[
              A_\eta=A+\eta E
\]
is nonnegative, is compactly supported on \([-1,1]\), has mass one, and \(A_\eta(0)=4/3\). On the compact support of \(E\) the ramp autocorrelation is strictly positive.

Let \(g=\widehat W=\sqrt{\widehat A}>0\) on the real line. There is a fixed \(\kappa>0\) such that \(B(z)=\widehat E(z)/\widehat A(z)\) is analytic and decreases faster than any polynomial in \(|\Re z|\) uniformly for \(|\Im z|\le2\kappa\). Indeed the ramp transform is \(2(e^{-iz}-1+iz)/(iz)^2\), with removable value at zero, and \(\widehat A(z)=\widehat w_*(z)\widehat w_*(-z)\). On any fixed narrow strip, for large \(|\Re z|\) its modulus is bounded below by \(c(1+|\Re z|)^{-2}\), from the two linear numerator terms. On the remaining compact region choose a sufficiently thin strip by strict positivity on the real line. Integration by parts bounds \(\widehat E\) to all orders there. Reduce \(\kappa\) to be below \(\rho/3\) if necessary.

The multipliers \((1+\eta B)^{\pm1/2}-1\) use the analytic branches equal to zero after subtracting one at \(\eta=0\). They have strip bounds \(C_m\eta(1+|\Re z|)^{-m}\). Fourier inversion on shifted lines yields even real convolution kernels
\[
 f_\eta=\delta_0+k_+,\qquad f_\eta^{-1}=\delta_0+k_-,
 \qquad |k_\pm(x)|\le C\eta e^{-2\kappa|x|}.
\]
They are convolution inverses. Both have mass one because \(\widehat E(0)=0\). Define \(W_\eta=W*f_\eta\). Its square is exactly \(A_\eta\); it is even, real, mass one, and has energy \(4/3\). It has uniformly bounded weighted \(L^1\) and \(L^2\) norms with weight \(e^{\kappa|x|}\), by the ramp tail and Young's inequality. Away from a fixed central interval \(|W_\eta(x)|\le C e^{-\kappa|x|}\).

Write \(\Omega_W=K*W/2\) on the centered full line, with \(K=\delta_0+(2+g_0(s))\mathbf1_{s\ge0}ds\). Then the infinite profile \(P_\eta=\Omega_W*f_\eta^{-1}\) obeys the exact identity
\[
                  W_\eta*P_\eta=K*A/2=1\quad(s\ge0).
\]
The transforms are used only for finite kernels; the real-space associative convolutions with \(K\) are justified by its atom and bounded density, Fubini, and \(L^1,L^2\) of the windows. The equality is pointwise by continuity of \(A\) and of the window-to-profile correlation. The ideal shoulder at \(W_\eta\) for the slack identity is \(\Omega_\eta=K*W_\eta/2=\Omega_W*f_\eta\). One has
\[
                         \|P_\eta-\Omega_\eta\|_2=O(\eta).              \tag{1}
\]
For this, \(\Omega_W=\mathbf1_{[0,\infty)}+Z\) with \(Z\in L^2\), and \(Z\) is \(O(e^{-\kappa'|x|})\) away from the origin at some \(\kappa'>0\). This follows from the two ramp tails, exponential renewal remainder, and the possible \(L^2\) singularity of the atom term \(W/2\) at zero. Convolve \(Z\) with \(k_--k_+\), of \(L^1=O(\eta)\). The convolution of the step with that zero-mass difference is \(O(\eta e^{-2\kappa|x|})\) by the tail bound. This proves (1) and gives the same uniform pointwise tail control for \(P_\eta-\mathbf1_{[0,\infty)}\), possibly at a smaller fixed rate.

## Uniform feasible truncation of the deformed roots

There are fixed \(\gamma>0,\ C<\infty\) and, for all small \(\eta\) and large \(r\), bounded smooth even mass-one windows \(J=J_{\eta,r}\), supported on \([-r,r]\), with
\[
 J*J\ge0,\qquad
 \|J-W_\eta\|_2+\int (1+|x|)|J(x)-W_\eta(x)|dx \le Cp,\qquad
 p=e^{-\gamma r}.                                                       \tag{2}
\]
Here the energy has yet to be normalized. We detail the uniformity because \(W_\eta\) varies with the radius. Fix \(0<\gamma<\kappa/4\) and choose \(\gamma/\kappa<a<1/2\). In the [localized positive-shoulder proof](../../phase-nine/wt/localized-repair.md) replace the critical tail slope \(\rho\) by \(\kappa\). Choose fixed \(2\gamma<\lambda<\kappa\), a small \(0<\mu<\lambda-2\gamma\) with \((\kappa-\mu)a>\gamma\), and the remaining fixed transition constants as there. The hard core is the mass-normalized \(W_\eta\) cut at \(ar\); the added positive density is proportional to \(\exp[-\mu(\sqrt{x^2+L^2}-L)-r\phi(x/r)]\) on \([-r,r]\), of mixing mass \(p\). Its weighted first absolute moment and \(L^2\) norm are uniformly bounded. The hard-square lower bound comes from \(\|e^{\kappa|\cdot|}W_\eta\|_2=O(1)\) and \(A_\eta\ge0\). On the central band the mixed-term lower bound is uniform because
\[
       \left(\int W_\eta(x)e^{tx}dx\right)^2
                           =\int A_\eta(x)e^{tx}dx\ge1
                 \quad(|t|\le\lambda)
\]
by evenness, mass one and nonnegativity of \(A_\eta\). Continuity fixes the positive sign. All large-\(|x|\) integrals with weight \(e^{\lambda|x|}\) tend to zero uniformly by the uniform \(\kappa\)-weighted bound. The curvature and positive-square estimates in the cited proof use only these constants. Thus its all-lag comparison holds uniformly. The core cutoff costs \(o(p)\) in the two norms in (2), by \(\kappa a>\gamma\). The added component costs \(O(p)\). Finally smooth by an even compact probability kernel narrow enough for error \(p\) in both norms, by strong continuity of translations. Start one unit inside \(r\) to preserve the stated support. Smoothing preserves the nonnegative square and mass. This proves (2).

Take \(\eta=e^{-br}\) with \(0<b<\gamma/(N+1)\). Then \(rp=o(\eta^N)\). By (2), \(A_J=J*J\) differs from \(A_\eta\) in weighted \(L^1\) and uniform norm by \(O(p)\). In particular \(\|J\|_2^2=4/3+O(p)\).

## Finite covers and exact energy

Choose \(B=C_0 r\) large enough that the \(L^2\) norm of \(P_\eta-\mathbf1_{[0,\infty)}\) outside \([-B,B]\) is \(O(p)\). Clip to the indicated constants \(0,1\) and mollify the clipped shoulder with a narrow even probability density supported in \([-1,1]\), keeping its full-line \(L^2\) change at most \(p\). Such mollification is available by the step-plus-\(L^2\) decomposition. The resulting bounded profile \(P_1\) differs from \(P_\eta\) by \(O(p)\) in \(L^2\) and is constant outside \([-B-1,B+1]\). Uniformly on \(s\ge0\), the temporary cover differs from one by \(O(p)\). Indeed \(\|J\|_2\|P_1-P_\eta\|_2=O(p)\), and \((J-W_\eta)*P_\eta\) is \(O(p)\) by splitting \(P_\eta\) into the step and a uniformly bounded \(L^2\) remainder.

For \(D=B+r+2\) this cover is identically one past \(D\). Add \(C_1p\,J*\mathbf1_{[-1,D+1]}\) to the profile, calling the result \(P_2\). The additional cover is nonnegative everywhere. On \(0\le s\le D\) it is at least \(C_1p\int_{-1}^1 A_J\ge C_1p/2\). Choose \(C_1\) once to remove the entire deficit. The resulting nonnegative excess has supremum norm \(O(p)\), including at zero, and integral \(O(rp)\). The added profile has \(L^2\) norm \(O(p\sqrt r)\).

For a zero-mass density \(D_0\), its primitive has supremum norm at most \(\|D_0\|_1\), and \(L^1\) norm at most \(\int|xD_0(x)|dx\), by integrating the appropriate half-tail on each side of the origin. Applying this to \(J-W_\eta\), then bounding the atom and the integrable \(g_0\) terms by their \(L^2\) convolutions, gives \(\|K*(J-W_\eta)\|_2=O(p)\). By (1),
\[
                      \|P_2-K*J/2\|_2=O(\eta+p\sqrt r).
\]

Finally set \(c=\|J\|_2^2/(4/3)=1+O(p)\), \(V(x)=c^{-1}J(x/c)\), and \(P(x)=P_2(x/c)\). Then \(V\) has exact energy \(4/3\), and the excess cover is the preceding excess at \(s/c\), preserving its \(O(rp)\) integral and its \(O(p)\) value at the atom. The ideal shoulder changes under simultaneous dilation by \(O(|c-1|)\) in \(L^2\), since \(\|(cD_cK-K)*V\|_2\ll|c-1|\) for the measure push-forward \(D_c\). The [small-shift proof](small-shift-cost.md) gives the direct bound using \(\int s\,d|Dg_0|(s)<\infty\). Thus \(\|P-K*V/2\|_2^2=O(\eta^2+rp^2)\). The exterior first moment is \(O(p)\): the undilated square is \(O(p)\)-close in weighted \(L^1\) to \(A_\eta\), and dilating \(A_\eta\) by \(1+O(p)\) changes that norm by \(O(p)\) uniformly, from its compact support and uniform Lipschitz bound. The same estimates give
\[
           \|A_V-A\|_1=\eta\|E\|_1+O(p),\qquad
           \|A_V-A\|_\infty=\eta\|E\|_\infty+O(p).
\]

Take \(H=O(r)\) large enough to contain the compact window and the entire centered transition of \(P\) within \([-H,H]\); translating and using its two reflected copies gives an ordinary finite symmetric WT table. The exact two-shoulder slack identity now gives \(\Delta=O(T+\eta^2+rp)=O(\eta^2)\). Conversely the [normalized stability estimate of Akwei and Williams, as used in the strict-loss theorem](../../phase-nine/wt/strict-loss.md), gives \(\|A_V-A\|_1\le24\sqrt\Delta+31\Delta\) for any admissible table, whence \(\Delta\gg\eta^2\). This establishes the two-sided cost statement and \(T=O(\varepsilon^N)\).
