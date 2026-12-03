# The entire double-cut triangle at every Bessel node above 160

**Theorem.** At every actual \(J_1\) node \(c\ge160\), both mixed threshold functions are strictly positive for every \(0<X\le Y\le c\). This reduces the general continuum problem to the first fifty nodes. It improves the previous threshold 1600 by using the [incomplete-convolution endpoint primitive](incomplete-convolution.md). The compact input is still the existing free-oscillator derivative certificate with lower bound \(0.22075879\); no new mesh over \(c\) enters the proof. [Free certificate](../../phase-nine/schubert/double-proportional.md)

Write \(P,J,K,S,T,L,q,I_i\) as in the endpoint primitive, and \(g(t)=2J_1(t)/t\). Use \(W(t)=(g(t)^2+g'(t)^2)^{1/2}\), \(U(t)=(g'(t)^2+g''(t)^2)^{1/2}\), and
\[
 V(t)=1-3/(4t^2),\qquad F(t)=(1+3/(2t))/\sqrt{V(t)}\quad(t\ge1).
\]
The equation gives \((W^2)'=-6g'^2/t\), so \(W\le1\). Also \(tW(t)\le\sqrt2\), since \(tg=2J_1\), \(tg'=-2J_2\), and \(J_0^2+2\sum_{j\ge1}J_j^2=1\). The last identity is Parseval for the unit-modulus Fourier series of \(e^{it\sin\phi}\). We use \(|g'|\le3/8,\ |g''|\le1/4\) and \(U\le(1+3/t)W\).

