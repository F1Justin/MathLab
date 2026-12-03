# Strict real-rootedness and interlacing for a power-growing number of eligible labels

Fix \(j\ge4\), set \(r=j-1\), and let \(M_{n,e}\) count set partitions by all blocks of size at least \(j\) and all \(r\)-blocks contained in the \(e\) eligible labels. Put
\[
                      \epsilon_j=\frac1{20(j^2+5)}.
\]
For some \(n_j\) and every \(n\ge n_j,\ r\le e\le n^{\epsilon_j}\), the full row \(M_{n-r,e-r}\) strictly interlaces \(M_{n,e}\). All their roots are simple and negative. At threshold four the explicitly covered tag range is \(3\le e\le n^{1/420}\); the onset is qualitative. The outer-root argument below uses the dependence of each actual coefficient on its index. Treating the coefficient errors independently gives the earlier [logarithmic range](growing-tags.md).

Use \(n=jN+s,\ 0\le s<j\), \(\nu=j-3,\ c=j!/j^r,\ B=N^\nu\), and \(a_k=e!/((r!)^k k!(e-rk)!)\) on \(0\le k\le m=\lfloor e/r\rfloor\), extended by zero elsewhere. Let \(E=e+1,\ A=rj\). Constants \(C_j,c_j\) below depend only on \(j\) and can change from line to line. We can take \(e\to\infty\); all bounded tag counts are covered by the [fixed-tag theorem](fixed-tags-all-thresholds.md).

## Ratios of sections on separating circles

