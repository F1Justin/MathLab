# Inner interlacing up to the deformed-exponential scale

Let \(P_{m,j}(t)\) count set partitions of \([m]\), with a factor
\(t\) for each block of size at least \(j\). Write \(W(n)e^{W(n)}=n\), and suppose
\[
 (\log n)^{3/2}=o(j),\qquad j=o(\sqrt{n\log n}),\qquad
 D_0=\frac{n(1+W(n))}{j^2}.
\]

**Theorem.** Fix \(C>0\). For either \(\sigma=0\) or \(\sigma=1\),
write the initial zeros of \(P_{m,j}(\sigma+x)\) as
\(-x_{m,i}\), ordered by increasing modulus \(x_{m,i}>0\). Throughout \(n\le m\le n+j\), the first
\(\lfloor CD_0\rfloor+1\) zeros are simple and negative for
sufficiently large \(n\). Uniformly for \(n\le v<w\le n+j\) and
\(1\le i\le CD_0\),
\[
 x_{w,i}<x_{v,i}<x_{w,i+1},\qquad
 \frac{x_{v,i}-x_{w,i}}{x_{v,i}}
       =(1+o(1))\frac{(w-v)j}{n(1+W(n))}.                 \tag{1}
\]
For any integer sequence \(k/D_0\to c\in(0,\infty)\), each row has
a circle about zero enclosing precisely \(k\) zeros counted with
multiplicity, exhausted by \(k\) distinct negative zeros.

The [Airy](../../../priority-frontier/partitions/growing_inner_airy.md)
and [Lambert](../../../priority-frontier/partitions/lambert_inner_circles.md)
arguments used \(j=o(\sqrt n)\) to absorb a factor \(j\) in
discarded integrals. We retain the quadratic loss up to angular
distance of order \(1/W(n)\). Differentiating a continuous row
parameter then gives a relative estimate even for consecutive rows.
The [previous full window](../../../../papers/editions/growing-blocks/growing-blocks.tex)
already gives strict interlacing at every rank for \(j=o(\sqrt n)\)
above the logarithmic scale. The earlier Airy calculation
also gives a displacement for \(i=o(D_0^{2/11})\). Here we allow
all ranks up to an arbitrary fixed multiple of \(D_0\) and the
larger cutoff range in the theorem.

## The integral and the discarded arcs

Put \(\mathcal D=z\,d/dz\),
\[
 B(z)=\sum_{h\ge j}\frac{z^h}{h!},\quad
 A(z)=e^z-1-(1-\sigma)B(z),\quad
 \mathcal D A(r)=n,\quad D=\frac{\mathcal D^2 A(r)}{j^2},
\]
\[
 f(v)=\frac{A(r e^{v/j})-A(r)-nv/j}{D},\qquad
 b(v)=\frac{B(r e^{v/j})}{B(r)}.
\]
Here \(r=W(n)+o(1)\), \(D\sim D_0\to\infty\). The tail \(B\)
and any fixed number of its angular derivatives are \(o(n^{-M})\)
for each fixed \(M\) on \(|z|\le2\log n\), by Stirling and a
geometric tail bound. On fixed complex disks with all fixed
derivatives,
\[
               f(v)\to v^2/2,\qquad b(v)\to e^v .
\]
Indeed \(f(0)=f'(0)=0,\ f''(0)=1,\ f'''(v)=O(r/j)\), and
\(B(z)=(z^j/j!)(1+O(r/j))\) for \(|z|\le 2r\).

For real \(0\le a\le1\) introduce the entire function
\[
 L_a(s)=\frac1{2\pi}\int_{-i\pi j}^{i\pi j}
       e^{D(f(v)+s b(v))-av}\frac{dv}{i}.
\]
At \(a=\ell/j\), the coefficient formula gives
\[
 \frac{P_{n+\ell,j}(\sigma+Ds/B(r))}{(n+\ell)!}
       =\frac{e^{A(r)}}{j r^{n+\ell}}L_a(s).
\]
For every real \(a\), \(L_a(\bar s)=\overline{L_a(s)}\).
Use fixed endpoints in every deformation, attaching horizontal
segments at heights \(\pm\pi j\). This allows nonintegral \(aj\)
and differentiation in \(a\).

