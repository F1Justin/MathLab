# A Green potential criterion for WT repair radii

The cut interpolation problem admits a continuous choice of source distribution. Its approximation exponent is a half-plane Green potential, and the cost of the exterior coefficients is the difference of two such potentials. The exterior pulses in the construction below all have the same fixed positive width. The actual canonical core may have its logarithmic singularity at zero.

Fix
\[
  1<u_c<u_0<u_1<s<X,\qquad e>0 .
\]
Let \(\mu\ne0\) be a positive measure supported on a compact subset of \((u_0,u_1)\), with density bounded by a constant strictly below \(y/(2\pi)\). Here \(y\) is the real part of the first upper branch point. Define for real \(u<s\)
\[
 G(u)=\int\log\frac{2s-u-v}{|u-v|}\,d\mu(v),\quad
 g=G(-e),\quad
 m=\min_{v\in\operatorname{supp}\mu}\{\rho(v-1)-G(v)+g\},\quad
 L=\max\{0,\max_{v\in\operatorname{supp}\mu}(G(v)-g)\}.
\]
These are finite; the logarithmic singularity is uniformly integrable against the bounded density. Let \(b>0\) be an admissible length of the first pair of cuts, with \(\rho+b\) below the next upper zero height, for instance \(b=1/3\). Assume
\[
  m>0,\qquad
  0<\tau<\min\{g,\ \rho e,\ b(X-u_1)-L,\ \rho(1+u_0)\}.             \tag{1}
\]
Then for arbitrarily small fixed \(c>0\) the [positive peaked core](positive-core-repair.md) can be chosen with clipping radius \(u_ca\) and amended by real even pulses on \(u_0a\le |t|\le u_1a\) to give \(C_a=J_0+E_a\) such that
\[
 \|E_a\|_1+\|E_a\|_2\le e^{-(\rho+\sigma)a},\quad
  \int e^{\rho t}|C_a(t)|dt\le e^{(L+c)a},\quad
 |W*C_a(\xi a)|\le e^{-(\rho\xi+\tau)a}\quad(\xi\ge X)             \tag{2}
\]
for some \(\sigma>0\) and all sufficiently large \(a\). The two one-sided estimates for that core survive with an exponentially smaller residual than \(\delta_a\). The last section translates (1) into an open sufficient set of full WT radii and proves a lower limit for the associated universal interpolation mechanism.

## Half-plane samples and the rate of their coefficients

Choose either carrier phase, 0 or \(\pi/2\). Sample the quantiles of \(\mu\) at successive masses \(1/a\), omitting incomplete end pieces of mass \(O(1/a)\), and round each physical node to the nearest point with the prescribed phase. Write \(v_j\) for the resulting scaled nodes. If \(D_\mu<y/(2\pi)\) bounds the density, equal-mass quantiles have separation at least \(|j-k|/(aD_\mu)\); rounding moves a physical point by at most \(\pi/y\). The rounded gaps thus exceed \((D_\mu^{-1}-2\pi/y)|j-k|/a\), and \(a^{-1}\sum_j\delta_{v_j}\to\mu\) weakly.

