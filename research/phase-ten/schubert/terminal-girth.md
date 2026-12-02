# High-girth terminal profiles preserve the four Schubert signs

There are absolute constants $c>0,d_0$ with the following property. Fix $d\ge d_0$. For all sufficiently large ranks depending on $d$, consider any specified ordered set of long columns with heights in $[n-1-d,n-1]$. Form its family of admissible terminal subsets among the last $d$ internal rows, using its long-column deadlines. If every inadmissible terminal subset has at least $d-c\log d$ members, then all four present mixed groups have their strict outward signs at every positive Jacobi node, at every selection density. The free family with no excluded subset is included. The condition is imposed on an individual selected set. A whole weighted board follows whenever each of its selected sets above the [common dilute range](dilute-mixed-terminal-heights.md) satisfies this condition.

Equivalently, if the number of vacancies in a smallest excluded terminal set is fixed, the theorem covers every such deadline pattern for all sufficiently large fixed terminal lengths. For example, suppose at most $d-j$ of the last $d$ positions may be chosen, with otherwise unrestricted terminal placement. Its smallest forbidden subset has size $d-j+1$. Thus for each fixed $j\ge1$ all sufficiently large fixed $d$ have strict signs at every density for this profile. Such deadlines occur with $d-j$ selected full-height columns and all remaining selected columns at $n-1-d$.

## The exact influence of a terminal position

For a positive-density sequence we have $m\ge d$. Number the terminal positions in reverse order, with index 1 at time $n-1$. Let $c_h$ be the number of selected long columns whose deadline is at least $n-h$. A subset $D\subseteq[d]$ is admissible exactly when $|D\cap[h]|\le c_h$ for every $h$. These nested capacity conditions are the independent sets of a matroid; the exchange count needed below follows directly from the inequalities. Let $g$ be the smallest size of an inadmissible subset; if there is none then the full-height answer applies. Write $b=d-g$. We use $g\ge2$.

Take $0<\tau<1$, $q=1-\tau$, and independently mark each of the $d$ positions with probability $\tau$. Conditional on the resulting subset being admissible, this is exactly the limiting terminal law at density $\tau$ in the [terminal transfer](terminal-deficits.md). In particular the probabilities may be computed for all fixed deadline patterns with the same $\tau$, irrespective of their bulk rank. Write $\mathcal A$ for admissibility. For each $\ell$, a set $D$ missing $\ell$ is called pivotal here if $D\in\mathcal A$ and $D\cup\{\ell\}\notin\mathcal A$. Let $\beta_\ell=\tau\,{\mathbb P}(D\text{ pivotal at }\ell\mid\mathcal A)$. Then the mixture $E(z)$ of the terminal multipliers has the exact form
\[
      E(z)=1+\sum_{\ell=1}^d\beta_\ell z^\ell
         {\mathbb E}\big[A_{\ell,D_{<\ell}}\mid D\text{ pivotal at }\ell\big].     \tag{1}
\]
Indices in $D_{<\ell}$ give the internal forced marks of the suffix excursion of length $\ell$, read in their physical order. Indeed fix every mark except $\ell$ in formula (5) of the terminal transfer. The scalar $v_\ell-q$ equals $\tau$ when the position is absent and $-q$ when present. Whenever both possibilities are admissible, their contributions cancel; whenever only absence is admissible, the surviving scalar is $\tau$ under its conditional mass. If $\beta_\ell=0$ the term vanishes.

These influences satisfy
\[
                     0\le \beta_\ell\le\tau\frac{b+1}{g-1}.         \tag{2}
\]
Fix a pivotal $D$ with $|D|=t$ and let $h_*$ be the smallest saturated prefix $h\ge\ell$. Each $v\in D\cap[h_*]$ can be exchanged for $\ell$. When $v<\ell$ earlier prefix counts only decrease; for $v>\ell$ all prefixes from $\ell$ to $v-1$ have available capacity by the choice of $h_*$. All later counts are unchanged. The number of exchanges is $c_{h_*}\ge g-1$ because $(D\cap[h_*])\cup\{\ell\}$ itself is forbidden. Any admitted size-$t$ image containing $\ell$ is the image of at most $d-t$ such exchanges. Also $t\ge g-1$. Thus the count of pivotal $t$-sets missing $\ell$ is at most $(b+1)/(g-1)$ times the number of admitted $t$-sets containing $\ell$. Both have the same Bernoulli weight at fixed $t$. Summation and division by the admissible mass give (2).

## Few permitted returns and the angular estimate

