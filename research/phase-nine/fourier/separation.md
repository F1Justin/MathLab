# A mass-centered Fourier separator for nonnegative even windows

For a single nonnegative symmetric mass-one WT window, allowing a signed or random table, the product satisfies
\[
\alpha\beta>\frac89+\frac1{3\,000\,000}.
\]
The additive floor is \(20/9\) times the phase-eight floor. A stronger intermediate statement is that a real even integrable mass-one \(V\) with \(\|V*V-A\|_1\le139/10000\) must have negative mass at least \(4146177/10^{12}\). Here \(A\) is the autocorrelation of \(2(1-x)\mathbf1_{[0,1]}\).

Let \(f=\widehat V\), \(g=\sqrt{\widehat A}\), \(E=V*V-A\), and \(\eta=139/10000\). With the convention \(e^{-itx}\), \(e(t)=\widehat E(t)=f(t)^2-g(t)^2\) lies in \([-\eta,\eta]\). The integrable error has total mass zero. In particular any real bounded kernel \(K\) satisfies
\[
\int K E\le\frac\eta2(\sup K-\inf K).
\]
Centering the kernel couples the errors at all tested frequencies. Treating their signs independently loses a factor in the resulting gap.

Set \(h=16/5\), \(v=(14,-48,85,-100,85,-48,14)\), and \(\phi(x)=|\sum v_k e^{ikhx}|^2/(\sum |v_k|)^2\). This function takes values in \([0,1]\). Expand \(\phi=w_0+\sum_{j=1}^6w_j\cos(jhx)\). Its coefficients are the lag correlations of \(v\), with factor two at positive lags and the same denominator. They alternate in sign. The vector was selected by a numerical optimization over symmetric spectral factors. Only the displayed integers enter the proof.

The phase of \(f\) is positive through \(5h=16\). In fact for \(0\le t\le2\) the real part of the ramp transform gives \(g\ge(\sin(t/2)/(t/2))^2\ge25/36\). For \(2\le t\le15\) the imaginary part gives \(g\ge2(t-1)/t^2\ge28/225\). On \([15,16]\), \(\sin t\le|t-5\pi|<3/4\), whence \(g\ge2(16-3/4)/16^2\). Each lower bound has square greater than \(\eta\). Continuity from \(f(0)=1\) fixes the sign.

Put \(g_j=g(jh)\) and \(e_j=e(jh)\). For \(w_j>0\) use the tangent upper bound
\[
f(jh)\le g_j+e_j/(2g_j).
\]
This remains valid for either sign of \(f(jh)\). If \(w_j<0\), set \(p=\sqrt{g_j^2+\eta},\ m=\sqrt{g_j^2-\eta}\); concavity and the established sign give the lower chord
\[
f(jh)\ge(p+m)/2+e_j/(p+m).
\]
Multiplication by \(w_j\) thus gives an upper bound in both cases. Write \(C\) for the resulting constant including \(w_0\), and \(K(x)\) for the cosine polynomial with coefficients equal to the respective weighted slopes. Then
\[
\int\phi V\le C+\int K E\le C+\tfrac\eta2\operatorname{osc}K.
\]
The rational program encloses each ramp sample by Taylor's theorem and integer square roots. On writing each cosine as a Chebyshev polynomial in \(\cos(hx)\), it bounds the range by subdivision on \([-1,1]\) in the Bernstein basis. It accounts for every coefficient rounding error uniformly. The resulting upper bound is \(-4146177/10^{12}\) after rounding upward. Since \(0\le\phi\le1\), this proves the negative mass claim.

Translate and dilate the WT window to center zero and actual energy \(4/3\). The stability inequality \(\|E\|_1\le24\sqrt\Delta+31\Delta\), with \(\Delta=\alpha\beta-8/9\), now rules out \(\Delta\le1/3000000\) by the exact comparison in the checker. It applies to the single symmetric window even when the table is random. [Akwei–Williams, v05](https://doi.org/10.5281/zenodo.24326518)

Run `python3 -B research/phase-nine/fourier/check_separation.py` from the research repository. The certificate uses rational arithmetic and integer square roots throughout. Optimality over trigonometric tests remains open.
