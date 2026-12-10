# A logarithmic boundary shift in the first half of the growing-threshold phase

Let \(r=W(n)\), \(b_n=j/r^{3/2}\), and \(\alpha_n=\{j/r\}\). Suppose \(\alpha_n\to\alpha\in(0,1/2)\) and \(b_n\to b=\sqrt{\alpha(1-\alpha)}\). Put
\[
 \varepsilon_r=\frac{\log r}{\sqrt r},\qquad
 \delta_n=b_n^2-\alpha_n(1-\alpha_n),\qquad
 C_\alpha=\frac32 b(1-2\alpha).
\]

**Theorem.** If \(\liminf\delta_n/\varepsilon_r>C_\alpha\), every sufficiently late row has only simple negative zeros. If \(\limsup\delta_n/\varepsilon_r<C_\alpha\), every sufficiently late row has at least \(c n\log r/r^4\) simple nonreal zeros. In particular, sequences on the limiting equality curve can fail even when \(\delta_n=o(\varepsilon_r)\).

This refines the [strict phase diagram](strict-real-region.md) at \(0<\alpha<1/2\). On the other half of the phase circle and at the half-integer phase, the corresponding logarithmic transition has coefficient zero, as shown below. Finer transition windows require separate estimates.

## The two effects on an outer coefficient circle

