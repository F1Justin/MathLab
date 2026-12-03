# Complete witnesses attaining the two-thirds negative-mass loss

Use the Fourier convention \(\widehat f(\xi)=\int e^{-it\xi}f(t)\,dt\). Let \(A\) be the one-sided ramp autocorrelation, \(W=(\sqrt{\widehat A})^\vee\) its real even mass-one factor, and \(N(f)=\int f_-\). There are constants \(c,C>0\) such that for every sufficiently small \(e>0\) there is a bounded compact real even mass-one window \(V\) of exact energy \(4/3\), with everywhere nonnegative square and a deterministic symmetric compact table satisfying both covers, for which
\[
 c e\le\|V*V-A\|_1\le e,\qquad
 c e^{2/3}\le N(W)-N(V)\le C e^{2/3},\qquad
 c e\le\inf_{\text{covering tables}}\Delta\le\Delta_{\rm constructed}\le C e .
\]
The sup-norm error is of order \(e^{2/3}\). These are statements for a prescribed error budget, with radius allowed to depend on that budget. The proof first identifies a smooth nonnegative autocorrelation perturbation of integral size \(\lambda^3\), and then realizes it to smaller error by complete finite witnesses. Choosing \(\lambda\) a sufficiently small fixed multiple of \(e^{1/3}\) gives the statement for every budget.

## A transversal tail zero

The unsmoothed [first-cut representation](exterior-cut-interpolation.md) gives the value asymptotic for \(W\). To justify differentiation, take a strip of height \(b>\rho\) below the next pair of zeros, and \(c>b\). Subtract from \(g(z)\)
\[
 \frac{2}{\sqrt{z^2+c^2}}-\frac{2z\sin z}{(z^2+c^2)^{3/2}} .
\]
Expanding the exact ramp transform at both infinities gives a remainder \(O((1+|\Re z|)^{-3})\) on the horizontal strip away from its two finite cuts. Multiplication by \(iz\) now preserves integrability of the upper contour. The first subtracted transform has inverse proportional to \(K_0(c|t|)\); the second is a multiple of the frequency derivative of \((z^2+c^2)^{-1/2}\) times \(\sin z\). Its inverse is a linear combination of translates of \(tK_0(c|t|)\). On \(t>2\) both inverses and their derivatives decay at any exponential rate less than \(c\), as follows directly by differentiating the heat-kernel integral for \(K_0\). Thus the two cut amplitudes may be differentiated with their factor \(i(\pm y+i\rho+is)\), \(s\) the height along the cut. Watson's bound for the analytic cut density gives
\[
 e^{\rho t}t^{3/2}W(t)=2\Re(Ce^{iyt})+O(1/t),\quad
 (e^{\rho t}t^{3/2}W(t))'=2\Re(iyCe^{iyt})+O(1/t),\qquad C\ne0 .
\]
Small fixed neighborhoods of the transversal cosine zeros have opposite endpoint signs and derivative of fixed sign for large \(t\). This supplies arbitrarily large simple zeros \(a>2\) of the actual canonical root.

## The localized half derivative and its sign

