# The sharp proportion of genuinely nonreal Gamma zeros at large shape

Fix an integer \(j\ge2\), put \(m=j-1\), \(X(w)=\sum_{k=1}^m w^k/k!\), and write \(X(\eta)=\kappa\). For \(j\ge6\) set \(b=1-\cos(2\pi/m)\), and let \(v_b\in(0,\pi/2)\) be the unique solution \(v_b\cot v_b=b\). For \(2\le j\le5\) put \(v_b=0\). If \(f_{n,j,\kappa}\) is the fraction of nonreal zeros among the \(\lfloor n/j\rfloor\) physical row zeros, counted with multiplicity, then
\[
 \boxed{\displaystyle
 \lim_{\kappa\to\infty}\eta\,\liminf_{n\to\infty}f_{n,j,\kappa}
  =\lim_{\kappa\to\infty}\eta\,\limsup_{n\to\infty}f_{n,j,\kappa}
  =\frac{j v_b}{\pi}.}
\]
Thus at every fixed \(j\ge6\) the sharp order is \(\kappa^{-1/(j-1)}\) since \(\eta\sim((j-1)!\kappa)^{1/(j-1)}\). At the original cutoff \(j=9\), \(v_b\cot v_b=1-1/\sqrt2\). The same constant governs \(\eta\) times the nonreal mass of the fixed-shape limiting measure. A positive density of finite-row collisions and a nonzero fraction at any one fixed shape are compatible with this thinning as shape increases.

## A uniform negative branch out to any fixed fraction of the pole radius

Write \(Y(w)=e^w-1-X(w)\), \(G_\kappa(w)=Y(w)/(1-X(w)/\kappa)\). In \(|w|\le c\eta\), for each fixed \(0<c<1\), we have \(|X(w)|/\kappa\le X(c\eta)/X(\eta)\le c\) by the positive monomials of \(X\). Thus there is no pole here, and solving the physical denominator is exactly \(G_\kappa(w)=\kappa/x\) for \(x\ne0\).

