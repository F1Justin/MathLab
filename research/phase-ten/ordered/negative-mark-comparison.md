# Comparing only negative real preimages closes cutoff three

For \(j=3\) the typical Gamma zero law has support exactly \((-\infty,0]\), and the physical nonreal fraction tends to zero when row length tends to infinity before Gamma shape. This proof uses the imaginary part of a quadratic and no finite Bernstein certificate.

More generally, it suffices to compare the moduli of the images of circle points whose images are negative real. Suppose that on each circle the principal negative point \(w_*=r e^{it_*(r)}\) and its conjugate are strictly ahead of every other point of that circle with negative real image:
\[
     |Y_j(w)|<|Y_j(w_*)|\quad
       (|w|=r,\ Y_j(w)<0,\ w\ne w_*,\overline{w_*}).
 \tag{1}
\]
The [first-strip result](first-angular-strip.md) gives \(\gamma_t>0\) and \(L_t<0\) at \(w_*\) for \(\gamma=\arg Y_j,\ L=\log|Y_j|\). Along \(\gamma=\pi\), Cauchy–Riemann gives \(dL/d\log r=\gamma_t+L_t^2/\gamma_t>0\) and \(dt_*/d\log r=L_t/\gamma_t<0\). The principal modulus goes from zero to infinity; its angle goes from \(\pi/j\) to zero by the small-\(r\) beta expansion and \(r\sin t_*<\pi\) at large \(r\). Hence (1), also applied on all smaller circles, makes the principal pair the only global minimum preimages at every negative mark. On each compact negative interval their strict gap and simplicity persist uniformly. The two-branch jump in the limiting Laplacian there has mass \((j/\pi)|dt_*|\); exhaustion by these intervals gives \( (j/\pi)(\pi/j)=1\). Thus the limiting measure is entirely real, with support the entire negative half-line. The same uniform local pair for large finite shape gives the alternating two-pole sign counts in physical rows as in the [finite-row argument](high-cutoff-global-real-law.md). Exhaustion proves zero iterated nonreal fraction. The proof needs angular dominance only at negative real image points.

For \(j=3\), the [left-half comparison and initial right strip](first-angular-strip.md) handle \(x\le0\) and \(0\le y\le\pi\), where \(w=x+iy\) is on the upper circle. If \(x\ge0\) and \(\pi\le y\le2\pi\), then
\[
    \Im Y_3(x+iy)=e^x\sin y-y(1+x)<0 .
\]
No such point has a negative real image. Thus (1) already holds for every \(r\le2\pi\).

For \(2\pi\le r\le29/4\), a remaining candidate with \(y>2\pi\) has \(x\le X=\sqrt{r^2-4\pi^2}<4\). At the principal point, \(x_*>\sqrt{r^2-\pi^2}\), whence
\[
 x_*-X > \frac{3\pi^2}{\sqrt{r^2-\pi^2}+\sqrt{r^2-4\pi^2}}
   >\frac{27}{12}=\frac94 .
\]
The denominator is less than \(29/4+4<12\). Since the beta tilted mean increases and begins at \(1/4\), \(F_3(x_*)/F_3(X)>e^{9/16}\). The centered variance bound gives \(|F_3(w_*)|\ge(1-\pi^2/24)F_3(x_*)>F_3(X)\). For the numerical comparison, \(\pi^2<10\) and the cubic Taylor lower bound gives \(e^{9/16}>12/7\). Thus all such candidates have smaller modulus. For \(r\ge29/4\) the [cutoff-three outer-radius estimate](lower-cutoff-strip-reduction.md) gives strict comparison over the entire circle independently of either finite inequality in that reduction. This verifies (1) and proves the assertions.

## Cutoffs four and five also require no finite certificate