Take \(v=u+it\) with bounded real \(u\), and bounded \(s\). Relative
to any chosen reference height \(D H\), \(H\) bounded and real,
we have for a sufficiently large fixed \(Y\) and small fixed \(\eta\)
\[
 D\{\Re(f(v)+s b(v))-H\}\le
 \begin{cases}
   -cDt^2 & Y\le |t|\le\eta j/r,\\
   -c n/r^2 & \eta j/r\le |t|\le\pi j .
 \end{cases}                                                   \tag{2}
\]
For \(\rho=r e^{u/j}\), \(\mathcal D^2 A(\rho)\sim j^2D\),
\(\mathcal D^4 A(\rho)=O(n(1+r)^3)\). The real Taylor loss of
\(A(\rho e^{it/j})\) from \(A(\rho)\) is at least \(0.4Dt^2\)
in the first range. In the second, with \(\theta=t/j\), the loss
is at least
\[
 e^\rho(1-e^{-\rho(1-\cos\theta)})-o(1)\gg n/r^2.
\]
This dominates \(D\) since \(r^3=o(j^2)\). Also \(f(u)=O(1)\) and
\(|b(u+it)|\le b(u)=O(1)\), proving (2) including the end segments.

In particular a factor bounded by \(D^p(1+|t|)^m\), for fixed
nonnegative \(p,m\), leaves the integrals over these arcs bounded
after division by \(e^{DH}\) by
\[
 O\left(D^p\int_Y^\infty(1+t)^m e^{-cDt^2}\,dt
          + D^p(1+j)^{m+1}e^{-cn/r^2}\right)=o(D^{-K})           \tag{3}
\]
for every fixed \(K\). The factor \(e^{-av}\) is uniformly bounded.
The same conclusion holds on bounded arcs with fixed positive
height loss. The first integral in (3) is essential when \(D\)
grows arbitrarily slowly.

## A circle with an exact argument count

