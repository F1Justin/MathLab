# Every fixed cutoff has a positive Gamma interval with all orders and all shifts

**Theorem.** For each integer \(j\ge2\) there is a constant \(\kappa_j>0\) such that simultaneously for **every** \(0<\kappa\le\kappa_j\), **every** \(n\ge1\) and every \(1\le h\le j\), the Gamma rows \(R_{n,j}^{(\kappa)}\) and \(R_{n+h,j}^{(\kappa)}\) have simple negative zeros and strictly interlace with the orientation of the circular rods. Constants use the empty-root convention. The bound is independent of the row. Its value can depend on \(j\); for \(j=2\) there is an [explicit previously proved interval](quadratic-interlacing-window.md).

In fact put
\[
 X_\xi(z)=\sum_{p=1}^{j-1}\xi^{p-1}z^p/p!,\qquad
 U(z)=j!\sum_{k\ge0}z^k/(j+k)!,\qquad
 P_n(x)=[z^n](1-X_\xi(z)-x z^j U(\xi z))^{-a}.
\]
There is a whole independent rectangle \(0<a,\xi\le\epsilon_j\) with the same window property. The Gamma normalization is \(a=\xi=\kappa,\ P_n(x)=\kappa^nR_{n,j}^{(\kappa)}(j!x/\kappa^{j-1})/n!\). Both scales in this display are positive. No upper bound on \(n\), computation of a row discriminant, or numerical root isolation enters the proof.

## The rod pencil and the first possible loss

For fixed \(n\ge1\), \(P_n(x)/a\to[z^n](-\log(1-z-xz^j))=C_n(x)/n\) as \((a,\xi)\to(0,0)\), coefficientwise. The circle rod polynomials \(C_n\) have the strict full \(j\)-window by their [elementary recurrence](../../phase-nine/ordered/strong-mixing.md). Each fixed finite window thus persists in a neighborhood of the origin in the parameter plane.

Suppose the asserted rectangle failed. For a sequence \(a_\ell,\xi_\ell\to0\) choose a failing row pair. The lower indices must tend to infinity after passing to a subsequence, and the shift \(h\) may be fixed. Run the path \((\lambda a_\ell,\lambda\xi_\ell)\), \(0<\lambda\le1\), from its strictly interlacing beginning. All leading and constant coefficients are positive along this path and at the normalized rod limit. The degree stays \(\lfloor n/j\rfloor\). A first loss therefore forces a common negative root: any repeated root of either row at this first boundary is the limit of two adjacent roots with a root of the other row between them. Roots cannot escape through zero or infinity on this fixed finite path. Denote the common marking by \(-b_\ell\), \(b_\ell>0\), and use \(a,\xi\to0,\ n\to\infty\) for the parameters at the first losses. We exclude all possible limits of \(b_\ell\).

At the rod endpoint the denominator is \(1-z+bz^j\). If two distinct zeros have the same modulus, they are conjugate: \(|z-1|=b|z|^j\) puts both on a second circle with center 1. The unique positive double root occurs at \(z_*=j/(j-1)\), \(b_*=(j-1)^{j-1}/j^j\), and it is exactly double. For \(0\le b<b_*\) the smaller positive root is the unique nearest root. It starts alone at 1 for \(b=0\), and no extra root can match its modulus before the positive double. At \(b_*\) there are no other minimizers. For \(b>b_*\) the newly separated conjugate pair stays the sole pair of minimizers: a change in that status would produce two distinct nonconjugate roots of equal modulus or another collision. Its upper angle belongs to \((0,\pi/j)\). Indeed it begins at zero and the imaginary-part equation \(R\sin\theta=b R^j\sin(j\theta)\) forbids reaching \(\pi/j\) at a finite positive \(b\).

## Finite limits of the negative marking

Uniform convergence of the denominators on \(z\)-disks and the implicit function theorem continue each isolated root or cluster for small \(\xi\). At \(b_*\) the equations \(D=D_z=0\) have a real-analytic local solution \((b_\xi,z_\xi)\) since \(D_b\ne0,\ D_{zz}\ne0\). The two nearby roots are positive real to the left of \(b_\xi\) and a conjugate pair to its right, by expansion of \(b=(X_\xi(z)-1)/(z^jU(\xi z))\) about its nondegenerate real local maximum. There is a fixed gap from this cluster to the other roots in modulus. These conclusions hold in a common neighborhood. If \(b_\ell\to b<b_*\), the single simple dominant positive root remains isolated, and \(P_n(-b_\ell)\ne0\). For example after normalizing that root to 1 write \(D=(1-z)H\), with \(H(0)=1\) zero-free on a disk larger than 1. Its power \(H^{-a}\) has constant term 1 and all subsequent coefficients \(O(a q^{-k})\) for some \(q>1\). Convolution with \(b_n(a)=(a)_n/n!\) shows that the relative error in the leading positive coefficient is \(O(a)+o(1)\). For \(1\le k\le n/2\), \(b_{n-k}(a)/b_n(a)\le2\); for \(n/2<k<n\) it is \(O(n)\), and for \(k=n\) it is \(O(n/a)\). All constants are uniform along the sequence. The case \(b=0\) is included.

