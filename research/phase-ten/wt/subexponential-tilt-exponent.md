# The optimal complete WT exponent with subexponential tilted variation

For a real even window of support radius $R$ put $L_\rho(V)=\int e^{\rho t}|V(t)|dt$. Consider any sequence $R\to\infty$ with
\[
                         \log(1+L_\rho(V))=o(R).                         \tag{1}
\]
For mass-one windows with $B=V*V\ge0$, the best possible exponential rate of $\|B-A\|_1$ in this class is **$\rho/2$**. For windows with $\int_{-1}^1|B-A|\to0$, the exterior moment $T=\int_1^{2R}tB(t)dt$ has the same optimal exponent. For complete normalized single-even WT witnesses the optimal cost exponent is also $\rho/2$ in the window radius, allowing all admissible tables. Here an upper bound on the exponent means $\limsup R^{-1}\log(1/\mathrm{error})\le\rho/2$. The [sharp two-peak family](optimal-cutoff-repair.md) attains all three exponents and satisfies (1).

In particular for every fixed $1<B_0<2$ and finite $C$, sufficiently large sharp-size repairs with $R\le B_0a$, $\|V-b_a\|_2\le C\delta_a$ and $V*V\ge0$ must satisfy
\[
            \int_a^{R}e^{\rho t}|V(t)|dt\ \ge\ e^{c a}
                                                                  \tag{2}
\]
for some $c=c(B_0,C)>0$. A possible sub-doubling repair therefore requires **exponential** growth of its weighted exterior. The earlier [forced moment sequence](doubling-tail-rigidity.md) identifies the limiting measure that a bounded repair would incorrectly have to reproduce.

## A sign condition forces an analytic amplitude to be exponentially small

Use a large length parameter $L$. Write $v_L\to\rho>0$, $u_L\to y>0$. We first reason with a smoothed window $F$ and a real even reference $S$ satisfying the following properties, all with constants fixed independently of $L$.
* $F$ has support in $[-bL,bL]$, $F*F\ge0$, and $\int e^{v_Lt}|F(t)|dt=e^{o(L)}$ in the sense of an upper bound.
* $\|F-S\|_\infty+\|F-S\|_2\le e^{-\lambda L+o(L)}$, where $b<2\lambda/\rho$.
* For $\xi$ in a fixed closed interval inside $(b,2\lambda/\rho)$, $S*S(L\xi)$ is zero or $O(e^{-D L})$ with $D$ arbitrarily large as needed. The reference has, for $p>0$, the two-cut representation
\[
 S(p)=2e^{-v_Lp}\Re\left\{e^{iu_Lp}\int_0^{b_1}
                 s^{1/2} D_L(s)e^{-sp}ds\right\}
       +O(e^{-(v_L+b_1)p+o(L)}+e^{-DL}).                            \tag{3}
\]
On a fixed complex disk about zero, $D_L$ and its reciprocal are analytic and bounded by $e^{o(L)}$, with $b_1$ chosen inside one quarter of its radius. On fixed compact positive intervals of $p/L$ used below,
\[
 e^{v_Lp}S(p)=p^{-3/2}\big[c_L e^{iu_Lp}+\bar c_L e^{-iu_Lp}+o(|c_L|)\big],
 \qquad e^{-o(L)}\le |c_L|\le e^{o(L)}.                               \tag{4}
\]
The two compact lag intervals and the bounds above need only hold where used. Choose $D$ large compared with $b,\lambda,\rho$; the applications have $\|F\|_1=e^{o(L)}$ by evenness and the positive weighted norm.

Let $\nu_L$ be the push-forward of $e^{(v_L-iu_L)t}F(t)dt$ under $u=t/L$, supported on $[-b,b]$. For $\Re z>b$ define
\[
 P_L(z)=\int d\nu_L(u)\int_0^{b_1 L}
          w^{1/2}D_L(w/L)e^{-w(z-u)}dw.
\]
It is holomorphic and bounded by $e^{o(L)}$ on each closed half-plane $\Re z\ge b+\delta$. By (3) the leading part of $L^{3/2}e^{v_L L\xi}S*F(L\xi)$ is $2\Re(e^{iu_L L\xi}P_L(\xi))$. The top-line remainder contributes at most $e^{-b_1(\xi-b)L+o(L)}$ there. The high-frequency remainder is exponentially small by the choice of $D$. Since $F*F=2S*F-S*S+(F-S)*(F-S)$ and the last convolution is bounded by $\|F-S\|_2^2$, there are a fixed interval $I\Subset(b,2\lambda/\rho)$ of positive length and $\sigma>0$ for which
\[
                 \Re(e^{iu_LL\xi}P_L(\xi))\ge-e^{-\sigma L}
                                        \qquad(\xi\in I).                \tag{5}
\]

