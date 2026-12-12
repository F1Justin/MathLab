# Threshold three with two free short-block weights

Let \(c\ge c_0>0\), \(0<b_0\le b\le b_1<\infty\) and
\[
 P_n(c,b,t)=n![z^n]\exp(cz+bz^2/2+tB(z)),\qquad
 B(z)=e^z-1-z-z^2/2 .
\]
Use \(f\prec g\) for strict interlacing of simple negative roots in
which the last root on the right belongs to \(g\).

**Theorem.** There exists \(N=N(c_0,b_0,b_1)\) such that
\(P_n\prec P_{n+\ell}\) whenever \(n\ge N\) and \(1\le\ell\le3\).
The cutoff is uniform on the entire indicated set of weights.

Thus the [finite ray criterion](ordinary-new.md) applies to **all**
rows of this family with \(c\ge b\) after testing a finite prefix. Here take
\(c_0=b_0\) and test through row \(N+3\).
For fixed \(b\), the successful set on that half-line is either
\([b,\infty)\) or \((c_*,\infty)\), with \(c_*\) a root of an
adjacent resultant in that prefix. For algebraic \(b\) the endpoint
is algebraic. This proof does not locate \(N\) or decide the endpoint
at \(b=c=1\).

## Proof

We extend the [uniform contact argument](ordinary-contact.md) to
\(j=3\). Set \(A(z)=cz+bz^2/2,\ F=A-xB,\ x>0\).
As in that argument it suffices to exclude along any sequence
\(n\to\infty\) a simultaneous vanishing
\[
 [z^n]e^F=[z^n]g(z)e^F=0,\qquad
 g=B\quad\hbox{or}\quad g=z^{-\ell},\quad 1\le\ell\le3.           \tag{1}
\]
Indeed the first choice rules out a multiple negative root and
the other choices rule out contacts. For fixed \(n,b\) start at
large \(c\), where the rescaling \(c^{-n}P_n(c,b,c^3t)\) tends to
\(n![z^n]\exp(z+tz^3/6)\). Its strict comparisons follow by the
two-term recurrence in the finite ray argument. Degrees, leading
coefficients and values at zero cannot degenerate as \(c\) decreases
on a compact interval. This continuation needs no order restriction
between \(b\) and \(c\).

