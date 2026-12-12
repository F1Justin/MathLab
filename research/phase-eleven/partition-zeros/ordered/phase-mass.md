# Real components and the fraction of nonreal zeros at every logarithmic phase

For integers \(j\ge2\) and shapes \(\kappa_j>0\), let \(N_{n,j,\kappa}\) count nonreal zeros with multiplicities of
\[
 n![w^n]\left(1-\frac{X_j(w)+xY_j(w)}{\kappa}\right)^{-\kappa},
 \qquad X_j=\sum_{m=1}^{j-1}w^m/m!,\qquad Y_j=e^w-1-X_j .
\]
Write \(F_j(a,w)\) for the generating function inside the coefficient extraction
with \(\kappa=\kappa_j\), normalized to one at zero. Take \(j\to\infty\), \(\rho=\log(1+\kappa_j)\sim c\sqrt j\) with \(0<c<\infty\),
and \(e^{2\pi i j/\rho}\to e^{i\theta}\). Set
\[
 B=2\pi^2/c^2,\quad \phi_k=\operatorname{dist}(k\theta,2\pi\mathbb Z),
 \quad\beta=\phi_1,\quad a=-xY_j(\rho)/(e^\rho\rho/j).
\]
We use the [logarithmic shape theorem](../../gamma-phase-diagram/ordered/log-shape-phase-diagram.md)
for the limiting measure \(\mu\) in this variable and its sharp criterion for real support.
It also evaluates the nonreal mass at the opposite phase. We determine the mass at
every phase, count actual real zeros before the outer limit and classify the support of
the **restriction** of \(\mu\) to the real axis.

