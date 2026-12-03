# Independent review of the joint WT moment and cost

I checked the [two-parameter construction](../wt/prescribed-tail-cost.md) against the [uniformly repaired starting windows](../wt/quadratic-cost.md) and the [complete-table slack identity](../../phase-nine/wt/feasible-windows.md). The estimates hold uniformly for \(\eta^N\le\tau\le\eta\log(1/\eta)\), with \(N>2\) fixed. The exterior first moment can also be set **equal to \(\tau\)**.

For fixed \(J\) let \(B_0=J*J\) and \(f=(1-\theta)\delta_0+\theta(\delta_{-h}+\delta_h)/2\). The translated atoms of \(f*f\) have total mass \(O(\theta)\), while the individual \(+h\) atom has mass \(\theta(1-\theta)\). The mass of \(B_0\) on \([-1,1]\) is \(1-O(p)\). The energy dilation \(c= (B_0*f*f)(0)/(4/3)\) is \(1+O(p+\theta)\) uniformly in \(h\), and preserves nonnegativity and total autocorrelation mass. For \(h\ge3\) and small enough \(\eta\), the dilated \(+h\) translate of that central interval lies beyond 1. Its first moment is at least
\[
 c(h-1)\theta(1-\theta)[1-O(p)]\ge \tfrac12 h\theta .
\]
The unshifted atom contributes \(O(p+|c-1|)\) there, by weighted \(L^1\) comparison with the uniformly bounded \(A_\eta\) supported on \([-1,1]\). Every translated atom contributes at most its mass times \(O(1+h)\). Thus \(T\le C(p+h\theta)\). In the unweighted error estimate the translates cost only \(O(\theta)\) in \(L^1\) and \(L^\infty\), independently of \(h\). Taking \(c_0\) small keeps the nonzero interior term \(\eta E\) larger than the perturbation.

The approximate inverse \(G=\delta_0-\theta L_h\) satisfies \(f*G=\delta_0-\theta^2 L_h*L_h\), where \(L_h=(\delta_{-h}+\delta_h)/2-\delta_0\) has mass zero and total variation at most 2. The original cover is bounded on the entire line. Therefore the cover defect changes by \(O(\theta^2)\), including at arguments whose translate crosses the original half-line endpoint. If the old cover is one beyond \(D_0\), this difference vanishes beyond \(D_0+2h\). The correction with \(B_Y*\mathbf1_{[-1,D+1]}\) is nonnegative everywhere and bounded below on \([0,D]\) by \(\int_{-1}^1 B_Y\ge1/2\). Its support and the previous defect on the covering half-line have combined length \(O(r+h)=O(r)\). Consequently the renewal overshoot is \(O(r(p+\theta^2))\), with an additional \(O(p+\theta^2)\) allowed at the zero atom.

For the step \(H=\mathbf1_{[0,\infty)}\), the function \(H*L_h\) has values \(\pm1/2\) on the two adjacent intervals of length \(h\), so \(\|H*L_h\|_2^2=h/2\). The remaining \(L^2\) component of the ideal original shoulder incurs \(O(\theta)\) under \(G-f\). The repair contributes \(O(\theta^2\sqrt r)\) by Young's inequality. Together with the initial shoulder error and energy dilation, the squared residual is bounded by \(O(\eta^2+r p^2+\theta^2(1+h)+r\theta^4+(p+\theta)^2)\). Since \(r\theta=o(1)\), \(\theta\le c_0\eta\), \(h\ge3\) and \(rp=o(\eta^N)\), the squared residual, the cover overshoot and the exterior term sum to \(O(\eta^2+\tau)\). The moment lower bound and normalized stability give the matching estimate for the infimum over all tables.

For the exact moment choose \(h=\max(3,3\tau/(c_0\eta))\) and, keeping \(J,h\) fixed, vary \(\theta\) in \([0,3\tau/h]\). Every preceding upper estimate and the lower \(L^1\) error bound is uniform there. At zero, \(T(0)=O(p)<\tau\). At the upper endpoint, \(T\ge h\theta/2=3\tau/2\). For fixed \(\eta,\tau\), \(B_0*f*f\) is a finite mixture with polynomially varying weights, and \(c\) is continuous and positive. In the undilated variable,
\[
              T(\theta)=c(\theta)\int_{1/c(\theta)}^\infty
                                  u\,(B_0*f*f)(u)\,du .
\]
Each component is an integrable compactly supported density, so this expression is continuous even when the lower endpoint moves across a support edge. A value of \(\theta\) with \(T(\theta)=\tau\) follows. It satisfies \(h\theta\le3\tau\), preserving the upper slack bound without any monotonicity assumption on \(T\). The independent review used analytic inequalities and the recorded earlier hypotheses.

Keeping the original excess integral \(O(rp)\) on its original support also permits \(h\gg r\). The resulting cost and radius estimates for unbounded targets are given in the [exact-moment radius corollary](../wt/prescribed-tail-radius.md).