Let \(s=\lambda e^{i\omega}\), \(0\le\omega\le\pi\), with
\(\lambda\) in a compact subinterval of \((1/e,\infty)\), and
write \(E_\omega=f+s b\). The limiting primary saddle \(u-iy\)
solves \(v+s e^v=0\). At zero angle it is \(-W(\lambda)\).
For \(0<\omega\le\pi\) it is uniquely specified by
\[
 0<y<\omega,\quad u=-y\cot(\omega-y),\qquad
 \lambda=\frac{y\exp(y\cot(\omega-y))}{\sin(\omega-y)} .
\]
The logarithmic derivative of the right side in \(y\) is
\((1+y\cot(\omega-y))^2/y+y>0\). The lower limit of \(\lambda\) is zero for
\(\omega<\pi\) and \(1/e\) for \(\omega=\pi\), and the upper limit
is infinite. At \(\omega=0\) the simple saddle continues with
\(y'(0)=W(\lambda)/(1+W(\lambda))\), giving the same branch.
Its limiting curvature has real part
\(1-u\ge1-y\cot y>0\) for \(y>0\).

At real coordinate \(u\) the limiting height up to a constant is
\(-t^2/2+\lambda e^u\cos(\omega+t)\). Reduction to
\([-\pi,\pi]\) and reflection to \(t\le0\) can only increase it.
On \(t=-h\), \(0<h<\omega\), the derivative in \(h\) is
\(-h+\lambda e^u\sin(\omega-h)\), with \(\sin(\omega-h)/h\)
strictly decreasing. Indeed \(\sin z+h\cos z>0\) for
\(z=\omega-h\), since for \(\cos z<0\) it is bounded below by
\(\sin z+(\pi-z)\cos z>0\). The derivative is negative for
\(\omega<h\le\pi\). Thus the primary saddle is the unique maximum
for \(\omega<\pi\), also directly at zero. At \(\pi\) the two
maxima are conjugate and
\[
        u=y\cot y,\qquad \lambda=\frac{y e^{-y\cot y}}{\sin y}.
                                                                    \tag{4}
\]

The exact primary saddle \(v_1(\omega)\) continues analytically
along the semicircle and slightly beyond, by simple inversion and
compact convergence. Near \(\pi\) set
\(v_2(\omega)=\overline{v_1(2\pi-\omega)}\), and put
\[
 Z_h(\omega)=D E_\omega(v_h)-a v_h-\tfrac12\log E_\omega''(v_h)
\]
with the principal logarithm. Uniformly for \(0\le a\le1\),
\[
 \sqrt{2\pi D}\,L_a(s)=
       e^{Z_1}(1+o(1))+
       {\bf1}_{\omega\ge\pi-\delta}e^{Z_2}(1+o(1))
           +o(|e^{Z_1}|).                                       \tag{5}
\]
Away from \(\pi\), integrate along the vertical through \(v_1\).
Within fixed small \(\delta\) of \(\pi\), use the lower vertical
through \(v_1\) and the upper through \(v_2\), joined at height zero.
The connector has a uniform strict loss from both saddles by the
gap at \(\pi\) and continuity. All bounded arcs outside fixed peak
neighborhoods have a strict loss by the maximum calculation, and
(3) treats the remaining arcs. At each peak the Taylor remainder is
\(O(D|v-v_h|^3)\) and the real quadratic decay is uniform. Gaussian
integration at scale \(D^{-1/2}\) gives (5).

At the negative endpoint,
\[
 D^{-1}\Im Z_1(\pi)\longrightarrow
       \chi(y)=y(1-y\cot y),
\]
from the limiting action \(v^2/2-v\). Both \(\lambda\) in (4) and \(\chi\)
are strictly increasing in \(y\in(0,\pi)\), and \(\chi\) ranges
from zero to infinity. Choose the compact \(\lambda\)-interval
to bracket \(c\pi\) in this limit. For every \(a\), choose
\(\lambda\) by continuity with
\(\Im Z_1(\pi)=k\pi\) as a real equality, \(k/D_0\to c>0\).

At \(\pi\), \(\partial_\omega\Re E_\omega(v_1)\to-y<0\) by
stationarity. Hence near \(\pi\), after reducing \(\delta\),
\(|e^{Z_2-Z_1}|\le e^{-c_1 D(\pi-\omega)}\). For
\(\pi-\omega\le T/D\), its phase is
\(-2k\pi+O(D(\pi-\omega)^2)\) since reflection cancels the
first imaginary derivative and second derivatives are \(O(D)\).
Outside this final interval the ratio, when present, has modulus
below \(1/4\) for sufficiently large fixed \(T\). Thus (5) divided
by \(e^{Z_1}\) lies in the right half-plane and is positive real
at both endpoints. The argument change on the upper semicircle is
\(k\pi\), since \(Z_1(0)\) is real. Conjugation and the argument
principle give \(k\) zeros inside and none on the circle, also for
the interpolated entire functions.

## The fold and the first roots

Write \(E=f-\lambda b\) for \(s=-\lambda\). Fix \(y_1<\pi\)
above all endpoint values of \(y\) used in the count. The lower
saddle has the form \(v_-=u_n(y)-iy\), \(0\le y\le y_1\), with
\(\lambda=\lambda_n(y)\). Indeed, for \(X=f'/b'\),
\[
 -\Im X(u-iy)/y\longrightarrow
       e^{-u}(\cos y-u\sin y/y)
\]
with all fixed derivatives, including at zero. Its limiting
\(u\)-derivative is strictly negative at \(u=y\cot y\).
Implicit inversion gives even real analytic \(u_n\) and
\(\lambda_n(y)=X(v_-)\) converging with derivatives to (4).
Consequently \(\lambda_n'(y)\asymp y\), including near zero by
evenness and the positive limiting second derivative. Also
\[
 \beta(y)=-\Im b(v_-)\asymp y,\qquad
       \lambda_n(y)\beta(y)/y=1+o(1)                             \tag{6}
\]
uniformly, by the differentiated convergence and (4). The quotient
in (6) at \(y=0\) uses its continuous extension.

Put \(u_c=u_n(0)\), \(\lambda_c=\lambda_n(0)\),
\(b_1=b'(u_c)\), \(\kappa=-E'''(u_c,\lambda_c)\),
\(q=(D\kappa/2)^{1/3}\). Here \(E'(u_c)=E''(u_c)=0\) at
\(\lambda_c\), and \(u_c\to1,\ \lambda_c\to e^{-1},\ b_1\to e,\ \kappa\to1\).
Use
\[
 \lambda=\lambda_c+\frac{q\xi}{Db_1},\qquad
 H_a(\xi)=q e^{a u_c-D E(u_c)}L_a(-\lambda).
\]
For bounded complex \(\xi\), uniformly for \(0\le a\le1\),
\[
 H_a(\xi)\to F(\xi)=\mathrm{Ai}(-\xi),\qquad
 \partial_\xi H_a\to F',\qquad q\partial_a H_a\to F'.           \tag{7}
\]
Use \(v=u_c+z/q,\ z=-1+it'\). The normalized exponent is
\(-z^3/3-\xi z+O((|z|^4+|z|^2)/q)\) on bounded sets.
The row factor \(e^{-a z/q}\) acquires the factor \(-z\)
under \(q\partial_a\). On \(|t'|\le\epsilon q\), the modulus
is bounded by \(C\exp(-c(t')^2+C|t'|)\) before this extra
factor. At \(\lambda_c\), the second derivative on the real
line at \(u_c-1/q\) is \(\kappa/q+O(q^{-2})\), the fourth
derivative tends to \(-1\), and the exponent at \(t'=0\)
is bounded. The even Taylor expansion of the real part gives
the Gaussian bound, with the \(\xi\)-perturbation costing
\(O(1+|t'|)\). On bounded arcs with \(|\Im v|\ge\epsilon\)
the limiting fold loss is \(t^2/2-(1-\cos t)>0\), \(t=\Im v\).
On longer arcs (3) applies, including the derivative factor
\(q|v-u_c|\le Cq(1+|t|)\) and the measure factor \(q\).
The Airy integral on \(\Re z=-1\) gives (7), with the
\(\xi\)-derivative also following from analytic convergence.

Let \(0<\alpha_1<\alpha_2<\cdots\) be the simple positive zeros
of \(F\). Each fixed such zero gives a unique simple real zero
\(\xi_i(a)=\alpha_i+o(1)\) nearby by (7) and conjugation.
Implicit differentiation gives
\[
  \xi_i'(a)=-(1+o(1))/q,\qquad
  \frac{d}{da}\log\lambda_i(a)=-(1+o(1))/D,                     \tag{8}
\]
where \(\lambda_i(a)=\lambda_c+q\xi_i(a)/(Db_1)\) and
\(b_1\lambda_c\to1\). The rank identification follows from
the count below.

## Phase cells and their derivatives

Let \(v_+=\overline{v_-}\). For \(y>0\) define
\[
 G_a(y)=D\Im E(v_-)-\tfrac12\arg E''(v_-)+ay,\qquad
 N_a(y)=\frac{2e^{D\Re E(v_-)-a u_n(y)}}
                    {\sqrt{2\pi D|E''(v_-)|}} .
\]
The principal argument applies throughout. Near zero
\(\Re E''(v_-)\) is even, vanishes at zero and has quadratic
coefficient tending to \(1/3\), by convergence to \(1-y\cot y\).
Off zero the limit is positive. Moreover \(|E''(v_-)|\asymp y\).
In the integral for \(L_a(-\lambda)\) consider the three
multipliers
\[
 1,\quad M_1(v)=-\frac{v-u_n(y)}{y},\qquad
 M_2(v)=-\frac{b(v)-\Re b(v_-)}{\beta(y)} .
\]
The latter two have value \(i\) at \(v_-\) and \(-i\) at \(v_+\).
Denote the three integrals by \(J_0,J_1,J_2\), respectively.
For \(D y^3\) greater than a sufficiently large fixed constant,
uniformly up to \(y_1\),
\[
 \begin{split}
 J_0/N_a&=\cos G_a+O((D y^3)^{-1/2})+o(1),\\
 J_h/N_a&=-\sin G_a+O((D y^3)^{-1/2})+o(1),\quad h=1,2.
 \end{split}                                                     \tag{9}
\]
On compact intervals away from zero this follows by the two
Gaussian peaks in (5). Globally \(|M_h(u+it)|\ll(1+|t|)/y\)
for bounded \(u\), by (6) and \(|b(u+it)|\le b(u)\).
Thus (3) treats the tails since \(1/y=O(D^{1/3})\).

For the merging peaks, the uniform expansions are
\[
 E''(v_+)=-i\kappa y+O(y^2),\quad E'''(v_+)=-\kappa+O(y),\qquad
 \lambda_n(y)=\lambda_c+\frac{\kappa}{2b_1}y^2+O(y^4).
\]
The last follows from \(X'(u_c)=0,\ b_1X''(u_c)=-\kappa\).
Replace the upper vertical for \(0\le t\le\epsilon\) by
\(v=u_n(y)+\delta_0(y-t)+it,\ \delta_0=1/2\), join horizontally
at \(\epsilon\), and reflect below. For \(h=t-y\ge-y\),
\[
 \Re(E(v)-E(v_+))
 =\kappa h^2\left[-\delta_0 y-(3\delta_0-\delta_0^3)h/6
                       +O(y^2+y|h|+h^2)\right]
 \le -c h^2(y+|h|).
\]
Take \(\epsilon\) small and then \(y\) sufficiently small compared
to \(\epsilon\). On the connector the real derivative in the
horizontal direction is positive, from
\(\Re E'(v)=\kappa(\epsilon^2-(\Re v-u_c)^2)/2+
O(\epsilon^3+y^2)\) and \(|\Re v-u_c|\le(1/2+o(1))\epsilon\).
The highest endpoint on the original vertical has a strict loss
by the limiting fold inequality. The rest of the bounded vertical
away from the peaks has a strict loss by the same inequality.

Both the exact and the quadratic exponentials relative to a peak
are bounded on this segment by \(e^{-cDy h^2}\). Their difference
costs \(O(D|h|^3)e^{-cDy h^2}\), hence a relative error
\(O((Dy^3)^{-1/2})\) after integration. The row factor and the
multipliers vary by \(O(|h|/y)\) from their peak values, with
the same integrated error. Extension of the Gaussian beyond the
meeting point costs \(O(e^{-cDy^3})\) relatively. The Gaussian
orientation gives the principal square root, since
\((1+i\delta_0)\sqrt{E''(v_+)}\) has positive real part.
Adding the conjugate peak proves (9).

Fix a large integer \(I\) and take the cut
\[
 D\kappa y_*^3=3\pi(I+1/4).
\]
Since \(\Im E(v_-)=\kappa y^3/3+O(y^4)\) at the fold,
\(G_a(y_*)=I\pi+o(1)\) uniformly. The Airy coordinate at the cut
tends to \([3\pi(I+1/4)/2]^{2/3}\), strictly between
\(\alpha_I\) and \(\alpha_{I+1}\) for large \(I\) by the
[indexed Airy zero expansion](https://dlmf.nist.gov/9.9.iv),
\(2\alpha_i^{3/2}/3=(i-1/4)\pi+o(1)\).
Hence (7) supplies \(I\) distinct real roots below the cut.

By stationarity and (6),
\[
       G_a'(y)=D\lambda_n'(y)\beta(y)+O(1/y)+a>0
                   \qquad(y_*\le y\le y_1)
\]
on increasing \(I\). Here the curvature argument derivative
is \(O(1/y)\) since its denominator has modulus \(\asymp y\).
At the tuned endpoint the saddle agrees with the one in (5),
so \(G_a=k\pi\) exactly. Choose \(I\) large enough that the
errors in (9) are below \(1/4\). Starting at the cut, the
successive hits of \((I+1)\pi,\ldots,k\pi\) now give \(k-I\)
further distinct roots in the open intervals between test points.
Together with the \(I\) Airy roots these exhaust the complex count.
Thus all enclosed roots are simple and negative, each phase cell
contains exactly one, and the Airy roots have their stated ranks.
This also gives all intermediate circle counts.

## The row motion

Take \(k=\lfloor(C+2)D_0\rfloor\) so that all needed cells lie
strictly below each tuned endpoint. As \(a\) varies, the simple
roots \(-\lambda_i(a)\) of \(L_a\) in these cells depend smoothly
on \(a\) by implicit inversion and uniqueness in each cell. At a
root in the range of (9), the constant multiples of \(J_0\) in the
centered derivatives vanish. Exactly,
\[
 \partial_a L_a(-\lambda)=yJ_1,\qquad
 \partial_\lambda[L_a(-\lambda)]=D\beta(y)J_2 .
\]
At this root \(\cos G_a\) is small, so \(J_1,J_2\) have the same
strict sign. For \(i\to\infty\) we have \(Dy^3\to\infty\), since
\(\Im E(v_-)\asymp y^3\) by integrating
\(\lambda_n'(y)\beta(y)\asymp y^2\) from zero. Consequently
\(J_1/J_2=1+o(1)\) and (6) yields
\[
 \frac{d}{da}\log\lambda_i(a)
 =-\frac{yJ_1}{D\lambda_i(a)\beta(y)J_2}
 =-\frac{1+o(1)}D.                                             \tag{10}
\]
For fixed ranks the same formula follows from (8). For any fixed
rank the cut index \(I\) may be increased first. By subsequences
(10) holds uniformly over all required \(i,a\). Integration between
\(a_0=(v-n)/j\) and \(a_1=(w-n)/j\) proves the first strict
inequality and the relative estimate (1), since
\(x_{m,i}=D\lambda_i((m-n)/j)/B(r)\) and \(D\sim D_0\).
The derivative estimate controls the error relative to
\(a_1-a_0\), even when \(w-v=1\).

Finally take the phase error at each root in a full cell below
\((\pi-y_1)/4\), possible by (9) on increasing \(I\). At the old
root of rank \(i\ge I+2\), \(G_{a_0}\) differs from
\((i-1/2)\pi\) by at most this error, and \(G_{a_1}-G_{a_0}\)
there equals \((a_1-a_0)y\le y_1\). At the later root of rank
\(i+1\), \(G_{a_1}\) differs from \((i+1/2)\pi\) by at most the
same error. Strict increase of \(G_{a_1}\) and \(\lambda_n\)
therefore places the old root before that later root. For the
remaining fixed ranks use the distinct limiting Airy locations
in (7), with a larger fixed cut to identify their ranks. This
proves the second inequality of (1).

The pre-fold positivity estimate in the earlier proof is optional
here since exhaustion excludes any additional zero below the cut.
Its discarded arcs obey (3) with \(m=0\). In the earlier growing
Airy window \(X=1+\xi,\ X^{11/4}=o(q)\), the extra exponent costs
\(O(qX)=o(D)\), and the derivative and scaled difference factors
are \(O(q(1+|t|))\) by the exponential integral remainder. Thus
those discarded terms also obey (3), after reducing the loss
constant. No bound of the form \(D/\log n\to\infty\) is required.

## Fixed ranks at the deformed-exponential scale

In this section replace \(j=o(\sqrt{n\log n})\) by the assumption
that \(D_0\to D_*\in(0,\infty)\).
The [earlier coefficient limit](../../../priority-frontier/partitions/growing_threshold.md)
identifies the fixed-rank zeros of one row when \(D_0\to D_*\)
with \(0<D_*<\infty\). We give the differentiated limit for the
whole window. It independently checks the inner ranks of the
[coefficient comparison](ordinary-transition-outer.md).

Set \(\delta=1/D_*\) and
\(E_\delta(z)=\sum_{h\ge0} e^{-\delta h(h-1)/2}z^h/h!\).
For either choice of \(\sigma\), the original imaginary axis gives
\[
 L_a(s)\ \longrightarrow\
 \frac1{2\pi}\int_{\mathbb R}
       e^{-D_*t^2/2+D_*s e^{it}-iat}\,dt
 =\frac{e^{-a^2/(2D_*)}}{\sqrt{2\pi D_*}}\,
      E_\delta\!\left(D_*s e^{(a-1/2)/D_*}\right).
\]
Convergence is uniform on compact complex \(s\)-sets and
\(0\le a\le1\), including \(\partial_a,\partial_s\).
Indeed (2) still holds. On the first range the bound with
derivatives is \(O((1+|t|)e^{-c' t^2})\), and the second costs
\(O(j^2 e^{-cn/r^2})\) in total. Expanding the marked exponential
and integrating each Gaussian gives the displayed identity.

As in the earlier coefficient limit and its reference-circle
argument, the zeros \(-\rho_i\) of \(E_\delta\) are simple and
negative, with \(\rho_{i+1}>e^\delta\rho_i\). The strict gap also
follows by Rolle's theorem and \(E_\delta'(z)=E_\delta(e^{-\delta}z)\),
since the successive derivative zeros are exactly interstitial by
the genus-zero product. Change variables to
\(z=D_*s e^{(a-1/2)/D_*}\) and divide by the positive prefactor.
The limit is now independent of \(a\), with parameter derivative
zero. Rouché on a fixed enclosing circle and small disjoint disks
at the limiting zeros counts and isolates any fixed number of
initial roots. Conjugation gives reality. Implicit differentiation
in this variable gives \(o(1)\) velocity, so in the \(s\)-variable
\[
 \lambda_i(a)=\frac{\rho_i}{D_*}e^{(1/2-a)/D_*}(1+o(1)),\qquad
 \frac{d}{da}\log\lambda_i(a)=-1/D_*+o(1).
\]
In particular \(x_{n+j,i+1}/x_{n,i}\to e^{-\delta}\rho_{i+1}/\rho_i>1\).
The derivative gives strict decrease throughout the window.

Combining this case with (1) by subsequences, whenever
\((\log n)^{3/2}=o(j)\) and \(j=O(\sqrt{n\log n})\), all
\(1\le i\le C(1+D_0)\) satisfy both strict inequalities in (1)
and, uniformly over \(n\le v<w\le n+j\),
\[
       \log\frac{x_{v,i}}{x_{w,i}}
             =(1+o(1))\frac{(w-v)j}{n(1+W(n))}.
\]
