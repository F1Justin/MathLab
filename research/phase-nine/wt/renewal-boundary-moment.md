# Saving a logarithm in the localized table radius

For each \(0<\gamma<\rho/2\), the [localized windows](localized-repair.md) of radius \(r\) admit a complete deterministic symmetric WT table of cost \(\Theta_\gamma(e^{-\gamma r})\) with declared radius
\[
 H=(2+\gamma/\rho)r-\frac{\log r}{2\rho}+O_\gamma(1).
\]
The power \(1/2\) in this saving comes from the weighted tail of the ramp root at a zero of its bilateral Laplace transform. We prove feasibility at this radius; the least possible radius is open.

Put \(p=e^{-\gamma r}\), \(z_0=-\rho+iy\) for the nearest upper Laplace zero of the ramp, and choose fixed \(\eta>0\) smaller than the gap to the next zero line. As in the [renewal contour review](../verification/renewal-radius-review.md), the residues at \(z_0,\overline{z_0}\) are both 1. Thus for \(u\ge0\), almost everywhere,
\[
 g_0(u)=e^{z_0u}+e^{\overline{z_0}u}+g_1(u),\qquad
 |g_1(u)|\le C e^{-(\rho+\eta)u}.
\]
The bound on the compact first-step interval is absorbed in \(C\). The phase-eight estimate \(|W(u)|\le C e^{-\rho|u|}|u|^{-3/2}\) for large \(|u|\) implies absolute convergence of \(\int W(u)e^{-z_0u}du\). Its square is \(\int A(u)e^{-z_0u}du=0\), since \(A=w_* *\widetilde w_*\) and \(\widehat w_*(z_0)=0\). Fubini at the boundary is justified by the weighted absolute moment. [Ramp root and its tail](../../../../../package3/research/phase-eight/wt/ramp-root.md)

Write \(V=V_c+V_t\), where \(V_c\) is the truncated ramp core with its actual mass factor, smoothing and final dilation, and \(|V_t(u)|\le C p e^{-\nu|u|}\) for some fixed \(0<\nu<\rho\). The starting radius is \(R=r-2\) and the core is cut off at \(aR\), with fixed \(a>0\). Then
\[
 \left|\int V_c(u)e^{-z_0u}du\right|\le C r^{-1/2},\qquad
 |V_c(u)|\le C e^{-\rho|u|}(1+|u|)^{-3/2}\quad (|u|\ge C_0).       \tag{1}
\]
Indeed, cutting the exact zero moment loses at most \(C\int_{aR}^\infty v^{-3/2}dv\). The bounded mass normalization preserves this order. The actual dilation factor \(c=1+O(p)\) changes the moment before dilation to the transform evaluated at \(c z_0\). On \(|u|\le aR\), the difference of the weights is bounded by \(C p |u|e^{\rho|u|}e^{Cpr}\), so its effect is \(O(p\sqrt r)\). The smoothing kernel has radius at most one and mass one, and its transform at \(c z_0\) is bounded independently of \(r\). For the pointwise bound use the ramp tail at arguments \(u/c+O(1)\); their bounded offset and \(|u|(1-1/c)=O(pr)\) on the final support preserve the exponent \(\rho\). The same estimates give a uniform \(\int |V_c(u)|e^{\rho|u|}du\).

The translated shoulder obeys
\[
 \Omega(H+s)-1=\tfrac12V(s)-\int_s^\infty V(t)dt
             +\tfrac12\int_{-\infty}^s g_0(s-t)V(t)dt.
\]
One nearest-pole contribution from the core is \(e^{z_0s}\int_{-\infty}^s e^{-z_0t}V_c(t)dt\). Using the full moment (1) and the omitted positive tail bounds it in absolute value by \(C e^{-\rho s}(r^{-1/2}+(1+s)^{-1/2})\). The conjugate contribution has the same bound. For the \(g_1\) convolution split at \(t=s/2\). The lower part is bounded by \(C e^{-\rho s}e^{-\eta s/2}\int e^{\rho t}|V_c(t)|dt\). On the upper part (1) gives \(C e^{-\rho s}(1+s)^{-3/2}\int_{s/2}^s e^{-\eta(s-t)}dt\) for all sufficiently large \(s\). The atom and the primitive of the core also satisfy \(O(e^{-\rho s}(1+s)^{-3/2})\). Each contribution involving \(V_t\) costs \(O(p e^{-\nu s})\) by convolution with \(e^{-\rho u}\mathbf1_{u\ge0}\). Altogether,
\[
 |\Omega(H+s)-1|\le C e^{-\rho s}\big[r^{-1/2}+(1+s)^{-1/2}\big]
                       +Cp e^{-\nu s}\qquad(s\ge C_0).
\]
Take \(b=\lceil(\gamma r-\tfrac12\log r)/\rho\rceil\). Since \(b\asymp_\gamma r\), the right side for \(s\ge b\) is at most \(Cp e^{-\nu(s-b)}\). The [finite table construction](renewal-radius.md) therefore applies with this \(b\), \(s_0=b+r\) and \(H=2r+b+1\). The upper cost is \(O(p)\), and every table for this window still has cost at least \(4T/3\gg p\).
