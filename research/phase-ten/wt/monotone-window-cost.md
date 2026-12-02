# Exact optimal full WT cost for every compact decreasing window

Let \(u\) be a bounded nonincreasing probability density on \([0,\infty)\) with compact support, extended by zero on the negative half-line. Choose its essential left support endpoint as the origin. Write \(m=\int_0^\infty t u(t)\,dt>0\), \(\beta=\|u\|_2^2\). In the original WT law center the window by translation and permit the table to use both shoulders. Its optimal actual surplus and product satisfy
\[
                  \boxed{\alpha_{\rm tab}=2m,\qquad
                     \inf\alpha\beta=2m\|u\|_2^2.}                     \tag{1}
\]
This includes windows with jumps and windows with real Fourier zeros. Joint reflection of the window and table preserves the optimum. Any other finite compact window law giving the same autocorrelation has the same result.

In particular, with \(\ell=3m\) and \(w_\ell(t)=2(1-t/\ell)_+/\ell\) on the positive half-line, extended by zero to the left,
\[
    \inf\alpha\beta-\frac89
      =2m\|u-w_\ell\|_2^2+
              \frac{8m}{\ell^2}\int_\ell^\infty(t-\ell)u(t)\,dt .      \tag{2}
\]
Thus the only equality windows in this class are the linear ramps, up to scale, translation and reflection.

## The boundary renewal measure

Use the nonincreasing right-continuous representative of \(u\), and put \(d=u(0+)>0\). There is a compactly supported positive random variable \(X\) with \(u(t)=d\,\Pr(X>t)\) for \(t\ge0\). Its law is \(\Lambda=-du/d\) on \((0,\infty)\), including the possible drop at the far endpoint. The mean \(m_1=\mathbb E X=1/d\) and second moment \(m_2=\mathbb E X^2=2m/d\) follow by tail integration.

