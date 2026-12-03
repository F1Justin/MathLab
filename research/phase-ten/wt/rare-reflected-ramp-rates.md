# A rare reflected ramp and the sharp finite-table transition

Let \(u(x)=2(1-x)\mathbf1_{[0,1]}(x)\). Take a two-branch WT window law consisting of this ramp and its reflection, with probabilities \(1-p,p\), \(0\le p\le1/2\), and permit different bounded real tables on the two branches. Both windows have exact mass one and energy \(4/3\). Their aggregate autocorrelation is the exact ramp autocorrelation \(A\ge0\), for every \(p\) and every translation of either window. Write \(\rho>0\) for the height of the first upper-half-plane zero of \(\widehat u\), in the convention \(e^{-izx}\), and \(a_R=e^{-\rho R}\).

The declared window and each centered table-shoulder transition fit in \([-R,R]\). If the two physical window intervals are fixed at \([-1/2,1/2]\), then the least full finite-table cost satisfies
\[
      \boxed{\displaystyle
       \inf(\alpha\beta-8/9)\asymp\frac{a_R^2}{p+a_R}.}                 \tag{1}
\]
The comparison constants are absolute for every large \(R\) and all indicated \(p\), including vanishing \(p=p_R\). For \(p=0\) the order is \(e^{-\rho R}\), while every fixed \(p>0\) gives \(e^{-2\rho R}\). When \(p=e^{-\lambda R+o(R)}\), the limiting exponent is \(\max(\rho,2\rho-\lambda)\).

If the locations of the two unit window intervals may also be optimized inside \([-R,R]\), the corresponding infimum is
\[
                    \boxed{\asymp e^{-2\rho R}}                         \tag{2}
\]
uniformly for the same probabilities. In particular the common midpoint in (1) is material. These rates concern fixed ramp shapes and table width. The standard single **even** window approximation to \(A\) has a separate spectral-factor and autocorrelation-positivity problem.

In the full declared width \(v=2R\), (1) reads \(e^{-\rho v}/(p+e^{-\rho v/2})\) up to absolute factors. Its orders at \(p=0\) and at fixed \(p>0\) are \(e^{-\rho v/2}\) and \(e^{-\rho v}\), respectively. With optimized positions, (2) gives \(e^{-\rho v}\) for every \(p\).

## The ramp renewal tail and the exact objective

Let \(K=\delta_0+q(t)\mathbf1_{t>0}\,dt\) be the uniform waiting-time renewal measure, with \(1\le q\le e\). The [nearest-pole expansion](../../phase-nine/wt/renewal-boundary-moment.md) gives \(q(t)-2=c e^{(-\rho+iy)t}+\overline c e^{(-\rho-iy)t}+O(e^{-(\rho+\epsilon)t})\) with \(c\ne0\). With \(H=\mathbf1_{[0,\infty)}\), the shoulders in causal coordinates are \(S=\widetilde u*K/2\) and \(H=u*K/2\). The first one vanishes below \(-1\) and has tail
\[
     |S(x)-1|\le C e^{-\rho x},\qquad
             \|S-1\|_{L^2(T,\infty)}\asymp e^{-\rho T}\quad(T\ge0).    \tag{3}
\]
Its leading conjugate pair has nonzero coefficient since the reflected ramp transform does not vanish at the first upper zero of \(\widehat u\). For the lower bound integrate the squared leading sinusoid over one fixed period from \(T\), using its positive full-period mean and the exponential weight bounds on that interval. The smaller exponential remainder is negligible for large \(T\), and bounded \(T\) follow by positivity of the remaining tail norm.

Use \(g=\alpha-2/3\), so \(\Delta=4g/3\). The [exact branch-dependent slack identity](monotone-target-window-laws.md) says \(g\) is the sum of the branch-weighted squared \(L^2\) changes from the four reference shoulders and the two nonnegative aggregate cover surpluses integrated against \(K\). For windows \(w_1(x)=u(x-t_1)\), \(w_2(x)=\widetilde u(x-t_2)\), the two *left* references are \(S(x+t_1)\) and \(H(x+t_2)\). The two right references are \(H(x-t_1)\) and \(S(x-t_2)\). Both reference aggregate covers equal \(\widetilde u*H\) on the full line and one on the positive half-line. Fixing the unit intervals centrally means \(t_1=-1/2,\ t_2=1/2\).

## An exactly covering two-branch correction

First work with the unshifted \(u,\widetilde u\), translating the shoulders back at the end. For \(T=R-O(1)>1\) take the signed tail kernel
\[
         b_T=\mathbf1_{[T,\infty)}(dt-K/2),\qquad
                          \|b_T\|_2=O(e^{-\rho T}).
\]
It has density \(1-q/2\) there. In the left cover, where the slow shoulder \(S\) occurs on the branch of weight \(1-p\), add to the two shoulders respectively
\[
                 \widetilde u*b_T,\qquad
                           -\frac{1-p}{p}\,u*b_T\qquad(p>0).
\]
The aggregate added cover is exactly zero on the whole line by commutativity. The first increment equals \(1-S\) for \(x\ge T\), and the second vanishes for \(x\ge T+1\) since \(u*K/2=H\). Both vanish sufficiently far left. Thus the two modified shoulders are bounded, with the exact required constants at finite distance. On the right use the same construction with the slow branch of weight \(p\), giving coefficient \(p/(1-p)\) in the other increment. The branch-weighted sum of squared changes is \(O(a_R^2/p)\) by Young's inequality. All cover terms are zero. A fixed margin in \(T\) permits the half-cell translations and the entire transition to fit in \([-R,R]\).

