# An effective growing disk and a density bound for genuine Eulerian-square roots

For every \(n\ge1\), all roots of the ordinary Eulerian-square polynomial \(H_n\) in
\[
                      |x|\le \max(1,e^{-1} n^{1/10000})
\]
are simple, real, and negative except for its simple zero at the origin. For \(n\ge2\) at least
\[
                      \max(0,\lfloor n(1-21000/\log n)\rfloor)
\]
of its roots are simple and strictly negative. These statements have no unspecified onset. The constants are deliberately conservative. Combined with the [all-degree exterior estimate](effective_square_root_exterior.md), any unresolved root in the [ordinary-square question](https://arxiv.org/html/2607.01572v1#S4) has \(\max(1,e^{-1} n^{1/10000})<|x|<e^{100\sqrt n}\).

Let \(L=\log n\). The [all-degree unit-disk result](all_rows_unit_disk.md) suffices for both conclusions when \(L\le10000\). Hence take \(L>10000\). Write \(G(z)=n!\prod_{i=1}^{n+1}(z+\lambda_i)=z\sum_{j=1}^n j!A(n,j)z^j\), with \(\lambda_i\ge0\), precisely two zero, using the [factorial-row theorem](factorial_symbol.md). The pole expansion is
\[
 H_n(x)=\sum_{\ell\in\mathbb Z}G(\zeta_\ell),\qquad
 \zeta_\ell=\frac{x-1}{T+i\beta_\ell},\quad
 x=e^{T+i\alpha},\quad\beta_\ell=\alpha+2\pi\ell ,
\]
where \(0\le\alpha\le\pi\), \(0\le T\le L/10000\). Use removable values at \(x=1\). Put \(r=|\zeta_0|,\ u_i=\lambda_i/(r+\lambda_i)\), \(m=\sum_i u_i\), \(V=\sum_i u_i(1-u_i)\). These are the mean and variance of \(h=n-j\) under the positive tilt \(j!A(n,j)r^j\). Also \(r\ge2/\pi\) by projecting \(\zeta_0=\int_0^1 e^{(T+i\alpha)v}\,dv\) along \(e^{i\alpha/2}\); the integral of \(\cos(\alpha(v-1/2))\) is at least \(2/\pi\).

## Explicit moment estimates

We use
\[
                m\le 7n/L,\qquad V\le10^4 n/L^2\quad (T\ge5).    \tag{1}
\]
Up to a common constant the actual weights at \(h\) are bounded above by \(W_h=(n-h)!(h+1)^n r^{-h}\), by the Eulerian bin inequality \(E(n,h)\le(h+1)^n\). Their relative discrepancy from these upper weights is at most \(\exp((n+1)e^{-n/(h+1)})-1\), by the exact Eulerian alternating sum. For the mean take \(r=2/\pi\), since \(m\) decreases with \(r\). At \(H=\lfloor n/(2L)\rfloor\) the actual weight exceeds \(W_H/2\), since \(n/(H+1)>1.99L\). Set \(D=\log(nr)\). For \(h\ge6n/L\) the factorial inequalities \((n-h)!/n!\le(e/n)^h,\ (n-H)!/n!\ge n^{-H}\) give
\[
  \log(W_h/W_H)\le n\log((h+1)/(H+1))-(h-H)D+h .
\]
This expression is decreasing there. At \(h=6n/L\) it is below \(-2n\), using \(D\ge L-1,\ (h+1)/(H+1)<12.1\). The tail contributes at most \(2n^2 e^{-2n}<n/L\) to the mean. This proves its bound in (1).

For the variance, \(T\ge5\) gives \(r\ge(e^T-1)/\sqrt{T^2+\pi^2}>20\), and \(r\le e^T\) by the integral. Thus \(L\le D=\log(nr)\le 2L\). Put \(\sigma=\sqrt n/D>100\). The continuous extension of the forward log ratio of \(W\) is
\[
  A(h)=n\log(1+1/(h+1))-\log(r(n-h)),\qquad
  -A'(h)=\frac{n}{(h+1)(h+2)}-\frac1{n-h}.
\]
Its signs at \(\lfloor0.9n/D\rfloor,\lceil1.1n/D\rceil\) are strictly positive and negative respectively, by \(1/(h+2)\le\log(1+1/(h+1))\le1/(h+1)\). Choose an integer mode \(H\) between these endpoints with \(A(H-1)\ge0\ge A(H)\); then \(0.89n/D\le H\le1.11n/D\). On \([H/2-2,2H+2]\) one has \(0.1/\sigma^2\le -A'\le10/\sigma^2\). Consequently for \(H/2\le h\le2H\), with \(i=h-H\),
\[
 e^{-10(|i|+1)^2/\sigma^2}\le W_h/W_H
       \le e^{-0.05 |i|(|i|-1)/\sigma^2}.
\]
Moreover \(n/H\ge D+\log(1-(H-1)/n)>D-0.01\) by \(A(H-1)\ge0\). For \(|i|\le\sigma/10\) this gives \(n/(h+1)\ge D-0.1\): the drop from \(n/H\) is at most \(n(\sigma/10+1)/H^2<0.09\). Thus the genuine weights on that interval exceed \(0.9 W_h\) since \(r>20\). Their total is greater than \(W_H\sigma/20\).

On \(h<H/2\) use \(W_h/W_H\le[(h+1)/(H+1)]^n e^{(H-h)D}\); its log is increasing through \(H/2\), with endpoint value at most \(-0.12n\). On \(h>2H\) the preceding upper-tail factorial inequality is decreasing from \(2H\), with endpoint value below \(-0.18n\). These estimates use the displayed bounds on \(H D/n\). In the middle interval \(\sum_i i^2 W_{H+i}/W_H<400\sigma^3\): for \(|i|\ge2\) dominate by \(i^2 e^{-i^2/(40\sigma^2)}\) and sum using twice the integral of \((x+1)^2 e^{-x^2/(40\sigma^2)}\) on \([0,\infty)\). The outer contribution to the unnormalized second moment divided by \(W_H\) is below \(n^3 e^{-0.12n}\). Dividing by the lower normalization and using \(V\le\mathbb E(h-H)^2\) gives the claimed \(10^4\sigma^2\) bound.

## Each competing pole loses a fixed fraction of the radial exponent

Let \(\theta=\arg\zeta_0\), with \(0\le\theta\le\pi-\arctan(\pi/T)\) and the natural interpretation at zero. Indeed \(\theta\) increases in \(\alpha\) from zero: writing \(z=T+i\alpha\), its derivative is \(\Re(1/2+\tfrac12\coth(z/2)-1/z)\ge1/2\), because the nonconstant terms \(2z/(z^2+4\pi^2k^2)\) in this partial fraction have nonnegative real parts. The value at \(\alpha=\pi\) is the displayed upper endpoint. In particular \(\tan(\theta/2)\le(\sqrt{T^2+\pi^2}+T)/\pi\le1+T\). [Hyperbolic cotangent partial fractions](https://dlmf.nist.gov/4.36.E3)

Write \(N=x-1,\ v=\Im N\ge0,\ q_\ell=|\zeta_\ell|/r\). For \(\ell\ne0,\ \alpha<\pi\), algebra gives
\[
 \frac{|\zeta_\ell+\lambda|^2}{|\zeta_0+\lambda|^2}
       =1-(1-q_\ell^2)B_\ell(\lambda),\qquad
 B_\ell(\lambda)=1-\frac{\lambda^2+2\lambda v/(\alpha+\beta_\ell)}
                            {|\zeta_0+\lambda|^2}.                 \tag{2}
\]
Take the limiting ratio at \(\alpha=\pi,\ell=-1\). The denominator \(\alpha+\beta_\ell\) is either negative or at least \(2\pi\), so only its positive case needs a lower bound on \(B_\ell\).

For every \(\lambda\ge0\), with \(u=\lambda/(r+\lambda)\), one has
\[
                       B_\ell(\lambda)\ge1-4(1+T)^2u .
\]
Indeed \(|\zeta_0+\lambda|\ge(r+\lambda)\cos(\theta/2)\). If \(\theta\le\pi/2\), its squared modulus is at least \((r+\lambda)^2/2\), and \(v\le r\sqrt{T^2+\pi^2}\le r(T+\pi)\). If \(\theta\ge\pi/2\), then \(v\le r(T+\pi)\sin\theta\), since \(\arg N=\theta+\arg(T+i\alpha)\in[\theta,\pi]\). The square-normalized \(\lambda^2\) term now costs at most \([1+\tan^2(\theta/2)]u^2\), and the other term at most \(2(1+T)\tan(\theta/2)u(1-u)\). These inequalities give the asserted bound.

More efficiently, for \(\lambda\notin[r/2,2r]\) use \(|\zeta_0+\lambda|\ge(r+\lambda)/3\). The total cost of \(1-B_\ell(\lambda)\) over these factors is at most \(9m+9(1+T)V\). The number of remaining factors is at most \(9V/2\) since \(u(1-u)\ge2/9\) there. Thus their total cost is at most \(18(1+T)^2 V\). For \(T\ge5\), (1), \(T\le L/10000\) and \(1+T\le1.2 T\) give
\[
 \sum_{\lambda_i>0} B_\ell(\lambda_i)
       \ge n-1-9m-27(1+T)^2V > n/2 .
\]
For \(T\le5\) the simpler bound gives \(n-1-4(1+T)^2m\ge n-1-1008n/L>n/2\). These estimates are uniform in the angle and in \(\ell\). Reserving the two zero factors, (2) and \(1-z\le e^{-z}\) imply
\[
       |G(\zeta_\ell)/G(\zeta_0)|
             \le q_\ell^2\exp[-n(1-q_\ell^2)/4].                  \tag{3}
\]
For \(\ell\ne0,-1\) we have \(1-q_\ell^2\ge 4\pi^2/(T^2+9\pi^2)\): on the positive side the smallest possible numerator \(\beta_\ell^2-\alpha^2\) is \(4\pi^2\), and the smallest \(|\beta_\ell|\) is at \(\ell=1\); on the negative side \(|\beta_\ell|\ge3\pi\) and \(\alpha^2\le\pi^2\). Also \(\sum_{\ell\ne0,-1}q_\ell^2\le T^2+\pi^2\) by summing inverse squares. Hence the sum in (3) over these poles is less than \(n^{-10}\), using \(L>10000,\ T\le L\), and \(n=e^L\). In particular \(G(\zeta_0)\ne0\); this also follows directly from its upper-half-plane factors and \(\zeta_0>0\) at \(\alpha=0\).

## Winding and absolute root ranks

On the negative axis define \(\Phi(T)=\sum_i\arg(-(1+e^T)/(T+i\pi)+\lambda_i)\) using upper-half-plane arguments. At an integer phase \(\Phi(T)=k\pi\), the ratio \(Z=G(\zeta_{-1})/G(\zeta_0)\) equals one at \(\alpha=\pi\). For \(y=\pi-\alpha\ge n^{-2}\), (3) gives
\[
       1-|Z|\ge 1-\exp[-\pi n y/(T^2+4\pi^2)]>2n^{-10}.
\]
For \(0\le y\le n^{-2}\) both poles satisfy \(|\zeta_\ell'/\zeta_\ell|<3\), with derivative in \(\alpha\), since \(|N|\ge e^T/2\) and \(|T+i\beta_\ell|\ge3\). At the endpoint both have \(|\lambda+\zeta_\ell|\ge(r+\lambda)/(2(1+T))\) for every \(\lambda\ge0\), and changing \(\alpha\) by at most \(n^{-2}\) changes each pole relatively by at most \(4n^{-2}\). Hence \(|(\log Z)'|\le30(n+1)(1+T)\) there and its unwrapped argument stays within \(0.1\) of zero. Thus (3) gives \(\Re(H_n(x)/G(\zeta_0))>0\) throughout the upper semicircle. This ratio is positive real at both endpoints. The argument of \(G(\zeta_0)\) increases in net by \(k\pi\), since its constituent factors remain in the upper half-plane after leaving the positive real axis. The entire circle therefore has exactly \(k\) enclosed roots by conjugation.

The phase on the real axis has
\[
      \Phi'(T)\ge\frac{\pi}{T^2+\pi^2}\sum_i(1-u_i)^2
                      \ge \frac{\pi n}{2(T^2+\pi^2)},
\]
by the [positive phase derivative formula](factorial_symbol.md) (the imaginary part of the pole has positive derivative since \(T^2+\pi^2>4T\)) and (1). Take the last integer-phase circle at or before \(T_{\max}=L/10000\). Its logarithmic radius \(T_*\) exceeds \(T_{\max}-1/2\) by this derivative bound. The count construction from \(T=0\) overlaps the [unit-disk proof](all_rows_unit_disk.md) on \([0,0.1]\), which contains integer-phase circles of the same absolute indexing. Each consecutive annulus up to \(T_*\) thus contains just one simple real root by conjugation, strictly negative by coefficient positivity. This proves the disk assertion.

At \(\alpha=\pi\) the pole has argument \(\pi-\arctan(\pi/T_*)\). Adding \(\lambda\le r/2\) to it reduces its argument by at most \(\arcsin(\lambda/r)\le 2\lambda/r\le3u\); larger \(\lambda\)'s number at most \(3m\), each costing at most \(\pi\). Hence
\[
 \Phi(T_*)/\pi
       \ge (n+1)(1-1/T_*)-(1+3)m
\]
using \(3/\pi<1\) and \(\arctan(\pi/T_*)\le\pi/T_*\). Here \(T_*\ge L/20000\) as \(L\ge10000\). Removing the root at zero and using (1) proves the stated lower bound on simple negative roots, which is vacuous for \(L\le21000\).
