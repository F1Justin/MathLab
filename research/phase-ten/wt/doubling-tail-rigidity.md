# The exact radius factor under a weighted exterior-tail bound

Let $W$ be the canonical even ramp root, let $b_a$ be its mass-normalized cutoff to $[-a,a]$, and let $\delta_a=a^{-3/2}e^{-\rho a}$. Consider real even windows $V_a$ of support radius $R_a$ with
\[
 \|V_a-b_a\|_2=O(\delta_a),\qquad V_a*V_a\ge0 .
\]
If $\limsup R_a/a<2$, then necessarily
\[
                \sqrt a\int_a^{R_a} e^{\rho t}|V_a(t)|\,dt\ \longrightarrow\ \infty.       \tag{1}
\]
More precisely (1) holds on every sequence bounded away from ratio two on the lower side; an integral over an empty exterior is understood to be zero. Consequently the **least asymptotic support ratio is exactly two** for complete sharp-size repairs satisfying $\int_a^{R_a}e^{\rho t}|V_a(t)|dt=O(a^{-1/2})$. The [two-peak construction](optimal-cutoff-repair.md) attains this optimum with the stronger bound $O(a^{-1})$. The hypothesis covers uniform control of the exterior absolute tail by any constant times the canonical envelope $t^{-3/2}e^{-\rho t}$ when $R_a=O(a)$. The unrestricted optimum still allows the growing weighted exterior norm in (1).

## A transform forced by positivity at a whole period of lags

Write the established tail expansion as
\[
 W(t)=e^{-\rho t}t^{-3/2}(c e^{iyt}+\bar c e^{-iyt}+O(1/t)),\qquad c\ne0,\quad y>0 .
\]
Suppose (1) fails on a sequence. Choose a fixed $1<B<2$ with $R_a\le Ba$ along a subsequence, and assume $\sqrt a\int_a^{R_a}e^{\rho t}|V_a(t)|dt$ is bounded there. Write $E=V_a-b_a$. The complex measures on $[1,B]$ defined by
\[
 \int f(u)\,d\mu_a(u)=\sqrt a\int_a^{Ba}
           f(t/a)e^{(\rho-iy)t}V_a(t)\,dt
\]
have uniformly bounded total variation. Pass to a weakly converging subsequence with limit $\mu$.

Fix $B<\xi<2$ and put $x=a\xi+h$ for $h$ in any fixed bounded interval. For large $a$, $x>Ba$ and all nonzero factors in $b_a*b_a(x)$ have arguments between $x-a$ and $a$, bounded above and below by positive multiples of $a$. With the tail expansion and the cutoff normalization $1+o(1)$,
\[
 a^2e^{\rho x}(b_a*b_a)(x)
       = 2\Re\{c^2e^{iyx}I(\xi)\}+o(1),\qquad
 I(\xi)=\int_{\xi-1}^{1}\frac{du}{[u(\xi-u)]^{3/2}}.               \tag{2}
\]
The equal-frequency terms have constant phase throughout the convolution. The cross-frequency terms have phase $2yt-yx$; one integration by parts in the scaled variable bounds them by $O(1/a)$, since the smooth amplitude and its derivative are bounded on the interval of integration. All errors here and below are uniform for bounded $h$.

For $b_a*E$, its part with the argument of $E$ in $[-a,a]$ is $O(a^{-3}e^{-\rho x})$. Indeed the other argument ranges from $x-a$ to $a$, where the $L^2$ norm of $b_a$ is $O(a^{-3/2}e^{-\rho(x-a)})$, and $\|E\|_2=O(\delta_a)$. Also $|E*E(x)|\le\|E\|_2^2$, exponentially negligible after the scaling in (2). For $a\le t\le Ba$, the argument $x-t$ of $b_a$ is between $(\xi-B)a+O(1)$ and $(\xi-1)a+O(1)$, hence in $(0,a)$ by a fixed relative margin. Negative exterior arguments of $E$ do not contribute. Expanding just this core factor gives
\[
 a^2e^{\rho x}(b_a*E)(x)=
  2\Re\left\{c e^{iyx}\int_1^B(\xi-u)^{-3/2}\,d\mu(u)\right\}+o(1).    \tag{3}
\]
Weak convergence applies to the continuous kernel; replacing $\xi+h/a$ by $\xi$ and discarding the next tail term both cost $O(1/a)$ times the bounded total variation. 

Combining (2) and twice (3), nonnegativity of $V_a*V_a$ at all the lags in a full period $0\le h\le2\pi/y$ requires
\[
 \int_1^B\frac{d\mu(u)}{(\xi-u)^{3/2}}=-\frac c2 I(\xi)
     =2c\,\frac{\xi-2}{\xi^2\sqrt{\xi-1}}\qquad(B<\xi<2).            \tag{4}
\]
Otherwise the nonzero complex amplitude in that full period has a negative real projection with a fixed gap. Convolution of two $L^2$ functions is continuous here, so an almost-everywhere sign condition suffices. The integral for $I$ uses the primitive $2(2u-\xi)/(\xi^2\sqrt{u(\xi-u)})$.

## The forced moments have the wrong support

Both sides of (4) are real analytic for real $\xi>B$, so the identity holds through infinity. In powers of $1/\xi$, cancel $\xi^{-3/2}$. The right side becomes $2c(1-2/\xi)(1-1/\xi)^{-1/2}$. With $b_k=4^{-k}\binom{2k}{k}$, the left coefficients are $(2k+1)b_k\int u^k\,d\mu$. Since $b_{k-1}/b_k=2k/(2k-1)$, this gives
\[
        \int_1^B u^{k+1}\,d\mu(u)=-\frac{2c}{2k+1}\qquad(k\ge0).
\]
These are precisely the moments of $-c\,u^{-1/2}du$ on $[0,1]$. Thus the finite measures $u\,d\mu$ and $-c\,u^{-1/2}\mathbf1_{(0,1)}du$ agree on every polynomial, and by polynomial density on $[0,B]$ agree on every continuous function. Their supports disagree on every interior subinterval of $(0,1)$, where $c\ne0$. This contradiction proves (1).

In the sharp repair construction, for $a\le t\le2a$ only the two positive peaks enter outside the hard core. Their envelope satisfies $e^{\rho t}|V(t)|\le C a^{-3/2}(1+t-a)^{-1/2}$ before the final energy dilation. Integrating gives $O(a^{-1})$. The dilation factor is $1+O(\delta_a)$, so the exponential weight changes by a bounded factor throughout the support and the possible core sliver near $a$ has length $O(a\delta_a)$ and weighted height $O(a^{-3/2})$. This proves the matching upper bound in the stated class. The open question is whether a complete positive repair with a rapidly growing exponentially tilted exterior can attain a radius ratio strictly below two.
