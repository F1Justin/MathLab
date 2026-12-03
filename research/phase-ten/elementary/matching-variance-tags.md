# Full marked interlacing at the square-root label scale

For each \(j\ge4\) there are \(c_j>0,\ n_j\) such that for \(n\ge n_j,\ r=j-1\le e\le n,\ E=e+1\),
\[
 E^2\le c_j n,\qquad 0<\eta E^{j-2}\le c_j n^{j-3}
 \quad\Longrightarrow\quad U_{n-r,e-r,\eta}\prec U_{n,e,\eta}
 \text{ with simple negative roots}.                                  \tag{1}
\]
The upper roots increase strictly with the activity. At full activity and \(j=4\) this allows \(e\le c\sqrt n\) for a fixed \(c>0\). The extra logarithm in the [diverging-density transfer](diverging-density-tags.md) is removed by working with the matching-number variance and the exact reverse edge, rather than root-by-root perturbation of narrow high disks.

It suffices to exclude counterexample sequences with \(E^2/n\to0,\ \eta E^{j-2}/n^{j-3}\to0\). Bounded \(e\) is covered by the existing fixed-tag result. Otherwise take \(e\to\infty\); the [finite high-section theorem](exact-first-activity.md) and eventual ordinary directed interlacing give a strict interlacing start at arbitrarily small positive activity for each individual pair of rows. Follow the activity path to any first loss. The leading coefficients and degrees are fixed in sign and size of degree for positive activity. The constant-term relative perturbation is at most \(\exp(C_j\eta E^r/n^{r-1})-1=o(1)\) throughout. Thus a first loss gives a common negative root or a repeated negative root. A repeated lower root is also a common root at the first loss: before it, the degree-one-larger upper row has a root strictly between every two consecutive lower roots; continuity and fixed degree force that intervening root to the same limit. It suffices to exclude a repeated upper root and a common root.

Use \(n=jN+s,\ A=1/(j+1),\ c=j!/j^r,\ h=c\eta/N^{j-3},\ D=\binom er h,\ x=(j!N^{j+1}/|t|)^{1/j}\) at the putative loss. Here \(D=o(e),\ e=o(\sqrt N)\). If \(x\to\infty\) and \(x/\max(1,D)\to\infty\), the deep ordinary-anchor proof of the diverging-density theorem applies with \(\max(1,D)\ll L\ll\min(x,\sqrt N)\); it used neither the log mesh nor \(D\to\infty\) in that argument. If \(x\to\infty\) and \(x=O(D)\), or \(x\) stays bounded above and away from zero with \(D\to\infty\), the direction-wise estimates (5)–(6) there apply. On compact positive \(x\)-intervals with \(D\to D_0\ge0\), the [finite bilateral sections](critical-density-edge.md) exclude a loss, including the pure exponential sections for \(D_0=0\). The original coefficient proof of that compact limit needs \(e\to\infty\) and bounded \(D\), without any mesh condition. It remains to consider \(x\to0\).

## Two small variables

Write \(a_1=\binom er,\ q=D/x\), and normalize the upper row by
\[
                F= x^s U_{n,e,\eta}(t)/(T_N N^s t^N),\qquad
                T_N=n!/((j!)^N N!).
\]
Temporarily take \(x,q\) as independent complex variables, so \(h=xq/a_1\) and \(t=-j!N^{j+1}/x^j\). This makes \(F=F_n(x,q)\) analytic at \(x=0\). In the arc integral (3) of the [direction-wise proof](diverging-density-tags.md), let \(\omega^j=-1\), \(u=(x/N)\omega e^{i\phi}\). The actual center argument of \(J_e\), before the Gamma multiplier \((n/T)^r\), is exactly
\[
       y_\omega=(q/a_1)\omega^{-1} e^{ir\phi}
                 (jN/n)^r(1-1/t)\,[\psi(u)/u]^r.                    \tag{2}
\]
Thus the integral after the normalization of \(F\) is holomorphic on fixed bidisks in \(x,q\), including \(x=0\). On such bidisks the proof of (5) also applies for complex \(q\) and gives local uniform convergence to
\[
             \frac1j\sum_{\omega^j=-1}\omega^{-s}
                            \exp(Ax\omega+q/\omega).
 \tag{3}
\]
At \(x=0\), \(F_n(0,q)\) is evaluated by the integral extension. More precisely the monomials \(x^m q^k\) of the finite row satisfy \(m-k\equiv s\bmod j\). This follows either from (2) by rotation or directly from \(x^st^{-N}\eta^k(t-1)^kP_{n-rk}(t)\) at \(\eta\) proportional to \(xq\); the ordinary degree bound makes \(m\ge0\).