For \(0\le q<j\) write \(f_q(x)=\sum_h a_{q+jh}x^h\). Each of its nonzero roots has modulus between \(E^{-A}\) and \(C_jE^j\), by the coefficient ratios for the sums of root moduli and of their reciprocals. Consecutive logarithms of moduli differ by at least \(\pi/(D+1)\) for \(D=\deg f_q\). These statements and the derivative identity for the matching lower section \(b_q=(q f_q+jx f'_q)/\binom er\) were proved in the logarithmic-range argument. In particular the gap inside a single section is at least \(c_j E^{-A-1}\). A nonzero root \(y\) of \(b_q\) close to an \(f_q\)-root \(\xi\) satisfies
\[
 |y-\xi|^{-1}\le q/(j|y|)+\sum_{\zeta\ne\xi:\,f_q(\zeta)=0}|y-\zeta|^{-1}
                          \le C_jE^{A+2}
\]
when the distance is below half this gap, with the empty sum allowed. Here the nonzero roots of \(b_q\) are those of a section of \(J_{e-r}\). Thus the combined nonzero roots of the upper and lower limiting polynomials can be enclosed by disjoint circles of common radius \(\rho_e=c_j E^{-A-2}\), each at distance at least \(3\rho_e\) from every other center and from zero, decreasing \(c_j\) once.

There is one additional input about *distinct* residue sections of the same matching polynomial. The polynomial \(J_e=\sum a_kz^k\) has only negative roots by its elementary \(r\)-step matching recurrence. Consequently its \(j\) Veronese sections \(f_q\) pairwise weakly interlace in a common direction. This is Fisk's section theorem, also stated and strengthened by Athanasiadis and Wagner. [Matching recurrence](label-activity.md) · [Fisk, Theorem 7.65](https://arxiv.org/abs/math/0612833) · [Athanasiadis–Wagner, Theorem 5.3 and Remark 5.4](https://arxiv.org/pdf/2404.12989#page=13)

For \(0\le u<j\) set
\[
              g_u(x)=\sum_{i\ge0} a_{ji-s+u}x^i .
\]
This is \(x\) times a section when \(u<s\) and a section otherwise. In particular \(g_0\) is exactly the upper high limiting polynomial; the same definitions with the lower row parameters give its counterpart. On a circle around any nonzero root of the current \(g_0\), and at every \(w\) within \(\rho_e/2\) of a point of that circle, we have
\[
                        |g_u(w)/g_0(w)|\le C_j E^K,\qquad
                       K=3A+2j+3.                                     \tag{1}
\]
Here and below the circle concerns a root of the row currently being compared to its own limit. To prove (1), consider \(f_v/f_q\). Its polynomial part has degree at most one, and all nonzero pole residues have one sign by weak directed interlacing and the simple roots of \(f_q\). The ratio of any two valid \(a\)'s at distance at most \(j\) is bounded by \(C_jE^A\) in either direction, by the exact matching coefficient quotient. Thus the ratio of the top coefficients and \(f_v(1)/f_q(1)\) are \(O_j(E^A)\): for the latter, match coefficients of the same degree, and an unmatched last coefficient to its nearest index from the other residue. The linear coefficient of the polynomial part is \(O_j(E^A)\). Its constant term is \(O_j(E^{A+j})\) from the two leading coefficients and the sums of root moduli. Evaluating at 1 bounds the sum of absolute residues by \(C_j E^{A+2j}\), since each pole modulus is at most \(C_jE^j\). At \(w\) their denominators are at least \(\rho_e/2\). The extra power \(w^{0,1,-1}\) from \(g_u/g_0\) costs at most \(C_jE^A\). This proves (1). The same bound holds on the positive axis at \(w=|x|\) for points \(x\) on these circles, using the lower bound on all pole moduli.

Put \(P=A+j+3=j^2+3\), and let \(\mathcal E=x\,d/dx\). When \(|z|\le c'_j E^{-P}\), the point \(xe^z\) is within \(\rho_e/(4(e+1))\) of \(x\), by \(|x|\le C_jE^j\). Factoring \(g_0\) over its roots gives \(|g_0(xe^z)/g_0(x)|\le C_j\), since each factor grows by at most \(1+C_j/(e+1)\), including a possible zero root. Cauchy's derivative bound for \(g_u(xe^z)\), using (1), gives
\[
         |\mathcal E^d g_u(x)|\le C_j E^K d!(C_j E^P)^d |g_0(x)|.       \tag{2}
\]
We shall also use \(g_0(|x|)/|g_0(x)|\le\exp(C_j E)\) on its circles. By the logarithmic spacing, each normalized factor associated to another nonzero root, at index distance \(h\), is bounded below by \(c h/D\) there. The product of these bounds is at least \(\exp(-C D)\) by the factorial inequality, and the factor at the enclosed root is bounded below by a fixed inverse power of \(E\). [Full envelope calculation](growing-tags.md)

## Analytic continuation in the coefficient index

Take the high scale \(t=j!c^{-j}N^{j+1}B^j x\). Normalize \(M_{n,e}(t)\) by \(T_Nt^N N^s c^{-s}B^s,\ T_N=n!/((j!)^NN!)\). For the \(u\)th residue the exact contribution is
\[
 \frac{c^u B^{-u}}{(j+1)^u u!}
       \sum_{i\ge0}a_{ji-s+u} x^i A_u(i;x).                            \tag{3}
\]
Here all functions of \(i\) in the next display extend to a complex disk about zero. Write \(k=ji-s+u,\ b=N-k+i\), \(S=\sum_{a=1}^r z^a/a!\), \(H=j!(e^z-1-S)/z^j\). Then
\[
\begin{aligned}
 A_u(i;x)={}&
  \frac{\Gamma(n-rk+1)}{\Gamma(n+1)}(jN)^{rk}
  \frac{\Gamma(N+1)}{\Gamma(b+1)}N^{b-N}
  (1-1/t)^k\,\frac{(j+1)^u u!}{N^u}\\[-2pt]
 &\quad{}\times
 \sum_{l=0}^{N}(b)_{\underline l}\frac{(j!)^l}{t^l}
               [z^{u+jl}]e^{S(z)}H(z)^{b-l}.                           \tag{4}
\end{aligned}
\]
The logarithm in the noninteger power of \(1-1/t\) is its branch near one; \(H(0)=1\) prescribes the logarithm for the coefficient extraction. For admissible integer \(i\), \(n-rk=jb+u\) and \(0\le b\le N\). Terms with \(l>b\) vanish. The displayed sum is exactly the expansion of the **entire ordinary row** in descending powers after its top factorial and power of \(t\) have been removed. The remaining prefactors cancel those in (3), by \(k=ji-s+u\) and \(B=N^\nu\). Thus (3) includes both the lower ordinary coefficients and the residue terms with \(k_0=ji-s<0\), for which \(a_{k_0}=0\).

Uniformly on all the indicated circles and \(|i|\le N^{1/4}\),
\[
                         |A_u(i;x)-1|\le C_j N^{-1/2}.                 \tag{5}
\]
For the two Gamma factors with their normalizing powers, this follows from
\(\log\Gamma(X+w)-\log\Gamma(X)-w\log X=O((1+|w|)^2/X)\) for \(|w|\le C_j X^{1/4}\), by the uniform Stirling expansion on the positive sector. Replacing \(n\) by \(jN\) in the power costs \(O_j(N^{-3/4})\) in the logarithm. The \(l=0\) coefficient is a polynomial in \(b\) of degree \(u<j\) with top term \(b^u/((j+1)^u u!)\), so its normalized value is \(1+O_j(N^{-3/4})\).

For all \(1\le l\le N\), \(|(b)_{\underline l}|\le(3N)^l\), and on \(|z|=1/N\) we have \(|e^SH^{b-l}|\le C_j\) since \(|b-l|\le3N\), \(|\log H(z)|=O_j(1/N)\). Hence the normalized tail is \(O_j(N^{j+1}/|t|)\) by a geometric sum whenever that ratio is sufficiently small. On the circles \(|x|\ge c_j E^{-A}\) and \(E\le 2 n^{\epsilon_j}\); thus \(N^{j+1}/|t|\le C_jE^A/N^{j\nu}=O_j(N^{-1})\). Finally \((1-1/t)^k=1+O_j(N^{1/4}/|t|)\). These estimates prove (5) and analyticity on the disk. The exact cutoff at \(l=N\) avoids any extrapolation of an infinite factorial series.

## Comparing the true roots to all the section roots

For fixed physical \(x\) on a separating circle, Taylor expand \(A_u(i;x)-1\) in \(i\) to degree \(e\). By (5) its coefficients are bounded by \(C_j N^{-1/2}N^{-d/4}\). Substituting the polynomial in (3) amounts to applying the corresponding polynomial in \(\mathcal E\) to \(g_u\), **with the Taylor coefficients at this fixed \(x\)**. No derivative is applied to their dependence on the physical point. From (2), the resulting absolute error relative to \(|g_0(x)|\) is at most
\[
 C_jE^K N^{-1/2}\sum_{d=0}^{e}(C_j E^{P+1}/N^{1/4})^d=o(1).
\]
Indeed \((P+1)\epsilon_j<1/4\) and \(K\epsilon_j<1/2\). For the discarded Taylor remainder each real integer \(i\) with nonzero coefficient is at most \(e\), so the absolute coefficient error is at most \(C_jN^{-1/2}(2e/N^{1/4})^{e+1}\). The sum with absolute monomials is \(g_u(|x|)\), at most \(C_j E^K\exp(C_j E)|g_0(x)|\) by (1) and the envelope bound. The Taylor remainder thus also contributes \(o(|g_0(x)|)\).

In (3) the \(u=0\) main term is \(g_0\), and the \(u\ge1\) main terms are \(O_j(E^K/B)|g_0|\) by (1). This tends to zero because \(K\epsilon_j<\nu\). Consequently the normalized true function is within \(o(|g_0|)\) of its limiting section on every separating circle, uniformly in all included tags and indices. Its denominator is nonzero on each closed disk. Rouché gives precisely one true root in every disk, real and simple by conjugation. Applying the same argument to the lower row uses \(N\) or \(N-1\); the coordinate dilation \(1+O_j(1/N)\) moves every center by \(O_j(E^j/N)=o(\rho_e)\). The upper and lower disks are still disjoint, so their known relative order gives the strict outer interlacing.

For the intermediate root at \(s>0\), the [intermediate-scale estimate](growing-tags.md) used \(a_{j-s}\asymp_j e^{r(j-s)}\) and bounded the remaining terms by a geometric sum with ratio \(C_j e^r/N^\nu\). Both this ratio and the leading factorial error \(O_j(e^2/N)\) tend to zero here. On its two test points \(|t|\asymp_j N^{j+1}N^{(j-s)\nu}/e^{r(j-s)}\), the ordinary tail relative to the leading monomial tends to zero as well. The \(N^{j+1}\) circle, the intermediate scales, and the high roots remain separated: each high root has \(|x|\ge c_jE^{-A}\), and the ratio of two successive scale powers is at least \(N^\nu\), larger than \(E^{2A}\). The ordinary roots and their order follow from the polynomial-range part of the logarithmic-range proof because \(r\epsilon_j<\nu\). The same degree count therefore closes all ranks in both rows. No finite-row verifier or estimate of \(n_j\) is required for this asymptotic theorem.
