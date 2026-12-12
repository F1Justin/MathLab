# The sharp forward margin at all ordinary roots

Fix \(j\ge3\), let \(p=j-1\), and write
\[
 A(z)=\sum_{k=1}^{p} a_k z^k/k!,\qquad
 B(z)=\sum_{k\ge j}z^k/k!,\qquad
 C_n(t)=[z^n]e^{A(z)+tB(z)},\qquad D=z\,d/dz.
\]
Allow \(a_1=c\ge c_0>0\) without an upper bound and the remaining
weights in a compact subset of \((0,\infty)^{p-1}\).
A dot denotes differentiation in \(t\).
The uniform theorems at [threshold three](ordinary-three.md) and
[thresholds four and higher](ordinary-contact.md) give simple
negative roots and strict interlacing at distances \(1,\ldots,j\)
for all sufficiently large orders. We use their saddle estimates
to quantify the separation at each old root.

For \(C_n(-x)=0\) define
\[
 P_h(x)=\frac{C_{n-h}(-x)}{x\dot C_n(-x)},\qquad
 \mathcal M_n(x)=-(n+1)P_{-1}(x).
\]
For \(1\le h\le p\), \(P_h/h!\) is the derivative of \(\log x\)
in the weight \(a_h\), by implicit differentiation. Let \(r,a>0\)
be determined by
\[
 DA(r)+x DB(r)=n,\qquad DA(a)=n,\qquad
 M_+=\frac{D^2A(r)}{r^2}+\frac{xe^r}{r}.
\]
Both radius equations use nonnegative coefficients. In particular
\(r\le a\).

**Theorem.** As \(n\to\infty\), uniformly over all permitted
weights and roots,
\[
 \boxed{\displaystyle
 P_h(x)=\frac{h r^{h-1}}{M_+}+o(1)
                  \qquad (1\le h\le p-1).}                       \tag{1}
\]
For \(1\le h<p-1\) these quantities tend uniformly to zero.
Along every sequence with \(r\to\infty\) there is the relative
formula
\[
 \boxed{\displaystyle
 P_h(x)=\frac{h r^{h-1}}{M_+}(1+o(1))
       \qquad (h\in\mathbb Z\setminus\{0\},\ |h|=o(r)).}          \tag{2}
\]
In particular, at those roots
\[
               \mathcal M_n(x)=\frac{n}{r^2 M_+}+o(1).           \tag{3}
\]
For bounded \(r\), one has \(P_h=o(1)\) for every \(1\le h\le j\)
and \(\mathcal M_n(x)\ge 1-o(1)\).

In the full range of \(c\),
\[
 \boxed{\displaystyle
 \mathcal M_n(x)\ge\frac{n}{D^2 A(a)}-o(1)
                    \ge\frac1{j-1}-o(1).}                        \tag{4}
\]
If \(c=o(n)\), let \(x_{\min}\) denote the smallest old root
magnitude. Then
\[
 \begin{aligned}
 \min_{C_n(-x)=0}\mathcal M_n(x)
    &=\mathcal M_n(x_{\min})+o(1)
      =\frac{n}{D^2 A(a)}+o(1),\\
 \max_{C_n(-x)=0}\frac{a_pP_{p-1}(x)}{(p-1)!}
    &=\frac{a_pP_{p-1}(x_{\min})}{(p-1)!}+o(1)
      =1-\frac{n}{D^2 A(a)}+o(1).                               \tag{5}
 \end{aligned}
\]
For fixed short weights the two extrema tend respectively to
\(1/(j-1)\) and \(1-1/(j-1)\). These are asymptotic extrema.
The argument does not order the margins exactly at finite \(n\).

