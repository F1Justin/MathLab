# A feasible endpoint rate at half the ramp singularity height

Let \(W\) be the real even canonical window of mass one for the ramp autocorrelation \(A=W*W\), and let \(\rho\) be the height of its first singularity. For all sufficiently large window radii \(r\) there is a bounded real even window \(V\), supported on \([-r,r]\), with mass one, energy \(4/3\), and \(A_V=V*V\ge0\) everywhere, such that
\[
 \varepsilon=\|A_V-A\|_1+\|A_V-A\|_\infty\asymp r e^{-\rho r/2},
 \qquad T=\int_1^\infty x A_V(x)\,dx\asymp r^2e^{-\rho r/2}.
\]
A deterministic symmetric table satisfies both covers with \(\Delta=O(r^2e^{-\rho r/2})\), and every table for this specified window has \(\Delta\gg r^2e^{-\rho r/2}\). One can take declared radius \(H=3r+\rho r/(2\log2)+O(1)\) by the earlier finite-table theorem. The prescribed rate is a polynomial times the endpoint exponential. It answers the lack of uniform constants when approaching \(\rho/2\) in the [fixed-exponent construction](../../phase-nine/wt/flat-shoulder.md). The optimal polynomial and exponential rate over all feasible windows remain open.

## The two boundary layers have fixed width

Take large \(R\), \(a=R/2\), and \(b=W\mathbf1_{[-a,a]}/\int_{-a}^aW\). The phase-eight tail is \(O(e^{-\rho|x|}(1+|x|)^{-3/2})\) at infinity. In particular \(e^{\rho|\cdot|}W\) is in both \(L^1\) and \(L^2\). Its real Laplace transform \(M(s)\) is positive on the *closed* interval \([-\rho,\rho]\): \(M(s)^2=\int e^{st} A(t)dt>0\), by absolute convergence and the compact support of \(A\); continuity and \(M(0)=1\) fix its sign. Write \(m=\min_{|s|\le\rho}M(s)>0\).

Choose a fixed large transition width \(L\) and an even convex \(C^2\) phase \(\Phi_R\) that vanishes for \(|x|\le a\), has slope \(\rho\) on \(x\ge a+L\), slope bounded in absolute value by \(\rho\), and curvature bounded by \(C\rho/L\). Such a phase comes from integrating a smooth monotone derivative. It satisfies
\[
 \rho(|x|-a)_+-\rho L\le\Phi_R(x)\le\rho(|x|-a)_+.
\]
Let \(U=e^{-\Phi_R}\mathbf1_{[-R,R]}/Z\), so \(R\le Z\le2R\). By the Lipschitz bound, for every \(x\),
\[
 |b*U(x)|\le C Z^{-1}e^{-\Phi_R(x)}.
\]
Moreover there is a fixed \(T_0\) such that
\[
 b*U(x)\ge c Z^{-1}e^{-\Phi_R(x)}\quad(|x|\le R-T_0).
\]
Indeed choose \(T_0\) sufficiently large that \(4\int_{|t|>T_0}|W(t)|e^{\rho|t|}dt<m/4\). For \(|t|\le T_0\) both cutoffs are then inactive, and Taylor's estimate compares \(e^{\Phi_R(x)-\Phi_R(x-t)}\) to \(e^{\Phi'_R(x)t}\) with multiplicative error at most \(e^{C\rho T_0^2/L}-1\). Choose \(L\) large after \(T_0\). The resulting integrated error is less than \(m/4\); the cutoff mass tends to one. All constants are independent of \(R\).

Set \(p=K R e^{-\rho R/2}\), with \(K\) a sufficiently large fixed constant, and \(J=(1-p)b+pU\). For \(0\le x\le2a\) the weighted \(L^2\) estimate gives
\[
 b*b(x)\ge-C e^{-\rho(a+|x-a|)} .
\]
For \(x\le a\), the integrand removed from the exact nonnegative square has \(|t|+|x-t|\ge2a-x\). For \(x\ge a\) the integrand kept has \(|t|+|x-t|\ge x\). Thus on \([0,R-T_0]\) the positive mixed term cancels any deficit once \(K\) is large, using \(\Phi_R(x)\le \rho(x-a)_+\).

