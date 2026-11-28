# Strict interlacing of the outer ranks by two coefficient insertions

Fix \(\alpha,\eta>0\), and suppose \(n^\alpha\le j\le n^{1/2-\eta}\) as \(n\to\infty\). Index the negative roots of \(P_{n,j}\) by increasing positive magnitude \(x_{n,i}\); their simplicity follows from the [all-power theorem](all_power_thresholds.md). Then, uniformly along any sequence of ranks satisfying
\[
               \frac{i j^2}{n\log n}\longrightarrow\infty ,
\]
one has
\[
                x_{n+l,i}<x_{n,i}<x_{n+l,i+1}
                \qquad(1\le l\le j) .                              \tag{1}
\]
The right inequality is required when index \(i+1\) exists. This covers the largest roots as well as the bulk; the left-out scale is \(O(n\log n/j^2)\) at the innermost end. The same proof gives (1) under the more local condition \(kd\to\infty\) below when the outermost elementary case does not apply. Constants may depend on \(\alpha,\eta\).

Work in the shifted variable of the [factorial-moment coordinates](growing_threshold.md). Write \(a_{n,i}=C(n-ji,i)/(i!(j!)^i)\), \(C(M,K)=[z^M]\exp(e^z-1)H(z)^K\), \(H=\sum_{h\ge0}j!z^h/(j+h)!\). Denote a root magnitude in this variable by \(r_{n,i}=1+x_{n,i}\). We prove the two bracketing directions using ranks \(n+1\) and \(n+j\). All the estimates remain valid after displacing the sample size by at most \(j\) and either coefficient index by at most one, when that root exists. Monotonicity across the intervening individual rows then gives (1).

## The strongly separated end, including the highest degree

