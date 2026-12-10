# The next constant of the upper envelope

Put \(r=W(n)\) and use \(J(n)\) for the largest size threshold with a nonreal root, with \(J(n)=0\) if none exists. For a row with threshold \(j\) define
\[
 H_n=\frac{j-\frac12r^{3/2}+\frac38\sqrt r\log r}{\sqrt r},
 \qquad H_* = \frac{\pi^2}{6}-\frac14+\frac34\log\frac32 .
\]

**Theorem.** For every \(H>H_*\), eventually every integer threshold \(j\ge\tfrac12 r^{3/2}-\tfrac38\sqrt r\log r+H\sqrt r\) has only simple negative roots. For every \(H<H_*\) there are infinitely many rows with \(j=\tfrac12 r^{3/2}-\tfrac38\sqrt r\log r+H\sqrt r+O(1)\) and at least \(c_H n/r^{7/2}\) simple nonreal roots. In particular
\[
 \limsup_{n\to\infty}
 \frac{J(n)-\tfrac12 W(n)^{3/2}+\tfrac38\sqrt{W(n)}\log W(n)}{\sqrt{W(n)}}=H_* .
\]

This refines the [sharp logarithmic correction](sharp-upper-envelope.md). The two optimizations are over the outer coefficient saddle and its near-half-integer phase. To compute the constant, retain the order \(1/r\) terms in the Fourier actions after both saddle substitutions.

**Phase refinement.** At the same threshold scale put \(\tau_n=\sqrt r(\{j/r\}-1/2)+\tfrac14\log r\). If \(H_n\to H\) and \(\tau_n\to\tau\in\mathbb R\), the strict boundary is
\[
 \mathcal H(\tau)=\frac12+\frac{\pi^2}{6}
  -\min_{c\in\mathbb R}\left\{\frac34c+\frac12e^{-c}
               +(\tau+c/2-1/2)^2\right\}.                    \tag{8}
\]
For \(H>\mathcal H(\tau)\) every sufficiently late row has only simple negative roots. For \(H<\mathcal H(\tau)\) every sufficiently late row has at least \(c_{H,\tau} n/r^{7/2}\) simple nonreal roots. The minimizing \(c\) is \(W(e^{2\tau+1/2})-2\tau-1/2\). If \(|\tau_n|\to\infty\) with \(H_n\) bounded, the rows are eventually simple and negative-rooted.

## Relevant outer saddles

Use the definitions of \(s,k,m,\sigma^2,d,\nu,H(z)\) from the [outer coefficient argument](strict-real-region.md), where \(H(z)\) is the marked-tail factor. For the upper bound, the previously covered ranges reduce the proof to \(H_n\ge H\), \(H_n=O(\log r)\), \(s/r\to1\), \(d\to0\), and \(kd,d(\lfloor n/j\rfloor-k)\to\infty\). The inner circles and the outer cases of positive or infinite limiting curvature are as in the [published proof and supplement](../../../../papers/editions/growing-blocks/growing-blocks-proofs.tex). Put \(v=r-s\), \(c=v-\tfrac12\log r\), \(\rho=\psi'(k+1)/d\), and \(K=d(1+\rho)\). Here \(\psi'\) is the trigamma function.

Only bounded \(c\) needs a new comparison. In the unbounded cases apply the absolute period-loss comparison of the published endpoint proof. Its required margin comes from \(4K\sigma^2/s^3\) and must dominate the existing error \(O(r^{-1}+\rho^2)\). If \(v=O(\log r)\), expansion gives
\[
 4K\sigma^2/s^3=1+\rho+(3c+4H_n)(1+\rho)/r+O((\log r)^2/r^2),
\]
using \(j+\nu(s)=j(1+O(r^{-2}))\). When \(c\to-\infty\), the bound \(\rho\gg e^{-v}/\sqrt r=e^{-c}/r\) makes \(\rho\) dominate \((1+|c|)/r\). When \(c\to+\infty\), the two positive terms \(\rho\) and \(3c/r\) suffice. For \(v/\log r\to\infty\), the factor \((r/s)^3\ge1+3v/r\) gives a margin of order \(\rho+v/r\), since \(s/r\to1\). These comparisons permit the same absolute-error argument for every subsequence outside bounded \(c\).

