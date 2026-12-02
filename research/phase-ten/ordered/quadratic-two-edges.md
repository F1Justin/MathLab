# The two edges of the threshold-two Gamma zeros

Let $P_n(x)=[w^n](1-w-xw^2 U(\eta w))^{-a}$, $U(v)=2(e^v-1-v)/v^2$, and fix $0<a_0\le a\le A<\infty$, $0<\eta_0\le\eta\le M<\infty$. Write $d_n=\lfloor n/2\rfloor$ and number its roots in decreasing order, $0>x_{n,1}>\cdots>x_{n,d_n}$, for the sufficiently large ranks in the [uniform bounded-shape theorem](quadratic-bounded-shapes.md). Define $\alpha_0\in(-\eta,1-\eta)$ as the unique lower solution of
\[
        \frac{\eta+\alpha_0}{1+\eta}e^{-\alpha_0}=e^{-1},\qquad
        x_*=-\frac{\eta(\eta+\alpha_0)}{2(1-\alpha_0)},\qquad
        C_\eta=\frac{\eta(1+\eta)}{4((\eta+\alpha_0)^{-1}-1)}.
\]
For fixed $k\ge1$, let $\xi_{a,k}$ denote the $k$th positive zero of
\[
      \Phi_a(s)=\frac{\displaystyle\int_{-1}^1e^{isu}(1-u^2)^{a-1}\,du}
                       {\displaystyle\int_{-1}^1(1-u^2)^{a-1}\,du}.
\]
Then both limits below are uniform in the indicated compact shape and scale ranges:
\[
 \begin{split}
       n^2(x_*-x_{n,k})&=C_\eta\,\xi_{a,k}^{\,2}+o(1),\\
       \frac{-x_{n,d_n-k+1}}{n^2}
         &=\frac{(\eta+3)^2}{36s_{n,k}^2}+o(1),\qquad
          s_{n,k}=
          \begin{cases}
           (k-\tfrac12)\pi,&n\text{ even},\\
           k\pi,&n\text{ odd}.
          \end{cases}                                             \tag{1}
 \end{split}
\]
In particular $n^2(x_{n,k}-x_{n,k+1})=C_\eta(\xi_{a,k+1}^2-\xi_{a,k}^2)+o(1)$ for fixed $k$. In the original marking for $R_{n,2}^{(\kappa)}$ multiply both limiting root locations and gaps by $2/\kappa$, taking $a=\eta=\kappa$. The bounds are uniform on compact subsets of $0<\kappa<\infty$.

## The edge at finite negative marking

Use the principal pair $he^{\pm i\theta}$ and the strictly decreasing physical marking $x=-\eta(\eta+\alpha)/(2(1-\alpha))$ of the counting theorem. Put $\delta=\alpha-\alpha_0$ and $L=(\eta+\alpha_0)^{-1}-1>0$. At the double root $\log(T/e^{-1})=L\delta+O(\delta^2)$ and $\log(g(y)/e^{-1})=y^2/2+O(y^4)$. Hence $y^2=2L\delta+O(\delta^2)$ while $\operatorname{Re}v=y\cot y-\alpha=1-\alpha_0+O(\delta)$. It follows that
\[
       \delta=\frac{(1-\alpha_0)^2}{2L}\theta^2+O(\theta^4),
       \qquad x_*-x=C_\eta\theta^2+O(\theta^4).                  \tag{2}
\]
These are convergent local even series. Their leading coefficients are uniformly positive on the compact range of $\eta$, so this physical branch is strictly monotone in $\theta$ in a common neighborhood.

For $t>0$ the limiting beta transform satisfies $\Phi_a''+(2a/t)\Phi_a'+\Phi_a=0$ by integrating the derivative of $(1-u^2)^a e^{itu}$ in $u$. A zero on $(0,\infty)$ is simple by uniqueness for this ODE. On $0<a\le1$, each interval $((l+1/2)\pi,(l+3/2)\pi)$, $l\ge0$, contains exactly one zero, while $(0,\pi/2]$ contains none. Indeed the endpoint signs stay strictly alternating as $a$ varies from 1 to the chosen shape, and the initial cosine integral is positive. For general positive compact exponent ranges the [moving beta separator](quadratic-bounded-shapes.md) at $(L+a/2)\pi$ encloses precisely $L$ simple roots for all sufficiently large $L$. In both arguments the root count is locally constant along the exponent interval by simplicity and nonzero boundary values, and at $a=1$ we have $\Phi_1(t)=\sin t/t$. This characterizes $\xi_{a,k}$ continuously and keeps each of the first finitely many zeros separated uniformly.

