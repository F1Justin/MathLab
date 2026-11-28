# Nonreal roots at a fixed positive multiple of the log-to-the-three-halves scale

Let \(r=W(n)\), so \(re^r=n\), and take
\[
 b=10^{-4},\qquad M=\lfloor b\sqrt r\rfloor,\qquad
 j=\lfloor r(M+51/100)\rfloor,\qquad Q=n/r^2 .
\]
For every sufficiently large integer \(n\), the set-partition polynomial \(P_{n,j}\) counting blocks of size at least \(j\) has at least \(n/(100r^2)\) nonreal zeros counted with multiplicity. In particular \(j\sim b(\log n)^{3/2}\). Together with the [uniform real-rootedness theorem](logarithmic_full_rows.md), this determines the order of the uppermost possible threshold of failure. The proof gives an asymptotic family. [Alexandersson's original conjectures](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials)

## The Bell integral on short angular intervals

Write \(B(z)=\sum_{k\ge j}z^k/k!\), and set \(x=40Q/B(r)>0\). By the exponential formula
\[
  P_{n,j}(1+xe^{i\omega})=\frac{n!}{2\pi r^n}
       \int_{-\pi}^{\pi}\exp S_\omega(\theta)\,d\theta,\qquad
 S_\omega(\theta)=e^{re^{i\theta}}-1
        +xe^{i\omega}B(re^{i\theta})-in\theta .
\]
Put \(S_{\rm B}=e^r-1\), \(\theta_h=2\pi h/r\) and \(\psi_h=\omega+2\pi(51/100)h\). On real \(\theta\) the real part of the marked term is at most \(40Q\). For \(|\theta|\ge20/r\), the radial loss from the Bell exponent is at least
\[
 e^r(1-\exp[-r(1-\cos(20/r))])=(200+o(1))Q.
\]
For \(|r\theta|\le20\), if the distance of \(r\theta\) from \(2\pi\mathbb Z\) is at least \(30/\sqrt r\), the Bell loss exceeds \(100Q\). Indeed \(r\sin\theta=r\theta+O(r^{-2})\), the radial factor is \(e^r(1+O(1/r))\), and \(1-\cos v\ge2\,\mathrm{dist}(v,2\pi\mathbb Z)^2/\pi^2\). It remains to consider \(|h|\le3,\ \theta=\theta_h+w/r^{3/2}\), with \(|w|\le30\).

For each such \(h\), the exact complex function \(\Phi_h(w)=[S_\omega(\theta_h+w/r^{3/2})-S_\omega(\theta_h)]/Q\) obeys
\[
 \begin{split}
  [\Re S_\omega(\theta_h)-S_{\rm B}]/Q
       &=-2\pi^2 h^2+40\cos\psi_h+o(1),\\
  \Phi_h(w)&\longrightarrow -w^2/2+40e^{i\psi_h}(e^{ibw}-1).
 \end{split}                                                       \tag{1}
\]
The second approximation holds on each fixed complex \(w\)-disk, with any fixed number of derivatives, and both approximations are uniform in real \(\omega\). To see the Bell expansion put \(z=re^{i\theta}\). At \(\theta_h\), \(z-r=2\pi i h-2\pi^2 h^2/r+O(r^{-2})\), so \(\Re(e^z-e^r)/Q\to-2\pi^2h^2\), and \(i(ze^z-n)=O(n/r)\). Uniformly on the indicated disks \((z+z^2)e^z/(nr)\to1\), which gives the Bell quadratic by integration of its negative angular second derivative. For the marked term write \(B=z^jH/j!\), where the coefficient of \(z^p\) in \(H\) is \(j!/(j+p)!\). Uniformly in the same disk \(H(z)=1+O(r/j)=1+o(1)\) by a geometric majorant. Since \(h,M\) are integers, \(e^{ij\theta_h}\to e^{2\pi i(51/100)h}\) and \(j/r^{3/2}\to b\). This proves (1), with the derivative statements also following by Cauchy's formula.

On each real interval in \(w\), its maximum real exponent, in units of \(Q\) above \(S_{\rm B}\), is therefore bounded above by
\[
         -2\pi^2h^2+40\cos\psi_h+800 b^2+o(1),                    \tag{2}
\]
using \(-w^2/2+40b|w|\le800b^2\). Write \(I=[\pi/2-1/100,\pi/2+1/100]\). For \(\omega\in I\), \(h=0\) has nominal height at most \(0.4\), \(h=\pm1\) have height less than \(-16\), and \(|h|\ge2\) have height below \(-38\). Thus the modulus of the entire integral is bounded above by \(2\pi e^{S_{\rm B}+0.41Q}\) eventually.

For \(\omega\in I+\pi/4\), the height \(-2\pi^2+40\cos\psi_1\) exceeds \(9.9\). Indeed \(\cos\psi_1\ge\cos(0.23\pi+0.01)\). The corresponding height at \(h=-1\) is at most \(-2\pi^2+40\cos(0.27\pi-0.01)<7.1\); \(h=0\) and \(|h|\ge2\) give negative heights. This isolates the \(h=1\) interval, subject to showing that its complex integral retains its height.

## A single complex saddle and the lower bound

For \(h=1\) formula (1) on \(|w|\le40\) gives, eventually,
\[
        |\Phi_1'(0)|<0.0041,\qquad
        \sup_{|w|\le32}|\Phi_1''(w)+1|<10^{-4}.
\]
The limiting bound in the second inequality is \(40b^2e^{32b}\). The map \(w\mapsto w+\Phi_1'(w)\) contracts the closed disk \(|w|\le0.005\) into itself. Its fixed point \(w_*\) is a saddle, and integration from zero yields \(|\Phi_1(w_*)|<0.0001\). Shift the interval \([-30,30]\) vertically to \(\Im w_*\). At either connecting segment the real loss relative to this saddle is at least \(400Q\): integrate \(\Phi_1''=-1+O(10^{-4})\) twice, and use \(|\Re(w-w_*)|\ge29.99,\ |\Im(w-w_*)|\le0.005\).

On the shifted horizontal line the same curvature bound gives real loss at least \(0.49Q(w-w_*)^2\) for real \(w-w_*\). The third derivative is uniformly bounded on the interval by (1). Taylor expansion on the \(Q^{-1/2}\) scale and Gaussian domination now give for the \(h=1\) contribution in the original \(\theta\) variable
\[
 r^{-3/2}\exp\{S_\omega(\theta_1)+Q\Phi_1(w_*)\}
       \sqrt{\frac{2\pi}{-Q\Phi_1''(w_*)}}\,(1+o(1)).
\]
The square root has positive real part. The factor \(r^{-3/2}Q^{-1/2}\) has logarithm \(o(Q)\); the other intervals have real exponent at most \(S_{\rm B}+7.2Q\) by (2). Together these bounds show that for \(\omega\in I+\pi/4\) the integral modulus exceeds \(e^{S_{\rm B}+9.5Q}\), uniformly for all large \(n\). With the common positive normalization restored we have proved
\[
       \log |P_{n,j}(1+xe^{i(\omega+\pi/4)})|
        -\log |P_{n,j}(1+xe^{i\omega})|\ \ge 9Q,
                     \qquad \omega\in I .                          \tag{3}
\]
At an isolated zero of the second factor use the extended real value.

## Counting nonreal zeros

Factor \(P_{n,j}(1+xz)\) over \(\mathbb C\). All its real roots are negative, since \(P_{n,j}\) has nonnegative coefficients and a strictly positive constant coefficient. A factor \(z-\zeta\) with \(\zeta<0\) has decreasing modulus on \(z=e^{i\omega},\ 0\le\omega\le\pi\). Thus each real root contributes a nonpositive integral to the left of (3). Each remaining factor contributes at most \(10\) after integration over \(I\), uniformly in its location. For \(|\zeta|\ge2\) the modulus ratio is at most \(3\); for \(|\zeta|\le1/2\) it is also at most \(3\). In the intermediate case its numerator is at most \(3\), and writing \(t=\mathrm{dist}(\omega-\arg\zeta,2\pi\mathbb Z)\) gives
\[
             |e^{i\omega}-\zeta|\ge (\sqrt2/\pi)t .
\]
The integral of \(\log_+(\pi/(\sqrt2 t))\) over a full period equals \(2\pi/\sqrt2\). This also proves integrability when a zero lies on the integration arc. Summing the factor integrals in (3) shows that the number of nonreal zeros, with multiplicity, is at least \(9Q|I|/10=0.018Q>Q/100\). The real affine change of variable preserves this count.

The same count holds simultaneously for every integer \(j\) satisfying
\[
 \left|j/r-(m+0.51)\right|\le10^{-4},\qquad
 \tfrac12\,10^{-4}\sqrt r\le m\le10^{-4}\sqrt r,\quad m\in\mathbb Z.
\]
Indeed along a subsequence both \(m/\sqrt r\) and \(j/r-m\) have limits. In (1) replace \(b\) and \(51/100\) by these two limits. The quadratic and saddle-motion bounds only improve for a smaller \(b\). At \(h=\pm1\) the real height varies by at most \(40(2\pi)10^{-4}<0.026\), preserving the numerical \(9.9\) and \(7.1\) bounds since the original extreme values are above \(9.99\) and below \(7.02\), respectively. The \(h=0\) height is unchanged and \(|h|\ge2\) still has height below \(-38\). The preceding contradiction along subsequences gives uniformity. The intervals in \(j\) for distinct \(m\) are disjoint, each containing at least \(2\cdot10^{-4}r-1\) integers. Thus for each sufficiently large \(n\) there are at least \(5\cdot10^{-9}r^{3/2}\) distinct thresholds in this range with the stated number of nonreal roots.
