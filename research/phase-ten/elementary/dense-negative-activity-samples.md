# A negative Newton curvature at genuine full-label activity samples

At threshold four take \(e=n=3m+2\) eligible labels. Write \(X(y;t)\) for the activity polynomial with ordinary mark \(t\), independently chosen eligible-triple increment \(y\), and \(q=n/3\). There exist \(\epsilon>0\) and \(m_0\) such that for every \(m\ge m_0\) and every \(-\epsilon\le t\le0\), some actual lower deletion sample has
\[
 (q-1)X_y^2-qXX_{yy}<0 .
\]
Its activity is \(y=-1-6m/R^3\) for some \(23/10<R<14/5\). More explicitly, the actual updated lower row \(U_{n-3,n-4,\eta}(t)\) vanishes at \(\eta=y/(t-1)\). This strength grows linearly with \(m\), outside the physical interval \(0<\eta\le1\). The result gives an obstruction to imposing positivity on the whole negative activity axis even when the sampling equation, the full eligible set and the partition recurrence are all retained. [Exact sampled curvature](label-activity.md)

## The cubic residue section

Give every block of size at least four weight \(t\), every triple weight \(w=1+y\), and all remaining blocks weight one. The partition exponential formula gives
\[
 X(y;t)=n![z^n]f_t(z)e^{wz^3/6},\qquad
 f_t(z)=\exp\big(z+z^2/2+t(e^z-1-z-z^2/2-z^3/6)\big).
\]
Set \(h_k(t)=[z^k]f_t(z)\) and
\[
 F_m(x;t)=\sum_{\ell=0}^m
       \frac{(m)_{\underline\ell}}{m^\ell}h_{3\ell+2}(t)x^\ell .
\]
Reversing the finite coefficient sum yields the identity
\[
 X(y;t)=\frac{n!}{6^m m!}\, w^m F_m(6m/w;t).
\]
On compact \(x,t\) disks, \(F_m\) converges uniformly to \(E_2(x;t)=\sum_{\ell\ge0}h_{3\ell+2}(t)x^\ell\), with each fixed derivative. Indeed the falling-factor ratio is at most one and tends to one at each fixed index. Cauchy on a larger circle for \(f_t\) supplies a uniform summable geometric majorant.

Choose \(w=-6m/R^3\), \(y=-1-6m/R^3\), and normalize \((-1)^m(-y)^{-q}X\) by a positive constant depending only on \(m\). The resulting real function is
\[
 J_m(R;t)=R^2\left(1+\frac{R^3}{6m}\right)^{-m-2/3}
                   F_m(-R^3;t).
\]
It converges in \(C^2\) on compact positive \(R\)-intervals, uniformly in \(t\) on compact sets, to \(J(R;t)=R^2 e^{-R^3/6}E_2(-R^3;t)\). The three cube roots of \(-R^3\) are \(-R\), \(Re^{i\pi/3}\) and its conjugate. At \(t=0\) their exact filter gives
\[
 3J(R;0)=e^{R/2-R^2/4-R^3/6}
   \left[e^{3R(R-2)/4}
     +2\cos\left(\tfrac{\sqrt3}{2}(R+R^2/2)-2\pi/3\right)\right].
 \tag{1}
\]

Here is one rational separation of a positive local minimum. In the table the three columns enclose the prefactor, the exponential in brackets and the cosine in (1).

| \(R\) | Prefactor | Exponential | Cosine |
|---|---|---|---|
| \(23/10\) | \((.110,.113)\) | \((1.67,1.69)\) | \((-.59,-.57)\) |
| \(49/20\) | \((.064,.066)\) | \((2.28,2.30)\) | \((-.88,-.86)\) |
| \(14/5\) | \((.0145,.015)\) | \((5.34,5.39)\) | \((-.85,-.82)\) |

All finite decimals in the bounds denote exact rationals. They follow by using \(3.14159<\pi<3.14160,\ 1.73205<\sqrt3<1.73206\), reducing the cosine to \(-\cos d\), \(|d|<1\), and bounding the alternating series through degrees six and eight. For each positive exponent \(0\le h\le5\) use the exponential sum through degree 24 with upper remainder \(h^{25}/[25!(1-5/26)]\). Invert to treat the prefactor. The table gives \(3J>1/20\) at both ends and \(3J<1/25\) at the interior point. Also \(J>0\) on the entire interval. For \(23/10\le R\le12/5\) the cosine argument increases from above \(2.18\) to below \(2.48<\pi\), giving cosine greater than \(-.8\). The exponential in brackets exceeds \(1.67\). For \(12/5\le R\le14/5\) that exponential exceeds \(e^{.72}>2\). This proves a strictly positive minimum and strict separation from both endpoint values.

## A finite sample of the required sign

By continuity one fixed short interval \(-\epsilon\le t\le0\) retains strict enclosure of the interior value below both endpoints and a positive lower bound on the whole \(R\)-interval. By the uniform \(C^2\) convergence, the same holds for \(J_m\) with fixed margins for all sufficiently large \(m\). Its first two derivatives are bounded there by constants independent of \(m,t\).

At fixed \(t\), write \(U=X\) and denote \(y\)-derivatives by subscripts. The lower updated row is proportional to
\[
                    (q-1)U_y-yU_{yy}.
\]
Indeed if \(G(a,y)=a^nX(y/a^3;t)\), then \(G_{ay}(1,y)=(n-3)X_y-3yX_{yy}\). Its coefficient interpretation selects an eligible triple and one further eligible label which becomes ineligible. The underlying lower row has \(n-3\) total labels and \(n-4\) eligible labels. Equivalently its zeros are the stationary points of \((-y)^{1-q}U_y\).

Use the same signed normalization constant as for \(J_m\); then the normalized lower derivative equals
\[
 K_m(R)=-qJ_m(R)+c_m(R)J_m'(R),\qquad
 c_m(R)=\frac R3\left(1+\frac{R^3}{6m}\right)>0 .
\]
This follows from \(dy/dR=18m/R^4>0\). In particular \(K_m<0\) throughout the test interval for all sufficiently large \(m\). An interior global minimum of \(J_m\) is followed before the right endpoint by a point \(R_1\) with \(J_m'(R_1)\ge c_0>0\), by the mean value theorem and the fixed gap. At \(R_1\),
\[
 K_m'=-(q-c_m')J_m'+c_m J_m''<0 .
\]
Let \(R_0\) be the left endpoint of the positive-derivative component containing \(R_1\). It lies at or after the chosen minimum and strictly inside the test interval. The nonconstant real analytic \(J_m'\) has a zero of finite order at \(R_0\) and is positive immediately to its right. Its derivative divided by itself therefore tends to \(+\infty\) on that side. Hence \(K_m'>0\) just to the right of \(R_0\). Some \(R_*\in(R_0,R_1)\) has \(K_m'=0\), \(J_m'>0\) and \(K_m<0\). This proof also covers a degenerate minimum of the limiting function.

At this actual lower sample,
\[
 (q-1)U_y^2-qUU_{yy}=(q-1)U_y(U_y-qU/y).
\]
The two factors on the right have the signs of \(K_m\) and \(dJ_m/dy\), respectively, after the same signed normalization. Their product is strictly negative. This proves the assertion on the genuine negative marking interval, including its zero-mark endpoint.