On $\theta=t/n$ with bounded $t$ the normalized coefficient converges uniformly to $H(1)^{-a}\Phi_a(t)$. The factor $H(1)^{-a}$ is uniformly positive. Apply this just to either side of $\xi_{a,k}$, inside its separating interval, using midpoints of consecutive beta roots for general $a$. The actual counting theorem puts exactly one simple root in that interval. All the corresponding first crossings lie on the locally monotone branch in (2), and arbitrary fixed intervals can be included by increasing the fixed threshold $L$ in the separating proof. It follows that $n\theta_{n,k}=\xi_{a,k}+o(1)$ uniformly, using monotonicity of the marking to identify its index. Equation (2) gives the first limit.

## The diverging edge

Put $\Delta=1-\alpha$, $A=2\eta/(1+\eta)$ and $\varphi=\pi/2-\theta$. The same two scalar functions near this endpoint give
\[
 y^2=A\Delta+O(\Delta^2),\qquad
 \operatorname{Re}v=(1-A/3)\Delta+O(\Delta^2),\qquad
 \varphi=\frac{1-A/3}{\sqrt A}\sqrt\Delta+O(\Delta^{3/2}).
\]
Since $0<A<2$, the map from $\sqrt\Delta$ to $\varphi$ is analytic and strictly increasing near zero, uniformly on the compact range. Substituting into the physical marking gives
\[
            -x\,\varphi^2
             =\frac{\eta(1+\eta)(1-A/3)^2}{2A}+O(\varphi^2)
             =\frac{(\eta+3)^2}{36}+O(\varphi^2).                \tag{3}
\]
For $s=n\varphi$ bounded, $H$ converges uniformly to 1 on a disk of radius $>1$, by the analytic division used in the counting theorem. Thus its phase is $o(1)$. Formula (1) there, after a strictly positive normalization, now gives $\cos(n\pi/2-s)+o(1)$ uniformly. In particular its simple positive zeros in the $s$ variable are approached at $(k-1/2)\pi$ for even $n$ and $k\pi$ for odd $n$.

To identify their order, choose any fixed number $K$. For $n=2d_n$ the final $K+1$ phase marks at levels $(d_n-K)\pi,\ldots,d_n\pi$ satisfy $s=K\pi+o(1),\ldots,0+o(1)$. For $n=2d_n+1$ the corresponding marks satisfy $s=(K+1/2)\pi+o(1),\ldots,\pi/2+o(1)$. In fact the bounded phase correction first implies $s=O(K+1)$ there, which in turn gives the vanishing phase correction just proved. Every neighboring pair of these marks contains exactly one actual root and the degree count leaves no additional roots past the last mark. All these marks lie on the locally monotone terminal branch. To see uniformity, $\theta$ stays bounded below $\pi/2$ on any compact subset away from $\alpha=1$, by the imaginary-axis argument and compactness. Moving a fixed small distance to either side of the corresponding simple cosine or sine zero identifies $n\varphi=s_{n,k}+o(1)$ in each interval. For odd $n$ the zero of the limiting sine at $s=0$ lies beyond the last sign mark. The normalized coefficient may vanish in the limiting coordinate $\alpha=1$ there; every actual root has already been counted at a finite marking. Applying (3) finishes (1).

## Leading adjacent-row distances

For $s=1,2$ at the finite edge there is the additional uniform limit
\[
             n^3(x_{n+s,k}-x_{n,k})=2s C_\eta\,\xi_{a,k}^2+o(1).       \tag{4}
\]
To see this use the common angular coordinate $t=n\theta$ at both degrees. Let $Y_m(t)=C_m(t/n)/b_m(2a)$; the cofactor and denominator are both evaluated at the physical marking with this angle. On bounded $t$-intervals and $m=n,n+1,n+2$ one has, uniformly,
\[
          \partial_tY_m(t)=H(1)^{-a}\Phi_a'(t)+o(1).
\]
Indeed the coefficients $e_j$ of $H^{-a}$ satisfy $|e_j|\le Cq^{-j}$ and $|\partial_t e_j|\le Cq^{-j}/n$ for some fixed $q>1$. The analytic inverse in (2) gives bounded $\theta$ derivatives of $h,b$ and of the normalized denominator on a slightly larger disk. Division by $Q_\theta$ on its enclosing circle and Cauchy's formula give the same bound for the analytic cofactor, including through $\theta=0$. For the normalized elementary coefficient at degree $m-j$ differentiate $\mathbb E(\cos(t/n)+iZ\sin(t/n))^{m-j}$, $Z=2V-1$ with $V$ beta $(a,a)$. For each fixed $j$ this converges uniformly to $\mathbb E(iZ e^{itZ})=\Phi_a'(t)$. Its absolute derivative remains bounded for all $j\le m$. The degree ratios and exponentially small tails of the beta-binomial argument thus permit termwise summation and give the displayed derivative limit.

