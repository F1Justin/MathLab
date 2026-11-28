# Strict interlacing at every gap in a growing window above the logarithmic scale

Suppose \(L=\log n,\ j/L^{3/2}\to\infty,\ j=o(\sqrt n)\). Let \(x_{n,i}\) be the positive magnitudes of the negative roots of \(P_{n,j}\) in increasing order, keeping \(j\) fixed in the window of rows from \(n\) to \(n+j\). For all sufficiently large \(n\),
\[
       x_{n+l,i}<x_{n,i}<x_{n+l,i+1},\qquad 1\le l\le j ,
\]
with each inequality required whenever both its indices exist. More generally all pairs of rows in this window obey the same directed order. The [full-row theorem](logarithmic_full_rows.md) supplies simple negative roots throughout this range.

For \(i=O(nL/j^2)\), the assertion is the [inner Lambert interlacing theorem](lambert_inner_circles.md). We extend the [outer coefficient-insertion proof](coefficient_row_shifts.md) to all sequences \(ij^2/(nL)\to\infty\) in the stated logarithmic range; its outer conclusion in fact holds for \(j=O(\sqrt n)\). Together the two alternatives cover every rank by subsequences. The intermediate row comparisons hold with the same \(j\) after displacing the row by at most \(j=o(n)\), so the result applies to all pairs.

Use the notation \(C(m,k),H,\nu,\sigma^2\) and \(d=(j+\nu)^2/\sigma^2\) of the coefficient-insertion proof. In the region of strongly separated roots take the new residual cutoff
\[
                 m_a=\frac{j^2}{C_0 L(1+\log j)}
\]
with fixed sufficiently large \(C_0\). Then \(m_a/j\to\infty\), since \(j/(L(1+\log j))\to\infty\). For residual \(m'=n-ij\le2m_a\), the Bell saddle on each of the three neighboring steps is at most \(O(1+\log j)\). The triangular integral of the curvature is therefore \(\gg j^2/[(m'+4j)(1+\log j)]\), which exceeds \(40L\) if \(C_0\) is sufficiently large. The entropy comparison costs only \(4L\), so the independent brackets of relative width \(8n^{-30}\) hold exactly as before, including at the last index. In the row-ratio comparison using \(J(M,K)=C(M+1,K)/C(M,K)\), use \(w=1+\log(2+m'+j)\ll1+\log j\) in place of \(L\). At \(M\in[m'+\lfloor j/2\rfloor,m'+j]\), Gaussian insertion gives relative error \(O(w/\sigma^2)\), and displacement of the radius costs \(\gg j/[(m'+j)w]\). The latter dominates since \(j/w^2\to\infty\). For this real-saddle estimate the unmarked complementary-arc loss \(\gg M/w^2\) absorbs any fixed power of \(M\), by \(M\ge j/3\to\infty\) and \(w=O(1+\log M)\). The other row ratio is unchanged and exceeds \(1+1/i\). Both true ratio gaps exceed the root-bracket errors.

On the remaining indices \(k=i-1,\ m=n-jk\ge m_a\), put \(w=1+\log(2+m)\). Take the extended half-integer cutoff \(T=30/d+C_1\sqrt{L/d}+O(1)\) with the final bounded term at least 3. In addition to \(kd\to\infty\) one has
\[
 \begin{split}
  &T=o(k),\qquad jT/m=o(1),\qquad wj T/\sigma^2=o(1),\\
  &m/w^2\gg L+1/d\quad\text{with ratio tending to infinity}.     \tag{1}
 \end{split}
\]
For the last line use \(1/d\ll mw/j^2\) and \(j^2/w^3\to\infty\). At \(m=m_a,\ m_a/[(1+\log(2+m_a))^2 L]\gg j^2/[L^2(1+\log j)^3]\to\infty\), and \(m/(1+\log(2+m))^2\) eventually increases. Similarly
\[
 \frac{w jT}{\sigma^2}\ll w/j+wj/m+w\sqrt{L/m}=o(1),\qquad
 \frac{jT}{m}\ll w/j+j/m+\sqrt{w L/m}=o(1).
\]
For \(wj/m\) the extreme is at \(m_a\) and is \(O(L(1+\log j)^2/j)=o(1)\). To verify \(T=o(k)\), if \(m\ge n/2\) then \(k\nu=O(nL/j^2)=o(n)\), the Bell mean is of order \(n\), and \(\sigma^2\asymp nL\). Thus \(dL=O(j^2/n)=O(1)\), so \(T=O(1/d)=o(k)\). If \(m<n/2\), then \(k\asymp n/j\), \(kd\gg j/L\to\infty\), and \(\sqrt{L/d}/k\ll L/\sqrt n\). This proves (1).

