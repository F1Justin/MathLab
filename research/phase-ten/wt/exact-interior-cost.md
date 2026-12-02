# The full WT cost at a prescribed interior autocorrelation

Let \(A=w_* *\widetilde w_*\), \(w_*(t)=2(1-t)\mathbf1_{[0,1]}(t)\), and use \(\widehat f(\xi)=\int e^{-i\xi t}f(t)\,dt\). A target \(B\) in this note is real, even, nonnegative, \(B-A\in C_c^\infty(-1,1)\), \(\int B=1\), \(B(0)=4/3\), and \(\widehat B(\xi)>0\) for all real \(\xi\). Define
\[
 \mathcal C(B)=\lim_{\epsilon\downarrow0}\inf
 \left\{\alpha\beta-\tfrac89:\ \|V*V-B\|_1\le\epsilon,\ 
 (V,\text{table})\text{ complete and normalized}\right\}.               \tag{1}
\]
The infimum includes bounded real even single windows of unrestricted finite radius, exact mass one and energy \(4/3\), pointwise nonnegative autocorrelation, and every admissible table, including randomized tables. The limit exists by monotonicity.

For every fixed real even \(E\in C_c^\infty(-1,1)\) with \(\int E=E(0)=0\), and **every sufficiently small fixed real** \(\eta\), the target \(B=A+\eta E\) satisfies
\[
 \boxed{\displaystyle
   \mathcal C(B)=\mathcal S(B):=\frac4{3\pi}
       \int_{\mathbb R}\frac{R(\xi)-1-\log R(\xi)}{\xi^2}\,d\xi,\qquad
                R=\frac{\widehat B}{\widehat A}.}                      \tag{2}
\]
Here \(R(0)=1\), \(R'(0)=0\), and \(R-1\) decreases rapidly at real infinity. In (1) the realizing finite tables can achieve convergence of the autocorrelations in uniform and first-moment weighted \(L^1\) norms, with exterior first moment tending to zero. The lower bound requires only the \(L^1\) in (1).

For every target in the full class above, \(\mathcal C(B)\le\mathcal S(B)\). We give a necessary and sufficient condition for equality. Let \(K=\sum_{\ell\ge0}U^{*\ell}\), \(U=\mathbf1_{[0,1)}\,dt\), be the one-sided renewal measure. Split the real even inverse Fourier transform of \(\log R\) into its restrictions \(\ell_+,\ell_-\) to the positive and negative half-lines. Define the convolution exponentials and the one-sided measure
\[
 f_\pm=\exp_*(\ell_\pm),\qquad p=f_+^{-1}=\exp_*(-\ell_+),\qquad
                    \mu=K*p .
\]
Then
\[
              \mathcal C(B)=\mathcal S(B)\quad
                    \Longleftrightarrow\quad \mu\ge0.                  \tag{3}
\]
When \(\mu\ge0\), all complete normalized tables, with any actual window autocorrelation \(C=V*V\), satisfy the global bound
\[
 \Delta\ge\mathcal S(B)
     +\frac4{3\pi}\int_{\mathbb R}
       \frac{(\widehat C-\widehat B)(1-\widehat A/\widehat B)}
            {\xi^2\widehat A}\,d\xi
     +\frac43 D_C,\qquad
 D_C=\int_1^\infty C(s)K([0,s-1])\,ds .                               \tag{4}
\]
All terms in the frequency integral are real. Its multiplier is integrable, so it is continuous in the \(L^1\) distance of the actual autocorrelation from \(B\).

## Causal factors and a covering shoulder

The ramp transform gives \(\widehat A(\xi)\asymp(1+|\xi|)^{-2}\) on the real line, and the analogous upper and lower modulus bounds on a fixed narrow strip, by its explicit formula and nonvanishing on the real axis. Thus \(R-1\) decreases faster than every polynomial there. For a fixed target reduce the strip until \(R\) is bounded away from zero there, using its positive real minimum and its uniform limit one at horizontal infinity. The continuation of the real branch of \(\log R\) has the same rapid decrease. Its inverse Fourier transform \(\ell\) is smooth, real, even and exponentially decreasing with all derivatives. Moreover \(\int_0^\infty\ell=\int_{-\infty}^0\ell=0\), by \(R(0)=1\). Splitting \(\ell\) and exponentiating gives real finite measures \(f_\pm\) of mass one, equal to \(\delta_0\) plus exponentially decreasing bounded densities on their respective half-lines. The same holds for their inverses. This follows by absolute convergence of the convolution exponential in exponentially weighted \(L^1\), bounding one factor of each nonconstant power in exponentially weighted \(L^\infty\). In particular \(f_-=\widetilde f_+\), \(\widehat f_+\widehat f_-=R\), and \(|\widehat f_+|^2=R\).

For a fixed direction \(E\) at small \(\eta\), \(R=1+\eta\widehat E/\widehat A\), and the weighted density norms just used are \(O_E(|\eta|)\) for \(f_\pm-\delta_0\) and their inverse differences. In that range \(B\ge0\) because the compact support of \(E\) lies strictly inside the positive region of \(A\), and \(R>0\) on the real line.

Write \(K=\delta_0+(2+g_0(s))\mathbf1_{s\ge0}\,ds\), where \(1\le2+g_0\le e\), \(|g_0(s)|\le C2^{-s}\). The measure
\[
                         \lambda=(\mu-K)/2=K*(p-\delta_0)/2
\]
has a bounded exponentially decreasing density on the positive half-line and no atom. Indeed the density \(k=p-\delta_0\) is exponentially bounded, causal and of integral zero. For \(s\ge0\), its convolution with the step is \(-\int_s^\infty k(t)dt\). Its convolution with the integrable renewal remainder has a fixed exponential bound, on decreasing the rate if needed. For \(B=A+\eta E\), \(\|\lambda\|_\infty+\|\lambda\|_1=O_E(|\eta|)\). Thus the atom of \(\mu\) is exactly one and its density on the entire positive half-line is at least \(1-C_E|\eta|\). This proves \(\mu\ge0\) for all sufficiently small \(|\eta|\).

Let \(W_B\) have real positive Fourier transform \(\sqrt{\widehat B}\). It is the even canonical ramp root \(W\) convolved with \(\exp_*(\ell/2)\), so it has mass one, energy \(4/3\), and exponential weighted \(L^1,L^2\) bounds at some positive rate. It is exponentially bounded outside a fixed central interval, by the same property of \(W\) and the bounded exponential density of the extra factor. Define on the centered full line
\[
  \Omega_B=K*W_B/2,\qquad P_B=W_B*\mu/2,\qquad d_B=P_B-\Omega_B=W_B*\lambda .
\]
The bounded density of \(K\), the finite exponentially decaying factors and their absolute moments justify all associative convolutions, e.g. by testing on compact intervals and applying Fubini. In particular
\[
       W_B*P_B=(K*A/2)*f_-=1\quad\text{on }[0,\infty).                 \tag{5}
\]
Here \(K*A/2=1\) on the positive half-line, while \(f_-\) has mass one and negative support. The residual \(d_B\) is bounded and exponentially decreasing, by convolution against the weighted \(L^\infty\) density of \(\lambda\). Also \(\Omega_B-\mathbf1_{[0,\infty)}\) is \(L^2\) with exponentially bounded tails by the decomposition into the atom, step and exponentially decreasing renewal remainder. These properties will permit finite tables.

## A dual bound for every finite table

Given an arbitrary normalized feasible window \(V\) and its table, the mean-table and reflection reduction gives a deterministic symmetric shoulder at no higher cost. In centered full-line coordinates put \(d=P-K*V/2\), \(F=V*P-1\) on \([0,\infty)\), and \(H_C=K*(C-A)/2\). Then \(F=V*d+H_C\ge0\). The [normalized slack identity](../../phase-nine/wt/feasible-windows.md) reads
\[
       \tfrac34\Delta \ge 2\left(\|d\|_2^2+\int F\,dK\right)+D_C,       \tag{6}
\]
with equality for a deterministic symmetric table at its actual budgets. The evenness of \(V\) gives the exact square completion
\[
 \begin{split}
 \|d\|_2^2+\int F\,dK
       &=\|d-V*\lambda\|_2^2+\int F\,d\mu+\mathcal L_\lambda(C),\\
 \mathcal L_\lambda(C)
       &=-\iint C(s-t)\,d\lambda(s)d\lambda(t)
         -\int K*(C-A)(s)\,d\lambda(s).                                \tag{7}
 \end{split}
\]
Indeed \(\int (V*d)\,d\lambda=\langle d,V*\lambda\rangle\) and \(\|V*\lambda\|_2^2=\iint C(s-t)d\lambda(s)d\lambda(t)\). All the \(\lambda\) pairings are finite, and the original two nonnegative slack terms are finite whenever the table has finite cost. The functional in (7) is affine and continuous in \(L^1\). For its two variable pairings the operator bounds are respectively \(\|\lambda\|_\infty\|\lambda\|_1\) and \(\|\lambda\|_\infty+e\|\lambda\|_1\). At \(C=B\), \(d=d_B\) and \(F=0\), the same algebra gives \(\mathcal L_\lambda(B)=\|d_B\|_2^2\). If \(\mu\ge0\), dropping the first two terms on the right of (7) proves a lower bound for each finite table. In particular approaching \(B\) in \(L^1\) is sufficient for this bound even if the support radii diverge or their exterior moments fail to converge.

For the Fourier form of this affine bound, \(\widehat K=(1-\widehat U)^{-1}\) away from zero, \(i\xi\widehat w_*=2(1-\widehat U)\), and \(\widehat\lambda=\widehat K(\widehat p-1)/2\) away from zero. The real multiplier for \(\mathcal L_\lambda(C)-\mathcal L_\lambda(B)\) is
\[
  -|\widehat\lambda|^2-\Re(\widehat K\,\overline{\widehat\lambda})
       =\tfrac14|\widehat K|^2(1-|\widehat p|^2)
       =\frac{1-\widehat A/\widehat B}{\xi^2\widehat A}.
\]
One can regularize \(K\) by \(e^{-as}K(ds)\), \(a\downarrow0\). Its transform is bounded near zero by \(O((a+|\xi|)^{-1})\) from the nonzero mean of \(U\), and bounded elsewhere uniformly for small \(a\). Each finite \(C-B\) is compactly supported, even and of integral zero. Its transform is \(O(\xi^2)\) at zero and integrable on the line since \(\widehat C=|\widehat V|^2\), \(\widehat B=|\widehat W_B|^2\). Dominated convergence and the bounded renewal density justify the passage on both sides. The resulting displayed multiplier is bounded near zero and rapidly decreasing at infinity.

## The cost integral

Plancherel, \(|\widehat K|^2/4=1/(\xi^2\widehat A)\) away from zero, and \(\widehat B/\widehat A=|\widehat f_+|^2\) give
\[
          \|d_B\|_2^2=\frac1{2\pi}\int_{\mathbb R}
                        \frac{|\widehat f_+(\xi)-1|^2}{\xi^2}\,d\xi .
\]
The real signed measure \(h=f_+-\delta_0-\ell_+\) has positive support, zero mass and zero first moment. The last identity follows by differentiating at zero \(\widehat f_+=\exp(\widehat{\ell_+})\), where \(\widehat f_+(0)=1\). The identity \(\int_{\mathbb R}(1-\cos(\xi t))\,d\xi/\xi^2=\pi|t|\), Fubini and positive support give \(\int \Re\widehat h(\xi)\,d\xi/\xi^2=-\pi\int t\,dh(t)=0\). Thus \(2\Re(\widehat f_+-1)\) may be replaced inside this weighted integral by \(2\Re\widehat{\ell_+}=\log R\). Expanding the squared absolute value proves
\[
                       \tfrac83\|d_B\|_2^2=\mathcal S(B).                \tag{8}
\]
Equations (6)–(8) give (4), hence the lower half of (3) whenever \(\mu\ge0\).

## Finite recovery and the positivity criterion

For a fixed target use the [feasible truncation and finite-cover construction](quadratic-cost.md) on \(W_B,P_B\). Its window argument requires a fixed positive exponential tail rate, \(W_B*W_B=B\ge0\), and a positive lower bound for its real Laplace transform on a compact subinterval of that strip. The last bound follows from \(m_{W_B}(s)^2=\int B(t)\cosh(st)dt\ge1\) and continuity from \(m_{W_B}(0)=1\). These are exactly the hypotheses used there. Consequently, with \(p_r=e^{-c_Br}\), there are smooth bounded mass-one windows \(J\) of radius \(r\) with pointwise nonnegative square and \(J-W_B=O(p_r)\) in \(L^2\) and first-moment weighted \(L^1\). The estimates are uniform over \(B=A+\eta E\) for all sufficiently small \(|\eta|\) by the uniform strip and density estimates above.

Clip \(P_B\) to its two constants at distances \(O_B(r)\) and mollify, with \(L^2\) error \(O(p_r)\) by the exponential tails. The cover differs from its target one by \(O(p_r)\) on the whole positive half-line, using the step plus uniformly \(L^2\) remainder. It is already constant beyond \(D=O_B(r)\). Add a positive multiple \(O(p_r)\) of \(J*\mathbf1_{[-1,D+1]}\) to the shoulder. The window square is pointwise nonnegative and has mass \(1-O(p_r)\) on \([-1,1]\), so this corrects the cover everywhere. Its shoulder norm cost is \(O(p_r\sqrt r)\), and the nonnegative cover surplus has \(K\)-integral \(O_B(rp_r)\). The primitive estimate for the zero-mass difference \(J-W_B\) gives \(\|K*(J-W_B)\|_2=O_B(p_r)\). Dilating the window and shoulder together by \(c_r=\|J\|_2^2/(4/3)=1+O_B(p_r)\) gives exact energy. The residual norm becomes \(\sqrt{c_r}\|d_B\|_2+O_B(p_r\sqrt r)\), by the [renewal dilation estimate](small-shift-cost.md). The actual square differs from \(B\) in weighted \(L^1\) and uniform norm by \(O_B(p_r)\) since \(B\) is compactly supported and Lipschitz. Thus its \(D_C=O_B(p_r)\) by \(K([0,t-1])\le1+et\). Its exterior first moment tends to zero as well. Two reflected copies at the ends of a finite table of declared radius \(O_B(r)\) give both covers and equality in (6). Taking \(r\to\infty\) proves \(\mathcal C(B)\le\mathcal S(B)\), independent of the sign of \(\mu\).

If \(\mu\) fails to be nonnegative, its atom at zero is positive, and its remaining density is bounded. There is a nonnegative \(z\in C_c^\infty(0,\infty)\) with \(\int z\,d\mu<0\), by regularity of locally finite measures. Define the real \(w\) by \(\widehat w=\widehat z/\sqrt{\widehat B}\). Its transform decreases rapidly on a fixed strip, by the same lower ramp and ratio bounds, so \(w\) is smooth, exponentially decreasing and belongs to \(L^2\). The infinite shoulder \(P_B+a w\) has positive-half-line cover \(1+a z\) for every \(a>0\). Its cost inside the parentheses in (6) is exactly
\[
              \|d_B\|_2^2+a\int z\,d\mu+a^2\|w\|_2^2 .
\]
This uses \(d_B=W_B*\lambda\) and \(W_B*w=z\). Choose a fixed small \(a>0\) so the displayed value is strictly smaller than \(\|d_B\|_2^2\). The same finite-recovery procedure now compares the temporary cover to \(1+a z\), with defect \(O_B(p_r)\) and the same nonnegative correction. Its excess converges in \(K\)-integral to \(a\int z\,dK\). The difference from \(a z\) before dilation has \(K\)-integral in absolute value \(O_B(rp_r)\), and \(z(\cdot/c_r)\to z\) uniformly on a fixed compact interval after dilation. The new limiting residual norm is \(\|d_B+a w\|_2\). This proves \(\mathcal C(B)<\mathcal S(B)\) in this case, completing (3).

In a small fixed direction the multiplier in (4) has \(L^1\) norm \(O_E(|\eta|)\). Therefore an autocorrelation error \(o(|\eta|)\) relative to \(A+\eta E\) changes the certified lower bound by \(o(\eta^2)\). Expanding \(R-1-\log R\) gives the [optimal directional quadratic coefficient](directional-quadratic-cost.md), and also every higher coefficient of the prescribed-target limiting cost. For example the cubic term is \(-4\eta^3/(9\pi)\int(\widehat E/\widehat A)^3\,d\xi/\xi^2\). Taking \(r\) a sufficiently large multiple of \(\log(1/|\eta|)\) makes the finite recovery error smaller than any prescribed power of \(|\eta|\).
