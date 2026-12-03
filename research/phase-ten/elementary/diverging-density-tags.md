# Full interlacing when the bilateral tag density diverges

Fix \(j\ge4\), \(r=j-1,\ E=e+1,\ W=E\log(2E)\). There are constants \(c_j>0,n_j\) for which the actual rows satisfy
\[
 U_{n-r,e-r,\eta}\prec U_{n,e,\eta}
 \quad\text{with simple negative roots whenever}\quad
 n\ge n_j,\quad r\le e\le n,\quad W^2\le c_jn,\quad
                     0<\eta E^{j-2}\le c_j n^{j-3}.                    \tag{1}
\]
Every upper root increases strictly with \(\eta\) throughout the indicated activity interval. At \(j=4,\ \eta=1\), (1) reaches \(e\le c\sqrt n/\log n\) for a fixed \(c>0\). In particular it covers every fixed power \(e\le n^\beta,\ \beta<1/2\), including powers strictly above \(1/3\).

We use the ordinary, high, and finite-density results in the [bounded-density theorem](bounded-density-tags.md). Its scaled bilateral density was bounded. Here it can grow nearly as fast as the eligible count. The new estimate resolves the two conjugate directions separately while keeping the finite matching polynomial in the phase.

## Exact Gaussian integral for each direction