Let \(L=\log n\), and \(m_a=j^2/(C_0 L^2)\), with an absolute sufficiently large \(C_0\). The coefficient ratios \(R_{n,i}=a_{n,i-1}/a_{n,i}\) satisfy
\[
 \frac{R_{n+1,i}}{R_{n,i}}\le 1-c\,\frac{j}{(n-ij+j)L},\qquad
 \frac{R_{n+j,i+1}}{R_{n,i}}\ge 1+1/i .                           \tag{2}
\]
For the second bound put \(I(M,K)=C(M,K+1)/C(M,K)\). It increases weakly with \(M\) because \(I\) is the positive sum of \(C(M-h,K)/C(M,K)\) with weights \([z^h]H\), and \(C(\cdot,K)\) is log-concave. It decreases weakly with \(K\) because \(I(M,K+1)\) is a positive weighted average of \(I(M-h,K)\). With \(m'=n-ij\), the ratio on the right in (2) is exactly \((1+1/i) I(m'+j,i-1)/I(m',i)\).

For the first bound \(J(M,K)=C(M+1,K)/C(M,K)\) decreases in \(M\) and increases in \(K\), the latter by the monotonicity of \(I\) in \(M\). Therefore the left ratio in (2) is \(J(m'+j,i-1)/J(m',i)\le J(m'+j,i-1)/J(m'+\lfloor j/2\rfloor,i-1)\). At \(M\ge j/3\) and real positive saddle radius \(r\) with \(re^r+K D\log H(r)=M\), put \(\sigma^2=(1+r)r e^r+K D^2\log H(r)\). The estimate
\[
        J(M,K)=r^{-1}(1+O(L/\sigma^2))
\]
follows by inserting \(e^{-i\theta}/r\) in the saddle integral, as detailed below. Here \(cM\le\sigma^2\le C LM\). Integrating \(\partial_M\log r=1/\sigma^2\) between the two positive arguments yields a log gap \(\gg j/[(m'+j)L]\); the two errors are \(O(L/(m'+j))\), negligible since \(j/L^2\to\infty\). This proves (2), including \(m'=0\).

If \(m'=n-ij\le 2m_a\), the ratios of consecutive \(R\)'s adjacent to this location in each of the three rows are at least \(n^{30}\), wherever they exist. Indeed the negative second derivative of the saddle exponent along one coefficient step is \((j+\nu)^2/\sigma^2\), where \(\nu=D\log H\). Its integral against the triangular kernel \(1-|t|\) on \([-1,1]\) is \(\gg j^2/[(m'+4j)L]\), also for the neighboring indices with residual \(m'+O(j)\). Replacing the three saddle exponents by log coefficients costs at most \(4L\) by the entropy bound in the [uniform outer proof](uniform_outer_curvature.md), including at residual zero. Choose \(C_0\) sufficiently large and use \(m_a/j\to\infty\). At the two radii \(R_{n,i}(1\pm 8n^{-30})\) the terms \(i-1,i\) determine the alternating signs, since every outer term is initially \(O(n^{-30})\) of the nearer term and then decreases geometrically. On these two complete circles the larger of the two terms likewise dominates the sum of the others, so the bracket isolates the absolute index \(i\); this also covers a truncated end. The identical brackets hold in the other two rows at the respective indices. Both gaps in (2) dominate \(O(n^{-30})\). This proves the two bracketing directions throughout this end.

## Interpolating the two changes of row

For the remaining indices use \(k=i-1,\ m=n-kj\ge m_a\) and the full coefficient saddle at \(M=m,\ K=k\), of real radius \(r_0\). Write \(\nu_0=D\log H(r_0)\), \(\sigma_0^2=(1+r_0)r_0e^{r_0}+kD^2\log H(r_0)\), and
\[
     d=(j+\nu_0)^2/\sigma_0^2,\qquad
     \lambda=d/(j+\nu_0),\qquad \tau=\lambda\nu_0+1/(k+1).
\]
Here \(kd\to\infty\) follows from the stated rank hypothesis since \(\sigma_0^2\ll n L\), and \((\lfloor n/j\rfloor-k)d\gg j/L\). Both \(\lambda,\tau\) are bounded below by a fixed negative power of \(n\).

We record a slightly wider localization than in the [two-frequency circle lemma](discrete_saddle_circles.md). Use a half-integer truncation length
\[
        T=30/d+C_1\sqrt{L/d}+3+O(1)
\]
with an absolute large \(C_1\), increasing it by a bounded amount if needed. When \(d\to0\) the Fourier rectangle also has height \(2\pi/d\). On \(|s|\le 4(T+2\pi/d)\) the full saddle interpolation gives
\[
 f(s)=\log C_*(s)-\log\Gamma(k+1+s)-(k+s)\log(j!),\qquad
               f''(s)=-d(1+o(1)).
\]
Here \(f(h)=\log a_{n,k+h}\) at all supported integral arguments on the disk. To check the ranges, \(d=O(L^2)\), \(dT=O(1+L^2)\). If \(k\le n/(2j)\), then \(m\ge n/2\) and \(d\ll j^2/n\ll n^{-2\eta}\), so \(T=O(1/d)=o(k)\). Otherwise \(k\asymp n/j\), \(k d\gg j/L\), so again \(T=o(k)\). Also \(T=o(m/j)\). The inverse-saddle disk and the relative angular approximation from the [full-saddle proof](fifth_power_threshold.md) apply with \(\widetilde R=\max(1,m/j^2)L^4\): \(j\widetilde R/m=O(L^6/j)=o(L^{-3})\), and \((T+1/d)/\widetilde R=o(1)\). The saddle curvature on the smaller disk differs from its real value by relative \(O(Ld T/j)=o(1)\) from the inverse equation, and the logarithm of the Gaussian prefactor and analytic relative error is \(O(L)\) on \(\widetilde R\), hence has second derivative \(O(L/\widetilde R^2)=o(d)\) on the small disk. The gamma second derivative costs \(O(1/k)=o(d)\). These are the estimates of the [all-power crossover](all_power_thresholds.md), with the slightly larger \(T\) and the harmless extra logarithm in the lower bound on \(m\).

There are real-on-real analytic insertions \(A(s),B(s)\) on this disk with the integer values
\[
 A(h)= r_0\frac{a_{n+1,k+h}}{a_{n,k+h}},\qquad
 B(h)=\frac{(k+1)j!}{H(r_0)}\frac{a_{n+j,k+1+h}}{a_{n,k+h}} .
\]
Uniformly on the disk they obey
\[
 A(s)=1+\lambda s+o(\lambda(1+|s|)),\qquad
 B(s)=1-\tau s+o(\tau(1+|s|)).                                  \tag{3}
\]
To see this, use the complex saddle \(r(s)\) for \(C_*(s)\), and write \(\langle\cdot\rangle_s\) for its normalized angular integral. In the two ratios the required insertions are exactly
\[
 \frac{r_0}{r(s)}\langle e^{-i\theta}\rangle_s,\qquad
 \frac{k+1}{k+1+s}\,
             \frac{\langle H(r(s)e^{i\theta})\rangle_s}{H(r_0)} .
\]
The integrals normalized by their values at \(\theta=0\) equal \(1+O(L/\sigma_0^2)\) and \(1+O(\nu_0 L/\sigma_0^2)\), respectively. Here is the cancellation giving the extra power. On \(|\theta|\le c/L\) the kernel, with its center value divided out, has log \(-\sigma^2(s)\theta^2/2+O(L\sigma_0^2|\theta|^3)\), with both real parts bounded above by \(-c'\sigma_0^2\theta^2\). The normalized multiplier minus one equals \(c_s\theta+O(b_s\theta^2)\), with \(|c_s|\ll b_s\), taking \(b_s=1\) or \(b_s=\nu_0\). The first term integrates to zero against the complex Gaussian. The difference from that Gaussian costs \(O(b_s L\sigma_0^2)\) times its normalized fourth absolute moment, that is \(O(b_s L/\sigma_0^2)\). The quadratic Taylor term costs \(O(b_s/\sigma_0^2)\). All other arcs have exponentially small relative integral by the full-saddle proof; for the latter multiplier the bound \(O(\nu_0)\) on its difference from one holds even there. This argument also works on the real saddle for \(M\ge j/3\) in (2), since the outer-arc loss \(\gg M/L^2\) dominates all powers and the Gaussian integral has positive size.

Now \(\partial_s\log r(s)=-(j+\nu(r(s)))/\sigma^2(s)=-\lambda(1+o(1))\). Its integrated change is \(O(\lambda T)=o(1)\). Also \(\nu(r(s))=\nu_0(1+o(1))\), including when \(r_0\) is small, by the linear term of its defining series. Integrating \(D\log H=\nu\) and expanding \((k+1)/(k+1+s)\) proves (3); the two angular errors divided by \(\lambda\) and by \(\tau\), respectively, are \(O(L/j)\).

## Weighted signs at the old zero

Normalize the base Laurent sum by centering at \(k\), removing \(f'(0)\) from its linear term, and evaluating on a circle with additional positive radius factor \(e^b\). Thus at angle \(\theta\) the terms in this sum are \(\exp(F(h)+(b+i\theta)h)\), \(F(s)=f(s)-f(0)-s f'(0)\). The new rows use insertions \(A\) and \(B\), with positive scaling factors; restoring the omitted power gives index \(k\) for \(A\) and \(k+1\) for \(B\). For \(B\) an actual extra term at the far left belongs to its own tail. We compare the two insertions separately, writing \(W=A\) or \(B\), and \(\omega=\lambda\) or \(-\tau\) for the corresponding slope in (3).

First suppose \(d\to0\). In the [two-frequency lemma](discrete_saddle_circles.md) use the new \(T\) for each vertical cutoff. Both supports extend past both cutoffs. There are two nearby tilts \(b_0,b_1=o(1)\), characterized by \(\Im E_\pi(b_0)=0,\ \Im E_\pi(b_1)=\pi\), with \(b_1-b_0=(1+o(1))d\). Indeed \(\partial_b\Im E_\pi=\Im z_\pi=(\pi+o(1))/d\) there, and the proof gives \(b_0=o(1)\). The same positive-real-part argument as in that lemma gives respective counts \(k,k+1\); at the latter endpoint the leading phase increases by \(\pi\). Let \(b\) be the tilt of that unique old root in this gap. The two conjugate contributions imply \(\Im E_\pi(b)=\pi/2+o(1)\). On the full endpoint circles the insertion \(W=1+o(1)\) on the saddles and their Gaussian widths, uniformly for both frequencies and all angles, by (3), since \(|\omega|/d\le 1/(j+\nu_0)+\nu_0/(j+\nu_0)+1/((k+1)d)=o(1)\). Thus the counts at \(b_0,b_1\) remain \(k,k+1\) for \(A\), and become \(k+1,k+2\) for \(B\).

At the old zero one may subtract the real scalar \(\Re W(z_\pi)\) from the insertion without changing its sum. At the upper-frequency saddle its value becomes \(i(1+o(1))\pi\omega/d\) by (3). Its normalized Gaussian integral has the same value with additive error \(o(|\omega|/d)\). Indeed on a disk of fixed radius times \(1/d\) about that saddle (3) gives \(|W-1|\ll|\omega|/d\); Cauchy's estimate bounds its derivative there by \(O(|\omega|)\). The integration width \(O(1/\sqrt d)\) and Gaussian domination give the assertion. The lower-frequency contribution is conjugate. Hence the sign of the weighted centered sum is the sign of \(-\omega\), since \(\sin(\Im E_\pi)\to1\).

For completeness the errors off the main saddle are small even in relation to the insertion. On the rectangle the centered insertion is bounded by \(C|\omega|(1/d+|z|)\) by (3). The horizontal kernel-expansion errors in the two-frequency lemma acquire at most \(O(|\omega|/d)\) after Gaussian integration: in \(\Re z\) their controlling Gaussian has width \(O(1/\sqrt d)\), center \(O(1/d)\), and \(|\Im z|\le2\pi/d\). Enlarging the \(o(1)\) in the strictly losing exponents absorbs polynomial factors in \(1/d\). The vertical sides and omitted coefficient tails in **both** polynomial rows contribute \(O(e^{-100/d} n^{-10})\) in units of the central term, by the choice of \(T\); for the tails use \(F(h)=-d h^2(1+o(1))/2\) there, the bounded real tilt, and the log-concavity of each row after inspecting its two cutoff terms. Their ratios for the new rows have the extra multiplier \(W(h)/W(h\mp1)=1+o(1)\) there by (3), since \(|\omega|T=o(1)\). For the shifted horizontal line outside the saddle's fixed \(1/d\)-neighborhood use the same linear bound on the insertion times its real Gaussian tail. These estimates also justify the uncentered endpoint counts above. Since \(|\omega|\) is bounded below by a negative power of \(n\), \(C_1\) and the exponent 10 may be enlarged if needed; in fact \(\lambda\gg 1/n^2,\ \tau\ge1/(n+1)\).

If \(d\to d_*\in(0,\infty)\), the base weights tend for each fixed \(h\) to \(e^{-d_*h^2/2+bh}\). Their bilateral Laurent limit at \(b=0\) is positive on the unit circle by Poisson summation. At \(b=d_*\) it is a positive constant times \(e^{i\theta}\) times the same positive function. The two counts are \(k,k+1\), or \(k+1,k+2\) with the extra index for \(B\). The negative-axis limiting sum has its unique simple zero on this interval at \(b=d_*/2\), with negative derivative there, by the Jacobi triple product
\[
 \sum_{h\in\mathbb Z}q^{h^2}z^h
   =\prod_{m\ge1}(1-q^{2m})(1+q^{2m-1}z)(1+q^{2m-1}/z),
       \qquad q=e^{-d_*/2},\quad z=-e^b .
\]
The old tilt thus tends to \(d_*/2\). At its zero, subtract 1 and divide the insertion by \(\omega\) in (3); the resulting sum converges to this strictly negative derivative. The same tail bounds as above justify convergence: on \(|h|\le T\) the divided insertion is \(O(1+|h|)\) against a Gaussian majorant, and beyond \(T\) each unnormalized row tail is \(O(n^{-10})\).

If \(d\to\infty\), instead scale the radius by \(R_{n,k+1}=a_{n,k}/a_{n,k+1}\), so that the positive-radius terms \(h=0,1\) coincide. On the endpoint circles of radii \(0.9R_{n,k+1},1.1R_{n,k+1}\) the two active terms determine counts \(k,k+1\) by monomial dominance, shifted up by one for \(B\). Indeed their neighbors are \(O(e^{-c d})\) of them by the curvature bound, also with the insertions by (3), and log-concavity bounds all subsequent ratios. The old radius divided by \(R_{n,k+1}\) tends to one by the same isolation. The insertion divided difference \((W(h)-W(0))/\omega\) tends to 1 at \(h=1\); its \(h=0\) term vanishes. Multiplication by the alternating sign gives limit \(-1\). On \(1<|h|\le T\) and at \(h=-1\) the divided differences are \(O(1+|h|)\) and the terms decay geometrically with ratio \(O(e^{-c d})\); beyond the cutoffs the true row tails are \(O(n^{-10})\). For this last bound the base log weight is at most \(-c d |h|(|h|-1)\) within the cutoff, by the real curvature estimate, and \(T\ge C_1\sqrt{L/d}+2\).

In each of the three regimes the weighted sum at the old root has sign \(-\operatorname{sgn}\omega\) before restoring its index. The centered sum for \(A\) is positive at the lower endpoint and negative at the upper; its root \(k+1=i\) precedes the old one. For \(B\) the centered sum has the same endpoint signs but is positive at the old root, so its root \(k+2=i+1\) follows the old one. The endpoint counts guarantee uniqueness and identify these absolute indices. This proves the two desired inequalities for \(n+1\) and \(n+j\) along every subsequence, and completes (1).
