# Every window exponent below half the singularity height is feasible

Let $A=W*W$ be the ramp autocorrelation with its canonical real even root, and let $\rho$ be the nearest singularity height. For every $0<\gamma<\rho/2$ and all sufficiently large $r$ there is a bounded real even window $V_r$ of mass one, exact energy $4/3$, and support in $[-r,r]$ satisfying
\[
 V_r*V_r\ge0\quad\hbox{on }\mathbb R,\qquad
 \|V_r*V_r-A\|_1+\|V_r*V_r-A\|_\infty=O_\gamma(e^{-\gamma r}).
\]
The [two-cover theorem](feasible-windows.md) then gives deterministic symmetric WT tables of declared radius $H=(3+\gamma/\log 2)r+O(1)$ with $\Delta=O_\gamma(r e^{-\gamma r})$. In particular every cost exponent strictly below $(\rho/2)/(3+(\rho/2)/\log 2)$ in the declared radius is achieved. The construction uses only the inherited exponential tail of $W$, its positive real Laplace transform on $(-\rho,\rho)$, and nonnegativity of $A$.

## A lag-dependent lower bound for a hard cutoff

Write $g=\gamma/\rho$ and choose $g<a<1/2$. For a large $R$ put $B=W\mathbf1_{[-aR,aR]}$ and $b=B/\int B$. The tail $O(e^{-\rho |t|}|t|^{-3/2})$ and $W\in L^2$ give $M_2=\|e^{\rho|\cdot|}W\|_2<\infty$. On any measurable integration domain where $|t|+|x-t|\ge d$, Cauchy–Schwarz bounds the absolute integral of $W(t)W(x-t)$ by $M_2^2e^{-\rho d}$. Set $y=|x|/R$. If $y\le a$, the part removed from $A(x)$ has $|t|+|x-t|\ge 2aR-|x|$. If $y\ge a$, the triangle inequality on the retained integral gives $|t|+|x-t|\ge|x|$. Since $\int B\to1$ and $A\ge0$, these estimates yield
\[
 b*b(x)\ge -C \exp[-\rho R(a+|y-a|)]\qquad(0\le y\le2a).               \tag{1}
\]
Outside this range the hard-cutoff square vanishes. The worst exponential defect occurs near $|x|=aR$.

## A compact repair with a flat central interval

Choose $2\gamma<\lambda<\rho$. Pick small positive $\delta,\eta$ with $2a<1-\eta$ and $\lambda(1/2-\delta-\eta)>\gamma$. Choose an even convex $C^2$ function $\phi$ vanishing on $[-1/2,1/2]$. Its derivative on the positive half-line rises smoothly from zero to $\lambda$ over $[1/2,1/2+\delta]$ and equals $\lambda$ thereafter. Such a function follows by integrating a smooth increasing step. Define
\[
 U_R(x)=Z_R^{-1}\exp[-R\phi(x/R)]\mathbf1_{|x|\le R},\qquad
 p=e^{-\gamma R},\qquad J=(1-p)b+pU_R .
\]
Both summands have mass one; $R\le Z_R\le2R$. The phase is globally $\lambda$-Lipschitz. Thus at all $x$
\[
 |b*U_R(x)|\le C Z_R^{-1} e^{-R\phi(x/R)}.                            \tag{2}
\]
Indeed the integral remaining after factoring out the displayed exponential is dominated by $2|W(t)|e^{\lambda |t|}$ for large $R$.

For $|x|\le (1-\eta)R$ the same remaining integral converges uniformly, in the sense of a uniform difference tending to zero, to $\int W(t)e^{\phi'(x/R)t}\,dt$. On a fixed bounded interval of $t$ the cutoff indicators are eventually one, and Taylor's theorem gives uniform error $O(t^2/R)$ in the exponent. The above integrable majorant bounds the complementary tails uniformly. The Laplace transform of $W$ is positive throughout $[-\lambda,\lambda]$; its square is the positive transform of $A$ and its sign is fixed at zero. Its minimum on this compact interval is positive. Consequently
\[
 b*U_R(x)\ge c Z_R^{-1} e^{-R\phi(x/R)}\qquad (|x|\le(1-\eta)R).       \tag{3}
\]
For $0\le y\le2a$ one has $\rho(a+|y-a|)-\phi(y)\ge\rho a$. This follows from $\phi=0$ for $y\le a$ and $\phi(y)\le\lambda(y-a)$ for $y\ge a$. Since $\rho a>\gamma$, the mixed term $2p(1-p)b*U_R$ in (3) dominates the negative bound in (1) uniformly. Up to $(1-\eta)R$ all other lags have $b*b=0$ and positive mixed term.

For the outer band $1-\eta\le y\le1+a$, both arguments of $U_R$ lie inside its cutoff throughout $|t-x/2|\le1$ for large $R$. Lipschitz continuity gives
\[
 U_R*U_R(x)\ge c Z_R^{-2}e^{-2R\phi(y/2)} .
\]
Convexity makes $D(y)=\phi(y)-2\phi(y/2)$ increasing weakly for $y\ge0$. Moreover $D(1-\eta)=\phi(1-\eta)\ge\lambda(1/2-\eta-\delta)>\gamma$. The ratio of this lower bound times $p^2$ to the right side of (2) times $2p$ tends to infinity, uniformly on the band. Here $b*b$ vanishes. For $y>1+a$ the mixed term vanishes as well. These intervals exhaust the line and prove $J*J\ge0$.

Finally $\|J-W\|_1+\|J-W\|_2=O(p)$ because $\gamma<\rho a$ and $\|U_R\|_2=O(R^{-1/2})$. Young and Cauchy–Schwarz give the claimed two autocorrelation norms. Convolving $J$ with an arbitrarily narrow smooth even probability kernel and dilating by $1+O(p)$ restores boundedness and exact energy as in the [normalization proof](feasible-windows.md). Starting at $R=r-2$ absorbs the support increase. Taking $q=\lceil\gamma r/\log 2\rceil$ in the complete table construction proves the declared-radius statement.

The estimate scales with the support radius of the window, not the larger declared table radius. Together with the [strict loss](strict-loss.md), it locates the lower and upper exponential rates of the optimal nonnegative-square error between $\rho/2$ and $\rho-d$ for some $d>0$. The exponent $\rho/2$ itself is a supremum of the proved attainable rates. The endpoint and joint optimum remain open. In this particular comparison with a convex phase of slope bounded by $\rho$, $D(1)\le\rho/2$ follows from $\phi(1)-\phi(1/2)\le\rho/2$ and $\phi(1/2)\ge0$. The proof of the outer-band inequality saturates that bound in the limit.