The same full-support and physical-row conclusions hold at \(j=4,5\). For both the left half and the portion \(y\le\pi\) were already settled, as were all radii \(r\ge33/4\) by the outer-variance bound in the [lower-cutoff reduction](lower-cutoff-strip-reduction.md). Write \(P_m(w)=\sum_{l=0}^m w^l/l!\), \(m=j-1\). We show that on \(x\ge0,\ \pi\le y\le2\pi,\ r\le33/4\) a real value of \(Y_j\) must be positive.

For \(j=4\), reality implies \(\Im P_3=e^x\sin y\le0\), or \(y^2\ge3x^2+6x+6\). Hence \(r^2\ge4x^2+6x+6\), in particular \(x<4\). Also
\[
 \Re P_3=P_3(x)-(1+x)y^2/2
   \le P_3(x)-3(1+x)P_2(x)
    =-2-5x-4x^2-\tfrac43x^3<-e^x.
\]
Indeed on \([0,4]\), \(e^x\le1+x+(e^4-5)x^2/16<1+x+4x^2\) by the nonnegative power series and \(e^4<55\). Therefore \(Y_4=e^x\cos y-\Re P_3>0\).

At \(j=5\), put \(u=1+x\). Here \(24P_4(w)=(1+w)^4+6(1+w)^2+8(1+w)+9\). Reality gives the exact relation
\[
 y^2=u^2+3+2/u+\delta,\qquad
           \delta=-\frac{6 e^x\sin y}{u y}\ge0 .
\]
Consequently \(1/2<x<11/2\). For \(x\le1/2\) the right side is at most \(79/12+20/9<9\), since \(e^x/u\) increases and \(e^{1/2}<5/3\). For \(x\ge11/2\), the inequality \(r^2\ge 2x^2+2x+4\) would exceed \((33/4)^2\). Substitution in the quartic gives
\[
 24\Re P_4=-4u^4-12u^2+4/u^2
                       +\delta\,(\delta-4u^2+4/u).
\]
Throughout \(1/2\le x\le11/2\) one has \(e^x<2(u^3-1)\). The logarithm of \(e^{-x}(u^3-1)\) is concave on this interval, as the second derivative of \(\log(u^3-1)\) equals \(-3u(u^3+2)/(u^3-1)^2\); the inequality at the endpoints follows from \(e^{1/2}<5/3,\ e^{11/2}<250\). Since \(y\ge\pi>3\), this implies \(\delta<4u^2-4/u\). Also \(u^4+3u^2-u^{-2}\ge u^4+(14/5)u^2>6e^x\). The last inequality follows at both endpoints from the same exponential bounds; the logarithm of \(e^{-x}u^2(u^2+14/5)\) is concave, by twice differentiating \(2\log u+\log(u^2+14/5)\). Thus \(\Re P_4<-e^x\), proving \(Y_5>0\) at every such real point. The elementary bound \(e^{11/2}<250\) follows, for example, by the positive series through index fifteen with geometric bound on the remaining tail.

For either cutoff the remaining right-hand candidates have \(y>2\pi\), and therefore \(x\le X=\sqrt{r^2-4\pi^2}\). At \(r\le33/4\),
\[
 x_*-X>\frac{3\pi^2}{\sqrt{r^2-\pi^2}+\sqrt{r^2-4\pi^2}}
   >\frac{147/5}{153/20+43/8}>\frac94 ,
\]
using \(\pi^2>49/5\) in both square roots. At \(j=4\) the tilted mean is at least \(1/5\), giving \(F_4(x_*)/F_4(X)>e^{9/20}\). At \(j=5\) and \(X\ge2\) the same lower bound follows from \(\alpha_5(2)>1/5\): \(F_5(2)<25/17\) by its first eight terms and the geometric tail. If \(X\le2\) use \(x_*-X>\sqrt{4+3\pi^2}-2>7/2\) and \(\alpha_5(X)\ge1/6\), again giving a logarithmic gap larger than \(9/20\). The [variance bound \(1/14\)](beta-tilt-six.md) gives \(|F_j(w_*)|/F_j(x_*)>1-\pi^2/28>e^{-9/20}\). Hence every remaining competitor has smaller image modulus. This proves (1) for both cutoffs.

