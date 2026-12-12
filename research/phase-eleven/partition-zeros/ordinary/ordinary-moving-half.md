# Approaching the half-integer phase from either side

Use the ordinary polynomials \(P_{m,j}(1,t)\), root magnitudes
\(x_{m,i}\) and shifted coefficient ratios \(R_{m,i}\) of the
[critical-window theorem](ordinary-critical-window.md). Let
\[
 r=W(n),\qquad b=j/r^{3/2}=\tfrac12+O(r^{-1/2}),\qquad
 \Delta=\{j/r\}-\tfrac12\longrightarrow0 .
\]
The window conclusion means that eventually all rows from \(n\) to
\(n+j\) have only simple negative roots and, uniformly for
\(n\le m<m'\le n+j\), satisfy
\[
 x_{m',i}<x_{m,i}<x_{m',i+1},\qquad
 \log(x_{m,i}/x_{m',i})\sim\log(R_{m,i}/R_{m',i})
\]
whenever the respective indices exist.

**Moving-phase lemma.** Suppose \(\Delta>0\) and
\(\Delta\sqrt r/(\log r)^2\to\infty\). Put
\[
 \epsilon=\Delta/\sqrt r,\qquad
 G=b^2-\tfrac14+\Delta^2+\epsilon\log\frac1{2\Delta}.
\]
If \(\liminf G/\epsilon>0\), the window conclusion holds.
If \(\limsup G/\epsilon<0\), row \(n\) eventually has
\(\gg n\Delta |G|/r^2\) simple nonreal zeros. In particular, at
\(\Delta\asymp r^{-1/4}\) the latter bound is \(\gg n/r^3\).

For \(\Delta=-\delta<0,\ \delta\sqrt r/(\log r)^2\to\infty\),
take instead
\[
 \epsilon=\delta/\sqrt r,\qquad
 G_-=b^2-\tfrac14+\delta^2+
           \epsilon\left(2-\log(\delta r^{3/2})\right).
\]
The window conclusion holds when \(\liminf G_-/\epsilon>0\).
If \(\limsup G_-/\epsilon<0\), there are eventually
\(\gg n |G_-|/(\delta r^{7/2})\) simple nonreal zeros in row \(n\),
in particular \(\gg n/r^4\).

For either sign of \(\Delta\), the window conclusion also holds if
\[
 \frac{|\Delta|\sqrt r}{\log r}\to\infty,\qquad
 \liminf\frac{b^2-1/4+\Delta^2}{\Delta^2}>0 .
\]
This includes every sequence with \(|\Delta|r^{1/4}\to\infty\).

In the [fixed second-half calculation](../../row-cones-and-runner-thresholds/threshold/first-half-boundary-constant.md#the-next-constant-on-the-second-half)
the minimizing \(r-s\) stays bounded. Here it grows like
\(\log(1/(2\Delta))\). The factorial curvature and the linear
angular correction have opposite contributions of size
\(\epsilon\) at that radius. Indeed the positive-side formula
matches the small-offset expansion of that fixed-phase result,
whose minimizer lies in a fixed compact interval there. On the
negative side it is the variance of the short excess above \(j\)
that stops the drift.

## The coefficient radii

In the proof of the critical-window theorem, the compact inner
comparison is strict at the limiting pair \(b=1/2,\ \{j/r\}=1/2\).
The end brackets and the absolute estimates through (14) there
also apply. Thus the only comparison to supply is for the outer
indices \(k=i-1\) with \(k/d_0\to\infty,\ d_0=n(1+r)/j^2\), and
\[
              0<v=r-s\le (9/4)\log r .
\]
Use (6) of that proof, writing \(J=j+\nu(s)\), so
\[
 se^s+kJ=n,\qquad \sigma^2=s(1+s)e^s+kV(s),\qquad
 d=J^2/\sigma^2,\qquad \rho=\psi'(k+1)/d .
\]
Here \(\psi'\) is the trigamma function. We have \(kd\to\infty\),
\(d(\lfloor n/j\rfloor-k)\to\infty\), \(\rho=o(1)\), and \(d\)
is exponentially small in \(r\).

Keep the real angular loss of the \(H_j\) factors. Set
\[
 D_H=\frac{dkV(s)}{s^2},\qquad
 a_H=\frac{kV(s)}{s(1+s)e^s},\qquad b_s^2=\frac{j^2}{s^3},
 \qquad B=\frac{de^s}{J}.
\]
Since \(\nu(s),V(s)\sim s/j\) and \(k\le n/j\),
\[
\begin{aligned}
 a_H&=O(e^v/r^3)=O(r^{-3/4}),&
 D_H&\asymp r a_H=O(e^v/r^2)=O(r^{1/4}),\\
 k/\sigma^2&=O(D_H/\sqrt r),&
 B&=1/(2\sqrt r)+O(1/r).
\end{aligned}                                                     \tag{1}
\]
Indeed \(de^s/s=b_s^2(1+O(1/r+a_H))\) and
\(D_H/(k/\sigma^2)=J^2V(s)/s^2\asymp\sqrt r\).
Uniformly even when \(v\to0\),
\[
 \rho b_s^2
  =\frac{j^2}{J}\frac{(1+s)e^s(1+a_H)}{s^2(n-se^s)}
       (1+O(1/k))
  =\frac{1+O(r^{-1/2})}{2\sqrt r(e^v-1)}.                        \tag{2}
\]
Here \(n-se^s=re^s(e^v-1+v/r)\) and \(v/(e^v-1)\le1\).
There is no phase wrap, so
\[
 \Delta_s=\{j/s\}-\tfrac12
 =\Delta+\frac{bv}{\sqrt r}+O((\log r)^2/r^{3/2})
 =\Delta+\frac{v}{2\sqrt r}+O(\log r/r).                         \tag{3}
\]

## The two saddle substitutions

We use the joint variables of the
[upper-envelope calculation](../../row-cones-and-runner-thresholds/threshold/upper-envelope-next-constant.md).
The error bounds below allow \(v\) to vary over the whole interval.
Write \(p_\ell=2\pi\ell,\ \theta_\ell=p_\ell/s\),
\(z=s\exp(Z/J+\mathrm i\theta_\ell)\), \(u=dh\) with \(h\) the
index offset. Start from the coefficient exponent
\[
 e^z-1+(k+h)\log H_j(z)-(n-jk-jh)\log z
       -\log\Gamma(k+h+1)-(k+h)\log(j!).
\]
Subtract its constant and linear term in \(h\) at \(\ell=Z=h=0\),
and subtract \(\mathrm i j\theta_\ell h\). Denote the result
multiplied by \(d\) by \(Q_\ell(Z,u)\). For fixed \(\ell\), on
arbitrary fixed complex disks in \(Z,u\),
\[
\begin{aligned}
 Q_0(Z,u)&=Z^2/2+uZ-\rho u^2/2+A Z^3+O(r^{-1}+\rho^2),\\
 Q_\ell(Z,u)&=Q_0(Z,u)+D_\ell+B(\mathrm i p_\ell-p_\ell^2/2)Z
                    +O_\ell(r^{-1}+D_H/\sqrt r),\\
 -\Re D_\ell&=\tfrac12p_\ell^2(b_s^2+D_H)+O_\ell((1+D_H)/r).
\end{aligned}                                                     \tag{4}
\]
Here \(A\) is real and \(O(r^{-1/2})\), and \(D_\ell=Q_\ell(0,0)\).
All analytic errors admit the same differentiated bounds on smaller
fixed disks.

For the first line, the third and fourth logarithmic derivatives
of the unshifted angular exponent are \(O(s\sigma^2)\) and
\(O(s^2\sigma^2)\). The nonlinear terms from \(h\log H_j\) cost
\(O((s/j)/J^2)\), and the gamma remainder is
\(O((kd)^{-2})=O(\rho^2)\) since \(|h|=o(k)\).
For the Bell difference at the displaced period, its derivative in
\(Z/J\) at zero is \(e^s(\mathrm i p_\ell-p_\ell^2/2+O_\ell(1/s))\)
and its second derivative is \(O_\ell(se^s)\). Its real value
at zero is \(e^s(-p_\ell^2/(2s)+O_\ell(1/s^2))\).
These follow by expanding \(\exp(s(e^{\mathrm i\theta_\ell}-1))\)
and using \(s/J=O(r^{-1/2})\).

The difference of the two \(\log H_j\) terms and its logarithmic
derivative are \(O_\ell(1/j)\), since each fixed positive-order
logarithmic derivative of \(\log H_j\) is \(O(s/j)\) here.
After retaining the constant, the resulting scaled increments cost
\[
       O_\ell(dk/(jJ)+1/j)=O_\ell(D_H/\sqrt r+1/j).
\]
At zero the scaled real increment is
\(-p_\ell^2 D_H/2+O_\ell(D_H/r)\) by the variance expansion.
This proves (4), including the effect of \(a_H=O(D_H/r)\) on
the Bell loss.

Use the [coefficient arcs](../../row-cones-and-runner-thresholds/threshold/strict-real-region.md)
centered at \(\log S(h)+\mathrm i\theta_\ell\), where \(S(h)\)
is the central saddle radius. The derivative of the exponent in
\(\log z\) at this center is \(O_\ell(e^s+k/j)\), its second
derivative at the center is \((1+o(1))\sigma^2\), and its third derivative is
\(O_\ell(s\sigma^2)\) throughout a sufficiently small fixed arc
of half-width \(c_0/(1+s)\). In particular the second derivative
has real part at least \(\sigma^2/2\) on that arc and its small
translations below, by taking \(c_0\) sufficiently small. The displacement to the exact
angular saddle in \(\log z\) is therefore
\[
 O_\ell((e^s+k/j)/\sigma^2)
     =O_\ell((1+D_H)/(J\sqrt r))=o(1/s).
\]
In particular the scaled square-completion cost is
\(O_\ell((1+D_H)^2/r)=O_\ell(1/r+D_H/\sqrt r)\).
The short connectors to the translated arc lose
\(\gg s^{-2}\sigma^2\asymp e^s\) in unscaled real exponent,
by the same derivative bounds at its ends. These estimates hold
on the complex index disk. Gaussian evaluation gives a nonvanishing
analytic coefficient piece \(A_\ell(h)\), with relative error
\(o(1)\) from its saddle approximation. Choose the logarithm given
by the saddle exponent plus the Gaussian logarithm continued from
positive variance and the logarithm of the relative factor near
one. This choice respects conjugation. The Gaussian factor and
relative error contribute \(O(rd)\) to the scaled logarithm.
This also bounds the change from centering by the exponent to
centering by \(f_0(0),f_0'(0)\) for \(f_0=\log A_0\), by Cauchy's
estimate in \(u\).

On the shifted polynomial circle \(t-1=\exp(-f_0'(0)+\gamma+
\mathrm i\omega)\), restore the carrier by taking
\(q=\omega+j\theta_\ell\bmod 2\pi\). Let \(S_\ell(\zeta)\),
\(\zeta=\gamma+\mathrm i q\), be the stationary value in \(u\) of
\[
 d\bigl(\log A_\ell(h)-f_0(0)-f_0'(0)h
                 -\mathrm i j\theta_\ell h\bigr)+u\zeta .
\]
The expression before \(u\zeta\) has second derivative
\(-1+o(1)\) in \(u\), by (4) after angular elimination. For the
fixed frequency disks needed here, putting \(P=1+\rho\) gives
\[
 S_\ell(\zeta)=D_\ell+\frac{\zeta^2}{2P}
      -A\frac{\zeta^3}{P^3}
      -B(\mathrm i p_\ell-p_\ell^2/2)\frac{\zeta}{P}
      +O_\ell(r^{-1}+\rho^2+D_H/\sqrt r).                        \tag{5}
\]
The \(D_H/\sqrt r\) error is absent for \(\ell=0\).
Indeed the leading stationary point of \(Q_\ell+u\zeta\) is
\((Z,u)=(-\zeta/P,\zeta/P)\), with uniformly invertible quadratic
Hessian. The nonconstant perturbation has derivatives of size
\(O_\ell((1+D_H)/\sqrt r+\rho^2)\). Replacing the perturbed
stationary point by the leading one costs the square of this
bound, absorbed in (5). The Gaussian logarithms are negligible
at this precision.

## Comparing Fourier terms

We give the contour details needed when the secondary frequency
passes through zero and when two rows are subtracted. Use a
half-integer \(T=30/d+O(1)\) and retain \(|h|<T\).
The true tails and the complement of a sufficiently large fixed
number of angular periods have fixed exponential losses, as in
(14)–(16) and the tail argument of the critical-window proof.
Indeed the scaled radial Bell loss beyond the retained periods
can be made arbitrarily large by \(de^s/s\to1/4\), and between
their arcs the unscaled loss is \(\gg e^s\). At the coefficient
cutoffs the scaled real cost is \(30^2/2+o(1)\), with geometric
tails by log-concavity. These bounds allow
\(\gamma=o(1),\ \Im\omega=o(1)\).

For each retained period use the
[residue rectangle](../../../priority-frontier/partitions/discrete_saddle_circles.md#two-neighbouring-fourier-frequencies)
of heights \(\pm2\pi/d\), choosing \(0\le\Re q\le2\pi\).
The two horizontal integrals have frequencies \(q,q-2\pi\).
The vertical edges and the kernel errors have a fixed scaled
loss relative to the primary on \(0\le\Re\omega\le\pi\).
In fact after removing \(D_\ell\) the scaled exponent before the
tilt is \(-u^2/2+o(1)\) by (4), and \(\Re D_\ell\le0\).
The horizontal kernel errors thus have scaled logarithm at most
\(-2\pi^2+o(1)\). Shift each retained horizontal integral through
its saddle. The real quadratic decay on the new line gives the term
\[
               \sqrt{2\pi/d}\,\exp(S_\ell(\zeta)/d)(1+o(1))
                                                                    \tag{6}
\]
for an unweighted piece, after the common normalization.
This holds uniformly up to frequency zero. One can also keep
the representative crossing zero on a small fixed neighborhood
of zero, since the kernel error still has a fixed margin there.
The estimates hold on any shrinking complex disk about the
crossing used below.

For either row insertion (11)–(13) of the critical-window proof,
including the centered differences, the angular multiplier is
holomorphic and bounded on the translated arc. Indeed
\(|h|/k=o(1)\), \(z/s=1+O_\ell(1/s)\) on these arcs, and
\(|\omega_A|/d,|\omega_B|/d=o(1)\) in the notation there.
Absolute Gaussian integration bounds the weighted angular integral
by a constant times the unweighted saddle modulus. Thus the ratio
to \(A_\ell(h)\) is holomorphic and bounded on the index disk.
The Fourier shift just described bounds the weighted contribution
by a constant times the modulus in (6). This uses only the
unweighted saddle for both integrations.

Take \(\gamma=0\) or any tilt between the two endpoint tilts of
the critical-window proof, defined by
\(\Im S_0(\gamma+\mathrm i\pi)=0,\pi d\), respectively.
All obey \(\gamma=O(r^{-1/2}+\rho^2)\). In fact the central scaled
phase at \(\pi\) for zero tilt has that size by (5), and its tilt
derivative is \(\pi+o(1)\) near zero. The interval of length
\((1+o(1))d\) covers the old-root tilt once the endpoint counts
are established.

Periods \(|\ell|\ge2\) have a fixed gap by (4)–(5), since even
the best possible frequency gain is at most \(\pi^2/2+o(1)\).
The same holds for the first periods away from any fixed
neighborhood of \(\pi\) on the upper semicircle, by their limiting
frequency shift of \(\pi\). Near \(\pi\) use
\[
 q_0=\omega,\qquad q_\ell=\omega-\pi+p_\ell\Delta_s
                   \quad(\ell=\pm1).
\]
The other frequency of each first period has a fixed loss.
On this real interval the derivative of
\(\Re(S_\ell(\gamma+\mathrm i q_\ell)-S_0(\gamma+\mathrm i q_0))\)
in \(\omega\) is \(\pi+o(1)\), by (5). Thus it suffices on the
real side to compare at \(\pi\).

## Optimizing the gap

By conjugation the two secondary heights at \(\pi\) agree. Write
\[
 M_k=\frac{P}{2\pi^2}\Re\bigl(S_0(\gamma+\mathrm i\pi)
                  -S_\ell(\gamma+\mathrm i p_\ell\Delta_s)\bigr),
                   \qquad \ell=\pm1 .
\]
The cubic in (5) contributes \(O(r^{-1/2}|\gamma|)\) to the real
part, as does the term linear in \(\gamma\) from the secondary
correction. The remaining real linear correction in the gap is
\(-2B\Delta_s\). Hence
\[
 M_k=b_s^2-\tfrac14+\Delta_s^2-2B\Delta_s+\rho b_s^2+P D_H
              +O(r^{-1}+\rho^2+D_H/\sqrt r).
\]
Combining (1)–(3), \(b_s^2=b^2+O(\log r/r)\), and
\(\rho^2=o(\rho b_s^2)\) gives
\[
\begin{aligned}
 M_k={}&b^2-\tfrac14+\Delta^2+\frac{\Delta(v-1)}{\sqrt r}\\
       &+\frac{1+o(1)}{2\sqrt r(e^v-1)}
        +(1+o(1))D_H+O((\log r)^2/r).
\end{aligned}                                                     \tag{7}
\]
In particular both variable losses retain their positive signs
even when either is much larger than the desired margin.

The assertion for either sign follows directly, since there
\(|\Delta|(\log r)/\sqrt r+(\log r)^2/r=o(\Delta^2)\).
For the positive-phase assertion the final error in (7) is
\(o(\epsilon)\). Bound the factorial term below by
\((1-o(1))e^{-v}/(2\sqrt r)\). For any \(a>0\),
\[
 \min_{v\in\mathbb R}
  \left\{\epsilon(v-1)+\frac{a e^{-v}}{2\sqrt r}\right\}
       =\epsilon\log\frac{a}{2\Delta}.
\]
Taking \(a=1-o(1)\) gives \(M_k\ge G-o(\epsilon)\).
Thus the respective real hypotheses give a scaled gap
\(\gg\Delta^2\) or \(\gg\epsilon\), uniformly along the outer
sequences in question. Dividing by \(d\) dominates every fixed
multiple of \(\log n\). The weighted secondary sums are therefore
smaller than any inverse power of \(n\) relative to a single
primary modulus, including at the old zero. This allows division
by either insertion slope in (12) of the critical-window proof.
Its endpoint counts, centered sign tests and exhaustion now give
the one-step and distance-\(j\) comparisons there. All hypotheses
persist under changing \(n\) by \(O(j)\), because \(r\) changes
by \(O(j/n)\). Chaining the comparisons as in that proof gives
the window conclusion.

## The crossing on the nonreal side

For \(\limsup G/\epsilon<0\) put
\[
 v_*=\log(1/(2\Delta)),\qquad s_*=r-v_*,
 \qquad k=\text{nearest integer to }\frac{n-s_* e^{s_*}}{j+\nu(s_*)}.
\]
Here \(v_*\to\infty\) and \(v_*\le\tfrac12\log r\) eventually.
The residual in the saddle equation is \(O(j)\) and its derivative
in \(s\) is \(\asymp n\Delta\) near \(s_*\), so
\(s=s_*+O(j/(n\Delta))\). This gives
\[
 k\sim n/j,\qquad \lfloor n/j\rfloor-k\sim 2n\Delta/j,\qquad
 \sigma^2\sim 2nr\Delta,\qquad d\sim r^2/(8n\Delta).
\]
Thus both scaled distances to the ends diverge. At this index
\(\Delta_s\sim\Delta\), \(D_H=O(1/(\Delta r^2))=o(\epsilon)\),
and the factorial term in (7) equals \((1+o(1))\epsilon\).
Taking \(\gamma=0\) yields \(M_k=G+o(\epsilon)\).

Write \(S_0,S_+,S_-\) for the three designated actions at
\(\mathrm i q_0,\mathrm i q_+,\mathrm i q_-\), as functions of
\(\omega\). The real part of \(F=S_+-S_0\) at \(\pi\) is
\((2\pi^2+o(1))|G|\), and \(F'=\pi+o(1)\) on a fixed complex
neighborhood there. Thus there is a real crossing \(\omega_c\)
with \(\Re F(\omega_c)=0\) and
\[
            a_r=\pi-\omega_c\sim2\pi |G|\longrightarrow0.
\]
On \(|\omega-\omega_c|\le a_r/4\), the central neighbor
at \(\omega-2\pi\) loses to the central term by
\(\gg a_r\) in scaled real action, by conjugation and (5).
For the secondary pair the smaller loss is decisive. Their real
actions agree along \(\Re\omega=\pi\), since the two frequencies
there are negative conjugates and the coefficient pieces are
conjugate. On the intervening strip near the crossing, (5) and
its derivative bound give
\[
 \partial_{\Re\omega}\Re(S_+-S_-)
     =-4\pi\Delta_s/P+O(r^{-1/2})=-(4\pi+o(1))\Delta .
\]
Here \(\rho=O(\epsilon)\). Integration horizontally gives
\(\Re(S_+-S_-)\gg\Delta a_r\) throughout the disk.
Both separations divided by \(d\) tend to infinity. All other
periods and frequencies have fixed scaled losses.

After removing the common nonzero factors in (6), the polynomial
therefore equals
\[
 e^{S_0/d}+e^{S_+/d}
       +o(1)\bigl(|e^{S_0/d}|+|e^{S_+/d}|\bigr)
\]
in absolute-error notation. For the
[two-term count](../../row-cones-and-runner-thresholds/threshold/first-half-boundary.md#the-nonreal-side),
\(F\) is injective on the disk and its image contains a disk
about \(F(\omega_c)\) of radius \(\gg a_r\), by the uniform
derivative estimate. Around each interior site
\((2m+1)\pi\mathrm i d\) on the imaginary axis at distance at
least \(d\) from the image boundary, use a circle of radius \(d/2\).
On its pullback the two-term modulus is bounded below by a fixed
positive multiple of the sum of the individual moduli, since
\(|1-e^z|/(1+|e^z|)\) has a positive minimum for \(|z|=1/2\).
Rouché gives one simple zero per circle. The map
\(\omega\mapsto 1+\exp(-f_0'(0)+\mathrm i\omega)\) is injective
on the disk and avoids the real axis. This gives
\(\gg a_r/d\asymp n\Delta |G|/r^2\) simple nonreal zeros.

## Approach from below

For \(\Delta=-\delta<0\), use (7) with \(\epsilon=\delta/\sqrt r\).
When \(v\) stays bounded, the linear term is \(O(\epsilon)\)
and \(M_k-G_-\) divided by \(\epsilon\) tends to positive infinity.
For \(v\to\infty\) we have \(k\sim n/j\), \(\sigma^2\sim s^2 e^s\),
\(J\sim j\), and \(V(s)\sim s/j\). Thus
\[
 D_H=(1+o(1))e^v/r^2.
\]
Keep this term and discard the nonnegative factorial term. With
\(a>0\) the minimum over all \(v\) of
\(-\epsilon(v-1)+a e^v/r^2\) is
\(\epsilon(2-\log(\delta r^{3/2}/a))\).
Taking \(a=1-o(1)\) gives \(M_k\ge G_--o(\epsilon)\).
The weighted comparison above proves the window claim.

For the nonreal side take \(v_*=\log(\delta r^{3/2})\).
Then \(\log r<v_*<(3/2)\log r\) eventually. Round \(k\) as in the
positive case. The derivative of the saddle equation is comparable
to \(n/(\delta r^{3/2})\) near \(s_*=r-v_*\), so the displacement
after rounding is exponentially small. We obtain
\[
 k\sim n/j,\qquad
 \lfloor n/j\rfloor-k\sim\frac{n}{j\delta r^{3/2}},\qquad
 \sigma^2\sim\frac{n}{\delta\sqrt r},\qquad
 d\sim\frac{\delta r^{7/2}}{4n}.
\]
In the second estimate the excess \(k\nu(s)\) is \(O(n/r^2)\)
and hence negligible relative to \(se^s\). Both scaled end
distances tend to infinity. By (2),
\(\rho=O(1/(\delta r^2))=o(\epsilon)\). Now
\(D_H\sim\epsilon,\ \Delta_s\sim-\delta\) and \(M_k=G_-+o(\epsilon)\).
Use the negative secondary in the preceding crossing argument.
The derivative of its real action minus the positive secondary's
is \(-(4\pi+o(1))\delta\). Horizontal integration gives a separation
\(\gg\delta|G_-|\) on the crossing disk. This separation divided by
\(d\) still tends to infinity. The same circles give the claimed
lower bound of order \(|G_-|/d\).