If \(x\to0,\ q\to q_0\in(0,\infty)\), (3) at \(x=0\) is a nonzero constant times \(q^{k_0}E_{j,k_0}(-q^j)\), \(k_0=(-s)\bmod j\), \(E_{j,k}(z)=\sum_{\ell\ge0}z^\ell/(j\ell+k)!\). Its nonzero roots are simple. At any actual upper zero near that limit, \(q\partial_q F\) is therefore bounded away from zero, whereas \(x\partial_x F\to0\) with \(q\) fixed. A common root would force \(q\partial_qF=0\) by the eligible-block derivative identity. A repeated upper root at fixed physical activity would force \((x\partial_x-q\partial_q)F=0\). Both are excluded.

If also \(q\to0\), the exact congruence and convergence on a fixed bidisk give, for \(s>0\),
\[
 F=(A^s/s!+o(1))x^s-(1/(j-s)!+o(1))q^{j-s}.
 \tag{4}
\]
The error is \(o(x^s+q^{j-s})\), also after either Euler derivative after subtracting the differentiated leading terms. Indeed every other allowed monomial is divisible by \(x^s\) or by \(q^{j-s}\) times a further positive-degree monomial. Cauchy's estimates on a fixed bidisk bound their coefficient sums and the Euler-weighted sums uniformly on a smaller bidisk. At an actual zero the two displayed positive magnitudes must be comparable. Then \(q\partial_qF\) and \((x\partial_x-q\partial_q)F\) are nonzero by their leading terms. For \(s=0\) the constant term tends to one and there is no zero in this regime.

## Unbounded variance gives separated conjugate directions

It remains that \(x\to0,\ q\to\infty\). Put \(\lambda=h/x=q/a_1,\ J_e(y)=\prod_i(1+b_i y),\ p_i=\lambda b_i,\ \theta=\pi/j\), and define
\[
 G=\sum_i\frac{p_i}{(1+p_i)^2},\quad
 A_*=\prod_i|1+p_i e^{-i\theta}|,\quad
 K=\operatorname{Re}\sum_i\frac{p_i e^{-i\theta}}{1+p_i e^{-i\theta}}.
\]
\(G\) is the variance under the positive probabilities proportional to \(a_k\lambda^k\), because their probability generating function is \(J_e(\lambda z)/J_e(\lambda)\), a product of Bernoulli factors. With \(m=\lfloor e/r\rfloor\), if additionally \(m/\lambda\to\infty\), then \(G\to\infty\). Indeed the adjacent probability ratios are \(\lambda(e-rk)_{\underline r}/(r!(k+1))\), decreasing in \(k\). At any fixed \(k\) they tend to infinity since \(q\to\infty\). At \(k=m-h\) for each fixed \(h\ge1\) they tend to zero since \(\lambda/m\to0\). Thus a mode tends away from both ends. The ratio of neighboring ratios tends to one uniformly within any fixed distance of this mode, since \(k,e-rk\to\infty\) there. The ratio at the mode consequently tends to one as well, being bracketed by the adjacent crossing of 1. Any fixed number of neighboring probabilities is then comparable with factor \(1+o(1)\); the maximal probability tends to zero. Bounded variance would put at least half the mass on a fixed number of consecutive integers by Chebyshev, a contradiction.

