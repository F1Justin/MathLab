# Every Eulerian-square root of modulus at most ten is real

For every integer \(n\ge1\), each zero of the ordinary Eulerian-square row \(H_n(x)=\sum_{j=1}^n A(n,j)A_j(x)\) in \(|x|\le10\) is simple and real. Its only nonnegative zero is \(0\). The [unit-disk proof](all_rows_unit_disk.md) provides the inner counts and the exact finite-degree certificate. Here a uniform comparison of individual shifted factors extends the count to positive log radii. Together with the [effective exterior theorem](effective_square_root_exterior.md), this confines any still-unresolved root at any degree to \(10<|x|<\exp(100\sqrt n)\).

Assume \(n\ge160\), put \(0\le t\le51/20\), \(0\le\alpha\le\pi\), and let \(x=e^{t+i\alpha}\). In the notation of the unit-disk proof,
\[
 \beta_l=\alpha+2\pi l,\quad \zeta_l=(x-1)/(t+i\beta_l),\quad
 H_n(x)=\sum_{l\in\mathbb Z}G(\zeta_l),\qquad G(z)=n!\prod_{i=1}^{n+1}(z+\lambda_i).
\]
There are exactly two zero shifts and every other \(\lambda_i\) is positive. Values at removable singularities are interpreted by continuity. Set \(r=|\zeta_0|\), \(c=\Re\zeta_0/r\), \(q_l=|\zeta_l|/r\), and \(u_i=r/(r+\lambda_i)\). The representation \(\zeta_0=\int_0^1e^{(t+i\alpha)s}\,ds\), projected along \(e^{i\alpha/2}\), gives \(r\ge2/\pi\). Indeed the projected integrand is at least \(\cos(\alpha(s-1/2))\) and its integral is at least \(2/\pi\). By monotonicity of the tilted mean and the [factorial-row bound](effective_quarter_bulk.md), \(\sum_i u_i>0.7(n+1)\).

## A scalar comparison on the full semicircle

For \(l\ne0\) and \(a=\lambda_i/r\), subtracting the squared moduli gives
\[
 \frac{|\zeta_l+\lambda_i|^2}{|\zeta_0+\lambda_i|^2}
 =1-(1-q_l^2)D_l(a),\qquad
 D_l(a)=1-\frac{a^2+2a b_l}{1+2ca+a^2},\quad
 b_l=\frac{e^t\sin\alpha}{(\alpha+\beta_l)r}.
\]
At \(l=-1,\alpha=\pi\) take the continuous limit. Every \(b_l\) is at most \(b=e^t\sin\alpha/[2(\pi+\alpha)r]\). We claim
\[
 (a+1)(a+2b)\le K(1+2ca+a^2),\qquad a\ge0,\quad K=2.9.          \tag{1}
\]
For \(\alpha\le\pi/2\) the integral representation gives \(c\ge0\) and \(r\ge 2^{-1/2}(e^t-1)/t\). Hence \(b\le\sqrt{2}\,t/[2\pi(1-e^{-t})]<0.63\) throughout this range. The difference in (1) is then at least \(1.9a^2-2.26a+1.64>0\). For \(\pi/2\le\alpha\le\pi\) the [interval checker](check_positive_disk_geometry.py) partitions the closed \((t,\alpha/\pi)\) rectangle into 319 subrectangles, enclosing \(\zeta_0=(e^{t+i\alpha}-1)/(t+i\alpha)\) directly. The polynomial difference has leading coefficient \(K-1\), middle coefficient \(2Kc-1-2b\), and constant \(K-2b\). On each box the checker verifies a positive constant lower bound \(C\) and a linear lower bound \(B\) with \(B\ge0\) or \(B^2<4(K-1)C\). This proves (1) for all \(a\).