Take the first saddle \(Re^{iq}\) of \(F(z)-n\log z\), including
the real branch, as in the uniform contact proof. The first-saddle
construction there uses only \(1\le h<j\) for the short powers,
the [angular comparison](ordinary-fourier.md), and the
[first-sector inequalities](../../../../papers/editions/large-blocks/large-blocks.tex#L1600-L1719)
valid for \(j\ge2\). Its bounded-radius proof, including the
reciprocal series when \(R\to0\), applies verbatim with \(j=3\).
In particular the short terms beyond \(cz\) in the small-radius
expansion are \(O(R^2)\) with all fixed angular derivatives.
The bounded-radius fold argument uses \(j>1\).

The remaining case is \(R\to\infty\). Put
\[
 \begin{gathered}
 u=R\theta,\quad y=Rq,\quad z=Re^{iu/R},\qquad
 \phi(u)=F(z)-F(R)-inu/R,\quad H=\Re\phi,\\
 L=c/R+2b,\qquad \Lambda=xe^R,\qquad M=L+\Lambda/R,\qquad
 d=c+bR-n/R .
 \end{gathered}                                                     \tag{2}
\]
Here \(L\ge 2b_0\) can stay bounded. Also \(0\le y\le\pi+o(1)\)
by \(q+R\sin q<\pi\) on the upper branch. On fixed complex disks,
with all fixed derivatives, we have
\[
 \phi(u)=idu-Lu^2/2-\Lambda(e^{iu}-1)
        +\frac{\Lambda}{2R}u^2 e^{iu}
        +O(L/R+\Lambda/R^2).                                     \tag{3}
\]
This follows by expanding \(z-R=iu-u^2/(2R)+O(R^{-2})\).
The correction \(x(z+z^2/2-R-R^2/2)\) is exponentially small
relative to \(\Lambda\). The real part of (3) without its linear
term is even. The error in the first derivative of the real part
therefore has an extra factor \(O(|u|)\) on fixed real intervals.

Pass to subsequences for the following alternatives.

* If \(\Lambda=O(L)\), then \(d=O(L)\) by \(\phi'(y)=0\).
* If \(\Lambda/L\to\infty\), the real branch is impossible by its
  curvature condition. The real part of \(\phi'(y)=0\) gives
  \(\operatorname{sinc}y=O(L/\Lambda+1/R)\), hence
  \(y=\pi+O(L/\Lambda+1/R)\). The imaginary part gives
  \(d=-\Lambda+O(M)\).

In either case \(n/R^2\asymp M\) by (2). This permits the same
normalized local multiplier in all regimes. For the shifts use
\[
 G(u)=\frac{R}{\ell}(1-e^{-i\ell u/R}).
\]
For \(B\) use
\[
 J(z)=A'(z)-xz^2/2-(n+1)/z,\qquad
 G(u)=\frac{J(z)-J(R)}{b-xR+(n+1)/R^2}.
\]
Indeed \(B'=B+z^2/2\) and coefficient differentiation give
\([z^n]J e^F=x[z^n]B e^F\). The denominator is comparable to
\(M\), since \(xR=o(\Lambda/R)\). Both multipliers satisfy
\[
 G(0)=0,\quad G'(0)=i,\quad G(u)\longrightarrow iu
 \ \text{on fixed complex disks},\qquad |G(u)|\le C|u|
 \quad (|u|\le\pi R,\ u\text{ real}).                             \tag{4}
\]
The last estimate follows from \(|e^{iv}-1|\le |v|\) for real \(v\).
Thus (1) forces both integrals
\(\int_{-\pi R}^{\pi R} e^{\phi(u)}(1,G(u))\,du\) to vanish.

### Two estimates for the tails

For \(v=R\sin(u/R)\) and \(w=R(1-\cos(u/R))\) write exactly
\[
 \begin{aligned}
 E(u)&=-(c+x)w-(b+x)v^2+\Lambda(1+e^{-w}),\\
 H(u)&=E(u)-\Lambda e^{-w}(1+\cos v).
 \end{aligned}                                                     \tag{5}
\]
On \(|u|\le\pi R/2\), \((c+x)w+(b+x)v^2\ge\delta L u^2\)
for an absolute \(\delta>0\). On the remainder the loss from
the first term alone is at least \(cR\). For \(\Lambda=O(L)\)
this controls all tails, since \(cR/L\to\infty\) and \(c\ge c_0\).

Now take \(\Lambda/L\to\infty\). At the principal peak
\[
 E(y)-H(y)=O(\Lambda(L/\Lambda+1/R)^2)=o(M).
\]
Uniformly on \(2\pi\le |u|\le\sqrt R\), the differences
\(w(u)-w(y)\) and \(v(u)^2-v(y)^2\) are bounded below by positive
constants times \(u^2/R\) and \(u^2\), respectively. The exponential
\(e^{-w}\) is bounded below there. Therefore
\[
 H(u)-H(y)\le -\delta M u^2-\delta\Lambda(1+\cos v).               \tag{6}
\]
Constants denoted by \(\delta\) may decrease. Since \(dv/du\ge1/2\),
the integral of the second exponential on each unit interval is
\(O(\Lambda^{-1/2})\), by quadratic comparison at odd multiples
of \(\pi\). On \(\sqrt R\le |u|\le\pi R/2\) the loss from \(H(y)\)
is at least \(\delta(Lu^2+\Lambda)\), by comparing the envelope
at \(y\) and at \(u\). Beyond this interval the loss is at least
\(\delta(cR+\Lambda)\) since \(e^{-w}\le e^{-R}\) and \(cR\gg L\)
with \(cR/L\to\infty\). Consequently for either multiplier in (4)
or 1 the normalized absolute tail, divided by
\(e^{H(y)}/\sqrt\Lambda\), on \(U\le |u|\le\pi R\), \(U\ge2\pi\),
is bounded by
\[
 C\sum_{k\ge\lfloor U\rfloor}(1+k)e^{-\delta M k^2}+o(1).
                                                                    \tag{7}
\]
The peak width in (6) matters when \(M\) grows slowly compared
with \(\Lambda\).

### Diverging \(M\)

For \(\Lambda=O(L)\) one has \(L\to\infty\).
The height divided by \(L\) tends on compact sets to
\(-u^2/2+\lambda(1-\cos u)\), where \(\lambda=\lim\Lambda/L\).
For the real branch \(H''(0)\le0\) gives \(\lambda\le1\).
On the nonreal branch pass to \(y\to y_0\in[0,\pi]\).
Divide \(H'(y)=0\) by \(Ly\), using the extra factor of \(y\)
in the derivative error of (3), to get
\(1=\lambda\operatorname{sinc} y_0\). In particular at the fold
the chosen saddle converges to zero.
If \(\lambda<1\) there is a single nondegenerate real maximum.
If \(\lambda>1\) the two maxima solve
\(\operatorname{sinc}u=1/\lambda\) on \([-\pi,\pi]\) and are
nondegenerate. Reflection into this interval excludes further
maxima. At \(\lambda=1\) the cubic and quartic coefficients in
the [fold proof](ordinary-contact.md) satisfy \(C_3/L,C_4/L\to1\)
by (3). The same proof with \(T=L\) now applies. Its hypotheses
are the uniform analytic expansion near the origin, the normalized
linear term (4), and negligible tails, supplied here by (5).
In using that proof the factor \(O(|u|)\) in (4) is integrated
against the Gaussian tail bound on \(|u|\le\pi R/2\) and
against \(e^{-\delta cR}\) beyond. This avoids a global bound
in terms of \(L\) alone.

For \(\Lambda/L\to\infty\), the peaks near \(\pm\pi\) are separated
and \(\Re\phi''(y)\sim-\Lambda\) by (3). On \([-2\pi,2\pi]\)
outside their fixed neighborhoods the loss is \(\gg\Lambda\).
The rest is negligible by (7) with \(U=2\pi\) and \(M\to\infty\).
At the upper peak the two Gaussian integrals are proportional
to \(1,i\pi+o(1)\), with the same nonzero complex amplitude.
The lower peak contributes their conjugates. The two real sums
cannot simultaneously vanish.

### Bounded \(M\) and bounded \(\Lambda\)

Take limits \(L\to L_*>0,\ \Lambda\to\lambda\ge0,\ d\to a\).
Equations (3)–(5) and dominated convergence give the two limits
\(I(a),I'(a)\), where
\[
 \begin{aligned}
 I(a)&=\int_{\mathbb R}
   \exp(iau-L_*u^2/2-\lambda(e^{iu}-1))\,du\\
 &=\sqrt{2\pi/L_*}\,\exp(\lambda-a^2/(2L_*))\,f_q(s),\\
 q&=e^{-1/L_*},\qquad s=\lambda e^{-(a+1/2)/L_*},\qquad
 f_q(s)=\sum_{k\ge0}\frac{(-s)^k q^{k(k-1)/2}}{k!}.
 \end{aligned}
\]
The deformed exponential and the sum over odd peaks in the next
case also occur in the [A355144 analysis](https://github.com/PerAlexandersson/RealRooted/issues/601).
The two multipliers in (4) keep both limits usable with unbounded
singleton weight and independent pair weight.
Expand the last exponential inside the integral and use the Gaussian
Fourier transform. The [deformed exponential](https://arxiv.org/abs/1501.02700)
has no multiple positive root, as can be seen here directly.
One has \(f_q(0)=1,\ f_q'(s)=-f_q(qs)\). If \(s\) and \(qs\) were
zeros, Rolle would give a zero between \(q^2s\) and \(qs\).
Iterating on successive pairs gives a strictly decreasing sequence
whose every second term is at most \(q\) times the preceding
pair's larger term. Its limit is zero, a contradiction.
For \(\lambda=0\) the Gaussian is nonzero. For \(\lambda>0\),
\(ds/da=-s/L_*\ne0\), so \(I,I'\) cannot vanish together.

### Bounded \(M\) and \(\Lambda\to\infty\)

Let \(M\to m>0\) and \(d\bmod 2\to a\bmod 2\).
Here \(d+\Lambda=O(1)\). Every fixed odd peak
\(u_k=(2k+1)\pi\), \(k\in\mathbb Z\), contributes on the scale
\(u=u_k+s/\sqrt\Lambda\). Equation (3) gives, for bounded \(s\),
\[
 \phi(u)-2\Lambda-idu_k=-s^2/2-Mu_k^2/2+o(1).
\]
In each fixed small neighborhood, (5) gives an integrable Gaussian
majorant on this scale because \(v-u=O(R^{-2})\) there and
\(\Lambda=O(R)\). Away from the odd peaks in any fixed interval
there is a loss \(\gg\Lambda\). Since \(H(y)\le2\Lambda\) and
\(M\ge2b_0\), (7) permits passage to the infinite sum. After
multiplication by \(\sqrt{\Lambda/(2\pi)}\,e^{-2\Lambda}\), the
two integrals tend to \(T(a),T'(a)\) with
\[
 T(a)=\sum_{k\in\mathbb Z} e^{-m u_k^2/2}e^{iau_k}.
\]
For a short proof of simplicity set \(Q=e^{-4m\pi^2}\) and
\[
 \Theta(z)=\sum_{k\in\mathbb Z} Q^{k(k+1)/2}z^k,\qquad
 T(a)=e^{-m\pi^2/2+i\pi a}\Theta(e^{2\pi i a}).
\]
The series is holomorphic on \(\mathbb C^\times\), positive at \(1\)
and satisfies \(\Theta(Qz)=(Qz)^{-1}\Theta(z)\). Choose
\(1<r<1/Q\) such that the circle of radius \(r\) misses the zeros.
The circle of radius \(Qr\) also misses them. Its image winds once
less around zero by the functional equation. Thus the annulus
\(Qr<|z|<r\) has exactly one zero counted with multiplicity.
In particular a zero on the unit circle must be simple, excluding
simultaneous vanishing of \(T,T'\).

These cases exclude (1) and complete the proof.

## A finite-order test at an old root

For \(c\ge b>0\) suppose the strict adjacent comparisons are known
through row \(n\) at \(c\). At a root \(t=-x\) of \(P_n\), put
\[
 H(u)=P_{n-1}(c+u,b,-x)/P_{n-1}(c,b,-x),\qquad
 I=\int_0^1 H(u)\,du,\qquad r=H'(0)>0 .
\]
The [Pascal lemma](ordinary-new.md#strict-induction) gives \(H>0\) on \([0,1]\). Indeed the binomial
expansion of \(P_{n-1}(c+u)\) expresses it as the expectation of
\(C_{n-1,K}\) with \(K\sim\mathrm{Bin}(n-1,u)\). This is the
[binomial mixture](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6310932003).
Every such row
precedes \(P_n(c)\). The lag-two comparison gives the sign of \(r\).

The insertion identity in the singleton variable is
\[
 P_{k+1}(c)=(c+x)P_k(c)+(b+x)\partial_cP_k(c)-xP_k(c+1).
\]
Apply it at \(k=n-1,n\), using \(\partial_cP_n=nP_{n-1}\), to get
\[
 xH(1)=c+x+(b+x)r,\qquad
 \frac{P_{n+1}}{nP_{n-1}}=b+x-xI .
\]
Consequently the desired adjacent sign is equivalent to
\[
 \frac{H(1)}{I}<r+\frac{c+x}{b+x}.
\]
It suffices even that \(H'(u)\le r H(u)\) on \([0,1]\). Indeed,
integrating \((uH(u))'\) gives \(H(1)<(1+r)I\). This condition
only tests the logarithmic derivative against its initial value
on a single interval at an old root. In terms of
[Alexandersson's shift determinant](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7183253286),
writing \(P_k(v)=P_k(v,b,-x)\), it is the sign of
\[
 rH(u)-H'(u)=
 \frac{n-1}{P_{n-1}(c)^2}\big(
 P_{n-2}(c)P_{n-1}(c+u)-P_{n-1}(c)P_{n-2}(c+u)\big).
\]
The same sufficient condition thus works with two free weights.
The argument does not establish that sign in every order.

## What the upstream report supplies

The [A355144 report](https://github.com/PerAlexandersson/RealRooted/issues/601#issuecomment-6108976046)
records the all-row splitness theorem and the two certificate ranges
\(8\le n\le399\) and \(n\ge400\).
The [critical-sign issue, under Consumers](https://github.com/PerAlexandersson/RealRooted/issues/1424)
explicitly describes the A355144 product certificate as proved and
identifies strict consecutive interlacing as its direct consequence.
The [assembly audit](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6561885840)
identifies the strict-interlacing lemma used in the proof.

Taking the reported certificate as input gives, at \(b=c=1\),
\[
 P_{n+1}(\rho)\,\rho P'_n(\rho)>0
 \qquad(P_n(\rho)=0,\ n\ge8).
\]
Since the roots are negative, \(P_{n+1}(\rho)/P_n'(\rho)<0\);
the product excludes multiple roots. Alternating signs give one
new root between each two old roots and one to the right. If the
degree increases, the positive leading term gives the remaining root
to the left. The [small rows](../verification/singleton.log) supply the start.
The Pascal and singleton-weight lemma now gives all three strict
comparisons for every \(c\ge1,\ b=1\).

This last deduction cites the reported product certificate. The
[upstream statement](https://github.com/PerAlexandersson/RealRooted/issues/1773)
identifies only splitness as a standalone exported all-rank theorem.
The [downstream source](https://github.com/sqrt-of-2/real-rooted-oeis-proofs/blob/30ec7debd944e2c96c592b1859d0ed5e60f45f6b/ProofsOeis/A355144FinalAssembly.lean)
was inaccessible for direct inspection. The uniform theorem and
finite-order test above use no downstream results.