For bounded \(c\), write \(\lambda=j+\nu(s)\), \(b_s^2=j^2/s^3\). The saddle equation gives
\[
 \sigma^2\sim s^2e^s\sim n\sqrt r\,e^{-c},\quad
 k\sim n/j,\quad d\asymp r^{5/2}/n,\quad
 \rho=\frac{2e^{-c}+o(1)}{r},\quad
 b_s^2=\frac14+\frac{H_n+3c/4}{r}+o(r^{-1}) .             \tag{1}
\]
All estimates in this regime are uniform for bounded \(c\). The last expansion allows \(H_n=O(\log r)\). If the local phase \(\{j/s\}\) stays away from \(1/2\), the strict phase comparison already gives a fixed margin. We therefore take \(\Delta=\{j/s\}-1/2\to0\).

## The actions to order \(1/r\)

Let \(w\) be the coefficient variable in \(\log(z/s)\), write \(Z=\lambda w\), and write \(u=dh\) for a displacement \(h\) of the coefficient index. Remove the constant and linear terms from the central value at \(h=0\), as in the centered Fourier sum. At angular period \(\ell\) remove the explicit carrier \(ij\theta_\ell h\), \(\theta_\ell=2\pi\ell/s\). Adding the Fourier tilt means adding \(u\zeta\) to the scaled action, where \(\zeta=\gamma+iq\) with real radius tilt \(\gamma\) and carrier-adjusted frequency \(q\).

The central scaled action before adding the tilt is
\[
 Q_0(Z,u)=\tfrac12 Z^2+uZ-\tfrac12\rho u^2
                  +A_3 Z^3/6+A_4 Z^4/24+O(r^{-3/2}),\tag{2}
\]
on fixed complex disks in \(Z,u\). Here \(A_3\sqrt r\to2\), \(A_4 r\to4\). For the Bell part the coefficients are its third and fourth angular cumulants divided by \(\lambda\sigma^2\) and \(\lambda^2\sigma^2\); adding the cumulants of \(k\log H\) gives the same limits. The linear \(Z\) term vanishes by the positive saddle equation. Dependence on \(h\) contributes exactly \(uZ\) to first order in \(Z\); its remaining terms are \(O((s/j)\lambda^{-2})\) on these disks. The fifth cumulant divided by \(\lambda^3\sigma^2\) is \(O(r^{-3/2})\) on the disk, giving the stated Taylor remainder. The gamma remainder costs \(O(\rho^2)=O(r^{-2})\) after scaling, and the logarithms of the angular and Fourier Gaussian normalizations cost \(O(rd)=o(r^{-B})\) for each fixed \(B\). The latter bound also covers the difference between centering at the full Gaussian-corrected log coefficient derivative and centering at the exponent derivative.

Set \(p_\ell=2\pi\ell\) and \(B_r=d e^s/\lambda\), so \(B_r\sqrt r\to1/2\). For \(\ell=\pm1\) the corresponding action is
\[
 Q_\ell(Z,u)=Q_0(Z,u)+D_\ell+B_r(ip_\ell-p_\ell^2/2)Z
                        +O(r^{-1}|Z|^2)+o(r^{-1}),\tag{3}
\]
where \(D_\ell\) is independent of \(Z,u\) and
\[
 \Re D_\ell=-p_\ell^2 b_s^2/2
                  +\frac{\pi^2/2+\pi^4/2}{r}+o(r^{-1}).\tag{4}
\]
Indeed, at \(w=0\) the real Bell increment divided by \(e^s\) is \(-p_\ell^2/(2s)+p_\ell^4/(8s^2)+O(s^{-3})\), by expanding \(\exp(s(e^{ip_\ell/s}-1))\). The scale is \(d e^s=b_s^2s(1-1/s+O(r^{-2}))\). Its \(w\)-derivative is \(e^s(ip_\ell-p_\ell^2/2+O(s^{-1}))\) and its second derivative on the fixed \(Z\)-disk is \(O(s e^s)\) in \(w\), proving the linear and quadratic terms. The real \(H(z)\) loss at \(w=0\) is \(O(dk V(s)/s^2)=O(r^{-3/2})\), where \(V\) is its variance. Its increments after that point cost \(O(r^{-2}|Z|+r^{-3/2}|u|)\). Imaginary constants are included in \(D_\ell\). These estimates follow from \(\log H(s e^w)=O(s/j)\) with the same bound on each fixed logarithmic derivative in a neighborhood of the arc. All Taylor remainder bounds used here hold on slightly larger fixed disks, so Cauchy's estimates also give the needed differentiated bounds.

