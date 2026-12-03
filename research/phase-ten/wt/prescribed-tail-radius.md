# Exact exterior moment at the optimal radius order

For every sufficiently small \(\eta>0\) and **every finite \(\tau>0\)** there exists an even bounded mass-one window of exact energy \(4/3\) and nonnegative autocorrelation \(B\), with a deterministic symmetric full WT table, such that
\[
 \|B-A\|_1\asymp \|B-A\|_1+\|B-A\|_\infty\asymp\eta,\qquad
 \int_1^\infty xB(x)\,dx=\tau,\qquad D(V)\asymp\eta^2+\tau .
\]
The realized table cost also has this order. In fact the infimum over **all windows and tables** with prescribed \(\|B-A\|_1+\|B-A\|_\infty=\eta\) and \(T=\tau\) is \(\Theta(\eta^2+\tau)\), by the [uniform- and integral-norm cost lower bound](uniform-cost-stability.md) and the exact construction below. Write \(\log^+s=\max(0,\log s)\). Its declared radius satisfies
\[
               H=O\!\left(\log(1/\eta)+\log^+(1/\tau)+\tau/\eta\right).
\]
Conversely every such window with error at most \(C\eta\) has support radius
\(\Omega_C(\log(1/\eta)+\log^+(1/\tau)+\tau/\eta)\). All implied constants are independent of the targets. When \(\tau\ge\eta^N\) for fixed \(N\), the middle term is absorbed in the first one. The individual numbers \(\|B-A\|_1+\|B-A\|_\infty\) and \(T\) can both be prescribed exactly, as shown below.

For the small-moment contribution, all sufficiently accurate feasible windows satisfy the quantitative radius lower bound \(R\ge\log(1/\tau)/(\rho-d)\) at large radii for some fixed \(d>0\). [Nonnegative-square exterior obstruction](strict-exterior-loss.md)

Use the [prescribed-window construction](prescribed-tail-cost.md) with \(r=C(\log(1/\eta)+\log^+(1/\tau))\), where \(C\gamma\ge4\). Then \(p=e^{-\gamma r}\le\eta^4\min(1,\tau)^4\), so \(rp=o(\min(\eta^2,\tau))\) uniformly as \(\eta\to0\). In fact \(z^3\log(1/z)\) is bounded for \(0<z\le1\). Take
\[
 h=\max(3,3\tau/(c_0\eta)),\qquad 0\le\theta\le3\tau/h\le c_0\eta.
\]
The radius of \(Y=J*f\) is at most \(r+h\). Neither the energy dilation \(c=1+O(p+\theta)\) nor the perturbation of the unweighted autocorrelation norms depends on \(h\). With \(c_0\) fixed sufficiently small the nonzero interior error is of order \(\eta\), throughout this interval of \(\theta\). At its upper endpoint the \(+h\) atom alone contributes at least \(\theta h/2=3\tau/2\) to the post-dilation moment. At zero the moment is \(O(p)<\tau\). Continuity provides \(\theta\) giving exactly \(\tau\), with \(h\theta\le3\tau\). The [independent review](../verification/prescribed-tail-cost-review.md) gives the moving-cut integral and explicit uniform lower bound behind this interpolation.

Only the longitudinal cover estimate needs further localization for \(h\gg r\). Write \(F_0=J*P_0-1\) on \(s\ge0\), where \(F_0\ge0\), \(\|F_0\|_1=O(rp)\), \(\|F_0\|_\infty=O(p)\). Before the second repair the new excess on this half-line is
\[
            F_0-\theta^2(J*P_0)*L_h*L_h .
\]
The second term is \(O(\theta^2)\) everywhere since \(J*P_0\) is bounded on the full line, and vanishes for \(s>D_0+2h\), where \(D_0=O(r)\) is the old right-hand cutoff. Indeed \(J*P_0=1\) past \(D_0\) and \(L_h*L_h\) has mass zero and support in \([-2h,2h]\). Only this \(O(\theta^2)\) term needs covering. The same nonnegative localized repair as in the construction has supremum \(O(\theta^2)\) and support on the half-line of length \(O(r+h)\). The new excess has nonnegative sign, integral \(O(rp+(r+h)\theta^2)\), and value \(O(p+\theta^2)\) at the atom. Energy dilation changes these estimates by a uniform constant.

