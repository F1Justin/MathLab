# Above the square-root scale: resonances of odd denominator

Use the rows, rescaled mark \(a\), zero counts \(N_{n,j,\kappa}\), functions
\(F_\phi,v_\phi\) and fraction \(\mathcal P_Q\) of the [finite-cost analysis](phase-mass.md).
In particular \(N\) counts **nonreal** zeros. Here let
\[
 \sqrt j=o(\rho),\qquad \rho=\log(1+\kappa_j)=o(j),\qquad
 b=\pi\sqrt{2j}/\rho,\qquad
 2\pi j/\rho\equiv\theta_0+\Delta_j\pmod{2\pi},\qquad\Delta_j\to0 .
\]
Take the row limit first for each \(j\). The vanishing cost \(b^2\) now occurs
*during* the cutoff limit. There can be an unbounded number of competing indices.

**Theorem.** If \(\theta_0/(2\pi)\) is irrational or has even reduced denominator,
the real fraction tends to zero. For odd reduced denominator \(Q\), suppose
\(|\Delta_j|/b\to\alpha\in[0,\infty]\). Then
\[
 \lim_{j\to\infty}\liminf_{n\to\infty}\left(1-\frac{N_{n,j,\kappa_j}}{\lfloor n/j\rfloor}\right)
 =\lim_{j\to\infty}\limsup_{n\to\infty}\left(1-\frac{N_{n,j,\kappa_j}}{\lfloor n/j\rfloor}\right)
 =\mathcal P_Q(\alpha),                                                       \tag{1}
\]
with \(\mathcal P_Q(0)=1/Q,\ \mathcal P_Q(\infty)=0\) and (7) there for the interior.
In the zero cases in the first sentence both limits are likewise meant.
For irrational limiting angle the rescaled measures have a rotationally
invariant weak limit. For rational limiting angle they converge weakly if
and only if \(|\Delta_j|/b\) converges in \([0,\infty]\). In particular the
real fraction at an even denominator does not require convergence of this
additional parameter. Formula (2) describes all subsequential weak limits.

## The limiting potential

Pass to subsequences where \(\lambda_j=\Delta_j/b\) has a signed limit \(\lambda\)
in the extended real line whenever necessary. Call the following pairs \((s,\omega)\)
admissible, with angles taken modulo \(2\pi\):
* For a rational angle of reduced denominator \(Q\) and finite \(\lambda\), take
  \(s\in\mathbb R,\ \omega=r\theta_0+\lambda s\), \(r\in\mathbb Z/Q\mathbb Z\).
* For irrational angle or infinite \(|\lambda|\), it suffices to take
  \(s=0\) and every angle \(\omega\).

The limiting measure is \(\Delta U/(2\pi)\), where
\[
 U(a)=\max\{-\Re z-s^2:\ z e^{-z}=a\exp(s^2+i\omega),\
                                (s,\omega)\text{ admissible}\}.                \tag{2}
\]
Reflection \(s\mapsto-s\) shows independence from the sign of \(\lambda\).
In the second case \(U=W(|a|)\), where \(W\) is the positive inverse of
\(t e^t\), extended by zero. The radial cumulative distribution then equals
\(W(R)/(1+W(R))\).

To prove (2), put \(\delta=\rho/j,\ \eta=\sqrt{2/j},\
\tau=Y_j(\rho)/(e^\rho\delta)\). For an integer \(k\), set \(s=b k\) and
\[
 w=\rho+2\pi i k+\delta z=\rho(1+i\eta s+z/j),\qquad
 Y_j(w)=\frac{w^j}{j!}H_j(w).
\]
The denominator equation is
\[
 \frac{e^{\delta z}-1}{\delta}=(a+\tau)
 \exp\{L_j(s,z)+2\pi i k j/\rho\}\frac{H_j(w)}{H_j(\rho)},\qquad
 L_j(s,z)=j\log(1+i\eta s+z/j)-i\sqrt{2j}\,s .                                \tag{3}
\]
Uniformly on compact complex \(s,z\) sets, \(L_j=z+s^2+O(j^{-1/2})\)
by Taylor expansion. Also \(H_j(w)=1+O(\delta)\) by the geometric bound
on successive terms, and \(\tau\to0\) by \(j!\ge(j/e)^j\).
For real \(s\), \(\Re L_j=j\log|w/\rho|\). The \(k=0\) equation gives
a root with \(|w|\le\rho+O(\delta)\) by Rouché, also for varying \(a_j\to a\).
Conversely, every denominator root within this bound has
\(|Y_j(w)/Y_j(\rho)|=O(1)\) by positivity. Thus \(e^{w-\rho}=1+O(\delta)\),
forcing \(w=\rho+2\pi i k+O(\delta)\). Squaring the radius bound gives
\(k^2=O(\rho\delta)\), precisely \(s=O(1)\), and \(z\) stays bounded.

