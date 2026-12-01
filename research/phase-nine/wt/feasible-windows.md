# Exponentially accurate windows and complete WT tables

Here \(A,W,\rho\) are the ramp autocorrelation, its canonical even root and its nearest singularity height, as in the [strict-loss theorem](strict-loss.md). Write \(\|f\|_{1,\infty}=\|f\|_1+\|f\|_\infty\). For each \(0<\gamma<2\rho/15\) and every sufficiently large \(r\), there is a bounded real even window \(V\) of mass one, actual energy \(4/3\) and support in \([-r,r]\) such that
\[
                  V*V\ge0 \text{ everywhere},\qquad
                  \|V*V-A\|_{1,\infty}=O_\gamma(e^{-\gamma r}).        \tag{1}
\]
There is a deterministic symmetric WT table with both covers exact as inequalities. One can take declared radius \(4r+1\) and actual product cost \(\Delta=\alpha\beta-8/9=O_\gamma(r e^{-\gamma r})\). Below we allow a smaller buffer as well. We prove a matching example for the *worst-case* conversion from an autocorrelation error at a fixed support radius to the cost of a table for that particular window.

## Compact windows

Begin at radius \(R\). Set \(a=1/5\) and take a fixed \(k>(1+a)/\rho\), close enough to this lower endpoint that
\[
       \gamma<\min\{\rho a-2a^2/k,\ (1-a)^2/(4k)\}.                    \tag{2}
\]
This is possible since both right-hand numbers tend to \(2\rho/15\) at the endpoint. Set
\[
 b_R=W\mathbf1_{[-aR,aR]}/\int_{-aR}^{aR}W,\qquad
 u_R(x)=Z_R^{-1}e^{-x^2/(2kR)}\mathbf1_{[-R,R]}(x),\qquad
 p=e^{-\gamma R},\quad J=(1-p)b_R+p u_R .
\]
Both profiles have mass one; \(Z_R\asymp\sqrt R\). By the phase-eight exponential tail,
\(\|b_R-W\|_1+\|b_R-W\|_2=O(e^{-\rho aR})\). Cauchy–Schwarz then gives \(b_R*b_R\ge-Ce^{-\rho aR}\); this term vanishes for \(|x|>2aR\).

On \(|x|\le(1-a)R\), the Gaussian cutoff does not intersect any of the relevant integration points except possibly a null boundary. Thus
\[
 (b_R*u_R)(x)=Z_R^{-1} e^{-x^2/(2kR)}
       \int b_R(t)e^{xt/(kR)-t^2/(2kR)}\,dt
       \ \ge\ c R^{-1/2}e^{-x^2/(2kR)} .                                \tag{3}
\]
Indeed the integral converges uniformly in \(\lambda=x/(kR)\) over the indicated compact interval to \(\int e^{\lambda t}W(t)\,dt\), by dominated convergence with the integrable majorant \(C|W(t)|e^{(1+a)|t|/k}\). This continuous real Laplace transform is strictly positive for \(|\lambda|<\rho\). Its square is \(\int A(t)e^{\lambda t}dt>0\), and its sign is positive at zero. The same absolute majorant gives the bound
\[
               |b_R*u_R(x)|\le C R^{-1/2}e^{-x^2/(2kR)}
                  \quad (|x|\le(1+a)R) .                               \tag{4}
\]
For this last upper bound discard the cutoff after taking absolute values.

In \(|x|\le2aR\), (3) and the first inequality (2) show that \(2p(1-p)b_R*u_R\) dominates the possible negative \(b_R*b_R\). Up to \((1-a)R\) the mixed term remains positive. On \((1-a)R\le |x|\le(1+a)R\), integrating \(u_R(t)u_R(x-t)\) over \(|t-x/2|\le\sqrt R\) gives
\[
                  u_R*u_R(x)\ge c R^{-1/2}e^{-x^2/(4kR)}
\]
since this interval and its reflection about \(x/2\) lie inside the cutoff. By (4) and the second inequality in (2), \(p^2 u_R*u_R\) dominates \(2p(1-p)|b_R*u_R|\) on the entire band. Beyond it only the nonnegative Gaussian square survives. Thus \(J*J\ge0\) everywhere. Moreover
\(\|J-W\|_1+\|J-W\|_2=O(p)\), hence \(\|J*J-A\|_{1,\infty}=O(p)\).

