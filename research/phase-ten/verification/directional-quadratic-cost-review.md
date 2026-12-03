# Independent check of the WT directional coefficient

I checked the normalization against the two-shoulder slack in [phase nine](../../phase-nine/wt/feasible-windows.md) and the finite-cover and dilation estimates in the [compact approximation](../wt/quadratic-cost.md). For real even \(E\in C_c^\infty(-1,1)\) with zero mass and \(E(0)=0\), the [directional formula](../wt/directional-quadratic-cost.md) has the claimed factor \(2/(3\pi)\).

An independent way of identifying its half-line kernel uses only translates. Write \(d=\mathcal U h\) for the unitary multiplier in the proof. If \((W*d)(x)=(\widetilde w_* *h)(x)=0\) on \(x>0\), differentiate in distributions there. Since \(\widetilde w_*'=-2(\delta_0-\widetilde U)\), with \(\widetilde U\) uniform on \([-1,0]\), we get \(h(x)=\int_0^1 h(x+u)\,du\) almost everywhere on that half-line. Iteration and Jensen give
\[
 \int_0^\infty |h(x)|^2dx
 \le \mathbb E\int_{S_m}^{\infty}|h(y)|^2dy \longrightarrow0 ,
\]
where \(S_m\) is a sum of independent uniforms on \([0,1]\). It tends to infinity almost surely, and the bound is dominated by \(\|h\|_2^2\). The converse follows from negative support of both convolution factors. This proves precisely the kernel used in the orthogonal projection without analytic factor inversion.

For \(b=\mathcal F^{-1}(\widehat E/\widehat A)\), the identity \(K*w_*/2=\mathbf1_{[0,\infty)}\) puts the full-line solution in the unitary coordinates at \(-Ib\). Projection keeps its positive half. Its squared norm is half the full one because \(Ib\) is odd. Two identical shoulder residuals contribute \(2\|d\|_2^2\) to the slack and energy normalization multiplies that by \(4/3\). Thus the lower bound is \((4/3)\|Ib\|_2^2\), agreeing with the Fourier integral by Plancherel.

The compact recovery argument keeps the phase-selected square root: convergence of the squares in \(L^1\) fixes the root uniformly on compact frequency intervals because \(\widehat W>0\), and exact energies upgrade weak to strong \(L^2\) convergence. In the other direction the projected negative-side correction creates zero cover on the positive half-line including its endpoint. Its transform after multiplication by the phase has an integrable \(O((1+|\xi|)^{-2})\) bound on a narrow strip, since \(Ib(0)=0\) and its one-sided restriction has a finite distributional second derivative with exponential weight. Thus the clipping and finite-cover errors can be made \(o(\eta^2)\) in the integrated slack by logarithmic radius. Neither direction requires uniform convergence of derivatives of the original finite windows.

The coefficient concerns a prescribed smooth *interior direction*. Sequences whose principal discrepancy travels out to growing lags need the exterior term in the full slack.