If \(b_\ell\to b_*\) from the real-pair side, normalize by the geometric mean of the two positive roots, giving \(D=(1-e^{\tau}z)(1-e^{-\tau}z)H(z)\), \(\tau\ge0\) small. The same coefficient estimate applies with positive \(G_m=[z^m]((1-e^\tau z)(1-e^{-\tau}z))^{-a}\). Indeed \(G_m/b_m(2a)=\mathbb E Z^m\) for \(Z=\cosh\tau+(2V-1)\sinh\tau>0\), \(V\sim{\rm Beta}(a,a)\), by binomial expansion. Since \(\mathbb E Z=\cosh\tau\ge1\), its moments are nondecreasing by log convexity. Thus \(G_{n-k}/G_n\le b_{n-k}(2a)/b_n(2a)\) and the preceding bounds apply as \(a\to0\), including at \(\tau=0\). The analytic cofactor is again bounded and zero-free on a common larger disk after division by the two roots. This excludes zeros on this side.

For a finite limit \(b>b_*\), or for the complex-pair side near \(b_*\), normalize the conjugate pair to \(\zeta=e^{i\theta},\bar\zeta\), and write \(D=(1-z/\zeta)(1-z/\bar\zeta)H(z)\) with the same cofactor bounds. Multiplication of the degree-\(m\) coefficient by the positive scaling factor does not affect common zeros. Call the normalized coefficients \(C_m\).

If \(n\theta\to x<\infty\), the beta laws tend weakly to \((\delta_0+\delta_1)/2\) as \(a\to0\), for example by symmetry and \(\mathbb E[V(1-V)]\to0\). Then
\[
 \frac{C_n}{b_n(2a)}\longrightarrow\cos x,\qquad
 n\left(\frac{C_{n+h}}{b_{n+h}(2a)}-\frac{C_n}{b_n(2a)}\right)
                  \longrightarrow-hx\sin x .                           \tag{1}
\]
For the quadratic factor the normalized coefficients are \(\mathbb E Z^m\), now with \(Z=\cos\theta+i(2V-1)\sin\theta\). For fixed \(k\), \(Z^{n-k}\to e^{ix(2V-1)}\) uniformly in \(V\), and \(n(Z^h-1)\to ihx(2V-1)\) uniformly. For \(k\le n/2\), the coefficient ratio \(b_{n-k}(2a)/b_n(2a)\le2\) and its relative change under \(n\mapsto n+h\) is \(O_h(k/n^2)\) by telescoping. Convolving with \(H^{-a}\) consequently leaves (1) unchanged: nonconstant coefficients are \(O(aq^{-k})\) and the terms \(k>n/2\), including the extra \(h\) terminal terms, cost \(O_h(n^2q^{-n/2})\) even after normalization of the difference. A common zero would force both \(\cos x=0\) and \(x\sin x=0\), which is impossible.

