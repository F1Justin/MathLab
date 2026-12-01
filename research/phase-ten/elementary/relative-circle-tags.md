# Interlacing with a growing eligible set and variable activity

Fix an integer \(j\ge4\), let \(r=j-1\), and let \(U_{n,e,\eta}\) enumerate set partitions of \(n\) labels. Every block of size at least \(j\) has weight \(t\), an \(r\)-block formed entirely of the \(e\) eligible labels has weight \(1+\eta(t-1)\), and all remaining blocks have weight one.

**Theorem.** There are \(c_j>0,n_j\) such that, with \(E=e+1\), whenever
\[
 n\ge n_j,\qquad r\le e\le n,\qquad
 E^2\log^2(2E)\le c_j n,\qquad
 0<\eta E^j\log(2E)\le c_j n^{j-3},                                  \tag{1}
\]
the actual rows \(U_{n-r,e-r,\eta}\prec U_{n,e,\eta}\) have simple negative roots in strict alternating order. Each root of the upper row increases strictly as \(\eta\) increases through the range (1).

In particular, for ordinary tag strength \(\eta=1\), every fixed exponent \(\alpha<\min(1/2,(j-3)/j)\) gives all eligible counts \(r\le e\le n^\alpha\) at every sufficiently large \(n\). At threshold four (1) includes \(e\le c(n/\log n)^{1/4}\). At threshold five it includes \(e\le c(n^2/\log n)^{1/5}\). For \(j\ge6\) it includes \(e\le c_j\sqrt n/\log n\). The starting ranks and constants are qualitative. The range concerns all roots, including roots that escape the ordinary scale.

We prove the sequential version in which both ratios on the left of (1) divided by their respective powers of \(n\) tend to zero. If no uniform \(c_j,n_j\) existed, choose a failure with \(n\ge i\) and both ratios at most \(1/i\). Bounded \(e\) is covered by the fixed-tag, variable-strength theorem, so pass to \(e\to\infty\). Write \(n=jN+s,\ 0\le s<j,\ B=N^{j-3}/\eta\). We use
\[
 W=E\log(2E)=o(\sqrt N),\qquad E^r W=o(B).
                                                                         \tag{2}
\]
All implicit constants below depend at most on \(j\). [Fixed eligible sets and the exact sign intervals](fixed-tags-all-thresholds.md) · [First analytic continuation in the coefficient index](power-range-tags.md)

## Relative separation and positive rational quotients

