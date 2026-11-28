# All inner roots at bounded multiples of the Lambert transition scale

Write \(P_{n,j}(t)\) for the ordinary set-partition polynomial marking blocks of size at least \(j\). Suppose \((\log n)^{3/2}=o(j)\) and \(j=o(\sqrt n)\). Put \(d_0=n(1+W(n))/j^2\). For every fixed \(C>0\), all the first \(\lfloor C d_0\rfloor\) roots, ordered by absolute value, are simple and strictly negative for sufficiently large \(n\). The same assertion holds in the shifted coordinate \(x=t-1\). More precisely, for either coordinate and any sequence of integers \(k/d_0\to c\in(0,\infty)\), there is a circle enclosing exactly \(k\) roots, each simple, real and negative. This also supplies the intermediate counts for every \(k=o(d_0)\), by taking circles between the successive enclosed real roots.

The complex circle count and the alternating real signs below use the same endpoint. The problem is [Alexandersson's set-partition conjecture](https://mathoverflow.net/questions/462360/set-partitions-with-big-blocks-real-rooted-polynomials).

## Rotation of the marking variable

Use \(\sigma=0,1\), \(B(z)=\sum_{a\ge j}z^a/a!\), \(A(z)=\sum_{a=1}^{j-1}z^a/a!+\sigma B(z)\), so \(P_{n,j}(\sigma+x)/n!=[z^n]\exp(A(z)+xB(z))\). Write \(D=z\,d/dz\), take \(DA(r)=n\), and set
\[
 d=D^2 A(r)/j^2\sim d_0,\quad
 f(v)=\{A(r e^{v/j})-A(r)-nv/j\}/d,\quad b(v)=B(r e^{v/j})/B(r).
\]
Both choices give \(r=W(n)+o(1)\). On fixed complex disks \(f(v)\to v^2/2,\ b(v)\to e^v\), with all fixed derivatives by the [growing-threshold Airy estimates](growing_inner_airy.md). Adding \(B\) to \(A\) preserves these estimates and the remote-arc losses: \(B\) and its fixed angular derivatives are \(o(n^{-M})\) for every fixed \(M\) on \(|z|\le2\log n\).

Take \(|x|=d\lambda/B(r)\) for \(\lambda\) in any fixed compact subinterval of \((1/e,\infty)\). At argument \(\omega\in[0,\pi]\) let \(E_\omega=f+\lambda e^{i\omega}b\). Up to the positive factor \(e^{A(r)}r^{-n}/(2\pi j)\) the coefficient is the integral of \(e^{dE_\omega(v)}\,dv/i\) over the vertical from imaginary part \(-\pi j\) to \(\pi j\). Its real part may be chosen freely by periodicity.

The limiting exponent has primary critical point \(v_*=-W_0(\lambda e^{i\omega})=u-iy\), taking the upper-bank value at \(\omega=\pi\). For \(0<\omega<\pi\), \(0<y<\omega\): continuation from the positive real inverse gives \(\arg W_0=\omega-y\in(0,\pi)\), since \(W_0\) initially enters the upper half-plane and cannot meet the real axis there. At \(\pi\),
\[
 u=y\cot y,\qquad \lambda=y e^{-y\cot y}/\sin y,\qquad 0<y<\pi .       \tag{1}
\]
The branch stays simple through both endpoints since \(\lambda>1/e\). [Lambert \(W\) branches](https://dlmf.nist.gov/4.13)

At real part \(u\) the limiting height up to a constant is \(-t^2/2+\lambda e^u\cos(\omega+t)\), \(t=\Im v\). Folding into \([-\pi,\pi]\) only increases the height. Reflecting positive \(t\) to \(-t\) gains \(2\lambda e^u\sin\omega\sin t\). On the negative half set \(s=-t\): the height derivative is \(-s+\lambda e^u\sin(\omega-s)\), negative for \(\omega<s\le\pi\). For \(0<s<\omega\) the ratio \(\sin(\omega-s)/s\) decreases strictly. Indeed with \(h=\omega-s\), \(\sin h+s\cos h>0\), since for \(\cos h<0\) its lower bound \(\sin h+(\pi-h)\cos h\) is positive. Thus the sole global maximizer for \(0<\omega<\pi\) is \(t=-y\) with strictly negative curvature. At zero it is \(t=0\), with strict curvature. At \(\pi\) both \(t=\pm y\) from (1) maximize with curvature \(-(1-y\cot y)<0\); here \(\lambda e^u=y/\sin y>1\). These statements give uniform height gaps off the peaks on compact parameter intervals.

The exact primary saddle \(v_1\) is \(o(1)\) from \(v_*\) by analytic inversion and continues a fixed distance past \(\pi\). Near \(\pi\) the secondary branch is \(v_2(\omega)=\overline{v_1(2\pi-\omega)}\). Put
\[
           Z_a(\omega)=d E_\omega(v_a)-\tfrac12\log E_\omega''(v_a).
\]
Use the principal curvature logarithm, since the negative vertical curvature gives \(\Re E_\omega''(v_1)>0\), and likewise on the secondary branch near \(\pi\). After removing a common positive factor one has uniformly
\[
 P_{n,j}(\sigma+x)=e^{Z_1(\omega)}(1+o(1))+
  {\bf1}_{\{\omega\ge\pi-\delta\}}e^{Z_2(\omega)}(1+o(1))
                         +o(|e^{Z_1(\omega)}|).                     \tag{2}
\]
Here \(\delta>0\) is sufficiently small and fixed depending on the compact interval. Away from \(\pi\) integrate over the vertical through \(v_1\). Near \(\pi\) use this vertical on the lower half and the vertical through \(v_2\) on the upper half, joined horizontally at height zero. Their real parts differ by \(O(\delta)+o(1)\); thus the connector has a positive uniform loss from both saddle heights by the gap at \(\pi\). At the remote ends join horizontally at height \(\pi j\) by periodicity. The compact-arc height gaps persist by convergence, as does the nonzero quadratic loss in each saddle neighborhood. There the third derivative is bounded and the \(d^{-1/2}\)-scale Gaussian integral gives the relative approximation for that peak.

For the remote arcs all real parts used are bounded. If \(Y\le|t|\le c j/r\), the loss from \(A\) relative to the point of the same real coordinate at height zero is \(\ge0.4dt^2\) for a fixed small \(c>0\), by the angular fourth derivative \(O(n(1+r)^3)\) and \(D^2A(re^{u/j})\sim j^2d\). The marked exponent and the stationary height relative to this baseline in the full action cost \(O(d)\). Choose \(Y\) sufficiently large. For \(c j/r\le |t|\le\pi j\) the Bell modulus loss is \(\gg n/r^2\gg d\), including at the remote connector. Thus the remote contribution relative to the primary Gaussian is \(O(j\sqrt d\,e^{-c'd})=o(1)\), since \(d/\log n\to\infty\).

At the endpoint \(d^{-1}\Im Z_1(\pi)\to\chi(y)=y(1-y\cot y)\), by (1) and the limiting stationary action \(v_*^2/2-v_*\). Both \(\lambda(y)\) and \(\chi(y)\) increase strictly to infinity from \(1/e\) and zero respectively: \(y\cot y\) decreases from 1, and \(y/\sin y\) increases. For \(k/d\to c>0\), take a compact interval of \(\lambda\)'s bracketing \(c\pi\) in \(\chi\) and tune \(\lambda\) by continuity so that
\[
                         \Im Z_1(\pi)=k\pi                         \tag{3}
\]
as real numbers. Also \(Z_1(0)\) is real. Stationarity gives \(\partial_\omega E_\omega(v_1)=i\lambda e^{i\omega}b(v_1)\), whose real part at \(\pi\) tends to \(-y<0\). Curvature logarithms have bounded derivatives. Consequently the ratio \(e^{Z_2-Z_1}\) has modulus at most \(\exp[-c_1d(\pi-\omega)]\) near \(\pi\). For \(0\le\pi-\omega\le T/d\) with fixed \(T\), its unwrapped phase is \(-2k\pi+O(d(\pi-\omega)^2)\), because reflection and conjugation cancel its first imaginary derivative at \(\pi\), and the second derivatives are \(O(d)\). Elsewhere the ratio is at most \(1/4\) by choosing \(T\) large. Equation (2) now places the polynomial divided by the primary exponential and the positive factor in the open right half-plane throughout the semicircle, positive real at both ends. Its argument change before division is \(k\pi\) by (3), giving exactly \(k\) enclosed roots by conjugation.

## Exhaustion by real zeros inside the circle

For \(x=-d\lambda/B(r)\) take \(E=f-\lambda b\). Parametrize the lower saddle by \(v=u_n(y)-iy,\ 0\le y\le y_1<\pi\), with \(y_1\) beyond the compact interval above. Indeed \(X=f'/b'\to v e^{-v}\), and \(-\Im X(u-iy)/y\to e^{-u}(\cos y-u\sin y/y)\) with derivatives. Its \(u\)-derivative at \(u=y\cot y\) is strictly negative. Analytic inversion gives even real analytic \(u_n(y)\to y\cot y\), \(\lambda_n(y)=X(u_n(y)-iy)\to\lambda(y)\), with derivatives. Thus \(u_c=u_n(0)\) is the exact fold and \(\lambda_c=X(u_c)\). The function \(\lambda_n\) increases strictly, also near zero since \(\lambda''(0)>0\) and the functions are even. At the chosen endpoint this gives the very same saddle and curvature logarithm as (3).

On compact subintervals of \(0<y\le y_1\) the negative-axis form of (2) gives a sign test \(\cos G+o(1)\) with positive normalization and \(G=d\Im E(u_n(y)-iy)-\arg E''(u_n(y)-iy)/2\). Near zero the two peaks merge. We extend this sign test up to \(dy^3\) large by the [fixed-threshold contour deformation](fixed_threshold_rows.md), here in the \(v\) coordinate. Put \(\kappa=-E'''(u_c,\lambda_c)\to1\). At the conjugate upper saddle \(v_+=u_n(y)+iy\),
\[
 E''(v_+)=-i\kappa y+O(y^2),\quad E'''(v_+)=-\kappa+O(y),\quad
 \lambda_n(y)=\lambda_c-\tfrac12 X''(u_c)y^2+O(y^4).
\]
These bounds follow by evenness, double stationarity, and \(b'(u_c)X''(u_c)=-\kappa\). All Taylor remainders on a small fixed neighborhood are uniform. Replace \(0\le t\le\epsilon\) on the upper vertical by \(v=u_n(y)+\delta_0(y-t)+it\) with \(\delta_0=1/2\); reflect below and join horizontally to the original vertical at \(\epsilon\). For \(h=t-y\ge-y\) the real action difference from \(v_+\) is
\[
 \kappa h^2[-\delta_0 y-(3\delta_0-\delta_0^3)h/6+
               O(y^2+y|h|+h^2)]\le-c_2 h^2(y+|h|).
\]
On the horizontal connector the derivative in the real direction is positive: as \(y\to0,\ n\to\infty\) it tends to \((\epsilon^2-(\Re v-1)^2)/2+O(\epsilon^3)\) with \(|\Re v-1|\le(1/2+o(1))\epsilon\). Its highest endpoint on the original vertical has strict limiting loss since \(1-\cos\epsilon<\epsilon^2/2\). All other arcs have a fixed compact or remote loss as above. In units \(h\sqrt{dy}\) the Gaussian approximation has error \(O((dy^3)^{-1/2})\) relative to one peak: the exponent remainder is \(O(d|h|^3)\) and both moduli decay as \(\exp(-c_3dy h^2)\). The missing Gaussian tail beyond \(h=-y\) costs \(O(e^{-c_4dy^3})\). The tilted oriented Gaussian retains the principal square root since \((1+i\delta_0)\sqrt{E''(v_+)/|E''(v_+)|}\) has positive real part. Adding the conjugate lower peak yields the same cosine test with error \(O((dy^3)^{-1/2})+o(1)\). Near zero \(\Re E''(v_+)>0\) for large \(n\): it is even, vanishes at zero, and its quadratic coefficient tends to that of \(1-y\cot y\). The curvature argument agrees with its value in the compact region.

Fix a sufficiently large integer \(I\) and choose \(y_{\rm cut}\) by \(d\kappa y_{\rm cut}^3=3\pi(I+1/4)\). Expansion at the fold gives \(\Im E(u_n(y)-iy)=\kappa y^3/3+O(y^4)\) and \(\arg E''\to\pi/2\). Thus \(G(y_{\rm cut})=I\pi+o(1)\). The [Airy coordinate](growing_inner_airy.md) \(\xi=d b'(u_c)(\lambda-\lambda_c)/(d\kappa/2)^{1/3}\) at this cut tends to \([3\pi(I+1/4)/2]^{2/3}\), strictly between the \(I\)-th and \((I+1)\)-th zeros of \(\mathrm{Ai}(-\xi)\) for large \(I\). The Airy convergence therefore gives \(I\) distinct simple real roots below the cut, for both choices of \(A\), since its proof uses exactly the bounds on \(f,b,A\) established above. [Indexed Airy zeros](https://dlmf.nist.gov/9.9.iv)

The unwrapped \(G\) is continuous from this cut to the tuned endpoint, where \(G=k\pi\). Choose \(I\) large enough that the merging-saddle cosine error is below \(1/4\). Starting with the cut of sign \((-1)^I\), successive first hits of \((I+1)\pi,\ldots,k\pi\) give \(k-I\) further distinct negative real roots strictly inside the circle. The exact circle count was \(k\) with multiplicity. This proves simplicity and exhausts every enclosed root. For all ranks at most \(C d_0\), use a single circle with \(k/d_0\to C+1\).

## Strict interlacing with every one of the next \(j\) rows

Let \(x_{n,i}>0\) denote the magnitudes of the identified roots in either coordinate. Under the same assumptions, for every fixed \(C>0\), eventually
\[
             x_{n+l,i}<x_{n,i}<x_{n+l,i+1}
       \qquad (1\le i\le C d_0,\quad 1\le l\le j).                 \tag{4}
\]
We keep \(n,r,d,\lambda\) fixed in the integral for each row \(n+l\); the additional multiplier is \(e^{-a v}\), \(a=l/j\), up to the positive factor \(r^{-l}\). On the negative axis the primary lower-saddle phase of that row is \(G_a=G+a y\). The previous circle count and its exhaustion also apply directly with this multiplier: in (2) replace \(Z_i\) by \(Z_i-a v_i\), whose endpoint phases are again conjugate, whose leading derivative divided by \(d\) is unchanged, and which has uniformly bounded additive variation and derivatives in the two compact simple-saddle neighborhoods. The multiplier is bounded over all contours since their real coordinates are bounded and \(0\le a\le1\). In the merging range its local variation is \(O(|h|)\) and hence costs \(O((dy)^{-1/2})\) relative to one peak. At the fixed Airy cut \(a y=o(1)\), and the Airy convergence for all \(l\le j\) holds with the same coordinate, as in the cited Airy proof. Thus, uniformly over \(a=l/j\), one can tune an endpoint \(G_a=k'\pi\) with \(k'/d\to C+2\) and exhaust its exact count by sign changes in its individual phase cells.

For clarity these cells are indexed in increasing root magnitude. Above the Airy cut \(G\) increases strictly. Indeed \(\partial_y\Im E=-\lambda_n'(y)\Im b(u_n(y)-iy)\) by stationarity. Near zero both factors \(\lambda_n'(y)\) and \(-\Im b(u_n(y)-iy)\) are bounded below by a positive constant times \(y\), uniformly by the differentiated limits. On compact subintervals away from zero both are bounded below positively by (1). The angular derivative of \(\arg E''\) is \(O(1/y)\) near zero, and bounded away from the fold on compact sets in the sense of an upper bound for its absolute value. Hence \(G'\ge c d y^2-O(1/y)>0\) on the merging interval after increasing \(I\), and \(G'>0\) on the compact interval as well. The phases \(G_a\) also increase. The preceding degree count places exactly one simple root of each row in each cell from one integer multiple of \(\pi\) to the next through its tuned endpoint, with the \(I\)-th cut allowing an \(o(1)\) endpoint error. The cells occur in increasing magnitude because \(\lambda_n\) increases. Taking endpoint index \((C+2+o(1))d\) ensures that the first \(C d_0+O(1)\) cells of all rows lie below all the chosen endpoints: \(G_a-G\) is bounded by \(\pi\).

At any zero of the original row use the centered multiplier
\[
       M(v)=\frac{\exp[-a(v-u_n(y))]-\cos(ay)}{\sin(ay)}.
\]
Inserting \(M\) has the sign of the later row there. It equals \(i\) at the lower saddle, and \(-i\) at the upper. As \(\sin(ay)\ge c_{y_1}ay\), its variation on a fixed neighborhood of either peak is \(O(|h|/y)\), even for \(l=1\). On the remote contours its global bound \(O(j/y)\) is absorbed by \(\exp(-c d)\), since \(y\gg d^{-1/3}\) and \(d/\log n\to\infty\). On compact separated arcs near the fold the analogous bound is \(O(1/y)\). Thus the normalized integral with \(M\) inserted is
\[
       -\sin G+O((dy^3)^{-1/2})+o(1)
\]
on the merging interval and \(-\sin G+o(1)\) on the compact interval. The calculation uses the same denominator (twice the positive magnitude of one peak) as the ordinary cosine test. At the \(i\)-th old root in a fully developed cell \(G\) lies within \(\pi/6\) of \((i-1/2)\pi\), by the uniform cosine error. The later row therefore has strict sign \((-1)^i\) there. Moreover \((i-1)\pi<G_a<(i+1)\pi\), since \(0\le ay<\pi\). The later row can have passed only \(i-1,i\), or \(i+1\) of its simple roots. Its sign at the origin is positive, so parity forces exactly \(i\). This proves (4) on these cells. For the first \(I+2\) fixed ranks the directed inequalities already follow from the [Airy row-shift estimate](growing_inner_airy.md), applicable also after translation by one. Their overlap covers the cell straddling the cut.
