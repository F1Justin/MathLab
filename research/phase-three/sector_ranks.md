# A linear number of certified outer partition roots

29 November 2026

For the [large-block polynomials](outer_roots.md), write $n=jm+s,\ 0\le s<j,\ \alpha=\pi/j$ and $\mu=1+n/[j(j+1)]$. Take $5\le j\le8$.

**Theorem.** The first
$$
 K=\left\lfloor (1-e)\mu R_*\sin(\alpha)/\pi-s/j\right\rfloor
$$
zeros in decreasing order of modulus are simple and negative whenever $K>0$. There is strict separation in modulus from the remaining zeros. For $2000\le n<10000$ take $(R_*,e)=(j/13,1/8)$; for $n\ge10000$ take $(j/5,3/10)$. Combining this with the uniform twelve-root theorem gives the larger of the two bounds, capped at the degree. For example, at $j=8,n=20000$ this gives 38 outer roots.

The earlier [eventual all-row argument](../priority-frontier/partitions/fixed_threshold_rows.md) has a threshold depending on $j$. Here both the rank and the starting row are explicit. The proof needs a count on a complex circle because consecutive real sign changes alone cannot establish the ranks by modulus.

## A single analytic saddle

Put $A(z)=\sum_{k=1}^{j-1}z^k/k!$, $B(z)=e^z-1-A(z)$ and $P=P_{n,j}(t)=n![z^n]e^{A(z)+tB(z)}$. Put $\nu=n/j,\ U=j! B/z^j,\ V=(j-1)!B'/z^{j-1},\ h=zA'$. For $|w|\le R_*$ define $z=z(w)$, $d=z/w$ and $\Phi$ by

$$
 z=w\big((1-h(z)/n)/V(z)\big)^{1/j},\qquad
 \Phi(w)=A(z)+\nu d^j U(z)-n\log d-\nu.
$$

Take the logarithmic branches from 1. At $w=0$, define $d$ by the analytic factor multiplying $w$ in the saddle equation, so $d(0)=1$. The two solutions on overlapping disks agree by the uniqueness proved below. We first establish
$$
              |\Phi'(w)-\mu|\le e\mu. \tag{1}
$$
Let $a=2/25$ on the small disk and $a=43/200$ on the large disk. Write $Z=aj,\ v_0=a/(1-a),\ \kappa=Ze^Z/n$, and $J=-\log(1-\kappa)-\log(1-v_0)$. On $|z|\le Z$, factorial-series bounds give $|V-1|\le v_0,\ |h/n|\le\kappa$. The absolute logarithm of the multiplying factor in the saddle equation is at most $J/j$. Since $R_*\exp(J/j)<Z$, Rouché gives one root, counted with multiplicity, inside the circle $|z|=Z$. This unique simple root depends analytically on $w$. Thus $j|\log d|\le J,\ |d-1|\le d_0-1$ with $d_0=\exp(J/j)$.

Let $D=\sum_{k\ge0}(k+1)(j+1)!z^k/(j+k+1)!$. Differentiating at the saddle, using $V-U=zD/[j(j+1)]$, gives
$$
 \Phi'=d A'(z)+\frac{n}{j(j+1)}d(1-h/n)D/V .
$$
On the small disk a bound for $\eta=|D/V-1|$ is
$(3a/5+\sum_{k\ge2} k a^k)/(1-v_0)$. Indeed the ratio of the degree-$k$ coefficients of $D,V$ is $(k+1)j(j+1)/[(j+k)(j+k+1)]$, which differs from 1 by at most $3/5$ for $k=1$ and at most $k$ thereafter. On the large disk multiply both series by $1-z/j$. The new denominator differs from 1 by at most $b=a^2/[j(1-a)^2]$, by comparing consecutive coefficients. For $k\ge1$ the transformed numerator has coefficient $(1-k(k+1)/j)(j+1)!/(j+k+1)!$. Consequently
$$
 \eta\le\frac{3a/5+4a^2/25+\sum_{k\ge3} k(k+1)(4a/5)^k/5+b}{1-b}.
