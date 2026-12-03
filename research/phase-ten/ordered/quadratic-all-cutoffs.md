# Every quadratic Gamma row through shape one

For every $j\ge2$, every $2j\le n<3j$, and every $0<\kappa\le1$, the row $R_{n,j}^{(\kappa)}$ has two simple negative zeros. For $2\le j\le9$ the same holds for the entire positive shape axis and the ordinary partition endpoint $\kappa=\infty$. The analytic estimate starts at $j=10$ and the remaining 44 rows have positive integer discriminant certificates. This makes the [earlier proportional theorem](../../phase-nine/ordered/proportional-onset.md) effective at every rank in the quadratic strip.

Put $\lambda=\log(1+\kappa)<7/10$, $q=(1+\kappa)^{-1}$, $h=\lambda/(1-q)$, $H(z)=1-(e^z-1)/\kappa$, and $U_j(z)=\sum_{l\ge0} j!z^l/(j+l)!$. With $p=\kappa+k$ define
\[
 K_p(m)=\Gamma(p)h^p[w^m]H(\lambda w)^{-p}.
\]
In the translated mark $t=1+v$ the row coefficients, up to a common positive factor and a positive geometric factor in $k$, are
\[
  A_k=\frac1{k!}[w^{n-jk}]
               U_j(\lambda w)^k\sum_{m\ge0}K_{\kappa+k}(m)w^m.
                                                                    \tag{1}
\]
Indeed the translated EGF term is $(\kappa)_k(H(z))^{-\kappa-k}(e^z-\sum_{s<j}z^s/s!)^k/(k!\kappa^k)$. Substitution $z=\lambda w$ proves (1). A quadratic's real-root status is invariant under both scalings and the real translation.

**Gamma lattice sum.** For $m\ge1$, binomial expansion of $H(\lambda w)^{-p}=(1-q)^p(1-q e^{\lambda w})^{-p}$ gives
\[
 K_p(m)=\frac{\lambda^{m+p}}{m!}\sum_{l\ge1}
                  \frac{\Gamma(l+p)}{\Gamma(l+1)}l^m e^{-\lambda l}.
                                                                    \tag{2}
\]
For $s\ge1$ let $I_s=\lambda^{s+1}\sum_{l\ge1}l^s e^{-\lambda l}/\Gamma(s+1)$. Periodizing the continuous function $t^s e^{-t}\mathbf1_{t\ge0}$ on the mesh of spacing $\lambda$ gives
\[
 I_s=\sum_{k\in\mathbb Z}(1+2\pi i k/\lambda)^{-s-1},\qquad
 |I_s-1|\le2\zeta(s+1)(\lambda/(2\pi))^{s+1}<1/20.                \tag{3}
\]
The periodized series is continuous, and its Fourier series is absolutely convergent by the displayed transform, including at $s=1$. For the numerical bound use $\zeta(2)<5/3$, $2\pi>6$ and $\lambda<7/10$. For $s\ge3$ the same expression is less than $1/1000$.

For positive integers $l$, concavity of $x^\kappa$ applied to a unit-rate Gamma variable of shape $l$, and concavity of $x^{1-\kappa}$ applied at shape $l+\kappa$, give
\[
 (l+\kappa)^{\kappa-1}\le\frac{\Gamma(l+\kappa)}{\Gamma(l+1)}
                                  \le l^{\kappa-1} .                 \tag{4}
\]
All coefficient estimates below are one-sided. From (2)–(4), for $n\ge2j$ and $j\ge10$,
\[
 A_0\le(1001/1000)n^{\kappa-1},\qquad
 A_1\ge(999/1000)(n-j)^\kappa.                                     \tag{5}
\]
For the first bound the lattice exponent is $n+\kappa-1$, followed by $\Gamma(n+\kappa)/n!\le n^{\kappa-1}$. For the second keep only the constant term of $U_j$, and use $\Gamma(l+\kappa+1)/\Gamma(l+1)\ge l^\kappa$ from (4). The lattice exponent is $n-j+\kappa$, and $\Gamma(n-j+\kappa+1)/(n-j)!\ge(n-j)^\kappa$ by (4) once again.