Write \(n=jN+s,\ 0\le s<j,\ A=1/(j+1),\ c=j!/j^r\), and put
\[
 h=\frac{c\eta}{N^{j-3}},\quad
 J_e(y)=\sum_{k\ge0}\frac{(e)_{\underline{rk}}}{(r!)^k k!}y^k,\qquad
 a_1=\binom er,\qquad D=a_1h .
\]
Denote the ordinary EGF by \(\exp(S(z)+tT_j(z))\), with \(S(z)=\sum_{k=1}^{j-1}z^k/k!\), \(T_j(z)=z^j H(z)/j!\), \(H(0)=1,\ H'(0)=A\). If \(T\) is a positive Gamma variable with density \(T^n e^{-T}/n!\), the eligible-block expansion gives exactly
\[
 \frac{U_{n,e,\eta}(t)}{n!}
 =[z^n]\,e^{S(z)+tT_j(z)}
          \mathbb E J_e\!\left(\eta(t-1)z^r/T^r\right).
 \tag{2}
\]
Indeed \(\mathbb E T^{-rk}=(n-rk)!/n!\) for each nonzero term. All expectations here are of finite polynomials.

Set \(u=zH(z)^{1/j}\) with analytic inverse \(z=\psi(u)\) near zero. Then \(T_j(z)=u^j/j!\) exactly, and \(M(u)=u/\psi(u)=1+(A/j)u+O(u^2)\). The coefficient integral (2) in variable \(u\) has, besides \(u^{-n}\,du/u\), the multiplier
\[
 e^{t u^j/j!}M(u)^n K(u)\,
        \mathbb E J_e\!\left(\eta(t-1)\psi(u)^r/T^r\right),\qquad
 K(u)=e^{S(\psi(u))}\psi'(u)M(u),\quad K(0)=1 .
 \tag{3}
\]

We first record a uniform local estimate for the matching polynomial. Its [negative-root factorization](mixed-high-sections.md) is \(J_e(y)=\prod_i(1+b_i y)\), \(b_i>0,\ \sum b_i=a_1\). In fact
\[
    \max_i b_i\le C_j e^{r-1},\qquad
    (\log J_e)'(y)=a_1[1+O_j(e^{r-1}|y|)]
 \tag{4}
\]
on \(e^{r-1}|y|\le c'_j\). To prove the first bound, partition the matchings according to the last eligible vertex to get \(J_m=J_{m-1}+\binom{m-1}{r-1}yJ_{m-r}\). For \(|y|\le c''_j e^{1-r}\) induction yields \(|J_m/J_{m-1}-1|\le1/2\) up to \(m=e\), since the denominator of the extra term is the product of at most \(r-1\) earlier ratios, each of modulus at least \(1/2\). The initial ratios equal one. Thus this disk is zero-free. The factorization proves the derivative bound by summing \(b_i/(1+b_i y)\). It also gives \(\log J_e(y)=a_1y+O_j(a_1e^{r-1}|y|^2)\). Throughout this disk normalized ratios satisfy \(|J_m/J_{m-1}-1|\le C_j e^{r-1}|y|\), \(e-r<m\le e\), by the same recurrence.

Suppose \(e\to\infty,\ e=o(\sqrt N)\), \(D\to\infty,\ D=o(e)\). Set \(t=-j!N^{j+1}/x^j\), and consider any sequences with \(c_0\le x\le C_0D\) for fixed \(c_0,C_0>0\). The next formula is uniform also at \(x'=x e^{v/Q}\), \(|v|\le C_1\), with \(Q=Ax+D/x\to\infty\). For readability write \(x\) for the possibly complex location in the formula. With \(T_N=n!/((j!)^N N!)\) and \(\omega^j=-1\), the actual row satisfies
\[
 \frac{x^s U_{n,e,\eta}(t)}{T_N N^s t^N}
  =\frac1j\sum_{\omega^j=-1}\omega^{-s}e^{Ax\omega}
            J_e\!\left(\frac{h}{x\omega}\right)(1+o(1)).
 \tag{5}
\]
The relative errors apply to each individual summand. With zero activity the same formula, omitting \(J_e\), holds for \(1\ll x=o(\sqrt N)\), also on \(|v|\le C_1\) with \(Q=Ax\).

To prove (5), use in (3) the \(j\) arcs \(u=(x/N)\omega e^{i\phi},\ |\phi|\le\pi/j\). Since \(x=o(\sqrt N)\), \(M(u)^n K(u)=\exp(Ax\omega e^{i\phi})(1+o(1))\) uniformly on them. Put \(y_0=\eta(t-1)\psi(u)^r/n^r\). Direct substitution gives \(y_0=(h/(x\omega))e^{ir\phi}(1+O_j((1+|x|)/N+1/|t|))\). In particular \(q_0=a_1|y_0|=O_j(D/|x|)=o(e)\) and \(q_0=o(\sqrt n)\). The variation of \(\log J_e\) from the displayed relative error in \(y_0\) is \(o(1)\) by (4).

The Gamma expectation in (3) is \(J_e(y_0)(1+o(1))\), uniformly on the arcs. For \(T\ge n/2\), (4) gives
\[
 |\log J_e(y_0(n/T)^r)-\log J_e(y_0)|
                \le C_j q_0\,|T/n-1|.
\]
The factor \((n/T)^r\) is bounded and its deviation from one is at most \(C_j|T/n-1|\). The Gamma moment generating formula gives \(\mathbb E e^{b_0|T/n-1|}=O(1)\) for \(b_0=O(q_0)=o(\sqrt n)\), by summing the positive and negative exponential bounds; \(\mathbb E|T/n-1|^2=O(1/n)\). Cauchy–Schwarz therefore controls the integrated relative error by \(O(q_0/\sqrt n)=o(1)\). For \(T<n/2\), bound the finite polynomial termwise. Its \(k\)-th absolute factor has Gamma multiplier at most
\[
 \frac{n^{rk}(n-rk)!}{n!}\,
        \mathbb P\{\operatorname{Gamma}(n-rk+1,1)<n/2\}
            \le C e^{-c'n}
\]
since \(rk\le e=o(\sqrt n)\), by the factorial product and the exponential Markov bound on that Gamma lower tail. The remaining absolute series sums to at most \(e^{q_0}\), whereas \(|J_e(y_0)|\ge e^{-C_jq_0}\) by (4). This proves the expectation estimate without assuming small absolute errors in a sum over the directions.

On each arc the remaining ordinary factor is \(e^{N e^{ij\phi}-in\phi}\). Relative to its value at zero its modulus is bounded by \(e^{-cN\phi^2}\). The log change in the tag and ordinary multipliers from \(\phi=0\) is \(O_j((|x|+D/|x|)|\phi|)\) using (4); here \(|x|+D/|x|=o(\sqrt N)\). The Gaussian mean of this variation, including its exponential, tends to zero. After \(\phi=\theta/\sqrt N\), the ordinary phase linear term is \(-is\phi\), the quadratic term is \(-j^2\theta^2/2\), and the cubic remainder tends to zero on bounded \(\theta\)-intervals. The absolute Gaussian bound supplies domination. The integral of each arc hence contributes its value \(e^{Ax\omega}J_e(h/(x\omega))\) at the saddle, times \(e^N/(j\sqrt{2\pi N})(1+o(1))\), including the contour factor \(1/(2\pi)\). The normalization in (5) contributes \(N!N^{-N}\); the factors \((-1)^N\) from \(t^N\) and \(\omega^{-n}\) cancel, leaving \(\omega^{-s}\). Stirling gives (5). With \(D=0\) only the ordinary multiplier estimates are required.

## The moving phase and the adjacent row

Put \(\theta=\pi/j,\ \omega_\pm=e^{\pm i\theta}\), and
\[
 L_\pm(x)=Ax\omega_\pm+\log J_e(h/(x\omega_\pm)),\quad
 \Phi(x)=\frac{L_+(x)-L_-(x)}{2i}-s\theta,\quad
                   L_0(x)=(L_+(x)+L_-(x))/2.
\]
Use the log branch equal to zero at zero tag argument. For \(x>0\) the two values are conjugate. The real portions of the directional exponents in (5) are \(Q\operatorname{Re}\omega+o(Q)\), since \(\log J_e(y)-a_1y=O((D/x)^2/e)=o(Q)\). The two selected directions exceed all others by at least \(c_jQ\), and \(Q\ge2\sqrt{AD}\to\infty\). Varying \(\log x\) by \(O(1/Q)\) changes each exponent by only \(O(1)\) by (4). Multiplying the exact normalized row by \(j e^{-L_0(x)}/2\) gives, uniformly on every such complex disk,
\[
                       \cos\Phi(x)+o(1),\qquad
              \frac{d\Phi}{d\log x}=Q\sin\theta+o(Q)
                                      \quad(x\text{ real}).             \tag{6}
\]
The derivative uses (4) in the two selected modes and retains the full tag log in \(\Phi\); its nonlinear contribution to the phase itself can grow.

At an actual real root \(\cos\Phi=o(1)\). In variable \(v=Q\log(x'/x)\), Cauchy on a disk of fixed radius gives derivative \(o(1)\) for the error in (6). Thus the normalized derivative at that root has modulus tending to \(\sin\theta>0\), excluding a double root. For the adjacent row \(n'=n-r,\ e'=e-r\), its residue \(s'\) equals \(s+1\bmod j\); \(N'=N\) or \(N-1\). At the same physical \(t\) take \(x'=x(N'/N)^{(j+1)/j}\) and \(h'=c\eta/(N')^{j-3}\). Changing \(x,h\) to \(x',h'\) in either leading exponent costs \(O_j(Q/N)=o(1)\). Further, (4) and the \(r\) successive recurrence ratios give
\[
       \log J_e(h/(x\omega_\pm))-
           \log J_{e-r}(h/(x\omega_\pm))=O_j(D/(xe))=o(1).
\]
Consequently the angular phases of the two rows at one physical marking differ by \(\theta+o(1)\) up to sign and an integer multiple of \(\pi\). Two cosines with that phase gap cannot both tend to zero. This excludes a common root throughout the moving range.

## Joining the two exterior ranges

It suffices to prove the sequential assertion \(W^2/N\to0,\ \eta E^{j-2}/N^{j-3}\to0\). If no common \(c_j,n_j\) existed, counterexamples could be chosen with both normalized quantities tending to zero. Traverse the activity from the strictly ordered small-activity starting interval up to any offending one. The leading coefficients stay positive and the degrees are fixed for positive activity. Both constant terms stay positive: the perturbation bound of the bounded-density proof is \(\exp(C_j \eta E^r/n^{r-1})-1=O(D/N)+o(1)\), here \(D=o(e)\) if \(e\to\infty\), and bounded \(e\) is already covered. Thus a first loss produces a repeated negative or a common negative root \(t_*\). If the density \(D\) at the first loss stays bounded along a subsequence, the bounded-density theorem applies with a fixed density bound. We may therefore suppose \(D\to\infty,\ e\to\infty,\ D=o(e),\ e=o(\sqrt N)\), using parameters at the first loss.

Set \(x_*=(j!N^{j+1}/|t_*|)^{1/j}\). If \(x_*\to0\), the common frozen high sections and the coefficient-index comparison in the [extreme physical tail proof](bounded-density-tags.md) apply unchanged. Those estimates use \(N^{j+1}/|t_*|\to0\) for the frozen ordinary weights and \(E\log(2E)\ll\sqrt N\) for the Gamma error; no upper bound on \(D\) enters this part of the proof. They exclude both repeated and common roots.

If \(x_*/D\to\infty\), choose \(L\) with \(D\ll L\ll\min(x_*,\sqrt N)\). For each of the finitely many ordinary row sizes used as interval boundaries, the untagged case of (5) puts an ordinary negative root at reciprocal coordinate \(L+O_j(1)\): the two dominant exponentials at this location have distinct real-part gap from the other directions and give \( \cos(Ax\sin\theta-s'\theta)+o(1)\) after normalization. Test opposite signs on a fixed-length interval. Its physical coordinate is calculated with its own quotient \(N'=N+O_j(1)\); in the common coordinate this changes \(L\) by \(O(L/N)=o(1)\). Thus the ordinary anchors on either side of \(t_*\) all have reciprocal coordinate at least \(L/2\), except the possible endpoint 0 in the physical mark.

At each such nonzero anchor the actual insertion parameter for the whole activity path tends to zero. Indeed in the inner and ordinary Gaussian ranges the [uniform contour bound](growing-tags.md) gives \((1+|t|)R^r=O_j(n)\), so \(\eta E^r(1+|t|)R^r/n^r=O(D/n)\). In the exterior ordinary saddle one has \(|t|=j!M/w^j,\ R=w=O_j(1),\ M\asymp_j n\) and \(nw\asymp_j x\) in the reciprocal coordinate. Thus \((1+|t|)R^r\le C_j(1+n^2/x)\), and the same normalized insertion parameter is \(O_j(D/n^2+D/L)=o(1)\). The ordered signs from the four ordinary-anchor comparisons persist for both rows on the entire path, since smaller activities only improve the bound. As in the bounded-density proof, ordinary sign intervals at the small-activity start contain precisely their designated root; their endpoints never have a moving root and the counts stay constant up to and including the first loss. This excludes a repeated or common root there. At zero both constant terms were already checked.

All other putative first losses have a subsequence with \(c_0\le x_*\le C_0D\), which (6) excludes. This proves (1). The exact identity \(\partial_\eta U_{n,e,\eta}=\binom er(t-1)U_{n-r,e-r,\eta}\), the strict interlacing orientation inherited from the starting interval, and positivity of the leading coefficients give strictly positive velocity of each upper root.
