# The second term of the minimum forward margin

Use the notation and large-order interlacing theorems of
[the first margin estimate](ordinary-root-margin.md). Throughout
this note \(j\ge3\) and the positive short weights are fixed.
In particular \(p=j-1\),
\[
 A(z)=\sum_{k=1}^p a_k z^k/k!,\quad
 B(z)=\sum_{k>p}z^k/k!,\quad
 C_n(t)=[z^n]e^{A(z)+tB(z)},\quad D=z\,d/dz,\quad DA(a)=n .
\]
Let \(0<x_1<x_2<\cdots\) be the magnitudes of the roots of \(C_n\)
and put
\[
 \mathcal M_n(x_i)=-\frac{(n+1)C_{n+1}(-x_i)}{x_i\dot C_n(-x_i)},
 \qquad m_n=\min_i\mathcal M_n(x_i),
\]
with a dot for differentiation in \(t\).

**Theorem.** For \(j=3\), put \(c=a_1,\ b=a_2,\ Q=e^{-1/(2b)}\).
Let \(s_1<s_2<\cdots\) be the positive zeros of
\[
 f(s)=\sum_{k\ge0} Q^{k(k-1)/2}\frac{(-s)^k}{k!},\qquad
 L_i=\frac{s_i f''(s_i)}{f'(s_i)}.
\]
Then \(L_i\) is strictly increasing and tends to infinity. For each
fixed \(i\),
\[
  \sqrt n\,(\mathcal M_n(x_i)-1/2)
        \longrightarrow \frac{2c+1+L_i}{8\sqrt b}.              \tag{1}
\]
The left side tends to \(+\infty\) along every sequence of ranks
\(i\to\infty\). In particular, for all sufficiently large \(n\)
the unique minimizer is \(x_1\), and
\[
             \boxed{\displaystyle
   \sqrt n\,(m_n-1/2)\longrightarrow\frac{2c+1+L_1}{8\sqrt b}.}   \tag{2}
\]
For \(c=b=1\) the constant is strictly positive. For the
unnormalized rows \(P_n=n!C_n\), the ratio denoted by \(M_n(\rho)\)
in [the A355144 discussion](https://github.com/PerAlexandersson/RealRooted/issues/601)
is \(1-\mathcal M_n(-\rho)\) at a root \(\rho<0\), by insertion.
Thus the maximum of that ratio is
\(1/2-(3+L_1)/(8\sqrt n)+o(n^{-1/2})\).

For every \(j\ge4\),
\[
             \boxed{\displaystyle
 m_n=\frac1p+\frac{(p-1)(a_{p-1}/a_p-p)}{p^2 a}+o(1/a),
          \qquad
 a\sim \left(\frac{(p-1)!\,n}{a_p}\right)^{1/p}.}               \tag{3}
\]
The ordinary unit weights give the correction
\(-(p-1)^2/(p^2a)\). In particular the minimum approaches \(1/p\)
from below in this case. All minimizing roots at these thresholds
are asymptotically at the first saddle coalescence, as specified
below.

**Consequence for ordinary partitions.** In the notation of the
[proposed correction](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312224901)
let \(P_n=n!C_n\), \(\theta=t\partial_t\).
For fixed real \(\xi\), at every sufficiently large \(n\) the comparison
\[
                   P_n\ll P_{n+1}-\xi\theta P_n
\]
holds strictly if \(\xi<1/p\) and fails even weakly if \(\xi>1/p\).
At equality it holds strictly for \(j=3\) and fails even weakly
for every fixed \(j\ge4\), eventually in both cases.
Indeed the corrected polynomial divided by \(P_n\) has residues
\(x_i(\xi-\mathcal M_n(x_i))\). When \(\xi\le1/p\) its coefficients
are positive, since \(P_{n+1}=(1+\theta)P_n\) plus nonnegative
terms. Its leading sign and the strict residue signs therefore
suffice by root counting. A positive residue precludes proper
position. For unit weights the signs of the corrections in (2)
and (3) decide the endpoint.

This proves eventual failure of the left side of
[the corrected sandwich](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312720748)
even in the ordinary all-row real-rooted range \(4\le j\le8\).
The [first exact failure](corrected-first.md) occurs at \(j=4,n=64\).
The estimate above explains why the constant is optimal as a
supremum. For threshold three the
[earlier account](https://github.com/PerAlexandersson/RealRooted/issues/601)
reported an order \(n^{-1/2}\) gap in a manuscript communicated by
Stephan Pfannerer. The [later account](https://github.com/PerAlexandersson/RealRooted/issues/601#issuecomment-6108976046)
reports a proof using the bound below 1 for its ratio.
The argument here identifies the limiting coefficient and the
unique minimizing rank independently.

## One more term in the multiplier

Write \(F=A-xB,\ \Phi(g)=[z^n]g e^F\) at an old root \(-x\).
Use the first negative-mark saddle \(Re^{iq}\) with
\(DF(Re^{iq})=n\), and the notation
\[
 z=Re^{iu/R},\quad y=Rq,\quad
 U=D^2A(R)/R^2,\quad \Lambda=xe^R,\quad M=U+\Lambda/R .
\]
We will use the [common multiplier proof](ordinary-root-margin.md#a-common-multiplier-at-a-zero),
including its comparison of the radii and its estimates in each
saddle regime. In particular \(0\le y\le\pi+o(1)\) for \(R\to\infty\).
Bounded \(R\) gives \(\mathcal M_n(x)\ge1-o(1)\). At \(R\to\infty\)
put
\[
 \begin{aligned}
 J(z)&=A'(z)-xz^p/p!-(n+1)/z,\qquad
 G_J=\frac{J(z)-J(R)}{J'(R)},\\
 G_k&=\frac{R}{k}(e^{iku/R}-1)\quad(k\ne0),\qquad
 \tau=\frac{\Phi(G_{-1})}{\Phi(G_J)},\qquad H=R(G_{-1}-G_J).
 \end{aligned}
\]
Since \(\Phi(1)=0,\ \Phi(J)=x\dot C_n(-x)\), we have exactly
\[
 \mathcal M_n(x)=
 \frac{(n+1)\tau}{n+1+R^2 A''(R)-xR^{p+1}/(p-1)!},\qquad
      R(\tau-1)=\frac{\Phi(H)}{\Phi(G_J)}.                       \tag{4}
\]
Here \(J'(R)\sim M\), so the quotient is defined for large orders.

If \(J(z)=\sum b_k z^k\), set
\(w_k=k b_k R^{k-1}/J'(R)\) for \(k\ne0\). These finitely many
real coefficients sum to one, their absolute sum is \(1+o(1)\),
and \(G_J=\sum w_k G_k\). Uniformly on compact complex disks,
\[
 H(u)=\frac{1+\sum k w_k}{2}\,u^2+O(|u|^3/R).
\]
On the entire real integration interval \(|H(u)|\le C u^2\)
by \(|e^{iv}-1-iv|\le v^2/2\) for real \(v\). Pass to a
subsequence on which the quadratic coefficient converges to
\(\kappa\in\mathbb R\).

We claim that
\[
                  \tau=1+o(1/R)                               \tag{5}
\]
unless \(p=2\) and \(\Lambda\) stays bounded, after subsequence
extraction. Here are the details needed for the additional
quadratic factor. In each regime let
\(\phi(u)=F(Re^{iu/R})-F(R)-inu/R\). The ratios of the integrals
of the multipliers against \(e^\phi\,du\) are those in (4).
At \(p\ge3\), \(U\gg R\), so all exponentially small tails in
[the large-radius estimates](ordinary-contact.md#large-radii)
remain negligible with a factor \(O(R^2)\). For \(p=2\) and
\(\Lambda/U\to\infty\), the [odd-peak tail estimate](ordinary-three.md#two-estimates-for-the-tails)
holds with \(1+k^2\) in place of \(1+k\) in its sum, by bounding
\(|H|\) on each unit interval. The part beyond \(\sqrt R\)
remains negligible by the displayed exponential losses there.

* For \(M\to\infty\) and a separated pair of leading peaks
  \(y\to y_0>0\), the upper peak contributes
  \(Z(1+o(1)),\, Z(iy_0+o(1)),\, Z(\kappa y_0^2+o(1))\)
  for \(1,G_J,H\), with the same nonzero complex amplitude \(Z\).
  The lower contributions are their conjugates. Since the first
  total vanishes, \(\Re Z=o(|Z|)\), so the second total has size
  asymptotic to \(2y_0|Z|\) and the third is \(o(|Z|)\).
* In the [fold analysis](ordinary-contact.md#local-integrals-and-the-fold)
  with \(T=U\to\infty\), a lone nondegenerate real peak or a real
  peak of curvature magnitude much larger than \(T^{2/3}\) is
  impossible at a root. On the translated cubic scale
  \(\epsilon=T^{-1/3}\), after the common change of variables,
  \(G_J(\epsilon v)/\epsilon\to iv\), whereas
  \(H(\epsilon v)/\epsilon=O(\epsilon |v|^2)\).
  The common Gaussian majorant on the translated path absorbs the
  quadratic factor. The first limiting integral vanishes and its
  derivative is nonzero by the differential equation in the fold
  proof. Hence the ratio in (4) tends to zero. On the tilted paths
  with \(y\to0,\ Ty^3\to\infty\), the Gaussian width is
  \((Ty)^{-1/2}=o(y)\). On that scale \(G_J/y\to i\) at the
  upper peak and \(H/y\to0\), with bounds by a constant times
  \(1+|v|^2\) in the variable \(v\) counting Gaussian widths.
  The conjugate-peak argument applies again.
* If \(M\to m<\infty,\ \Lambda\to\infty\), then \(p=2\).
  Set \(d=c+bR-n/R\) and take \(d\bmod 2\to d_*\bmod 2\).
  The normalized integrals tend to
  \(T_m(d_*),T_m'(d_*),-\kappa T_m''(d_*)\), where
  \[
    T_m(v)=\sum_{k\in\mathbb Z}
      e^{-m(2k+1)^2\pi^2/2}e^{i(2k+1)\pi v}.
  \]
  The first is zero. The [quadratic proof](ordinary-three.md)
  shows its real zeros are simple half-integers. Pairing \(k\)
  with \(-1-k\) gives \(T_m''(d_*)=0\). This proves (5) in
  the last case.

## Threshold three

Assume first \(R\to\infty,\ \Lambda\to\infty\). Here \(U\to2b\)
and \(n=bR^2+cR+R\Lambda(1+o(1))\) by the large-tail saddle
equation. In (4), \(xR^3=o(R\Lambda)\), so (5) gives
\[
          \mathcal M_n(x)-1/2
              \sim\frac{\Lambda}{2(2bR+\Lambda)} .
\]
Since \(n\gg R^2\), multiplication by \(\sqrt n\) gives divergence
to \(+\infty\).

Next let \(\Lambda\to\lambda<\infty\). Now
\(n=bR^2+(c-d)R\) with \(d=O(1)\). Take \(d\to d_*\).
The weights \(w_{-1},w_1\) tend to \(1/2,1/2\) and \(w_2\to0\),
so \(H\to u^2/2\). The [bounded-intensity integral](ordinary-three.md)
has the Gaussian majorant needed for this multiplier. Put
\[
 \begin{aligned}
 I(v)&=\int_{\mathbb R}
       \exp(ivu-bu^2-\lambda(e^{iu}-1))\,du\\
     &=\sqrt{\pi/b}\,e^{\lambda-v^2/(4b)}
                       f(\lambda e^{-(v+1/2)/(2b)}).
 \end{aligned}
\]
The integrals for \(1,G_J,H\) tend to \(I(d_*)=0\),
\(I'(d_*)\ne0\), and \(-I''(d_*)/2\). Thus \(\lambda>0\) and
\(s=\lambda e^{-(d_*+1/2)/(2b)}\) equals some \(s_i\). At this zero,
differentiation gives
\[
 -\frac{I''(d_*)}{2I'(d_*)}
       =\frac{2d_*+1+L_i}{4b}.
\]
The prefactor of \(\tau\) in (4) is
\(1/2+(c-d)/(4bR)+o(1/R)\). The terms in \(d_*\) cancel, giving
\[
   \mathcal M_n(x)=\frac12+\frac{2c+1+L_i}{8bR}+o(1/R).
                                                                    \tag{6}
\]

We verify the rank in this formula directly. Uniformly on compact
complex \(s\)-sets,
\[
    \sqrt{2\pi D^2A(a)}\,a^n e^{-A(a)}
       C_n(-e^{-a+1/(4b)}s)\longrightarrow f(s).                 \tag{7}
\]
Indeed, let \(N_0\) be the sum of independent Poisson jumps of
sizes 1 and 2 with intensities \(ca,ba^2/2\). For \(k\) independent
Poisson variables of mean \(a\) conditioned to be at least three,
write \(S_k\) for their sum, independent of \(N_0\). In the
expansion of the left side of (7), the \(k\)-th term is
\[
 \frac{(-e^{-a+1/(4b)}s B(a))^k}{k!}
       \sqrt{2\pi D^2A(a)}\,\Pr(N_0+S_k=n).
\]
The [local Gaussian estimate](ordinary-root-margin.md#lower-bound-and-sharpness)
for \(N_0\), with \(D^2A(a)\sim 2ba^2\), bounds the last factor
uniformly in \(k\). It tends to \(e^{-k^2/(4b)}\) for each fixed
\(k\) since \(S_k/a\to k\) in probability. This proves (7)
by the exponential majorant.

For bounded \(\Lambda\), \(R-a=O(1)\) and
\(d=(R-a)(b(1+a/R)+c/R)=2b(R-a)+o(1)\).
Consequently \(x e^{a-1/(4b)}\to s_i\). By (7) and simplicity,
the rank must be \(i\) eventually. Conversely (7) gives a root of
each fixed rank \(i\) with \(x_i e^{a-1/(4b)}\to s_i\).
At such a root the positive saddle \(r\) satisfies \(a-r=O(1)\),
since \(DA(a)-DA(r)=x_i DB(r)=O(a)\) and
\(DA(a)-DA(r)\ge ba(a-r)\). Thus \(R-r=O(1)\) by the radius
comparison, and \(\Lambda\) is bounded. Formula (6), with
\(\sqrt n/R\to\sqrt b\), proves (1). The bounded-\(R\) estimate
and the diverging-\(\Lambda\) case now give the assertion about
unbounded ranks.

## Ordering the correction terms at threshold three

We prove strict increase of \(L_i\) without a spacing asymptotic
for the zeros. Use a new time variable \(t>0\), set \(q=e^{-t}\),
and put
\[
 E_N(s;t)=\sum_{k=0}^N\binom Nk (-s)^k e^{-t k(k-1)/2}.
\]
These are rescaled multiplicative Hermite polynomials. See
[Kabluchko, Definition 2.1 and Remark 2.3](https://arxiv.org/pdf/2511.01456#page=3)
for this family and earlier work. For fixed \(N\) its positive zeros \(z_i\), in increasing order,
are simple and satisfy \(z_{i+1}>z_i/q\). To see this, use
\(E_N(s)=E_{N-1}(s)-s E_{N-1}(qs)\). If \(u_i\) are the earlier
zeros, then \(E_N(u_i)\) and \(E_N(u_i/q)\) both have sign
\((-1)^i\) by induction. There is one new zero in each of
\((0,u_1),(u_{i-1}/q,u_i)\) and \((u_{N-1}/q,\infty)\), exhausting
the degree. The start is \(E_1=1-s\).

The polynomials \(E_N(s/N;t)\) converge locally uniformly in
\((s,t)\) for complex \(\Re t>0\) to the corresponding deformed
exponential \(f_t\), by the exponential majorant. At real \(t>0\)
all its zeros are positive by the polynomial approximation, and
they are simple by the gap bound and local convergence with
multiplicities. There are infinitely many. Otherwise, after
possibly changing sign, the function would be positive and
decreasing for large \(s\), by \(f_t'(s)=-f_t(qs)\).
Integration from \(s\) to \(s/q\) gives
\(f_t(s/q)\le(1-s(1/q-1))f_t(s)\) for the positive choice,
a contradiction. The fixed-rank roots \(N z_i(t)\) converge to
the roots \(s_i(t)\) of \(f_t\), with all derivatives locally in
real \(t>0\). Indeed near any such \(t\), isolate a simple zero
in a disk and use uniform convergence on the boundary for nearby
complex times. The unique enclosed zeros are holomorphic and
converge locally uniformly by the contour integral for their sum.

For the finite system use \(y_i=\log z_i\), \(v_i=y_i'\), now
differentiating in time. The equation
\(\partial_t E_N=-s^2\partial_s^2 E_N/2\) gives
\[
 v_i=\frac{z_i\,\partial_s^2 E_N(z_i)}{2\partial_s E_N(z_i)}
      =\sum_{k\ne i} g(y_k-y_i),\qquad
              g(u)=\frac1{1-e^u},\qquad
              g'(u)=\frac1{4\sinh^2(u/2)} .                     \tag{8}
\]
Equivalently, \(X_i(u)=y_i(2u)-(N-1)u\) solves
\(X_i'=\sum_{k\ne i}\coth((X_i-X_k)/2)\), the system in
[Rösler and Voit, equation (4.3)](https://arxiv.org/pdf/2108.03228#page=13)
up to the order of the labels.
The kernel \(g'\) is even and strictly decreasing in \(|u|>0\).
For fixed \(\delta>0\) write \(d_i(t)=y_i(t+\delta)-y_i(t)\).
At \(t=0\) all \(y_i\) extend continuously with value zero since
\(E_N(s;0)=(1-s)^N\). Thus the \(d_i(0)\) are strictly increasing.

At a first equality \(d_i=d_{i+1}\) in a nondecreasing list,
the mutual terms in \(d_{i+1}'-d_i'\) vanish. For \(k<i\), the
two arguments \(y_k-y_i,\ y_k-y_{i+1}\) of \(g\) are negative,
the second farther from zero. Each is moved by the same
nonpositive amount \(d_k-d_i\) in the time comparison. By the
formula for \(g'\), the change in the second value of \(g\)
is at least the change in the first. For \(k>i+1\) the arguments
are positive, the second closer to zero, and the displacement is
nonnegative. Again the second change is at least the first.
The inequalities are strict for every nonzero displacement. Thus
\(d_{i+1}'-d_i'>0\) unless all \(d_k\) are equal. In that case
the two trajectories coincide up to a common translation, which
by uniqueness for (8) persists back to every positive time and
contradicts the strict ordering at time zero by continuity.
A first equality is therefore impossible. Letting \(\delta\) tend
to zero gives \(v_{i+1}\ge v_i\).

This ordering remains strict in the infinite system. Here are
details that avoid differentiating an infinite sum. At each fixed
\(t>0\) the gap bound gives
\[
 v_k\ge k-1-\sum_{l\ge1}\frac{1}{e^{lt}-1},\qquad
 K_{ik}:=g'(y_k-y_i)\le\frac1{4\sinh^2(|k-i|t/2)} .
\]
Put \(\Delta_i=v_{i+1}-v_i\). Differentiating (8) in the finite
system gives
\[
 \Delta_i'=
 \sum_{k\ne i,i+1}(K_{i+1,k}-K_{i,k})(v_k-v_i)
 -\left(2K_{i,i+1}+\sum_{k\ne i,i+1}K_{i+1,k}\right)\Delta_i .
                                                                    \tag{9}
\]
Each summand in the first sum is nonnegative by the ordering.
The coefficient of \(\Delta_i\) is bounded independently of \(N\)
at this time. If the limiting gap were zero at some \(t>0\),
its derivative would also be zero by nonnegativity at all times.
Choose a fixed \(k>i+1\) whose limiting velocity strictly exceeds
that at \(i\), possible by the lower bound on \(v_k\). Its single
summand has a strictly positive limit. Passing to the limit in
the resulting lower bound in (9) contradicts convergence of the
derivatives of the fixed-rank roots. Hence the limiting velocities
are strictly increasing. At \(t=1/(2b)\) they equal \(L_i/2\)
by (8) and local convergence. The lower bound also gives
\(L_i\to\infty\). This completes the minimization in (2).

Finally \(\partial_s E_N(s)=-N E_{N-1}(qs)\). The earlier roots
satisfy \(u_k>z_1 q^{-(k-1)}\), so
\[
 \frac{z_1\partial_s^2 E_N(z_1)}{\partial_s E_N(z_1)}
         =-\sum_{k=1}^{N-1}\frac{qz_1}{u_k-qz_1}
         \ge-\sum_{k\ge1}\frac{q^k}{1-q^k}.
\]
At \(b=1\) we have \(q=e^{-1/2}<61/100\) by the first four terms
of the exponential series. The positive sum is at most
\[
   \frac q{1-q}+\frac{q^2}{1-q^2}
               +\frac{q^3}{(1-q)(1-q^3)}<3,
\]
as substitution of \(61/100\) shows. The [rational check](check_margin_terms.py)
gives \(3+L_1\ge438741505/4853786301\) after passage to the limit.
This proves
\(3+L_1>0\) in the ordinary case.

## Thresholds four and higher

Now \(p\ge3\), so \(U\to\infty\) at large radii. For every such
sequence, (4) and (5) give
\[
          \mathcal M_n(x)=\frac{1}{1+R^2 A''(R)/n}+o(1/R).       \tag{10}
\]
Indeed \(r=R+O(1)\) gives \(n\gg R^p+R\Lambda\) by the positive
saddle equation. Hence \(xR^{p+1}/n=O(R^p e^{-R})\).

### The outermost radius

We prove that the maximum of the negative-mark radii at old roots
is \(a+1+o(1)\). Take first a sequence with \(\Lambda/U\to\infty\).
Then \(n=DA(R)+R\Lambda(1+o(1))\), so \(R<a\) and \(a-R\to\infty\).
Indeed a bounded difference would give \(n-DA(R)=O(RU)\).
Suppose instead \(\Lambda/U\to\lambda<\infty\), and take
\(y=Rq\to y_0\). Then \(n=DA(R)+O(RU)\), giving \(R-a=O(1)\)
by the leading term and the mean value theorem. Taking real parts
in \(DF(Re^{iq})=n\) gives more precisely
\[
 n=DA(R)-R\Lambda\cos y+O(U+\Lambda).
\]
Here the real short-part error is \(O(q^2D^3A(R))=O(U)\),
and \(Re^{iq}\exp(Re^{iq}-R)=R e^{iy}+O(1)\).
It follows that
\[
                       R-a\longrightarrow\lambda\cos y_0.       \tag{11}
\]
The [large-radius saddle estimates](ordinary-contact.md#large-radii)
exclude \(\lambda<1\) at a root because the sole real maximum
would be nondegenerate. For \(\lambda=1\), \(y_0=0\).
For \(\lambda>1\) the saddle is nonreal and
\(1=\lambda\sin(y_0)/y_0\) with \(0<y_0<\pi\). Therefore the
right side of (11) is 1 at the fold and \(y_0\cot y_0<1\)
otherwise. Bounded radii cannot compete since \(a\to\infty\).
This proves the upper bound.

To prove attainability, choose \(R_f=a+1+o(1)\) and \(x_f>0\)
with
\[
 x_f=\frac{D^2A(R_f)}{D^2B(R_f)},\qquad
              DA(R_f)-x_f DB(R_f)=n .
\]
Such a solution exists by continuity. At \(R=a+s\), uniformly for
\(0\le s\le2\), the difference
\(DA(R)-D^2A(R)DB(R)/D^2B(R)-n\) divided by
\(D^2A(a)/a\) tends to \(s-1\), since \(DB(R)/D^2B(R)\sim1/R\).
Write \(U_f=D^2A(R_f)/R_f^2\), so \(x_f e^{R_f}\sim U_f\to\infty\).
For fixed real \(v\), take
\[
                x=x_f-\frac{vU_f^{1/3}}{B'(R_f)}.
\]
This is positive for large orders, with \(x/x_f=1+O(U_f^{-2/3})\).
Use the circle of radius \(R_f\) at this perturbed mark. In the
notation of the [translated cubic integral](ordinary-contact.md#local-integrals-and-the-fold),
the linear coefficient is \(A_1=vU_f^{1/3}\), the quadratic
coefficient satisfies \(K=O(U_f^{1/3})\), and
\(C_3/U_f,C_4/U_f\to1\). These follow by differentiation at
\(R_f\), since \(D^k B(R_f)\sim R_f^k e^{R_f}\) and
\(D^k A(R_f)=O(R_f^2 U_f)\) for fixed \(k\ge2\).
The analytic Taylor remainder is \(O(U_f |u|^5)\) on a fixed
small disk. The separated arcs have loss \(\gg U_f\) since the
limiting height is \(-u^2/2+1-\cos u\) and the large-arc estimates
use only \(x e^{R_f}/U_f\to1\). Thus the translated contour proof
applies on this fixed circle, including when the perturbed mark
has moved the saddle. In particular,
\[
 2\pi R_f U_f^{1/3} R_f^n e^{-F(R_f)} C_n(-x)
              \longrightarrow
 \mathcal J(v)=\int_{\mathbb R+i} e^{i(vw+w^3/6)}\,dw .          \tag{12}
\]
Indeed after translation by \(i U_f^{-1/3}\) and rescaling, the
real quadratic loss from the cubic term dominates the perturbed
quadratic term, giving an integrable Gaussian bound.

The real function \(\mathcal J\) is nonzero as a function by
Fourier uniqueness on the translated line and satisfies
\(\mathcal J''(v)=2v\mathcal J(v)\). It has a simple negative zero.
Otherwise \(Y(s)=\pm\mathcal J(-s)>0\) on \(s>0\) for one choice
of sign. Since \(Y''=-2sY<0\), a negative derivative would force a
zero, while a nonnegative derivative throughout contradicts the
same differential equation by integration. All zeros are simple
by uniqueness. Choose fixed \(v\)'s on opposite sides of a simple
zero with opposite signs. Equation (12) and continuity give an
old root with \(x/x_f\to1\).

For this root \(r\le a\) and
\(n-DA(r)=x DB(r)=O(aU_f)=O(n/a)\), hence \(a-r=O(1)\).
The comparison of the radii gives \(R-a=O(1)\). On any subsequence
with \(R-a\to s\), one has \(\Lambda/U\to e^{s-1}\).
Since (11) and the exclusion of \(\lambda<1\) give
\(s\le1\) and \(e^{s-1}\ge1\), we obtain \(s=1\).
This proves attainability.

### Minimization

Write \(d_0=a_p/(p-1)!\) and \(d_1=a_{p-1}/(p-2)!\).
For bounded \(R-a\), polynomial expansion gives
\[
 \frac{R^2 A''(R)}{n}
   = p-1+
       \frac{p(p-1)(R-a)-d_1/d_0}{a}+O(a^{-2}).
\]
The attained radius \(a+1+o(1)\) and (10) give the upper bound in
(3). Every minimizing sequence must have \(R\to\infty\) by the
bounded-radius margin bound. Its leading margin tends to \(1/p\)
by the first margin estimate. Formula (10) therefore forces
\(R/a\to1\), so its error is \(o(1/a)\). The displayed rational
function in (10) is decreasing in \(R\), with derivative asymptotic
to \(-(p-1)/(pa)\) when \(R/a\to1\). Comparing with the attained
radius forces \(R=a+1+o(1)\) for every minimizer. Since
\(d_1/d_0=(p-1)a_{p-1}/a_p\), (3) follows. Equation (11) now
implies \(\Lambda/U\to1\), \(Rq\to0\), and \(x/x_f\to1\) at
every minimizing root.