It follows that \(D_l(a)\ge1-K(1-u_i)\). After reserving the two zero shifts, the sum of the \(D_l\) on the remaining shifts exceeds
\[
 n-1-0.3K(n+1)\ge0.119(n-1)\qquad(n\ge160).
\]
Using \(1-v\le e^{-v}\) for each squared ratio therefore gives
\[
 \left|G(\zeta_l)/G(\zeta_0)\right|\le q_l^2 e^{-0.0595(n-1)(1-q_l^2)}.    \tag{2}
\]
For all \(l\ne0,-1\), \(q_l^2\le(t^2+\pi^2)/(4\pi^2)<0.415\). Their sum is bounded by \((t^2+\pi^2)(1/24+(\pi^2/8-1)/\pi^2)<1.073\), on using \(|\beta_l|\ge 2\pi l\) for positive \(l\) and \(|\beta_{-h}|\ge(2h-1)\pi\) for \(h\ge2\). Thus (2) gives a total omitted ratio below \(0.0044\).

## The remaining pair and the root count

Write \(y=\pi-\alpha\), \(Q=G(\zeta_{-1})/G(\zeta_0)\), and \(\Phi(t)=\sum_i\arg(\zeta_0(t,\pi)+\lambda_i)\) using the upper-half-plane arguments. At each circle satisfying \(\Phi(t)\in\pi\mathbb Z\), conjugation gives \(Q=1\) at \(y=0\) and the first derivative of its argument vanishes there by reflection. For \(y\ge1/n\), (2) and \(1-q_{-1}^2=4\pi y/(t^2+(2\pi-\alpha)^2)\) imply \(1-|Q|>0.015\).

On \(0\le y\le1/n\) the poles indexed by \(0,-1\) each satisfy \(|\zeta_l'/\zeta_l|<1.33\) and \(|\zeta_l''/\zeta_l|<1.86\), with primes in \(\alpha\). Indeed \(|x/(x-1)|\le1\) and \(|t+i\beta_l|\ge\pi-1/160\); twice differentiating the numerator times the inverse denominator gives these bounds. At \(y=0\) both pole arguments have absolute value \(\pi/2+\arctan(t/\pi)\); on the strip they change by at most \(1.33/n\). Their cosines are therefore greater than \(-0.65\), so \(|\zeta_l/(\zeta_l+\lambda_i)|<2.5\). Each shifted logarithm has second derivative bounded by \(2.5\cdot1.86+2.5^2\cdot1.33^2<16\). Taylor expansion gives \(|\arg Q|\le16(n+1)y^2<0.11\) on the branch starting at zero. Combining both parts of the semicircle with the omitted-ratio bound shows \(\Re(H_n/G(\zeta_0))>0\) on the full upper semicircle at each integral phase.

The endpoint values of the quotient are real and positive at such phases, so the change in the argument of \(H_n\) is exactly that of \(G(\zeta_0)\), namely \(\Phi(t)\). Reflection and the argument principle give exactly \(h\) enclosed roots at \(\Phi(t)=h\pi\). The [unit-disk proof](all_rows_unit_disk.md) already gives a counted circle in \(0<t\le0.13\) and shows that every enclosed root there is simple and real. Each subsequent pair of consecutive phases adds exactly one zero, simple and real by conjugation.

At \(\alpha=\pi\) the principal pole has increasing imaginary part, since \(\partial_t\log\Im\zeta_0=e^t/(1+e^t)-2t/(t^2+\pi^2)>0\). Its argument derivative is \(\pi/(t^2+\pi^2)\). Consequently \(\partial_t\arg(\zeta_0+\lambda_i)\ge u_i^2\pi/(t^2+\pi^2)\), by adding the nonnegative term \(\lambda_i\partial_t\Im\zeta_0\) in the numerator and bounding the denominator by \((r+\lambda_i)^2\). Cauchy–Schwarz gives \(\Phi'(t)>0.49(n+1)\pi/(t^2+\pi^2)\). Its integral from \(\log 10\) to \(2.55\) exceeds \(\pi\) for \(n\ge160\), ensuring a counted circle of radius greater than ten. The [exact finite computation](check_effective_inner_ranks.py) covers all smaller degrees. All nonzero real roots are negative by positivity of the row coefficients.
