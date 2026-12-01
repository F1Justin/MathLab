# Isolating individual Jacobi edges at every rank

Let \(r_i=\cos\theta_i\) be the \(i\)-th positive Jacobi zero from the right, \(\Lambda=n(n+3)\), \(M=n+3/2\), and \(d_i=\Lambda(1-r_i^2)\). For all \(n\ge20\), the first six squared spectral parameters lie in disjoint rational intervals.

| \(i\) | lower endpoint | upper endpoint |
| --- | ---: | ---: |
| 1 | 13 | 15 |
| 2 | 47 | \(197/4\) |
| 3 | 95 | 104 |
| 4 | 154 | 178 |
| 5 | 219 | 272 |
| 6 | 283 | 385 |

All endpoints are strict. For the second node the lower bound increases to \(97/2\) at \(n\ge36\), to \(49\) at \(n\ge70\), and to \(491/10\) at \(n\ge100\). At node \(i\) the sign of \(A_{n-1}(r_i)\) is \((-1)^{i-1}\), by strict interlacing and its positive value at one. In particular the second-node mixed Dyck truncation must have the opposite sign to that used at the first node. [Largest-node bracket](../../phase-nine/schubert/two-flag-theorem.md) · [Exact Kanako results, peak memory 13,099,008 bytes](../verification/edge-brackets.log)

Let \(c_i\) be the \(i\)-th positive zero of \(J_1\). For every fixed rational bracket \(L<c_i<U\) the [same-index Sturm comparison](../../phase-nine/schubert/sturm-transfer.md) gives
\[
 \left(1-\frac9{4M^2}\right)L^2
       \left(1-\frac{L^2}{6M^2}\right)^2 < d_i
       < U^2\frac{M^2-9/4}{M^2-1}<U^2 .                         \tag{1}
\]
Indeed \(c_i/M\le\theta_i\le c_i/\sqrt{M^2-1}\). For the lower estimate, \(L/M<\pi/2\) because this is a positive Jacobi node, and \(\sin(L/M)\ge(L/M)(1-L^2/(6M^2))\). Both factors of the lower bound increase with the rank. The first bound in the table comes from the inverse moments. For indices 2 through 6 the rational brackets for \(c_i\), each of width \(10^{-6}\), have lower endpoints \(7.015586,10.173468,13.323691,16.470630,19.615858\), respectively. The [rational checker](check_edge_brackets.py) locates each zero by opposite signs in the series \(2J_1(x)/x=\sum_{k\ge0}(-x^2/4)^k/[k!(k+1)!]\), with consecutive truncations enclosing the value once its terms are decreasing. It then verifies every rational inequality in (1).

The index of each isolated Bessel zero can be checked without a numerical zero count. The \(i\)-th Dirichlet eigenvalue on \((0,1)\) of \(-d^2/dx^2+(\nu^2-1/4)/x^2\) is \(j_{\nu,i}^2\), using the regular Bessel solution. The forms for \(1/2\le\nu\le3/2\) have the common domain \(H_0^1(0,1)\) by the one-dimensional Hardy inequality. Strict eigenvalue comparison follows by min–max since the pointwise coefficient increase is bounded below by a positive constant when the order increases. Thus \(i\pi=j_{1/2,i}<c_i<j_{3/2,i}<(i+1/2)\pi\). The last zeros are those of \(\sin x-x\cos x\), one in each indicated half period by \(\tan x=x\). These half-period intervals for distinct \(i\) are disjoint. This argument and (1) apply equally to any further fixed edge.

## A rank-dependent rational variable for the second node

The following sharper interval uses rational functions of the rank and of \(d\). Put \(V=\Lambda+2\), \(C=49.2185\), and
\[
 \sigma=\frac V\Lambda d+\frac{C^2}{3 V}-\frac{2C^3}{45V^2}.
\]
At the true second node in every \(n\ge20\),
\[
               C-1/2500<\sigma<C+3/2500 .                       \tag{2}
\]
Thus one may impose a uniform rational interval of width \(0.0016\) in the spectral parameter while keeping the three gap variables free. Solving the displayed definition for \(d\) introduces only powers of the positive polynomial \(V\) in denominators. The sign test on a fixed-degree Dyck truncation remains an integer polynomial problem after clearing them.

For the proof, \(\theta_2<1/3\) follows from \(c_2<7.016\) and the first upper Sturm estimate. On \(0<t\le1/3\),
\[
 \tfrac14\le\tfrac34(\csc^2t-t^{-2})<13/50 .
\]
For the upper bound use \(\sin t\ge t-t^3/6\), giving \(\tfrac34(\csc^2t-t^{-2})\le\tfrac14(1-t^2/6)^{-2}\le\tfrac14(54/53)^2<13/50\). For the lower bound write \(v=t^2\). The Taylor upper bound \(\sin t/t\le1-v/6+v^2/120\) has \((1+v/3)(1-v/6+v^2/120)^2\le1\) on \([0,1/9]\): the terms after its constant start with \(-v^2/15\), and its positive terms of higher degree are bounded by \(v^3/60+v^5/43200\). The potential error in the scaled Jacobi Sturm problem is consequently between \(1/(4M^2)\) and \(13/(50M^2)\) on the full interval through its second node. Applying the same min–max argument with these two constant potentials shows
\[
   c_2^2\le W:=V\theta_2^2\le c_2^2 V/(V-1/100).
\]
The certified Bessel endpoints give \(C-1/16000<c_2^2<C\). As \(V\ge462\), this implies \(C-1/16000<W<C+11/10000\).

Expanding \(V\sin^2\sqrt{W/V}\) through its cubic term and using the next alternating term as an error bound gives
\[
 \sigma=W+\frac{C^2-W^2}{3V}+\frac{2(W^3-C^3)}{45V^2}+R,
 \qquad -\frac{W^4}{315V^3}\le R\le0.
\]
The absolute value of the two corrections is at most \(100\epsilon/(3V)+15000\epsilon/(45V^2)\), with \(\epsilon=11/10000\). The remaining absolute error is at most \(50^4/(315V^3)\). Inserting \(V\ge462\) gives (2) by exact rational arithmetic.