If \(n\sin\theta\to\infty\), use the two radial slits of the [neighboring-amplitude estimate](quadratic-unit-shape-interlacing.md) at an outer circle \(q>1\) inside the cofactor disk. For clarity its formulas remain uniform down to \(a=0\) as follows. At \(0<a<1/2\), define \(M_n=\mathbb E_n F(t)\) where the probability density on \(t>1\) is proportional to \((t-1)^{-a}t^{-n-1}\), and \(F(t)=H(t\zeta)^{-a}(1-te^{2i\theta})^{-a}\) up to \(q\), constant afterwards. Then
\[
 C_n/(2b_n(a))=\operatorname{Re}(\zeta^{-n}M_n)
                    +O(q_1^{-n}(\sin\theta)^{-a}),\qquad
 |M_n|\asymp(\sin\theta)^{-a},\quad
 |M_{n+h}-M_n|\le C_h(\sin\theta)^{-a-1}/n^2                         \tag{2}
\]
for some \(q_1>1\). On the outer contour subtract 1 from \(D^{-a}\) (its positive-degree coefficients are unaffected); the uniform bound there is \(O(a)\) because the logarithms on the arcs are bounded. Dividing by \(b_n(a)\ge a/n\) is therefore harmless. In the omitted slit tail \(t>q\), the prefactor \(\sin(\pi a)/\pi\le a\) similarly cancels the small normalization. The Lipschitz bound on \(F\) is \(C(\sin\theta)^{-a-1}\), while \(\mathbb E_n(t-1)=O(1/n)\), giving the asserted modulus comparison. The neighboring estimate is the covariance of \(F(t)\) with \(t^{-h}\), divided by \(\mathbb E_n t^{-h}\), uniformly bounded below. The variance of \(t\) is \(O(n^{-2})\) by the second beta moment. These arguments give (2) with no positive lower bound on \(a\). At a common zero (2) forces
\[
              |\sin(h\theta)|\le C_h/(n^2\sin\theta)+O(q_1^{-n}).
\]
For limits in a compact subinterval of \((0,\pi/j)\) the left side stays positive; as \(\theta\to0\) it is comparable to \(\sin\theta\). Both contradict the indicated regime. These are all possible angles for finite \(b\).

## The unbounded negative marking

For \(b_\ell\to\infty\) set \(u=b_\ell^{-1/j}\) and use the analytic normalized denominator
\[
       \widetilde D_u(z)=1-X_\xi(uz)+z^jU(\xi uz).
\]
The proof of the [exterior root theorem](fixed-cutoff-exterior.md) and its [full shift comparison](exterior-interlacing-window.md) applies with \(g=1+\xi/(j+1)\), uniformly bounded above and below as \(\xi\to0\). We detail the only new endpoint issue, the vanishing of \(a\). The \(j\) analytic branches stay separated in angle, start at the \(j\)th roots of \(-1\), and satisfy \(\zeta_\omega=\omega(1-g\omega u/j+O(u^2))\). Their local analytic multipliers equal \(j^{-a}+O(u)\) and are bounded away from zero. For the uniform coefficient expansion, subtract \(1\) from \(\widetilde D_u^{-a}\) and use the models \(c_\omega((1-z/\zeta_\omega)^{-a}-1)\). On the outer arcs the remainder is \(O(a)\). Near a slit point, the analytic multiplier of \((1-z/\zeta_\omega)^{-a}\) differs from its value there by \(O(a|1-z/\zeta_\omega|)\); subtraction of its linear Taylor term leaves \(O(a|1-z/\zeta_\omega|^2)\). The analytic terms across each local slit integrate to zero there. The circle of relative radius \(1/n\) and the two banks thus give, after division by \(b_n(a)\asymp a n^{a-1}\), respectively the uniform \(O(1/n)\) and \(O(1/n^2)\) remainders of those exterior theorems. The comparison \(b_n(a)\asymp a n^{a-1}\) holds uniformly on \(0<a\le1/2\) by the product formula.

For bounded \(nu\) the normalized row therefore converges up to its known residue sign to \(j^{1-a}(g nu/j)^r E_{j,r}(-(g nu/j)^j)\), with \(r=n\bmod j\); after factoring the exact monomial at zero this convergence is holomorphic there. The negative simple zeros of different sections are strictly separated, as proved in (3) of the exterior shift theorem. For \(h=j\), the normalized sum of the two rows has the first nonzero \(n\)-scaled limit \(-jvH'_r(v)\) with \(v=nu\). This follows by the same two-term expansion since \(1+\zeta_\omega^{-j}=-g\omega v/n+O(n^{-2})\) for *all* \(j\) branches. The limiting derivative is nonzero at every positive section root. For \(nu\to\infty\) the two directions \(e^{\pm i\pi/j}\) exceed the others by an exponential factor \(\exp(cnu)\). Their angular shift has sine bounded away from zero for \(h<j\). For \(h=j\) the sine is comparable to \(u\), and adding the two normalized rows cancels the contribution of every nondominant branch to \(O(u e^{-cnu})\) because \(1+(|\zeta_+|/\zeta_\omega)^j=O(u)\). The remaining error \(O(1/n)=o(u)\) cannot cancel the main sine at an earlier row root. These conclusions, including all constants on a sufficiently small \(u\)-disk, use the just-verified uniform estimates. Hence no common root can escape to infinity.

All possible first losses have now been excluded. This proves the simultaneous all-order, full-shift conclusion on some positive rectangle for every fixed \(j\). The question whether every \(0<\kappa\le1\) has the full property for all \(j\) remains open.
