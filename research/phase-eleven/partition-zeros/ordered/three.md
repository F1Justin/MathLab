# Consecutive interlacing at cutoff three throughout the unit Gamma interval

Let \(U_j(z)=\sum_{r\ge0}j!z^r/(j+r)!\). Separate the exponent \(a\)
and the scale \(s\) by setting
\[
 P_n(a,s,x)=\frac{n!}{a}[w^n]
   (1-w-sw^2/2-xw^3U_3(sw))^{-a},\qquad n\ge1 .
\]
On the diagonal this gives
\(P_n(a,a,x)=a^{n-1}R_{n,3}^{(a)}(6x/a^2)\).

**Theorem.** For \(0<a\le1\) and every \(n\ge0\), the Gamma rows
\(R_{n,3}^{(a)},R_{n+1,3}^{(a)}\) have simple negative zeros and
strictly interlace, with the later rightmost zero farther right.
Constants use the empty-root convention. For \(n\ge40\) the result
holds on the independent rectangle \(0<a,s\le1\) for \(P_n,P_{n+1}\).
The proof in this latter range uses only explicit inequalities.

The extra singularity at cutoff three is a negative real zero of the
denominator. Its modulus approaches that of the principal conjugate
pair for large negative marks. We retain its contribution in the
coefficient integral and use a direct estimate of the leading term
where the three moduli nearly coincide. At the other end the conjugate
pair coalesces. There the relevant quantity is the angle between
two integrals at consecutive orders.

The [ordered result of Schubr](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks)
includes \(a=s=1\), with shifts through three. An earlier
[small rectangle](../../../phase-ten/ordered/small-shape-all-fixed-cutoffs.md)
works for all shifts up to the cutoff. The [full window](three-window.md) extends the argument to both longer shifts.

## Reduction to a common zero

Along \((ta,ts)\), \(0<t\le1\), both rows extend polynomially to
\(t=0\) with positive leading and constant coefficients, of fixed
degrees \(\lfloor n/3\rfloor,\lfloor(n+1)/3\rfloor\). At zero they
are positive multiples of the [circular rod rows](../../../phase-nine/ordered/strong-mixing.md),
which strictly interlace. At a first loss of strict interlacing a
common negative zero is necessary. Even if a single row acquires a
double zero, a zero of the other row is trapped between the two
approaching zeros. No zero can escape through zero or infinity.

At \(x=-bs^3/6<0\), substituting \(v=sw\) gives the denominator
\[
 D(v)=1-\frac{v+v^2/2}{s}+bY(v),\qquad
 Y(v)=e^v-1-v-v^2/2=v^3U_3(v)/6 .
\]
We will exclude simultaneous vanishing of consecutive coefficients of
\(D^{-a}\) for every \(b>0\).

## Locating the conjugate pair

For \(0<\theta<\pi/3\) put \(\zeta=e^{i\theta},\ c=\cos\theta\).
We seek a zero \(p=h\zeta\) for some positive \(b\).
If \(\alpha=\arg U_3(h\zeta)\) and \(3\theta+\alpha<\pi\), the
condition for \((p+p^2/2-s)/Y(p)\) to be positive real is
\[
 s=h\,\frac{\sin(2\theta+\alpha)}{\sin(3\theta+\alpha)}
       +\frac{h^2}2\,\frac{\sin(\theta+\alpha)}{\sin(3\theta+\alpha)} .
                                                                  \tag{1}
\]
Indeed the imaginary parts of numerator and denominator are both
positive, and (1) sets their cross product to zero.

