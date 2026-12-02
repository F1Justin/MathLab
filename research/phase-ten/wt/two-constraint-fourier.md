# A threefold WT Fourier gap using the mass and the exact energy

Every nonnegative symmetric single WT window and admissible complete table satisfies
\[
                          \alpha\beta>8/9+3/12500.                       \tag{1}
\]
For any normalized signed real even single window with nonnegative autocorrelation, \(\Delta=\alpha\beta-8/9\le3/12500\) forces
\[
                    \int V_-\ge523336697/(5\cdot10^{11})>1/1000.       \tag{2}
\]
These bounds use the same seven Fourier coefficients and the same rational interval evaluations as the [previous certificate](reflected-fourier.md). The two exact equalities \(\int E=E(0)=0\), \(E=V*V-A\), remove two directions of its renewal test. The [one-constraint estimate](centered-ramp-fourier.md) gives the simpler gap \(1/6250\).

## Two moment conditions on the dual measure

Use the preceding paper's notation \(Q=\|q\|_\infty,\ g=\mathcal S^*q\) on \([0,1]\). Suppose \(Q\le3L,\ \|g\|_2\le L,\ \Delta\le3/12500\), and \(\int V_-\le1/500\), so \(\|\psi\|_1\le251/250\); larger negative mass already gives (2). For the positive-interval reflection formula,
\[
         \mathcal S^*1=y/2,\qquad
         \mathcal S^*\delta_0=\delta_0+(1-2y-y^2)dy .
\]
The second equality follows since \(m_0(y)=2y\), \(V_0f(0)=0\) and \(V_0^*(2y)=1-y^2\). Let
\[
 m=\int_0^1g,\quad l=\int_0^1 yg(y)dy,\quad
 D_1=\frac{36}{31}(2m/3-l),\qquad C=m-2D_1/3 .
\]
On the positive unit interval use the measure \(d\mu=(q-4C)dy-D_1\delta_0\), and on the exterior use \(q-4C\). This tests exactly the same integral \(\int_{\mathbb R}qE\), since the subtracted constant vanishes against the mass defect and the subtracted atom vanishes against the energy defect. Its new adjoint is \(v=p(y)dy-D_1\delta_0\) where
\[
     p=g-2my-D_1(1-10y/3-y^2),\qquad \int_{[0,1]}dv=\int_{[0,1]}y\,dv=0.
\]
Indeed \(2y\,dy\) has first two moments \(1,2/3\), and \(\delta_0+(1-2y-y^2)dy\) has moments \(2/3,-5/12\). Also \(|D_1|\le12L/31<2L/5\), by the \(L^2\) norm \(1/3\) of \(2/3-y\).

The following bounds keep track of the cost of that choice:
\[
   \|p\|_2^2\le (101/100)L^2,\qquad \|p\|_\infty\le13L.               \tag{3}
\]
To see the first claim expand \(g\) into its first three orthonormal Legendre directions \(1,\ t=\sqrt{12}(y-1/2),\ z=\sqrt5(6y^2-6y+1)\), with coefficients \(a,b,c\) and perpendicular remainder. Put \(r=b-a/\sqrt3\). The corresponding three coefficients of \(p\) are
\[
       -6\sqrt3\,r/31,\qquad 18r/31,\qquad c-\sqrt{3/5}\,r/31,
\]
and its perpendicular remainder agrees with that of \(g\). The square of the last coefficient is at most \((101/100)c^2+101(3/5)r^2/31^2\). The first two squares add \(432 r^2/31^2\). Since \(r^2\le(4/3)(a^2+b^2)\), this proves (3). For the sup estimate, \(\|g\|_\infty\le3Q\le9L\), \(|m|\le L\), and \(|1-10y/3-y^2|\le10/3\) on the unit interval.

## The actual covariance of an atom and a density