At a pivotal $D$, at most $b=d-g$ internal positions of the suffix can be free of forced marks: of the $d-t$ missing positions one is $\ell$ itself. A path entering the suffix at zero therefore splits into at most $b+1$ first-return components. Let $a=r+iu$, $u=\sqrt{1-r^2}$, and define their angular weights
\[
         h_1=ra,\qquad h_j=y a^j A_{j-2}(r)\quad (j\ge2),\qquad y=-u^2/4 .
\]
For fixed $\ell,D_{<\ell}$, $a^\ell A_{\ell,D_{<\ell}}$ is exactly the sum of products $h_{j_1}\cdots h_{j_s}$ over ordered compositions of $\ell$ with $1\le s\le b+1$ and allowable intervening returns. Each composition occurs at most once. The following envelope uses one absolute constant $B>1$:
\[
  \sum_{j=1}^d |h_j|\le B,\qquad
  \sum_{j=1}^d\frac{|\Im h_j|}{ru}\le B\sqrt d.                   \tag{3}
\]
On $r\ge1/2$ use $\sum |A_j|\le C/u$ and $|y|=u^2/4$. The $j\ge2$ contributions to the second sum are bounded by $C$ even after division by $ru$, and $|\Im h_1|/(ru)=1$. For $r\le1/2$ the [central Jacobi envelopes](finite-central-convolution.md) give $|A_k|\le C(1+k)^{-3/2}$. They also give $|\partial_\theta A_k(\cos\theta)|\le C(1+k)^{-1/2}$: the central energy of $\sin^{3/2}\theta\,A_k$ bounds its derivative by the square root of $3/k$, while the bounded derivative of the prefactor costs $O((1+k)^{-3/2})$. At $\theta=\pi/2$ every $h_j$ is real by parity. Its angular derivative on the central band has modulus $\le C(1+j)^{-1/2}$, using the preceding two estimates and the derivative of $a^j$. The distance $\pi/2-\theta=\arcsin r\le(\pi/3)r$ now gives (3) on this band, including its removable limiting value at the middle. All angular statements at $u=0$ use their continuous limits.

For complex factors $h_{j_i}$, telescoping their product and its conjugate bounds its imaginary part by $\sum_i|\Im h_{j_i}|\prod_{v\ne i}|h_{j_v}|$. Sum this and the absolute product bound over all compositions of all $\ell\le d$ with at most $b+1$ parts. Enlarging to independent part lengths and using (3) bounds the totals by $B_1^{b+1}\sqrt d$ after dividing the imaginary bound by $ru$, and $B_1^{b+1}$ without that division for the modulus, for an absolute $B_1>1$. These are uniform even when the allowed compositions and their conditional probabilities differ at each $\ell$: the unrestricted nonnegative majorant at each length dominates every one of the conditional averages separately. Equations (1)–(3) imply
\[
 |\Re E(a)-1|
  +\frac{|\Im E(a)|}{ru}
       \le \tau\, B_2^{b+1}\frac{(b+1)\sqrt d}{g-1}                \tag{4}
\]
for some absolute $B_2>1$.

For any of the four full-height grouped numerators let $T=(r\tau+iu(1+\tau)/2)^2M$ and $J=\Im T/(ru)$. Throughout $0<\tau\le1$ we have $J>0$ and $\tau|\Re T|/J\le C_0$ for an absolute $C_0$. For empty, $J=\tau(1+\tau)$ and $|T|\le2$. For the short groups the [full-height angular bounds](square-root-full-columns.md) give $J\ge c(\tau^3+u^2)$ and $|T|\le C(\tau+u)^3\le C'(\tau^3+u^2)$ near $\tau=0$; the compact remaining density band follows by continuity and strictness. Hence the relative change of $J$ after multiplication by $E$ is at most
\[
                 (1+C_0) B_2^{b+1}\frac{(b+1)\sqrt d}{g-1}.       \tag{5}
\]
Choose $c>0$ with $c\log B_2<1/4$. If $0\le b\le c\log d$, (5) tends to zero as $d\to\infty$ and is below $1/2$ after one absolute lower threshold on $d$. This proves the uniform limiting numerator margin $J/2$. At $\tau=1$ the conditional law converges to the uniform distribution on maximal-cardinality admissible sets, agreeing with the finite terminal rule, so the margin extends there. For the raw second mask the relative one-row reduction in central capacity tends to $1-\tau$ by the same bounded-$e$ binomial ratio as in the [top-three proof](mixed-last-three-heights.md). Thus the grouped multiplier in (5) is the correct one.

For each fixed $d$, only finitely many deadline patterns occur, and the terminal convergence at positive limiting density gives all actual positive-density signs once the rank is sufficiently large. The all-pattern dilute theorem covers every sequence approaching zero density. Together these yield the stated quantifiers.
