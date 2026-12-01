# Prescribing the tail moment and attaining its joint cost bound

Write \(A\) for the ramp autocorrelation. Given a compact admissible even window \(V\), put \(B=V*V\), \(\varepsilon=\|B-A\|_1+\|B-A\|_\infty\), \(T=\int_1^\infty xB(x)\,dx\), and let \(D(V)\) be the infimum of \(\Delta\) over all covering tables for this window.

**Theorem.** Fix \(N>2\). Uniformly for small \(\eta>0\) and
\[
             \eta^N\le \tau\le \eta\log(1/\eta)
\]
there is a bounded even finite window of mass one, energy \(4/3\), and nonnegative autocorrelation, such that
\[
    \|B-A\|_1\asymp\varepsilon\asymp\eta,\qquad
    T\asymp\tau,\qquad D(V)\asymp\eta^2+\tau .
\]
A deterministic symmetric table of declared radius \(O_N(\log(1/\eta))\) realizes the upper bound. In particular every power \(\varepsilon^\sigma\) with \(1\le\sigma\le2\) occurs as the optimal table cost for a family of prescribed windows. With logarithmic radius, the upper endpoint for \(T\) has the largest possible order since \(T\le2r\|B-A\|_1\). For every window the two separate lower bounds are the moment bound and normalized stability, which give \(D(V)\gg T+\|B-A\|_1^2\) in the small-error regime. The constructed windows attain both bounds simultaneously up to constants. [Moment identity](../../phase-nine/wt/moment-cost.md) · [Normalized stability inequality](../../phase-nine/wt/strict-loss.md)

Allowing the radius to depend on both targets gives the simultaneous exact prescription \(\|B-A\|_1+\|B-A\|_\infty=\eta,\ T=\tau\) for every finite \(\tau>0\). The optimal cost over all windows and tables is \(\Theta(\eta^2+\tau)\), and the sharp radius order is \(\log(1/\eta)+\log^+(1/\tau)+\tau/\eta\). The proof separates the support lengths of the original \(O(p)\) and added \(O(\theta^2)\) excess. A simple zero of the ramp Fourier transform forces the \(\log^+(1/\tau)\) contribution. A second-difference estimate for autocorrelations gives stability in the uniform norm for all admissible tables. A localized Fourier test gives \(\limsup(-\log T)/R\le\rho\) whenever the interior error vanishes, and \(\Delta\gtrsim R^{-1/2}e^{-\rho R}\) for every normalized complete table. [Exact prescription and optimal-radius theorem](prescribed-tail-radius.md) · [Full-norm cost lower bound](uniform-cost-stability.md) · [Fourier-zero moment bound](complex-zero-moment.md) · [Localized Fourier test](band-limited-moment.md) · [Independent checking of the moving translate](../verification/prescribed-tail-cost-review.md)

**Construction.** Use the interior deformation \(A_\eta=A+\eta E\) and the corresponding unnormalized finite window \(J\) and repaired shoulder \(P_0\) from the quadratic construction. Take \(r=C_N\log(1/\eta)\) large enough that \(rp=o(\eta^N)\), where \(p=e^{-\gamma r}\). Set \(B_0=J*J\). We use the following estimates at the stage just before the final energy dilation. [Construction and estimates](quadratic-cost.md)

\[
 \begin{gathered}
  B_0\ge0,\quad \textstyle\int B_0=1,\quad \|J\|_1+\|J\|_2=O(1),\qquad
  \|B_0-A_\eta\|_\infty+\int(1+|x|)|B_0-A_\eta|(x)\,dx=O(p),\\
  J*P_0=1+F_0\quad (s\ge0),\qquad 0\le F_0\le Cp,\qquad
  \|P_0-K*J/2\|_2=O(\eta+p\sqrt r).
 \end{gathered}
\]