In the rational finite case the limiting pairs arise exactly by passing to
residue classes and rounding \(s/b\) within each class. For irrational angle,
fixed indices approximate every direction arbitrarily well with vanishing cost.
For infinite detuning at rational angle, choose one class and round a required
signed angular displacement divided by \(\Delta_j\) within it. This gives
\(s\to0\) at every direction. Additional pairs cannot improve on the unrestricted
zero-cost family, since for \(a\ne0\) the objective equals
\(\log|a|-\log|z|\) and \(|z|e^{|z|}\ge|a|\), with equality attainable
by \(z=-W(|a|)\). The compactness just proved and Rouché for each approximating
solution give local uniform convergence of the normalized potentials
\(-j\log(\min |w|/\rho)\) to (2). For clarity, the limiting minimum modulus at
\(|a|>0\) is the inverse at \(|a|\) of the strictly increasing radial function
\[
 t\longmapsto\exp\max_{s,\omega}
 \{ F_{\operatorname{dist}(\arg a+\omega,2\pi\mathbb Z)}(t)-s^2\}.             \tag{4}
\]
This uses the [Lambert radial comparison](../../gamma-phase-diagram/ordered/log-shape-phase-diagram.md);
one may restrict to \(|s|\le\sqrt2\) since phase gains are at most 2.
In particular the inverse varies continuously. At \(a=0\) the potential
is zero and continuity also follows from the bounds by the unrotated
zero-cost potential and \(W(|a|)\).

The [fixed-cutoff theorem](../../../phase-ten/ordered/fixed-cutoff-zero-measure.md)
and distributional convergence now give vague convergence of the row laws.
Both bounding potentials have growth
\(\log|a|-\log\log|a|+O(1)\) at infinity, so the limit has mass one
by the circular-mean formula, hence convergence is weak. The continuous
potential excludes atoms. In the rotational case the radial law follows by
\(R\,dW(R)/dR\), giving zero mass on the line. For even \(Q\) and finite
detuning, \(s=0\) already gives the negative Lambert argument on the positive
axis. The same holds for every \(Q\) on the negative axis. In each such case
the potential has no line mass there: the maximizing root is negative and
simple, and for nonzero detuning the optimum over \(s\) at zero is strictly
quadratic (the phase gives a maximum and the cost adds strict curvature).
The implicit function theorem gives smoothness across the axis. For zero
detuning the optimum is simply \(s=0\) in each class.

## The two limiting branches along the positive axis

Suppose henceforth that \(Q\) is odd and \(\lambda\) finite. Write
\(\phi_*=\pi-\pi/Q\). For \(a>0\), the function in (4), denoted by \(A(t)\),
equals \(e^{F_{\phi_*}(t)}\) when \(\lambda=0\). Otherwise its log is the
maximum in (7) of the finite-cost analysis. Indeed the shortest rotation
from the \(Q\) directions to a larger absolute angle \(\phi\) has length
\(\phi-\phi_*\); smaller angles cannot improve on the zero-cost choice.
Let \(\psi(t)\) be the unique optimal absolute angle, set to \(\phi_*\)
in the zero-detuning case. For nonzero detuning the maximizer lies below
\(\pi\), since the derivative of \(F_\phi\) there vanishes. If \(Q>1\)
it lies strictly above \(\phi_*\). For \(Q=1,\ \lambda\ne0,\ t<1\), the
optimum is zero precisely when \(t/(1-t)^2\le2/\lambda^2\), by the
strict derivative ratio in the proof of (7). For \(t>1,\ \lambda\ne0\)
the right derivative at zero is positive, so the optimum is positive.

