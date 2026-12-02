# Two integer deletions give a linear zero-free disk for the ordinary amplitude

Fix \(r\ge2\). There are constants \(c_r,C_r>0\) such that for \(e\ge2r,\ n\ge4e+4r\) the exact ordinary amplitude \(M\) of the [eligible-block expansion](bounded-ordinary-activity.md) is zero-free on \(|w|\le c_r e\). Its analytic logarithm based at zero satisfies \(|\log M(w)|\le C_r |w|\) on this disk. Put \(a_n=n^r/(n)_{\underline r}\). On \(|w|\le c_r e/2\),
\[
 |(\log M)''(w)|\le C_r/e,\qquad
 |(\log M)'(w)-a_n|+|(wM'/M)'(w)-a_n|\le C_r |w|/e.                    \tag{1}
\]
In particular all the coefficient-amplitude disks of radius \(O_j(\eta(e+1)^r/n^{r-1})\) needed along ordinary bounded-normalized contours are zero-free whenever \(e\to\infty,\ e=o(n),\ 0<\eta\le1\). Their radii can exceed \(\sqrt n\). The lemma controls the analytic amplitude; saddle displacements at those activities still require their own estimates.

Let
\[
    F_{N,E}(z)=\sum_{\ell=0}^{\lfloor E/r\rfloor}
           \frac{(E)_{\underline{r\ell}}}{(N)_{\underline{r\ell}}}
           \frac{z^\ell}{\ell!},\qquad
    M(w)=F_{n,e}\left(\frac{n^r}{(e)_{\underline r}}w\right).
\]
Two coefficientwise identities are
\[
 \begin{aligned}
 F_{N,E}-F_{N,E-1}
    &=\frac{r(E-1)_{\underline{r-1}}}{(N)_{\underline r}}\,
                                          z F_{N-r,E-r},\\
 F_{N-1,E}-F_{N,E}
    &=\frac{r(E)_{\underline r}}{(N)_{\underline{r+1}}}\,
                                          z F_{N-r-1,E-r}.
 \end{aligned}                                                        \tag{2}
\]
For \(E<r\) the polynomials are constant one. The first difference uses \((E)_{\underline a}-(E-1)_{\underline a}=a(E-1)_{\underline{a-1}}\); the second uses \(1/(N-1)_{\underline a}-1/(N)_{\underline a}=a/(N)_{\underline{a+1}}\). These account for the last incomplete block as well.

For \(0\le E\le e\) work simultaneously at all \(N\ge n-2(e-E)\), using the slightly lowered row \(N-1\) in the numerator of the horizontal ratio. Fix \(|w|\le c_r e\) and the corresponding \(z\) above. Induct on \(E\) to show nonvanishing of \(F_{N,E}\) and that the differences from one of \(F_{N,E}/F_{N,E-1}\) (for \(E\ge1\)) and \(F_{N-1,E}/F_{N,E}\) have modulus at most \(1/2\). In the first line of (2) compare \(F_{N-r,E-r}\) to \(F_{N,E-1}\) by \(r\) horizontal ratios in row \(E-r\) followed by \(r-1\) inverse vertical ratios at \(N\). All are already available, each with modulus at most two. This bounds the new vertical difference and proves nonvanishing on row \(E\). In the second line compare \(F_{N-r-1,E-r}\) to \(F_{N,E}\) by \(r+1\) horizontal ratios at \(E-r\) and \(r\) inverse vertical ratios at \(N\), using the new vertical estimate for the last one. The required indices are allowed since the lower threshold at \(E-r\) is smaller by \(2r\).

All relevant \(N\) are \(\ge n/2\) and \(e\ge2r\). After the at most \(2r+1\) bounded ratios, the new vertical and horizontal differences are respectively bounded by
\[
     C_r |w|\frac{E^{r-1}}{e^r},\qquad
     C_r |w|\frac{E^r}{n e^r}.
\]
Both are at most \(1/2\) on choosing \(c_r\) sufficiently small, independently of \(N,E,n,e\). This completes the induction on the whole disk. For \(F_{n,e}\) sum the analytic logarithms of its successive vertical ratios. Since \(|\log(1+t)|\le2|t|\) for \(|t|\le1/2\), their sum has modulus \(O_r(|w|e^{-r}\sum_{E=1}^e E^{r-1})=O_r(|w|)\), where \(e^{-r}\) here means the reciprocal \(1/e^r\) of the eligible-count power. Cauchy on the disk of radius \(c_r e\) gives the uniform \(O_r(1/e)\) second derivative on the half disk. Finally \(M(0)=1\) and \(M'(0)=a_n=1+O_r(1/n)\). Integration from zero proves both derivative estimates in (1).