Put $t_n=n\theta_{n,k}$ and $t'_n=n\theta_{n+s,k}$. They both tend uniformly to $\xi_{a,k}$. The [normalized degree-difference lemma](quadratic-unit-shape-interlacing.md), valid at every compact positive exponent interval by its binomial proof, gives
\[
 nY_{n+s}(t_n)=s\,t_n H(1)^{-a}\Phi'_a(t_n)+o(1)
\]
since $Y_n(t_n)=0$. The limit of the derivative at every point between $t_n,t'_n$ is bounded away from zero in magnitude by simplicity and compactness. The mean value theorem gives $n(t'_n-t_n)=-s\,\xi_{a,k}+o(1)$ uniformly; the factor $H(1)^{-a}$ varies by $o(1)$ over this interval. From the differentiated analytic expansion (2), $x'(\theta)=-2C_\eta\theta+O(\theta^3)$, which gives (4).

The diverging edge also has a uniform second term. Define
\[
              \beta=\frac{a(\eta-3)}{\eta+3},\qquad
              D_{\eta,n,k}=\frac{(\eta+3)^2}{36s_{n,k}^2}.
\]
Then
\[
                    x_{n,d_n-k+1}=-D_{\eta,n,k}(n-\beta)^2+O(1).         \tag{5}
\]
In particular the $k$th root counted from the most negative end has a same-parity gap $x_{n+2,d_{n+2}-k+1}-x_{n,d_n-k+1}=-4D_{\eta,n,k}n+O(1)$.

Near $\varphi=0$, $h=(6\eta/(\eta+3))\varphi+O(\varphi^2)$ and $bh^2/2=1+O(\varphi^2)$ from the expansions preceding (3). Also $U(v)=1+v/3+O(v^2)$ and $Q_\theta(z)=1-2\varphi z+z^2+O(\varphi^3)$ on a fixed disk. The linear term in $D(hz)-Q_\theta(z)$ is $\lambda\varphi z(1+z^2)$, $\lambda=2\eta/(\eta+3)$: the $z$ coefficient is $2-6/(\eta+3)$, and the $z^3$ coefficient is $2\eta/(\eta+3)$. Dividing on an enclosing circle, where $Q_\theta$ stays away from zero, gives $H(z)=1+\lambda\varphi z+O(\varphi^2)$ on a disk of radius $>1$. Thus $\Im\log H(\zeta)=\lambda\varphi+O(\varphi^2)$.

Use the bounded-shape two-cut contour at these angles, where the distance $|\zeta-\bar\zeta|$ is bounded below. In the upper model keep both $F(\zeta)$ and $(z-\zeta)F'(\zeta)$, where $F=H^{-a}(1-z/\bar\zeta)^{-a}$. The new local residual has factor $O(|z-\zeta|^2)$ because $F''$ is uniformly bounded on this local disk and along its radial slit. The circle of radius $1/n$ thus costs $O(n^{a-3})$ and the banks cost $O(\int_{1/n}^{q-1}t^{2-a}e^{-c_q nt}\,dt)=O(n^{a-3})$. Hence, after division by $b_n(a)$, the upper amplitude is
\[
       F(\zeta)\left[1-\frac{a-1}{n+a-1}
                        \frac{\zeta F'(\zeta)}{F(\zeta)}\right]+O(n^{-2}).
\]
Here $b_n(a-1)/b_n(a)=(a-1)/(n+a-1)$, including $a=1$ for $n\ge1$. The lower amplitude is its conjugate. At $\varphi=0$ one has $H=1,\zeta=i$, and $\zeta F'(\zeta)/F(\zeta)=-a/2$ is real. By the regular expansion of $H$ and its derivatives its imaginary part is $O(\varphi)$. Consequently the bracket adds at most $O(\varphi/n+n^{-2})$ to the phase. At a fixed terminal root $\varphi=O(1/n)$ the cosine phase therefore equals
\[
               n\pi/2-(n-\beta)\varphi+O(n^{-2}).
\]
The exact root count in (1) identifies which half-integer multiple of $\pi$ it attains to this accuracy. Its distance from that simple cosine zero is $O(n^{-2})$, and so $(n-\beta)\varphi=s_{n,k}+O(n^{-2})$. Finally $-x=(\eta+3)^2/(36\varphi^2)+O(1)$ by (3), which proves (5).