Exclude \(t=1\) and any equality point in this last threshold test. Where
\(\psi=0,\ t<1\), a unique real solution gives a smooth local potential.
Everywhere else there are two conjugate maximizing choices, distinguished by
the sign of \(\Im z\). For the upper choice, \(z=t e^{iv_{\psi(t)}(t)}\),
the residue \(r\) has \(r\theta_0\equiv\phi_*\), and the optimizer \(s_0\)
equals \((\psi-\phi_*)/\lambda\) if \(\lambda\ne0\), zero otherwise.
These prescriptions include \(Q=1,\lambda=0,t>1\), with both roots in
the same class. Shortest rotation is unique for this choice, as \(\psi<\pi\).

Each maximum in (4) is nondegenerate on its selected branch. For nonzero
detuning and an interior angle, the ratio
\(\partial_\phi F_\phi/(\phi-\phi_*)\) has strictly negative derivative
by the differentiation in the proof of (7), giving negative second derivative
of the penalized objective at its stationary point. For zero detuning this
second derivative in \(s\) is \(-2\). In the smooth zero-angle case strictness
follows from the threshold test. By implicit inversion using
\(\partial_t F_\phi>0\), the corresponding cost
\[
 f(s,a)=s^2+\Re z(s,a)
       =\log |z(s,a)|-\log a,\qquad
 z e^{-z}=a\exp(s^2+i r\theta_0+i\lambda s),                                  \tag{5}
\]
has \(f_{ss}>0\) at the chosen minimum. All these are local statements
on a simple solution. The same minima continue smoothly for nearby complex
marks, with \(\log a\) replaced by \(\log|a|\).

