# Motion and strict interlacing in the bounded-variance Gamma regime

Use \(R_{n,j}^{(\kappa)}(t)\) as in the [unit theorem](unit-theorem.md),
allowing arbitrary \(\kappa>0\) and the ordinary limit \(\kappa=\infty\).
For root comparisons hold \(j,\kappa\) fixed across the rows.
Let \(d=\lfloor n/j\rfloor\). For \(0\le k<d\) set
\[
 m=n-kj,\quad p=\kappa+k,\quad
 m=\frac{p r e^r}{1+\kappa-e^r},\qquad
 S_k^2=m(1+r)+\frac{m^2}{p}.
\]
The saddle \(0<r<\log(1+\kappa)\) is unique. At infinity
\(m=r e^r,\ 1/p=0,\ \kappa/p=1\). Our variance includes the conditional Poisson
contribution \(m\). Write \(x_{n,i}\) for the increasing moduli
of the zeros in the **translated** variable \(t-1\).

**Theorem.** Suppose \(d\to\infty,\ S_0/j=O(1)\) and
\(1\le k<d,\ \liminf S_k/j>0\). The row indices, cutoff, rank
and shape may all vary. For all integer shifts \(1\le e\le j\), eventually
\[
 x_{n+e,k}<x_{n,k}<x_{n+e,k+1},\qquad
 \log\frac{x_{n,k}}{x_{n+e,k}}=(1+o(1))\frac{ej}{S_k^2}.              \tag{1}
\]
If in addition \(k\to\infty\), the remaining gap at the full shift
satisfies
\[
 \log\frac{x_{n+j,k+1}}{x_{n,k}}
     =(1+o(1))\left(\frac1k+\frac{jm}{p S_k^2}\right).               \tag{2}
\]
More generally, at such diverging ranks, uniformly in the same shifts,
\[
 \log\frac{x_{n+e,k+1}}{x_{n,k}}
 =(1+o(1))\left(\frac{(j-e)j}{S_k^2}+\frac1k+\frac{jm}{p S_k^2}\right).
\]
The same conclusions hold in the original variable, replacing
\(x\) by \(x-1\).

The [earlier bounded-variance theorem](../../gamma-phase-diagram/ordered/bounded-variance-gamma.md)
gives simple negative roots and their limiting local spacing.
A full shift by \(j\) amounts to one whole local spacing in the
bilateral theta limit. Its leading term cannot determine the strict
sign of the second inequality in (1). Formula (2) separates the
effect of changing the index factorial and the effect of adding
one unit of Gamma shape. The ordinary case of same-rank motion for every shift
overlaps the [square-root transition](../ordinary/ordinary-transition-outer.md).
Here we include Gamma sequences, arbitrary small relative row shifts
and the first correction across a full shift.

## Common radius and scale

We prove the assertions along subsequences, writing \(S=S_k\)
and passing to \(S/j\to s>0\) and either constant or diverging \(k\).
The assumptions give \(\kappa\gtrsim d^2\), \(r\le r_0\le W(n)\),
where \(r_0\) is the saddle at zero index, and \(r_0\to\infty\).
In particular \(j\gtrsim\sqrt{n r_0}\),
\(d r_0/j=O(1)\) and \(S^2/S_0^2\le m/n\). Thus \(m\asymp n\),
\(d-k\to\infty\), \(r\to\infty\), \(S\asymp j\),
\(S/m=O(1/d)\) and \(r/S=O(1/d)\). The earlier theorem applies:
its variance differs by the negligible term \(m\). This applies to
the later rows too. Increasing \(n\) by at most \(j=o(n)\)
changes the index-zero saddle by a factor \(1+o(1)\), since the
logarithmic derivative of the defining right side is at least one.
Thus \(S_0\) changes by a factor \(1+o(1)\). Implicit constants
may depend on the variance ratio bounds in the theorem.