On a circle of radius \(r\le c\eta\) the normalized transform \(G_\kappa(re^{it})/G_\kappa(r)\) is the characteristic function of \(K=K_Y+U\), with independent summands. Here \(K_Y\) is Poisson of mean \(r\) conditioned to be at least \(j\), and \(U\) is a sum of \(N\) independent jumps in \(1,\ldots,m\), where \(\Pr(N=l)=(1-q)q^l,\ q=X(r)/\kappa\). Each jump has probabilities \(r^k/(k!X(r))\). They are independent of \(N\). This follows by evaluating the two factors of \(G_\kappa\) at \(re^{it}\) and \(r\). In particular \(\mathbb E U^4=O_{j,c}(1)\). As \(r\to\infty\) at fixed cutoff, the tilted Poisson has mean \(r+o(1)\) and variance \(r+o(1)\): the removed lower probabilities and all their fixed polynomial multiples are exponentially small. Consequently
\[
 \mu=\mathbb EK=r+O_{j,c}(1),\qquad \sigma^2=r+O_{j,c}(1),\qquad
 \mathbb E(K-K')^4=O_{j,c}(r^2)
\]
for independent copies, by the fourth-moment bound for \(K_Y-K_Y'\) and bounded fourth moment of \(U\).

For \(r\) above a sufficiently large fixed \(R_{j,c}\), the [angular maximum argument](high-cutoff-global-real-law.md) applies uniformly in the shape. Here are the precise replacements. The full characteristic modulus is at most that of \(K_Y\), so the all-frequency estimate (1) there gives deficit at least \(c_0 r t^2/(1+C_0 r t^2)\), \(|t|\le\pi\), for its squared modulus and absolute constants after increasing \(R_{j,c}\). At \(|t|\le B/\mu\), the fourth-moment derivative test gives strict modulus decrease for \(t>0\), and \(|\gamma'-\mu|\le2\sigma^2 |t|\) gives strict increase of the argument. It reaches \(\pi\) by \(2\pi/\mu\). For absolute \(B\) large and \(r\) large enough thereafter, all \(|t|\ge B/\mu\) have strictly larger deficit than the bound \(\sigma^2(2\pi/\mu)^2\) at the principal angles. The negative-direction maximum is therefore exactly the principal conjugate pair, with a simple transverse tie. Its upper angle is
\[
                   \theta_\kappa(r)=\pi/r+O_{j,c}(r^{-2}).             \tag{1}
\]
Indeed integrating the argument derivative gives \(|\pi-\mu\theta_\kappa|\le\sigma^2\theta_\kappa^2\).

This same negative ray continues from \(R_{j,c}\) down to zero for every sufficiently large \(\kappa\). On a compact interval of radii away from zero, \(G_\kappa\to Y\) analytically on a common disk. The [all-cutoff typical theorem](all-cutoffs-typical-real-law.md) supplies the negative pair, strictly positive angular argument derivative there and strictly negative angular modulus derivative on the positive-angle branch. For the last two facts one may use the [first-strip argument](first-angular-strip.md), since the principal crossing has \(0<\Im w<\pi\). All other negative-direction preimages on the circle have a strictly smaller image modulus. A subsequence of competitors in the compact annulus would limit to a competitor for \(Y\); near the principal angles the angular derivative instead gives local uniqueness. These strict comparisons and the derivatives persist uniformly on the compact annulus.

Near zero,
\[
 G_\kappa(w)=\frac{w^j}{j!}\big(1+d_\kappa w+O_j(w^2)\big),\qquad
 d_\kappa=(j+1)^{-1}+\kappa^{-1},
\]
uniformly with derivatives for \(\kappa\ge1\) on a small fixed disk. The negative direction is attained at angles \((2k+1)\pi/j+O_j(r)\) modulo \(2\pi\). Only the two with largest cosine can maximize the modulus to first order since \(d_\kappa\ge1/(j+1)\). They are simple conjugates. The positive branch has angle \(\pi/j-(d_\kappa/j)r\sin(\pi/j)+O_j(r^2)\), with the differentiated remainder \(O_j(r)\), so it decreases strictly at zero. This and the compact and large-radius arguments exhaust \((0,c\eta]\). The Cauchy–Riemann identities for a fixed image direction show that its maximal image modulus increases strictly throughout, while the upper preimage angle decreases. Hence every negative target reached up to radius \(c\eta\) has just the displayed pair of smallest-modulus denominator zeros.

On any compact piece of this physical negative branch at a fixed large \(\kappa\), the two dominant simple singularities give at least \(n|\theta_2-\theta_1|/\pi-O(1)\) distinct negative row zeros by [alternating coefficient signs](high-cutoff-typical-pareto.md). Exhaust the end \(r\downarrow0\) at this fixed shape, whose angle tends to \(\pi/j\). Thus the real fraction from the exterior physical mark interval alone has row lower limit at least
\[
                   1-\frac j\pi\theta_\kappa(c\eta)
                         =1-\frac j{c\eta}+O_{j,c}(\eta^{-2}).          \tag{2}
\]

## Recovering the real part of the rare layer

Fix \(v_b<v_1<v_2<\pi\), and consider the negative physical markings
\[
 x=-s_\kappa Q(v),\qquad s_\kappa=X'(\eta)e^{-\eta},\qquad
 Q(v)=\frac{v}{\sin v}e^{-v\cot v},\qquad v_1\le v\le v_2 .
\]
The [Lambert layer classification](large-shape-complex-edge.md) gives exactly two dominant simple roots there for each sufficiently large finite shape. More explicitly, the upper one satisfies
\[
         w_+ =\eta+v\cot v+i v+o(1)
\]
uniformly with one derivative in \(v\). Its radial offset \(v\cot v\) is strictly less than the nearest nonprincipal polynomial-branch offset on this compact interval (use \(+\infty\) at \(j=2\)). Among the Lambert offsets precisely the principal pair attains the minimum, by the strict ordering on the open cut; at equal real parts two Lambert solutions have equal modulus and can only be conjugates. Compactness, the bounded-offset classification and Rouché then give a gap to all further roots. Uniform convergence of the two locally analytic simple branches on complex neighborhoods gives the derivative estimate by Cauchy. In particular \(\eta\arg w_+\to v\) in \(C^1[v_1,v_2]\). The same actual-row sign count supplies a further lower real fraction of \(j(v_2-v_1+o(1))/(\pi\eta)\), taking \(n\to\infty\) first at each shape.

These negative zeros are in disjoint intervals from those in (2). The latter have magnitude at least \(\kappa/G_\kappa(c\eta)\ge\kappa(1-c)e^{-c\eta}\), which divided by \(s_\kappa\) tends to infinity, whereas \(Q(v)\) stays bounded on the fixed rare interval. Hence
\[
 \limsup_{\kappa\to\infty}\eta\limsup_{n\to\infty}f_{n,j,\kappa}
                  \le j/c-j(v_2-v_1)/\pi .
\]
Let \(c\uparrow1,\ v_1\downarrow v_b,\ v_2\uparrow\pi\). For \(j\ge6\) the matching lower bound is the limiting nonreal Lambert-arc mass \(jv_b/\pi\), using compact subsets of its two open nonreal arcs and the fixed-shape open-set lower bound for actual rows. For \(j\le5\) nonnegativity suffices. The same upper estimate holds for the nonreal mass of the fixed-shape zero law by applying the open-set lower bound to the nonreal plane. The same Lambert-arc lower bound gives equality there as well. [Independent audit of the two counts](../verification/sharp-nonreal-fraction-independent-review.md) · [Conditional locations of the nonreal roots](conditional-nonreal-law.md)
