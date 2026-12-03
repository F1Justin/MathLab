# Cutoff six reduces to the positivity of one polynomial of degree 24

For \(j=6\), the full-radius angular theorem, and therefore the negative-real typical Gamma law and zero iterated nonreal fraction, follow from the single rational inequality \(P(b)>0\) on \(1/2\le b\le1\), with
\[
 P(b)=\sum_{k=0}^7\frac{(-1)^k(11b/2)^{2k}}{(2k)!}
       \sum_{\ell=0}^5\binom5\ell
           \frac{(-1)^\ell b^{2\ell}(2-b)^{10-2\ell}}{2k+2\ell+1}.
 \tag{1}
\]
The [directed binary64 certificate](../verification/low-cutoff-binary64.log) proves (1) with lower bound above \(1/512\); hence the theorem at cutoff six holds. Its arithmetic and uniform derivative bound have a [separate audit](../verification/low-cutoff-binary64-independent-review.md). The [alternative Bernstein checker](check_cutoff_six_strip.py) transforms the same fixed degree-24 polynomial to \([1/2,1]\) and bisects only if a Bernstein coefficient is at most \(1/1000\), with an explicit maximum depth eight.

## The first strip extends to imaginary part \(11/2\)

Use the two-point sum \(s\), the slice width \(b=\min(s,2-s)\), and \(v=b/(2-s)\) from the [first-strip proof](first-angular-strip.md). The slice cosine and the sine integral governing its rate of decrease are
\[
 C(Y,v)=\int_0^1(1-v^2u^2)^5\cos(Yu)\,du,\qquad
 -C_Y(Y,v)=\int_0^1u(1-v^2u^2)^5\sin(Yu)\,du,\quad Y=yb .
\]
The sine integral is positive for \(0<Y\le(11/2)b\). For \(Y\le22/5\), use the mixture of centered intervals from the first-strip proof: \(\sin z-z\cos z>0\) through \(22/5\). At its latter endpoint \(3\pi/2-22/5>3/10\); hence \((22/5)\sin(3\pi/2-22/5)>1\) by the cubic sine lower bound. Above \(22/5\) one has \(b>4/5,\ v\ge2/3\). Put \(a=\pi/Y>17/30\) and \(g(u)=u(1-v^2u^2)^5\). For \(0<z\le1-a\), except a zero endpoint, the logarithmic ratio is
\[
 \log \frac{g(a-z)}{g(a+z)}
   =2\left[5\,\operatorname{arctanh}
        \frac{2v^2az}{1-v^2(a^2+z^2)}-\operatorname{arctanh}(z/a)\right]>0.
\]
Indeed \(h=z/a<13/17\), so \(\operatorname{arctanh}(h)/h\le1+h^2/[3(1-h^2)]<3/2\). The first term inside the bracket is at least \(h\cdot10v^2a^2/(1-v^2a^2)>(3/2)h\). Reflection across \(a\) therefore pairs the entire negative sine tail with larger positive contributions. This proves the rate of decrease.

For \(s\ge1\) one has \(v=1\). The normalized cosine integral at \(Y=11/2\) exceeds \(1/5\): its degree-six lower Taylor bound is
\[
          1-\frac{Y^2}{26}+\frac{Y^4}{24\cdot65}
                               -\frac{Y^6}{720\cdot221}>\frac15 .
\]
For \(s<1\) the worst frequency is \(Y=(11/2)b\), and \(v=b/(2-b)\). At \(b\le1/2\) the centered-interval decomposition gives strict cosine positivity since \(Y<\pi\). For \(1/2\le b\le1\), integrate the global lower Taylor polynomial for cosine through degree fourteen. After multiplication by \((2-b)^{10}\) this is exactly (1). Thus the polynomial certificate gives \(\partial_x|F_6|^2>0,\ \partial_y|F_6|^2<0\) on \(0<y\le11/2\). On the right arc of every circle in this strip the modulus of \(Y_6\) strictly decreases. The first negative crossing already belongs to the smaller strip \(y<\pi\), where its argument strictly increases. The [left half-circle comparison](first-angular-strip.md) disposes of \(x\le0\) at every radius. This proves the full conclusion for \(r\le11/2\).

## The middle radii

Suppose \(11/2\le r\le33/4\), and put \(X=\sqrt{r^2-121/4}<25/4\). At any remaining competitor with \(x\ge0\), \(y\ge11/2\), we have \(|F_6(x+iy)|\le F_6(X)\). At the principal negative point \(w_*=x_*+iy_*\), \(0<y_*<\pi\) and \(x_*>\sqrt{X^2+20}\) by \(\pi^2<10\). Put \(d=\sqrt{X^2+20}-X\). Write \(\alpha(X)=(\log F_6)'(X)\). It increases by its variance derivative. Consequently \(F_6(x_*)/F_6(X)>\exp(d\alpha(X))\). In this range \(d\alpha(X)>3/8\), as shown by the following bounds. Here \(d\) decreases in \(X\).

| \(X\) | lower bound for \(d\) | lower bound for \(\alpha(X)\) |
| --- | --- | --- |
| \([0,2]\) | \(11/4\) | \(1/7\) |
| \([2,7/2]\) | \(15/7\) | \(7/40\) |
| \([7/2,9/2]\) | \(9/5\) | \(21/100\) |
| \([9/2,11/2]\) | \(25/16\) | \(6/25\) |
| \([11/2,25/4]\) | \(45/32\) | \(4/15\) |

For \(z>0\) the exact mean is \(\alpha(z)=1-6/z+6/[zF_6(z)]\). At \(z=2,7/2,9/2,11/2\) the respective upper bounds \(40/29,1200/647,100/43,180/59\) for \(F_6(z)\) prove the table. Each follows by substituting in the rational upper sum \(\sum_{l=0}^7 q_l(z)+q_8(z)/(1-z/15)\), \(q_l(z)=z^l/(7)_l\). The bounds for \(d\) follow by squaring at the listed right endpoints.

By the [all-tilts variance bound](beta-tilt-six.md), \(|F_6(w_*)|>(69/100) F_6(x_*)>F_6(X)\), since the cubic exponential lower polynomial gives \(e^{3/8}>100/69\). This strictly excludes every remaining competitor in the middle.

## The large radii

At \(r\ge33/4\) the first negative time \(t_*\) is below \(\arcsin(\pi/r)\). The [relative variance](truncated-poisson-variance.md) is increasing, and \(v(8)>2/3\). In fact \(\sum_{l=0}^{11}q_l(8)>600/91\), so \(a=6/F_6(8)<91/100\), and \(v(8)=1-a(2+a)/8>2/3\). The quantity \(r\arcsin(\pi/r)^2\) decreases in \(r\), since \((\arcsin z)^2/z\) increases on \(0<z<1\). Also \(\arcsin(4\pi/33)<47/120\) from the cubic lower bound for sine and \(\pi<22/7\). Therefore
\[
 rt_*^2<\frac{33}{4}\left(\frac{47}{120}\right)^2
       <3-\sqrt3
       < \frac{2}{1+\sqrt{1-v(r)}} .
\]
The [radius-dependent comparison](truncated-poisson-variance.md) places \(|Y_6(re^{it})/Y_6(r)|^2\) strictly above \(1-v(r)\) through \(t_*\), and makes every later modulus strictly smaller. The first-strip argument supplies strict argument increase up to \(t_*\). Combining the three radial ranges proves the stated reduction. The [radial and finite-row transfer](high-cutoff-global-real-law.md) applies once (1) is verified.