Put \(U(z)=\sum_{l\ge0}j!z^l/(j+l)!\), \(H(z)=1-(e^z-1)/\kappa\).
For integers \(h\ge0\) use the probability generating function
\[
 \chi_h(z)=
 \left(\frac{H(r)}{H(rz)}\right)^{\kappa+h}
                  \left(\frac{U(rz)}{U(r)}\right)^h,\qquad
 P_h(l)=[z^l]\chi_h(z).
\]
At the ordinary endpoint take the first factor to be \(\exp(e^{rz}-e^r)\)
and interpret \(H\) alone as 1. Negative indices have probability zero.
With \(a_{v,h}=[y^h]R_{v,j}^{(\kappa)}(1+y)/v!\),
the common-radius formula is
\[
 a_{v,h}=\frac{(\kappa)_h}{h!\,\kappa^h(j!)^h}
              r^{jh-v} U(r)^h H(r)^{-\kappa-h} P_h(v-jh).            \tag{3}
\]
At infinity take \((\kappa)_h/\kappa^h=1\) and
\(H(r)^{-\kappa-h}=\exp(e^r-1)\).
Divide out the factors at \(h=k\), other than \(P_k\), and use
the translated variable \(-Z w\), where
\[
 Z=\frac{k\kappa j! H(r)}{p r^j U(r)}
   =\frac{k j!e^r r^{1-j}}{m U(r)} .
\]
This scale tends to infinity since \(j\gtrsim\sqrt{nr_0}\),
\(r\le\log n\), \(U(r)=1+O(r/j)\).
With offset \(i=h-k\) the remaining prefactor ratios \(D_i\) satisfy
\[
 D_0=1,\qquad \frac{D_{i+1}}{D_i}
          =\frac{p+i}{p}\frac{k}{k+i+1}.
\]
The first factor is one in the ordinary case. Thus \(D_i\le2\)
eventually for all \(i\ge-k\), since the ratios decrease and the
one at \(-1\) is \(1-1/p\). For \(0\le e\le j\) write
\[
 F_e(w)=\sum_{i=-k}^{d+1-k}D_i(-w)^i\, S P_{k+i}(m-ij+e).           \tag{4}
\]
This is a positive constant times the translated row divided by
\((-w)^k\). Its positive zeros are \(x_{n+e,l}/Z\).

## Local probabilities with row differences

Write \(\varphi(t)=e^{-t^2/2}/\sqrt{2\pi}\) and
\(\Delta P(l)=P(l+1)-P(l)\). Uniformly on compact standardized
ranges \(t=(l-m)/S\), for any fixed admissible offset \(i\),
\[
 S^{1+q}\Delta^q P_{k+i}(l)=\varphi^{(q)}(t)+o(1),
                         \qquad q=0,1,2.                             \tag{5}
\]
For each fixed \(B>0\) and the same three orders there is also
a uniform bound for \(0\le h\le d+2\), all integral \(l\):
\[
 S^{1+q}|\Delta^q P_h(l)|\le C_B e^{-B|l-m|/S}.                       \tag{6}
\]

Here are details of the Fourier estimates. The first factor of
\(\chi_h\) for \(h=k\) is
\[
 [1+u(1-\exp(r(z-1)))]^{-p},\qquad u=m/(pr).
\]
For \(h\ne k\) change only the exponent to \(-p-(h-k)\).
At \(z=\exp(v/S)\) and bounded complex \(v\) its logarithm is
\[
                    m v/S + m(h-k)v/(p S) + v^2/2+o(1)
\]
uniformly for \(0\le h\le d+2\). Indeed the linear coefficient
before scaling is \(m(1+(h-k)/p)\) and the quadratic coefficient
is \(S^2(1+(h-k)/p)/2\). The linear correction after scaling can
be of order one for remote \(h\), but tends to zero at fixed
offset. The quadratic correction tends to zero uniformly. To verify the Taylor
remainder expand \(e^{r(z-1)}\) through degree two in \(v/S\),
then the logarithm. The error is
\[
 O_B\left(\frac{m(1+r)^2+m^2(1+r)/p+m^3/p^2}{S^3}\right)=o(1).
\]
Here \(m/(pS)=O(1/d)\). The second factor of \(\chi_h\) has
logarithm \(O_B(h r/(j S))=o(1)\) by the geometric tail.
At infinity use the same estimates with \(1/p=0\).

