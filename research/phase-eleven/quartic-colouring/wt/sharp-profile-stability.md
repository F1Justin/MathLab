# The sharp one-quarter exponent for stability of the even ramp factor

Let \(A=w*\widetilde w\) for \(w(x)=2(1-x)\mathbf1_{[0,1]}(x)\), and let \(W=(\sqrt{\widehat A})^\vee\) be the canonical real even mass-one factor. Write
\[
 e_1(V)=\|V*V-A\|_1,\quad e_\infty(V)=\|V*V-A\|_\infty,\quad
 T(V)=\int_1^\infty t(V*V)(t)\,dt .
\]

**Theorem.** For each sufficiently large \(L\), there is a bounded real even mass-one window \(V_L\), of exact energy \(4/3\) and support radius \(O(\log L)\), with \(V_L*V_L\ge0\) on the whole line. It satisfies
\[
 \|V_L-W\|_2\sim \frac{4}{\sqrt{\pi L}},\qquad
 e_1(V_L)\asymp e_1(V_L)+e_\infty(V_L)\asymp T(V_L)\asymp L^{-2}.
 \tag{1}
\]
There is a deterministic symmetric table satisfying both WT covers with declared radius \(O(\log L)\) and cost excess \(\Delta=\alpha\beta-8/9\asymp L^{-2}\). Every feasible table for this same window has \(\Delta\gg L^{-2}\).

The existing estimate \(\|V-W\|_2\ll e_1(V)^{1/4}\) holds for all real even normalized windows. Equation (1) proves that the exponent \(1/4\) is optimal even for bounded compact windows with nonnegative autocorrelation and complete WT tables, and even if the error is measured by \(e_1+e_\infty\). The coefficient in (1) is the leading constant in the chosen frequency parameter. The best uniform coefficient in the inequality and the best autocorrelation decay exponent in the physical support radius are separate extremal quantities. [Existing upper bound](../../../phase-eight/wt/ramp-root.md)

## A change of Fourier sign with a small change of square

Use \(\widehat f(\xi)=\int e^{-ix\xi}f(x)\,dx\). Put \(C=\cosh L\) and
\[
 m_L(z)=\frac{C+1}{C-1}\frac{C-\cosh z}{C+\cosh z},\qquad
 W_L=(m_L\widehat W)^\vee .
\]
This is real and even on the real axis, with \(m_L(0)=1\). It approaches \(+1\) below the frequency threshold \(L\) and \(-1\) above it, with a transition of bounded width around each of \(\pm L\). More precisely, for \(z=u+iv,\ |v|\le1\), the denominator is bounded below by \(C+\cos(1)\cosh u\) in modulus, from its real part. Thus \(m_L\) is uniformly bounded in this strip and
\[
 |m_L(z)^2-1|\ll e^{-L}+e^{-||u|-L|}.
 \tag{2}
\]
The square of the unnormalized ratio minus one is \(-4C\cosh z/(C+\cosh z)^2\). The normalization changes this by \(O(e^{-L})\).

The ramp transform gives \(|\widehat A(z)|\ll (1+|u|)^{-2}\) on this strip, and the positive real square root has an analytic continuation to a neighborhood of the strip. The first branch height satisfies \(\rho>2\). In particular \(\widehat W\) is uniformly square integrable on the horizontal lines. The same holds for \(m_L\widehat W\), so \(W_L\) has bounded \(L^2\) norm with weight \(e^{|x|}\), uniformly in \(L\). The strip Fourier identity follows by first testing the contour shift on smooth test functions and then applying Plancherel. Hence \(W_L\) also lies in \(L^1\) with a uniform exponential weight at every smaller exponent. Its mass is one.

Write \(E_L=W_L*W_L-A\). By (2), \((m_L^2-1)\widehat A\) has \(L^1\) norm \(O(L^{-2})\) on both horizontal boundary lines. For instance on \(|u|\ge L/2\) use \((1+|u|)^{-2}\ll L^{-2}\) for the localized term and on the complement use \(e^{-L/2}\). Fourier inversion can be shifted to either line, since the vertical ends vanish by the uniform inverse-square bound. This yields
\[
                 |E_L(x)|\ll L^{-2}e^{-|x|}.                            \tag{3}
\]

On the real line the difference between \(m_L\) and the sharp sign function \(\sigma_L=1-2\mathbf1_{\{|\xi|>L\}}\) is bounded by the right side of (2), by the same rational formula. Its \(L^2\) norm against \(\widehat A\,d\xi\) is \(O(L^{-1})\). Also \(\widehat A(\xi)=4\xi^{-2}+O(|\xi|^{-3})\) as \(|\xi|\to\infty\). Hence
\[
 \left\|(\sigma_L\widehat W)^\vee-W\right\|_2^2
           =\frac{4}{2\pi}\int_{|\xi|>L}\widehat A(\xi)\,d\xi
           \sim\frac{16}{\pi L}.
 \tag{4}
\]
The \(O(L^{-1})\) replacement error is smaller than the norm in (4), proving the same leading constant for \(W_L\).

## Positive autocorrelation with a localized correction

