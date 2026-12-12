# Uniform interlacing with an unbounded singleton weight

Fix \(j\ge4\), write \(p=j-1\), and put
\[
 A(z)=cz+\sum_{k=2}^{p}a_k z^k/k!,\quad
 B(z)=\sum_{k\ge j} z^k/k!,\quad
 P_n(t)=n![z^n]e^{A+tB}.
\]
Let \(c\ge c_0>0\) be arbitrary, and let \((a_2,\ldots,a_p)\)
range in a fixed compact subset of \((0,\infty)^{p-1}\).

**Theorem.** There exists \(N\), independent of these weights, such
that for \(n\ge N\) the row \(P_n\) has simple negative roots and
\(P_n\prec P_{n+\ell}\) for every \(1\le\ell\le j\).

**Corollary.** For each fixed \(j\ge4\), with \(a_2=\cdots=a_p=1\),
the set of singleton weights \(c\ge1\) giving strict interlacing in
every row and at all distances \(1,\ldots,j\) is

* \([1,\infty)\) for \(4\le j\le8\),
* \((c_j,\infty)\) for \(j\ge9\), with \(1<c_j<\infty\) algebraic.

More generally the all-row test for the weight family in the theorem
reduces to finitely many rows. For nonincreasing fixed short weights
and \(c\ge a_2\), the [finite ray theorem](ordinary-new.md) gives a
ray whose boundary, if present, is a transverse adjacent contact.