For \(w=t^{3/2}g\), its energy \(E=w'^2+Vw^2\) increases to \(8/\pi\), while \(E/V=w^2+w'^2/V\) decreases to that limit on \(t\ge1\). These follow by differentiating and using the Bessel asymptotic. At the node \(w(c)=0\), \(w'(c)=c^{3/2}g'(c)\). Thus for \(1\le t\le c\),
\[
 W(t)\le1.6 F(t)t^{-3/2},\quad
 \frac{W(t)}{|g'(c)|}\le F(t)(c/t)^{3/2},\qquad
 \frac1{|g'(c)|}<0.63 c^{3/2}.
\]
For \(|g(t)|\) alone one may omit the numerator \(1+3/(2t)\) in \(F\). The first two inequalities use \(E(t)\le8/\pi, E(t)\le E(c)\), respectively; the last uses \(E(c)\ge (8/\pi)V(c)\) and \(c\ge160\). The unnormalized bounds hold also for \(t>c\).

## Convolution and single-prefix bounds

Suppose \(a+b=D\), with \(a\ge b\) by antisymmetry. In \(P\) the coefficient \(|ab(a-b)/D^2|\) is at most \(b(a/D)^2\). For a number \(M\) with \(W(a)\le Ma^{-3/2}\), the three terms in \(P\), after multiplication by \(D^{3/2}\), are bounded respectively by \(\sqrt2 M,2M,2(3/8)2^{-3/2}M\). The first uses \(bW(b)\le\sqrt2\), the third uses \((b/a)^{3/2}(b/D)^{3/2}\le2^{-3/2}\). Thus \(|P|\le3.68 M D^{-3/2}\). In particular
\[
 |P(a,b)|\le
 \begin{cases}
 12D^{-3/2},&D\ge3.8,\\
 10.1D^{-3/2},&D\ge5,\\
 8.4D^{-3/2},&D\ge8.
 \end{cases}                                                           \tag{1}
\]
Substitute \(M=1.6F(D/2)\) in each case. For \(D\le3.8\), the first Bessel zero exceeds \(3.83\), so \(g(t)g(D-t)\ge0\). The centered primitive \(P\) of this integrand is then between its endpoint values \(\pm2g'(D)\), giving \(|P|\le3/4\). Integrating these four bounds in \(D\) shows, uniformly in fixed \(Z\ge0\),
\[
                  \int_0^\infty |P(a,Z)|da<12.4.                        \tag{2}
\]
For example the sum of the four contributions is bounded by \((3/4)(3.8)+24(1/\sqrt{3.8}-1/\sqrt5)+20.2(1/\sqrt5-1/\sqrt8)+16.8/\sqrt8\). Since \(J=P-2g'(D)\), (1) also yields \(|J(X,D)|\le15 D^{-3/2}\) for \(D\ge5\) and \(|J(X,D)|\le13D^{-3/2}\) for \(D\ge8\).

For \(S=S_c\) one has
\[
  S(X)>1\quad(3\le X\le c),\qquad S(X)>0.37\quad(1\le X\le3),\qquad
  S(X)\ge35X^2/96\quad(0\le X\le1).                                  \tag{3}
\]
If \(a=X,b=c-X\) are both at least 10 and \(d=\min(a,b)\), the formula \(S=2-P/g'(c)\) bounds \(|S-2|\) by
\[
        1.6 F(10)^2[d^{-1/2}+2d^{-3/2}]<0.82 .
\]
Indeed the leading coefficient after the product energy bound contributes \(|a-b|/\sqrt{abc}\le d^{-1/2}\). In the other two coefficients the sum of \((a/c)^{3/2},(b/c)^{3/2}\) is at most one. For \(X\le14\), the reverse oscillator gives \(|q(t)-\sin t|\le0.011t\) on \(0\le t\le X\): the increasing convex majorant \((1-t/c)^{-3/2}\exp[(3/4)((c-t)^{-1}-c^{-1})]-1\) has secant slope less than \(0.011\) at \(c=160,t=14\). Through 3 the bound \(\int_0^3 t|g(t)|dt=2(1-J_0(3))<2.54\) holds. Above 3 use \(|g(t)|\le1.68t^{-3/2}\). Hence
\[
 |S(X)-G(X)|\le0.011[2.54+3.36(\sqrt X-\sqrt3)_+],\quad
 G(X)=\int_0^Xg(t)\sin t\,dt .
\]
For \(1\le X\le3\), \(G(X)\ge G(1)\ge(7/8)(1-\cos1)>0.4\); for \(3\le X\le10\) we have \(1.1\le G(X)\le2.9\) from the free proof. For \(X\le3\), \(G(X)\le2\). These estimates and \(S(c-X)=4-S(X)\) prove the first two bounds in (3). The origin estimate is the [full-second origin comparison](full-second-boundary.md).

We also have \(|T(X)|<6.5\) throughout and \(|g(X)q(X)|\le1.12\). Here are bounds for differentiating (1) of the [primitive](incomplete-convolution.md). Write \(k=ab(a-b)/c^2\). With \(a\) fixed, \(|\partial_b k|=|a^2(a-3b)/c^3|\le1\), and the sum of the absolute derivatives of the two remaining rational coefficients is at most \(6/c\). The formula for \(K(a,c)\), divided by \(|g'(c)|\), is consequently bounded by
\[
       (2+6/c)\frac{W(a)W(b)}{|g'(c)|}
          +(|k|+2)\frac{W(a)U(b)}{|g'(c)|}+6/c .                       \tag{4}
\]
We used \(g(c)=0\) and \(g''(c)=-3g'(c)/c\). If \(a\le10\) then \(b\ge150\), \(W(b)/|g'(c)|<1.12, U(b)/|g'(c)|<1.15\), and \(|k|W(a)\le\sqrt2\). If \(b\le10\), instead \(W(a)/|g'(c)|<1.12, U(b)<0.451\), and \(|k|U(b)\le bW(b)+3|g'(b)|<2.54\). Both give (4) less than 6.5. If both arguments exceed 10 then \(W(a)W(b)/|g'(c)|\le2.14(1/a+1/b)^{3/2}<0.192\); including \(|k|\) costs at most \(2.14/\sqrt{10}\), and \(U(b)\le1.3W(b)\). This proves the stated bounds.

## The half \(Y\le c/2\)

The exact empty derivative is \(S(X)+q(Y)B\), with \(B=Xg(Y)-J(X,Y)\). First let \(Y\le14\). On \(X\le1\) the free pair integrand is at least \(11s/48\); the perturbation is at most \(0.011s+0.154(3s/8+s^2/8)\). For \(1\le X\le Y\), the free derivative is greater than \(0.22075879\) by the existing certificate. When \(Y\le5\), \(|B|\le\sqrt2+1.7\) since \(Y|g(Y)|\le\sqrt2\) and \(\int g^2=16/(3\pi)<1.7\) on the half-line. The error in the derivative is bounded by
\[
 0.011[2.54+3.36(\sqrt5-\sqrt3)+5(\sqrt2+1.7)]<0.219.
\]
On \(5\le Y\le8\), the estimate for \(B\) is \(1.63/\sqrt Y+15/Y^{3/2}\); on \(8\le Y\le14\) it is \(1.61/\sqrt Y+13/Y^{3/2}\). Use the preceding bound on \(|S-G|\) up to the right endpoint of each range, and add \(0.011Y|B|\). The respective totals are less than \(0.184\) and \(0.208\). The maximum of \(A\sqrt Y+B/\sqrt Y\) on a closed interval occurs at an endpoint.

For \(Y\ge14, X\ge3\), use (3) directly and \(|B|\le1.61/\sqrt Y+13/Y^{3/2}\). Up to 20 the reverse oscillator gives \(|q(Y)|<1.23\); up to 40 it gives \(|q(Y)|<1.55\). From 40 through \(c/2\) use \(|q|<3\). On each of \([14,20],[20,40],[40,c/2]\), these bounds imply \(|qB|<1\). For \(1\le X\le3\), the elementary bound \(|B|\le 2X/Y^{3/2}+2X/(Y-X)^{3/2}\) with the same three bounds on \(q\) gives \(|qB|<0.37\). For \(X\le1\) use \(|B|\le(3+1/4)X^2/[2(Y-1)^{3/2}]\) as in [the previous interior proof](interior-triangle.md). These prove the empty sign on the lower half by diagonal propagation.

For the decorated sign the free pair is
\[
 1+g'(t)\sin t+g'(s)[\sin s-g(t-s)\sin t],\qquad
 |\sin s-g(t-s)\sin t|\le13/8.
\]
On \(0\le t\le\pi\) the bracket has magnitude at most one, since \(g(t-s),\sin t,\sin s\in[0,1]\); the free pair is at least \(1/4\). On \(\pi\le t\le4.5\), \(g'(t)\sin t\ge0\). Indeed on \([0,4.5]\), the alternating series gives \(-4g'(t)/t\ge1-t^2/12+t^4/384-t^6/23040>0\). This cubic in \(t^2\) is decreasing and positive at \(81/4\). Above \(t=4.5\) the free pair is at least \(1-3/t^{3/2}-(3/8)(13/8)\). Replacing \(\sin\) by \(q\) costs at most \((9/8)\sup_{[0,t]}|q-\sin|\). Through \(4.5,6,12,20,25\) the oscillator gives the respective upper bounds \(0.046,0.061,0.126,0.225,0.293\). On the first interval and on each of \([4.5,6],[6,12],[12,20],[20,25]\), the loss is less than the free lower bound just given. Above 25 the proof of \(\partial_Y E_1>0\) in [the previous interior note](interior-triangle.md) only uses \(L(X)>X/4\) and \(|q|<3\); these hold for \(c\ge160\). This completes both signs on the lower half.

## The half \(Y\ge c/2\)

Here \(Y\ge80\). In (3) of the [primitive](incomplete-convolution.md), first bound the integral of \(|g(s)P(Y-s,Z)/g'(c)|\), where \(Z=c-Y\). Up to \(s=c/2\) it is at most
\[
    (8.4)(0.63)\int_0^{c/2}|g(s)|(1-s/c)^{-3/2}ds<24 .
\]
For the last inequality \(\int_0^\infty|g|<4.07\): through 3 integrate \(1-s^2/8+s^4/192\), then use \(1.68s^{-3/2}\). In the additional weight \((1-s/c)^{-3/2}-1\), the portion through 3 costs at most \(1.6(2.54)/160\), and the remaining portion costs at most \(1.68(2\sqrt2)/\sqrt{160}\). Indeed \(\int_0^{1/2} v^{-3/2}[(1-v)^{-3/2}-1]dv=2\sqrt2\), by the elementary antiderivative \(2(2v-1)/\sqrt{v(1-v)}+2/\sqrt v\). Above \(s=c/2\) the bound \(|g(s)/g'(c)|<2.83\) and (2) give an additional cost less than 36. For the other term of \(I_0\) use \(\int_0^Xgq'=g(X)q(X)-T(X)\). Its doubled magnitude is less than 16 by (4). Thus \(|I_0|<76\). At \(X\ge3\) the positive single terms exceed \(Y\) by (3), proving \(E_0>0\).

For \(1\le X\le3\), throughout \(s\le X\) the ratios \(|P(Y-s,Z)/g'(c)|\le(8.4)(0.63)(160/157)^{3/2}<5.45\) and \(|q'(s)|\le F(157)(160/157)^{3/2}<1.05\) give \(|I_0|<7.55X\). This is below \((Y-X)S(X)\ge77(0.37)\). For \(X\le1\) combine the two last terms of the empty pair before estimating. At \(0\le\beta\le s\le1\), one of \(t-\beta,c-t\) is at least \((c-1)/2\), and there the ratio \(W/|g'(c)|\) is less than 2.94 by the energy bound. Therefore
\[
 \int_s^Y |g'(t-\beta)q(t)|dt<2.94(4.07+5)<27,\qquad
 \int_s^Y |g(t-s)q(t)|dt<2.94(2)(4.07)<24.
\]
Telescoping \(g(t)-g(t-s)\) and using \(|1-g(s)|\le s^2/8\), we obtain \(E_0\ge(Y-X)S(X)-(27+24/8)X^2/2>0\).

For the decorated integral \(|I_1|<200\). Up to \(c/2\) the \(P\)-term costs at most \((8.4)(0.63)2^{3/2}\int|g'|<75\). Above \(c/2\), \(|g'(s)/g'(c)|<2.9\) and (2) give less than 36. The remaining term costs less than 60 by the inherited estimate \(\int_0^c|g'q'|<30\). Hence if \(X\ge20\), expansion of the single terms in (3) gives \(E_1\ge Y(X/2-6.5)-200>0\). If \(X\le20\), the stronger pointwise bounds on the integral are \(|P(Y-s,Z)/g'(c)|\le(8.4)(0.63)(160/140)^{3/2}<6.5\) and \(|q'(s)|\le F(140)(160/140)^{3/2}<1.25\). Thus \(|I_1|<(3/8)(6.5+2(1.25))X<3.4X\), and \(E_1\ge X[(Y-X)/4-6.5-3.4]>0\). This proves the theorem. In the [finite-rank spectral consequence](interior-triangle.md), the first uniformly covered positive Jacobi index can now be replaced by 51.
