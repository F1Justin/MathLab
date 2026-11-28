# A finite counterexample with \(n=10^{100}\) and \(j=340\)

The polynomial counting ordinary set partitions of \([10^{100}]\) by their number of blocks of size at least 340 has more than \(10^{88}\) nonreal zeros, counted with multiplicity. The corresponding intervals in the proof also certify a failure of angular modulus monotonicity at the two exact angles \(\pi/2,3\pi/4\). All intervals below were checked with [the finite Arb certificate](check_finite_alias_large.py), using python-flint 0.9.0 with 128-bit internal precision.

Set \(n=10^{100}, j=340,\ r=W(n),\ \mu=n/r=e^r,\ Q=\mu/r\), so \(224<r<225,\ 10^{96}<\mu<10^{100},\ Q>10^{94}\). Put \(B(z)=\sum_{k\ge j}z^k/k!\), \(x=40Q/B(r)\), and write \(s=e^{i\omega}\). Applying the exponential formula at \(t=1+xs\) and setting \(z=r e^{v/r}\) gives, up to a positive factor independent of \(s\), the integral of \(\exp(\mu F(v))\,dv/i\) on \(v=i[-\pi r,\pi r]\), where
\[
 F(v)=\exp\{r(e^{v/r}-1)\}-1-v+
           \frac{40s}{r}\frac{B(re^{v/r})}{B(r)} .
\]
We use angle windows \(\omega_1=\pi/2+u,\ \omega_2=3\pi/4+u,\ |u|\le10^{-5}\). Throughout either window \(|s|=1\). On the original vertical outside \(|\Im v|\le20\) the real Bell loss in units of \(Q\) is at least \(r\{1-\exp[-r(1-\cos(20/r))]\}>100\), and the marked contribution is at most 40.

The interval certificate checks the following enclosed ranges for every point of the specified intervals and for every angle in its window:

* At the earlier angle \(r\Re F(iy)<9\) on \([-20,20]\). At the later angle \(r\Re F(iy)<11.5\) there outside the interval \([6,6.8]\).
* For the later angle there is an exact critical point \(v_*\) in the closed disk of radius \(10^{-5}\) about \(-0.120632+6.390784i\), and \(r\Re F(v_*)>12.5\).
* On the horizontal connectors between the original vertical and \(\Re v_*\) at heights \(6,6.8\), \(r\Re F<11\). Everywhere on the vertical through \(v_*\) between these heights, \(\Re F''>1/2,\ |F''|<2,\ |F'''|<3\).

For the critical point assertion the code uses the contraction \(v\mapsto v-F'(v)/F''(v_{\rm ctr})\) on that disk, with displacement less than half the radius at the center and derivative bounded by \(1/4\) throughout. It encloses the Lambert inverse and elementary complex functions with Arb balls. For the marked ratios and derivatives of order \(p=0,1,2,3\), factor \(z^j/j!\) and sum the first 120 excess terms after multiplying each by \(((j+h)/r)^p\). Successive absolute terms on \(|\Re v|\le1\) have ratio at most \((r/(j+1))e^{1/r}(1+1/j)^3<0.7\). Their omitted tail is enclosed by the rigorous bound \(e^{j/r}(j/r)^3(0.7)^{120}/0.3<10^{-16}\). The same bound covers the denominator. The angular intervals are bisected until every enclosure verifies its inequality.

For the local integral at the later angle, move the vertical over \([6,6.8]\) to \(\Re v_*\), adding the two connecting segments. On the moved segment write \(v=v_*+ih\), \(D=F''(v_*)\). After division by the saddle exponential, the integrand and its approximation \(e^{-\mu D h^2/2}\) both have modulus at most \(e^{-\mu h^2/4}\). The log difference is bounded by \(\mu |h|^3/2\). Hence the integrated error is at most
\[
       (\mu/2)\int_{\mathbb R}|h|^3 e^{-\mu h^2/4}\,dh=8/\mu .
\]
Both endpoints are at distance greater than \(1/3\) from \(v_*\). Extending the Gaussian to the whole line costs at most \(12/\mu\), by integrating \(3|h|e^{-\mu h^2/4}\) on the two tails. The full Gaussian has modulus \(|\sqrt{2\pi/(\mu D)}|\ge\sqrt{\pi/\mu}\). Thus the local integral has modulus at least \(e^{12.5Q}/\sqrt\mu\).

The earlier-angle integral has modulus at most \(2\pi r\,e^{9Q}\). The later-angle modulus is at least \(e^{12.5Q}/\sqrt\mu-(2\pi r+2)e^{11.5Q}\), using the contour and connector bounds. Since \(\mu<10^{100}\), \(2\pi r+2<1500\), and \(Q>10^{94}\), the logarithm of the later modulus exceeds the earlier by more than \(3Q\).

Finally factor the polynomial \(P_{n,j}(1+xz)\). Each real root is negative and contributes a nonpositive increment to \(\log |P|\) from the earlier angle to the later one. For any complex root \(\zeta\), the full-circle mean of
\(\phi(\omega)=\log(|e^{i\omega}-\zeta|/\max(1,|\zeta|))\) is zero by the elementary circle-mean formula for a linear factor, including the integrable boundary case. Since \(\phi\le\log2\), its negative part integrates to at most \(2\pi\log2\). Thus the integral of its increment over the window \(|u|\le10^{-5}\) is at most \((2\cdot10^{-5}+2\pi)\log2<5\). The total increment of all factors exceeds \(6\cdot10^{-5}Q\); it follows that the number of nonreal roots exceeds \(10^{-5}Q>10^{88}\). The affine change uses positive real \(x\) and preserves nonreal roots.