The exact angular saddle at fixed \(u\), followed by the Fourier saddle, is the joint stationary point of \(Q_\ell(Z,u)+u\zeta\) up to exponentially small scaled errors from the Gaussian factors. The leading Hessian in \((Z,u)\) is \(\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)\). Analytic inversion gives a point near \((Z,u)=(-\zeta,\zeta)\), and elimination of the angular variable yields the coefficient curvature \(-1+o(1)\) in scaled units. The two-stage Gaussian contour estimates are the ones in the [nonreal-side proof](first-half-boundary.md#the-nonreal-side), with the half-integer residue rectangle also valid for the secondary pieces. Their vertical edges and the omitted coefficient and angular tails have a fixed scaled exponential loss. In particular, when the principal frequency is near zero one can use the fixed-height rectangle and then move the retained horizontal integral through its saddle. This is the [two-frequency contour](../../../priority-frontier/partitions/discrete_saddle_circles.md#two-neighbouring-fourier-frequencies).

For explicit values, temporarily omit \(-\rho u^2/2\) and the errors in (2). The \(u\)-stationary equation fixes \(Z=-\zeta\) exactly, and the value is the \(Z\)-only part at \(-\zeta\). Restoring the factorial quadratic changes the value at first order by \(-\rho\zeta^2/2+o(r^{-1})\), since the old \(u\)-stationary coordinate is \(\zeta+O(r^{-1/2})\). Thus the scaled central Fourier action is
\[
 S_0(\zeta)=\zeta^2/2-A_3\zeta^3/6+A_4\zeta^4/24-\rho\zeta^2/2+o(r^{-1}).\tag{5}
\]
For \(\ell=\pm1\), the same reasoning with the additional \(Z\)-only terms gives
\[
 S_\ell(\zeta)=S_0(\zeta)+D_\ell-B_r(ip_\ell-p_\ell^2/2)\zeta
                    +O(r^{-1}|\zeta|^2)+o(r^{-1}).\tag{6}
\]
In (6) the quadratic remainder is holomorphic after taking the Taylor expansion of the \(Z\)-only terms, and its derivative is \(O(r^{-1}|\zeta|)\) on smaller disks. The other remainders have derivatives \(o(r^{-1})\). Eliminating \(u\) this way retains the angular saddle displacement and the Fourier displacement together, which is necessary at this precision.

## Optimizing the comparison

At \(\omega=\pi\) the central frequency is \(q_0=\pi\); the first secondary frequencies are \(q_\ell=p_\ell\Delta\). Allow either \(\gamma=0\) or the real tilt chosen by the central phase condition for a prescribed circle. Equation (5) implies \(\gamma=O(r^{-1/2})\) for that choice, since the scaled phase at \(\gamma=0\) is \(O(r^{-1/2})\) and its derivative tends to \(\pi\). The term linear in \(\gamma\) in the real central correction is \(A_3\gamma\pi^2/2\), while in (6) it is \(B_r p_\ell^2\gamma/2\). They cancel up to \(o(r^{-1})\), because both coefficients are \((\pi^2+o(1))/\sqrt r\). The common \(\gamma^2/2\) cancels exactly. The real cubic and quartic errors in the secondary at \(q_\ell=o(1)\) contribute \(o(r^{-1})\). By (1), (4)–(6) the height of the central term minus either first secondary, multiplied by \(r/(2\pi^2)\), is
\[
 H_n+\tfrac34 c+\tfrac12 e^{-c}
 +\bigl(\sqrt r\Delta-\sqrt r B_r\bigr)^2
 -\tfrac12-\pi^2/6+o(1).                                  \tag{7}
\]
For example, the secondaries' quadratic phase loss adds \(r\Delta^2\) to this difference, and the secondary linear correction subtracts \(2r B_r\Delta\). Completing the square uses the exact \(B_r\), so (7) is valid even when \(\sqrt r\Delta\) is unbounded.

The function \(3c/4+e^{-c}/2\) is minimized at \(c_* = \log(2/3)\), with value \(3c_*/4+3/4\). Thus (7) is bounded below by \(H_n-H_*+o(1)\). Away from a fixed neighborhood of \(\pi\) the first secondaries lose a fixed amount in scaled action. In that neighborhood the real height of either secondary minus the first primary has derivative \(\pi+o(1)\) with respect to the angle, by (5)–(6) and the frequency differences. Its maximum therefore occurs at \(\pi\). The higher periods lose a fixed scaled amount by their \(\ell^2\) loss. When \(H>H_*\), these uniform comparisons give a gap \(\gg r^{-1}\) in scaled height on the entire semicircle. Since \(rd\to0\), the secondaries are negligible relative to the primary and preserve its right-half-plane count. Together with the previously covered ranks, the successive circle counts exhaust the row with simple negative roots.

## Nonreal rows reaching the bound

Fix \(H<H_*\) and choose \(\epsilon>0\) with \(\epsilon^2<H_*-H\). Use \(c=c_*\) and choose real \(r_*\to\infty\) along which the ratio
\[
  \frac{\tfrac12r_*^{3/2}-\tfrac38\sqrt{r_*}\log r_*+H\sqrt{r_*}}
       {r_*-\tfrac12\log r_*-c_*}
\]
equals an integer plus \(1/2+(1/2+\epsilon)/\sqrt{r_*}\). Existence and rounding of \(n,j,k\) follow as in the [logarithmic extremal construction](sharp-upper-envelope.md). The resulting \(H_n=H+o(1)\), \(c=c_*+o(1)\), and \(\sqrt r\Delta=1/2+\epsilon+o(1)\). Choose \(\gamma=0\). At \(\pi\) either first secondary is ahead by \(2\pi^2(H_*-H-\epsilon^2+o(1))/r\) in scaled height. Its crossing with the primary occurs at a real deficit \(\pi-\omega_c\asymp_H 1/r\).

On a disk of radius a sufficiently small constant times \(\pi-\omega_c\), the positive secondary wins over the negative one. Their real actions at \(\pi\) agree by exact conjugacy. From (6) their real derivative difference there is \(-4\pi\epsilon/\sqrt r+o(r^{-1/2})\). The expansions and the conjugacy give a gap \(\gg_H r^{-3/2}\) throughout the disk, since their difference compares frequencies \(q_-\) and \(-\overline{q_+}\) and hence carries the factor \(\pi-\Re\omega\). The primary alias has gap of order \(r^{-1}\), and all other terms keep their fixed gaps. Only the primary and the winning secondary remain at the crossing. Their action difference has derivative tending to \(\pi\) in scaled units. The [two-term Rouché count](first-half-boundary.md#the-nonreal-side) gives \(\gg_H 1/(rd)\asymp_H n/r^{7/2}\) simple nonreal zeros because the crossing disk avoids the real directions. This proves the subsequence and gives the stated limit superior by taking \(H\) up to \(H_*\).

## Keeping the phase fixed in the optimization

For bounded \(c\) and phase approaching \(1/2\), expand \(j/s-j/r\) to obtain \(\sqrt r\Delta=\tau_n+c/2+o(1)\). Substitution in (7) for finite \(\tau\) gives (8) as the optimizing boundary. The derivative in \(c\) of its minimized expression is \(c/2+\tau+1/4-e^{-c}/2\), strictly increasing. Solving the zero equation gives the stated Lambert \(W\) formula. The strict upper-side proof follows from the uniform positive gap in (7). If \(|\tau_n|\to\infty\) in the half-integer regime, the exact squared term in (7) diverges for bounded \(c\); when the phase stays away from \(1/2\), the earlier fixed phase gap applies instead. The absolute bound for unbounded \(c\) is independent of phase.

On the strict lower side choose a bounded \(c\) sufficiently close to the minimizer that the gap remains negative, and ensure \(\tau+c/2\ne1/2\). Round the coefficient index at \(s_*=r-\tfrac12\log r-c\) as before. The real secondary derivative difference is now \(-4\pi(\tau+c/2-1/2)/\sqrt r+o(r^{-1/2})\). It selects one secondary in the disk to the left of \(\pi\) with the same strict order of separation. The two-term argument therefore applies to every sufficiently late row in the given sequence. Maximizing \(\mathcal H(\tau)\) over \(\tau\) permits the squared term in (8) to vanish and recovers \(H_*\).