First assume \(\Lambda\) has a smooth density compactly supported in \((0,\infty)\). With \(K_\Lambda=\sum_{n\ge0}\Lambda^{*n}\), define the positive measure \(\mu=2K_\Lambda/d\). In distributions \(u'=d(\delta_0-\Lambda)\), which gives
\[
                  u*\mu/2=\mathbf1_{[0,\infty)},\qquad
                  B*\mu/2=1\quad\hbox{on }[0,\infty),
                  \qquad B=u*\widetilde u .
\]
For the first formula differentiate and use positive support. For the second use that \(\widetilde u\) is of mass one and supported on the negative half-line.

This renewal measure has a single endpoint atom and an exponentially decreasing density correction to \(2\,dt\) on the positive half-line. To check this directly, write \(P(z)=\int e^{-zt}d\Lambda(t)\). On the imaginary axis \(|P(iy)|<1\) for \(y\ne0\), and \(P\) decreases rapidly at vertical infinity in a fixed bounded real strip. Thus a smaller strip about the imaginary axis has no zero of \(1-P\) apart from its simple zero at zero. For \(\Re z>0\) the Laplace transform of \(K_\Lambda-\delta_0\) is \(P/(1-P)\). Subtract \(1/[m_1 z(1+z)]\), the transform of \(m_1^{-1}(1-e^{-t})\mathbf1_{t>0}\). The result extends analytically through zero and is \(O((1+|\Im z|)^{-2})\) in a smaller strip avoiding \(-1\). Inversion on a shifted vertical line gives an exponential tail. Expanding the transform of \(\mu\) at zero now evaluates the total mass of its finite boundary correction:
\[
 \mu=2\mathbf1_{(0,\infty)}\,dt+\sigma,\qquad
 \widehat{\mu}_{\rm Lap}(z)
   =\frac{2}{d(1-P(z))}
   =\frac2z+\frac{m_2}{d m_1^2}+O(z)
   =\frac2z+2m+O(z),\qquad \sigma(\mathbb R)=2m .
\]

On \([0,L]\) use \(\mu/2\) on the left half and its reflection on the right half. This positive trial measure has mass \(L+2m+O_u(e^{-cL})\). It differs in total variation by \(O_u(e^{-cL})\) from \((\mu+\mu^\leftarrow)/2-dt\), whose \(B\)-potential is exactly one on the whole interval by the one-sided identities. The energy is therefore the trial mass plus \(O_u(Le^{-cL})\). Normalizing the trial to a probability gives one capacity bound, and pairing its potential with any probability on the interval gives the other by energy Cauchy–Schwarz. Consequently
\[
                 \operatorname{Cap}_B([0,L])=L+2m+O_u(Le^{-cL}).
\]
The [fixed-law interval-capacity theorem](interval-capacity-and-window-laws.md) gives (1) in this case.

## Approximation of arbitrary decreasing windows

For a common support radius \(r\) and energy bound \(\beta_0\), the \(O(1/L)\) in the fixed-law capacity theorem can be taken uniform over single windows. In its splice proof the local cover discrepancy uses \(\|u\|_2\le\sqrt{\beta_0}\), the energy and interval-average bounds use \(\|u\|_1\le\sqrt{2r\beta_0}\), and the global squared deviation from the plateau is at most \(2r\). The local cut lengths and number of disjoint candidate cuts use only \(r\). These are all constants entering the reciprocal sum. Thus if \(B_j\to B\) uniformly for such windows, their optimum surpluses converge. In detail the probability energy minima on a fixed interval differ by at most \(\|B_j-B\|_\infty\), while both capacities are at most \(L+2r\). Hence
\[
             |\alpha_{\rm tab}(B_j)-\alpha_{\rm tab}(B)|
            \le 2C_{r,\beta_0}/L+(L+2r)^2\|B_j-B\|_\infty
\]
for all sufficiently large \(L\). One can first fix \(L\) and then let it tend to infinity.

Approximate \(X\) by variables \(X_j\) having smooth densities compactly supported in a fixed bounded positive interval, allowing the lower endpoints of their supports to approach zero. For example, add an independent smooth nonnegative variable of size \(1/j\) supported in \([1/j,2/j]\). Then \(X_j\to X\) almost surely with common bounded support. Define \(u_j(t)=\Pr(X_j>t)/\mathbb E X_j\). These functions converge to \(u\) in \(L^2\) by dominated convergence at the continuity points of the monotone limit. Their first moments tend to \(m\), and their autocorrelations converge uniformly by \(L^2\) Cauchy–Schwarz. The capacity continuity just proved passes (1) to every window in the theorem.

Finally, \(u\) and \(w_\ell\) have the same mass and first moment, \(\|w_\ell\|_2^2=4/(3\ell)\), and \(2m\|w_\ell\|_2^2=8/9\). In their inner product the affine ramp continued to the full positive half-line pairs to zero with \(u-w_\ell\). Removing its negative continuation leaves \(\langle w_\ell,u-w_\ell\rangle=(2/\ell^2)\int_\ell^\infty(t-\ell)u(t)dt\). Expanding the squared norm proves (2).

## Finite attainment and the two limiting shoulders

Use causal coordinates for the fixed window, and let \(P_L,P_R\) denote a finite table's two shoulders, both oriented to rise from zero to one. Their required covers on \([0,\infty)\) are \(u*P_L\) and \(\widetilde u*P_R\), respectively. Translating a centered window to these coordinates translates the two shoulder arguments in opposite directions, preserving the sum of their squared energy surpluses. With \(H=\mathbf1_{[0,\infty)}\), define a real \(P_*\) by
\[
   P_*=H+p,\qquad
   \widehat p(\xi)=
     \frac{\overline{\widehat u(\xi)}/\widehat u(\xi)-1}{i\xi}.
\]
The values at isolated zeros of \(\widehat u\) do not affect the \(L^2\) inverse. The quotient has modulus one, and \(\widehat p\) is bounded near zero and \(O(1/|\xi|)\) at infinity. Every finite feasible pair satisfies
\[
           \alpha-2m\ \ge\ \|P_L-P_*\|_2^2+\|P_R-H\|_2^2.             \tag{3}
\]
In particular both limiting shoulders are unique. The window has a finite table attaining its optimum exactly **if and only if it is uniform on an interval**.

First use the smooth waiting law from the first part of the proof. Its positive measure \(\mu\) gives \(P_L^*=\widetilde u*\mu/2\) and \(P_R^*=u*\mu/2=H\). Both covers are precisely one on the required half-line. The first shoulder has exponential tails about its constants, and \(u*P_L^*=\widetilde u*H\) on the entire real line. Since \(\widehat u(\xi)\ne0\) for real \(\xi\) in this smooth waiting case, differentiation and division give \(P_L^*=P_*\).

The squared table surplus of this limiting pair is \(2m\). Here is a direct verification. Write \(\phi=\overline{\widehat u}/\widehat u\), with \(\phi(0)=1\). Since \(|\phi|=1\), Plancherel gives \(\|P_*(x)-P_*(x-D)\|_2^2=D\) by applying this multiplier to \(\mathbf1_{[0,D]}\). Expand \(P_*=H+p\) and let \(D\to\infty\). Exponential tails of \(p\) give
\[
           \|p\|_2^2+\int_0^\infty p-\int_{-\infty}^0p=0 .
\]
Thus \(\int(P_*^2-H)=\int p=\widehat p(0)=2m\), the last equality by differentiating \(\widehat u(\xi)=1-im\xi+O(\xi^2)\). The other limiting shoulder \(H\) has zero surplus in these coordinates.

For any finite feasible pair the total excess above these two squared shoulder energies is at least the sum of the squared differences in (3). Indeed the left cross term is
\[
      2\int P_L^*(P_L-P_L^*)=
          \int_{[0,\infty)}(u*P_L-1)\,d\mu\ge0
\]
by even reflection in convolution and the exact reference cover. The right cross term has the analogous expression with \(\widetilde u\). Absolute Fubini follows from compact support of \(u\), bounded local mass of \(\mu\) and the integrable tails of the finite-shoulder differences in this smooth case.

For a general decreasing window approximate by the smooth \(u_j\) already constructed. For each fixed feasible finite pair \(P_L,P_R\), using it with \(u_j\) changes either cover by \(O(\|u_j-u\|_1)\) in uniform norm. All possible deficits lie in a common bounded interval \([0,D]\). If all windows lie in \([0,T]\), correct the left shoulder by a multiple \(O(\|u_j-u\|_1)\) of \(\widetilde u_j*\mathbf1_{[-T,D+T]}\) and the right shoulder by the same multiple of \(u_j*\mathbf1_{[-T,D+T]}\). Their cover increments are nonnegative everywhere and equal the chosen multiple on \([0,D]\). The repaired shoulders converge in \(L^2\) relative to the original pair, with surpluses converging to \(\alpha\), since the corrections have uniformly bounded support. A larger common declaration accommodates the corrections. The formulas for \(\widehat p_j\) converge pointwise to \(\widehat p\) outside a discrete set. They are \(O(1)\) uniformly near zero by the common window support, mass one and nonnegativity, and are bounded by \(2/|\xi|\) elsewhere. Plancherel and dominated convergence give \(p_j\to p\) in \(L^2\). Passing (3) from the smooth case proves it as stated.

If a finite table attains its optimum, (3) makes \(P_L=P_*\) and \(P_R=H\). The distribution \(P_L'\) is then compactly supported, with \(\widehat{P_L'}=\phi\) almost everywhere on the real line. Consequently \(P_L'*\widetilde{P_L'}=\delta_0\). To check the resulting rigidity directly, the entire transform \(D(z)=\widehat{P_L'}(z)\) obeys \(D(z)D(-z)=1\) by reality and analytic continuation. Both \(D\) and its reciprocal have a bound \(C(1+|z|)^k e^{T|\Im z|}\) by compact support. An entire logarithm of \(D\) therefore has real part of at most linear growth in absolute value. Its second derivatives vanish by the interior harmonic derivative bound on disks of radius tending to infinity. The logarithm is affine, and modulus one on the real axis and \(D(0)=1\) give \(D(z)=e^{-iaz}\) for a real \(a\). Hence \(P_L'\) is a translated unit point mass. Thus \(\widetilde u=u*P_L'\) is a translate of \(u\). A nonincreasing compact density symmetric after translation is uniform on its support interval. Conversely a uniform window has two finite step shoulders attaining (1), as in the [box calculation](table-horizon-rate.md).
