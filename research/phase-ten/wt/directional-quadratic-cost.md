# The exact second-order WT cost of an interior autocorrelation deformation

Let \(A=w_* *\widetilde w_*\), where \(w_*(t)=2(1-t)\mathbf1_{[0,1]}(t)\) and \(\widetilde w_*(t)=w_*(-t)\). Write \(W\) for its mass-one even square root and use the Fourier convention \(\widehat f(\xi)=\int e^{-i\xi t}f(t)\,dt\). Fix a nonzero real even \(E\in C_c^\infty(-1,1)\) with \(E(0)=\int E=0\). Set
\[
 b_E=\mathcal F^{-1}\!\left(\frac{\widehat E}{\widehat A}\right),
 \qquad I b_E(x)=\int_{-\infty}^x b_E(t)\,dt .
\]
Then the optimal directional coefficient for the complete single-even-window WT problem is
\[
 \boxed{\displaystyle
 Q(E)=\frac43\|I b_E\|_2^2
     =\frac{2}{3\pi}\int_{\mathbb R}
       \frac{|\widehat E(\xi)|^2}{\xi^2\widehat A(\xi)^2}\,d\xi .}       \tag{1}
\]
More precisely, every family of normalized feasible windows and tables with
\[
   \|(V_\eta*V_\eta-A)/\eta-E\|_1\longrightarrow0,\qquad\eta\downarrow0,
\]
satisfies \(\liminf\Delta_\eta/\eta^2\ge Q(E)\), where \(\Delta=\alpha\beta-8/9\). A family of bounded smooth windows and deterministic symmetric finite tables attains the limit. It has the same convergence in the uniform norm, exact mass and energy, both table covers and pointwise nonnegative autocorrelation at all lags. The window and declared table radii are \(O_{E,N}(\log(1/\eta))\). For any prescribed \(N>2\) the exterior first moment is \(O_{E,N}(\eta^N)\). In particular (1) is positive for every nonzero direction in the stated class.

## The limiting half-line cover

Write \(g=\widehat W=\sqrt{\widehat A}>0\), \(U=\mathbf1_{[0,1)}\,dt\), and \(K=\sum_{\ell\ge0}U^{*\ell}\). This one-sided measure is an atom at zero plus a density between 1 and \(e\), and \(K*A/2=1\) on \([0,\infty)\).

It suffices to take a subsequence on which \(\Delta_\eta/\eta^2\) has bounded limit. Replace a randomized table by its mean and average the two reflected shoulders. Both covers persist and the square budget can only decrease. Translate the shoulder to center the window, putting \(P_\eta=0\) below the original half-line. Set
\[
 d_\eta=P_\eta-K*V_\eta/2,\quad F_\eta(s)=(V_\eta*P_\eta)(s)-1
 \quad(s\ge0),\qquad E_\eta=V_\eta*V_\eta-A .
\]
The ideal shoulder also vanishes below the original half-line by one-sided support of \(K\). Thus the original residual norm is its full-line \(L^2\) norm. The normalized two-shoulder slack gives
\[
 2\|d_\eta\|_2^2+2\int_{[0,\infty)}F_\eta\,dK+D_\eta
       \le\frac34\Delta_\eta,\qquad
 D_\eta=\int_1^\infty (V_\eta*V_\eta)(s)K([0,s-1])\,ds\ge0 .           \tag{2}
\]
For deterministic symmetric tables at their actual budgets (2) is an equality. The exact cover identity is \(F_\eta=V_\eta*d_\eta+K*E_\eta/2\) on the positive half-line. These statements follow from the [finite-table slack calculation](../../phase-nine/wt/feasible-windows.md).

By (2), a further subsequence has \(d_\eta/\eta\rightharpoonup d\) in \(L^2\), and \(F_\eta/\eta\to0\) in \(L^1(0,M)\) for every \(M<\infty\), since \(F_\eta\ge0\) and the renewal density is at least one. We also have \(V_\eta\to W\) strongly in \(L^2\). Indeed, \(\widehat V_\eta^2\to\widehat A\) uniformly. On any compact frequency interval containing the origin, \(g>0\) has a positive minimum and \(\widehat V_\eta\) is real continuous with value 1 at zero. Hence \(\widehat V_\eta\to g\) uniformly there. Exact normalization gives \(\|V_\eta\|_2=\|W\|_2=\sqrt{4/3}\). Testing first against functions of bounded frequency support yields weak convergence, and equality of norms yields strong convergence. For each \(s\), convolution against the translated window therefore gives \(V_\eta*(d_\eta/\eta)(s)\to W*d(s)\), with a uniform bound by Cauchy–Schwarz. The atom of \(K\) passes to the limit in \(L^1\), and convolution against its bounded density passes uniformly. Consequently
\[
                  (W*d)(s)=-\tfrac12(K*E)(s),\qquad s>0 .             \tag{3}
\]
Both sides have continuous representatives. Equations (2) and (3) give the lower bound \((8/3)\inf\|d\|_2^2\) over the real solutions of (3).