Set
\[
 B_a(z)=\prod_j\frac{z-v_j}{z-(2s-v_j)},\qquad q=s+1.
\]
For any bounded analytic \(F\) through the closed left half-plane \(\operatorname{Re}z\le s\), its rational interpolant has scalar weights
\[
 l_j(u)=\frac{q-u}{q-v_j}\frac{B_a(u)}{(u-v_j)B_a'(v_j)},\qquad
 F(u)-\sum_j l_j(u)F(v_j)
 =\frac{1}{2\pi i}\int_{s-i\infty}^{s+i\infty}
 \frac{F(z)(q-u)B_a(u)}{(z-u)(q-z)B_a(z)}\,dz .                     \tag{3}
\]
The identity follows by closing to the left; the extra pole to the right makes the distant semicircle vanish. On the line \(|B_a(z)|=1\). On the retained core interval \(I=[-e,u_c]\) the right side is \(B_a(u)\) times an analytic function bounded on a fixed complex neighborhood by \(C\|F\|_\infty\). Consequently its magnitude plus \(a^{-1}\) times the magnitude of its derivative is at most \(C'\|F\|_\infty |B_a(u)|\) on \(I\): the logarithmic derivative of the product there is \(O(a)\) because the nodes and their poles stay a fixed distance away.

Uniformly on \(I\), \(a^{-1}\log|B_a(u)|=-G(u)+o(1)\) by weak convergence. Here \(G\) increases on \(I\), so its minimum is \(g\). At a sample, the identity for the derivative of the product gives
\[
    a^{-1}\log(1/|B_a'(v_j)|)=G(v_j)+o(1)
\]
uniformly in \(j\). Indeed regularize the logarithm of \(|v-v_j|\) at distance \(\delta\); the regularized potentials converge uniformly on the source interval by uniform continuity. The discarded sums with \(k\ne j\) are \(O(\delta(1+|\log\delta|)+(\log a)/a)\) after division by \(a\), by the gap bound and summation over neighboring indices, and the continuum error has the same uniform bound. Then send \(\delta\) to zero. All rounded nodes lie within \(O(1/a)\) of the compact support, picking quantiles in the support. Thus (3) yields uniformly
\[
 |F(u)-\textstyle\sum l_j(u)F(v_j)|
 + a^{-1}|F'(u)-\textstyle\sum l'_j(u)F(v_j)|
       \le C\|F\|_\infty e^{-ag+o(a)},
\quad
 |l_j(u)|+a^{-1}|l'_j(u)|\le e^{a[G(v_j)-g]+o(a)} .                \tag{4}
\]
The second estimate uses the same \(O(a)\) logarithmic derivative bound; the weights are real on \(I\).

For scalar prediction at any fixed \(u\in I\) from only the given node values, the worst-case exponential rate in the bounded analytic unit ball is exactly \(G(u)\). Formula (3) gives the upper error \(C|B_a(u)|\). The two inputs \(B_a\) and \(-B_a\) are bounded by one in the half-plane and have identical zero data. Every prediction makes an error of at least \(|B_a(u)|\) on one of them. This minimax statement allows nonlinear reconstruction from the specified samples.

## Fixed physical pulse width by exact inversion of a box

Fix any \(\ell>0\) and use the unit-mass pulse \(k=\mathbf1_{[-\ell,0]}/\ell\). Put
\[
               Q_a(t)=\sum_{m=0}^\infty J_0(t+m\ell).
\]
The sum is locally finite since \(J_0\) is compactly supported; \(Q_a\) is locally integrable even at translates of the logarithmic core singularity. Its distributional derivative satisfies the exact identity
\[
                   k*(-\ell Q_a')=Q_a(\,\cdot\,)-Q_a(\,\cdot+\ell)=J_0 .
 \tag{5}
\]
For any \(t_0>0\) its \(e^{t_0t}\)-weighted variation is at most \((1-e^{-t_0\ell})^{-1}\int e^{t_0t}|J_0(t)|dt\). In the positive peaked core choose the tail slope \(\alpha<\rho\) arbitrarily close to \(\rho\). Then its tilt at \(\rho\) has upper rate at most \((\rho-\alpha)(u_c-1)\), arbitrarily small, while at each fixed \(0<t_0<\alpha\) the tilted variation is \(O_{t_0}(1)\). These estimates pass to \(Q_a\). In particular on \(t<-ea\) its \(\rho\)-tilted variation is \(O_{t_0}(e^{-(\rho-t_0)ea})\).

Let \(z_0=\rho-iy\), and let \(D\) be the true jump coefficient of the canonical branch. For the cut at lag \(\xi a\) use
\[
 F_\xi(u)=\int_0^{ba} w^{1/2}D(w/a)
          \left(\int k(t)e^{(z_0+w/a)t}dt\right)e^{-w(\xi-u)}dw .
\]
Both \(F_\xi\) and its first derivative are uniformly bounded on \(\operatorname{Re}u\le s,\ \xi\ge X\), since \(X-s>0\). By (5) the actual core cut after its common oscillation and exponential and power factors is
\[
     \ell\int Q_a(t)e^{z_0t}
                [z_0 F_\xi(t/a)+a^{-1}F_\xi'(t/a)]\,dt .             \tag{6}
\]
This follows by integration by parts for distributions. All integrands and their derivatives are integrable against the weighted \(Q_a\), which justifies the identity by cutting off the left tail. The upper support of \(Q_a\) is \(u_ca\). Omitting \(t<-ea\) in (6) costs an exponent arbitrarily close to \(\rho e\); choose \(t_0\) small.

Apply (4) to the two source functionals in (6), restricted to the retained interval. For the real and imaginary parts of their complex measures use the corresponding real list of weights \(l_j,l'_j\), with the negative sign to cancel the core. This gives a real coefficient on the phase-zero list and a purely imaginary one on the phase-\(\pi/2\) list. Divide by \(e^{z_0 a v_j}\) to obtain the real signed mass of the translated **fixed-width** box \(k(\cdot-av_j)\). Its cut equals \(e^{z_0 a v_j}F_\xi(v_j)\) times this mass. The use of the derivative in (6) therefore introduces no localized derivative pulses. The scalar cost per node, before division by the physical tilt, is at most
\[
         \exp\{a[G(v_j)-g+(\rho-\alpha)(u_c-1)]+o(a)\}.
\]
The interpolation error similarly has rate at most \(-g+(\rho-\alpha)(u_c-1)\). Sending \(\alpha\) close enough to \(\rho\) in these strict budgets gives tilted upper rate \(L+c\) and physical \(L^1,L^2\) rates below \(-\rho-\sigma\) by the condition \(m>0\). The number of nodes is \(O(a)\), each box has fixed norms, and all their support stays strictly between \(u_0a\) and \(u_1a\) for large \(a\). Adding the reflected boxes preserves the same physical rates. Their negative-side tilted error has exponent at most \(-\rho(1+u_0)-\sigma\). The upper horizontal contour at height \(\rho+b\), divided by \(e^{-\rho\xi a}\), costs at most \(C\exp[a(L+c-b(X-u_1))]\) by the full tilted variation. Choose \(c\) and the slope loss smaller than the strict margins in (1). The conjugate cut then proves (2). In particular the actual waveforms have no pulse widths tending to zero. The final optional smoothing of the original core serves only to make the full WT window bounded.

## A fixed smooth pulse, including at radius \(1.99a\)

In (2) one may replace all the boxes by translates of a single \(C^\infty\) nonnegative probability bump of fixed width, with a common shape and width for all \(a\). The same assertion holds for the [explicit radius \(199/100\)](one-percent-repair.md), using that proof's node lists and interpolation circle. In particular the \(L^1\) and \(L^2\) norms of every fixed derivative of the added exterior correction have upper rate strictly below \(-\rho\). This controls the physical smoothness of the signed interpolation correction; the local approximation of the logarithmic singularity of \(W\) at zero still uses the usual final regularization.

Here is an alternative to (5). Let \(\phi\) be any even smooth nonnegative probability of compact support and \(\phi_\omega(t)=\omega^{-1}\phi(t/\omega)\). For a prescribed large fixed \(R_0\), choose \(\omega>0\) small enough that
\[
            M(s)=\int\phi_\omega(t)e^{(z_0+s)t}dt,\qquad
              |M(s)-1|<1/2\quad(|s|\le 2R_0),
\]
by uniform convergence to one; \(\omega\) is independent of \(a\). Let \(F^\phi_\xi(u)\) denote the actual box-kernel integral above with \(M(w/a)\) as multiplier, and \(F^0_\xi(u)\) its unmultiplied version. If \(P_m\) is the Taylor polynomial at zero of \(1/M\), with \(m=\lfloor a\rfloor\), then
\[
             P_m(\partial_u/a)F^\phi_\xi(u)
                =F^0_\xi(u)+O((b/(2R_0))^{m})
\]
uniformly on the retained core interval for \(\xi\ge X\). This follows under the finite cut integral from the uniform Taylor remainder on \([0,b]\). Its coefficients satisfy \(|[s^k]P_m|\le2(2R_0)^{-k}\).

Fix a positive margin \(\epsilon\) smaller than all the strict excesses used in (1). On a fixed small complex neighborhood of radius \(r\) about the core interval, the exponent bounds for the rational interpolation remainder and the individual weights worsen by at most \(\epsilon\): integrate their logarithmic derivatives, of size \(O(a)\) away from the nodes, and use the bounded holomorphic integral factor in (3). For the remainder use this derivative bound on \(B_a\), not on a possibly vanishing integral factor. Cauchy's estimate now bounds the \(k\)-th derivatives by \(k!r^{-k}\) times the respective neighborhood supremum. Choose \(R_0>1/r\) and large enough that the preceding Taylor error is exponentially smaller than the core budgets. Then
\[
          \sum_{k=0}^{\lfloor a\rfloor}
                 2(2R_0)^{-k}\,k!/(ar)^k=O(1).
\]
Consequently \(P_m(\partial_u/a)\) applied to the interpolation formula for \(F^\phi_\xi\) costs only the preassigned \(\epsilon\) in the exponent. Integrating the derivatives of its real rational basis functions against the core weighted by the corresponding complex Taylor coefficients produces the required node amplitudes. For each derivative order, integrate the real part of the coefficient-weighted core measure on the phase-zero list and its imaginary part on the second list; the basis derivatives at real sources are real. Sum the orders, divide by the carrier factor at the node and use the real signed multiple of \(\phi_\omega\). The derivative bounds just proved apply termwise before the two real functionals are combined. Reflection and the upper contour have the same budgets as before. A fixed derivative of \(\phi_\omega\) has fixed \(L^1,L^2\) norms, proving the asserted rates.

For the explicit \(1.99\) parameters, the real reciprocal-coordinate basis for the *unweighted* kernel \(F^\phi_\xi(u)\) is \(h(u)^{3/2}l_j(h(u))/h_j^{3/2}\), with \(l_j\) the polynomial Lagrange interpolants of that construction. All factors are holomorphic on a fixed neighborhood of the retained core. On that neighborhood the bounds for the \(21/40\) product and the \(64^N\) weights lose arbitrarily little in the exponent: each numerator \(h(u)-h_j\) stays a fixed distance from zero, the normalized contour denominator is unchanged, and the factor \(h(u)^{3/2}\) is bounded. The strict reserve \((38/61)/28-1/30000-11/500>0\) permits the required small deterioration. The other reserves in its core, upper-line and lag estimates are likewise strict. The smooth fixed-width pulses thus realize the same explicit \(199/100\) theorem. This argument does not require numerical estimates of high derivatives of the window or of the pulses.

## The interval of radii and a limit on universal sampling

Let \(u_1<H<X<B<2\), with the preceding ordering \(u_1<s<X\). Choose \(\zeta>0\) and set \(v=(B-H)^2/(2(\rho+\zeta))\), \(I(x)=(|x|-H)_+^2/(2v)\), \(D(x)=(x-2H)_+^2/(4v)\) for \(x\ge0\). The following scalar conditions together with (1) suffice:
\[
 \begin{split}
 v(\rho+y)^2/2&>\rho+\zeta,\qquad \tau>\rho(2-B)+\zeta,\\
 \min_{x=H,X}\{\rho(x-1)-I(x)\}&>L,\\
 \min_{x=2H,B+u_1}\{\rho(x-H)-v\rho^2/2-\rho-D(x)\}&>0
                \quad\hbox{if }2H\le B+u_1 .                           \tag{7}
 \end{split}
\]
Every such \(B\) has sharp-size repairs of radius \(Ba+o(1)\) with \(\varepsilon\asymp\delta_a,\ T\asymp\inf\Delta\asymp a\delta_a\), including both complete covers. For fixed data the strict inequalities are open in the radius; increasing an already attained support bound also preserves feasibility. They can be tested on intervals of radii or optimized over \(\mu\).

Here are the transfer details. The [global Gaussian negative-part estimate](gaussian-first-sign.md) has exponential rate \(v(\rho+y)^2/2\) at variance \(va\). Its uniform positive saddle estimate up to every fixed slope \(s_1<\rho+y\) gives the positive term \(c a^{-3/2}e^{-I(x)a}\) for \(0\le x\le B\): indeed \((B-H)/v<\rho+y\) by the first inequality, and one integrates a length-one interval nearest the plateau. Trimming the Gaussian at \(B\) costs rate \(\rho+\zeta\), and the one-sided residual has extra exponential decay by (2) and \(\alpha(u_c-1)>0\). On \([H,X]\) the coarse tilt loses at most \(L+c\); concavity reduces the comparison to the indicated two endpoints. On \([X,B]\) the ray cut replaces this loss with the gain \(\tau\); the new margin at \(B\) is \(\tau-\rho(2-B)-\zeta\). Beyond \(B\) the same gain already puts the cut below the positive shoulder square through \(2H\). In the outer mixed zone the last comparison is concave and \(u_1<H\) gives \(I(x-u_1)\ge2D(x)\). All comparisons have strict exponential margins. The normalization, the surviving fixed lag band from the peaked core, and the complete table theorem apply as in the [sharp-size repair proof](positive-core-repair.md).

A necessary restriction on the **universal scalar sampling route** is independent of its physical weight costs. On one fixed phase lattice there are at most \(y/(2\pi)\) locations per unit physical length asymptotically, irrespective of how they are selected. Even at the single source \(u=0\), the minimax bound following (4) therefore limits its gain to
\[
    G(0)\le\frac{y}{2\pi}\int_1^B\log\frac{2B-v}{v}\,dv
       =\frac{y}{2\pi}\big[(2B-1)\log(2B-1)-2B\log B\big].           \tag{8}
\]
We used \(1<v<s<X<B\); the positive kernel increases when \(s\) is increased to \(B\). The same upper bound applies to irregular node sets by extracting a weak empirical limit, whose density respects the lattice cap. Exponential cancellation beyond \(\rho(2-B)\) is required by the Gaussian switch in (7). For \(1<B\le7/4\), put \(t=(B-v)/B\) and use \(\log((1+t)/(1-t))\le2t/(1-t^2)\). The integral in (8) is at most \(B(B-1)^2/(2B-1)\), increasing with \(B\). Since \(y<5\pi/2\), (8) is strictly less than \((5/4)(63/160)=63/128\), while \(\rho(2-B)>1/2\). Thus this route cannot reach \(B\le7/4\) using value-only universal prediction separately on the two fixed phase lists, even with optimal scalar reconstruction and unrestricted physical coefficient sizes. The obstruction concerns the bounded analytic class used by that interpolation argument. Further specific information about the canonical jump could permit cancellations outside this class.