**The two marked blocks.** Uniformly for all $m\ge0$,
\[
                  K_{\kappa+2}(m)\le(21/20)(m+3)^{\kappa+1}.         \tag{6}
\]
For $m\ge2$, use $(l+\kappa)(l+\kappa+1)\le l^2+3l+2$ and the upper bound in (4). The three resulting lattice exponents are $m+\kappa+1,m+\kappa,m+\kappa-1$, all at least one. Thus (3) bounds $K_{\kappa+2}(m)$ by
\[
 \frac{21}{20}\frac{\Gamma(m+\kappa+1)}{m!}
 \left[m+\kappa+1+3\lambda+\frac{2\lambda^2}{m+\kappa}\right].
\]
The Gamma ratio is at most $(m+1)^\kappa$ by concavity. The bracket is at most $m+3+2\kappa$: the function $3\log(1+\kappa)-\kappa$ increases on $[0,1]$ to a value below $11/10$, and $2\lambda^2/(m+\kappa)<49/100$. Finally $(m+3)((m+3)/(m+1))^\kappa\ge m+3+2\kappa$, by $e^t\ge1+t$ and $\log(1+u)\ge u/(1+u)$. This proves (6) for $m\ge2$.

At $m=0$, $K_p(0)=\Gamma(p)h^p$ exactly. Here $\Gamma(\kappa+2)\le2^\kappa$ by log convexity and $h\le e^{\lambda/2}$ by $\sinh(\lambda/2)\ge\lambda/2$. Therefore $K_{\kappa+2}(0)\le2^\kappa(1+\kappa)^{3/2}\le2\sqrt2\,2^\kappa\le3^{\kappa+1}$. At $m=1$ the multiplier from $K_p(0)$ is $p\lambda/\kappa\le9/4$, since convexity of $1/(1+x)$ bounds its integral by the trapezoidal rule. Also $(1+\kappa)^{3/2}/2^\kappa\le\sqrt2$ by logarithmic differentiation on $[0,1]$. Thus $K_{\kappa+2}(1)\le(9\sqrt2/4)4^\kappa<4^{\kappa+1}$. This completes (6).

**Discriminant.** Put $m=n-2j$, so $0\le m<j$. All coefficients of $U_j$ are nonnegative and $U_j(\lambda)\le(1-\lambda/(j+1))^{-1}$. Equations (1) and (6) yield
\[
     2 A_2\le (21/20)(110/103)^2(m+3)^{\kappa+1}
\]
for $j\ge10$. Also $(n-j)^2-n(m+3)=j^2-3n>0$ and $n/(m+3)\ge(3j-1)/(j+2)\ge29/12$. In particular
\[
 \frac{(n-j)^{2\kappa}}{n^{\kappa-1}(m+3)^{\kappa+1}}
 =\frac{n}{m+3}\left(\frac{(n-j)^2}{n(m+3)}\right)^\kappa
 \ge\frac{29}{12}
 >\frac{2(1001/1000)(21/20)(110/103)^2}{(999/1000)^2}.
\]
Combining with (5) proves $A_1^2>4A_0A_2$. The original unshifted polynomial has positive coefficients, positive constant and positive leading terms. Both roots are therefore strictly negative and distinct.

**Finite continuous-shape certificates.** The [integer checker](check_quadratic_shapes.py) counts unordered labelled partitions by their block count $b$ and number of large blocks $k$. Conditioning on the size $s$ of the block containing label 1 multiplies by $\binom{n-1}{s-1}$, and the remaining partition is a smaller independent counting problem. Substituting $\beta=\kappa^{-1}=\beta_0+u$ gives each partition the polynomial weight $\prod_{i=0}^{b-1}(1+i(\beta_0+u))$. For each small row the checker forms the ordinary, unshifted discriminant $D(u)$ exactly. For $v=u/(1+u)$ the polynomial $(1-v)^{\deg D}D(v/(1-v))$ has Bernstein coefficients $[u^i]D/\binom{\deg D}{i}$. The checker multiplies these by $(\deg D)!$ and proves positivity on the closed interval using integer midpoint subdivision. The offset $\beta_0=1$ addresses all $0<\kappa\le1$, while $\beta_0=0$ addresses the entire positive shape axis and the ordinary endpoint for these small rows.

With $\beta_0=0$ the [recorded run](../verification/gamma-quadratic-small-all.json) found that all 44 compactified discriminants already have nonnegative Bernstein coefficients with strictly positive endpoints. No subdivisions were needed. The highest tested discriminant degree was 34. These 44 checks cover each $2j\le n<3j$ with $2\le j\le9$, completing the theorem.