Here (5) implies that $|P_L|\le e^{-cL}$ on a fixed complex disk inside $\Re z>b$. To verify this, put $h_L=\pi/u_L$, and for $\theta=0,1/2$ let $g_\theta$ be the holomorphic extension of the real function $\Re(e^{i\pi\theta}P_L)$ using complex reflection. At the lattice points $x_k=(k+\theta)h_L/L$ in $I$ we have $(-1)^kg_\theta(x_k)\ge-e^{-\sigma L}$. In an interior subinterval average $m+1$ consecutive alternating samples with binomial weights $2^{-m}\binom mk$, choosing the target sample at the middle index. The absolute value of the average is at most
\[
                  2^{-m}(h_L/L)^m\,m!\,d^{-m}e^{o(L)}
\]
by the integral of the $m$th derivative over $m$ steps and Cauchy's formula on disks of fixed radius $d$. Choose $m=\lfloor \alpha L\rfloor$ with $\alpha>0$ small enough to stay in $I$ and give exponential decay. The middle weight is at least $1/(m+1)$, and all the signed terms have the above lower bound, so $|g_\theta(x_k)|\le e^{-c_0L}$ on a shorter interval. This conclusion holds on both shifted lattices.

For passage off the lattice interpolate at $l+1$ consecutive points centered near the midpoint of this shorter interval, $l=\lfloor\eta L\rfloor$. On a disk of radius at most $\eta\inf h_L/4$ about that midpoint, each Lagrange coefficient is bounded by $C^l$: the product denominator is $(h_L/L)^l k!(l-k)!$ and each numerator distance is at most $2l h_L/L$. On a fixed larger Cauchy circle in the domain the interpolation remainder on the small disk is at most $e^{o(L)}(C'\eta)^l$ by the contour interpolation formula. Choose $\eta$ small enough that $\eta\log C<c_0/2$ and $C'\eta<1/2$. The same disk works for both shifts. Combining their real/imaginary extensions proves the exponential bound for $P_L$.

## Removing the cut density to recover ordinary moments

The function $1/D_L(s)$ has Taylor coefficients bounded by $e^{o(L)}d_0^{-k}$ for fixed $d_0>2b_1$. Let $G_l$ denote its Taylor polynomial of degree $l=\lfloor\eta' L\rfloor$. On $[0,b_1]$ the omitted tail is $O(e^{o(L)}2^{-l})$. Apply $G_l(-\partial_z/L)$ to $P_L$ on a slightly smaller disk. On this disk Cauchy's formula and the preceding exponential estimate bound the sum by
\[
          e^{-cL+o(L)}\sum_{k=0}^l k!(L d_0 d')^{-k}\le e^{-cL+o(L)}
\]
up to a fixed constant, taking $\eta'<d_0d'/2$, where $d'$ is the distance to the previous disk boundary. In the integral this operator multiplies $D_L(w/L)$ by $G_l(w/L)$. Their product differs from one by $O(e^{o(L)}2^{-l})$. Also extending the integral with unit density past $b_1L$ costs $O(e^{-c'L+o(L)})$ since $\Re(z-u)$ has a fixed positive lower bound. It follows that the fractional integral
\[
                 Q_L(z)=\int (z-u)^{-3/2}\,d\nu_L(u)
\]
is exponentially small on a fixed disk, by the elementary Laplace integral for $(z-u)^{-3/2}$ with positive-real branch. Shrink the disk if necessary so that its inverse under $z\mapsto1/z$ lies inside $|\zeta|<1/b$. There
\[
 H_L(\zeta)=\int(1-\zeta u)^{-3/2}d\nu_L(u)
\]
is analytic and bounded by $e^{o(L)}$ on compact subdisks. The smallness of $Q_L$ gives the same exponential bound on a fixed subdisk of this connected disk. A finite chain of overlapping disks and the three-circle theorem propagates an exponential bound to $|\zeta|\le r_0$ for some $r_0>0$ centered at zero. All propagation constants are fixed. Cauchy's coefficient bounds now give
\[
                    \left|\int u^k d\nu_L(u)\right|
                        \le e^{-c_1L}r_0^{-k}\qquad(k\ge0),               \tag{6}
\]
since $(3/2)_k/k!\ge1$.

## Testing a point strictly inside the recoverable core