Indeed the uniform theorem leaves only finitely many pairs, so it
suffices to test a prefix through \(N+j\). The finite ray theorem
applies to that prefix. At ordinary weights use the existing
[classification and interlacing theorem](../../../../papers/editions/large-blocks/large-blocks.tex).
For [every \(j\ge9\)](../../../../papers/editions/large-blocks/large-blocks.tex#L211-L216)
there is a nonreal root at \(c=1\), which persists off
the real axis on a neighborhood of 1. This gives the strict lower
bound on \(c_j\). This argument gives neither an effective \(N\)
nor numerical values of \(c_j\).

## A simultaneous test on the negative axis

The proof adapts the circle and fold arguments in the
[fixed-threshold proof](../../../../papers/editions/large-blocks/large-blocks.tex#L834-L1288).
Its global angular input is the [Fourier comparison](ordinary-fourier.md)
showing that
\(\Re B(Re^{iq})\) has a unique minimum on \(0\le q\le\pi\) at its
first positive stationary angle \(q_B(R)<\pi/j\). The uniform theorem
uses no finite verification. Only the numerical split between 8 and 9
in the corollary uses the previous classification.

Set \(t=-x<0,\ F=A-xB,\ D=z\partial_z\). For each choice of weights
it suffices to exclude simultaneous zeros
\[
 [z^n]e^F=[z^n]g(z)e^F=0,\qquad
 g=B\quad\text{or}\quad g=z^{-\ell},\ 1\le\ell\le j.              \tag{1}
\]
The first choice tests a multiple real root, the others test contacts.
If (1) is impossible uniformly at large orders, fix any such \(n\)
and decrease \(c\) from a large value. Under \(t\mapsto c^jt\)
and division by \(c^n\) the limit is the strict rod family with
exponent \(z+t z^j/j!\), as proved in the finite ray argument.
The degree is constant and the leading and constant coefficients are
positive on every compact parameter interval. Real roots can leave
the axis only through a multiple root. The order of two real lists
can change only at a contact. Thus (1) suffices without counting
phase cells or numbering roots.

Suppose to the contrary that (1) holds on a sequence \(n\to\infty\)
with the same choice of \(g\). We may take subsequences freely. At
the first zero in (1) adding an arbitrary constant to \(g\) and
multiplying by a nonzero scalar do not affect the second zero.
There are two other exact replacements we use:
\[
 \begin{aligned}
 B&\ \rightsquigarrow\
     A'(z)-x z^p/p!-(n+1)/z,\\
 z^{-j}&\ \rightsquigarrow\
     z^{-j}\left(DA(z)-x\{DB(z)-z^j/(j-1)!\}\right).
 \end{aligned}                                                     \tag{2}
\]
For the first, use \(B'=B+z^p/p!\) and
\([z^n]F'e^F=(n+1)[z^{n+1}]e^F\). For the second apply
\([z^{n+j}]DF e^F=(n+j)[z^{n+j}]e^F\). In the small-radius
case we also use
\[
 B\ \rightsquigarrow\ DA+x(jB-DB),                                \tag{3}
\]
by applying \(D\) at order \(n\). In (2) and (3) only the vanishing
of the indicated integrals is asserted.

## The first saddle

Use the first saddle \(z_*=Re^{iq}\), where \(DF(z_*)=n\), taking
the smaller real saddle with \(D^2F(R)\ge0\) when it exists, and
otherwise the upper saddle at \(0<q<q_B(R)\). In particular
\[
 q+R\sin q<\pi,\qquad \Re D^2F(z_*)>0\quad(q>0).
\]
Here is why the construction in the
[first-saddle lemma](../../../../papers/editions/large-blocks/large-blocks.tex#L1600-L1710)
allows the varying short weights. Put \(V=\Im DB,\ U=\Im DA\).
For \(R\le j\) that lemma gives \((V/\sin(jq))'<0\), primes here
denoting angular differentiation. Each \(\sin(kq)/\sin(jq)\)
increases on the first sector for \(k<j\). For \(R\ge j\), write
\(W=\Im(ze^z)\), \(U_0=\sum_{k=1}^p R^k\sin(kq)/(k-1)!\).
There \(V=W-U_0\) and the same lemma gives
\((\log W)'< k\cot(kq)\) for every \(k<j\) before the first
boundary. Thus \(W/U\) decreases and \(1-U_0/W\) decreases,
and their product \(V/U\) decreases strictly while positive.
This also gives the simple crossing at \(q_B\).

The ratio \(D^2A(R)/D^2B(R)\) decreases from infinity to zero by
the ordered supports. For fixed \(x,c,a_k\), take \(q=0\) until
this ratio reaches \(x\), then solve \(U=xV\). The real index \(DF\)
increases continuously from zero to infinity, since its derivative
with respect to \(\log R\) on the nonreal branch is
\(\lvert D^2F\rvert^2/\Re D^2F\). At infinity on that branch
\(q+R\sin q\to\pi\) by \(xW=U+xU_0\), so \(DF\sim xRe^{R\cos q}\).
This gives the asserted saddle for each member of the sequence.

For bounded \(R\) use angular variable \(u=\theta\) and put \(h=1\).
For \(R\to\infty\) use \(u=R\theta,\ h=R\). Set \(y=hq\) and
\[
 \phi(u)=F(Re^{iu/h})-F(R)-inu/h,\qquad H(u)=\Re\phi(u).
\]
The Cauchy integrals have common phase \(\phi\), with multipliers
1 and \(g(Re^{iu/h})\). We give the amplitude and separation
estimates before treating the possible coalescence \(y\to0\).

## Bounded radii

Pass to \(R\to R_0\ge0\) finite. With \(T=cR+xD^2B(R)\) we have
\(T\to\infty\) because \(n\le DA(R)+xDB(R)\).
Let \(cR/T\to a,\ xD^2B(R)/T\to b=1-a\).
Uniformly with all fixed derivatives on compact complex disks the
real height on the circle, analytically extended by its cosine
series, has the limit
\[
 \frac{H(u)}T\longrightarrow
 a(\cos u-1)-b\,\frac{\Re B(R_0e^{iu})-B(R_0)}{D^2B(R_0)}.       \tag{4}
\]
At zero radius the quotient means \((\cos(ju)-1)/j^2\).
All phase derivatives of order at least two on such disks are
\(O(T)\).

If \(R_0>0\), the only maxima of (4) are the limiting first pair
\(\pm y_0\), merged when \(y_0=0\). Indeed the first-arc ratio
argument applies to the linear short term alone, and past \(q_B\)
both the linear term and the negative tail are bounded by their
values at \(q_B\), strictly for positive coefficients. At a real
maximum \(a\ge b\); strict loss off zero also follows from
\(1-\cos(ku)\le k^2(1-\cos u)\), strict for \(k>1\) and
\(0<|u|\le\pi\). If positive critical angles tend to zero, then
\(H'(y)=H'(0)=0\) and the differentiated limit (4) force \(a=b\).
For \(a=0\) the limiting angle is the first tail minimum.
A positive limiting angle has strictly negative
second height derivative, including the pure-tail case by the
simple crossing at \(q_B\). For \(R_0=0\) the same statements
follow from (4) when \(a>0\), since the first minimum of
\(\cos(ju)\) occurs at \(\pi/j\) and the linear term decreases.
All separated arcs then lose \(\gg T\).

At a positive limiting angle in these cases the two multipliers can
be made linearly independent on the conjugate saddles. For a shift
use \((R/z)^\ell\), whose imaginary part is nonzero in the limit.
For \(B\) use \(B/B(R)\). At \(R_0>0\), \(\Im B>0\) even at \(q_B\):
in the beta integral formulas for \(DB\) and \(B\), the mean argument
of the factor \(e^{vz}\) under weight \((1-v)^{j-1}\) is strictly
smaller than under \((1-v)^{j-2}\). Pair \(v>w\) with \(w>v\)
in the imaginary part of the product with the conjugate to see
this from \(\sin((v-w)\Im z)>0\) for \(v>w\). Both arguments lie
in \((0,\Im z)\); the latter, plus \(jq\), reaches \(\pi\) at
\(q_B\). At \(R_0=0,\ a>0,\ y_0>0\) use \(0<jy_0<\pi\).
The normalized multipliers and their angular derivatives are bounded.

### Small radii with a pure-tail limit

Now \(R\to0,\ a=0,\ y\to\pi/j\). Set
\(X=xR^j/j!\), so \(X\sim T/j^2,\ n\sim jX\). Put \(d=cR+XR\).
The upper and lower principal angles win when \(d\to\infty\).
Indeed, up to an additive constant the height is
\[
 -X\cos(ju)+cR\cos u-\frac{XR}{j+1}\cos((j+1)u)
       +O(R^2+XR^2).
\]
This holds with two derivatives. Each peak near
\(\alpha=(2k+1)\pi/j\) moves by \(O(d/X)=o(1)\). Its height is
\(X+(cR+XR/(j+1))\cos\alpha+o(d)\) since \(d^2/X=o(d)\).
Every secondary peak has relative integral \(O(e^{-\delta d})\):
its real curvature is \(\le-\delta X\) in a fixed neighborhood,
giving the same \(O(X^{-1/2})\) width as the principal peaks.
The rest loses \(\gg X\). Here and below \(\delta>0\) may change.

Shifts \(\ell<j\) retain nonzero limiting imaginary parts.
For \(\ell=j\) use the second replacement in (2), multiplied by
\(R^j/d\). Its values on the circle equal
\[
 \frac{cR\,e^{i(1-j)u}-XR\,e^{iu}}d+o(1).
\]
For the derivative use (3) divided by \(d\), giving
\[
 \frac{cR\,e^{iu}-XR\,e^{i(j+1)u}/(j+1)}d+o(1).
\]
The respective imaginary parts at the upper principal saddle
are negative and positive, bounded away from zero. The errors are
uniform with one derivative.

If \(d\) stays bounded use the reciprocal formula instead. Set
\[
 n=jm+s,\quad 0\le s<j,\quad \lambda=c+m/(j+1),\quad
 v=mj!\lambda^j/x,\quad J(z)=j!B(z)/z^j .
\]
Fix \(s\) along the sequence. Then \(v\asymp(\lambda R)^j=O(1)\).
After division of \([z^n]e^F\) by \((-x/j!)^m\lambda^s/m!\)
the exact polynomial is
\[
 Q_{m,s}(v)=\sum_{i=0}^m
 \frac{(m)_{\underline i}}{m^i}(-v)^i
 [w^{ji+s}]e^{A(w/\lambda)}J(w/\lambda)^{m-i}.
\]
It tends locally uniformly to
\(S_s(v)=\sum_{i\ge0}(-v)^i/(ji+s)!\). Indeed \(J'(0)=1/(j+1)\)
and the analytic factor tends to \(e^w\) at fixed \(i\), staying
bounded on any fixed circle \(|w|=M\) for all \(i\le m\). Cauchy's
estimate with \(M^j>\sup|v|\) gives dominated convergence.
The [cyclic exponential-section lemma](../../../../papers/editions/large-blocks/large-blocks.tex#L850-L893)
gives simple positive zeros, disjoint across distinct residues.
This excludes a derivative contact by convergence of derivatives
at the limiting zero \(v_*>0\), and every shift \(\ell<j\) by the
distinct residue of the later row, whose scaled argument tends to
the same \(v_*\).

For \(\ell=j\), divide \([z^{n+j}]e^F\) by
\((-x/j!)^{m+1}\lambda^s/(m+1)!\) with the *same* \(\lambda,v\).
The new sum has numerator \((m+1)_{\underline i}\), unchanged
denominator \(m^i\), and one extra factor \(J(w/\lambda)\).
If \(m/((j+1)\lambda)\to\gamma\in[0,1]\), then \(m\) times the
difference of the sums tends locally uniformly to
\[
 vS_s'(v)+\gamma\{jvS_s'(v)+sS_s(v)\}.
\]
Indeed \((m+1)_{\underline i}-(m)_{\underline i}
=i(m)_{\underline{i-1}}\) and \(m(J(w/\lambda)-1)\to\gamma w\).
The extra bounds \(O(1+i)\) on the Cauchy majorant remain summable,
including the term \(i=m+1\) by the falling-factorial difference.
At \(v_*\) the displayed expression is nonzero. This rules out (1)
throughout the bounded-\(d\) case.

## Large radii

Let \(R\to\infty\), so \(h=R\), and set
\[
 L=D^2A(R)/R^2\asymp c/R+R^{p-2},\qquad \Lambda=xe^R .
\]
In particular \(L\gg R\). Here \(y=Rq\le\pi+o(1)\), since
\(q+R\sin q<\pi\). On bounded \(u\)-disks, up to a purely imaginary
linear term the phase is
\[
 -Lu^2/2-\Lambda(e^{iu}-1)+O((L+\Lambda)/R).
                                                                    \tag{5}
\]
This and its differentiated forms follow by Taylor expansion, as
\(R(e^{iu/R}-1)=iu+O(1/R)\) and \(x\sum_{k=0}^pR^k/k!\)
is \(o(\Lambda/R)\). The real height error is even, so its first
derivative at bounded real \(u\) is \(O((L+\Lambda)|u|/R)\).

If \(\Lambda/L\to b<\infty\), take \(T=L\). The limiting height
is \(-u^2/2+b(1-\cos u)\). At \(y=0\), the curvature condition
gives \(b\le1\). Along positive \(y\) the stationary equation after
division by \(y\) gives \(1=b\operatorname{sinc}y_0\) at its limit.
Thus the limiting maxima are the indicated pair or the origin:
outside \([-\pi,\pi]\) reflection into that interval decreases
\(u^2\), and sinc decreases strictly on \([0,\pi]\).
A positive \(y_0\) gives strictly negative second height derivative.
To check the separated arcs, for \(Y\le |u|\le\pi R/p\) the loss
\(A(R)-\Re A(Re^{iu/R})\) is at least \(\delta L u^2\). Beyond
this range the two highest powers, with no common angular period
inside \(0<|\theta|\le\pi\), and the linear term give a loss
\(\gg cR+R^{p-1}\gg LR\). The exponential can gain at most
\(2\Lambda\). Choose \(Y\) large after fixing a bound on
\(\Lambda/L\). On bounded \(u\)-intervals away from the limiting
maxima use (5). This gives loss \(\gg L\) on all separated arcs.

If \(\Lambda/L\to\infty\), take \(T=\Lambda\). The real saddle is
impossible, and the stationary equation implies
\[
 y\to\pi,\qquad |y-\pi|=O(L/\Lambda+1/R).
\]
Indeed (5) gives \(\operatorname{sinc}y=O(L/\Lambda+1/R)\).
Near \(y\) the real second derivative is at most \(-\delta\Lambda\).
The real exponent has upper envelope
\[
 \Re(A(z)+x\textstyle\sum_{k=0}^p z^k/k!)
          +\Lambda e^{R(\cos(u/R)-1)},\qquad z=Re^{iu/R}.
\]
At \(y\) the excess of this envelope is
\(O(\Lambda(L/\Lambda+1/R)^2)=o(L+\Lambda/R)\).
Between \(y\) and \(2\pi\) the envelope drops by
\(\gg L+\Lambda/R\), by the quadratic short-term loss and the
change in the real coordinate of \(z\). It continues decreasing
through \(\pi R/p\). Beyond, the exponential in the envelope is
\(O(\Lambda e^{-\delta R})\), while replacing the polynomial part
at \(y\) by its positive-axis value costs \(O(L)+o(\Lambda)\).
Within \([-2\pi,2\pi]\) and away from fixed neighborhoods of
\(\pm\pi\), (5) gives loss \(\gg\Lambda\). Hence all separated
arcs lose at least \(\delta(L+\Lambda/R)\gg\sqrt\Lambda\).

For \(\ell\le j\), take multiplier \((R/z)^\ell\). If \(y_0>0\),
its imaginary part at \(z_*\) has magnitude \(\asymp 1/R\) and its
local \(u\)-derivative is \(O(1/R)\). For the derivative contact
when \(\Lambda/L\) is bounded use \(B(z)/e^R\), tending to
\(e^{iu}\) on bounded disks. A positive \(y_0\) is strictly below
\(\pi\). When \(\Lambda/L\to\infty\), use the first replacement
in (2), subtract its value at \(R\), and divide by \(n/R^2\).
Indeed \(n=\Re DF(z_*)\asymp cR+R^p+\Lambda R\) since \(y\to\pi\).
On bounded \(u\)-disks the nonconstant part of \(A'\) varies by
\(O(R^{p-2})\), the \(xz^p\) term by \(O(xR^{p-1})=o(\Lambda/R)\)
and \((n+1)/z\) by \(O(n/R^2)\). The imaginary part of \(A'(z_*)\)
is nonnegative and the term \(-(n+1)/z_*\) contributes
\(\sim\pi n/R^2\) to the imaginary part. Thus the normalized
imaginary part stays positive and bounded away from zero and the
local derivative is bounded. In all cases these centered multipliers
on the full circle grow at most polynomially in \(T\).

## Local integrals and the fold

For a separated nonreal pair with \(y\to y_0>0\), the estimates
above give \(\Re\phi''(y)\le-\delta T\) and bounded derivatives
through third order after division by \(T\). Center the multiplier by
subtracting its real part at the saddle and dividing by the imaginary
part there. It then has value \(i\) at \(y\) and bounded local
derivative. The upper Gaussian integral with multiplier 1 is
\[
 Z(1+o(1)),\qquad Z=e^{\phi(y)}\sqrt{2\pi/(-\phi''(y))}.
\]
The centered one is \(iZ+o(|Z|)\). This follows by scaling by
\(T^{-1/2}\) and the local negative quadratic bound. The lower
integrals are the conjugates. The separated arcs are negligible by
the losses above, including the width estimate for secondary peaks
at small radii. Thus simultaneous zeros would force both real and
imaginary parts of \(Z/|Z|\) to tend to zero. An isolated real
maximum with strictly negative limiting second derivative instead
gives a positive leading Gaussian for the first coefficient alone.

It remains that \(y\to0\) and \(\phi''(0)/T\to0\). Equations (4)
and (5) yield, on a fixed small complex disk,
\[
 \phi(u)=i A_1u-Ku^2/2+i C_3u^3/6-C_4u^4/24+O(T|u|^5),
 \quad C_3,C_4\asymp T,\quad C_3,C_4>0.                           \tag{6}
\]
All displayed coefficients are real. At bounded radii \(a=b=1/2\)
and the positive signs follow because
\(D^rB(R)/D^2B(R)\ge j^{r-2}\) for \(r=3,4\), while the short part
has limiting exponent 1. At large radii \(\Lambda/L\to1\) and
both signs follow from (5). The analytic bounds give differentiated
Taylor remainders. At \(y=0\) we have \(A_1=0,\ K\ge0\). For \(y>0\)
the real and imaginary parts of \(\phi'(y)=0\) give
\[
 K=-C_4 y^2/6+O(Ty^4),\qquad A_1=-C_3 y^2/2+O(Ty^4).
\]
Near zero each multiplier can, by a real affine change, be normalized
to \(G(u)=iu+O(u^2)\), uniformly on a complex disk. For shifts use
\((1-(R/z)^\ell)h/\ell\); for the derivative use
\((B(z)-B(R))h/DB(R)\). The full-circle bounds remain polynomial.

If \(y=0,\ K/T^{2/3}\to\infty\), the real loss on a small interval
is at least \(Ku^2/2+\delta Tu^4\) by evenness. The positive
Gaussian approximation at width \(K^{-1/2}\) follows as
\(T/K^{3/2}\to0\). If \(y=0,\ K=O(T^{2/3})\), or if \(y>0\)
and \(Ty^3=O(1)\), set \(\epsilon=T^{-1/3}\) and pass to limits
\[
 A_1\epsilon\to A_*,\quad K\epsilon^2\to B_*\ge0,\quad
 C_3\epsilon^3\to C_*>0.
\]
Translate a fixed small interval \([-\eta,\eta]\) to
\(\Im u=\epsilon\), with the two short connectors. For
\(u=s+i\epsilon,\ |s|\le\eta\), (6) gives
\[
 \Re\phi(u)\le C-\delta T^{2/3}s^2-\delta T s^4 .
\]
Indeed the cubic supplies \(-C_3\epsilon s^2/2\), the quartic
supplies \(-C_4 s^4/24\), and the possible positive quadratic
error from \(K<0\) is \(O(T^{1/3}s^2)\). The connectors lose
\(\gg T\) for fixed small \(\eta\). Put \(u=\epsilon w\).
After scaling the second multiplier by \(1/\epsilon\), dominated
convergence gives the two limits \(J(A_*),J'(A_*)\), where
\[
 J(a)=\int_{\mathbb R+i}\exp(iaw-B_*w^2/2+i C_*w^3/6)\,dw .
\]
They cannot both vanish. Integration by parts yields
\(aJ+B_*J'-C_*J''/2=0\). Uniqueness of this linear differential
equation would force \(J\equiv0\), contrary to uniqueness of the
Fourier transform of the nonzero integrable density on the translated
line.

Finally suppose \(y>0,\ Ty^3\to\infty,\ y\to0\). Use the upper
path \(u=y+(1+i\delta_0)w,\ -y\le w\le\eta-y\),
\(\delta_0=1/2\), together with its reflection \(u\mapsto-\bar u\)
and connectors back to \(\pm\eta\). At the common central point
\(u=-i\delta_0 y\) the paths join. Taylor expansion about \(y\)
gives
\[
 \Re(\phi(u)-\phi(y))
 = C_3w^2\left[-\delta_0 y-(3\delta_0-\delta_0^3)w/6
               +O(y^2+y|w|+w^2)\right]
 \le-\delta T w^2(y+|w|).
\]
Use \(|w|\le y\) for \(w<0\). On the connector \(u=\eta+iv\)
with \(0\le v\le\delta_0\eta\), the derivative of the real height
in \(v\) is \(-C_3(\eta^2-v^2)/2+O(T\eta^3)+o(T)\), strictly
negative for small fixed \(\eta\) and large \(n\). The original
endpoint already loses \(\gg T\).
At width \((Ty)^{-1/2}\) the resulting Gaussian has nonzero
complex amplitude since \(\phi''(y)=i C_3 y+O(Ty^2)\) and the
tilted quadratic has strictly negative real part. Its cubic error
on bounded scaled intervals is \(O((Ty^3)^{-1/2})\), and the
distance to the joining point in scaled units tends to infinity.
Center \(G\) by its real part at \(y\) and divide by
\(\Im G(y)\sim y\). Its variation is \(O(|w|/y)\), tending to zero
on this scale and dominated by a linear function of the scaled
distance. The two conjugate Gaussian argument applies again.
The full-circle factor \(1/y\) is harmless since \(1/y=O(T^{1/3})\).
This excludes the final possibility in (1) and proves the theorem.