The jump in normal derivative of \(U\) is the difference of the partial
normal derivatives with \(s\) frozen, since the derivative in \(s\) vanishes.
The upper branch gives normal derivative \(\partial_a\Im z\) with \(s\)
fixed by the Cauchy–Riemann equations. Also \(d\log A/dt=\partial_t F_\psi\)
with the angle frozen, again by stationarity. Thus on the line
\[
 \frac{d\mu}{da}=\frac{1}{\pi}\partial_a\Im z(s_0,a)
       =\frac{1}{\pi A'(t)}\left.\partial_t v_\phi(t)\right|_{\phi=\psi(t)}.     \tag{6}
\]
Here \(d\mu/da\) refers to the restriction to the positive real axis.
The formula follows by integration by parts on both sides of the smooth
interface, where the two opposite derivatives are nonzero. This proves
the asserted limiting real masses, including \(1/Q\) by integration at
\(\lambda=0\).

## Rays and area density

The description extends to the whole plane. For a rational limiting angle of
any denominator \(Q\), first take \(|\lambda|<\infty\). The \(Q\) rays
\[
         \arg a\equiv \pi+\pi/Q\pmod{2\pi/Q}
\]
bisect the directions of the zero-cost negative arguments. On each such
ray the phase set after rotation is symmetric, with largest absolute angle
\(\pi-\pi/Q\). The maximization and derivative jump in (6) give the same
radial line law as there, with real variable \(|a|\). Each ray carries mass
\(\mathcal P_Q(|\lambda|)\), defining this function also for even \(Q\)
by the same integral. For \(Q=1\) the line law starts at the threshold
in the zero-angle test, namely \(a=t_c e^{-t_c}\), where \(t_c=1\)
at zero detuning and \(t_c/(1-t_c)^2=2/\lambda^2,\ 0<t_c<1\) otherwise.

Away from the rays and zero, set \(d=\operatorname{dist}(\arg a-\pi,
(2\pi/Q)\mathbb Z)\). For \(0<d<\pi/Q\) the closest direction to the
negative argument is unique. The same optimization starts at absolute
angle \(\pi-d\), with a unique shortest rotation to any strictly larger
angle below \(\pi\). For \(d=0\) the optimum is already the negative
root \(z=-t,\ s=0\), with \(f_{ss}=2/(1+t)+\lambda^2t/(1+t)^3>0\).
Thus the selected solution is simple and the minimizing parameter
is smooth locally throughout this region. In (5) take \(a\) complex
and the appropriate class. At fixed \(s\), \(f\) is harmonic in \(a\).
Twice differentiating \(U=-f(s_0(a),a)\) using \(f_s=0\) gives the
area density
\[
 \frac{1}{2\pi}\Delta U
  =\frac{|\partial_a\partial_s z|^2}{2\pi f_{ss}},\qquad
 \partial_a\partial_s z=\frac{z(2s+i\lambda)}{a(1-z)^3}.
\]
Indeed the squared norm of the real gradient of \(f_s\) equals the
squared modulus of the displayed holomorphic derivative. These smooth
regions and the rays exhaust the measure since there are no atoms.
At \(\lambda=0\) the area density vanishes and each ray has mass \(1/Q\).
For \(Q\ge2\) the support then consists of the \(Q\) closed rays.
At finite nonzero detuning the area density is strictly positive, giving
full planar support and \(0<\mathcal P_Q(|\lambda|)<1/Q\). Strict positivity
of the line component follows from (6) for \(t>1\). At infinite detuning the
radial potential instead gives only area density
\(W(|a|)/(2\pi|a|^2(1+W(|a|))^3)\) away from zero.

Finally distinct detuning magnitudes give distinct laws. On a bisector
at any fixed \(t>1\), (4) increases strictly with \(|\lambda|\) from zero
detuning through infinity: every finite positive optimum is strictly
interior and its quadratic penalty strictly decreases as the magnitude
increases. The zero-detuning endpoint is strict by the positive right
phase derivative at \(\pi-\pi/Q\), and the unrestricted endpoint attains
angle \(\pi\) at zero cost. Thus inverse radii, hence potentials, differ.
If the measures were equal, the potential difference would be entire
harmonic and bounded by the common growth estimate. It would vanish since
both potentials agree at zero. Compactness of the extended detuning interval
now proves the weak-convergence criterion.

## Excluding persistent lattice ties

Fix a compact subinterval of a positive-density piece of (6), avoiding the
excluded points. For all sufficiently large \(j\) depending on the subinterval,
at most finitely many marks there have more than a single minimizing conjugate pair. Work locally in
\(a\), on a slightly enlarged compact subinterval. In (3) replace
\(2\pi k j/\rho\) by \(r\theta_0+\lambda_j s\), now allowing \(s\) to vary
continuously. At \(s\in b(r+Q\mathbb Z)\) this is exact. Analytic continuation
near the upper choice gives \(z_j(s,a)\to z(s,a)\) with all fixed derivatives,
by Rouché and Cauchy's formula. Therefore
\[
 f_j(s,a)=\Re L_j(s,z_j(s,a))\to f(s,a)
\]
with derivatives on real compact neighborhoods. All minimizing denominator
roots are from this neighborhood and its conjugate by the compactness argument
for (3). Here upper choice refers to the local coordinate \(z\), regardless
of the sign of \(\Im w\). The two neighborhoods give distinct actual roots:
for \(k\ne0\) the offset \(2\pi k\) dominates \(\delta\Im z_j\), and for
\(k=0\) the imaginary local coordinate stays away from zero.

By strict convexity the upper minimum on the lattice can be attained twice
only at neighboring sites \(s_1,s_2=s_1+Qb\), both tending to \(s_0\) along
any converging subsequence of such ties. For \(\lambda\ne0\),
\(f_{sa}(s_0,a)\ne0\). Indeed in the interior the derivative of the stationarity
equation for \(\psi\) involves
\[
 \partial_t\partial_\phi F_\phi
 =\frac{(1-t^2)\sin v_\phi}{(1-t\cos v_\phi)^3},                               \tag{7}
\]
which is nonzero away from \(t=1\). Thus \(ds_0/da\ne0\) and differentiation
of \(f_s(s_0,a)=0\) proves the assertion. At every such lattice tie the
\(a\)-derivative of the divided difference is consequently nonzero for large
\(j\). The equalities are isolated.

When \(\lambda=0\) this argument loses a factor. At the limiting upper
solution \(z=z(0,a)\) put
\[
 C=\Re\frac1{1-z}>0,\qquad
 D=\Im\frac{z}{1-z}>0 .
\]
As \(s,\lambda_j\to0\), on the same neighborhoods,
\[
 \partial_s f_j(s,a)
   =2s(C+o(1))-\lambda_j(D+o(1))+O(j^{-1/2}),                                 \tag{8}
\]
also with one \(a\)-derivative. To see the size of the remainder, differentiate
(3) in \(s\) at fixed \(z\) on the right before implicit solution. The exponential
has logarithmic derivative \(2s+i\lambda_j+O(j^{-1/2})\).
The \(H_j\) factor contributes \(O(\eta\delta)\), since
\(H'_j(w)=O(1/j)\) by the geometric series estimate. Explicitly, with \(T=(e^{\delta z}-1)/\delta,\ h=H'_j(w)/H_j(w)\), at \(z=z_j\)
\[
 z_{j,s}=\frac{T(L_{j,s}+i\lambda_j+i\rho\eta h)}
                    {e^{\delta z}-T(L_{j,z}+\delta h)},\qquad
 L_{j,s}=\frac{2s-i\eta z}{1+i\eta s+z/j}.
\]
The multiplier of the parenthesis tends to \(z/(1-z)\). Finally \(L_{j,z}\to1\) and
\(L_{j,s}=2s+O(j^{-1/2})\). The estimates hold on fixed smaller complex
\(a\)-neighborhoods before taking real parts.

Integrate (8) across two neighboring sites and divide by \(Qb\). The
difference quotient equals, with the indicated remainder in \(C^1\) in \(a\),
\[
 (s_1+s_2)C-\lambda_j D+o(|s_1+s_2|+|\lambda_j|).
\]
Indeed \(|s_1+s_2|=|2k+Q|b\ge b\) by oddness, so both \(|s_i|\)
are \(O_Q(|s_1+s_2|)\), and \(j^{-1/2}=o(b)\) since \(\rho=o(j)\).
The function \(D/C=\partial_\phi F_\phi(t)|_{\phi=\phi_*}\) has nonzero
derivative in \(a\) by (7), using the right derivative at phase zero for
\(t>1\). The leading two coefficients and their derivatives therefore form
an invertible two by two matrix. A tie with vanishing derivative along a
subsequence is impossible after division by \(|s_1+s_2|+|\lambda_j|\).
This proves isolation also at zero detuning. For fixed \(j\) only finitely
many sites occur, so compactness in the enlarged neighborhoods gives finiteness.

## Real zeros before the cutoff limit

On a closed subinterval of positive density as above, outside these finitely
many switches, write \(w\) for the minimizing root chosen by its upper local
coordinate. On subintervals where \(k\) is constant,
\[
 j\,\partial_a\arg w
 =\Im\frac{\partial_a z_j(s,a)}{1+i\eta s+z_j/j}
 \longrightarrow \partial_a\Im z(s_0,a).
\]
The derivative on the right holds \(s\) fixed. Convergence is uniform even
up to one-sided endpoints: any minimizing lattice site approaches the limiting
optimizer by compactness, and the analytic estimates are uniform nearby.
This limit is positive. For fixed sufficiently large \(j\), exhaust each
open interval between switches by compact intervals and apply the
[two-singularity count](phase-mass.md) there, where a strict modulus gap
holds. The row liminf of the real fraction is at least the integral of
\(j\,\partial_a\arg w/\pi\) on the original subinterval. The number of
switches need not be bounded uniformly in \(j\). Pass to the cutoff liminf
and then exhaust (6). The opposite inequality follows from the closed real
line under the two weak limits as in the finite-cost analysis. In the
zero-mass cases that inequality alone suffices. This proves (1). \(\square\)
