# A double-peaked positive repair at the critical half height

For every sufficiently large $r$ there exists a bounded real even mass-one window of support in $[-r,r]$, of exact energy $4/3$, whose square $B\ge0$ satisfies
\[
 \|B-A\|_1\asymp\|B-A\|_1+\|B-A\|_\infty\asymp e^{-\rho r/2},
 \qquad T=\int_1^\infty xB(x)\,dx\asymp r e^{-\rho r/2}.
\]
The optimal complete-table cost at this window has order $r e^{-\rho r/2}$, witnessed by a deterministic symmetric table of declared radius $O(r)$. The repair density concentrates near the two half-radius points, replacing the plateau in the [half-height construction](half-height-endpoint.md).

**Critical-slope annular density.** Work first at radius $R$, and put $a=R/2$. Let $b=W\mathbf1_{[-a,a]}/\int_{-a}^a W$, where $W*W=A$. The ramp tail gives $W e^{\rho|\cdot|}\in L^1\cap L^2$. Its bilateral Laplace transform is strictly positive on $[-\rho,\rho]$, since its square is the transform of $A\ge0$ of mass one and it equals one at zero. Let $m>0$ be its minimum on this closed interval. Choose a fixed $D$ sufficiently large as below. With $g_D(t)=\sqrt{t^2+D^2}$, set
\[
 \Phi_R(x)=\rho\big[g_D(g_D(x)-a)-D\big],\qquad
 U_R(x)=Z_R^{-1} e^{-\Phi_R(x)}\mathbf1_{[-R,R]}(x).
\]
The even phase has $|\Phi'_R|\le\rho$, $|\Phi''_R|\le2\rho/D$, and differs from $\rho||x|-a|$ by at most $2\rho D$. In particular $Z_R\asymp1$, $\|U_R\|_2+\|U_R\|_\infty=O(1)$, and on $||x|-a|\le1$ the density is bounded below uniformly.

For all $x$, $|b*U_R(x)|\le C Z_R^{-1} e^{-\Phi_R(x)}$ by the slope bound and the critical weighted $L^1$ norm of $W$. For $|x|\le R-T_0$ one has the matching one-sided estimate $b*U_R(x)\ge c Z_R^{-1} e^{-\Phi_R(x)}$. Indeed choose fixed $T_0$ with $4\int_{|t|>T_0}|W(t)|e^{\rho|t|}\,dt<m/4$. On $|t|\le T_0$ both cutoffs are inactive for all large $R$. The ratio $e^{\Phi_R(x)-\Phi_R(x-t)}$ differs from $e^{t\Phi'_R(x)}$ by a relative factor at most $\exp(\rho T_0^2/D)-1$. Fix $D$ sufficiently large that integrating this difference against $|W|$ costs less than $m/4$. The truncated and full inner tilts differ by less than $m/4$ on the complementary $t$. The normalizing mass of the core tends to one, proving the lower estimate.

Set $p=K e^{-\rho a}$ for a fixed sufficiently large $K$ and $J=(1-p)b+pU_R$. Write $x\ge0$ by symmetry. On $0\le x\le2a$ the hard-square lower bound is $b*b(x)\ge-C e^{-\rho(a+|x-a|)}$. Up to $a$, subtract the dropped terms from $W*W=A\ge0$; in those terms $|t|+|x-t|\ge2a-x$. From $a$ to $2a$ the retained terms satisfy $|t|+|x-t|\ge x$. The critical weighted $L^2$ norm of $W$ bounds either resulting convolution by Cauchy–Schwarz. Until $R-T_0$, the mixed term $2p(1-p)b*U_R$ is at least $cK e^{-\rho(a+|x-a|)}$. Taking $K$ large dominates the core bound, with surplus at least $cp$ on $|x-a|\le1$.

On $R-T_0\le x\le R+a$, integration over $|t-x/2|\le1$ remains within both cutoffs for large $R$. It gives $U_R*U_R(x)\ge c e^{-2\Phi_R(x/2)}$. On this entire interval
\[
       \Phi_R(x)-2\Phi_R(x/2)\ge\rho a-O(1).
\]
For $x\ge2a$ the corresponding expression for $\rho||x|-a|$ is exactly $\rho a$; for $2a-T_0\le x\le2a$ it is at least $\rho(a-2T_0)$. Therefore half of $p^2U_R*U_R$ dominates the absolute mixed term after another fixed increase of $K$. On $R-T_0\le x\le R$ the remaining half is at least $cK^2 e^{-2\rho a}$ and dominates the hard core. Beyond $R$ that core vanishes, and beyond $R+a$ only the positive square remains. This proves $J*J\ge0$ on the whole line.

The core differs from $W$ in $L^1$ and $L^2$ by $O(a^{-3/2}e^{-\rho a})$. Young's inequality and the $L^2$ convolution bound give the two upper error estimates $O(p)$. The interval $|x-a|\le1$ supplies the matching $L^1$ lower bound and moment $\gg ap$. Conversely $T\le2R\|J*J-A\|_1=O(Rp)$. Smooth by an even compact probability kernel of support radius at most $p$, narrow enough to change the core window by $O(p)$ in both norms, and dilate by $1+O(p)$ to restore exact energy. These operations preserve nonnegativity and the positive lower mass on a fixed-width interval at distance comparable to $a$. Compact Lipschitz regularity of $A$ preserves the error upper bounds. Taking $R=r-2$ gives the stated window. The [WT moment-cost bounds](../../phase-nine/wt/moment-cost.md) with any buffer of order $r$ large enough that $2^{-q}\le p$ give the table assertion.

**A limitation of the global critical-slope estimate.** Suppose $U$ is any strictly positive density on $[-R,R]$ with $|\log U(x)-\log U(y)|\le\rho|x-y|$ there. Then
\[
 \frac{(U*U)(R)}{U(R)}
    \le\frac{2\|U\|_\infty}{\rho}(e^{\rho R/2}-1)
    \le\frac{2(e^{\rho R/2}-1)}{1-e^{-\rho R}}.
\]
Indeed, for $0\le t\le R$, bound the factor nearer to the right endpoint by $U(R)e^{\rho\min(t,R-t)}$ and the other by its supremum. To bound the supremum, integrate $U$ for distance $R$ along an available side of any maximum point. Consequently a proof demanding $p(U*U)(R)\ge cU(R)$ for a fixed $c>0$ requires $p\gg e^{-\rho R/2}$. The annular repair attains this scale. The argument allows improvements based on the actual signed mixed convolution, and on profile classes with different slope control.
