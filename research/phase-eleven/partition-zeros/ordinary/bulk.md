# The entire row in the critical band of ordinary set partitions

Let \(P_{n,j}(t)\) count set partitions of an \(n\)-set by the number of
blocks of size at least \(j\). Put \(r e^r=n\), \(r>0\), and suppose
\[
 b_n=j/r^{3/2}\longrightarrow b>0,\qquad j/r=M_n+\alpha_n,\quad
 M_n\in\mathbb Z,\qquad \alpha_n\longrightarrow\alpha.
\]
One may choose the lift locally. Put \(D=\lfloor n/j\rfloor\).
All proportions below use the full degree \(D\), with multiplicities.

The [growing-threshold paper](https://hexagonmath.org/2612.00873v1),
the [angular competition](../../quartic-colouring/threshold/critical-phase.md),
the [half-integer count](../../wide-board-interlacing/threshold/half-integer-count.md)
and the [strict real side](../../row-cones-and-runner-thresholds/threshold/strict-real-region.md)
give the background. Here we count roots across a positive fraction of
all ranks. We work directly with the exponential generating function.
A large marked term localizes the integral near a lattice of angles.
The unmarked term selects which of these angles contribute.

## Two laws

Define the periodic lower envelope
\[
 C(y)=\min_{h,m\in\mathbb Z}\{ b^2h^2+(y+m-h\alpha)^2\}.
 \tag{1}
\]
Each open interval of dominance has a center \(h\alpha-m\).
Merge identical quadratics. At each switch put mass equal to the
increase in center, counting on the real line with period one.
This gives a probability \(\omega\) on \(\mathbb R/\mathbb Z\).
Indeed the slopes after subtracting \(y^2\) are nonincreasing, and the
centers gain one over a period. Only \(|h|\le1/(2b)\) can contribute,
by comparison with \(h=0\).

**Theorem 1 (all zeros).** Write \(B(z)=\sum_{i\ge j}z^i/i!\).
For each zero \(t\), set \(x=t-1\) and
\[
 V=\frac{\log |x|-\log((n/j)/B(r))}{b_n\sqrt r},
 \qquad y=-\arg(x)/(2\pi)\pmod1.
\]
The empirical distribution of \((V,y)\) tends weakly to
\[
                  {\bf1}_{v>0}e^{-v}\,dv\,\omega(dy).               \tag{2}
\]
Replacing \(x\) by \(t\) preserves the limit. The mass at \(1/2\)
includes any nonreal roots approaching the negative direction.

**Theorem 2 (roots exactly on the line).** For \(y=1/2\), identify
\((h,p)\) with \((-h,-p)\), where \(p=m+1/2\). Let \(\mathcal A\)
be the finite set of minimizing classes in (1) and put \(d=p-h\alpha\).
If the class is unique, the real-root proportion tends to
\[
                          2|d|=1-2\|h\alpha\|.                       \tag{3}
\]
The norms here are distances to the nearest integer. In particular
the nonreal proportion tends to one at a half-integer phase with \(0<b<1/2\).
The proportion of multiple real roots, counted with multiplicity, tends
to zero.

Here is the rule on every tie. Pass to any subsequence along which the
following nonnegative offsets converge in the extended half-line:
\[
 \gamma_{h,p}=\lim\sqrt r\left[
 b_n^2 h^2+(p-h\alpha_n)^2-
 \min_{(k,q)\in\mathcal A}\{b_n^2 k^2+(q-k\alpha_n)^2\}\right].
\]
At almost every \(v>0\) select the unique class minimizing
\[
       \gamma_{h,p}+2bhd(1-v)-\frac{d^2}{b(e^v-1)}.                  \tag{4}
\]
The real roots, in the same normalization as (2), converge along that
subsequence to
\[
                 2|d(v)|e^{-v}\,dv\,\delta_{1/2}(dy).               \tag{5}
\]
Again multiple real roots have negligible mass. Thus the difference of
(2) and (5) is the distribution of the nonreal roots, even at a tie.
Distinct minimizing classes have distinct \(|d|\): equality forces
equal \(|h|\), and a tie of two nearest half-integers at \(h\ne0\)
would cost more than \(1/4\). The difference of two finite scores in
(4) has strictly signed second derivative. We exclude the finitely many radii at which any two finite scores
are equal, including tangencies without a change of minimizer.

For the generic formula no subsequence extraction is needed. At a tie
the offset rule describes all subsequential limits by further extraction.
The angular mass at \(1/2\) is \(2\max_{\mathcal A}|d|\), from the two
one-sided derivatives in (1). In particular the angular law alone
cannot decide how many zeros are exactly real.

## Positive radii and angular localization

Write \(F(x)=P_{n,j}(1+x)/n!=[z^n]\exp(e^z-1+xB(z))\).
Throughout the proof \(v\) ranges in a fixed compact subinterval of
\((0,\infty)\). Use the exact positive saddle
\[
 s=r-v,\quad H(z)=j!B(z)/z^j,\quad \nu=sH'(s)/H(s),\quad
 k=\frac{n-se^s}{j+\nu},\quad Q=e^s/s,\quad u=\log(k/B(s)),\quad
 \Lambda=e^s-1+k-n\log s .
\]
Write \(b_s=j/s^{3/2}\). We have
\[
 \begin{split}
 &k/D=1-e^{-v}+O(r^{-1}),\qquad Q/k=\frac{b_n}{\sqrt r(e^v-1)}+O(r^{-3/2}),\\
 &u'(v)= b_n\sqrt r+O(1),\qquad
 u=\log((n/j)/B(r))+b_n\sqrt r\,v+O(1),\\
 &\Lambda_u=k,\qquad \Lambda_{uu}= (1+o(1))Q/b_s^2.                \tag{6}
 \end{split}
\]
Indeed the coefficient ratios of \(H(s)\) after weighting by \(s^i\)
are at most \(s/(j+1)=O(r^{-1/2})\), so every fixed positive order
logarithmic derivative of \(\log H\) is \(O(r^{-1/2})\) at \(s\)
and in a fixed relative neighborhood. Differentiate the displayed
formulas, using \(k'(v)/D=e^{-v}+O(r^{-1})\) and the saddle equation.
In particular \(u\) increases and tends to infinity there (use
\(j!\ge(j/e)^j\) in \(B(r)\)).

On \(|z|=s\) with \(z=se^{i\theta}\) put \(x=e^{u-2\pi i y}\).
After extracting \(e^\Lambda\), the exponent is
\[
 A(\theta)=e^{s e^{i\theta}}-e^s-i se^s\theta+
 k\left[e^{ij\theta-2\pi i y}\frac{H(se^{i\theta})}{H(s)}
                       -1-i(j+\nu)\theta\right].                      \tag{7}
\]
The integral uses \(d\theta/(2\pi)\). Both real losses are nonnegative.
For any fixed large \(T\), a total loss \(\le TQ\) requires
\(|\theta|=O_T(1/s)\) on \([-\pi,\pi]\), by the factor
\(\exp(-s(1-\cos\theta))\) in the unmarked term. Its cosine then
requires \(s\theta=2\pi h+O_T(s^{-1/2})\) for bounded integer \(h\).
The zeroth term in the positive \(H\)-tilt requires
\(j\theta-2\pi y\) to lie within \(O_T((Q/k)^{1/2})\) of \(2\pi\mathbb Z\).
Consequently only finitely many pairs \(h,m\) are needed, uniformly
for \(0\le y\le1\). Write
\[
 L=2\pi h,\quad w=j(\theta-L/s),\quad
 w_0=2\pi(y+m-h(j/s-M_n)).
\]
Here the integer in the marked phase is \(m+hM_n\).
The relevant \(w_0\)'s are bounded. Include all such pairs in a fixed
finite box, enlarged to include every limiting minimizer. Use disjoint
intervals \(|w-w_0|<\eta\) of sufficiently small fixed radius.
The remainder is \(O(e^{-TQ})\) after normalization. We may take \(T\)
larger than any possible minimal leading loss divided by \(Q\), with a
fixed margin, by the central competitor.

## Local integrals and the tie correction

We give the error estimates because the dominant pair can change
within one row. Regard \(A\) as a function of \(w\), and set
\(Z(w)=k e^{i(w-w_0)}H(se^{i\theta})/H(s)\). This is the multiplier
for differentiation with respect to \(u\) on the fixed coefficient
circle. Up to purely imaginary constants the first three terms of
(7), divided by \(Q\), are
\[
 -\frac{L^2}{2}-\frac{w^2}{2b_s^2}
 -\frac{Lw}{b_s\sqrt s}
 -\frac{i}{\sqrt s}\left(\frac{w^3}{6b_s^3}+\frac{L^2w}{2b_s}\right)
 +O(r^{-1}).                                                        \tag{8}
\]
Indeed \(s(e^{i\theta}-1)=iL+iw s/j-L^2/(2s)-Lw/j+O(r^{-2})\).
Expand the exponential and subtract \(is\theta\) before multiplying by
\(s\). The estimates hold on fixed bounded complex \(w\)-disks, also
after a fixed number of differentiations on smaller disks. The marked
part of (7) is, up to an imaginary constant,
\[
             k(e^{i(w-w_0)}-1-i(w-w_0))+O(Q/r),
\]
since the \(H\)-ratio differs from one by \(O(r^{-3/2})\) and
\(\nu\theta=O(r^{-3/2})\).

There is a saddle \(w_*\) near \(w_0\), with
\[
 w_*-w_0=-\frac Qk\frac{w_0}{b_s^2}+O(r^{-1}),\qquad
 A''(w_*)=-k+O(Q).
\]
This follows by the simple zero of the limiting derivative divided by
\(k\) and Taylor expansion. Move each interval to the horizontal
segment through its saddle, centering its ends at \(w_*\pm\eta\).
The connecting segments have loss \(\gg k\) since \(\eta\) is fixed.
On the segment the real second derivative is \(\le-k/2\). For
\(|w-w_*|\le k^{-1/2}\log k\), the cubic remainder is
\(O(k^{-1/2}\log^3 k)\), and the Gaussian tail outside is smaller than
every inverse power of \(k\) relative to the central Gaussian integral.
Thus for \(F\) and its \(u\)-derivative the contributions of this
interval, including the normalizing factor, are respectively
\[
 \begin{split}
 &G(1+O(k^{-1/2}\log^3 k)),\\
 &G(Z(w_*)+O(k^{1/2}\log^3 k)),\qquad
 G=\frac{\exp(\Lambda+A(w_*))}{j\sqrt{2\pi}\sqrt{-A''(w_*)}} .          \tag{9}
 \end{split}
\]
The square root has positive real part. The derivative estimate uses
\(Z'=O(k)\) in the disk, with derivative here in \(w\). The omitted
part of the original contour costs at most an extra factor \(k\) for
the derivative. Gaussian and endpoint errors are uniform on the
stated compact intervals.

For \(p=y+m\), \(d_n=p-h\alpha_n\), define
\(\mathcal C=-b_s^2\Re A(w_*)/(2\pi^2 Q)\).
The quadratic completion adds
\(Q^2 w_0^2/(2kb_s^4)+O(Q/r)\) to the real exponent at \(w_0\).
Since \(w_0/(2\pi)=d_n-h b_n v/\sqrt r+O(r^{-3/2})\), we get
\[
 \mathcal C=b_n^2 h^2+d_n^2+
 \frac{2b_n h d_n(1-v)-d_n^2/(b_n(e^v-1))}{\sqrt r}
 +O(r^{-1}).                                                        \tag{10}
\]
This is the source of (4). For the real-axis count we also need
\[
 \frac{\Im Z(w_*)}{Q}=
 -\frac{2\pi}{b_s^2}
 \left(d_n+\frac{h b_n(1-v)}{\sqrt r}\right)
 +O(|d_n|/\sqrt r+r^{-1}).                                          \tag{11}
\]
In fact the real part of the marked derivative at the saddle is
\(-\Im Z(w_*)+O(k r^{-1/2}/j)\). In the real part of the unmarked
derivative from (8), replace \(w_*\) by \(w_0\) at a cost
\(O(Q(|d_n|/\sqrt r+r^{-1}))\). Their sum is zero.

## Reading off the angular distribution

Take a further subsequence on which
\(\sqrt r(\alpha_n-\alpha)\to\tau\) in the extended real line.
Outside the finitely many angular switches, distinct pairs can give
the same winning quadratic on an interval only for opposite indices
\(h,-h\) with \(h\ne0\) and \(2h\alpha\) integral. The two limiting
displacements then agree. For displacement \(d\ne0\), (10) gives a
scaled cost difference, after multiplication by \(\sqrt r\), tending
to \(4hd[b(1-v)-\tau]\) for finite \(\tau\); for infinite \(\tau\)
the leading displacement difference dominates. Thus for any fixed
\(v_*>0\) except possibly \(1-\tau/b\), and any \(v\to v_*\),
almost every fixed angle has one contribution separated from the
others by at least a positive constant times \(Q/\sqrt r\) in real
exponent. For all angles the sum in (9) gives the upper bound
\[
 \log|F(e^{u-2\pi i y})|
 \le \Lambda-\frac{2\pi^2 Q}{b_s^2}C(y)+o(Q)
\]
uniformly, with equality up to \(o(Q)\) at these almost-everywhere
angles. The additive errors in the exponent from (9) are \(O(\log n)\)
away from cancellation, negligible even on the finer tie scale.

To obtain the zero count on a fixed log-radius interval take a
sequence of centers \(u_0=u(v_0)\), \(v_0\to v_*\) as above. Denote
the corresponding quantities by subscript zero. For \(z=a+i\theta\)
the subharmonic functions
\[
 \frac{b_{s_0}^2}{Q_0}
 [\,\log|F(e^{u_0+z})|-\Lambda_0-k_0 a\,]
 \longrightarrow U(z)=\frac{a^2}{2}-2\pi^2 C(-\theta/(2\pi))          \tag{12}
\]
converge in local \(L^1\). Indeed \(v-v_0=O(1/\sqrt r)\) on compact
sets, so (6) gives the real quadratic term by Taylor's formula with
integral remainder. We have a locally uniform upper bound \(U+o(1)\)
and convergence on a dense set of full measure. To see the \(L^1\)
claim, cover a compact set by \(O(\epsilon^{-2})\) disks of radius
\(\epsilon\) centered at convergence points. The sub-mean inequality
bounds the mean deficit on each disk by the oscillation of \(U\) there
plus \(o(1)\), and the positive excess tends to zero uniformly. Take
the upper limit first and then let \(\epsilon\) decrease to zero.

Apply \(\Delta/(2\pi)\) in (12). Away from angular switches \(U\) is
harmonic. Each jump of its angular derivative is \(2\pi\) times
the increase in center, in the direction of increasing \(y\) for
the centers. The normalized zero measures therefore converge locally
to \(da\,\omega(dy)\) on the log cylinder. In particular any unit
interval in \(a\), taken half open, gives the angular measure
\((Q_0/b_{s_0}^2)(\omega+o(1))\) weakly; the limiting measure does
not charge its ends. By the sequential statement this is uniform on
closed \(v\)-intervals avoiding the possible exceptional value.
Sum over unit log-radius intervals. The incomplete intervals at the
ends cost \(O(Q)\) by the same local convergence, and
\[
       \frac{Q}{D b_s^2}u'(v)\ \longrightarrow\ e^{-v}.             \tag{13}
\]
This proves (2) on the indicated intervals by Riemann sums. Exhaust
the positive \(v\)-axis omitting the possible exceptional point.
The limiting mass is one, so there is no missing contribution at
that point, at the ends, or outside the range. By (6) the coordinates
\(v\) and \(V\) differ by \(o(1)\) on the compact intervals and
\(|x|\to\infty\) there. This proves the claim for both markings.
The subsequence parameter \(\tau\) does not occur in (2).

## Counting genuine real zeros

At \(y=1/2\) work on a compact \(v\)-interval away from all ties
of finite scores in (4), including tangencies. One conjugate pair dominates by (10), with a gap at
least a positive constant times \(Q/\sqrt r\) to every other term.
The map \((h,m,w)\mapsto(-h,-m-1,-\bar w)\) interchanges them,
and the positive-real-part square roots in (9) are conjugate.
Write \(\phi=\arg G\) continuously for one member. The derivative
of its full exponent along \(u\) is \(Z(w_*)\): in the variable
\(z=s e^{i\theta_*}\) the exponent is
\(e^z-1-e^u B(z)-n\log z\), stationary in \(z\).
The logarithmic derivative of the Gaussian prefactor is \(O(1)\).
For detail, the second derivative in \(w\) equals
\(-[(z+z^2)e^z-e^u(z\partial_z)^2 B(z)]/j^2\).
The differentiated saddle equation gives
\(|d\log z/du|=O(1/j)\), since the denominator has size
\(\asymp k j^2\) and the numerator is \(O(kj)\).
The third logarithmic derivative of the exponent has size
\(O(s^3 e^s+kj^3)=O(kj^3)\), by the same \(H\)-bounds.
These estimates prove the prefactor claim. Hence
\(\phi'=\Im Z(w_*)+O(1)\), with prime in \(u\).

If \(d\ne0\), (11) gives a fixed sign for \(\phi'\) and magnitude
asymptotic to \(2\pi Q|d|/b_s^2\). If \(d=0\), take a further
subsequence with \(\sqrt r\,d_n\) converging in the extended line.
Here \(h\ne0\). Omitting at most one more value of \(v\), namely
the zero of \(\lim\sqrt r\,d_n+h b(1-v)\) when the limit is finite,
(11) gives fixed sign, magnitude \(\gg Q/\sqrt r\), and \(o(Q)\).
The omitted value has zero mass by (2).

By (9), \(f=F(-e^u)/(2|G|)\) satisfies, uniformly on each such interval,
\[
 f=\cos\phi+O(k^{-1/2}\log^3 k),\qquad
 f'=-\phi'\sin\phi+O(k^{1/2}\log^3 k).
\]
Here \((\log |G|)'=\Re Z(w_*)+O(1)=O(k)\), so the normalization
does not enlarge the stated error order. The derivative error is \(o(Q/\sqrt r)\). Each complete passage within
\(\pi/6\) of an odd multiple of \(\pi/2\) has exactly one zero, simple
by the derivative bound. Outside those passages there are none. Thus
the count differs from \(\int|\phi'|du/\pi\) by \(O(1)\).
Use (13), then exhaust the line as for (2). The all-root law bounds
every omitted interval, including neighborhoods of all ties. The
constant coefficient of \(P\) is positive for large \(j\), and positive
coefficients exclude nonnegative zeros. This proves (3)–(5).

## The real/nonreal boundary

For \(0<\alpha<1\) let \(b^2=\alpha(1-\alpha)\).
At \(y=1/2\) only \(h=0\) and \(h=1\) contribute up to conjugation,
with representative \(p=1/2\) in each class. Indeed the possible
saving of index \(h\) is
\(\|h\alpha\|(1-\|h\alpha\|)\le |h|\alpha(1-\alpha)\), by
subadditivity of distance and monotonicity up to \(1/2\).
If \(|h|\|\alpha\|\ge1/2\) the right side is already at least \(1/4\).
Write
\[
 c=\lim\sqrt r\, [b_n^2-\alpha_n(1-\alpha_n)],\qquad
 g(v)=b(1-2\alpha)(1-v)+\frac{b}{e^v-1}.
\]
For any extended limit \(c\), the **nonreal proportion** tends to
\[
            2\|\alpha\|\int_{\{v>0:\ c+g(v)<0\}}e^{-v}\,dv.           \tag{14}
\]
This follows by subtracting the two scores in (4), or directly from
(10) when \(c\) is infinite.

* For \(\alpha<1/2\), \(g\) decreases from \(+\infty\) to \(-\infty\).
  Every finite \(c\) gives the tail beyond a single crossing. The
  [first failure scale](../../row-cones-and-runner-thresholds/threshold/first-half-boundary-constant.md)
  has a logarithmic shift and lies beyond this positive-proportion scale.
* At \(\alpha=1/2\) the answer for finite \(c\) is
  \(-2c/(1-2c)\) if \(c<0\), and zero otherwise.
* For \(\alpha>1/2\), \(g\) has a unique minimum at \(v_*\), with
  \((2\alpha-1)(e^{v_*}-1)^2=e^{v_*}\).
  Write \(c_*=-g(v_*)\). This is the constant in the
  [second-half boundary theorem](../../row-cones-and-runner-thresholds/threshold/first-half-boundary-constant.md#the-next-constant-on-the-second-half).
  Below it a single bounded interval contributes for each finite \(c\).
  As \(c\uparrow c_*\) the proportion is asymptotic to
  \[
            4\|\alpha\|e^{-v_*}\sqrt{2(c_*-c)/g''(v_*)}.
  \]
  This is a statement about the limiting proportion as a function of
  the scaled parameter.

All values in \([0,2\|\alpha\|]\) occur at the **same** limiting
\((b,\alpha)\). Indeed (14) is continuous from the extended parameter
line onto this interval. To realize finite \(c\), take \(T=m+\alpha\)
for positive integers \(m\to\infty\), \(j\) nearest to
\(T^3/b^2-cT^2/b^3\), \(r_0=j/T\), and \(n\) nearest to \(r_0 e^{r_0}\).
Then \(r-r_0=O(e^{-r_0})\), \(j/r=T+o(r^{-1})\), and
\(b_n^2=T^3/j+o(r^{-1})\), giving the required limit.
Replace the second term in the rounding prescription by
\(\mp T^{5/2}\) for \(c=\pm\infty\).
A vanishing proportion alone does not decide whether the row has
any nonreal zeros.

## Residual real roots at a half-integer phase

Let \(\alpha=1/2,\ 0<b<1/2\), \(\epsilon_n=1/2-\alpha_n\).
The nonreal proportion tends to one, yet the number of simple negative
roots is
\[
                   \Omega_b\big(D(|\epsilon_n|+r^{-1/2})\big).
\]
In fact write \(R_n(K)\) for the simple real roots counted in the exact
log-radius interval \(u(K)\) for a compact interval \(K\subset(0,\infty)\).
If \(\sqrt r\,\epsilon_n\to\lambda\) is finite and
\(1+\lambda/b\notin K\), then
\[
          \frac{\sqrt r}{D}R_n(K)\ \longrightarrow\
               2\int_K |\lambda+b(1-v)|e^{-v}\,dv.
\]
If \(\sqrt r|\epsilon_n|\to\infty\), then for every such compact interval
\(R_n(K)/(D|\epsilon_n|)\to2\int_K e^{-v}\,dv\), without an exclusion.
The sole minimizing class has \(h=1,p=1/2\). Insert (11) in the phase
count with its bounded endpoint error and use (13). For the lower bound
one may take either of two disjoint intervals of positive length,
for instance \([1,2]\) and \([3,4]\). If the ratio in the lower
bound could tend to zero, extract a subsequence with a finite or
infinite scaled offset. At least one interval has a strictly positive
limiting ratio, a contradiction. These local counts do not give a
matching upper bound for the entire row.

## Exact examples

At \(b^2=1/100,\ \alpha=2/7\), the unique minimizing class on the
negative axis has \(h=2\); the limiting nonreal fraction is \(6/7\).
At \(b^2=2/147\) with the same phase the two possible local real weights
are \(1/7\) and \(3/7\). At \(b=\alpha=1/2\), the limiting directions
are concentrated on the negative axis, but \(c=-1/2\) gives a nonreal
fraction of \(1/2\). The [rational verifier](check_bulk.py) constructs
the lower envelope by line intersections after subtracting \(y^2\)
and computes the jumps and bank classes. The [receipt](../verification/bulk.log)
concerns the limiting formulas.
## All attainable proportions at every internal tie

In fact every tie in Theorem 2 has **exactly two** classes. The four
parity classes in \(\mathbb Z^2\) each contain at most one minimizing
pair \((h,m)\): two distinct points of the same parity would have an
integral midpoint of strictly smaller cost, since \(b>0\) makes the
quadratic strictly convex in the two variables. Conjugation pairs up the
minimizers without fixed points. Thus four points give two classes.

Write the classes as \((h_i,p_i)\), \(d_i=p_i-h_i\alpha\) with
\(|d_1|<|d_2|\), and \(\Delta=h_1^2-h_2^2>0\).
The set of limiting real proportions at this fixed \((b,\alpha)\)
is exactly
\[
                             [2|d_1|,2|d_2|].
\]
Indeed the difference of the scores is an arbitrary additive shift
of a fixed strictly convex function of \(v\), by (4). All its level
sets have zero measure for \(e^{-v}dv\). As the shift varies along
the extended line, the mass selecting the smaller weight is continuous and nonincreasing,
with limits one and zero. The shift \(c\) is realized by the
rounding construction above with \(c/\Delta\) in place of \(c\):
the difference of the two unscaled leading costs changes by
\(\Delta(b_n^2-b^2)+o(r^{-1})\). For the two infinite limits the
same signed larger perturbations work. Conversely (5) keeps every
subsequential limit in the displayed interval.