The added profile has \(L^2\) norm \(O(\theta^2\sqrt{r+h})\). The translated step error has squared norm \(O(\theta^2h)\); the remaining shoulder norm and dilation remain as in the construction. We have \(\theta\le\min(c_0\eta,\tau)\). If \(\tau\ge\eta\), then \(\log^+(1/\tau)\le\log(1/\eta)\). If \(\tau<\eta\), then \(\theta\log(1/\tau)\le \tau\log(1/\tau)\le\eta\log(1/\eta)\) for small \(\eta\). Hence \(r\theta=o(1)\) uniformly for all \(\tau>0\), while \(h\theta\le3\tau\). Consequently
\[
 (r+h)\theta^2=(r\theta)\theta+h\theta^2=O(\tau)
\]
using \(h\ge3\) and \(\theta\le1\). Also \(rp=o(\tau)\). The two squared residuals and the integrated excess therefore cost \(O(\eta^2+\tau)\). Both shoulders and the compact window fit inside radius \(O(r+h)\). The exact slack bounds \(D(V)\gg T+\|B-A\|_1^2\) give the matching lower cost even for large \(\tau\), since the moment term is unconditional and the normalized \(L^1\)-stability implication is uniform for error \(O(\eta)\).

Finally a window of support radius \(R\) has \(T\le2R\|B-A\|_1\), because \(A=0\) above one and \(B=0\) above \(2R\). The [phase-eight relaxed lower bound](https://github.com/F1Justin/MathLab/blob/48457ced4426d5b3e2db0fe31da29bab92d1e0c2/research/phase-eight/wt/ramp-root.md) gives \(\|B-A\|_{1,\infty}\ge c e^{-\rho R}R^{-3/2}\) for sufficiently large \(R\). Bounded \(R\) cannot yield vanishing error, by monotonicity of the relaxed infimum and the positive lower bound at any fixed larger radius. Taking logarithms yields \(R\gg\log(1/\eta)\). In addition, the [simple Fourier-zero moment bound](complex-zero-moment.md) gives \(T\ge c'e^{-(2\rho+C'\eta)R}\) since the interior error is at most \(C\eta\). Thus \(R\gg\log^+(1/\tau)\) when this logarithm is large. Together with \(R\gg\tau/\eta\), the three lower bounds give the claimed order.

**Both numerical targets can be exact.** Given error \(\varepsilon>0\) and any \(\tau>0\), put \(e=\|E\|_1+\|E\|_\infty>0\). Fix \(r=C(\log(1/\varepsilon)+\log^+(1/\tau))\), \(h=\max(3,3\tau/(c_0\varepsilon))\), and let the interior deformation coefficient \(u\) range over \([\varepsilon/(2e),2\varepsilon/e]\), independently of \(0\le\theta\le3\tau/h\). For this fixed rectangle choose one smoothing kernel for the starting windows. Indeed \(W_u=W*f_u\) is continuous in \(u\) in weighted \(L^1\) and \(L^2\) by the uniform strip estimates for \(\widehat f_u\) and their \(u\)-derivative. The subsequent fixed-radius cut, mass normalization and addition of the fixed positive component preserve continuity. This compact family admits uniform approximation by a single compact mollifier in the same two norms. The resulting normalized autocorrelations vary continuously in \(L^1\) and \(L^\infty\), by Young's inequality and continuity of dilation on \(L^1\) and on continuous compactly supported functions. The first moment beyond one is also continuous, since for this fixed rectangle all dilated supports lie in a common finite interval.

Uniformly on the rectangle the sum of the two error norms differs from \(ue\) by at most \(C(p+\theta)\). By decreasing \(c_0\), this error is strictly less than \(\varepsilon/4\) and less than \(\varepsilon\|E\|_1/(4e)\). The opposite \(u\)-faces therefore bracket the target \(\varepsilon\), and the two \(\theta\)-faces bracket \(\tau\) as above. The rectangle intermediate value theorem gives a simultaneous zero of the two target differences. For example, subtract that pair of continuous differences from the two coordinates and project each coordinate onto its allowed interval. A Brouwer fixed point lies off every boundary face by the strict signs, so both differences vanish. At that point \(\|B-A\|_1\ge\varepsilon\|E\|_1/(4e)\), \(\|B-A\|_1+\|B-A\|_\infty=\varepsilon\) and \(T=\tau\). The same slack and radius bounds apply with \(\varepsilon\) in place of \(\eta\).