For the ordinary weights, in the notation of
[Alexandersson's root-sign question](https://github.com/PerAlexandersson/RealRooted/issues/1773),
\(P_n=n!C_n\) and \(G(\rho)/(-\rho P'_n(\rho))=1-\mathcal M_n(-\rho)\)
at an old root \(\rho<0\). Thus the maximum of that ratio is
\(1-1/(j-1)+o(1)\). The question and the weight interpretation
precede this calculation. For ordinary \(j=3\),
[the discussion of A355144](https://github.com/PerAlexandersson/RealRooted/issues/601)
reports a manuscript communicated by Stephan Pfannerer proposing
the stronger one-sided inequality with a gap of order \(n^{-1/2}\)
below \(1/2\) for the ratio. The subsequent splitness result uses
a different bound. We use neither claim here.

**A sharp range of row distances at a single root.** For every
\(0<\delta<1\), along sequences with \(r\to\infty\), eventually
\[
           P_h(x)/h>0\qquad (0<|h|\le(1-\delta)r).              \tag{5a}
\]
Both directions are included. The constant 1 is sharp. For fixed
weights and \(0<A_0<B_0<\infty\),
\[
 \#\{x\in[A_0,B_0]: C_n(-x)=0\}
       \sim\frac{n}{(\log n)^2}\log(B_0/A_0).                    \tag{5b}
\]
At any such roots the sign reverses when \(|h|/r\) tends to a
number strictly between 1 and 2. The range in (5a) depends on the
chosen root. It does not give whole-row interlacing at those
distances. No uniform sign at \(|h|/r\to1\) is asserted.

## Comparing the two radii

Set \(F=A-xB\). Use the [first negative-mark saddle](ordinary-contact.md#the-first-saddle)
\(z_*=Re^{iq}\) satisfying \(DF(z_*)=n\), including the smaller
real branch if present. The same construction at \(j=3\) is given
in [the threshold-three proof](ordinary-three.md).
The triangle inequality gives \(r\le R\). Write
\[
 U=D^2 A(R)/R^2,\qquad \Lambda=xe^R,\qquad
 M=U+\Lambda/R .
\]
Suppose \(R\to\infty\). Then \(y=Rq\le\pi+o(1)\), and
\(U\asymp c/R+R^{p-2}\). We claim
\[
           R-r=O(1),\qquad M_+\sim M,\qquad
 J'(R)\sim M,\qquad J(z)=A'(z)-xz^p/p!-(n+1)/z.                 \tag{6}
\]
Here and below the prime on a function of \(z\) is its ordinary
derivative. The large-radius estimates used next are those for
[the general short polynomial](ordinary-contact.md#large-radii)
and [the quadratic short polynomial](ordinary-three.md#proof).

If \(\Lambda=O(U)\), then \(n=DA(R)+O(RU)\), since
\(|DA(z_*)-DA(R)|\le qD^2A(R)\) and
\(x|DB(z_*)|\le R\Lambda\). At \(R-K\) for fixed \(K>0\),
the positive saddle equation has left side
\[
          DA(R)-KRU(1+o(1))+O(R\Lambda e^{-K}).
\]
Taking \(K\) large gives \(r\ge R-K\). Thus \(M_+\sim U\) and
\(M\sim U\). If \(\Lambda/U\to\infty\), the saddle estimates give
\(y\to\pi\), so \(e^{z_*-R}\to-1\) and
\[
                  n=DA(R)+R\Lambda(1+o(1)).
\]
For every fixed \(K>0\) the left side at \(R-K\) is now smaller
than \(n\), since the exponential term there is at most
\(R\Lambda e^{-K}\). Hence \(R-r=o(1)\) and \(M_+\sim M\).
In both cases
\[
 J'(R)= A''(R)-xR^{p-1}/(p-1)!+(n+1)/R^2\sim M.
\]
Indeed \(A''(R)+DA(R)/R^2=U\), the negative term is
\(o(\Lambda/R)\), and the error from the first estimate of \(n\)
is \(O(U/R)\) after division by \(R^2\).
Subsequence extraction gives (6) without a restriction on
\(\Lambda/U\). In particular divergence of either radius implies
divergence of the other, and boundedness of either implies
boundedness of the other.

## A common multiplier at a zero

Write \(\Phi(g)=[z^n]g(z)e^{F(z)}\) for Laurent polynomials or
the analytic functions below. Since \(B'=B+z^p/p!\),
coefficient differentiation gives the exact identity
\[
                 \Phi(J)=x\Phi(B)=x\dot C_n(-x).                 \tag{7}
\]
On the large circle put \(z=Re^{iu/R}\) and
\(\phi(u)=F(z)-F(R)-inu/R\). We record precisely the consequence
of the two contact proofs that we use. There cannot be a sequence
\(n,R\to\infty\) for which both integrals
\[
       \int_{-\pi R}^{\pi R} e^{\phi(u)}(1,G(u))\,du              \tag{8}
\]
vanish if the varying analytic multiplier satisfies
\[
 \begin{gathered}
 G(-\bar u)=\overline{G(u)},\qquad G(0)=0,\qquad G'(0)=i,\\
 G(u)\longrightarrow iu\ \text{locally uniformly on complex disks},
 \qquad |G(u)|\le C|u|\quad (u\in[-\pi R,\pi R]).
 \end{gathered}                                                     \tag{9}
\]
Here the derivative in (9) is in \(u\). For clarity, the dependence
of the previous proofs on the multiplier is as follows.

* For \(M\to\infty\) with \(\Lambda/U\) bounded the parameter in
  [the local integral proof](ordinary-contact.md#local-integrals-and-the-fold)
  is \(T=U\). If \(\Lambda/U\to\infty\), it is \(T=\Lambda\)
  and the limiting upper peak is at \(\pi\). At a separated pair
  \(y\to y_0>0\), the upper integrals to leading order are \(Z\)
  and \(iy_0 Z\) with errors \(o(|Z|)\) and \(Z\ne0\). The lower
  integrals are their conjugates. This uses (9) and bounded local
  derivatives by Cauchy's estimate. A lone nondegenerate real peak
  gives a nonzero first integral. The bounds for separated arcs
  apply since \(U\gg R\) at \(j\ge4\) and \(|G|\le C\pi R\).
  For \(j=3\) use the integrated [tail bounds](ordinary-three.md#two-estimates-for-the-tails)
  with weight \(1+|u|\), including the peak widths when
  \(\Lambda/U\to\infty\).
* At the fold \(y\to0,\ \Lambda/U\to1,\ U\to\infty\), use the
  same local expansion and paths as in the local integral proof.
  A real saddle with curvature magnitude much larger than
  \(T^{2/3}\) gives a nonzero first integral. On the translated
  cubic scale \(\epsilon=T^{-1/3}\), the second multiplier is
  \(G(\epsilon w)/\epsilon=iw+O(\epsilon |w|^2)\) on the local
  path, by (9). The Gaussian domination on this path therefore
  gives the same two limits, a Fourier integral and its derivative,
  which cannot both vanish by the second-order differential equation
  there. On the tilted paths when \(y>0,\ Ty^3\to\infty\),
  \(\Im G(y)\sim y\) and the centered multiplier divided by
  \(\Im G(y)\) varies by \(O(|u-y|/y)\). At width \((Ty)^{-1/2}\)
  this is \(o(1)\) on bounded scaled intervals and is dominated
  by a constant times the scaled distance. The tail factors
  \(1/\epsilon\) and \(1/y\) are at most \(O(T^{1/3})\) in their
  respective cases. Thus the same conjugate-peak argument applies.
* Bounded \(M\) is possible only at \(j=3\). With \(\Lambda\)
  bounded, (9) gives the [deformed-exponential integral and its derivative](ordinary-three.md)
  by dominated convergence. With \(\Lambda\to\infty\), at every
  fixed odd peak \(u_k=(2k+1)\pi\) the multiplier tends to \(iu_k\)
  on its shrinking scale. The summable bound (7) in
  [the threshold-three proof](ordinary-three.md) with weight
  \(1+|u|\) gives the periodic Gaussian sum and its derivative.
  The simplicity arguments there exclude simultaneous vanishing
  in both limits.

The same reasoning works when the regimes hold after extraction
of subsequences. In particular it applies to real linear combinations
of finitely many multipliers satisfying (9) when the real coefficients
are bounded and sum to one.

For \(h\ne0,\ |h|=o(r)\) define
\[
 G_h(u)=\frac{z^h-R^h}{h R^{h-1}}
         =\frac R h(e^{ihu/R}-1),\qquad
 G_J(u)=\frac{J(z)-J(R)}{J'(R)} .
\]
The formula for \(G_h\) directly implies (9).
For \(G_J\), write \(J(z)=\sum b_k z^k\) as a Laurent polynomial.
The constant term disappears and
\[
 G_J(u)=\sum_{k\ne0}\frac{k b_k R^{k-1}}{J'(R)}G_k(u).
\]
These coefficients sum to one. Their absolute sum is
\(1+2xR^{p-1}/((p-1)!\,J'(R))=1+o(1)\), by (6), since
the sole negative derivative contribution is at \(k=p\).
Thus \(G_J\) satisfies (9) as well.

Use \(\Phi\) on these multipliers in the Laurent-polynomial sense.
At a zero of \(C_n\) we have \(\Phi(1)=0\), and
\(\Phi(G_J)\ne0\) by (6), (7) and simplicity. If
\(\tau=\Phi(G_h)/\Phi(G_J)\) stayed a distance at least
\(\delta>0\) from 1 on a subsequence, the real coefficients in
\[
                        G=\frac{G_h-\tau G_J}{1-\tau}
\]
would be bounded and sum to one. This \(G\) satisfies (9), yet
both integrals (8) vanish by coefficient extraction. Hence
\(\tau\to1\). The exact ratio is
\[
             \tau=\frac{J'(R)}{h R^{h-1}}\,P_h(x).
\]
By (6) and \(|h|=o(r)\), \((R/r)^{h-1}=1+o(1)\). This proves
(2). With \(h=-1\) it also gives (3), since
\[
 \frac{n}{r^2 M_+}=\frac{DA(r)+xr B'(r)}{D^2 A(r)+xr e^r}\le1.    \tag{10}
\]

## Row distances proportional to the radius

Allow \(0<|h|\le C R\), and as before write
\(\tau=J'(R)P_h(x)/(hR^{h-1})\). After extraction put
\(h/R\to\alpha\in\mathbb R\). The multiplier \(G_h\) tends locally
uniformly in complex \(u\) to
\[
       g_\alpha(u)=\frac{e^{i\alpha u}-1}{\alpha},
                       \qquad g_0(u)=iu .
\]
It still has the bound \(|u|\) on the integration interval and
the uniform expansion \(iu+O(u^2)\) near zero.

If \(M\to\infty\), then
\[
           \tau=\operatorname{sinc}(h q)+o(1),\qquad
           \operatorname{sinc}(v)=\frac{\sin v}{v},
              \quad\operatorname{sinc}(0)=1.                   \tag{10a}
\]
Indeed on a separated pair with \(y\to y_0>0\), the first integral
in (8) vanishes, so \(\Re Z=o(|Z|)\) and
\(|\Im Z|\sim |Z|\). The ratio of the two integrals with multipliers
\(G_h,G_J\) tends to
\(\Im g_\alpha(y_0)/y_0=\operatorname{sinc}(\alpha y_0)\).
The isolated nondegenerate real maximum is impossible at a root.
If \(y\to0\), the fold argument in the preceding section uses only
the local expansion \(iu+O(u^2)\), bounded local analytic derivatives,
reflection, and the global real-interval bound. These conditions
persist for the same affine combination used there if
\(|1-\tau|\ge\delta'>0\). This would contradict the fold exclusion,
so \(\tau\to1\).

For bounded \(M\) one has \(p=2\). In the notation of
[the quadratic proof](ordinary-three.md), put \(d=c+a_2 R-n/R\).
If \(\Lambda\) is bounded, extract limits
\(U\to U_*>0,\ \Lambda\to\lambda,\ d\to d_*\), and write
\[
    I(v)=\int_{\mathbb R}
     e^{ivu-U_*u^2/2-\lambda(e^{iu}-1)}\,du .
\]
The two limiting integrals for \(1,G_J\) are \(I(d_*)=0\)
and \(I'(d_*)\ne0\). For \(\alpha\ne0\) the numerator multiplier
instead gives the difference quotient, hence
\[
              \tau\longrightarrow
                 \frac{I(d_*+\alpha)}{\alpha I'(d_*)}.          \tag{10b}
\]
If \(\Lambda\to\infty\), extract \(M\to m>0\) and
\(d\bmod 2\to d_*\bmod 2\). Exactly the same limit holds with
\(I\) replaced by
\[
      T(v)=\sum_{k\in\mathbb Z} e^{-m u_k^2/2}e^{ivu_k},
                         \qquad u_k=(2k+1)\pi ,
\]
since \(g_\alpha(u_k)\) gives the difference quotient at each odd
peak and the tail bound is summable. In both formulas the limit
at \(\alpha=0\) is 1 by (2) and (6).

Distinct real zeros of \(I\) are more than one unit apart. In
fact its zeros are given by those of the deformed exponential
\(f(s)\) in the quadratic proof at
\(s=\lambda e^{-(v+1/2)/U_*}\), with
\(f'(s)=-f(Qs)\), \(Q=e^{-1/U_*}\). For two successive positive
zeros \(s_i<s_{i+1}\), Rolle gives a zero in
\((Q s_i,Q s_{i+1})\). For the first pair that zero must be
\(s_i\), and inductively the same holds since \(Q s_i>s_{i-1}\).
Thus \(Q s_{i+1}>s_i\). For \(T\), the zeros on the real axis
are exactly the half-integers. They are zeros by pairing \(k\)
with \(-1-k\), and the annulus argument of the quadratic proof
gives only one zero per period 1 up to the sign of \(T\).
Consequently both difference quotients are positive for
\(0<|\alpha|<1\). Since \(y\le\pi+o(1)\) and \(R/r\to1\),
(10a) and (10b) prove (5a).

To check sharpness take fixed weights. At \(x\) in any compact
subinterval of \((0,\infty)\), \(r\sim\log n\), so also
\(R\sim\log n,\ \Lambda/U\to\infty,\ M\to\infty\) and
\(Rq\to\pi\). Thus (10a) gives the strict sign reversal as claimed.
We prove that such roots exist after deriving (11).

## Bounded radii

Here is a direct version of the positive-mark argument for this
range. For \(1\le h\le j\) the old comparison
\(C_{n-h}\prec C_n\), meaning strict directed interlacing, holds
for all sufficiently large \(n\) by
the uniform theorems. Thus
\[
 Q_h(t)=\frac{C_{n-h}(t)}{C_n(t)}
       =q_h+\sum_i P_h(x_i)\frac{x_i}{t+x_i},\qquad
 q_h\ge0,\quad P_h(x_i)>0,\quad C_n(-x_i)=0.                    \tag{11}
\]
In particular \(P_h(x)\le2Q_h(x)\). Pass to limits of \(c/n,x/n\)
in \([0,\infty]\). They cannot both vanish when \(r\) is bounded.
If \(c/n\to\infty\), then \(Q_h(x)\le Q_h(0)\le(n/c)^h\) by
the insertion recurrence at zero.

Suppose \(c/n\to\gamma<\infty,\ x/n\to v<\infty\) with
\(\gamma+v>0\). For fixed \(w>0\), the positive saddle at \(xw\)
tends to \(s(w)>0\) satisfying
\[
               \gamma s(w)+vw s(w) B'(s(w))=1 .
\]
Then \(Q_h(xw)\to s(w)^h\). Indeed, at the positive saddle
\(\rho\), \(Q_h(xw)/\rho^h\) is the ratio of probabilities at
\(n-h,n\) for independent Poisson jumps of sizes \(k\) with
intensities \(\rho^k[z^k](A(z)+xw B(z))\). The mean is \(n\),
the variance is comparable to \(n\), and the third absolute jump
sum is \(O(n)\). The characteristic function has modulus at most
\(e^{-\eta n\theta^2}\) on \([-\pi,\pi]\) from jump 1 if
\(\gamma>0\), or the coprime jumps \(j,j+1\) otherwise.
Fourier inversion gives the same leading Gaussian at both points.

On compact subsets of the slit plane \(\mathbb C\setminus(-\infty,0]\),
(11) bounds \(|Q_h(xw)|\) by a constant times \(Q_h(x)\). Normal
convergence follows by the normal family theorem and uniqueness on
the positive axis. In particular \(s\) continues holomorphically
by the limit for \(h=1\), its equation persists there and the other
limits are \(s^h\). The summand at \(x_i=x\) in (11) gives
\[
       \limsup P_h(x)\le -\epsilon\Im(s(-1+i\epsilon)^h)
                         \qquad(\epsilon>0).                     \tag{12}
\]
For \(v=0\), \(s\) is constant. Otherwise, a positive left side
would force \(|s|\to\infty\) along \(w=-1+i\epsilon\) as
\(\epsilon\downarrow0\). But the equation gives
\[
            e^s=\sum_{l=0}^{p-1}\frac{s^l}{l!}
                 +\frac{1/s-\gamma}{vw}\sim\frac{s^{p-1}}{(p-1)!}.
\]
Thus \(\Re s=O(\log|s|)\), so \(\Im s\) tends continuously to one
of the two infinities, whereas \(e^{i\Im s}\) has a limit. This
is impossible. Finally if \(c/n\to\gamma<\infty\) and
\(x/n\to\infty\), bound \(Q_h(x)\) by \(Q_h(Kn)\) for fixed
\(K>0\) eventually. The preceding positive-saddle limit at mark
\(Kn\) tends to zero as \(K\to\infty\). This proves the bounded
radius assertion for the \(P_h\).

At every old root the exact insertion identity is
\[
    \mathcal M_n(x)
      =1+\frac{xP_p(x)}{p!}
          -\sum_{h=1}^{p-1}\frac{a_{h+1}P_h(x)}{h!}.              \tag{13}
\]
Consequently bounded radii give \(\mathcal M_n(x)\ge1-o(1)\).
For \(1\le h\le p-1\), \(h r^{h-1}/M_+\) is \(O(1/n)\) at
bounded radii by (10). At large radii it is \(O(r^{h-p+1})\)
by the size-\(p\) term of \(D^2 A\). Consequently (2) yields the
absolute formula (1), and the claimed vanishing for \(h<p-1\).

## Roots in each fixed interval of magnitudes

For fixed weights and each fixed positive mark \(w\), let
\(\rho_w\) solve \(DA(\rho_w)+w DB(\rho_w)=n\). We have
\(\rho_w\sim\log n\) and
\(\rho_w-\rho_1=-\log w+o(1)\), by
\(w\rho_w e^{\rho_w}\sim n\). We claim
\(Q_1(w)=\rho_w+o(1)\). In the positive Poisson representation
used above, write \(\rho=\rho_w\). The variance is
\(V\sim n\rho\), and the third absolute jump sum is \(O(n\rho^2)\).
On \(|\theta|\le1/\rho\), the full exponential part of the
logarithm of the characteristic function has loss
\[
 w e^\rho
   (1-e^{-\rho(1-\cos\theta)}\cos(\rho\sin\theta))
       \gg V\theta^2.
\]
Truncation costs \(O(\rho^p\theta^2)\) there. Beyond this interval
the same loss is at least a constant times \(e^\rho/\rho\) from
the real coordinate alone, and truncation costs \(O(\rho^p)\).
Fourier inversion therefore gives probability asymptotic to
\(1/\sqrt{2\pi V}\) at \(n\). In the difference between the
probabilities at \(n-1\) and \(n\), the multiplier
\(e^{i\theta}-1\) gives the bound \(O(1/V)\).
Thus \(Q_1(w)=\rho+O(\rho/\sqrt V)=\rho+o(1)\).

By (11), with \(y_i=1/(1+x_i)\) and
\(\nu_n=\sum_i P_1(x_i)y_i(1-y_i)\delta_{y_i}\),
\[
 (1-w)\int_0^1\frac{d\nu_n(y)}{1+(w-1)y}
     =Q_1(w)-Q_1(1)\longrightarrow-\log w .
\]
The positive measures have bounded mass by taking \(w=2\).
Lebesgue measure on \([0,1]\) has the displayed limiting transform,
and the Taylor series at 1 determines all moments, hence the
measure. Therefore \(\nu_n\) converges weakly to Lebesgue measure.
Uniformly on \(A_0\le x_i\le B_0\), (2) gives
\(P_1(x_i)\sim(\log n)^2/n\) since
\(r\sim\log n\), \(x_i r e^r\sim n\), and \(M_+\sim n/r^2\).
Integrate \(1/(y(1-y))\) against \(\nu_n\) on
\([1/(1+B_0),1/(1+A_0)]\). The limiting integral is
\(\log(B_0/A_0)\), proving (5b) and the existence assertion
used for sharpness of (5a).

## Lower bound and sharpness

For \(r\to\infty\) the right side of (10) is a weighted average of
\(DA(r)/D^2A(r)\) and \(B'(r)/e^r=1-o(1)\). The reciprocal
\(D^2A(r)/DA(r)\) is the mean of \(k\) with probabilities
proportional to \(k a_k r^k/k!\). Its derivative in \(\log r\)
is the variance, so \(r\le a\) gives
\[
       \frac{DA(r)}{D^2A(r)}\ge\frac{n}{D^2A(a)}\ge\frac1p.
\]
Combining (3) with the bounded-radius result proves (4).
Also at large radii, (2) gives
\(xP_p(x)=O(r^p e^{-r})=o(1)\), since \(M_+\ge xe^r/r\).
Thus (13) and (1) give
\[
          \frac{a_pP_{p-1}(x)}{(p-1)!}
             =1-\mathcal M_n(x)+o(1) \qquad(r\to\infty).          \tag{14}
\]
The left side vanishes at bounded radii.

Assume now \(c=o(n)\), or equivalently \(a\to\infty\). We show
\[
                     x_{\min}\le Cn e^{-a}.                     \tag{15}
\]
Let \(N_0\) be the sum of independent Poisson jumps of sizes
\(k\le p\) with intensities \(a_k a^k/k!\), mean \(n\) and
variance \(V=D^2A(a)\). Let \(H\) be independent with the law of
a Poisson variable of mean \(a\) conditioned to be at least \(j\).
Then
\[
      \frac{\dot C_n(0)}{C_n(0)}
         =B(a)\,\frac{\Pr(N_0+H=n)}{\Pr(N_0=n)} .
\]
We have \(V\asymp n\asymp ca+a^p\), so \(ca+a^{p-1}\) dominates
\(\log V\), and \(V\gg a^p\), and uniformly in integer \(l\)
\[
  \sqrt{2\pi V}\,\Pr(N_0=n-l)=e^{-l^2/(2V)}+o(1).
\]
Indeed on \(|\theta|\le\pi/p\) the characteristic function has
modulus at most \(e^{-\eta V\theta^2}\), and the third absolute
jump sum is at most \(pV\). Outside this arc the loss in the
logarithm of the modulus is at least
\(\eta(ca+a^{p-1})\) by the two highest coprime powers and the
linear term for \(p\ge3\), and just the linear term when \(p=2\).
These bounds give convergence in the absolute integral norm at
scale \(V^{-1/2}\), proving the uniform estimate. Since
\(\Pr(H\le2a)\to1\) and \(a^2/V=O(1)\), the probability ratio is
bounded below by a positive constant. Now \(B(a)\sim e^a\) and
\(\dot C_n(0)/C_n(0)=\sum_i 1/x_i\le \deg(C_n)/x_{\min}\), proving
(15).

For \(x=x_{\min}\), test the positive saddle equation at
\(a_0=a-2\log a\). The tail there satisfies
\(x DB(a_0)\le x a_0 e^{a_0}=O(n/a)\), while
\[
 DA(a)-DA(a_0)\ge n(1-a_0/a)=2n\log a/a.
\]
Hence \(a_0<r\le a\), so \(r/a\to1\), \(DA(r)\sim n\) and
\(D^2 A(r)\sim D^2 A(a)\) even for the varying weights. In
particular \(xr e^r\sim x DB(r)=o(n)\). Applying (3) proves the
first line of (5), by (4). The second line follows from (14) and
the bounded-radius vanishing. For fixed weights the top degree
dominates at \(a\to\infty\), giving the two claimed constants.

All asymptotic statements follow by the indicated subsequence
arguments for arbitrary choices of the row, weights and old root.
The sharp margin uses the uniform large-order contact estimates.
It gives no effective starting row for a finite induction.
