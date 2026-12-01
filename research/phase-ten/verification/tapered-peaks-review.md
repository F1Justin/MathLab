# Independent review of the tapered half-radius repair

The first [tapered construction](../wt/tapered-two-peaks.md) satisfies its claimed $\varepsilon\asymp r^{-1}e^{-\rho r/2}$ and $T\asymp\Delta\asymp e^{-\rho r/2}$ at the specified window. The proof uses the true oscillation of the canonical root on the far boundary band.

For a profile centered at $v$, the leading tilt is $e^{t\Phi'(v)}$. The ratio of the unperturbed profiles is bounded by $e^{\rho\min(|v|,|t|)}$ times the ratio of their linear denominators. On $|v|/2\le|t|\le|v|$ the absolute weighted tail is $O((1+|v|)^{-1/2}(1+\log(1+|v|)))$ uniformly in $D,L$. On $|t|\ge |v|$ the additional factor $e^{-\rho(|t|-|v|)}$ bounds it by $O((1+H)^{-1/2})$ after discarding $|t|\le H$. These tails tend uniformly to zero as $H\to\infty$. On the fixed central $t$ interval, Taylor's theorem for the smooth phase and the $1/D$ Lipschitz bound for the logarithmic denominator give the stated tilt. Both cutoffs are inactive there when $|x|\le R-H$. The order of choosing $H$, then $D,L$, is compatible with a fixed positive lower bound on the real bilateral Laplace transform of $W$.

For $x=a-s$ the part omitted from the exact nonnegative square has one factor beyond $a$ and the other beyond $s$, giving the claimed $a^{-3/2}(1+s)^{-3/2}$ prefactor after removing $e^{-\rho(a+s)}$. For $x=a+s$, split the retained integral at $x/2$. The longer weighted factor is $O(a^{-3/2})$ and the integral of the other weighted factor is $O((1+s)^{-1/2})$. The core is dominated by the mixed lower bound for $s\le a$. On $x=2a+h$ the interval $t\in[a+1,a+2]$ stays in both repair supports for $-H\le h\le a$ and supplies the lower bound in (2).

For $2L+2\le h\le a$ the large peak contributes the oscillatory amplitude $t^{-3/2}/(D+a+h-t)$ on $[h,a]$. Its logarithmic derivative changes sign at most once, from negative to positive. The two endpoints are bounded by $C a^{-1}h^{-3/2}$ and $C a^{-3/2}/(D+h)\le C a^{-1}h^{-3/2}$. One integration by parts against $e^{\pm iyt}$ thus costs this same order. The $O(t^{-5/2})$ remainder needs no derivative. Splitting at $(a+h)/2$ gives $O(a^{-1}h^{-3/2})$ on the first half and $O(a^{-3/2}/(D+h))$ on the second. The other peak has $3a+h$ in place of $a+h$ and satisfies these estimates too. This closes the outer band including its junctions.

**Declared radius.** Split the final window into its actual smoothed, dilated core and repair component. The core's nearest renewal-pole moment is $O(r^{-1/2})$ by the boundary-moment argument, since its support is a fixed fraction of $r$, its mass factor is bounded and its dilation error is $O(p\sqrt r)$ for $p\asymp r^{-1}e^{-\rho r/2}$. At $b=\lceil r/2-(\log r)/(2\rho)\rceil$ the core shoulder tail and its unit-translate envelope have $L^1$ and supremum $O(e^{-\rho b}r^{-1/2})=O(e^{-\rho r/2})$. The repair has mass and supremum $O(p)$ and support length $O(r)$. Even the crude $O(rp)$ bounds suffice for the integral of its unit-translate envelope and of its positive-tail primitive on the clipped half-line. For its renewal remainder, dominate all unit translates of the exponential kernel by $Ce^{-\lambda(s-1)_+}\mathbf1_{s\ge-1}$ and convolve with the absolute repair. The same half-line correction therefore fits within
\[
      H=2r+b+1=\tfrac52r-\frac{\log r}{2\rho}+O(1),\qquad
      \Delta\asymp H^{-1/10}e^{-\rho H/5} .
\]
The lower estimate here concerns the constructed window. [Boundary moment](../../phase-nine/wt/renewal-boundary-moment.md) · [Short-radius placement and both covers](../../phase-nine/wt/renewal-radius.md)

## A stronger endpoint taper

The [final optimal-cutoff proof](../wt/optimal-cutoff-repair.md) takes $p=K a^{-3/2}e^{-\rho a}$, with peak shape $f(v)=e^{-\Phi(v)}(1+|v|/D)^{-1/2}$ and an additional factor $(D+2a-|x|)/a$ on the support. I checked its final form against the estimates below; constants can depend on the fixed $D,L,H$ but not on $a$. Use $R=2a$.

**Interior signed convolution.** For $0\le x\le a$ the ratio of boundary factors is bounded by two, and the old peak-tail argument with exponent $1/2$ applies. For $a\le x\le R-H$ put $d=R-x$ and $v=x\pm a\ge0$. Negative $t$ on the retained support makes both the peak and boundary-factor ratios at most one. For $0<t\le a$ the boundary-factor ratio is exactly $1+t/(D+d)$. The base factor has uniformly small absolute tail. Indeed if $t\le v/2$ or $t\ge2v$ its algebraic ratio is uniformly bounded, while $t\asymp v\ge H/2$ gives
\[
 \int_{v/2}^{2v}(1+t)^{-3/2}
     \sqrt{\frac{D+v}{D+|v-t|}}\,dt=O((1+v)^{-1/2})
\]
uniformly for $D\ge1$ by integrating $(D+|v-t|)^{-1/2}$. The exponential phase contributes at most one after combining with $e^{-\rho t}$. For the additional $t/(D+d)$ part the leading oscillatory amplitude, apart from $1/(D+d)$, is
\[
 h_v(t)Q_v(t),\quad h_v(t)=e^{-\rho t+\Phi(v)-\Phi(v-t)},\quad
 Q_v(t)=\sqrt{\frac{D+v}{t(D+|v-t|)}}.
\]
The function $h_v\le1$ is nonincreasing by the slope bound. The function $Q_v$ has at most one valley up to $v$, and is decreasing beyond $v$. On $[H,a]$ its square is at most $1/H+1/D$, by $v\le|v-t|+t$. Integration by parts against $e^{\pm iyt}$ bounds the entire oscillatory integral by $C(H^{-1/2}+D^{-1/2})/(D+d)$. The absolute asymptotic remainder $O(t^{-5/2})$, multiplied by the extra $t$, is controlled by the very same $O(H^{-1/2})$ base-tail integral. On a bounded $t$ interval the boundary-factor ratio incurs $O(H/D)$ relative error. Hence the signed mixed term has the required strictly positive lower bound after choosing the constants. On the fixed band $-H\le h=x-R\le2L+2$, take $D>2(2L+H+3)$. The virtual boundary factor $(D-h)/a$ stays positive and the preceding estimates also give a signed absolute upper bound with the interval of integration cut at $t=h$. This is $O(a^{-3/2}e^{-\rho a})$. This last estimate bounds the modulus after oscillatory integration.

**Core and distant boundary.** For $x=a+s$, $0\le s\le a$, the previous core bound can be multiplied by $C\min(1,(1+a-s)/(1+s))$. For $s\ge a/2$ its overlap length is $a-s$, and both positive arguments then lie above $a/2$, giving $O(e^{-\rho x}a^{-3}(a-s))$. For $s<a/2$ the earlier estimate suffices. This is dominated by $p f(s)(D+a-s)/a$ throughout. The sharper bound below $x=a$ is unchanged.

For $x=R+h$, integrating the repair square over $[a+1,a+2]$ now gives $c e^{-\rho h_+}(1+h_+)^{-1/2}(D+a-h)/a$. On $2L+2\le h\le a$ the mixed term has exponential $e^{-\rho(a+h)}$, overall factor $1/a$, and oscillatory amplitudes
\[
   g(t)=t^{-3/2}(D+t-h)(D+S-t)^{-1/2},\qquad
   S=a+h\ \text{or}\ 3a+h,\quad h\le t\le a.
\]
The logarithmic derivative $-3/(2t)+1/(D+t-h)+1/(2(D+S-t))$ has numerator of degree at most two after clearing its positive denominator. Thus the total variation is at most a fixed multiple of $\sup g$. When $h\le a/2$ and $t\le(a+h)/2$, $g(t)\le C a^{-1/2}t^{-1/2}$. On the remaining half, or for all $t$ if $h\ge a/2$, $g(t)\le C a^{-3/2}(D+a-h)(1+h)^{-1/2}$. This latter bound also dominates the first bound's supremum when $h\le a/2$. The absolute remainder costs $\int g(t)/t\,dt$: on the lower part integrate $C a^{-1/2}t^{-3/2}$, and on the upper part use $\int dt/t\le\log2$. Consequently the full mixed modulus is at most
\[
       C e^{-\rho(a+h)} a^{-3/2}(1+h)^{-1/2}(D+a-h)/a.
\]
This is precisely what the positive square covers with the above $p$. On the inner portion of the fixed band, the remaining hard square is $O(e^{-2\rho a}a^{-3})$. On $[a,a+1]$ its possible negative part is $O(p/K)$, so the positive mixed term gives the matching lower mass without needing $\|b-W\|=o(p)$.

Thus the refined error has order $r^{-3/2}e^{-\rho r/2}$ and the exterior moment and optimal cost for this window have order $r^{-1/2}e^{-\rho r/2}$. For short-radius placement take $b=\lceil r/2\rceil$: the core cutoff envelope is then $O(r^{-1/2}e^{-\rho r/2})$, and the crude repair contribution $O(rp)$ still suffices. This gives $H=5r/2+O(1)$ and cost $\Theta(H^{-1/2}e^{-\rho H/5})$ for this construction.

**Size after exact normalization.** The mollifier can have radius at most $p$ and simultaneously change the window by at most $p$ in $L^1$ and $L^2$. For $g=\widehat W$ the displayed derivatives of its explicit real square root give $g',g''=O(|t|^{-2})$. The $H^1$ norm of $g(ct)-g(t)$ is $O(|c-1|)$ for $c$ near one: integrate $tg'(st)$ and $g'(st)+stg''(st)$ in $s$, using their uniformly bounded $L^2$ norms. Plancherel bounds the inverse transform in $L^2$ with weight $(1+x^2)^{1/2}$; Cauchy–Schwarz with $(1+x^2)^{-1/2}$ then bounds it in $L^1$. Comparing with $W$ after dilation avoids any differentiability estimate on the abruptly cut core. The final positive band still has fixed width and lag of order $a$ after the $1+O(p)$ dilation, and its support lies in $[-2a-1,2a+1]$ for large $a$.

The phase-eight negative dip of the mass-normalized core forces any repair of arbitrary support to change it by $\Omega(\delta_a)$ in $L^2$, since the change in the square is bounded by $2\|b_a\|_2\|h\|_2+\|h\|_2^2$. The final normalized construction gives the matching upper bound in both norms. For an $L^1$ repair of size $O(\delta_a)$, Young's inequality gives the same $L^1$ autocorrelation accuracy; applying the positive-square strict-loss theorem at its final radius gives $\liminf R_f/a\ge\rho/(\rho-d_+)>1$. The double-radius construction gives the separate upper endpoint two. [Uniform cutoff dip](../../../../../package3/research/phase-eight/wt/ramp-root.md) · [Strict loss](../../phase-nine/wt/strict-loss.md)