## The optimizer of the half-line equation

The analytic strip bounds for \(\widehat E/\widehat A\) give an exponentially decreasing, smooth, real even \(b_E\) of integral zero. Thus \(I b_E\) is odd and exponentially decreasing. Let \(\mathcal U\) be the real unitary Fourier multiplier \(u=\widehat{\widetilde w_*}/g\). Convolution by \(W\) after \(\mathcal U\) equals convolution by \(\widetilde w_*\).

We claim that the kernel of \(d\mapsto(W*d)|_{(0,\infty)}\) is precisely \(\mathcal U L^2(-\infty,0)\), with full-line zero extension understood. Negative support gives one inclusion immediately. Conversely put \(d=\mathcal U h\) and \(f=\widetilde w_* *h\). If \(f\) vanishes on \((0,\infty)\), then \(f\in H^1(\mathbb R)\) because \(\widehat{\widetilde w_*}=O((1+|\xi|)^{-1})\). Hence \(f-f'\in L^2\) also has negative support. Its Fourier transform is the boundary value of an upper-half-plane Hardy \(H^2\) function. The analytic function
\[
               b(z)=(1-iz)\widehat{\widetilde w_*}(z)
\]
has bounded inverse there. Indeed, \(iz\widehat{\widetilde w_*}(z)=-2(1-\widehat{\widetilde U}(z))\) with \(\widetilde U(t)=U(-t)\). In the open upper half-plane \(|\widehat{\widetilde U}(z)|<1\), and on the real axis the same strict bound holds except at zero, where \(\widehat{\widetilde w_*}(0)=1\). As \(|z|\to\infty\) in the closed upper half-plane, \(\widehat{\widetilde U}(z)=(e^{iz}-1)/(iz)=O(1/|z|)\), so \(b\) stays bounded away from zero also at infinity. The factor \(1-iz\) has its only zero at \(-i\). Division by \(b\) preserves Hardy \(H^2\), giving a continuation of \(\widehat h=\widehat{f-f'}/b\). The half-line Fourier–Hardy characterization yields \(h=0\) on \((0,\infty)\). This proves the claim.

A full-line solution is \(d^0=-(K*W/2)*b_E\). Indeed, \(A*b_E=E\), and \(K*W/2=\mathbf1_{[0,\infty)}+Z\) with \(Z\in L^2\), so \(d^0\in L^2\). The ramp derivative \(w_*'=2(\delta_0-U)\) gives
\[
       (K*w_*/2)'=\delta_0,\qquad K*w_*/2=\mathbf1_{[0,\infty)} .
\]
For the last equality both sides have positive support. Since \(g\overline u=\widehat w_*\), this identity yields \(\mathcal U^*d^0=-I b_E\). One can check this last multiplier identity off zero using \(\widehat K=(1-\widehat U)^{-1}\) there. Both sides lie in \(L^2\), which fixes equality on the full real line. The minimum-norm solution of (3) is therefore the orthogonal projection
\[
 d^*=-\mathcal U\big(\mathbf1_{(0,\infty)} I b_E\big),\qquad
             \|d^*\|_2^2=\tfrac12\|I b_E\|_2^2 .                      \tag{4}
\]
The factor \(1/2\) uses oddness of the primitive. Combining (2)–(4) and Plancherel proves (1) as a lower bound.

## Achieving the coefficient with complete finite tables

Use the analytic kernels \(f_\eta^{\pm1}\) with transforms \((1+\eta\widehat E/\widehat A)^{\pm1/2}\). They are an identity atom plus a density \(O(\eta e^{-2\kappa |x|})\) for some fixed \(\kappa>0\), both of mass one. The exact deformed root \(W_\eta=W*f_\eta\) has autocorrelation \(A+\eta E\ge0\) for small \(\eta\). Start with the reciprocal shoulder \(P_\eta^0=(K*W/2)*f_\eta^{-1}\). Its cover is equal to one on \([0,\infty)\). Its residual divided by \(\eta\) converges in \(L^2\) to \(d^0\). In detail, the inverse transform of \((\widehat f_\eta^{-1}-\widehat f_\eta)+\eta\widehat b_E\) has integral zero and is bounded by \(C\eta^2e^{-2\kappa|x|}\) after a fixed strip reduction. Its convolution with the step has \(L^2\) norm \(O(\eta^2)\), and the same holds for its convolution with \(Z\) by Young's inequality.

Now put \(h_*=\mathbf1_{(-\infty,0)}I b_E\) and use the different exact shoulder
\[
           P_\eta^*=P_\eta^0+\eta f_\eta^{-1}*\mathcal U h_* .
\]
The added cover is \(\eta\,\widetilde w_* *h_*\), supported on the negative half-line and continuous, hence zero also at the endpoint. The residual \(d_\eta^*=P_\eta^*-K*W_\eta/2\) obeys
\[
            d_\eta^*/\eta\longrightarrow d^0+\mathcal U h_*=d^*
                         \quad\hbox{strongly in }L^2 .                 \tag{5}
\]
The correction is uniformly exponentially localized. In fact \(I b_E(0)=0\). The negative-side restriction \(h_*\) is continuous and its second distributional derivative is an exponentially decreasing smooth density on the open negative half-line plus a finite atom at zero. Two integrations by parts give \(\widehat h_*(z)=O((1+|\Re z|)^{-2})\) on a fixed narrow strip. There \(u(z)=\widehat{\widetilde w_*}(z)/\sqrt{\widehat A(z)}\) is analytic and bounded by the explicit ramp-transform bounds, and \(\widehat f_\eta^{-1}\) is uniformly bounded. Inversion on the two shifted lines therefore gives \(|(f_\eta^{-1}*\mathcal U h_*)(x)|\le C e^{-c|x|}\). In particular \(P_\eta^*-\mathbf1_{[0,\infty)}\) is uniformly bounded in \(L^2\), with a uniform exponential tail outside a fixed central interval.

Apply the [uniform feasible truncation and finite-cover construction](quadratic-cost.md) to \(W_\eta,P_\eta^*\). Here are the errors needed for the exact coefficient. With support parameter \(r\) and \(p=e^{-\gamma r}\) as in that construction, its smooth even mass-one \(J\) has nonnegative square and differs from \(W_\eta\) by \(O(p)\) in \(L^2\) and first-moment weighted \(L^1\). Clipping the new shoulder at distances \(O(r)\) and mollifying costs \(O(p)\) in \(L^2\) by its uniform tail. Because the infinite cover is exactly one, the compact approximation has cover defect \(O(p)\) in uniform norm, by pairing the window difference with the step and the uniformly \(L^2\)-bounded remainder. Adding a positive multiple \(O(p)\) of \(J*\mathbf1_{[-1,D+1]}\), where \(D=O(r)\) contains the interval of defect, enforces the entire cover and changes the shoulder by \(O(p\sqrt r)\) in \(L^2\). The integral of the final nonnegative cover excess against \(K\) is \(O(rp)\). These estimates use only the displayed properties of \(P_\eta^*\).

The ideal shoulder changes by \(O(p)\) in \(L^2\) when \(W_\eta\) is replaced by \(J\), by the atom, the integrable renewal-density remainder and the first absolute moment estimate for the primitive of a zero-mass difference. Consequently, before dilation the final residual differs from \(d_\eta^*\) by \(O(p\sqrt r)\) in \(L^2\). Dilate the window and shoulder together by \(c_\eta=\|J\|_2^2/(4/3)=1+O(p)\) to normalize the energy. The norm of the dilated residual differs from \(\sqrt{c_\eta}\) times the previous norm by \(O(p)\), by the [renewal dilation estimate](small-shift-cost.md). Exterior first moment is \(O(p)\) by the weighted \(L^1\) comparison with the compact \(A+\eta E\) and its uniform Lipschitz bound under dilation. The autocorrelation differs from \(A+\eta E\) in \(L^1\) and uniform norm by \(O(p)\). Placing two reflected copies of the final shoulder at the ends of the finite table gives the actual-budget equality in (2).

Choose \(r=C_{E,N}\log(1/\eta)\) large enough that \(rp=o(\eta^N)\). By (5) the residual norm squared divided by \(\eta^2\) tends to \(\|d^*\|_2^2\), whereas the two remaining terms of (2) divided by \(\eta^2\) tend to zero. This proves attainment and all stated radius and error bounds.
