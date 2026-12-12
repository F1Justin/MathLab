# Which root minimizes the margin at thresholds four and higher?

Assume \(p=j-1\ge3\) and fixed positive \(a_1,\ldots,a_p\).
Use the notation of [the two-term formula](ordinary-margin-second.md),
including
\[
 A(z)=\sum_{k=1}^p a_k z^k/k!,\quad B(z)=\sum_{k>p}z^k/k!,\quad
 C_n(t)=[z^n]e^{A(z)+tB(z)},\quad D=z\,d/dz,\quad DA(a)=n .
\]
Write \(x_{n,i}\) for the \(i\)-th smallest root magnitude of \(C_n\).
For \(C_n(-x)=0\), define
\[
 P_h(x)=\frac{C_{n-h}(-x)}{x\dot C_n(-x)},\qquad
 \mathcal M_n(x)=-(n+1)P_{-1}(x).
\]
A dot differentiates in \(t\). The [first margin estimate](ordinary-root-margin.md)
and the two-term formula supply the large-order root and saddle
estimates used below. Define the real fold, its curvature scale
for the short polynomial, and the common reference value by
\[
 \begin{gathered}
 X(R)=\frac{D^2A(R)}{D^2B(R)},\quad
 N(R)=DA(R)-X(R)DB(R),\quad
 N(R_f)=n,\quad x_f=X(R_f),\\
 U_f=D^2A(R_f)/R_f^2,\quad
 H_f=R_f U_f^{1/3},\qquad
 m_f=\frac{n+1}{n+1+R_f^2 A''(R_f)} .
 \end{gathered}                                                     \tag{1}
\]
The fold is unique since \(X'<0\) by the separated supports and
\(N'=-X'DB>0\), with \(N(0+)=0,\ N(+\infty)=+\infty\).
Let \(-\alpha_1>-\alpha_2>\cdots\) be the negative zeros of
\[
           \mathcal J(v)=\int_{\mathbb R+i}e^{i(vw+w^3/6)}\,dw .
\]
Thus \(\alpha_i>0\) and the normalization is
\(\mathcal J''(v)=2v\mathcal J(v)\).

For unit weights the local Airy limit, spacing and fixed row
displacements already appear in
[the classification paper, Appendix A.2](https://hexagonmath.org/pdf/2611.01129v4#page=15).
The [earlier threshold-four version](https://hexagonmath.org/pdf/2611.01129v2#page=17)
also gives the first-order margin there. We use the fold with
general fixed short weights and retain the rank-dependent term
after subtracting the exact \(m_f\). This allows comparison
with all other ranks and row distances of order \(H_f\).

**Theorem.** For each fixed rank \(i\),
\[
 \begin{aligned}
 U_f^{2/3}\log(x_{n,i}/x_f)&\longrightarrow \alpha_i,\\
 a U_f^{2/3}\big(\mathcal M_n(x_{n,i})-m_f\big)
        &\longrightarrow \frac{2(p-1)}{3p}\,\alpha_i.            \tag{2}
 \end{aligned}
\]
The second expression tends to \(+\infty\) along every sequence
of ranks tending to infinity. Consequently \(x_{n,1}\) is the
unique minimizer for all sufficiently large \(n\). More generally,
for every fixed \(k\) the first \(k\) smallest margins are then
attained at \(x_{n,1},\ldots,x_{n,k}\) in this order. For ordinary weights, (5) below shows
\(m_f=1/p-(p-1)^2/(p^2a)+O(a^{-2})\).
Thus for any fixed \(k\) all of the first \(k\) roots eventually
violate the [corrected left comparison](corrected-first.md).

At each fixed rank, for nonzero integers \(h\) with \(h/H_f\to\ell\)
finite,
\[
 \boxed{\displaystyle
 \frac{U_f P_h(x_{n,i})}{h R_f^{h-1}}
       \longrightarrow
 \frac{\mathcal J(\ell-\alpha_i)}
      {\ell\,\mathcal J'(-\alpha_i)} ,}                            \tag{3}
\]
where the right side is 1 at zero. The first positive distance
\(d\) with \(P_{-d}(x_{n,i})/(-d)\le0\) is asymptotic to
\((\alpha_{i+1}-\alpha_i)H_f\). For the backward direction \(P_d/d\)
the corresponding distance is asymptotic to
\((\alpha_i-\alpha_{i-1})H_f\) when \(i\ge2\). At \(i=1\)
the backward sign holds at every \(1\le d\le n\) eventually.
These are tests at an individual root.

The same-row gap and displacement between rows satisfy
\[
 \begin{aligned}
 \log\frac{x_{n,i+1}}{x_{n,i}}
      &\sim (\alpha_{i+1}-\alpha_i)U_f^{-2/3},\\
 \log\frac{x_{n-h,i}}{x_{n,i}}
      &\sim \frac{h}{R_f U_f}\qquad(0<|h|=o(n)).                 \tag{4}
 \end{aligned}
\]
In particular \(H_f\) is the order of the number of rows needed
to move one gap near the right endpoint.

## The fold and the common reference value

Write \(g=DA\), and put \(e=(p-1)a_{p-1}/a_p\),
\(f=(p-1)(p-2)a_{p-2}/a_p\). Then
\[
 \begin{aligned}
 R_f&=a+1+\frac{p-3}{2a}+O(a^{-2}),\\
 m_f&=\frac1p-\frac{p(p-1)-e}{p^2a}
       +\frac{p^2(p-1)-(p-1)e^2+2pf}{p^3a^2}+O(a^{-3}).         \tag{5}
 \end{aligned}
\]
Indeed the previous fold construction gives \(R_f=a+1+o(1)\).
At \(R\) near \(a+1\),
\(R\,DB(R)/D^2B(R)=1-1/R+O(R^{-2})\). Thus at \(R=R_f\),
\[
         g(R)-g(a)=g'(R)(1-1/R+O(R^{-2})).
\]
Expanding at \(a\) and using
\(g''(a)/g'(a)=(p-1)/a+O(a^{-2})\) gives the first line.
Next \(g(R)=a_p R^p(1+e/R+f/R^2+O(R^{-3}))/(p-1)!\), and
\(R^2 A''(R)=R g'(R)-g(R)\). At \(R_f\) this gives
\[
 \frac{R_f^2 A''(R_f)}{n}
 =p-1+\frac{p(p-1)-e}{a}
       +\frac{p(p-1)(p-2)-2(p-1)e+e^2-2f}{a^2}+O(a^{-3}).
\]
Since \(1/n=O(a^{-3})\), inversion gives (5).
Formula (2) uses the exact \(m_f\) of (1). The rank-dependent
term has order \(a^{-(2p-1)/3}\), which for large \(p\) can be
smaller than the error in the displayed expansion of \(m_f\).
Replacing \(m_f\) by
\((n+1)/(n+1+R_f^2 A''(R_f)-x_f R_f^{p+1}/(p-1)!)\)
changes it by \(O(a^p e^{-a})\), negligible at this scale.

## The fixed contour and the first roots

Write \(F_x=A-xB\). For \(v\in\mathbb C\) set
\[
 x(v)=x_f-\frac{vU_f^{1/3}}{B'(R_f)},\qquad
 K_n(v)=2\pi R_f U_f^{1/3} R_f^n e^{-F_{x(v)}(R_f)},\qquad
 L_{n,h}(v)=K_n(v)R_f^{-h} C_{n-h}(-x(v)).
\]
For \(h/H_f=\ell_n\to\ell\) finite the following limits hold
locally uniformly in complex \(v\):
\[
 \begin{aligned}
 L_{n,h}(v)&\longrightarrow\mathcal J(v+\ell),\\
 \frac{L_{n,h}(v)-L_{n,0}(v)}{\ell_n}
    &\longrightarrow
       \frac{\mathcal J(v+\ell)-\mathcal J(v)}{\ell}
                       \qquad(h\ne0),                           \tag{6}
 \end{aligned}
\]
using the derivative at \(\ell=0\). For the first line with
\(h=0\), this is the translated cubic integral (12) of
[the two-term proof](ordinary-margin-second.md#the-outermost-radius).
Here are the additional uniformity details. Use the same circle
of radius \(R_f\) and the variable \(u=R_f\theta\). The dependence
of the centered exponent on \(v\) adds exactly
\[
 v\frac{U_f^{1/3}}{B'(R_f)}
        \big(B(R_f e^{iu/R_f})-B(R_f)\big).
\]
On a fixed small complex disk this is \(O(U_f^{1/3}|u|)\)
for \(v\) in a compact set. The same term is \(O(U_f^{1/3})\)
on the whole real circle. The loss \(\gg U_f\) on separated
arcs and connectors persists. On the translated local path
\(w=U_f^{1/3}u\in\mathbb R+i\), one has a bound
\(C\exp(C|w|-\eta|\Re w|^2)\) by the cubic contour estimate.
The extra multiplier for the first line of (6) is \(e^{i\ell_n w}\).
For the second it is \((e^{i\ell_n w}-1)/\ell_n\), bounded by
\(C|w|\) throughout the deformed contour since
\(0\le\Im w\le1\). On the separated arcs this costs at most a
polynomial factor in \(U_f\). This proves (6) by dominated
convergence and also gives convergence of derivatives in \(v\).

The real function \(\mathcal J\) is nontrivial by Fourier
uniqueness. It tends to zero as \(v\to+\infty\) on the real axis
by the displayed contour. The equation \(\mathcal J''=2v\mathcal J\)
shows its real zeros are simple and none are nonnegative. Indeed
a zero with positive derivative there forces subsequent positive
growth by convexity, and one with negative derivative is treated
by changing sign. There are infinitely many negative zeros, since
an eventual positive choice \(Y(s)=\pm\mathcal J(-s)\) would obey
\(Y''=-2sY<0\), impossible by integration.

We verify that the zeros obtained from (6) start at rank one.
For any old root with \(x\le(1+o(1))x_f\), its positive saddle
\(r\) satisfies
\(n-DA(r)=xDB(r)=O(n/a)\), whence \(r=a+O(1)\).
By the radius comparison its negative-mark radius is also
\(R=a+O(1)\). Along any subsequence with \(R-a\to s\) and
\(x/x_f\to z\le1\), one has \(\Lambda/U\to z e^{s-1}\), where
\(U=D^2 A(R)/R^2\) and \(\Lambda=xe^R\). The previous
[outermost-radius argument](ordinary-margin-second.md#the-outermost-radius)
gives \(s\le1\) and \(z e^{s-1}\ge1\). Thus
\(z=1,\ R-a\to1\), and at the first negative-mark saddle
\(Re^{iq}\) we have \(y=Rq\to0\).

In this regime the saddle at a zero must be nonreal eventually.
Otherwise it is the smaller real branch, of normalized curvature
\(K=D^2 F_x(R)/R^2\ge0\), with \(\Lambda/U\to1\).
If \(K/U^{2/3}\to\infty\) the [real Gaussian estimate](ordinary-contact.md#local-integrals-and-the-fold)
excludes the zero. If \(K/U^{2/3}\to B_*\ge0\) is finite, the
translated limiting integral is
\[
 \int_{\mathbb R+i} e^{-B_* w^2/2+iw^3/6}\,dw
       =e^{B_*^3/3}\mathcal J(B_*^2/2)\ne0.
\]
For the equality substitute \(w=v-iB_*\) and move the horizontal
line back to height 1, with Gaussian decay at both ends.
In particular \(x\le x_f\) is excluded. Indeed \(X(R_0)=x\)
would imply \(R_0\ge R_f\), so \(N(R_0)\ge n\) and the first
saddle would be on the smaller real branch, including the fold.
On the nonreal branch \(D^2 A(R)/D^2B(R)<x\). For a more precise
comparison with \(x_f\), we now compute the local saddle geometry.

## The nonreal branch near the fold

For any old roots with \(R=a+1+o(1)\), the preceding saddle analysis
gives \(\Lambda/U\to1,\ y\to0\), and the same real-branch exclusion
applies. At \(y>0\), Taylor expansion of the imaginary part of
\(DF_x(Re^{iy/R})=n\), divided by \(y/R\), gives
\[
 x=X(R)\big(1+\beta_R y^2+O(y^4)\big),\qquad
 \beta_R=\frac{D^4B(R)/D^2B(R)-D^4 A(R)/D^2 A(R)}{6R^2}
       \longrightarrow \frac16.
\]
The bounds for the remainder follow from \(D^kB(R)\sim R^k e^R\)
and \(D^k A(R)=O(R^2 U)\) for fixed \(k\), using the Taylor
bounds for the sines on the real circle. The real part gives
\[
 n=N(R)+y^2\left(
 \frac{X(R)D^3 B(R)-D^3 A(R)}{2R^2}
       -\beta_R X(R)DB(R)\right)+O(RU y^4).
\]
The coefficient of \(y^2\) is asymptotic to \(RU/3\).
Furthermore \((\log X)'(R)=-1+o(1)\) and \(N'(R)\sim RU\).
The same derivative estimates hold between \(R\) and \(R_f\).
It follows that
\[
                   R_f-R\sim y^2/3,\qquad
                   x/x_f-1\sim y^2/2 .                          \tag{7}
\]
In particular the putative sequence \(x\le x_f\) is impossible.
Hence (6) with \(h=0\) captures all first fixed ranks by local
uniform convergence and simplicity, without extra roots to the
right. Since \(x_f B'(R_f)\sim U_f\), it proves the first line
of (2). It also shows that any roots with
\(U_f^{2/3}(x/x_f-1)\) bounded have bounded rank.

## Cancellation of the quadratic multiplier

The estimate needed to separate fixed ranks is stronger than
\(\tau=1+o(1/R)\) in the [quadratic multiplier argument](ordinary-margin-second.md#one-more-term-in-the-multiplier).
For all roots with \(R=a+1+o(1)\) we prove
\[
                          \tau=1+o(y^2/R).                      \tag{8}
\]
Keep the notation of that argument. In particular, on
\(z=Re^{iu/R}\) put
\[
 \begin{gathered}
 \phi(u)=F_x(z)-F_x(R)-inu/R,\qquad
 \langle G\rangle=\int_{-\pi R}^{\pi R}G(u)e^{\phi(u)}\,du,\\
 J(z)=A'(z)-xz^p/p!-(n+1)/z,\quad
 G_J=\frac{J(z)-J(R)}{J'(R)},\quad
 G_{-1}=R(1-e^{-iu/R}),\\
 H=R(G_{-1}-G_J),\qquad
 R(\tau-1)=\frac{\langle H\rangle}{\langle G_J\rangle}.
 \end{gathered}
\]
Locally \(H=\kappa_R u^2+O(|u|^3/R)\) for bounded real
\(\kappa_R\), and \(G_J=iu+O(u^2)\). The exponent has the
[fold expansion](ordinary-contact.md#local-integrals-and-the-fold)
\[
 \phi=iA_1u-Ku^2/2+iC_3u^3/6-C_4u^4/24+O(U|u|^5),
 \qquad C_3\sim C_4\sim U ,
\]
with differentiated remainder bounds. Since \(\phi'(y)=0\)
and \(y>0\),
\[
             A_1=-C_3 y^2/2+O(U y^4),\qquad
             K=-C_4 y^2/6+O(U y^4).                              \tag{9}
\]

We first establish the estimates
\[
 \frac{\langle iu\rangle}{\langle G_J\rangle}=1+o(1),
 \qquad
 \frac{\langle iu^3\rangle}{\langle G_J\rangle}
                 = y^2+o(y^2).                                  \tag{10}
\]
In either case below, a local analytic remainder bounded by
\(C|u|^k\), \(1\le k\le4\), contributes \(O(y^{k-1})\) after
division by \(\langle G_J\rangle\), provided the multiplier on
the separated arcs is polynomially bounded in \(U\). This
condition holds throughout, since \(U\asymp R^{p-2}\),
\(n\asymp R^p\) and \(\Lambda\sim U\).

* Suppose \(Uy^3\) is bounded. Set \(\epsilon=U^{-1/3}\)
  and pass to \(y/\epsilon\to l\ge0\). On the translated path
  \(u=\epsilon w\) the limiting parameter is
  \(v=\lim A_1\epsilon=-l^2/2\), with \(K\epsilon^2\to0\).
  Hence \(\mathcal J(v)=0\), so \(l>0\).
  The common Gaussian majorant on this path is integrable with
  any fixed polynomial factor. The denominator divided by
  \(\epsilon^2\) tends to \(\mathcal J'(v)\ne0\), and a remainder
  of order \(k\) contributes \(O(\epsilon^{k+1})\) before division.
  For the cubic numerator the limit after division by
  \(\epsilon^4\) is \(-\mathcal J'''(v)\). At this zero
  \(-\mathcal J'''(v)/\mathcal J'(v)=-2v=l^2\), by the
  differential equation. This proves (10) in this case.
* Suppose \(Uy^3\to\infty\). Use the two tilted paths of the fold
  proof at width \((Uy)^{-1/2}=o(y)\). On the upper path,
  \(G_J/y,iu/y,iu^3/y^3\) all tend to \(i\) on bounded scaled
  intervals and are dominated by a fixed polynomial in the
  scaled distance against the Gaussian bound. A local remainder
  of order \(k\) divided by \(y^k\) has the same domination.
  If \(Z\) is the upper leading complex amplitude without a
  multiplier, \(\langle1\rangle=0\) gives
  \(\Re Z=o(|Z|)\). Thus the denominator has modulus asymptotic to
  \(2y|Z|\), and both estimates in (10) follow from the conjugate
  contributions. The separated arcs remain negligible even
  after division by \(y^k\), since \(y\gg U^{-1/3}\).

Now use the exact integral identity
\(\langle-i\phi'\rangle=0\), because \(e^\phi\) takes equal
values at the endpoints for integer \(n\). Locally,
\[
    -i\phi'= A_1+iKu+C_3u^2/2+iC_4u^3/6+O(U |u|^4).
\]
The constant drops out by \(\langle1\rangle=0\).
The local Taylor remainder and (10) give
\[
 \frac{C_3}{2}\frac{\langle u^2\rangle}{\langle G_J\rangle}
   =-K(1+o(1))-\frac{C_4}{6}(y^2+o(y^2))+O(U y^3)
   =o(U y^2)
\]
by (9). The remainder is harmless also on the separated arcs,
where \(|\phi'|=O(RU)\) directly from its definition. Thus
\(\langle u^2\rangle/\langle G_J\rangle=o(y^2)\). The cubic error
in \(H\) contributes \(O(y^2/R)\), proving (8).

## Resolving the minimum

The exact identity from the quadratic multiplier proof is
\[
 \mathcal M_n(x)
  =\frac{(n+1)\tau}{n+1+R^2 A''(R)-x R^{p+1}/(p-1)!}.
\]
For \(R=a+1+o(1)\) the deleted exponential term after division by
\(n\) is \(O(a^p e^{-a})\). This is \(o(y^2/a)\), since the
two cases of (10) give \(y\gg U^{-1/3}\).
Near \(R_f\) the derivative in \(R\) of
\((n+1)/(n+1+R^2 A''(R))\) is asymptotic to
\(-(p-1)/(pa)\). Therefore (7) and (8) give
\[
            \mathcal M_n(x)-m_f
                    \sim\frac{p-1}{3pa}\,y^2.                   \tag{11}
\]
Every root of fixed rank satisfies \(R=a+1+o(1)\) by the first
line of (2) and the argument following (6). Substitution into
(11) proves the second line of (2).

Conversely, take a sequence on which
\(aU_f^{2/3}(\mathcal M_n(x)-m_f)\) is bounded above. Its leading
margin tends to \(1/p\) by the first margin bound, so \(R\to\infty\).
By (10) of [the two-term proof](ordinary-margin-second.md#thresholds-four-and-higher)
we have \(R/a\to1\) and
\(\mathcal M_n(x)=(n+1)/(n+1+R^2A''(R))+o(1/a)\).
The derivative comparison just used holds throughout \(R/a\to1\).
The upper bound on the scaled difference therefore forces
\(R\ge R_f-o(1)\). Since every root has \(R\le a+1+o(1)\),
we get \(R=a+1+o(1)\). Now (11) gives \(y=O(U_f^{-1/3})\)
and (7) puts the root in a bounded interval of the scaled
variable in (6). Its rank is bounded. This proves divergence
for every sequence of unboundedly increasing ranks and, by the
strictly increasing limits in (2), the assertions on the first
\(k\) margins.

## Row distances and displacement

Write \(v_i=(x_f-x_{n,i})B'(R_f)/U_f^{1/3}\to-\alpha_i\).
Differentiating at \(L_{n,0}(v_i)=0\) gives
\[
 L_{n,0}'(v_i)=K_n(v_i)\frac{U_f^{1/3}}{B'(R_f)}
                              \dot C_n(-x_{n,i}).
\]
Thus
\[
 \frac{U_f P_h(x_{n,i})}{h R_f^{h-1}}=
  \frac{U_f}{x_{n,i} B'(R_f)}
      \frac{L_{n,h}(v_i)-L_{n,0}(v_i)}
           {\ell_n L_{n,0}'(v_i)} .
\]
The first factor tends to 1, so (6) proves (3). Between the
simple zeros of \(\mathcal J\) the sign is constant. Formula (3)
is positive from \(\ell=0\) to the first zero in each direction
and negative just beyond it. This gives a lower bound on the
first failing distance by subsequence extraction on compact
subintervals before the crossing, and an upper bound by taking
integers with scaled distance just beyond it. This proves the
distance claims, including the absence of a positive-direction
crossing at \(i=1\) on bounded scales. In fact, for sufficiently
large \(m\) the previous interlacing theorem gives
\(x_{m+1,1}<x_{m,1}\). Thus \(C_{n-d}(-x_{n,1})>0\) whenever
\(n-d\) is in this range. The finitely many earlier rows have
positive constant term and \(x_{n,1}\to0\), so the same sign
holds for all \(1\le d\le n\) eventually.

The first line of (4) follows from (2). For the single-row shift
\(h=1\), let \(u_i\) be the scaled coordinate of \(x_{n-1,i}\)
in the \(n\)-th parametrization. We have \(u_i\to-\alpha_i\).
Indeed the change in \(R_f\) from order \(n\) to \(n-1\) is
\(O(1/(R_f U_f))\) by \(N'(R)\sim RU\), so \(U_f\) changes by
a relative \(o(1)\). Moreover, viewing the fold as a function
of the real index,
\[
             \frac{d\log x_f}{dn}
                 =-\frac1{x_f DB(R_f)}
                   \sim-\frac1{R_f U_f}.
\]
This change in \(\log x_f\) is \(o(U_f^{-2/3})\). Applying (2)
at row \(n-1\) gives the asserted convergence of \(u_i\).
Now \(L_{n,1}(u_i)=0\), while (6) gives
\(L_{n,1}(v_i)\sim H_f^{-1}\mathcal J'(-\alpha_i)\).
The derivative of \(L_{n,1}\) tends uniformly to
\(\mathcal J'(-\alpha_i)\ne0\) between \(u_i,v_i\). Hence
\(u_i-v_i\sim-1/H_f\), which yields
\(\log(x_{n-1,i}/x_{n,i})\sim1/(R_f U_f)\).
Summing the single-row comparisons proves the second line of (4)
for either sign of \(h\), since \(R_f U_f\) varies by a relative
\(o(1)\) on every interval of \(o(n)\) consecutive orders.