$$
The bound $(d_0 e^Z-1)/\mu+d_0-1+d_0(\eta+\kappa(1+\eta))<e$ proves (1). The [Arb verifier](sector_ranks.py) proves these and the scalar inequalities below at the worst permitted $n$ in each regime. Their left sides decrease or stay fixed as $n$ increases, except for the cut-coverage lower bound, which increases.

## Relative error in each of the $j$ sectors

Put $t=n(j-1)!/w^j,\ F=A+tB,\ \omega=e^{2\pi i/j}$. Splitting the Cauchy circle into equally long arcs yields the exact identity
$$
 w^n P(t)/n!=\sum_{b=0}^{j-1}\omega^{-bn}I(\omega^b w),\qquad
 I(w)=\frac1{2\pi j}\int_{-\pi}^{\pi}\exp(F(we^{iu/j})-i\nu u)\,du .
$$
The marking $t$ is unchanged by rotation. All expressions at $w=0$ are interpreted by continuity. We will use $I=C_\nu e^\Phi(1+\epsilon)$, with $C_\nu>0$ independent of $w$, and $|\epsilon|<0.015$ or $0.075$ in the small or large disk, respectively.

In the log coordinate $\log(z'/w)$, shift the integration segment by $\log d$. Join its ends with straight segments. At $z'=z e^{iu/j}$ subtract the peak exponent $\nu+\Phi$. The remainder is $\nu(e^{iu}-1-iu)+\Delta$, where
$$
 |\Delta|\le \tfrac12\nu M u^2,\qquad
 M=\sum_{k\ne j}\frac{k|[z^k]F|\,|z|^k}{n}|k/j-1|
 \le \kappa+\frac{1+\kappa}{1-v_0}\frac{a}{j(1-a)^2}.
$$
Here $\sum k[z^k]F\,z^k=n$ by stationarity. For $b\ge0$, integrating the derivative gives
$|e^{ibu}-1-b(e^{iu}-1)|\le b|b-1|u^2/2$. The terms $k<j$ are bounded by $\kappa$. For $k=j+l,\ l\ge1$, the coefficients in $V$ contribute at most $a^l$, with the additional factor $l/j$.

For $H_\nu=\int_{-\pi}^{\pi}e^{\nu(e^{iu}-1-iu)}du$, conjugation gives reality and the Gaussian comparison gives $H_\nu>0.95\sqrt{2\pi/\nu}$. On $|u|\le1$, the exponent differs from $-\nu u^2/2$ by at most $\nu|u|^3/6$, with both real parts at most $-11\nu u^2/24$. Off this interval, use $1-\cos u\ge2u^2/\pi^2$ on $[-\pi,\pi]$ and bound the Gaussian tail out to infinity. The integral error due to $\Delta$ on $|u|\le1$, divided by $H_\nu$, is at most $M/[2(0.95)(11/12-M)^{3/2}]$, by $|e^v-e^w|\le |v-w|\max(e^{\Re v},e^{\Re w})$. The remaining integrand difference is bounded by $2e^{-0.15\nu u^2}$.

On a connector $z'=w e^{\pm i\alpha}d^\lambda,\ 0\le\lambda\le1$, the real exponent relative to the peak is bounded by
$$
 2(e^Z-1)-2\nu\{2-e^J(1+v_0)\}+\nu J<-\nu/10 .
$$
Indeed the two terms $d^{\lambda j}U(z'),d^jU(z)$ occur with negative signs and have real parts at least $2-e^J(1+v_0)$. The connector lengths in the $u$ coordinate total $2j|\log d|$. Dividing all errors by $H_\nu$ proves the asserted bounds with $C_\nu=e^\nu H_\nu/(2\pi j)$. The tail integrals in the verifier use $\int_{|u|\ge1}e^{-c\nu u^2}du\le e^{-c\nu}/(c\nu)$.

## Absolute ranks from winding

Write $\psi(R)=\Im\Phi(Re^{i\alpha})$. From (1),
$\psi'(R)\ge\mu(\sin\alpha-e)>0$. Integration of $\Phi'-\mu$ along the chord between conjugate arguments gives $|\psi(R)-\mu R\sin\alpha|\le e\mu R\sin\alpha$. For every $1\le k\le K$ there is a unique cut $R_k\le R_*$ with $\psi(R_k)=\pi(k+s/j)$.

The normalized left side $w^{n-s}P(t)/n!$ is a polynomial in $w^j$, with positive constant term. On the cut write $w=R_k e^{iv},\,0\le v\le\alpha$, and factor $C_\nu w^{-s}e^{\Phi(w)}$ out of this polynomial. We show the remaining factor stays in the open right half-plane. Put $Y=\mu R_k$. For a competitor with absolute principal angle $\beta\ge v$, dividing by the main exponential gives modulus at most
$$
 \exp\{-2Y\sin((\beta-v)/2)[\sin((\beta+v)/2)-e]\} .
$$
This follows by integrating (1) on a chord, using conjugation for negative angles. Keep the nearest competitor, of angle $v-2\alpha$, and denote its relative term, including its root of unity and before sector error, by $q_1$. The next absolute angle is $2\alpha+v$, and the others are at least $4\alpha-v$. Since $Y\sin\alpha\ge\pi k/(1+e)$, their combined modulus is bounded by
$$
 S=e^{-2\pi k(\sin\alpha-e)/(1+e)}
       +5e^{-2\pi k(\sin(2\alpha)-e)/(1+e)} .
$$
For the latter group, $\sin((\beta+v)/2)\ge\sin(2\alpha)$ follows from $j\ge5$ and $\beta\le\pi$.

At $v=\alpha$, $\arg q_1=2s\alpha-2\psi=-2\pi k$. Set $b=\alpha-v$. The variation from this phase is at most $Yb(\sin\alpha\, b+2e)$, by computing the linear part $\mu w$ exactly and bounding the error along the two arcs. Also $|q_1|\le e^{-2Y\sin b(\sin\alpha-e)}$. Take $h=1/2$ on the small disk or $h=3/4$ on the large disk. If $|q_1|>h$, then $Yb\le(-\log h)(\alpha/\sin\alpha)/[2(\sin\alpha-e)]$, and this phase variation is less than $\pi/2$. Otherwise $\Re q_1\ge-h$. With $\epsilon_*$ the sector error bound, the verifier checks $S+\epsilon_*(1+h+S)<1-h$ and $S+\epsilon_*(2+S)<1$. These estimates give strict positivity of the real part in both cases. They apply for $k\ge1$ on the small disk and $k\ge6$ on the large disk. At $n\ge10000$ the first five cuts already lie in the small disk.

At both ends of the arc the bracket is real and positive, as the polynomial is real there and the prefactor phase is respectively $0,\pi k$. Hence its net argument change is zero. The polynomial's change is $\pi k$, and conjugation supplies the other semicircle. The argument principle counts exactly $k$ zeros inside $|w^j|<R_k^j$, with no boundary zero. Its sign at the negative endpoint is $(-1)^k$. Between successive cuts it therefore gains one simple negative zero and no other zero. Finally $t=n(j-1)!/w^j$ inverts moduli, giving the asserted outer ranks.

The sector decomposition and explicit constants were proposed by a project-funded reasoning API. A second independent API referee examined the nonintegral sector contours, the removable origin, the close pair of sectors and the winding count. The coefficient definitions and the common-branch identification above incorporate its corrections. Run <code>python3 sector_ranks.py</code> with python-flint 0.9.0 to verify all numerical inequalities used in both regimes. The explicit coefficient identities and disk counts were also checked in the project. The subsequent [all-row classification](partition_classification.md) uses the small-radius sign tests here and proves the signs on the complementary parameter ranges.