On \(0\le h\le7/6\), \(\alpha\) starts at zero and increases strictly.
Use \(U_3(z)=\int_0^1 3(1-t)^2e^{zt}\,dt\). More generally, for a
probability measure on \([0,1]\), write \(J(z)=\mathbb E e^{zt}\).
The tilted expectation at a real \(x\) uses density proportional to
\(e^{xt}\). With \(t,t'\) independent under that tilt, put
\(d=t-t'\). At \(r\zeta=x+iy\) one has
\[
 \frac{d}{dr}\arg J(r\zeta)=
 \frac{\mathbb E_x[(t+t')\sin\theta\cos(yd)/2+
                        dc\sin(yd)/2]}{\mathbb E_x\cos(yd)} .       \tag{2}
\]
This follows by multiplying the logarithmic derivative by the
conjugate denominator. The numerator is positive for \(0\le y<\pi/2\)
unless the measure is concentrated at zero.

Both sine ratios in (1) increase with \(\alpha\). At \(\alpha=0\)
the solution \(h_0\) satisfies
\(2c h_0+h_0^2/2=s(4c^2-1)\). Its positive root increases with \(c\)
since \(h_0<2sc\). Thus \(h_0\le\sqrt{10}-2<7/6\). The right side
of (1) reaches \(s\) before \(h_0\), or before the sine denominator
vanishes if this happens first. This gives a unique continuous
choice \(h(\theta)\) in that interval.

As \(\theta\downarrow0\), \(h\) tends to the unique positive \(h_*\)
in this range satisfying
\[
 s=h_*+h_*^2/2-(1+h_*)Y(h_*)/Y'(h_*).
\]
In (1) the limiting value of \(\alpha/\theta\) is
\(h U_3'(h)/U_3(h)\), increasing in \(h\) by the positive tilted
mean and its variance. This gives existence and uniqueness by the
same increasing-ratio argument, or by taking subsequences in (1).
Also \(h_*>s\). For \(h_*\le1\), use
\(Y'/Y=3/h_*+U_3'/U_3<3/h_*+1\) and
\(h_*/2\le(1+h_*)/(3+h_*)\). For \(h_*>1\) the claim is immediate.

Consequently the continuous \(b=(p+p^2/2-s)/(sY(p))\) tends to
\(b_*=(1+h_*)/(sY'(h_*))\) at this end and to infinity as
\(\theta\uparrow\pi/3\), since \(h_0\to0\). Every \(b>b_*\)
is covered. For \(0<b\le b_*\), \(D(h_*)\le0\), so \(D\) has a
positive zero \(r\ge h_*>s\). In \(D(rz)/(1-z)\) the linear
coefficient is \(1-r/s<0\) and every subsequent coefficient is
the negative of the remaining positive tail of \(D(rz)\).
It follows that \(D(rz)^{-a}\) has strictly positive coefficients.

## The third zero and the cofactor

Take \(b>b_*\) and the pair \(p,\bar p\) just constructed. There is a
negative zero \(-l\), since \(D(-\infty)=-\infty\). Set
\(\lambda=h/l,\ Q(z)=1-2cz+z^2,\ V=2c-1\). Then
\[
             D(hz)=Q(z)(1+\lambda z)H(z),\qquad H(0)=1 .
\]
Here \(H(z)=\mathbb E e^{htz}\) for a probability distribution with
joint density on \(t+u+v=1,\ t,u,v\ge0\) proportional to
\[
                  u e^{hcu-lv}\operatorname{sinc}(h u\sin\theta).
                                                                  \tag{3}
\]
Here \(\operatorname{sinc}(x)=\sin(x)/x\) with value 1 at zero.
Indeed the quotient by the three zero factors is a constant times
the third divided difference of the exponential at \(hz,p,\bar p,-l\).
Use the [Genocchi–Hermite simplex integral](https://arxiv.org/abs/math/0502036)
and integrate over the division of the total weight \(u\) between
the conjugate nodes. The formula for complex nodes also follows by
expanding the exponential and integrating monomials. The density is
positive in the interior since \(h<7/6\).

Write \(q=\mathbb E t,\ q_2=\mathbb E t^2/2\). Then
\[
  1/5<q\le1/3,\qquad q_2\le1/12,\qquad
           H(r)\le U_2(hr)\quad(r\ge0).                            \tag{4}
\]
In fact \(e^{hcu}\operatorname{sinc}(h u\sin\theta)\) is increasing
in \(u\). For \(0\le x\le7/6\),
\(1-x\cot x\le x^2/2\) follows from
\(\sin x-x\cos x\le x^3/3\) and \(\sin x\ge x-x^3/6\).
Also \(h\sin^2\theta/2\le7/16<c\). Thus at fixed \(v\) the
conditional \(t\) is stochastically bounded above by
\((1-v)T\), where \(T\) has density \(2(1-T)\) on the unit interval.
This proves the upper bounds. For the lower bound, put
\(u=(1-t)w,\ v=(1-t)(1-w)\) in (3). Relative to
\((1-t)^2e^{-7t/6}\), the density of \(t\) is increasing, as seen
for each \(w\) before integration. The comparison mean exceeds
\(1/5\). With \(\beta=7/6\), the cubic lower and quadratic upper
Taylor bounds on \(e^{-\beta t}\) give the lower bound
\[
 \frac{1/12-\beta/30+\beta^2/120-\beta^3/630}
      {1/3-\beta/12+\beta^2/60}>1/5.
\]

The linear and quadratic coefficients of \(D(hz)\) give
\[
 2c-\lambda=h(1/s+q),\qquad
 2c\lambda-1=h^2\left((1/2-q)/s-q^2+q_2\right).
\]
The last right side is positive and at most
\((2c-\lambda)^2/4\), since
\(s(3/10+13s/300)/(1+s/5)^2<1/4\) for \(0<s\le1\).
Consequently
\[
 \frac1{2c}\le\lambda\le1-\frac{2V}7,\qquad
 \lambda\le1-\frac{3V}5\quad(V\le1/4),\qquad
 h/s\le2V,\quad h\le5V/3,\quad h\sin\theta<1/2 .                  \tag{5}
\]
For the first upper bound substitute \(\lambda=1-2V/7\) in
\(2c\lambda-1-(2c-\lambda)^2/4\). The value is positive for
\(0<V\le1\), and the function increases up to \(2c\).
Also \(2c-\lambda\le2V\), hence
\(\lambda\le(1+V^2)/(1+V)\), proving the second upper bound.
The last inequality uses \(h\le5(4c^2-1)/(12c)\). The maximum of
\((4x-1)^2(1-x)/x\) on \([1/4,1]\) is at
\(x=(1+\sqrt3)/4\) and is below \(36/25\).

## Two end intervals

Assume \(n\ge40\) from now on. We first show that the coefficient
of order \(n\) alone is nonzero at each end.

**Nearly equal moduli, \(nV\le4/5\).** Put \(p_0=h/s\) and
\(\tau=bh^3/6\). Then \(p_0\le2V\le1/25,\ h\le1/30\), and the
equation at \(\zeta\) gives
\[
 \tau\ge(1-p_0-p_0^2/2)/U_3(h)>9/10
\]
by \(U_3(h)\le(1-h/4)^{-1}\). Write \(n=3d+r,\ 0\le r\le2\) and
\(b_k=(a)_k/k!\). The coefficient of \(D(hz)^{-a}\) is
\[
 \sum_{k=0}^d (-\tau)^k b_k p_0^{n-3k} C_{k,n-3k},
 \quad
 C_{k,m}=[z^m]U_3(sz)^k(1-z-sz^2/2)^{-k-a}.
\]
Here \(C_{d,r}\ge d^r/r!\). For \(m=n-3k\), put \(W=3(n+1)/4\).
Then \(C_{k,m}\le W^m/m!\), with an extra factor \(a\) allowed
when \(k=0\). Indeed \(U_3(sz)\) is majorized coefficientwise by
\((1-z/4)^{-1}\), in turn majorized by \((1-3z/2)^{-1/6}\)
by comparison of logarithms. The logarithm of
\((1-z-sz^2/2)^{-1}\) is bounded coefficientwise by that of
\((1-3z/2)^{-1}\). It suffices to check \(s=1\), when the power sums
of the two roots of \(x^2=x+1/2\) start at 1 and 2 in degrees 1 and 2,
and the same recurrence bounds them by \((3/2)^m\). Thus
\[
 C_{k,m}\le (3/2)^m(7k/6+a)_m/m!\le W^m/m!
\]
by the arithmetic mean of the rising factors. For \(k=0\) use
\((a)_n\le a n!\) and \(n!\le((n+1)/2)^n\).

For \(k=d-\ell\ge1\), \(b_k/b_d\le d/k\le\ell+1\), and for
\(k=0\), \(b_0/b_d\le d/a\). Since \(W/d<5/2\) and
\((Wp_0)^3/\tau<21/10\), the term at \(d-\ell\) divided in
magnitude by the term at \(d\) is at most
\[
  \frac{(\ell+1)r! (5/2)^r(21/10)^\ell}{(r+3\ell)!}.
\]
For \(\ell=1\) this is at most \(7/10\), and the successive ratio
is below \(1/30\). The term at \(d\) dominates.

**Nearly coalescing pair, \(\theta\le n^{-2}\).** In this interval
\(h/s>1\). Otherwise \(h\le s\le1\), so
\(\alpha\le h\sin\theta\,U_3'(hc)/(\cos(h\sin\theta)U_3(hc))
 \le\theta/2\), using
\(U_3'(hc)\le (1-hc/4)^{-2}/4\). In (1) the numerator after division
by \(h\) is at most \(5\theta/2+3\alpha/2\), while the denominator
is at least \(0.999(3\theta+\alpha)\). This contradicts \(s/h\ge1\).

Put \(\delta=D(h)=Q(1)(1+\lambda)H(1)\). We have
\(0<\delta\le4\theta^2\), by (4) and
\(U_2(x)\le1+x/3+x^2/(12(1-x/5))\le1+x/2\) for \(0\le x\le7/6\).
Set
\[
 D_0(z)=D(hz)-\delta z^2=(1-z)(1-T(z)).
\]
As \(h/s>1\), \(T(0)=0\) and all coefficients of \(T\) are
nonnegative by the same tail argument as at a positive zero. Moreover
\[
 T(1)=1+D_0'(1)
  =1+\delta\left(-1+\frac{\lambda}{1+\lambda}+\frac{H'(1)}{H(1)}\right)
  \le1+\delta ,
\]
since \(H'(1)/H(1)\le h\). Hence \([z^m]D_0^{-1}\le(m+1)(1+\delta)^m\),
by induction on the coefficients of \((1-T)^{-1}\). For
\(L_m=[z^m]D_0^{-a}\), convolution with \((1-z)^{-a}\) gives
\(L_{n-r}\le(n/a)L_n\) for \(0\le r\le n\), since
\(b_{m+r}/b_m\ge b_r\ge a/n\) whenever \(1\le r\le n\).
Expand \((D_0+\delta z^2)^{-a}\) in powers of \(\delta z^2\).
As \(b_k\le a\) for \(k\ge1\), the relative change in coefficient
\(L_n\) is at most
\[
 n\sum_{k\ge1}\left(\delta(n+1)^2e^{n\delta}\right)^k<1 ,
\]
using \(\delta\le4n^{-4}\) and \(n\ge40\). The coefficient stays positive.

## Three radial integrals

Assume now \(nV>4/5,\ \theta>n^{-2}\). Choose
\(R\in\{1.85,2.05\}\) with \(|1-\lambda R|\ge0.05\),
possible by \(\lambda\ge1/2\). On \(|z|\le R\),
\[
 |H(z)|\ge \cos(hR/2)\,\mathbb E e^{ht\Re z}
 \ge\cos(hR/2)e^{-hR/3}>0.15 .
\]
The first inequality rotates the integrand by half its largest
possible phase, and the second uses (4) and Jensen's inequality.
Thus there are no further zeros in this disk.

For \(m\ge n\) let \(\nu_m\) be the probability measure on \([1,\infty)\)
with density
\[
 \frac{\sin(\pi a)}{\pi b_m}(u-1)^{-a}u^{-m-1}
\]
for \(0<a<1\), and the point mass at 1 for \(a=1\).
The substitution \(v=1/u\) gives the beta distribution with parameters
\(m+a,1-a\) in the first case. Hence
\[
 \begin{split}
 \int (u-1)\,d\nu_m&\le1/(m-1),\qquad
 \int (u-1)^2\,d\nu_m\le2/((m-1)(m-2)),\\
 \nu_m\{u>r\}&\le r^{-m}\quad(r>1),\qquad
 d\nu_{m+1}=\frac{m+1}{m+a}\,\frac{d\nu_m}{u}.                   \tag{6}
 \end{split}
\]
The tail inequality uses the increasing density ratio of the beta
law to \(\operatorname{Beta}(m,1)\).

Use the branches continued from zero with radial cuts from
\(\zeta,\bar\zeta,-1/\lambda\). Put
\[
 \begin{split}
 B(u)&=(1-u\zeta^2)^{-a}(1+\lambda u\zeta)^{-a}H(u\zeta)^{-a},\\
 M_m&=\int_{1\le u\le R} B(u)\,d\nu_m,\qquad
 N_m=\int_{1\le u\le\lambda R}
            [Q(-u/\lambda)H(-u/\lambda)]^{-a}\,d\nu_m.
 \end{split}
\]
An integral over an empty interval is zero. Coefficient extraction
gives
\[
 \frac{[z^m]D(hz)^{-a}}{b_m}
  =2\Re(\zeta^{-m}M_m)+(-\lambda)^m N_m+E_m,\qquad
 |E_m|\le200m\,1.85^{-m}.                                        \tag{7}
\]
Indeed on the two banks of a cut from a root \(z_0\), putting \(z=uz_0\)
gives a jump of \(2i\sin(\pi a)(u-1)^{-a}\) in the singular factor
with the coefficient-contour orientation. The small circles vanish
for \(a<1\). At \(a=1\) ordinary residues give exactly the indicated
point masses. For the outer arc, subtract 1 before integration.
There \(0.85^2\cdot0.05\cdot0.15\le |D(hz)|\le(1+R)^3e^{hR}\)
and the continued argument has magnitude at most \(3\pi+hR<12\).
For modulus \(d\le1\) use \(d^{-a}-1\le a(d^{-1}-1)\), and for
\(d\ge1\) use \(1-d^{-a}\le a\log d\). Adding the phase error \(12a\)
gives \(|D(hz)^{-a}-1|\le200a\). Now use \(b_m\ge a/m\).

## Separated angles

Let \(V\le4/5\). Two uniform estimates are
\[
 \frac{N_m}{|B(1)|}\le e^{2V},\qquad
 \frac{|M_m-B(1)|}{|B(1)|}
 \le R^{-m}+\frac{1}{m-1}
 \begin{cases}
  3,&V\le1/4,\\
  6,&1/4<V\le4/5 .
 \end{cases}                                                     \tag{8}
\]
For the first, \(Q(-u/\lambda)\ge3+V\),
\(H(-u/\lambda)\ge e^{-hR/3}\), and
\[
 2\sin\theta\,|1+\lambda\zeta|
 \le\sqrt{(3-2V-V^2)(3+V)}\le3+V,\quad
 |H(\zeta)|\le1+h/2 .
\]
Use \(h(1/2+R/3)\le2V\) from (5). For the second, on
\(1\le u\le R\) the two linear factor moduli in \(B(u)\) increase,
and \(|H(u\zeta)|\ge0.86\,H(uc)\) by \(R h\sin\theta\le1.025\).
Logarithmic differentiation yields
\[
 \frac{|B'(u)|}{|B(1)|}
 \le\frac{1+h/2}{0.86}
       \left(\frac1{2\sin\theta}+\frac1{\sqrt3}+\frac{h}{0.86}\right).
\]
Here \(\lambda/|1+\lambda\zeta|\le1/\sqrt3\).
The last display is below 3 for \(V\le1/4\) by \(h\le5/12\),
and below 6 for \(V\le4/5\) by \(h\le7/6,\ c\le9/10\).
Integration using (6) proves (8).

At either \(m=n\) or \(n+1\), replacing the right side of (7) by
\(2\Re(\zeta^{-m} B(1))\) costs at most
\[
 |B(1)|\left(\lambda^m e^{2V}+
       \begin{cases}6/39,&V\le1/4,\\12/39,&1/4<V\le4/5\end{cases}
       +0.001\right).
\]
The last term covers \(2R^{-m}\) and the outer arc since
\(|B(1)|\ge1/7\). If \(V\le1/4\), then
\(\lambda^m e^{2V}\le e^{-0.55nV}<0.65\) by (5) and \(nV>4/5\).
If \(1/4<V\le4/5\), this term is at most
\(\exp(-(2n/7-2)/4)<0.10\). In both cases the quantity in parentheses
is below \(\sqrt{1-V}=2\sin(\theta/2)\). Of two cosines with arguments
separated by \(\theta\in(0,\pi/3)\), at least one has absolute value
at least \(\sin(\theta/2)\). Thus the two coefficients cannot vanish
together.

## Small angles

It remains to consider \(V>4/5\), so \(0<\theta<0.452\).
Write \(B(u)=w(u)e^{i\phi(u)}\) with a continuous argument on \([1,R]\).
We claim that \(w\) is decreasing, \(\phi\) has range of length
at most \(\pi/2\), and
\[
                        \phi'(u)\ge-3\sin\theta.                   \tag{9}
\]
For \(H(u\zeta)\) apply (2) to the law (3) at \(r=hu\).
Now \(y=hu\sin\theta\le1.025\).
Since \(\mathbb E_x d^2=2\operatorname{Var}_x(t)\le1/2\),
the argument derivative in \(u\) lies between zero and
\[
       h\sin\theta\frac{1+hu/4}{1-y^2/4}<2.6\sin\theta .
\]
The real part of the same logarithmic derivative is positive.
In the analogue of (2) its numerator before the factor \(h\) is
\(\mathbb E_x[(t+t')c\cos(yd)/2-d\sin\theta\sin(yd)/2]\), bounded
below by \(\mathbb E_x[(t+t')/2]\cos(\theta+y)>0\).
Thus \(w\) decreases. The argument derivative of \(1+\lambda u\zeta\)
is between zero and \(\sin\theta/(2+2c)\).
The argument of \((1-u\zeta^2)^{-a}\) increases, with total increase
at most \(a(\pi/2-\theta)\) even up to infinity. The other two factors
have decreasing arguments with total variation together at most
\(3(R-1)\sin\theta<\pi/2\). These facts prove (9) and the range bound.

Set \(M=M_n,\ L=\int_{[1,R]}B(u)u^{-1}d\nu_n\),
\(W=\int_{[1,R]}w(u)d\nu_n\). The sector bound gives
\(|M|\ge W/\sqrt2\). Under the probability measure
\(w\,d\nu_n/W\) restricted to \([1,R]\), the first two moments of
\(u-1\) are bounded by (6), since the weight with its truncation is
decreasing. Hence
\[
 |L/M-1|\le\sqrt2/(n-1),\qquad
 \Im(L\bar M)\le \frac{6 W^2\sin\theta}{(n-1)(n-2)} .               \tag{10}
\]
For the second bound let \(u,v\) be independent under this probability
measure. The imaginary part divided by \(W^2\) is half the expectation
of \((1/u-1/v)\sin(\phi(u)-\phi(v))\).
Only a decrease of \(\phi\) between the smaller and larger argument
can contribute positively, by the range bound. Its contribution is
bounded using (9) by \(3\sin\theta\,(u-v)^2\) inside the expectation.
Now use \(\mathbb E(u-v)^2\le2\mathbb E(u-1)^2\).

It follows that \(Z=\zeta^{-1}L/M\) satisfies
\[
   \Im Z\le-\sin\theta\left(1-\frac{\sqrt2}{n-1}
                  -\frac{12}{(n-1)(n-2)}\right)
          <-0.95\sin\theta,\qquad |Z|<1.04 .
\]
Here \(N_m\le1\) because \(Q(-u/\lambda)H(-u/\lambda)
\ge(3+V)e^{-hR/3}>1\). Put
\(\eta=(27/35)^n+200n\,1.85^{-n}\), using
\(\lambda\le27/35\) from (5). At a common zero, (6)–(7) applied to
both rows imply for \(A=\zeta^{-n}M\)
\[
             |\Re A|\le\eta/2,\qquad |\Re(ZA)|\le\eta/2 .
\]
The second bound multiplies the later row by \((n+a)/(n+1)\).
Solving these two real inequalities gives
\(|M|\le1.2\eta/\sin\theta\). But \(n^2\eta<0.06\) at \(n=40\)
and decreases thereafter, while \(\sin\theta>0.95/n^2\).
This would imply \(|M|<0.08\).
On \(1\le u\le1.1\) the three factor moduli
\(|1-u\zeta^2|,\ |1+\lambda u\zeta|,\ |H(u\zeta)|\)
are bounded by \(1,2,2\), respectively, using
\(0.1+2\sin\theta<1\) and \(U_2(1.1h)\le(1-1.1h/3)^{-1}\).
Thus \(W\ge(1-1.1^{-n})/4\) by (6), contradicting
\(|M|\ge W/\sqrt2\). This finishes the proof on the independent
rectangle for \(n\ge40\).

## The initial Gamma rows

For \(3\le n<40,\ m=n+1\), the [integer checker](check_three.py)
computes the resultant \(C(a)\) of \(P_n(a,a,x)\) and \(P_m(a,a,x)\)
in \(x\). Its recurrence is the [width-three specialization](../../../phase-nine/ordered/finite-width-recurrence.md)
with \(\beta=1/a,\ t=6x/a^2\), multiplied by \(a^m\) in the step from
row \(m\) to row \(m+1\). This polynomial identity extends to \(a=0\).
Write \(d=\lfloor n/3\rfloor,\ e=\lfloor m/3\rfloor\).
Then
\[
       \deg C\le D=e(n-1)+d(m-1)-2de .
\]
Indeed \(\deg_a [x^k]P_n(a,a,x)\le n-1-2k\) follows directly from
the partition weights after scaling. Each nonzero Sylvester determinant
term uses \(e\) coefficients of the first polynomial and \(d\) of
the second, with total mark index \(de\) by the sum of column indices.
As in the [cutoff-two argument](two.md), integer evaluation at
\(0,\ldots,D\) and polynomial interpolation give a positive multiple
of \(C\). The [exact replay](../verification/three-window.log) verifies that
the coefficients through degree \(D\) of the corresponding multiple
of \((1+u)^D C(u/(1+u))\) have one strict sign for each pair.
This excludes every common root on \(0<a\le1\), including \(a=1\)
by the leading coefficient. The remaining pairs involve only constants
and at most a linear row. The first-contact argument proves the stated
all-order conclusion on the diagonal.