The shoulder equals the corresponding constant outside a transition interval of length \(O(r)\). On the entire line \(J*P_0\) is bounded since \(K*B_0/2\) is bounded by the atom and bounded density of \(K\), and convolution of the \(L^2\) shoulder error with \(J\) is bounded. Also \(K*J/2\) differs from the step \(\mathbf1_{[0,\infty)}\) by a uniformly bounded \(L^2\) function. This follows from the decomposition of the infinite shoulder and the weighted \(L^1\) and \(L^2\) approximation of its root, by the primitive estimate in the same proof.

Choose a sufficiently small fixed \(c_0>0\) and set
\[
  h=\max(3,\tau/(c_0\eta)),\qquad \theta=\tau/h,\qquad
  L=(\delta_{-h}+\delta_h)/2-\delta_0,quad f=\delta_0+\theta L .
\]
Thus \(\theta\le c_0\eta\), \(h=O(r)\), and \(f\) is an even probability measure. Put \(Y=J*f\). Its square \(B_Y=B_0*f*f\) is nonnegative. Set \(c=B_Y(0)/(4/3)=1+O(p+\theta)\) and \(V(x)=c^{-1}Y(x/c)\). This gives the required mass and energy. The total variation of \(f*f-\delta_0\) is \(O(\theta)\); Young's inequality and the uniform Lipschitz, compact support bounds for \(A_\eta\) give
\[
    \|B-A_\eta\|_1+\|B-A_\eta\|_\infty\le C(p+\theta).
\]
Taking \(c_0\) with \(C c_0<\|E\|_1/2\) yields the two-sided error bounds.

The atom of \(f*f\) at \(+h\) has mass \(\theta(1-\theta)\). After dilation its translate of \([-1,1]\) lies above one and its coordinate is bounded below by a fixed positive multiple of \(h\). Since \(\int_{-1}^1 B_0\ge1-O(p)\), this contributes at least \(c_1\theta h\) to \(T\). For the upper bound the shifted atoms of \(f*f\) have total mass \(O(\theta)\), shifts of at most \(2h\), and \(B_0\) has bounded absolute first moment. The unshifted atom costs \(O(p+|c-1|)\) past one, by the weighted bound and the support and boundedness of \(A_\eta\). Thus \(T\asymp\theta h=\tau\).

**Covers and slack.** Set \(G=\delta_0-\theta L\), \(P_1=P_0*G\). Then \(f*G=\delta_0-\theta^2L*L\), and \(Y*P_1\) differs uniformly from \(J*P_0\) by \(O(\theta^2)\). Both are one to the right of a common \(D=O(r+h)\). Add \(C_1\theta^2Y*\mathbf1_{[-1,D+1]}\) to \(P_1\) to obtain \(P_2\). The cover increment is nonnegative everywhere and on \([0,D]\) it is at least \(C_1\theta^2\int_{-1}^1B_Y\ge C_1\theta^2/2\). The resulting nonnegative excess has integral \(O(r(p+\theta^2))\) on the required half-line and is \(O(p+\theta^2)\) at zero. Its added support has length \(O(r)\).

The step convolved with \(L\) has \(L^2\) norm at most \(\sqrt{2h}\). The remaining \(L^2\) part of \(K*J/2\) costs a constant. Since \(G-f=-2\theta L\), Young's inequality gives
\[
 \|P_2-K*Y/2\|_2
      \ll \eta+p\sqrt r+\theta\sqrt{1+h}+\theta^2\sqrt r .
\]
Use the shoulder \(P_2(\cdot/c)\) with \(V\). Its excess is the preceding excess at \(s/c\); its ideal shoulder changes by \(O(|1-c|)\) in \(L^2\) by the renewal-density dilation estimate. Both covers follow by placing the shoulder and its reflection within the declared radius. The exact slack identity bounds the cost by a constant times the exterior moment, the two squared residuals and the integrated excess including its atom. Since \(r\theta=O(\eta\log(1/\eta))\), \(r\theta^2=O(\theta h)\), and \(rp=o(\tau)\), the cost is \(O(\eta^2+\tau)\). The two lower bounds in the theorem apply to every table for this \(V\). [Dilation bound](small-shift-cost.md) · [Slack identity](../../phase-nine/wt/feasible-windows.md)
