# A shorter declared radius for the localized WT tables

Write \(\rho\) for the singularity height of the even square root of the ramp autocorrelation. For each \(0<\gamma<\rho/2\), \(\gamma<\lambda<\rho\), and every sufficiently large window radius \(r\), the [localized windows](localized-repair.md) admit complete deterministic symmetric WT tables with
\[
 H=(2+\gamma/\lambda)r+O(1),\qquad
 \Delta=\Theta_\gamma(e^{-\gamma r}).
\]
The constants in the upper bound may also depend on \(\lambda\). In particular every cost exponent strictly smaller than \(\rho/5\) is attainable when cost is measured in the **declared** radius \(H\).

## The renewal density and the ramp have the same first singularity line

Let \(U=\mathbf1_{[0,1]}\), \(U^{*0}=\delta_0\), and \(K=\sum_{k\ge0}U^{*k}\). Its density for \(s>0\) has the form \(2+g_0(s)\). For every fixed \(0<\lambda<\rho\),
\[
                         |g_0(s)|\le C_\lambda e^{-\lambda s}             \tag{1}
\]
almost everywhere. To see this, use the Laplace convention \(e^{-zs}\). Then \(\widehat U(z)=(1-e^{-z})/z\) and \(1-\widehat U(z)=z\widehat w_*(z)/2\), where \(w_*(s)=2(1-s)\mathbf1_{[0,1]}(s)\). The latter identity holds with the removable values at zero. The phase-eight ramp zero bound implies that \(1-\widehat U\) has no zero in \(-\lambda\le\Re z\le1\) except the simple zero at zero, of slope \(1/2\).

Remove the atom and the first renewal step. The transform of \(K-\delta_0-U\) is \(Q=\widehat U^2/(1-\widehat U)\). In the strip just specified \(Q=O_\lambda((1+|\Im z|)^{-2})\) for large \(|\Im z|\), and the residue at zero equals 2. Absolute inversion on \(\Re z=1\) and contour displacement to \(\Re z=-\lambda\) therefore give its density as \(2+O_\lambda(e^{-\lambda s})\) for \(s>0\). The compact first step only changes the constant in (1). This argument uses the actual renewal spectrum.

## Cutting inside the translated window

Use the construction and notation of the [moment-cost theorem](moment-cost.md). The localized construction has the additional envelope
\[
 |V(y)| \le |V_{\rm core}(y)|+|V_{\rm tail}(y)|,\qquad
 \int |V_{\rm core}(y)|e^{\lambda |y|}\,dy\le C,\qquad
 |V_{\rm tail}(y)|\le C p\,e^{-\nu |y|},                                 \tag{2}
\]
for some fixed \(0<\nu<\lambda,\ p=e^{-\gamma r}\). Indeed \(b\) is a truncation of \(W\), and \(\int |W|e^{\lambda'|\cdot|}<\infty\) for each \(\lambda<\lambda'<\rho\). Smoothing at radius at most one and the dilation by \(1+O(p)\) preserve the bound at \(\lambda\). For \(U_R\) use \(f_L(y)\ge\mu(|y|-L)\), choosing \(\nu<\min(\mu,\lambda)/2\). The same smoothed core satisfies \(\sup_{y\ge1}|V_{\rm core}(y)|e^{\lambda y}\le C_\lambda\) for \(y\ge2\) and large \(r\), from the pointwise tail bound for \(W\); it suffices here to use \(y\) above any fixed large constant.

Place \(\psi(y)=V(y-H)\) and \(\Omega=K*\psi/2\). Zero mass of \(V-\delta_0\) in the constant-density term yields, for positive \(s\),
\[
 \Omega(H+s)-1
     =\tfrac12 V(s)-\int_s^\infty V(y)dy
       +\tfrac12\int_{-\infty}^s g_0(s-y)V(y)dy .
\]
By (1)–(2), for \(s\) above a fixed constant the absolute value is bounded by \(C(e^{-\lambda s}+p e^{-\nu s})\). In particular for \(b=\lceil\gamma r/\lambda\rceil\) and \(s\ge b\) this is at most \(C p\, e^{-\nu(s-b)}\). Cut \(\Omega\) to the constant 1 after \(u_0=H+b\). The discarded profile and its envelope over all translates by at most one now have \(L^1\) and supremum norms \(O(p)\). Since the original translated window has support in \([H-r,H+r]\), the clipped cover equals one for \(s\ge s_0=b+r\).

In the [moment-cost correction](moment-cost.md) replace \(u_0,s_0\) by these new values and use the just-proved exponential majorant for the cutoff. Take \(I=[-1,s_0+1]\). The corrected cover again adds \(2A_V*G\), with \(\|G\|_1+\|G\|_\infty=O(p)\) because \(T+\varepsilon=O(p)\). The entire added profile fits in \([0,2H]\) when \(H=2r+b+1\): its upper endpoint is \(H+r+s_0+1=2H\). The two covers and the exact slack identity now give \(\Delta=O(p)\), and \(\Delta\ge4T/3\gg p\) gives the reverse bound. Taking \(\gamma\uparrow\rho/2,\lambda\uparrow\rho\) yields the claimed declared-radius exponent. The optimum over all choices of windows and tables is open.