Convolve \(J\) with a smooth even nonnegative compact probability density of radius at most one, chosen sufficiently narrow that its change in both \(L^1,L^2\) is at most \(p\), by translation continuity. The smoothed square stays nonnegative by convolution, and the window is bounded. For the resulting mass-one function \(J_0\), put \(c=\|J_0\|_2^2/(4/3)=1+O(p)\) and \(V(x)=c^{-1}J_0(x/c)\). This makes actual energy \(4/3\), keeps mass one and the square nonnegative, and changes the comparison with \(A\) by \(O(p)\) in both norms since \(A\) is compact and Lipschitz. Start at \(R=r-2\) so \(c(R+1)\le r\) for large \(r\). The construction gives a uniform bound \(\|V\|_1\le M\) as well.

## From a window to a full WT pair

Let \(V\) now be any bounded real even window of mass one, actual energy \(4/3\), supported on \([-r,r]\), \(r\ge1\), with \(\|V\|_1\le M,\ A_V=V*V\ge0\), and \(\varepsilon=\|A_V-A\|_{1,\infty}\le1/2\). For every buffer \(q\ge1\) there is a deterministic symmetric table with declared radius \(H=3r+q+1\), length parameter \(\sigma=2v,\ v=2H\), and
\[
            0\le\Delta\le C_M(r+q+1)(\varepsilon+2^{-q}).              \tag{5}
\]
Thus \(q=r\) gives the claim following (1). Taking \(q=\gamma r/\log2+1\) gives a complete signed single-even WT family of normalized declared radius \(H\) with every cost exponent strictly below
\[
             \frac{2\rho/15}{3+(2\rho/15)/\log2}.
\]
This is an achievable exponent for \(\Delta\), and [the lower bound](strict-loss.md) leaves a gap to the optimum.

For the proof use the one-sided renewal measure \(K=\delta_0+\mathbf1_{[0,\infty)}(s)(2+g_0(s))\,ds\) of Akwei–Williams. Their renewal lemma gives \(1\le2+g_0\le e,\ |g_0(s)|\le C2^{-s}\). Their explicit identity \(K*A=2\) on \(s\ge0\) also follows by convolving \(A=H_*-U*H_*\) with \(K\), \(U=\mathbf1_{[0,1)}\), where \(H_*=0\) before \(-1\), \(2(1+s)^2\) on \([-1,0]\) and \(2\) afterwards.

Put the translated window \(\psi(y)=V(y-H)\) inside \([0,v]\). Both orientations coincide, and its support lies in \([H-r,H+r]\). The ideal one-sided shoulder is \(\Omega=K*\psi/2\). For every \(s\ge0\) the cover excess of this ideal shoulder is
\[
 \int\psi(y)\Omega(s+y)\,dy-1
           =\tfrac12 K*(A_V-A)(s).
\]
Its absolute value is \(O(\varepsilon)\), by the atom and the bounded density of \(K\). All integrations are justified on the compact interval of window arguments. For \(u\ge u_0=H+r+q\), the window has finished and
\[
       |\Omega(u)-1|\le C M\,2^{-(u-H-r)} .
\]
Indeed the atom has vanished and the constant density \(2\) gives precisely one after division by two. Set \(P_0(u)=\Omega(u)\) up to \(u_0\), and \(P_0(u)=1\) afterwards, for \(u\ge0\). Write \(F_0(s)=\int\psi(y)P_0(s+y)\,dy-1\). Then \(|F_0|\le D=C_M(\varepsilon+2^{-q})\) and \(F_0=0\) for \(s\ge s_0=2r+q\).

Let \(I=[-1,s_0+1]\), and use the corrected profile
\[
                   P=P_0+2D\,(\psi*\mathbf1_I).
\]
The increment is supported in \([H-r-1,H+r+s_0+1]\subset[0,v]\) by the chosen \(H\). Its contribution to the cover is exactly \(2D(A_V*\mathbf1_I)(s)\), nonnegative for all \(s\). For \(0\le s\le s_0\) this is at least \(2D\int_{-1}^1 A_V\ge D\), since \(A\) has mass one on \([-1,1]\). Thus the corrected cover is at least one for all \(s\ge0\). The profile is bounded, real and identically one past \(v\). Place it at both ends of the ordinary WT table: \(t(x)=P(x+v)\) on \([-v,0]\), \(t=1\) on \((0,\sigma-v)\), \(t(x)=P(\sigma-x)\) on \([\sigma-v,\sigma]\), and zero outside. Endpoint representatives may be paired. With window \(\psi\), these are the two covers at \(x=s,\sigma-s\) for \(0\le s\le v\), with exact central cover when relevant. The resulting table is symmetric about \((\sigma-v)/2\).