Fix \(0<a<1\), for example \(a=1/4\). Take \(f=e^{-\Phi}\), with \(\Phi\) even, smooth, convex, \(a\)-Lipschitz, and with uniformly small second derivative, such that \(f(x)\asymp e^{-a|x|}\). One choice is \(\Phi(x)=a(\sqrt{x^2+b^2}-b)\) with fixed sufficiently large \(b\). There is a fixed \(c_0>0\) such that
\[
                            (W_L*f)(x)\ge c_0 f(x)                       \tag{5}
\]
for all \(x\) and all sufficiently large \(L\). To see this, the real bilateral Laplace transform of \(W_L\) on \([-a,a]\) is \(m_L(it)\int e^{tx}W(x)\,dx\). The second factor is positive and at least one, since its square is \(\int A(x)\cosh(tx)\,dx\ge1\) and it is continuous from its value one at zero. The first factor tends uniformly to one on that segment. Also the weighted \(L^1\) tails of \(W_L\), with weight \(e^{a|x|}\), are uniformly small by the strip estimate. In the integral for \((W_L*f)(x)/f(x)\), discard a sufficiently small such tail and compare \(e^{\Phi(x)-\Phi(x-t)}\) with \(e^{\Phi'(x)t}\) on the remaining fixed interval. The ratio differs from one by at most \(\exp(\|\Phi''\|_\infty t^2/2)-1\), which is uniformly small on this interval by choosing \(b\) large. The Laplace minimum then proves (5).

Choose a fixed \(K>0\) so that \(2Kc_0 f(x)-L^2|E_L(x)|\ge f(x)\) for all sufficiently large \(L\), using (3) and the lower exponential bound on \(f\). Set
\[
               J_L=\frac{W_L+K L^{-2}f}{1+K L^{-2}\int f}.
\]
The positive mixed term from (5) and the nonnegative \(f*f\) give \(J_L*J_L\ge0\) and \(J_L*J_L\gg L^{-2}\) on \([2,3]\). The \(L^1\) error with weight \(1+|x|\) and the uniform error of \(J_L*J_L-A\) are \(O(L^{-2})\), by (3), weighted Young's inequality, and Cauchy–Schwarz for the uniform norm of convolution. The adjustment from \(W_L\) in \(L^2\) is \(O(L^{-2})\), so (4) still applies.

## Bounded compact windows and both covers

For every fixed \(0<\kappa<a\), \(J_L\) has uniform \(L^2\) norm with the weight \(e^{\kappa|x|}\). The [localized compact repair](../../../phase-nine/wt/localized-repair.md), in its [uniform formulation for families of target factors](../../../phase-ten/wt/quadratic-cost.md#uniform-feasible-truncation-of-the-deformed-roots), now gives a bounded compact even mass-one \(Y_L\) with nonnegative square and
\[
     \|Y_L-J_L\|_2+\int(1+|x|)|Y_L(x)-J_L(x)|\,dx=O(L^{-3}).
 \tag{6}
\]
Here are the hypotheses of that repair for the present targets. Exponential \(L^2\) control gives all the needed weighted absolute tails at smaller exponents, including the hard-square error by Cauchy–Schwarz. The hard cutoff is normalized using the tail bound and mass one. For the positive shoulder comparison, \(\int e^{tx}J_L\) is at least one on each fixed \(|t|<\kappa\), by evenness, nonnegative square, and continuity from zero. These are the bounds used in the all-lag argument. Choose its fixed repair rate \(0<\gamma<\kappa/4\), replace the tail slope there by \(\kappa\), and take radius \(r=3\log L/\gamma+O(1)\). All parameters in the slope and curvature comparison are then independent of \(L\). The correction has both norms \(O(e^{-\gamma r})\) and the narrower hard cutoff has a smaller error. Compact mollification can be chosen to have error \(O(e^{-\gamma r})\) and preserves nonnegativity of the square. This yields (6), with radius \(O(\log L)\).

Now put \(c_L=\|Y_L\|_2^2/(4/3)=1+O(L^{-2})\) and \(V_L(x)=c_L^{-1}Y_L(x/c_L)\). The dilation makes the energy exact. It preserves the weighted \(L^1\) and uniform error orders for the square since the target \(A\) is compact and Lipschitz. The lower bound on \([2,3]\) for \(J_L*J_L\) survives on a fixed smaller interval by (6) and dilation, giving both \(e_1(V_L)\gg L^{-2}\) and \(T(V_L)\gg L^{-2}\). For the profile norm, the dilation multiplies \(\|Y_L-W\|_2\) by \(c_L^{-1/2}\) and incurs the extra error \(\|c_L^{-1}W(\cdot/c_L)-W\|_2=O(|c_L-1|)\). The last estimate follows from \(\xi\widehat W'(\xi)\in L^2\), using the explicit ramp transform and integrating the dilation derivative. It is \(o(L^{-1/2})\). This proves (1).

Apply the [moment-cost theorem](../../../phase-nine/wt/moment-cost.md) with \(2^{-q}\le L^{-2}\). It gives a compact deterministic symmetric table with both covers, declared radius \(O(\log L)\) and cost \(O(L^{-2})\). The same theorem bounds every covering table for this \(V_L\) below by \(4T(V_L)/3\).