In this regime the two directions \(\omega_\pm=e^{\pm i\theta}\) contribute \(J_e(\lambda/\omega_\pm)\) with conjugate coefficients and normalizing constant \(1/j\), up to \(o(A_*)\). All other directions together cost \(o(A_*)\). For the centered Euler insertion \(q\partial_q-K\), the corresponding errors are \(o(GA_*)\), and the two surviving multipliers are
\[
       \frac{(\lambda/\omega_\pm)J_e'(\lambda/\omega_\pm)}
                    {J_e(\lambda/\omega_\pm)}-K
          =\mp i\sin\theta\sum_i
                    \frac{p_i}{|1+p_i e^{-i\theta}|^2}.
 \tag{5}
\]
The positive sum is comparable to \(G\). Hence at an upper zero the real part of \(\omega_+^{-s}J_e(\lambda/\omega_+)/A_*\) is \(o(1)\), and its imaginary part has modulus \(1+o(1)\). The centered derivative then has modulus \(\gg GA_*\). At a zero this is \(q\partial_qF\), excluding a common root.

Here are estimates for these integral comparisons even when \(\lambda\) is unbounded. Denote \(w_i=p_i/(1+p_i)^2\) and \(d_i=|1+p_i e^{-i\theta}|\asymp_j1+p_i\). At a nondominant \(\omega\) each unperturbed factor satisfies \(|1+p_i/\omega|/d_i\le e^{-c_j w_i}\), by subtracting the two squared moduli. At the two leading directions its ratio is one. On \(n/2\le T\le2n\) the argument in (2) with its Gamma multiplier is \(\lambda\omega^{-1}(1+\delta')\) with \(|\delta'|\le C_j d_*\), \(d_*=|\phi|+|T/n-1|+O(1/N)\), and \(|1+\delta'|\le C_j\). Thus each ratio is bounded by \(e^{-c_jw_i+C_jd_*}\), using \(w_i\le1/4\); use \(c_j=0\) on the two leading directions. Put \(k_i=\operatorname{Re}(p_i e^{-i\theta}/(1+p_i e^{-i\theta}))\). One has \(0\le k_i\le C_j p_i/(1+p_i)\), \(0\le1-k_i\le C_j/(1+p_i)\). In the centered derivative sum the changed factor \((1-k_i)b_i y-k_i\), divided by \(d_i\), is bounded by \(C_j w_i\). Omitting one factor loses at most \(c_j/4\) from the log gap. This bounds each nondominant product and its centered derivative by \(C_j A_*e^{-c_jG+C_j e d_*}\) and \(C_j G A_*e^{-c_jG+C_j e d_*}\). On a leading direction the product differs from its center by \(O_j(A_* e d_* e^{C_j e d_*})\), by differencing the factors. In the centered derivative sum the distinguished factor changes by at most \(C_jd_i w_i d_*\); differencing the other factors as well gives \(O_j(G A_*(e+1)d_*e^{C_j e d_*})\).

The absolute Gaussian integral in \(\phi\) has width \(O(N^{-1/2})\); the Gamma deviation has \(L^2\) size \(O(n^{-1/2})\) and bounded exponential moment at every fixed multiple of \(e=o(\sqrt n)\) in these units, as in (5) of the direction-wise proof. The expected factors \(e^{C_j e d_*}\) are bounded, and \(e d_*e^{C_j e d_*}\) averages to zero. On \(T<n/2\) the termwise Gamma tail is \(O(e^{-c n})\) as in that proof; on \(T>2n\) the negative powers are bounded by one and the Gamma probability is \(O(e^{-c n})\). In both cases use the absolute coefficient sum \(J_e(\lambda)(1+O(1/N))^e\), also times at most \(2e\) for a centered insertion. The ratio \(J_e(\lambda)/A_*\) is at most \(C_j^e\). These tails are negligible relative to \(A_*\). Finally \(M(u)^n K(u)=1+o(1)\) on all these arcs since \(x\to0\). Gaussian integration with the normalization of (5) proves the value and derivative estimates used in (5) above.

At fixed \(q\), \(x\partial_xF=o(A_*)\) in this regime. Indeed \(x\partial_x\log(M(u)^n K(u))=O_j(x)\), and the logarithmic derivative of the trailing factors of (2) is \(O_j(x/N+1/|t|)\). For the resulting uncentered \(yJ'_e(y)\) use the preceding centered bounds and \(0\le K\le e\); its absolute integrated size is \(O_j(e A_*)\). The same differentiated extreme Gamma tails remain negligible. Since \(e(x/N+1/|t|)=o(1)\), this proves the claim. At an actual upper zero the difference \(x\partial_xF-q\partial_qF\) is therefore nonzero by (5), excluding a repeated upper root at fixed activity.

## The saturated tag edge

Finally let \(q\to\infty\) and \(m/\lambda\) stay bounded. Along a subsequence put \(Y=r!m/\lambda\to Y_0\ge0\), and keep \(\ell=e-rm\) and \(k_*=(s+m)\bmod j\) fixed. The exact reversed matching polynomial is
\[
 J_e(y)=a_m y^m\,K_{m,\ell}(r!m/y),\qquad
 K_{m,\ell}(z)=\sum_{k=0}^m
        \frac{(m)_{\underline k}}{m^k}\,\frac{\ell!z^k}{(rk+\ell)!}.
 \tag{6}
\]
It tends locally uniformly to \(\ell!E_{r,\ell}(z)\). In the variable \(Y\), \(x=hY/(r!m)\) tends uniformly to zero on every compact disk since \(h=D/a_1=o(e^{1-r})\). The exact row after dividing \(F\) by \(a_m\lambda^m\) now converges locally uniformly on these disks to
\[
 \frac{\ell!}{j}\sum_{\omega^j=-1}\omega^{-(s+m)}E_{r,\ell}(Y\omega)
     =(-1)^{\lfloor(s+m)/j\rfloor}\ell!Y^{k_*}
                         E_{rj,rk_*+\ell}(-Y^j),                      \tag{7}
\]
where the sign is fixed by an additional residue subsequence if necessary. The nonzero positive real zeros of (7) are simple by the [exponential-section theorem](../ordered/fixed-cutoff-exterior.md).

To verify the actual transfer, substitute (6) into (2) and the arcs of (3) in the direction-wise proof. In the \(m\)-th power extract exactly \((n/T)^{rm}\). Its integration converts the Gamma density to one of shape \(n-rm+1\), at total multiplier \(n^{rm}(n-rm)!/n!=1+o(1)\), since \(e^2/n=o(1)\). The other extracted factors are \(\omega^{-m}\), \(e^{irm\phi}\), and a factor \(1+o(1)\) uniform on compact \(Y\)-disks: \(m/N\), \(m|x|/N\), and \(m/|t|\) all tend to zero. On the Gaussian arc \(m\phi\to0\) in absolute mean. The argument of the remaining \(K_{m,\ell}\) is \(Y\omega e^{-ir\phi}(T/n)^r\) times \(1+o(1)\). It approaches \(Y\omega\) uniformly on compact \(Y\)-disks in the Gaussian and new Gamma probabilities. On those disks its absolute value after application of \(K_{m,\ell}\) is bounded by \(C\exp(C T/n)\), using \(\sum |z|^k/(rk+\ell)!\le C_\ell e^{C_\ell|z|^{1/r}}\); the Gamma exponential moment of any fixed multiple of \(T/n\) is bounded. The angular and Gamma tails are thus uniformly integrable, and the arc normalization gives (7). The formulas at \(Y=0\) use the polynomial extension; equivalently the estimates hold on a slightly larger fixed circle and pass to its interior.

At the origin the normalized *actual* polynomial has a zero of exactly order \(k_*\), by its degree \(N+\lfloor(s+m)/j\rfloor\) and the nonzero top coefficient. Dividing by \(Y^{k_*}\) preserves local uniform convergence by Cauchy on a larger circle. Thus an actual nonzero root cannot have \(Y_0=0\). If \(Y_0>0\), local uniform convergence and simplicity in (7) exclude a repeated upper root. To treat a possible common root, maintain physical \(x\) and multiply the activity by \(z\) in a fixed complex disk around 1. Dividing by \(a_m(z\lambda)^m\) in the preceding computation replaces \(Y_0\) by \(Y_0/z\) in the limit, uniformly on that disk. By Cauchy the derivative at \(z=1\) tends to \(-Y_0\) times the derivative of (7), nonzero at a zero. In the actual numerator this derivative is \(q\partial_q F-mF\), divided by the same nonzero normalization. A common root would make both terms zero. This resolves the coincidence of the leading upper and lower reverse-edge limits through the first centered tag moment.

All possible first losses have been excluded. Strict root velocity follows as in the diverging-density theorem from the eligible-block derivative identity. The conclusion at the fixed constant \(c_j\) follows by the sequential contradiction at the start; the argument does not specify its numerical size.