Let \(a_k=e!/((r!)^k k!(e-rk)!)\) for \(0\le k\le\lfloor e/r\rfloor\), and use zero outside that range. The nonempty sections \(f_q(z)=\sum_{h\ge0}a_{q+jh}z^h,\ 0\le q<j\), have only simple negative roots. Consecutive logarithms of root moduli have gap at least \(\pi/(\deg f_q+1)\), and each modulus lies between \(c E^{-rj}\) and \(C E^j\). These facts follow from the factorial multipliers applied to the generalized Laguerre equation. The matching lower section, with its possible zero at zero, is \((q f_q+jz f_q')/\binom er\). Its nonzero roots are a section of the matching polynomial for \(e-r\). Distinct sections of the same matching polynomial interlace in a common direction by the Veronese section theorem. [Logarithmic spacing proof](growing-tags.md) · [Sections and their derivative](fixed-tags-all-thresholds.md) · [Athanasiadis–Wagner, Theorem 5.3 and Remark 5.4](https://arxiv.org/pdf/2404.12989#page=13)

For a root \(\xi\) of \(f_q\), a root at index distance \(h\) has \(|\xi-\zeta|\ge c|\xi|h/E\). This follows by exponentiating the logarithmic gaps, using \(h\le E\) on the side of smaller modulus. In particular
\[
 \sum_{\zeta\ne\xi}|\xi|/|\xi-\zeta|\le C W .
\]
For a nonzero root \(y\) of the matching lower section within \(c|\xi|/E\) of \(\xi\), the other distances decrease by at most a factor two, and \(j y f'_q(y)/f_q(y)=-q\). Isolating the summand corresponding to \(\xi\) gives \(|y-\xi|\ge c|\xi|/W\). The same-section gaps and these cross gaps permit disjoint disks about all nonzero centers of both limiting rows, of radius \(c_0|\xi|/W\), for fixed sufficiently small \(c_0>0\). For the polynomial under comparison, take \(x\) on the boundary of its own disk and write \(X=|x|\). If the pole moduli of its section \(f\) are \(\lambda>0\), the same gap estimates give
\[
 \sum_\lambda X/|x+\lambda|\le C W,\qquad
 (X+\lambda)/|x+\lambda|\le C W .                                     \tag{3}
\]
The enclosed pole costs \(O(W)\), the rest a harmonic sum.

For any positive-coefficient section \(g\) of the same matching polynomial, \(g/f\), after common factors are cancelled, admits one of the two decompositions
\[
 a+\sum_\lambda c_\lambda/(z+\lambda)
 \quad\hbox{or}\quad
 b+az+\sum_\lambda d_\lambda z/(z+\lambda),\qquad a,b,c_\lambda,d_\lambda\ge0 .
                                                                         \tag{4}
\]
Indeed the real-pole residues have one sign by directed interlacing. If the residues are positive the polynomial part is a nonnegative constant (possibly zero): an increasing linear part and positive residues would give opposite signs for the imaginary part near a pole and at infinity, whereas interlacing makes the imaginary part of the quotient have one sign throughout the upper half-plane. The value at infinity supplies the constant. If the residues are negative, subtract the nonnegative value at zero, writing each pole term with positive coefficient as \(z/(z+\lambda)\); the linear coefficient is nonnegative by the positive leading coefficients. The polynomial cases have the same representation. Interlacing implies the asserted half-plane property because the real pencil \(g-tf\) is real-rooted for every real \(t\), after cancellation. This derivation uses only the usual interlacing criterion. In (4) evaluation at the positive point \(X\) has no cancellation.

For \(0\le u<j\) set \(g_u(z)=\sum_{i\ge0}a_{ji-s+u}z^i\). Each nonzero \(g_u\) is a section possibly times \(z\), and \(g_0\) is the upper limiting polynomial. Uniformly at the disk moduli \(X\),
\[
                 g_u(X)\le C E^{ru}g_0(X).                            \tag{5}
\]
Where \(k=ji-s\ge0\), the inequality is termwise from \(a_{k+u}/a_k\le E^{ru}\) whenever \(a_{k+u}\ne0\). The only possible exception has \(i=0,\ u\ge s>0\). Here \(g_0(X)\ge a_{j-s}X\), \(a_{j-s}\ge c E^{r(j-s)}\) eventually, and \(X\ge c E^{-rj}\). Hence \(a_{u-s}/(a_{j-s}X)\le C E^{ru}\). The lower-row version uses its own residue and \(e-r\).

With \(w=xe^z,\ |z|\le1\), factor \(f(w)\) and apply (3). The product of the factors \(|w+\lambda|/|x+\lambda|\) is at most \(\exp(CW|z|)\). The same upper bound applies to any subproduct, by using the individual majorants \(1+|w-x|/|x+\lambda|\). If a summand in (4) has a denominator \(w+\lambda\), cancel the corresponding factor of \(f(w)\) before estimating. The one missing factor costs at most \(CW/(X+\lambda)\) by (3). The factors \(w\) in (4) are bounded by \(e^{|z|}X\), and a possible extra section monomial on either side has the same bound for its modulus ratio or reciprocal. Evaluating the positive representation at \(X\), then using (5), yields
\[
 |g_u(xe^z)|/|g_0(x)|
 \le C E^{ru} W^{\mathbf1_{u>0}}\exp(CW|z|).                         \tag{6}
\]
For \(u=0\) this is the direct product bound, including a possible root at zero. Cancellation before estimating permits \(w\) to pass through any of the negative zeros of \(f\).

Let \(\mathcal E=x\,d/dx\). Cauchy's formula on \(|z|=d/(CW)\), with the constant chosen so that the radius is at most one, gives for \(1\le d\le e\)
\[
 |\mathcal E^d g_u(x)|/|g_0(x)|\le C E^{ru}W^{\mathbf1_{u>0}}(CW)^d .
                                                                         \tag{7}
\]
Here the \(d!\) is absorbed by \(d^d\) from the variable-radius bound. The same display holds for \(d=0\). We will also use \(g_0(X)/|g_0(x)|\le\exp(CE)\): the enclosed factor has ratio at most \(CW\) and the reciprocal of each other factor's ratio is bounded below by \(c h/E\) at index distance \(h\). Multiplying the factorials on both sides of the enclosed index gives \(\exp(-CE)\). This estimate also follows from the earlier positive-envelope argument with the present relative radius.

## All coefficients of the ordinary row

Use the high coordinate \(t=j!c^{-j}N^{j+1}B^j x\), \(c=j!/j^r\). After division by \(T_N t^N N^s c^{-s}B^s\), \(T_N=n!/((j!)^N N!)\), the exact upper row is
\[
    \sum_{u=0}^{j-1}\frac{(c/B)^u}{(j+1)^u u!}
              \sum_{i\ge0} a_{ji-s+u}x^i A_u(i;x).
\]
The analytic multiplier \(A_u\) is given in (4) of the [coefficient-index proof](power-range-tags.md). The formula there continues to hold with the present \(B\): the strength \(\eta^k\) in the exact expansion cancels the powers of \(B=N^{j-3}/\eta\). All remaining occurrences of the strength enter \(A_u\) only via the physical \(t\).

Choose \(T\) with \(W=o(T)\) and \(T=o(\sqrt N)\), for instance \(T=(W\sqrt N)^{1/2}\). On the complex disk \(|i|\le T\) the two normalized Gamma ratios in \(A_u\) are \(1+O((1+T)^2/N)\) by the uniform Stirling expansion in the positive sector. The leading residual coefficient has relative error \(O((1+T)/N)\) since \(u<j\). On \(|z|=1/N\), \(H(z)=1+O(1/N)\) bounds the remaining finite ordinary-row sum by a geometric tail \(O(N^{j+1}/|t|)\) as in the cited formula (the sum stops at \(N\)). Here
\[
 N^{j+1}/|t|\le C E^{rj}/B^j=o(1).
\]
The additional factor \((1-1/t)^k\), with \(k=ji-s+u\), has error \(O((1+T)/|t|)\). We have therefore proved \(\sup_{|i|\le T}|A_u(i;x)-1|\le\delta_N=o(1)\) uniformly on all the circles and for both rows.

Expand \(A_u(i;x)-1\) in \(i\) through order \(e\) at a fixed \(x\). Its coefficients are at most \(\delta_N T^{-d}\). In the sum over \(i\) its polynomial part acts on \(g_u\) by precisely these coefficients times \(\mathcal E^d\), treating the coefficients at physical \(x\) as scalars. By (7) and \(W=o(T)\), the result divided by \(|g_0(x)|\) is at most \(C\delta_N E^{ru}W^{\mathbf1_{u>0}}\). The Taylor remainder is at most \(2\delta_N(E/T)^{e+1}\) at each actual integer index \(i\le e\). Its sum divided by \(|g_0(x)|\) is at most \(C\delta_N(E/T)^{e+1}E^{ru}\exp(CE)\) by (5) and the envelope bound. Since \(T/E\to\infty\), this too is negligible after multiplying by \(B^{-u}\).

For \(u\ge1\), the unperturbed section terms and these errors sum to \(o(|g_0(x)|)\) since \(\sum_{u=1}^{j-1}W(E^r/B)^u=o(1)\) by (2). The \(u=0\) error is \(o(|g_0(x)|)\) independently of the rate at which \(\delta_N\to0\). Rouché's theorem gives one true root in each disk, real and simple by conjugation. Replacing \(N\) by \(N-1\) in the lower high coordinate changes its scale by \(1+O(1/N)\) for the same \(\eta\), which is \(1+o(1/W)\). Shrinking the fixed radius constant initially leaves the disks of the two physical rows disjoint and in their required order.

## Joining the extreme roots to the ordinary row

For \(s>0\) the intermediate root, when present, has magnitude
\[
        \asymp_j N^{j+1}(B/E^r)^{j-s}.
\]
Indeed its surviving linear polynomial has slope \(a_{j-s}\asymp E^{r(j-s)}\). At its two fixed relative test points the other residue terms sum to \(O(E^r/B)\) via the exact exponents \(s(i-1)+u\) from the intermediate-coordinate expansion. The factorial errors are \(O(E^2/N)\) and the ordinary coefficient tail is \(O(N^{j+1}/|t|)\), both tending to zero. The least modulus of a nonzero high root is at least \(cN^{j+1}(B/E^r)^j\), from \(X\ge cE^{-rj}\). The high roots therefore all precede the intermediate roots on the negative real axis. Concurrent intermediate roots of the two rows differ by a scale factor comparable to \(B/E^r\to\infty\), and each of them has modulus larger than the entire ordinary circle.

For the ordinary intervals the uniform insertion estimate at the ordinary roots has expansion parameter \(O(\binom er\eta N^{3-j})=O(E^r/B)=o(1)\). The argument bounding the lower-order terms, including the Rouché count on \(|t|=K_jN^{j+1}\), is exactly the geometric estimate for growing \(e\), upon multiplying the \(k\)th marked summand by \(\eta^k\). At \(t=0\), even when \(\eta>1\), conditioning on the size-\(r\) block of one prescribed label gives \(P_v(0)/P_{v-r}(0)\ge\binom{v-1}{r-1}\). Since \(v\ge n-e-r\sim n\), the sum of absolute mark corrections relative to \(P_n(0)\) is at most \(\exp(C E^r\eta/n^{r-1})-1=o(1)\); the same proof covers the lower row. The signs in the ordinary gaps and the two positive constants thus have the required orientation. [Uniform ordinary estimates](growing-tags.md) · [Degree count and orientation in each residue](fixed-tags-all-thresholds.md)

The section roots, the intermediate roots and the ordinary gaps exhaust the degrees of both rows, giving strict negative interlacing. At each root \(t_i\), the identity \(\partial_\eta U_{n,e,\eta}=\binom er(t-1)U_{n-r,e-r,\eta}\) and the direction of interlacing give \(dt_i/d\eta=\binom er(1-t_i)U_{n-r,e-r,\eta}(t_i)/U_{n,e,\eta}'(t_i)>0\). The proof uses the inherited analytic control of ordinary zeros. The onset and a purely algebraic induction across all eligible sets remain open.