There is also an \(O(a_R)\) construction uniform down to \(p=0\). For each individual slow shoulder \(S\), cut it to one beyond \(T\). Its possible deficit against \(u\) lies in \([T,T+1]\) and is \(O(e^{-\rho T})\) by (3). Add \(C e^{-\rho T}\widetilde u*\mathbf1_{[T-1,T+2]}\) to the clipped shoulder. The extra cover is nonnegative and at least the entire deficit on that interval since \(A\) has mass one and radius one. Its surplus against \(K\) is \(O(e^{-\rho T})\) by fixed support length and bounded density. The other orientation \(H\) has exact cover without any change. This proves the upper side of (1) by the smaller of the two constructions. Providing the two ends in each finite table preserves all lags and the original energies.

## The simple zero and the lower side of the transition

Let \(z_0=y+i\rho\) be the indicated simple zero and \(c_0=\widehat{\widetilde u}(z_0)/(iz_0)\ne0\). Write \(D_1,D_2\) for the changes of the two left shoulders from their references and put
\[
            Z=(1-p)w_1*D_1+p w_2*D_2 .
\]
It is compactly supported, since the actual full cover and \(\widetilde u*H\) coincide with the same two constants outside a finite interval. On the positive half-line \(Z\) is the actual surplus. Hence \(\int_0^\infty Z\le g\) by \(q\ge1\), and \(\|Z\|_2\le\sqrt g\) by the weighted \(L^2\) bound and the unit \(L^1\) norms of the two windows. The contribution to \(\widehat Z(z_0)\) from the negative half-line is at most \(C\sqrt g\) by Cauchy–Schwarz against \(e^{\rho x}\).

The second left reference is a translated step, so \(D_2\) is supported on \([-R,R]\) whenever the window intervals are admissibly placed. If \(p>0\), \(\|D_2\|_2\le\sqrt{g/p}\). Evaluation of the entire compact error at \(z_0\) gives
\[
     \widehat Z(z_0)=-(1-p)c_0+
                    p e^{-it_2z_0}\widehat{\widetilde u}(z_0)
                                      \widehat D_2(z_0).                \tag{4}
\]
Indeed the finite first shoulder has a transform away from zero given by its compact derivative divided by \(iz\), multiplied by \(\widehat w_1\) which vanishes at \(z_0\). The second translated step leaves precisely \(p c_0\) out of the reference \(c_0\). The evaluation for \(p=0\) has no second term. Cauchy–Schwarz on \([-R,R]\) bounds that term by \(C e^{\rho(R+t_2)}\sqrt{pg}\).

For the centered windows the positive support of \(Z\) ends by \(R+1\), giving \(|\widehat Z(z_0)|\le C(\sqrt g+e^{\rho R}g)\). Since \(1-p\ge1/2\), (4) implies
\[
           1\le C\big[\sqrt g+e^{\rho R}(g+\sqrt{pg})\big].
\]
If \(g\) is smaller than a sufficiently small fixed constant, \(g+\sqrt{pg}\ge c a_R\). Either \(g\ge c' a_R\) or \(pg\ge c'a_R^2\), which proves (1). Larger \(g\) satisfies the result directly.

## Optimizing the physical positions

Choose \(t_1=R-C_0,\ t_2=-R+C_0\) with a fixed sufficiently large \(C_0\). In causal coordinates the two nontrivial slow shoulders now have positive cutoff length \(2R-O(1)\), while their left starting points and the two step shoulders still fit inside the declaration. Apply the individual positive repairs above with \(T=2R-O(1)\), including a fixed margin for their compact correction intervals. Undoing the translations puts both complete tables in the declared geometry and gives \(g=O(e^{-2\rho R})\).

For arbitrary admissible \(t_1,t_2\), the positive support of \(Z\) ends by \(2R\), and (4) gives
\[
        1\le C\big[\sqrt g+e^{2\rho R}g+
                             e^{\rho(R+t_2)}\sqrt{pg}\big].             \tag{5}
\]
If \(p>0\), the right reference \(S(x-t_2)\) of that same branch is forced to its plateau for \(x>R\). Its squared residual in (3) therefore gives \(\sqrt g\ge c\sqrt p\,e^{-\rho(R-t_2)}\), uniformly also when \(R-t_2\) stays bounded. Consequently the last term of (5) is at most \(C'e^{2\rho R}g\). When \(p=0\) it already vanishes. This proves \(g\ge c'e^{-2\rho R}\) for all admissible positions and establishes (2).

The classical ramp renewal construction and optimal floor are due to Akwei, and the general stability and logarithmic witness-width lower bound to Akwei and Williams. The estimates here compare the actual finite-width excess for the specified window laws and positional conventions. [Akwei's account of the ramp and renewal method](https://github.com/johnakwei/Science) · [Akwei and Williams, v05](https://doi.org/10.5281/zenodo.24326518)
