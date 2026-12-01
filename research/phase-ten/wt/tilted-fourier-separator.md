# A certified finite gap for nonnegative symmetric WT windows

For a single nonnegative symmetric mass-one WT window, allowing random or signed admissible tables,
\[
 \alpha\beta>\frac89+\frac{7}{20\,000\,000}.
\]
The floor is \(7/3\) times the phase-eight value and \(21/20\) times the phase-nine value. For a real even window of mass one with \(\|V*V-A\|_1\le711/50000\), the same certificate forces at least \(22009769/10^{12}\) negative mass.

Use the [phase-nine centered test](../../phase-nine/fourier/separation.md) with step \(h=16/5\) and integer factor \(v=(145,-493,851,-1000,851,-493,145)\). The normalized test \(\phi=|\sum v_k e^{ikhx}|^2/(\sum |v_k|)^2\) lies between zero and one. Its Fourier coefficients \(w_j\) have alternating signs. For \(g=\sqrt{\widehat A}\), signed even \(f=\widehat V\) and \(e_j=f(jh)^2-g(jh)^2\), one has \(|e_j|\le\eta=711/50000\).

At negative Fourier weights use the lower chord for the square root, as before. Positivity of \(f\) on \([0,16]\) follows by continuity from zero frequency. The earlier bounds suffice up to 15. From 15 to \(63/4\) one has \(\sin t\le3/4\), so \(g(t)\ge2(t-3/4)/t^2\). From \(63/4\) through 16 the sine is nonpositive, so \(g(t)\ge2/t\). Each lower bound squared exceeds \(\eta\). At each positive weight independently choose a positive rational tangent abscissa \(s\). The identity \((f-s)^2\ge0\) gives
\[
 f(jh)\le\frac{g(jh)^2+s^2}{2s}+\frac{e_j}{2s}.
\]
Use \(s\) equal to a certified rational upper enclosure of \(g(jh)\) times respectively \(527/500,\ 1213/1000,\ 1001/1000\). The three slopes alter the oscillation term as well as the intercept. An exploratory floating-point search selected the parameters. Only the displayed rational choices enter the proof.

The error measure has zero mass and norm at most \(\eta\). Thus the total linear Fourier error is at most \((\eta/2)\operatorname{osc}K\) for the resulting cosine polynomial. The [exact checker](check_fourier_tangents.py) encloses the ramp samples with Taylor remainder and integer square roots, then bounds the polynomial on 256 Bernstein subintervals of the cosine range. It gives a combined upper bound of \(-22009769/10^{12}\) for \(\int\phi V\). Since \(0\le\phi\le1\), this proves the negative-mass assertion. For the stated product gap, the normalized WT stability bound \(24\sqrt{\Delta}+31\Delta\) is strictly less than \(\eta\) at \(\Delta=7/20\,000\,000\), by rational comparison after squaring. [Actual run](../verification/fourier-tangents.log)