Put \(P(x)=-D_1+\int_0^x p\) on \(0<x<1\). Then \(P(1)=0\) and \(\int_0^1P=0\) by the two zero moments of \(v\). Its zero extension has distributional derivative \(v\); in the open interval \(P'=p\). The sharp mixed-boundary Poincaré constant on \(P(1)=0,\int P=0\) is \(z_1^{-2}<1/20\), where \(z_1\in(\pi,3\pi/2)\) satisfies \(\tan z_1=z_1\). For completeness compactness gives a minimizer of \(\|P'\|^2/\|P\|^2\); the Euler equation is \(-P''=\lambda P+d\), with natural condition \(P'(0)=0\). The Dirichlet condition at one makes \(\lambda>0\). Solving both constraints gives \(\sin\sqrt\lambda=\sqrt\lambda\cos\sqrt\lambda\); the first positive solution is in that interval, and exceeds \(\sqrt{20}\) since \(3\pi/2-\sqrt{20}>1/\sqrt{20}\) and \(\cot x<1/x\) on \((0,\pi/2)\).

Use differentiation of the ramp covariance, \(A''=4|t|-4\delta_0\) on the interval of differences, to get
\[
 \iint A(x-y)dv(x)dv(y)=4\|P\|_2^2-4\iint |x-y|P(x)P(y)dxdy.
\]
Since \(P\) has zero mean, its primitive \(P_1\) vanishes at both endpoints, and a second integration by parts gives \(\iint |x-y| P(x)P(y)=-2\|P_1\|_2^2\). The usual Dirichlet inequality bounds \(\|P_1\|^2\le\|P\|^2/\pi^2\). All integrations also follow by extending the primitives by zero and differentiating in distributions. Consequently the ideal covariance is at most
\[
             \tfrac15(1+2/\pi^2)(101/100)L^2< (49/200)L^2 .             \tag{4}
\]
Here \(\pi^2>49/5\) suffices.

For the actual error the atomic self-term is \(D_1^2 E(0)=0\). Extend \(p\) by zero and set \(K_p=p*\widetilde p\); define the real even test \(q_p(t)=p(|t|)\mathbf1_{|t|\le1}\). Then
\[
              \iint E(x-y)dv(x)dv(y)=\int E K_p-D_1\int E q_p.
\]
The unspecialized estimate (3) of the [one-constraint proof](centered-ramp-fourier.md) applies at this larger \(\Delta\). In particular its proof of the \(K_p\) estimate before its last numerical comparison gives
\[
       |\textstyle\int E K_p|\le (251/250)(4/3)(101/100)L^2\sqrt{6\Delta} .
\]
Indeed its linear cost coefficient divided by \(4\) is at least \((4/3)\|p\|^2\), greater than \(6\|p\|^2\sqrt{3\Delta/8}\). For \(q_p\), use \(Q_p\le13L\), \(\|\mathcal S^*q_p\|_2\le C_0(1+1/\sqrt2)\|p\|_2\). After multiplication by \(\|\psi\|_1\le251/250\), this is less than \((19/10)L\), using \(C_0<109/100\), \(1/\sqrt2<71/100\) and \(\sqrt{101/100}<101/100\). Since \((19/10)L>6Q_p\sqrt{3\Delta/8}\), the same slack maximization gives \(|\int E q_p|\le(19/10)L\sqrt{6\Delta}\). By (4),
\[
 \|\psi*v\|_2^2\le L^2\big[49/200+
       ((251/250)(4/3)(101/100)+(2/5)(19/10))\sqrt{6\Delta}\big]
                    <L^2/3 .                                           \tag{5}
\]
For this comparison the coefficient of the square root is less than \(53/25\), and \(\sqrt{18/12500}<19/500\).

## Applying the exact unit-interval cost identity

Let \(D\) denote the exterior slack, \(f\) the positive cover surplus including its atom at zero, and \(d\) the shoulder residual norm. On testing the exact reflection equation by \(\mu\), the residual costs at most \(4d\|\psi*v\|_2\); this remains valid for the atom by Fubini. The cover costs at most \(4\max(\|p\|_\infty,|D_1|) f\le52L f\), since its positive measure dominates Lebesgue measure plus \(\delta_0\). The exterior charges, including the actual integral of \(E=B\) beyond one, cost at most
\[
   \left(3\|q-4C\|_\infty+4|D_1|\right)D\le26L D.
\]
Here \(\|\mathcal M^*\mu\|_\infty\le\|q-4C\|_\infty/2+2|D_1|\) from the column integral and \(m_0(y)=2y\), and \(\|q-4C\|_\infty\le3L+4(1+4/15)L\). The identity \(2d^2+2f+D\le3\Delta/4\) therefore yields
\[
      |\textstyle\int qE|\le4L d/\sqrt3 +26L(3\Delta/4-2d^2)
                            \le L\sqrt{2\Delta}.                         \tag{6}
\]
Indeed the right side before maximization is increasing for \(d\le\sqrt{3\Delta/8}\), as \(104\sqrt{3\Delta/8}<4/\sqrt3\).

Now \(L\sqrt{2\Delta}\le L\sqrt{6/12500}\). All the [rational Fourier tests and the low-frequency phase proof](centered-ramp-fourier.md) require precisely this budget and \(Q\le3L\), including the combined kernel of sup norm below \(1.216\) and \(L=47/100\). Thus the previously certified nonnegative test has \(\int\phi V\le-523336697/(5\cdot10^{11})\), as claimed. This proves (2) and (1) without new numerical optimization.