Use the [central angular interpolation](logarithmic_outer_circles.md) on a fixed sufficiently large multiple of the disk \(T+2\pi/d\). Its complex saddle contractions, uniform Gaussian estimates, and Cauchy curvature bounds require \(wjT/\sigma^2=o(1)\) and \(jT/m=o(1)\), just proved. In particular after subtracting its real central normalizing constant the logarithmic Gaussian prefactor is uniformly \(o(1)\) on the larger disk. Its second derivative on the smaller disk is \(o(T^{-2})=o(d)\). The curvature from the factorial is \(O(1/k)=o(d)\), and relative variation of the main saddle curvature is \(o(1)\). Use only the central arc throughout the complex construction. The absolute errors when replacing true coefficients at supported integer offsets by this interpolation, **relative to each corresponding true coefficient**, are \(\exp[-\Omega(m/w^2)]\). The same bound applies to both row insertions, which are normalized integrals with additional multipliers \(e^{-i\theta}\) or \(H(s(h)e^{i\theta})/H(s(h))\). On the positive real saddle these multipliers are bounded in modulus by one, and the central integrals with multipliers have nonvanishing normalized main terms. The angular loss from the Bell and \(H\) factors together is \(\gg m/w^2\) outside the central arc uniformly, as in the cited construction.

The local moment cancellation in the [two-insertion proof](coefficient_row_shifts.md) uses the angular third cumulant \(O(w\sigma^2)\) on the central arc. Hence the analytic ratios \(A(h),B(h)\) still satisfy its (3), with the normalized angular errors divided by the respective slopes \(O(w/j)=o(1)\). At exact integer offsets they now match their true row ratios with relative error \(\exp[-\Omega(m/w^2)]\). Both slopes are at least \(c n^{-2}\). By (1), for every fixed \(B_0,C>0\) these interpolation and insertion errors are \(o(n^{-C}\exp[-B_0/d])\), uniformly. Consequently they remain negligible after subtraction of the real central multiplier, division by either row-insertion slope, and the full complex exponential loss \(\exp[-(\pi^2/2+o(1))/d]\). More explicitly, when \(d\to0\), the sum of the positive base weights up to the cutoff is \(O((1+d^{-1})\exp[(\beta^2/2+o(1))/d])\) at its real tilt \(\beta=o(1)\). Interior real-curvature bounds give this estimate by completion of the square and Gaussian summation, independently of the size of \(T\). For \(d\to d_*>0\) this sum is bounded at the tilts in use. For \(d\to\infty\) it is bounded at the two-active-coefficient radius. Thus the same negligible comparison holds in every curvature regime.

At the genuine tails \(T\) the quadratic loss is \(\gg1/d+C_1^2 L\), and the adjacent true-coefficient ratios retain the geometric bounds, using the integer errors above and log-concavity. The half-integer contour uses only the holomorphic central interpolation, so the weighted saddle and the two-frequency estimates in the two-insertion proof apply with the same endpoint ranks. Its three limits \(d\to0,\ d\to d_*\in(0,\infty),\ d\to\infty\) give respectively the sine, the derivative of the bilateral Gaussian sum, and the pair of adjacent terms with their directed signs. Therefore the same proof places rank \(i\) in the \(n+1\) row before the old root and rank \(i+1\) in the \(n+j\) row after it. Chaining the first inequality supplies each intermediate lag, with the endpoint brackets already covering the last rank.