Use the saddle notation \(s,\sigma^2,d,k,H\), the analytic coefficient pieces \(A_\ell\), and the coefficient frequencies \(j\theta_\ell=2\pi\ell j/s\) from the [strict-side proof](strict-real-region.md). Put \(v=r-s\). For small curvature at outer indices, set
\[
 K=d+\psi'(k+1),\qquad \rho=\psi'(k+1)/d=o(1),\qquad
 b_s^2=j^2/s^3,\qquad \beta_s=\{j/s\},
\]
where \(\psi'\) is the logarithmic second derivative of the gamma function. Uniformly for \(v\le2\log r+C_0\) with fixed \(C_0\), the phase stays in \((0,1/2)\) for sufficiently large \(r\), and
\[
  b_s^2=b_n^2+O(\log r/r),\qquad
  \beta_s(1-\beta_s)
     =\alpha_n(1-\alpha_n)+(b(1-2\alpha)+o(1))v/\sqrt r .
 \tag{1}
\]
The estimate follows by expanding \(j/s-j/r\) and the quadratic function of the phase.

In this range the proof of the Fourier bound for \(A_\ell\) has scaled error \(O(r^{-1/2}+\rho^2)\) when formulated with \(K\). Here are the needed error bounds. On the complex \(1/K\)-scale, the change of the Bell variance is relatively \(O(s/j)=O(r^{-1/2})\), and the \(H\) contribution and its variation are \(O(1/r)\) relative to the unmarked variance. The gamma quadratic is retained exactly in \(K\), and its third and higher terms cost \(O(\rho^2)\) in the \(K\)-scaled exponent, by the polygamma bounds on \(|h|=O(1/K)=o(k)\). The Gaussian logarithm has negligible scaled variation by Cauchy's estimate. Thus
\[
 K F(h)=-(Kh)^2/2+O(r^{-1/2}+\rho^2)
\]
on the fixed scaled disks used for the Fourier contours. In the noncentral pieces the bounds in (5) of the strict-side proof are \(O(e^s/j+k/j^2+|h|/j)\) before scaling, costing \(O(r^{-1/2})\) after multiplication by \(K\), since \(k/\sigma^2=O(r^{-1/2})\) in the present range. The displacement or the completed-square estimate for the secondary saddle costs \(O(r^{-1})\) after scaling. The exponential comparisons for both the primary and secondary sums therefore have the asserted common error.

The exact real loss \(L_\ell\) in a noncentral arc contains the \(H\)-term as well as the Bell term. Let \(\eta=kV(s)/(s(1+s)e^s)\). The respective losses at \(2\pi\ell/s\) are \(2\pi^2\ell^2(e^s/s)(1+O_\ell(1/s))\) and \(2\pi^2\ell^2(kV(s)/s^2)(1+O_\ell(1/s))\), by Taylor expansion at zero angle. In particular for \(\ell=\pm1\) there is a constant \(c_1>0\) such that
\[
\frac{K L_\ell}{2\pi^2}
       \ \ge\ b_s^2\bigl(1-C/s+c_1(s\eta+\rho)\bigr).
 \tag{2}
\]
Indeed, divide the Bell contribution by \(s(1+s)e^s(1+\eta)\) in \(d\), and the \(H\) contribution by the same quantity. Relative to \(b_s^2\), their factors are respectively \(1+O(1/s+\eta)\) and \(s\eta(1+O(1/s+\eta))\). Here \(\eta=O(e^v/r^3)=O(1/r)\). Then \(K/d=1+\rho\) gives (2). For \(v\ge(3/2+\xi)\log r\), where \(\xi>0\) is fixed, \(k\sim n/j\) and
\[
                  s\eta\asymp e^v/r^2\ge r^{-1/2+\xi}.
 \tag{3}
\]

## The real side

Suppose first that \(\liminf\delta_n/\varepsilon_r>C_\alpha\). Choose \(\xi>0\) small enough that \((3/2+\xi)b(1-2\alpha)\) is strictly smaller than this lower limit. For \(v\le(3/2+\xi)\log r\), (1)–(2) imply
\[
                      K L_{\pm1}/(2\pi^2)-\beta_s(1-\beta_s)
                                      \gg \varepsilon_r+\rho .
 \tag{4}
\]
For \((3/2+\xi)\log r<v\le2\log r+C_0\), (3) makes the positive \(H\)-loss larger than the phase debit \(O(\varepsilon_r)\), and again gives (4). The periods \(|\ell|\ge2\) have a fixed positive separation by \(\|\ell j/s\|(1-\|\ell j/s\|)\le|\ell|\beta_s(1-\beta_s)\) and the quadratic period loss. Equation (4) absorbs the \(O(r^{-1/2}+\rho^2)\) scaled errors, and the separation divided by \(K\) tends to infinity. The primary two-frequency circle count is thus unchanged.

If \(v\ge2\log r+C_0\) and \(s/r\) is bounded below, the \(H\)-loss on the whole complement of the central arc, multiplied by \(d\), is \(\gg\min(e^v/r^2,r)\), by \(k\sim n/j\) and comparison of the two terms of the variance. Take \(C_0\) large to use absolute suppression in this range. The bounded-saddle, small-residual and finite- or large-curvature cases are the ones in the strict-side proof. The central Lambert and Airy count also holds at the limiting equality curve for each fixed bounded amplitude. Each actual Lambert height difference there is strictly smaller than its quadratic bound if the secondary phase differs in absolute value, and otherwise the unmarked loss is already strict. Compactness over finitely many competing periods gives the fixed gap needed for the central count. Joining the counts as in the strict-side proof proves the real part of the theorem.

## The nonreal side

Suppose \(\limsup\delta_n/\varepsilon_r<C_\alpha\). Choose \(k\) by rounding \((n-s_*e^{s_*})/(j+\nu(s_*))\) to the nearest integer, where \(s_*=r-(3/2)\log r\). The residual in the saddle equation is \(O(j)\) and its derivative in \(s\) is \(\asymp n/r^{3/2}\), so \(s=s_*+O(r^3/n)\). In particular \(k\sim n/j\), \(d\asymp r^{7/2}/n\), and \(1/(kd)=O(r^{-2})\). In this case the complementary arc constants satisfy
\[
 d L_\ell=2\pi^2\ell^2 b_s^2+O_\ell(r^{-1/2}).
 \tag{5}
\]
The \(H\)-part here is \(O_\ell(r^{-1/2})\) in scaled units. Let
\[
 \omega_0=\pi(\beta_s+b_s^2/\beta_s),\qquad
             a_r=\pi-\omega_0
                 =\frac{\pi}{\beta_s}\bigl(\beta_s(1-\beta_s)-b_s^2\bigr).
\]
By (1), \(a_r\to0\) and \(a_r\ge c_2\varepsilon_r\). Near \(\omega_0\), the competing coefficient Fourier frequencies are \(\omega\) in period \(0\) and \(\omega-2\pi\beta_s\) in period \(-1\). Both are strictly inside the principal frequency interval at the crossing. The other frequency from period \(0\) and the better frequency from period \(+1\) lose by order \(a_r\) in scaled real action on \(|\omega-\omega_0|<c_3 a_r\), for a small fixed \(c_3>0\). In fact their squared frequencies differ from the corresponding winners by \(4\pi(\pi-\Re\omega)\) for period \(0\) and \(4(\pi-2\pi\beta_s)(\pi-\Re\omega)\) for period \(+1\). The \(|\ell|\ge2\) periods keep a fixed gap. Errors \(O(r^{-1/2})=o(a_r)\) preserve these inequalities.

For clarity the two leading terms have analytic Gaussian expansions on this shrinking disk. In (3) of the strict-side proof, for \(\ell=0,-1\) use the exact analytic saddle of the \(\ell\)-arc. For \(\ell=-1\) it differs from \(w_0(h)\) by \(O((e^s+k/j)/\sigma^2)\), by the derivative and second derivative bounds following (5) there. Moving the arc to its vertical line only adds connectors with loss \(\gg e^s\) at \(\pm\eta/s\). The same uniform Gaussian calculation as for \(A_0(h)\) supplies analytic logarithms of the two coefficient pieces. In particular, on the complex coefficient disk,
\[
 d\bigl(\log A_\ell(h)-f(0)-f'(0)h
          -ij\theta_\ell h+L_\ell-iT_\ell\bigr)
                    =-(dh)^2/2+O_\ell(r^{-1/2})
 \tag{6}
\]
for \(\ell=-1\), and for \(\ell=0\) with \(L_0=T_0=0\). This follows from the complex saddle action estimate (5) of that proof, the \(O(r^{-1})\) scaled correction for moving to the secondary saddle, and the same Gaussian logarithm bounds. Cauchy's estimates give the differentiated versions on smaller fixed coefficient disks.

Now apply the rectangular-residue argument to each leading piece with the stated principal frequency. Shifting the corresponding horizontal Fourier integral through its analytic stationary point in the coefficient index gives a nonzero analytic Gaussian term, by the quadratic curvature from (6). The conjugate or aliased Fourier integrals and the other angular pieces have the lower heights just computed. The coefficient tails and the remote angular arcs have fixed exponential loss. Consequently at \(x=\exp(-f'(0)+i\omega)\) the centered polynomial equals the sum of the two Gaussian terms, up to \(o(1)\) times the sum of their moduli. Write \(\Xi_0,\Xi_{-1}\) for the logarithms of these Gaussian terms. On a fixed complex neighborhood of \(\pi\) for the designated primary branches, their individual saddle actions and curvature logs are analytic, and (5)–(6) give
\[
 d(\Xi_{-1}(\omega)-\Xi_0(\omega)-iT_{-1})
             = 2\pi\beta_s(\omega-\omega_0)+O(r^{-1/2}).
 \tag{7}
\]
Here the linear term is the difference of the two negative squared Fourier frequencies divided by two, less \(2\pi^2 b_s^2\). In this fixed neighborhood the action estimates apply to the designated branches even where the absolute dominance assertion is unavailable. They give a derivative error \(O(r^{-1/2})\) in (7) on a smaller fixed neighborhood.

The real part in (7) has a zero at a real \(\omega_c=\omega_0+O(r^{-1/2})\). The map on the left of (7) is one-to-one on a disk of radius \(c_4 a_r\) about \(\omega_c\), with image containing an imaginary segment of length \(\gg a_r\). The two Gaussian terms cancel at imaginary lattice sites spaced \(2\pi d\) in that coordinate. Small disjoint disks of radius proportional to \(d\) around interior sites have a uniform relative two-term lower bound on their boundaries. Rouché gives one simple zero in each. The disk in \(\omega\) stays away from \(\Re\omega=\pi,0\), so these zeros are nonreal in \(x\) and in \(t\). Their number is \(\gg a_r/d\ge c n\log r/r^4\).

Finally, sequences with \(\delta_n=o(\varepsilon_r)\) exist at each such \(\alpha\). For a growing integer \(j\), choose \(r_*=j/(M+\alpha)\) with \(M\) an integer closest to \(b^{2/3}j^{1/3}-\alpha\), and take \(n\) nearest to \(r_* e^{r_*}\). The resulting phase tends to \(\alpha\) exponentially closely, and \(b_n-b=O(r^{-1/2})=o(\varepsilon_r)\). The nonreal conclusion applies because \(C_\alpha>0\).

## The other open half of the phase circle

**Theorem.** Suppose \(\alpha_n\to\alpha\in(1/2,1)\) and \(b_n\to\sqrt{\alpha(1-\alpha)}\). Use the same \(\delta_n\) and \(\varepsilon_r\). If \(\liminf\delta_n/\varepsilon_r>0\), every sufficiently late row has only simple negative zeros. If \(\limsup\delta_n/\varepsilon_r<0\), every sufficiently late row has at least \(c n\log r/r^{5/2}\) simple nonreal zeros.

For \(v\le2\log r+C_0\) put \(\beta_s=1-\{j/s\}\). The phase drift now decreases \(\beta_s(1-\beta_s)\), because \(j/s\) increases as the saddle moves down. Thus a positive margin of order \(\varepsilon_r\) at \(r\) gives (4) directly from (2). The absolute suppression farther out and the inner fixed-amplitude gap work as before.

For a negative margin of order \(\varepsilon_r\), instead choose \(s_*=r-1\) and round \(k\) in the same saddle equation. Then \(s=s_*+O(r^{3/2}/n)\), \(k\sim(1-e^{-1})n/j\), \(d\asymp r^2/n\), and \(1/(kd)=O(r^{-1/2})\). The phase and \(b_s^2\) move by \(O(r^{-1/2})\) and \(O(r^{-1})\), respectively, which preserve the sign and order of the margin. At this \(s\) equations (5)–(6) again have \(O(r^{-1/2})\) errors, including the gamma quadratic if it is omitted from \(d\). The winning secondary is now period \(+1\), whose principal frequency is \(\omega-2\pi\beta_s\). The other secondary and the primary alias lose in precisely the squared-frequency comparisons used above. The analytic two-term count gives \(\gg\varepsilon_r/d\) simple nonreal zeros, as asserted.

## The half-integer phase

**Theorem.** Suppose \(\alpha_n\to1/2\) and \(b_n\to1/2\), using the same \(\delta_n,\varepsilon_r\). If \(\liminf\delta_n/\varepsilon_r>0\), every sufficiently late row has only simple negative zeros. If \(\limsup\delta_n/\varepsilon_r<0\), every sufficiently late row has at least \(c n/r^{5/2}\) simple nonreal zeros.

For \(v\le2\log r+C_0\) the change in \(\beta_s(1-\beta_s)\) from the phase at \(r\) is \(O(|\alpha_n-1/2|\varepsilon_r+\varepsilon_r^2)=o(\varepsilon_r)\). This follows by writing the product as one quarter minus the square of the signed distance to \(1/2\). The positive margin is therefore preserved by (2), and the other real-root regimes work as above.

For the nonreal assertion choose between \(s_*=r-1\) and \(s_*=r-\log\log r\), after rounding \(k\) in the saddle equation in each case. Write \(\Delta_s=\{j/s\}-1/2\). The two values differ by \((b+o(1))\log\log r/\sqrt r\), so at least one has \(|\Delta_s|\gg\log\log r/\sqrt r\). In both cases \(d=O(r^2\log r/n)\), \(1/(kd)=O(r^{-1/2})\), and the changes in \(b_s^2\) and \(\beta_s(1-\beta_s)\) are \(o(\varepsilon_r)\). Thus the small positive angle deficit \(a_r=\pi-\pi(\beta_s+b_s^2/\beta_s)\) again satisfies \(a_r\gg\varepsilon_r\). The expansions (5)–(6) hold with error \(O(r^{-1/2})\).

The principal secondary frequencies are now \(q_\pm=\omega-\pi\pm2\pi\Delta_s\). Their squared difference in real part has magnitude \(8\pi|\Delta_s|(\pi-\Re\omega)\). To compare the analytic errors, use the exact conjugacy \(A_+(h)=\overline{A_-(\bar h)}\), which follows from (3). The centered Fourier saddle action and curvature logarithm at frequency \(q\) for one arc are conjugate to those of the other at \(-\bar q\), with matched branches of the Gaussian normalization. The constant errors in real part therefore cancel. If \(g(q)\) is the \(d\)-scaled error to \(-q^2/2\) for the negative arc, its derivative is \(O(r^{-1/2})\) on a fixed disk about zero by (6) and Cauchy's estimate. The difference of real errors of the two arcs is bounded by \(O(r^{-1/2})|q_-+\bar q_+|=O(r^{-1/2})(\pi-\Re\omega)\). On the shrinking crossing disk this is \(o(|\Delta_s|a_r)\), so one secondary wins by a scaled real gap of order \(|\Delta_s|a_r\), still much greater than \(d\). The primary alias has gap of order \(a_r\), and the higher periods have fixed gaps. Accordingly only the central term and the winning secondary enter the two-term Rouché count. This gives \(\gg\varepsilon_r/d\ge c n/r^{5/2}\) simple nonreal zeros.
