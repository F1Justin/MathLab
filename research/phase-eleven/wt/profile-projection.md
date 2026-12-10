# Sharp compact-support approximation to the WT even root

Let \(w(t)=2(1-t)\mathbf 1_{[0,1]}(t)\), \(A=w*\widetilde w\), and \(W=\mathcal F^{-1}\sqrt{\widehat A}\) on the positive real Fourier branch, with transform \(e^{-izt}\). The mass of \(W\) is one and its energy \(E=\|W\|_2^2\) is \(4/3\). The [canonical-root theorem](../../phase-eight/wt/ramp-root.md) supplies its nearest branch points \(\pm y+i\rho\) and the tail expansion. Here \(\rho>0,y>0\) and \(\xi=-\rho+iy\) is the corresponding root of \(e^{-\xi}=1-\xi\).

For \(R>3/8\), let \(D(R)\) be the infimum of \(\|V-W\|_2\) over bounded real even windows supported in \([-R,R]\), of mass one and energy \(4/3\). Write \(m_R=\int_{-R}^R W\), \(e_R=\int_{-R}^R W^2\), and \(T_R=E-e_R\). Then
\[
 D(R)^2=T_R+\frac{(1-m_R)^2}{2R}+
 \left(\sqrt{E-\frac1{2R}}-\sqrt{e_R-\frac{m_R^2}{2R}}\right)^2.       \tag{1}
\]
Its sharp leading behavior is periodic in the support radius:
\[
 R^3e^{2\rho R}D(R)^2
 =\frac{2|C|^2}{\rho}+2\Re\frac{C^2e^{2iyR}}{\rho-iy}+O(R^{-1}),
 \qquad C^2=\frac1{\pi\xi(1-\xi)}.                                 \tag{2}
\]
In particular the exact lower and upper limits of \(R^{3/2}e^{\rho R}D(R)\) are respectively
\[
 \left[\frac{2}{\pi|\xi|\,|1-\xi|}
       \left(\frac1{\rho}\;\mp\;\frac1{\sqrt{\rho^2+y^2}}\right)\right]^{1/2}.
\]

## The projection and the bounded class

In the even real Hilbert space on \([-R,R]\), write an admissible window as \(V=1/(2R)+v\) with \(\int v=0\). Then \(\|v\|=r=\sqrt{E-1/(2R)}\). Similarly write \(W\mathbf1_{[-R,R]}=m_R/(2R)+u\) on that interval. The zero-mean vector has norm \(s=\sqrt{e_R-m_R^2/(2R)}\). Orthogonality to constants and to the exterior interval gives
\[
 \|W-V\|_2^2=T_R+(1-m_R)^2/(2R)+\|u-v\|_2^2.
\]
The last infimum is \((r-s)^2\), with equality at \(v=ru/s\) if \(s>0\), by Cauchy–Schwarz. The bounded class has the same infimum. Truncate \(u\) at amplitude \(L\), subtract its average on \([-R,R]\), and dilate its remaining zero-mean part by the scalar needed to give norm \(r\). The resulting bounded vectors converge to \(ru/s\) in \(L^2\). If \(s=0\), any bounded even zero-mean vector of norm \(r\) attains the value. This proves (1) with both normalization constraints exactly imposed.

## The branch coefficient

Set \(F(s)=2(e^{-s}-1+s)/s^2\). Then \(\widehat A(z)=F(iz)F(-iz)\) and \(z_*=y+i\rho\) satisfies \(iz_*=\xi\). At this point \(F'(\xi)=2/\xi\) and \(F(-\xi)=2/(1-\xi)\), so
\[
 \widehat A'(z_*)=4i/[\xi(1-\xi)].
\]
On the upward cut \(z=z_*+is\), the two values of the square root have leading coefficients \(\pm b s^{1/2}\), with \(b^2=i\widehat A'(z_*)\). Their jump has magnitude twice that of either coefficient. The factor \(dz=i\,ds\) in the inverse transform gives \(C=\pm i b\Gamma(3/2)/\pi\) for the corresponding leading tail coefficient. Squaring eliminates the sign and gives \(C^2=-i\widehat A'(z_*)/(4\pi)\), as in (2). The other cut contributes its conjugate because \(W\) is real and even. The contour shift and the \(O(t^{-1})\) relative scale for the remainder are justified by the [unsmoothed branch-cut analysis](../../phase-eight/wt/ramp-root.md#1-definitions-and-the-canonical-root).

Thus for \(t\to+\infty\),
\[
 W(t)=e^{-\rho t}t^{-3/2}(Ce^{iyt}+\overline C e^{-iyt}+O(t^{-1})).
\]
With \(\delta_R=R^{-3/2}e^{-\rho R}\), this gives \(1-m_R=O(\delta_R)\). Squaring and integrating both tails, substitute \(t=R+s\). Replacing \((1+s/R)^{-3}\) by one costs \(O(R^{-1})\) after weighting by \(e^{-2\rho s}\), since the replacement error is at most \(3s/R\). It follows that
\[
 T_R=\delta_R^2\left(\frac{2|C|^2}{\rho}
             +2\Re\frac{C^2e^{2iyR}}{\rho-iy}+O(R^{-1})\right).
\]
The mass correction in (1) is \(O(\delta_R^2/R)\). In its last term the difference of radicands is \(T_R+(m_R^2-1)/(2R)=O(\delta_R^2+\delta_R/R)\), and both radicands tend to \(4/3\). This proves (2) and the exact envelopes. The waves of leading constants occur along unbounded real support radii, and their minimum is positive because \(y>0\).

This extremum concerns the (L^2\) distance to the canonical window with exact mass and energy. The nonnegative autocorrelation and two-sided table constraints in the complete WT problem require a different extremum, whose unrestricted optimal exponent remains open.
