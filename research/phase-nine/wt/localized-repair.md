# Linear cost conversion at every window exponent below \(\rho/2\)

For each \(0<\gamma<\rho/2\) and every sufficiently large \(r\), there is a bounded real even mass-one window of exact energy \(4/3\) and support in \([-r,r]\), with \(A_V=V*V\ge0\) everywhere. For these windows,
\[
 \varepsilon=\|A_V-A\|_1+\|A_V-A\|_\infty\asymp_\gamma e^{-\gamma r},
 \qquad T=\int_1^\infty x A_V(x)\,dx\asymp_\gamma\varepsilon .
\]
A deterministic symmetric table with both WT covers attains \(\Delta=O_\gamma(e^{-\gamma r})\) with declared radius \(H=(3+\gamma/\log 2)r+O(1)\). Every admissible table for the same window costs \(\Delta\ge c_\gamma e^{-\gamma r}\). Thus the optimum over tables at this specified window is \(\Theta_\gamma(\varepsilon)\). At the same window exponent, the [flat central repair](moment-cost.md) gives examples with optimum \(\Theta_\gamma(r\varepsilon)\).

## A localized positive component

Choose \(\gamma/\rho<a<1/2,\ 2\gamma<\lambda<\rho\). Take a small \(\mu>0\) so that \((\rho-\mu)a>\gamma\) and \(\lambda-\mu>2\gamma\). Choose \(\eta,\delta>0\) with \(2a<1-\eta\) and \((\lambda-\mu)(1/2-\eta-\delta)>\gamma\). As in the [flat construction](flat-shoulder.md), take an even convex smooth \(\phi\) vanishing on \([-1/2,1/2]\), whose slope rises to \(\lambda-\mu\) by \(1/2+\delta\) and is constant thereafter. For \(L\ge1\), to be fixed independently of \(R\), put
\[
 f_L(x)=\mu(\sqrt{x^2+L^2}-L),\qquad
 \Phi_R(x)=f_L(x)+R\phi(x/R),\qquad
 U_R(x)=Z_R^{-1}e^{-\Phi_R(x)}\mathbf1_{|x|\le R}.
\]
The phase is convex, \(\|\Phi_R'\|_\infty\le\lambda\) and \(\|\Phi_R''\|_\infty\le\mu/L+\|\phi''\|_\infty/R\). For fixed \(L\), \(Z_R\) is bounded above and below away from zero for \(R\ge2\). Indeed \(f_L(x)\ge\mu(|x|-L)\) and \(\phi=0\) on the middle interval. In particular \(U_R\) has uniformly bounded \(L^2\) norm and uniformly bounded absolute first moment.

Let \(b=W\mathbf1_{[-aR,aR]}/\int_{-aR}^{aR}W\). For a suitable fixed \(L\) and all sufficiently large \(R\),
\[
 |b*U_R(x)|\le C Z_R^{-1}e^{-\Phi_R(x)}\quad (x\in\mathbb R),
 \qquad b*U_R(x)\ge c Z_R^{-1}e^{-\Phi_R(x)}
                         \quad (|x|\le(1-\eta)R).                       \tag{1}
\]
For the upper bound use the global Lipschitz constant and \(|W(t)|e^{\lambda|t|}\in L^1\). For the lower bound put \(m=\min_{|s|\le\lambda}\int W(t)e^{st}dt>0\). Choose \(T_0\) so that \(4\int_{|t|>T_0}|W(t)|e^{\lambda |t|}dt<m/4\). For \(|t|\le T_0\) and the indicated \(x\) both cutoffs are eventually absent. The relative exponential error of approximating \(\Phi_R(x)-\Phi_R(x-t)\) by \(\Phi_R'(x)t\) is bounded by \(\exp[(\mu/L+\|\phi''\|_\infty/R)T_0^2/2]-1\), in the sense of the absolute ratio error. First choose \(L\) large and then \(R\) large so that this error times \(\int |W(t)|e^{\lambda|t|}dt\) is at most \(m/4\). Together with \(\int_{-aR}^{aR}W\to1\) this proves (1).

Put \(p=e^{-\gamma R}\) and \(J=(1-p)b+pU_R\). On \(0\le y=|x|/R\le2a\) the hard-square defect is bounded by \(C e^{-\rho R(a+|y-a|)}\). Since \(f_L(Ry)\le\mu R y\) and \(\phi(y)\le(\lambda-\mu)(y-a)_+\),
\[
 \rho(a+|y-a|)-\Phi_R(Ry)/R\ \ge\ (\rho-\mu)a>\gamma.
\]
Consequently the positive mixed term dominates the possible defect everywhere in this region. Between \(2aR\) and \((1-\eta)R\) the hard square vanishes and (1) applies. For \(1-\eta\le y\le1+a\), integrating over \(|t-x/2|\le1\) gives \(U_R*U_R(x)\ge c Z_R^{-2}e^{-2\Phi_R(x/2)}\). Convexity of \(f_L\), with \(f_L(0)=0\), gives \(f_L(x)-2f_L(x/2)\ge0\). Convexity of \(\phi\) gives
\[
 \Phi_R(x)-2\Phi_R(x/2)\ge R[\phi(1-\eta)-2\phi((1-\eta)/2)]
               \ge R(\lambda-\mu)(1/2-\eta-\delta)>\gamma R .
\]
This comparison makes \(p^2 U_R*U_R\) dominate the absolute mixed term on the outer band. Beyond \((1+a)R\) only the nonnegative last term is present. Thus \(J*J\ge0\) everywhere.

## First moment, exact normalization and table cost

Let \(\|f\|_{1,w}=\int(1+|x|)|f(x)|dx\). The weight is submultiplicative, so Young's inequality holds in this norm. The tail of \(W\) gives \(\|b-W\|_{1,w}+\|b-W\|_2=o(p)\), while the corresponding norms of \(U_R\) remain bounded. Hence
\[
 \|J*J-A\|_{1,w}+\|J*J-A\|_\infty=O(p).
\]
There is also a lower bound \(J*J(x)\ge c p\) for \(2\le x\le3\) and sufficiently large \(R\). In fact \(\Phi_R\) is bounded there, the denominator in (1) stays bounded, and the hard-square defect is \(O(e^{-\rho(2aR-3)})\). This locates a positive mass of order \(p\) at bounded exterior lags.

Smooth \(J\) by an even nonnegative probability kernel of radius at most \(p\), choosing it narrow enough for an \(L^2\) change at most \(p\). The smoothed autocorrelation is the convolution of \(J*J\) with a probability kernel of radius at most \(2p\). This preserves its pointwise nonnegativity, its order-\(p\) lower bound on \([2+2p,3-2p]\), and its weighted error bound, since \(A\) is compact Lipschitz. Its uniform error obeys the same bound. The mass-preserving dilation by \(c=\|J_{\rm smoothed}\|_2^2/(4/3)=1+O(p)\) makes the energy exactly \(4/3\). A change of variable in the weighted norm and the compact Lipschitz bound on \(c^{-1}A(\cdot/c)-A\) preserve all estimates. Start at \(R=r-2\) to absorb the support change. The window \(L^1\) norms are uniformly bounded. The exterior interval lower bound and the weighted upper bound now give \(T\asymp p\) and \(\varepsilon\asymp p\). Apply the [moment-cost theorem](moment-cost.md) with \(q=\lceil\gamma r/\log 2\rceil\) to conclude.

The two families locate the source of the logarithmic factor in the placement of the exterior mass. The exact best exponent with joint optimization over windows and tables remains open.
