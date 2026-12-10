# The sharp \(3/8\) correction for the largest failing block threshold

For each \(n\) let \(J(n)\) be the largest threshold \(j\ge2\) for which the row counting blocks of size at least \(j\) has a nonreal zero, with value zero if no threshold fails. Let \(r=W(n)\).

**Theorem.** For every fixed \(\gamma>3/8\), there are infinitely many pairs with
\[
            j=\tfrac12 r^{3/2}-\gamma\sqrt r\log r+O(1)
\]
whose rows have at least \(c_\gamma n\log r/r^{7/2}\) simple nonreal zeros. Consequently the one-sided bound in the [growing-threshold paper](../../../../papers/editions/growing-blocks/growing-blocks.tex) is sharp:
\[
      \liminf_{n\to\infty}
      \frac{\tfrac12 W(n)^{3/2}-J(n)}{\sqrt{W(n)}\log W(n)}=\frac38 .
\]

The construction tunes the phase at the outer coefficient saddle. Its near-half-integer displacement must be large enough to split the two secondary Fourier terms and small enough to preserve the next-order radius margin.

## Choosing the radii and integer pairs

Fix \(\gamma>3/8\) and a sufficiently large fixed constant \(A>0\). Choose real \(r_*\to\infty\) satisfying, for successive large integers \(m\),
\[
 \frac{\tfrac12 r_*^{3/2}-\gamma\sqrt{r_*}\log r_*}{r_*-\tfrac12\log r_*}
                       =m+\frac12+\frac{A}{\sqrt{r_*}} .
\tag{1}
\]
These choices exist by continuity and divergence of the left side after subtracting \(A/\sqrt{r_*}\). Round \(n=r_*e^{r_*}\) and \(j=\tfrac12 r_*^{3/2}-\gamma\sqrt{r_*}\log r_*\) to integers. The rounding changes \(r_*\) by \(O(e^{-r_*}/r_*)\) and \(j\) by at most \(1/2\).

At this row choose \(k\) by rounding \((n-s_* e^{s_*})/(j+\nu(s_*))\) with \(s_*=r-\tfrac12\log r\), in the notation of the [outer coefficient analysis](strict-real-region.md). The actual saddle \(s\) differs from \(s_*\) by \(O(r^2/n)\), since the residual is \(O(j)\) and the \(s\)-derivative of its defining equation is of order \(n/\sqrt r\). The selected index is interior with \(k\sim n/j\), \(d\asymp r^{5/2}/n\), \(kd\asymp r\), and \(d(\lfloor n/j\rfloor-k)\to\infty\). Equation (1) yields
\[
\begin{aligned}
 \Delta_s&=\{j/s\}-1/2=A/\sqrt r+O(1/r),\\
 b_s^2&=j^2/s^3=\tfrac14-(\gamma-3/8)\log r/r+O(1/r),\\
 \beta_s(1-\beta_s)&=\tfrac14-\Delta_s^2 .
\end{aligned}
\tag{2}
\]

## The two terms at the crossing

In this regime the compensated secondary coefficient expansion from the [next-constant proof](first-half-boundary-constant.md) has the same form as (2) and (4) there. In the central interpolation the scaled cubic coefficient is real of size \(O(r^{-1/2})\), the remaining error is \(O(r^{-1})\), and the factorial curvature changes the scaled quadratic by \(O(r^{-1})\). Indeed \(1/(kd)=O(r^{-1})\), and the argument for the large complex coefficient disk and the Cauchy bound for the fourth derivative only needs \(s/r\to1\). The scaled secondary loss satisfies \(d L_\ell=2\pi^2\ell^2 b_s^2+O_\ell(1/r)\): the omitted \(H\) loss is only \(O_\ell(r^{-3/2})\). The linear correction in the secondary exponent at scaled coefficient displacement \(u\) equals
\[
       (d e^s/j)(2\pi^2\ell^2-i2\pi\ell)u+O_\ell(r^{-1}).
\]
This follows from the same derivative of \(e^{s e^{w+i\theta_\ell}}-e^{s e^w}\). The \(H\)-derivative remainder and the angular-saddle displacement are \(O_\ell(r^{-1})\) after scaling, here with \(k/\sigma^2=O(r^{-2})\). These expansions are uniform on fixed complex disks in the required scaled variables.

Near the negative real direction the two secondary frequencies are \(q_\pm=\omega-\pi\pm2\pi\Delta_s\); the primary frequency is \(\omega\). At \(\omega=\pi\), the cubics have purely imaginary leading values and the real secondary linear corrections are \(O(1/r)\) since \(|q_\pm|=O(r^{-1/2})\). Thus either secondary in the outer Fourier comparison is ahead of the primary there by
\[
                 2\pi^2(\gamma-3/8)\log r/r+O(1/r)
\]
in scaled real action, by (2). Its advantage decreases with slope bounded away from zero as \(\omega\) moves left. This gives a real crossing at \(\pi-\omega_c\asymp_\gamma\log r/r\).

The secondary imbalance can be resolved at this narrower scale. As in the [half-integer proof](first-half-boundary.md#the-half-integer-phase), \(A_+(h)=\overline{A_-(\bar h)}\). The real error in comparing the secondary Fourier actions thus involves only a difference of a holomorphic error function at \(q_-\) and \(-\bar q_+\). Its absolute value, in scaled units, is \(O(r^{-1/2})(\pi-\Re\omega)\). The leading squared-frequency difference gives a gap of order \(A r^{-1/2}(\pi-\Re\omega)\), with the positive secondary winning. The bound on the error derivative on a fixed frequency disk is independent of the fixed choice of \(A\), since it comes from the same Cauchy estimate before the frequencies are chosen. Take \(A\) large enough. On a disk of radius a small constant times \(\pi-\omega_c\), the winning secondary separates from the other by \(\gg_\gamma(\log r)/r^{3/2}\) in scaled action, still much larger than \(d\). The primary alias loses by order \((\log r)/r\) and the higher periods by a fixed margin.

There are now exactly the two analytic Gaussian terms in the leading comparison. Their scaled action difference has nonzero derivative tending to \(\pi\). The [two-term Rouché count](first-half-boundary.md#the-nonreal-side) gives \(\gg_\gamma(\pi-\omega_c)/d\) simple zeros in this disk, hence the stated nonreal lower bound. The zeros are nonreal because the corresponding angular disk avoids the real directions.

For each fixed \(\gamma>3/8\) these pairs imply the upper bound \(\gamma\) on the displayed liminf. Sending \(\gamma\) down to \(3/8\) and using the earlier opposite inequality proves equality.

The [next-scale analysis](upper-envelope-next-constant.md) computes the subsequent constant at order \(\sqrt r\) and keeps the near-half-integer phase in the boundary formula.