Declare the actual table surplus and actual window energy as \(\alpha,\beta\), so the budget slacks vanish. In the exact normalized slack identity, each of the two residuals is \(P-\Omega\) on the half-line; its squared norm is at most \(C_M(2^{-2q}+D^2(s_0+2))\), by the renewal tail and Young's inequality. The corrected excess cover \(F\) is bounded by \(3D\), since \(A_V\) is nonnegative of mass one, and vanishes for \(s\ge v\). Thus \(\int F\,dK=O(vD)\). The remaining term is the exterior mass weighted by \(K([0,s-1])\):
\[
     0\le\int_1^{2r} A_V(s)K([0,s-1])\,ds
                      \le (1+2er)\varepsilon .
\]
The exact identity \(\alpha-2/3=2(\|P-\Omega\|_2^2+\int F\,dK)+\int_1^\infty A_V(s)K([0,s-1])\,ds\) follows by completing the square on the two identical shoulders, as in v05. Using \(\beta=4/3\) proves (5), since \(\varepsilon+2^{-q}\) is bounded. This also shows \(\alpha>0\) as required by WT.

## Sharp worst-case table conversion

For a specified window, support and error alone must sometimes pay a factor proportional to the radius. Fix \(0<b<\gamma<2\rho/15\). Let \(V_r\) satisfy (1), and set \(p=e^{-br}\). Convolve the window with the probability measure
\[
          M_p=(1-p)\delta_0+\tfrac p2(\delta_{-r}+\delta_r).
\]
The window \(Z=V_r*M_p\) has mass one, is even, is supported on \([-2r,2r]\), and has nonnegative square \(A_Z=A_{V_r}*M_p*M_p\). Its \(\|A_Z-A\|_{1,\infty}=O(p)\) follows by Young and the total variation bound \(\|M_p*M_p-\delta_0\|_{\rm TV}\le4p\). Thus \(c=\|Z\|_2^2/(4/3)=1+O(p)\); use the energy-normalized \(\widetilde V(x)=c^{-1}Z(x/c)\). Its radius is at most \(3r\) for large \(r\), with \(\varepsilon_r=\|A_{\widetilde V}-A\|_{1,\infty}=O(p)\).

The atom of \(M_p*M_p\) at \(+r\) has mass \(p(1-p)\). The nonnegative \(A_{V_r}\) has mass \(1-o(1)\) on \([-1,1]\). Consequently \(A_{\widetilde V}\) has at least \(p(1-p)(1-o(1))\) mass on \([c(r-1),c(r+1)]\). This proves \(\varepsilon_r\asymp p\), using the \(L^1\) term alone for the lower bound. In the slack identity \(K([0,s-1])\ge s\) for \(s>1\) because the renewal density is at least one. Every covering table for this very window, including random ones, therefore has \(\Delta\ge c' r p\). Taking \(q=3r\) in (5) gives an actual feasible symmetric table with \(\Delta=O(rp)\); here \(b<\gamma<\log 2\). Thus the optimal table cost for this family satisfies
\[
                  \Delta_{\rm opt}(\widetilde V)
                    \asymp r\varepsilon_r
                    \asymp\varepsilon_r\log(1/\varepsilon_r).
\]
The infimum permits all allowed table widths and all tables for the fixed normalized window; the lower bound only uses its exterior autocorrelation, regardless of that choice. The calculation explains why a rate conversion for windows optimized jointly with their tables still requires information on the placement of the error. The relation between the best achievable cost exponent and the best nonnegative-square approximation exponent remains open.

The WT definitions, half-line calculation and cost identity are in [Akwei and Williams, v05, sections 2–4](https://doi.org/10.5281/zenodo.24326518). The rate estimates for the hard truncation are taken from the phase-eight ramp-root note.