Choose $0<u_0<\min(b,\lambda/\rho)$ and a small fixed interval about $u_0$ with closure in that range. Fix $J>b+u_0$, and set $p(u)=[1-(u-u_0)^2/J^2]^k$, $k=\lfloor\epsilon L\rfloor$. Its coefficient norm with weights $r_0^{-j}$ is at most $C_J^k$. By (6) its integral against $\nu_L$ is exponentially small if $\epsilon>0$ is small enough. Off the chosen interval but on $[-b,b]$ its sup norm is $O(e^{-c_2 L})$. Inside the interval, replacing $F(Lu)$ by $S(Lu)$ after exponential demodulation costs exponentially little by $u<\lambda/\rho$ with fixed margin. By (4), the resulting integral equals
\[
 L^{-1/2}\int p(u)u^{-3/2}
               [c_L+\overline{c_L}e^{-2iu_L L u}+o(|c_L|)]\,du .
\]
The integral of $p(u)u^{-3/2}$ is comparable to $k^{-1/2}$ by the elementary Gaussian bounds on a fixed interior interval. The oscillatory integral is $O(1/L)$ by one integration by parts, since the total variation of $p(u)u^{-3/2}$ there is bounded. The uniform $o(|c_L|)$ contributes only $o(|c_L|/\sqrt{k})$ inside the square brackets after integration against the weight. We obtain modulus comparable to $|c_L|/L$, inconsistent with exponential smallness. This proves that the displayed hypotheses with $b<2\lambda/\rho$ cannot coexist.

## Applying the test

For autocorrelation error $\|B-A\|_1\le e^{-\gamma R}$ with $\gamma>\rho/2$, set $L=R$ and fix $1<b<2\gamma/\rho$. The fixed smooth compact even probability filter and the canonical reference in the [phase-nine Fourier recovery and cut formula](../../phase-nine/wt/strict-loss.md) give $F=V*\phi$, $S=W*\phi$, $\lambda=\gamma$, (3)–(4) with $v_L=\rho,u_L=y$, and compact $S*S$. The support of $F$ lies in $[-bR,bR]$ eventually and convolution by $\phi$ preserves (1). This contradicts the test just proved.

For the moment bound, suppose $\int_{-1}^1|B-A|\to0$ and $T\le e^{-\gamma R}$ with $\gamma>\rho/2$. Use $\lambda$ strictly between $\rho/2$ and $\min(\gamma,\rho)$, and choose $1<b<2\lambda/\rho$. In the [moving-reference construction and estimates (2)–(6)](strict-exterior-loss.md) take the frequency cutoff parameter $0<a_0<\lambda$ so that $T=o(M^{-2})$. The displayed estimates there prior to the alternating-moment step use the actual $T$ and give $\|F-S\|_\infty+\|F-S\|_2=O(T+e^{-D R})$, a compact central term for $S*S$ up to $O(e^{-D R})$, and (3)–(4) with $v_L\to\rho,\ u_L\to y$. The filter support grows by $o(R)$ and its tilted norm is $e^{o(R)}$. The change from $\rho$ to $v_L$ in the tilted window costs at most $e^{|v_L-\rho|R}=e^{o(R)}$. The holomorphic nonzero factors in (5) of the moving-reference argument give the required bounds for $D_L$ and its inverse on a common disk after reducing $b_1$. This supplies every hypothesis of the test. The unconditional inequality $\Delta\ge4T/3$ and the interior stability bound $\int_{-1}^1|B-A|\le55\sqrt{\Delta}$ transfer the moment conclusion to complete WT cost. [Moment cost inequality](../../phase-nine/wt/moment-cost.md)

For (2), the core cutoff differs from $W$ by $O(\delta_a)$ in $L^2$. After a fixed smoothing we therefore have both norm errors $O(\delta_a)$, with $L=a,\lambda=\rho$ and any $B_0<b<2$. In the core, $\int_0^a e^{\rho t}|V(t)|dt$ is bounded by the corresponding canonical integral and $\|V-b_a\|_2(\int_0^a e^{2\rho t}dt)^{1/2}=O(a^{-3/2})$ up to the bounded normalization factor of the cutoff. Evenness controls the negative side. If (2) failed for every constant $c>0$, choose a sequence with $L_\rho(V)\le e^{o(a)}$. After smoothing this contradicts the sign test. Finally the sharp-size repair at $R=2a+O(1)$ has a bounded tilted core and exterior $O(a^{-1})$ by the [matching construction review](../verification/doubling-tail-review.md); its full benchmarks give the three attained exponents.