On \(R-T_0\le x\le R+a\), integration over \(|t-x/2|\le1\) stays inside both cutoffs and gives \(U*U(x)\ge c Z^{-2}e^{-2\Phi_R(x/2)}\). The function \(\Phi_R(x)-2\Phi_R(x/2)\) is nondecreasing for \(x\ge0\), and its value at \(R-T_0\) is at least \(\rho(a-T_0-L)\). Hence \(p^2U*U\) exceeds twice the absolute mixed term there after a further fixed increase in \(K\). On \([R-T_0,R]\), \(\Phi_R(x/2)=0\); the remaining half of the positive square is \(\gg K^2e^{-\rho R}\), dominating \(C e^{-\rho(R-T_0)}\). For \(x>R\) the core square vanishes. Once \(x>R+a\), only the positive square is present. Symmetry gives \(J*J\ge0\) on the line.

## Norms and complete cost

Young's inequality and Cauchy–Schwarz give \(\|J*J-A\|_1+\|J*J-A\|_\infty=O(p)\), since \(\|b-W\|_1+\|b-W\|_2=o(p)\) and \(U\) has uniformly bounded norms. On \(R/4\le x\le R/3\) the mixed term is \(\gg p/R\), whereas the negative lower bound on \(b*b\) is \(O(e^{-2\rho R/3})\). Thus this interval alone contributes mass \(\gg p\) and exterior first moment \(\gg Rp\). The upper bounds follow from support and the norm estimates.

Smooth by an even compact probability kernel with radius at most \(p\), narrow enough to change the window by at most \(p\) in \(L^2\). The mass-preserving dilation with factor \(1+O(p)\) restores energy \(4/3\). These operations preserve nonnegative autocorrelation and the interior portion of the preceding macroscopic mass bound, as in the [normalization proof](../../phase-nine/wt/localized-repair.md); compact Lipschitz regularity of \(A\) preserves the two error norms. Starting at \(R=r-2\) absorbs the change in support. The [first-moment cost theorem](../../phase-nine/wt/moment-cost.md) with \(q=\lceil\rho r/(2\log2)\rceil\) gives the claimed radius and cost.

## A declared-radius endpoint

The same windows permit the sharper choice
\[
 H=\tfrac52 r-\frac{5}{2\rho}\log r+O(1),\qquad
                 \Delta=O(H^{3/2}e^{-\rho H/5}).
\]
Work in the centered coordinate of the preceding [renewal-boundary calculation](../../phase-nine/wt/renewal-boundary-moment.md). Split the final window \(V=V_c+V_t\) into its hard core and its actual smoothed, dilated repair component. That proof of its core estimate uses only a cutoff at a fixed positive fraction of \(r\), a mass factor uniformly close to one, and a dilation \(1+O(p)\). All apply here with fraction \(1/2\) and \(p\asymp r e^{-\rho r/2}\): the lost complex boundary moment is \(O(r^{-1/2})\) and its dilation error is \(O(p\sqrt r)\). Consequently for \(s\ge b=\lceil r/2-(5/(2\rho))\log r\rceil\) the core contribution to the centered shoulder tail \(\Omega(H+s)-1\) is at most \(C e^{-\rho s}r^{-1/2}\). This follows by the same two boundary residues and the faster remainder. Here the constant-density term uses the *total* mass one before splitting into core and repair terms.

The envelope of this core tail and all its translates by at most one has \(L^1\) and supremum norms \(O(r^2e^{-\rho r/2})=O(rp)\) after the cutoff. For the repair \(\|V_t\|_\infty\le Cp/r,\ \|V_t\|_1\le Cp\) and the support is \([-r,r]\). Its pointwise term and all unit translates therefore have \(L^1=O(p)\). Its positive-tail primitive is bounded by \(Cp\,\mathbf1_{s\le r+1}\) for \(s\ge b-1\), costing \(O(rp)\). Its renewal remainder is bounded by \(C\int_{-\infty}^s e^{-\lambda(s-y)}|V_t(y)|dy\) at any fixed \(0<\lambda<\rho\); unit translates are dominated by a translate-enlarged integrable exponential kernel convolved with \(C|V_t|\), also of \(L^1=O(p)\). These estimates supply the same \(O(rp)\) bounds in the supremum norm.

Clip the ideal shoulder at \(H+b\) as in the [short-radius table proof](../../phase-nine/wt/renewal-radius.md). The clipped-tail envelope just bounded replaces its exponential envelope in the moment-cost correction; that argument uses only the \(L^1\) and supremum norms of the unit-translate envelope. The cover can need repair only up to \(s_0=b+r\), and the added profile fits inside the table at \(H=2r+b+1\). Since \(\varepsilon+T=O(rp)\), the resulting excess and squared residual are \(O(rp)\). Solving the displayed radius relation gives \(r=(2/5)H+\rho^{-1}\log H+O(1)\), proving the declared-radius form. This realizes the rate exponential \(\rho/5\) with an explicit polynomial factor.