## Cutoff six by a quintic and four-corner comparisons

The same conclusions hold at \(j=6\) without a machine calculation. The left half-circle, the right points with \(y\le4\), and every \(r\ge33/4\) were disposed of in the [first strip](first-angular-strip.md) and the [outer-variance bound](cutoff-six-strip-reduction.md). The real-part and tilted-mean estimates for the middle radii in the latter proof also dispose of every \(y\ge11/2\), independently of its polynomial strip certificate. It remains to treat \(x\ge0,\ 4\le y\le11/2,\ r\le33/4\).

If \(0\le x\le3\), write \(c=\sqrt3/2\). At the principal point \(x_*>cr,\ y_*<\min(r/2,\pi)\). Let \(k=1/7\) for \(0\le x\le2\), and \(k=7/40\) for \(2\le x\le3\). The tilted mean \(\alpha_6(x)\ge k\) follows from its increase and the elementary bound at two in the middle-radius proof. The [variance bound \(1/16\)](beta-tilt-six.md) gives
\[
  \log\frac{|F_6(w_*)|}{F_6(x)}
   > k(cr-x)+\log\left(1-\frac{\min(r^2/4,\pi^2)}{32}\right)>0 .
 \tag{2}
\]
To verify the last inequality, \(r\ge r_0(x)=\sqrt{x^2+16}\). Up to \(2\pi\) the right side is concave in \(r\); above \(2\pi\) it increases. It suffices to consider \(r=r_0(x)\) or \(2\pi\). At the first endpoint both \(cr_0(x)-x\) and \(1-(x^2+16)/128\) decrease with \(x\), and at the second the same monotonicity is immediate. Thus check \(x=2,3\) with their respective \(k\). At \(r_0(2)=\sqrt{20}\) the exponential factor exceeds \(1+1/4\), since \(\sqrt{15}>15/4\); the other factor is \(27/32\). At \(r_0(3)=5\) the exponent exceeds \(23/100\) by \(\sqrt3>19/11\), and \((1+23/100+(23/100)^2/2)(103/128)>1\). At \(2\pi\) both exponents exceed \(2/5\) since \(\sqrt3\pi>27/5\), and \((1+2/5+(2/5)^2/2)(11/16)>1\). This proves (2).