The [earlier Gamma paper](https://hexagonmath.org/2612.00306v1) and its
[detailed proof of Theorem 4.1](../../../phase-ten/ordered/finite-shape-nonreal-expansion.md)
also study nonreal proportions at large shape, with the cutoff fixed.
Here the logarithm of the shape grows with the cutoff.

## A finite formula

Write \(v_\phi(t)\) for the largest solution of \(v-t\sin v=\phi\) in \([0,\pi]\), \(t>0\), and put
\[
 F_\phi(t)=\log t-t\cos v_\phi(t),\quad D_t(\phi)=F_\phi(t)-F_0(t),\quad
 h(\phi)=D_1(\phi)=1-\cos v_\phi(1).
\]
Take the maximum
\[
 \log A(t)=\max_{0\le k\le\lfloor\sqrt{2/B}\rfloor}
                  \{F_{\phi_k}(t)-k^2B\}.                                      \tag{1}
\]
The indices here are nonnegative integers. Divide \(0<t<\infty\) at 1 and
at ties for the maximum. For each resulting interval \(I=(l,r)\) write \(k(I)\)
for its unique maximizing index. Use \(v_\phi(0)=\phi,\ v_\phi(\infty)=\pi\).

**Theorem 1.** The real restriction of \(\mu\) on \(A(I)\) is \(dv_{\phi_{k(I)}}/\pi\)
in coordinate \(t\). These finitely many pieces account for its entire real mass.
In particular, with \(d=\lfloor n/j\rfloor\),
\[
 \begin{split}
 \lim_{j\to\infty}\limsup_{n\to\infty}N_{n,j,\kappa_j}/d
 &=\lim_{j\to\infty}\liminf_{n\to\infty}N_{n,j,\kappa_j}/d
 =\mu(\mathbb C\setminus\mathbb R)\\
 &=1-\frac1\pi\sum_{I=(l,r)}
 \big[v_{\phi_{k(I)}}(r)-v_{\phi_{k(I)}}(l)\big].                              \tag{2}
 \end{split}
\]
The inner limits run with \(j,\kappa_j\) fixed. This includes zero fraction in the real
region and on its boundary. It allows a vanishing proportion of exceptional roots.

*Proof.* The cited theorem gives the potential, with Laplacian divided by \(2\pi\),
\[
 U(a)=\max_{k\in\mathbb Z,\ z e^{-z}=a e^{k^2B+ik\theta}}
                    (-\Re z-k^2B).
\]
For \(a\ne0\) this is \(\log|a|\) minus the log of the smallest solution modulus.
At positive \(a\) and radius \(t\) the largest attainable \(a\) for the signed
pair \(\pm k\) is \(\exp(F_{\phi_k}(t)-k^2B)\). It increases strictly from zero to
infinity as established in the radial comparison there. The bound \(D_t(\phi)\le h(\phi)\le2\)
excludes larger \(k\) than in (1). Thus \(A\) is a homeomorphism and the minimal
modulus at \(A(t)\) is \(t\). The same radial comparison gives, for \(t\ne1\),
\[
 \partial_t F_\phi=\frac2t+\frac{t^2-1}{t(1-t\cos v_\phi)} .                   \tag{3}
\]
As \(\phi\) increases the angle increases strictly. For distinct angles the difference
of the larger-phase and smaller-phase functions increases strictly up to 1, then
decreases strictly. This proves finiteness of the subdivision. Equal phases at different
indices always favor the smaller index. Index zero wins near both ends, since the
differences tend to zero there. At infinity use
\(0\le\pi-v_0(t)=O(1/t)\), from \(v_0=t\sin v_0\).

For a winning phase strictly between zero and \(\pi\), choose the sign of \(k\)
giving \(k\theta\equiv\phi_k\pmod{2\pi}\). There is exactly one upper-angle minimizing
solution \(z=t e^{iv_{\phi_k}}\) for this sign and its conjugate for the opposite sign.
Indeed equal modulus and equal real part force these two possibilities, and their
image arguments differ. For phase zero only index zero can win. It gives the same
pair above \(t=1\) and a single real solution below it. At phase \(\pi\) both signs
give the identical negative real solution and the identical local harmonic function.
All these solutions are simple away from the excluded fold. They exhaust the
local candidates by isolation and compactness, since bounded solution modulus and
\(|a|\) bounded away from zero bound \(|k|\).

For the pair, along the positive axis,
\[
 \Im z=v_\phi-\phi,\qquad
 v'_\phi(t)=\frac{\sin v_\phi(t)}{1-t\cos v_\phi(t)}>0.                        \tag{4}
\]
The two harmonic functions agree on the axis and have opposite normal derivatives
there by the Cauchy–Riemann equations. Their maximum has derivative jump
\(2\,d\Im z/da\), proving the claimed density. The single-function cases are
harmonic. For \(a<0\) the unrotated argument already gives angle \(\pi\) and strictly
wins. Continuity of the potential rules out point masses, including at zero and
every excluded switch or fold.

It remains to justify (2) for actual polynomials. Weak convergence alone could
lose real roots. Fix a closed subinterval \([l',r']\subset I\) where (4) holds.
For the indicated signed \(k\), put \(\delta=\rho/j\). The minimizing pair lifts to
simple denominator zeros \(w_j,\overline{w_j}\) with
\[
 w_j=\rho+2\pi i k+\delta z_j(a),\qquad z_j\to z,\qquad z'_j\to z'
\]
uniformly on the corresponding \(a\)-interval. In fact the denominator zero equation,
after scaling, has analytic limit \(z-a\exp(z+k^2B+ik\theta)=0\)
by (2)–(4) of the logarithmic shape theorem. Rouché's theorem on local disks and
Cauchy's formula on smaller parameter neighborhoods give both convergences on a
finite cover. The pair alone has minimum modulus for all sufficiently large \(j\)
on this interval. Otherwise a sequence of extra minimizers or closer solutions
would have bounded signed indices and bounded local coordinates by the same
theorem's compactness argument. Any subsequential limit would be one of the two
isolated simple solutions with its prescribed signed index, contradicting local
uniqueness. For each such fixed \(j\) the next modulus has a uniform relative gap
on the interval, by compactness. Conjugation gives exact equality of the first two moduli.

With a continuous angle \(\gamma_j=\arg w_j\) (possibly negative),
\[
 j\,d\gamma_j/da
   =\Im\!\left(\frac{z'_j(a)}{1+2\pi i k/\rho+z_j(a)/j}\right)
   \longrightarrow d\Im z/da>0.
\]
For this fixed large \(j\), the [two-singularity sign count](../../../phase-ten/ordered/high-cutoff-typical-pareto.md#counting-actual-real-zeros-before-taking-the-shape-limit)
applies on the compact interval. Here and throughout this step \(j\) is fixed before taking \(n\) large.
In detail, after dividing \([w^n]F_j(a,w)\) by
\(2(\kappa_j)_n |C_j(a)|\,|w_j|^{-n}/n!\) the expression is
\(\cos(n\gamma_j-\arg C_j)+O_j(1/n)\). Here \(C_j\ne0\) is the leading singular
factor of the branch normalized at zero, with bounded argument derivative. Uniformity
follows by local factorization on radially slit disks enlarged within the gap, using
a finite cover. At consecutive multiples of \(\pi\) in this increasing phase the
signs alternate. This gives at least \(n\Delta\gamma_j/\pi-O_j(1)\) distinct real
zeros there. Dividing by \(d\), then taking the row liminf followed by the cutoff
liminf gives at least \(\Delta v_\phi/\pi\). Sum and exhaust the finitely many
open intervals of positive density.

Conversely the row limsup of the real fraction is bounded by the real mass of the
fixed-cutoff limiting law, by weak convergence and closedness of \(\mathbb R\).
The limsup of these upper bounds is at most \(\mu(\mathbb R)\) by the same argument.
This proves (2), also giving convergence of those intermediate real masses. \(\square\)

## When the real restriction has a gap

**Theorem 2.** If \(B\ge h(\beta)\), the real support is \([e^{-1},\infty)\).
Otherwise let \(t_-<1<t_+\) be the two solutions of \(D_t(\beta)=B\).
Index zero loses strictly exactly on \((t_-,t_+)\). If a positive integer \(q\)
with \(\phi_q=\pi\) exists take the least such integer and put
\[
 G=\min_{0\le m<q}\frac{2-h(\phi_m)}{q^2-m^2}.
\]
If there is no such integer put \(G=0\). For \(G\le B<h(\beta)\) the support of
\(\mu|_{\mathbb R}\) is \([A(t_-),\infty)\). For \(0<B<G\) the index \(q\) wins
strictly on one interval \((u,v)\) containing 1. The support is
\[
 \begin{cases}
 [A(t_+),\infty), & q=1,\\
 [A(t_-),A(u)]\ \cup\ [A(v),\infty), & q>1 .
 \end{cases}                                                                  \tag{5}
\]
In particular two components occur only at rational phases with an even reduced
denominator in \(\theta/(2\pi)\).

*Proof.* The first regime is the earlier theorem. At each fixed \(t\),
\(D_t(\phi)/\phi^2\) decreases strictly on \(0<\phi\le\pi\). Indeed for \(t\le1\),
writing \(v=v_\phi(t)\), it equals
\[
 \frac{2t}{[v/\sin(v/2)-2t\cos(v/2)]^2},
\]
whose positive denominator increases. For \(t>1\), \(D_t\) is strictly increasing
and strictly concave in the open interval, since its second derivative is
\(t(\cos v-t)/(1-t\cos v)^3\), and \(D_t(0)=0\).
Thus \(D_t(\phi_k)<k^2 D_t(\beta)\) for \(k>1,\ \beta>0\), using \(\phi_k\le k\beta\)
and treating \(\phi_k\le\beta\) directly. This proves the asserted endpoints by
(3) and gives strict victory of index 1 just inside each endpoint (only finitely
many indices compete).

Only phase \(\pi\) can remove an open piece of positive density inside this
interval. Its cheapest representative \(q\) beats all larger indices. Its advantage
over each smaller one is strictly maximal at 1 and strictly monotone on each side,
again by (3). Hence it wins strictly somewhere exactly when \(B<G\), and then
wins on a single interval about 1. The endpoints coincide with \(t_-,t_+\) for
\(q=1\), and both are strictly internal for \(q>1\). Isolated ties have no effect
on the support. Formula (5) follows from Theorem 1. \(\square\)

## Opening of the nonreal region

**Theorem 3.** Fix \(0<\beta\le\pi\), let \(\nu=v_\beta(1)\), and let
\(\epsilon=h(\beta)-B\downarrow0\) from above. The fraction in (2) is
\[
 \frac{\sqrt{6\epsilon}}{\pi}
 -\frac{3}{2\pi}\cot(\nu/2)\epsilon+O_\beta(\epsilon^{3/2}).                    \tag{6}
\]
The expansion is pointwise in phase.

*Proof.* No \(k\ge2\) can win for \(B>h(\beta)/2\) since
\(D_t(\phi_k)\le h(\phi_k)\le k h(\beta)\) by concavity of \(h\).
Thus (2) times \(\pi\) is exactly
\(v_0(t_+)-v_\beta(t_+)+v_\beta(t_-)\).
The positive branch is given by \(t=v_0/\sin v_0\), analytic in \(v_0^2\)
at zero with derivative \(1/6\). Hence
\(v_0(t)=\sqrt{6(t-1)}+O((t-1)^{3/2})\) from the right. The one-sided derivatives
of \(F_0\) at 1 are 0 and 3, with analytic one-sided extensions. For \(F_\beta\)
the derivative is 2 by (3), and \(v'_\beta(1)=\cot(\nu/2)\) by implicit differentiation.
Consequently \(t_-=1-\epsilon/2+O_\beta(\epsilon^2)\) and
\(t_+=1+\epsilon+O_\beta(\epsilon^2)\). Substitution proves (6). \(\square\)

The [interval script](check_phase_mass.py) illustrates both topologies at one
non-antipodal phase. Its [receipt](../verification/phase-mass.log) uses directed
balls. For \(\theta=\pi/2\), \(G\in(0.10879,0.10880)\).
At \(B=1/2\) the real restriction has one component and the nonreal fraction
lies in \((0.53196,0.53197)\). At \(B=1/16\) it has two components and the
nonreal fraction lies in \((0.84162,0.84163)\). No numerical example enters
the proofs.

## Rational phases as the cost vanishes

**Theorem 4.** Let \(P(B,\theta)\) denote the real fraction given by the sum
in (2) divided by \(\pi\). It is jointly continuous for \(B>0\).
As \(B\downarrow0,\ \theta\to\theta_0\), it tends to zero whenever
\(\theta_0/(2\pi)\) is irrational or has even reduced denominator.
For odd reduced denominator \(Q\), set
\[
 \phi_*=\pi-\pi/Q,\qquad
 \alpha=\lim \operatorname{dist}(\theta-\theta_0,2\pi\mathbb Z)/\sqrt B .
\]
When this last limit exists the limiting real fraction is \(1/Q\) at
\(\alpha=0\), zero at \(\alpha=\infty\), and, for \(0<\alpha<\infty\),
\[
 \mathcal P_Q(\alpha)=\frac1\pi\int_0^\infty
       \left.\partial_t v_\phi(t)\right|_{\phi=\psi(t)}\,dt,\quad
 \psi(t)=\arg\max_{\phi_*\le\phi\le\pi}
       \left\{ F_\phi(t)-\frac{(\phi-\phi_*)^2}{\alpha^2}\right\}.             \tag{7}
\]
This is a partial derivative with the angle held fixed. In particular the
pointwise limit for fixed phase is discontinuous at every odd-denominator
rational. The cost limit in this theorem follows the two limits of Theorem 1.

*Proof.* For fixed \(B>0\) use (2) as the integral of the selected partial
derivative. It has an integrable majorant, independently of the selection.
For \(t<1\) maximize \(\sin v/(1-t\cos v)\) in \(v\), giving
\(1/\sqrt{1-t^2}\). For \(t>1\) that quotient decreases on the allowed
interval \(v_0(t)\le v\le\pi\), so \(v'_0(t)\) is a majorant. One can drop
\(t=1\). On a neighborhood of any positive cost only finitely many indices can
win. Away from the finitely many limiting ties the winner persists, proving
joint continuity by dominated convergence.

As \(B\downarrow0\), the winning value at fixed \(t\) asymptotically dominates
each fixed index at the limiting angle with its cost set to zero. In the first
two cases of the theorem the supremum of their angles is \(\pi\), hence the
winning phase tends to \(\pi\). For odd \(Q\) that supremum is \(\phi_*\).
Every limiting winning phase \(\phi\) therefore satisfies \(\phi\ge\phi_*\).
Along a convergent subsequence of \(s=k\sqrt B\in[0,\sqrt2]\) for the winner,
the circle distance inequality gives
\(\phi-\phi_*\le\alpha\lim s\) for finite \(\alpha\). This proves phase
convergence to \(\phi_*\) when \(\alpha=0\). Integration then gives
\((\pi-\phi_*)/\pi=1/Q\).

For \(\alpha>0\) let \(\Delta\) represent \(\theta-\theta_0\) near zero.
For any target \(\phi\in[\phi_*,\pi]\) take a nonnegative integer
\(k=(\phi-\phi_*)/|\Delta|+O(Q)\) in a residue class with
\(k\theta_0\equiv\operatorname{sgn}(\Delta)\phi_*\pmod{2\pi}\).
Its phase tends to the target and its cost tends to
\((\phi-\phi_*)^2/\alpha^2\), zero if \(\alpha=\infty\).
We may compare against all indices in (1) before cutting off those of cost
above 2. This proves the claim for infinite detuning, and shows for finite
positive detuning that every limit of winning phases maximizes (7).

To see uniqueness, \(\partial_\phi F_\phi=t\sin v/(1-t\cos v)\)
is positive in the interior. Its ratio to \(\phi\) decreases strictly.
For \(t>1\) this follows from strict concavity. For \(t\le1\) the ratio is
\[
 \frac{t(\sin v/v)}{(1-t\cos v)(1-t\sin v/v)} .
\]
The same strict decrease holds after dividing the derivative by
\(\phi-\phi_*\) instead, by multiplication by \(\phi/(\phi-\phi_*)\).
Hence the derivative of the objective changes sign at most once, from
positive to negative. The left endpoint may maximize when \(Q=1\).
Dominated convergence completes the proof. \(\square\)