On the unit circle, for \(|\theta|\le1/r\) the squared modulus
of the denominator \(1+u(1-\exp(r(e^{i\theta}-1)))\) is at least
\(1+c(u+u^2)r^2\theta^2\) with \(c>0\) absolute. This follows
by separating \(1-\Re \exp(r(e^{i\theta}-1))\) and
\(|1-\exp(r(e^{i\theta}-1))|^2\), using \(r\to\infty\).
Thus the first factor at \(\theta=v/S\) is bounded by
\((1+c'v^2/p)^{-p/4}\), and by a Gaussian at infinity.
Since \(p\to\infty\), this is bounded by any fixed inverse power
of \(1+|v|\), with a corresponding constant. Outside the central
arc the bound is
\((1+c m/(p r^2))^{-p/2}\), using
\(1-e^{-r(1-\cos\theta)}\gtrsim1/r\).
Here the modulus of the denominator itself is at least
\(1+u(1-|\exp(r(e^{i\theta}-1))|)\) and the power is
\(\kappa+h\ge p/2\). The resulting bound is smaller than any fixed inverse power of \(n\):
\(m\asymp n,\ r\le\log n\), and one may split at \(p=\sqrt n\)
using monotonicity of \(p\log(1+C/p)\). The same holds at infinity.

These estimates apply also after exponential tilt by
\(z_0=\exp(\pm B/S)\), on dividing by \(\chi_h(z_0)\). In the
first factor \(r\) becomes \(rz_0\), and \(u\) becomes
\(u e^{r(z_0-1)}/(1+u(1-e^{r(z_0-1)}))=u(1+o(1))\).
All tilts are inside the convergence disk. The tilted second
factor has modulus at most one. The difference multiplier
\((z^{-1}-1)^q\), \(z=z_0e^{i\theta}\), is bounded by
\(C_B(1+|v|)^q/S^q\) for \(v=S\theta\). The Taylor estimate gives
\(e^{\mp Bm/S}\chi_h(z_0)=O_B(1)\). Cauchy's coefficient integral
with either sign of the tilt proves (6). At \(z_0=1\), dominated
convergence with the multiplier \((-iv)^q\) in the limit proves (5).

## Strict motion at every small shift

For fixed \(i\) let \(\delta_i=\lim D_i\), so
\(\delta_i=1\) at diverging \(k\) and
\(\delta_i=k! k^i/(k+i)!\) at fixed \(k\). In the latter case
start the sum at \(-k\). Set
\[
             F(w)=\sum_i\delta_i(-w)^i\varphi(-i/s).
\]
If \(e/j\to\theta\in[0,1]\), then
\[
 F_e(w)\longrightarrow
            e^{-\theta^2/(2s^2)} F(e^{\theta/s^2}w) .                  \tag{7}
\]
Convergence is locally uniform on the punctured plane by (5) and
(6), choosing \(B\) as large as needed on any given compact
annulus. For fixed \(k\) the convergence also holds through zero
after removing the pole. In particular all fixed derivatives
converge there on the corresponding domains.

For diverging \(k\), the Jacobi product for this bilateral theta
series gives simple consecutive zeros
\(w_-=\exp(-1/(2s^2)),\ w_+=\exp(1/(2s^2))\)
on either side of the unit circle. That circle has winding
number zero under \(F\), by the same product or by the positive
Poisson sum there. Thus \(F_0\) has \(k\) zeros inside, counting
its pole of order \(k\) separately. The two zeros converging to
\(w_\pm\) are exactly ranks \(k,k+1\): on a slightly larger
closed annulus about that circle containing just these two model
zeros there is exactly one root near each, by uniform convergence.
Apply the identical count on the rescaled circle in (7) to label
the two roots of \(F_e\).

For fixed \(k\), \(F\) up to a nonzero constant and the pole
is the deformed exponential
\[
 \mathcal E_q(-k q^{1/2-k}w),\qquad
 \mathcal E_q(z)=\sum_{h\ge0}q^{h(h-1)/2}z^h/h!,\qquad
 q=e^{-1/s^2}.
\]
Use its [known simple negative zeros](https://arxiv.org/abs/1709.04357)
and their strict geometric separation as in the
[reference-circle argument](../../../priority-frontier/partitions/growing_threshold.md).
For a direct verification, \(f(x)=\mathcal E_q(-x)\) satisfies \(f'(x)=-f(qx)\).
An eventual constant sign, taken positive, would give a decreasing
function there and \(f(x/q)\le[1-(1/q-1)x]f(x)<0\) for large
\(x\). Thus there are infinitely many roots. Negative reality also
follows by taking the locally uniform limit of the finite
[deformed binomials](../ordinary/ordinary-transition-outer.md)
with input \(1+z/N\) and degree \(N\). Their ratio gap
survives weakly, giving simplicity by Hurwitz, and equality
would force a multiple zero by the derivative identity.
The ratio of consecutive root moduli is
therefore greater than \(1/q\). Applying (7) on bounded disks
after multiplication by \(w^k\) identifies the ranks directly.
In particular along the chosen subsequence at fixed rank \(x_{n+j,k+1}/x_{n,k}\) tends
to a number strictly greater than one.

Equation (7) gives the first displacement in (1) if \(\theta>0\).
For \(e=o(j)\), sum the first differences in (5) from \(0\)
to \(e-1\), using (6) to dominate their Laurent series. This gives
\[
          \frac{j}{e}(F_e-F_0)\ \longrightarrow\
          \frac1{s^2}\mathcal D F,\qquad \mathcal D=w\partial_w .
\]
Here \(\varphi'(-i/s)=(i/s)\varphi(-i/s)\). At the old simple
limiting root, divide by the nonzero limiting derivative,
or apply the real mean value theorem between the two scaled
roots. This proves (1)'s logarithmic displacement also for
\(e/j\to0\). This argument did not use the second inequality
in (1).

## The full shift at a diverging rank

It remains to treat \(k\to\infty\). Compare ranks \(k\) and
\(k+1\), so the residual \(m\) is identical. Multiply \(F_j(w)\)
by \(1/(D_1(-w))\) to give a new Laurent function \(G(w)\).
At index \(i\ge-k\) its term is
\[
 D_i(-w)^i A_i\, S P_{k+i+1}(m-ij),\qquad
 A_i=\frac{D_{i+1}}{D_i D_1}
            =\frac{1+i/p}{1+i/(k+1)} .
\]
Define
\[
             g=\frac1k+\frac{jm}{p S^2}\asymp\frac1k .
\]
Indeed \(m/(pS)=O(1/d)\) and \(S\asymp j\). For each fixed \(i\),
\(A_i-1=-i/k+o(1/k)\). Uniformly over the support
\(k|A_i-1|\lesssim |i|(1+|i|)\) by the formula, since for negative
\(i\) one has \((k+1)/(k+1+i)\le1+|i|\).
The additional term at \(i=-k-1\) is exponentially small
on compact annuli even after division by \(g\), by (6) and
\(D_{-k}/D_1\le4\).

For the probability difference let \(T\) be the extra independent
summand whose generating function is \(\chi_{h+1}/\chi_h\).
Its mean is \(m/p+\nu,\ \nu=rU'(r)/U(r)=O(r/j)\).
Uniformly for fixed \(B>0\),
\[
 \mathbb E[T^2 e^{BT/S}]
 \lesssim_B (1+r)m/p+(m/p)^2+r/j .
\]
Indeed the tilted first factor has shape one and the tilted
parameters used after (6), so its second moment is the sum of
\((1+rz_0)rz_0 u'\) and \(2(rz_0 u')^2\), with
\(u'=u(1+o(1))\). This factor is constant at infinity.
For the second factor sum the geometric majorant. The tilting
normalization is bounded by the same expansion.
The first two terms on the right of the moment estimate sum to
\(S^2/p\), with \(1/p=O(1/d^2)\).
Consequently
\[
 \frac{\mathbb E[T^2 e^{BT/S}]}{S^2}=o(1/d),\qquad
 \frac{\nu}{S}=o(1/d).
\]
For the latter use \(d r/j=O(1)\). Apply the discrete Taylor
formula to \(P_h(l-T)\), with first term \(-T\Delta P_h(l)\).
The difference from \(P_h(l)-T\Delta P_h(l)\) is at most
\(T(T+1)/2\) times the largest second difference in the intervening
range from \(l-T\) through \(l\). Thus (6) gives
\[
 S\{P_{h+1}(l)-P_h(l)\}
       =-\frac{m}{pS}\,S^2\Delta P_h(l)
           +o_B(1/d)\,e^{-B|l-m|/S}.                               \tag{8}
\]
We used \(T\le T^2\) on integer values.

Together (5), (6), (8) give locally uniformly
\[
                  G-F_0=-g\,\mathcal D F+o(g).
\]
In fact for fixed \(i\), the contribution from (8) before division
by \(g\) is
\(-i\,jm/(pS^2)\) times the limiting term of \(F\), up to
\(o(1/d)\). Uniform summation follows from the polynomial bounds
on the prefactor differences and the arbitrary exponential decay
in (6). The pole of \(G\) has order \(k+1\), so its zero near
\(w_-\) is rank \(k+1\), by the same unit-circle count. The
real mean value theorem now gives (2), including its sign.

To deduce the second inequality in (1) for all intermediate
shifts, rank \(k+1\) moves strictly to the right in the original
mark at every single step up to row \(n+j\). Indeed along those
steps its residual lies in \([m-j,m]\) with ratio to \(m\) tending
to one. The exponent \(p\) changes by one. The defining equation
for the saddle in logarithmic form is increasing with derivative
at least one in \(\log r\), so the new \(r\) is relatively
\(1+o(1)\) times the old one. The same argument applies at index
zero. Thus the hypotheses of the first displacement just proved
hold uniformly at those steps. Comparison with the full shift
finishes (1). For diverging \(k\), add (2) to the logarithmic
displacement of rank \(k+1\) from row \(n+e\) to row \(n+j\).
The latter is zero at \(e=j\) and otherwise asymptotic to
\((j-e)j/S^2\), with the same sign as (2). This proves the
remaining uniform gap estimate. Finally \(Z\to\infty\) and the limiting scaled
roots used above are strictly positive. Subtracting one from
each root modulus therefore preserves both inequalities and all
relative logarithmic asymptotics. \(\square\)