Fix one such \(a\), \(w=W'(a)\ne0\), and a nonzero \(\phi\ge0\) smooth with compact support in \(\{s:ws<0\}\). Take \(\eta\ge0\) smooth even, of mass one, supported in a compact subset of \((-1,1)\) away from zero. With \(m=\int\phi\), use the exterior bump \(\tau\lambda^2\phi((t-a)/\lambda)\) and its reflection, and subtract \(2\tau\lambda^3m\eta\). Denote the sum by \(E\), and \(h=\widehat E\). Thus \(\int E=E(0)=0,\ \|E\|_1=4\tau m\lambda^3\). On the physical axis \(B=A+E\ge0\) for small \(\lambda\), by disjoint supports and positivity of \(A\) on the compensator.

For every fixed integer \(M\), \( |h|+|h'|\le C_M\tau\lambda^3(1+\lambda|\xi|)^{-M}\). Near zero, evenness and zero mass give \(h=O(\tau\lambda^3\xi^2)\). The ramp has \(g\asymp(1+|\xi|)^{-1},\ |g'|\le C(1+|\xi|)^{-2}\). Consequently \(q=h/g^2=O(\tau\lambda)\) uniformly and \(\widehat B>0\). Taylor expansion with derivative yields
\[
 \left\|\sqrt{g^2+h}-g-\frac h{2g}\right\|_{H^1(d\xi)}
                       =O(\tau^2\lambda^{5/2}).
\]
Indeed the function and its frequency derivative are bounded by \(C_M\tau^2\lambda^6(1+|\xi|)^3(1+\lambda|\xi|)^{-M}\). The multiplier \(1/(2g)-|\xi|/4\) and its weak derivative are both bounded, by the explicit ramp formula including its smooth positive value at zero. Its product with \(h\) has \(H^1\) norm \(O(\tau\lambda^{5/2})\). Weighted Cauchy–Schwarz after Plancherel maps these two frequency bounds to physical \(L^1\). The smooth compensator contributes \(O(\tau\lambda^3)\) in \(L^1\) after applying \(|D|\). Therefore \(W_B-W\) equals the two reflected copies of \((\tau\lambda/4)(|D|\phi)((t-a)/\lambda)\), up to \(o(\lambda^2)\) in \(L^1\) for fixed \(\tau\).

Put \(L=|D|\phi,\ H_-=\{s:ws<0\}\). The singular integral convention here gives exactly
\[
        \int_{H_-} L(s)\,ds=\frac1\pi\int_{H_-}\frac{\phi(s)}{|s|}\,ds>0.
\]
Indeed \(L\) has integral zero, and on the other half-line it equals \(-\pi^{-1}\int\phi(v)/(s-v)^2\,dv\). This also yields its integrable \(O((1+|s|)^{-2})\) tail. At fixed \(\tau\), localizing the two dilates to disjoint neighborhoods of \(a,-a\) loses \(o(\lambda^2)\) by that tail. Changing variables and using the one-Lipschitz negative part,
\[
 \frac{N(W_B)-N(W)}{\lambda^2}\ \longrightarrow\
       2\int_{\mathbb R}\big[(ws+\tau L(s)/4)_--(ws)_-\big]\,ds .
\]
The integrand is dominated by \(\tau|L|/4\); the single point \(s=0\) has zero measure. The derivative of this limit at \(\tau=0+\) is \(-\frac12\int_{H_-}L<0\). Thus a sufficiently small **fixed** \(\tau>0\) gives the strict gain of order \(\lambda^2\), including the local movement of the zero.

## Spectral cost and complete finite recovery

For each fixed \(\lambda\), the compact smooth \(E\) yields the same zero-free narrow strip and exponential canonical convolution factors as in the [exact interior cost proof](exact-interior-cost.md). Use the causal-factor shoulder \(P_B=W_B*(K*p)/2\), with \(p\) specified below. It has exact cover one on the positive half-line. Its squared residual contributes the spectral cost
\[
 {\cal S}(B)=\frac{4}{3\pi}\int[q-\log(1+q)]\,\frac{d\xi}{\xi^2}
             =\frac16\,\tau^2\lambda^3\|\phi'\|_2^2+o(\lambda^3).
\]
For the expansion, \(q-\log(1+q)=(1/2+O(\tau\lambda))q^2\). The part \(|\xi|\le1\) is \(O(\tau^2\lambda^6)\) by the quadratic zero of \(h\). On \(|\xi|\ge1\),
\[
 \frac{1}{\xi^2g^4}=\frac{\xi^2}{16}+O(1+|\xi|).
\]
The integrated error against \(|h|^2\) is \(O(\tau^2\lambda^4)\). The leading term is \(\|E'\|_2^2/12\) by Plancherel, and the disjoint dilates give \(\|E'\|_2^2=2\tau^2\lambda^3\|\phi'\|_2^2+O(\tau^2\lambda^6)\).

The exterior slack survives this limiting recovery. With the original renewal measure \(K\),
\[
 D_B=\int_1^\infty B(t)K([0,t-1])\,dt
       =\tau\lambda^3 m K([0,a-1])+o(\lambda^3)>0 .
\]
The distribution function is continuous at \(a-1>0\), since \(K\)'s only atom is at zero. The [compact window and two-cover construction](quadratic-cost.md) at fixed \(B\) requires exponential tails of \(W_B\), its nonnegative square, and the positive real Laplace minimum. The latter follows from \((\int W_Be^{st})^2=\int B\cosh(st)\ge1\) and continuity from zero. To fill the finite cover deficit one uses \(\int_{-1}^1 J*J>1/2\), valid since \(\int_{-1}^1 B=1-2\tau m\lambda^3>1/2\) and the compact approximants converge in \(L^1\). The exact energy dilation and the placement of both reflected shoulders are unchanged in that construction. The weighted \(L^1\) error between its autocorrelation \(C_r\) and \(B\) tends to zero, so \(D_{C_r}\to D_B\). The window converges to \(W_B\) in \(L^1\), also after the energy dilation by its strong continuity. Taking sufficiently large radii at each fixed \(\lambda\) transfers both negative mass and cost, with errors \(o(\lambda^2)\), \(o(\lambda^3)\) respectively. This argument asserts no uniform bound on those radii. The construction gives limiting cost \({\cal S}(B)+4D_B/3\) at that specified target.

This last cost is also optimal for sufficiently small fixed \(\tau\), uniformly for small \(\lambda\). In fact \(\|q\|_{L^1(d\xi)}=O(\tau)\) and \(\|q\|_{H^1(d\xi)}=O(\tau\sqrt\lambda)\) by the bounds on \(h,h'\). The same bounds hold for \(\log(1+q)\). Its inverse transform \(\ell\) therefore has \(L^\infty=O(\tau)\), \(L^1=O(\tau\sqrt\lambda)\). For the causal convolution exponential \(p=\exp_*(-\ell_+)=\delta_0+k\), Young's inequality gives the same bounds on \(k\) in physical space. Thus the density of \(\mu=K*p\) on the positive half-line is at least \(1-\|k\|_\infty-e\|k\|_1>0\) for fixed small \(\tau\), and its atom is one. Use the exact-cost square-completion lower bound, which retains \(4D_{C_r}/3\). Its affine pairing converges under ordinary \(L^1\) convergence to \(B\); positivity gives \(\liminf D_{C_r}\ge D_B\) by truncating the weight. This proves equality at the fixed target. This sharpened lower bound is optional for the two-sided order, which already follows from \(D_B>0\) and finite recovery.