It remains to take \(x\ge3\). Set \(t=y^2\) and
\[
    B(x,t)=\Re P_5(x+i\sqrt t)=P_5(x)-\tfrac12t P_3(x)
                                      +\tfrac1{24}t^2(1+x) .
\]
The function \(-e^{-x}B(x,t)\) has its minimum at a corner of each of the two rectangles below. Indeed it is concave in \(t\). Its derivative in \(x\) at fixed \(t\) is \(e^{-x}\Re(x+i\sqrt t)^5/120\) by \(P_5'=P_4\). On the larger rectangle \(3\le x\le29/4,\ 16\le t\le121/4\), the angle \(\arg(x+i\sqrt t)\) belongs to \((\pi/8,3\pi/8)\), since \(16/29>\sqrt2-1\) and \(11/6<1+\sqrt2\). As \(x\) increases the angle decreases, so its fivefold cosine can change sign at most once, from positive to negative. Thus the minimum in \(x\) is at an endpoint, proving the corner claim.

At the four corners of this rectangle one has \(-B(3,t)>20\) and \(-B(29/4,t)>100\) for \(t=16,121/4\), directly from the displayed polynomial. Hence \(B<0\) on the rectangle. Our remaining candidates satisfy \(x\le\sqrt{(33/4)^2-16}<29/4\). If \(y\ge3\pi/2\), the real part of \(Y_6\) is \(e^x\cos y-B>0\).

For \(4\le y\le3\pi/2\), a real image needs \(\Im P_5=e^x\sin y<0\). At \(z=1+x+iy\),
\[
             120P_5(z-1)=z^5+10z^3+20z^2+45z+44 .
\]
All its nonconstant coefficients are positive. Hence \(\arg z>\pi/5\); otherwise every imaginary summand would be nonnegative and the linear one strictly positive. The inequality \(\tan(\pi/5)>7/10\) follows from \(\tan u\ge u+u^3/3\). Therefore \(x<(10/7)(3\pi/2)-1<23/4\), and \(t<23\). On the smaller rectangle \(3\le x\le23/4,\ 16\le t\le23\), the four corners give \(-B(3,t)>40,\ -B(23/4,t)>214\) for \(t=16,23\). Since \(e^3<21,\ e^{23/4}<320\), the corner principle gives \(-e^{-x}B>2/3\) throughout. The exponential upper bounds follow by the series through index twenty and a geometric tail. On \(4\le y\le3\pi/2\), \(|\cos y|\le\cos(4-\pi)<2/3\), using \(4-\pi>6/7\) and the fourth-degree upper Taylor bound for cosine at \(6/7\). Thus a real image here also satisfies \(Y_6=e^x\cos y-B>0\). This completes (1) at cutoff six.

Together with the [explicit cutoff-two branch](quadratic-typical-angle.md) and the [elementary parabolic proof at every cutoff from seven](cutoff-seven-parabolic-bound.md), these negative-mark comparisons prove the exact support and iterated physical-row conclusion at **every \(j\ge2\)** independently of the directed binary64 certificates. Those certificates also control all complex target directions at cutoffs three through six.

## Harmonic continuation gives every complex target direction

The negative-real concentration just proved also implies the full angular comparison without a machine certificate. For \(-\pi<\psi<\pi\) the first-strip angular monotonicity gives a unique signed angle \(t_\psi(r)\) between zero and the corresponding signed principal negative angle. The Cauchy–Riemann derivative in the proof of (1) makes its image modulus strictly increasing with \(r\). It tends to zero at zero and to infinity at infinity, since it is at least the modulus at the negative endpoint (at \(j=2\) use the explicit branch). Thus the first-arc preimage \(w_p(z)\) exists for each target \(z\) in the slit plane \(\mathbb C\setminus(-\infty,0]\). It is holomorphic by the implicit theorem and uniqueness of the first-arc solution.

There the known potential \(U(z)=-j\log h_j(1/z)\) is harmonic, since its entire Riesz mass has already been found on the negative line and inversion preserves harmonicity. The harmonic difference \(U+j\log|w_p|\) is nonnegative. At every positive real target it vanishes by positive Taylor coefficients and the triangle inequality. The minimum principle gives equality throughout the connected slit plane.

There can be no further minimum preimage \(w_0\) at any slit-plane target \(z_0\). If its local multiplicity is \(\ell\ge1\), use \(z=z_0+\xi^\ell\); the factorization of \(Y_j(w)-z_0\) at \(w_0\) gives a holomorphic local inverse \(W(\xi)\) with \(W'(0)\ne0\). The nonnegative harmonic difference \(U(z_0+\xi^\ell)+j\log|W(\xi)|\) vanishes at zero. Its equality forces \(W(\xi)/w_p(z_0+\xi^\ell)\) to be a constant \(c\) of modulus one. The open mapping theorem and \(Y_j(cw)=Y_j(w)\) then give \(c=1\) by the consecutive degrees \(j,j+1\). The equality of branches and \(W'(0)\ne0\) force \(\ell=1\). Thus the principal root is the unique simple minimizer throughout the slit plane.

For a fixed circle and specified image direction \(\psi\), a point with greater image modulus than the chart value would give a preimage at a radius strictly smaller than the minimum for that image, by its strictly increasing radial chart. Equality gives the unique principal point, with the two conjugate principal angles on the negative ray. This recovers the full all-angle statement at every \(j\ge2\).
