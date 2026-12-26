# An expanding range for Hurwitz root motion

We use the notation, character formula, and equation numbers of [the large-genus proof](HIGH-GENUS.md). In particular $d$ is the number of letters, $m=d-1$, $\mu$ is the target profile with $n$ cycles and $f$ fixed points, $r=d+n-2+2g$, and

```math
u=d(1-1/m)^r,\qquad p=(1-t)^{-1}.
```

We strengthen Theorem B there by allowing $u$ to grow. All constants in this appendix are independent of the profile.

**Theorem D.** There are absolute constants $C,d_0$ such that for $d\ge d_0$,

```math
r\ \ge\ m\big(\log d-\log\log d+C\big)                    \tag{D1}
```

suffices for all conclusions of Theorem B, including the two uniform relative-error formulas (B2). In particular the polynomial has a simple zero at zero and $d-2$ simple negative zeros, which strictly interlace the negative zeros for any increase of one part. As $g$ increases, every noncentral negative root moves strictly towards its limiting grid point, and a central root remains fixed.

The reason for separating the smaller connected blocks below is that a block on $q$ letters costs a power of $q/d$, even when the entire omitted part of the diagram has size $h\gg q$.

## 1. A factorial estimate up to the square root

We claim the following bounds for (6), with an absolute constant $K$, uniformly on $0\le p\le1$. Put $b_0(p)=(1+f/d)(1-2p)$. For sufficiently large $d$,

```math
\begin{aligned}
 \left\|d^{-h}S_h-b_0^h/h!\right\|
 &\le K^h\frac{h^2}{d\,h!}&& (1\le h\le\sqrt d),\\
 \left\|d^{-h}S_h\right\|
 &\le K^h(h/d)^h&&(\sqrt d<h\le\lfloor m/2\rfloor).
 \end{aligned}                                            \tag{D2}
```

Changing absolute constants in intermediate bounds is harmless. For $h>m/16$ use the first bound of (12), so assume $h\le m/16$. Write $j=m-h,\ y=1/j$.

### Connected blocks on ordinary letters

In (8), (10) separate the $t_0$ singleton fixed points. Decompose the other blocks of $Q^\circ$ into those made up only of ordinary cycles and those containing a cycle of $\rho$. A purely ordinary block $B$ on $q\ge2$ letters with $a$ cycles carries the difference $C'_y(B)-C_y(B)$. We use the bound

```math
|C'_y(B)-C_y(B)|\le K^q(q/d)^{q+a-1}.                   \tag{D3}
```

For a direct proof take the coefficient of $X^l$ in each scalar weight. In the first factor of (7) the constant is $(p+y)/(1+y)$ and the coefficients of degrees $l\ge1$ are $-(1-p)y^l/(1+y)^{l+1}$. In the second factor, the difference from 1 has coefficients of modulus at most $y^{l+1}$ for all $l\ge0$, since $v\ge0$. Thus the modified coefficients have absolute values at most $(1+(l+1)y)y^l$ and differ from the original ones by at most $2(l+1)y^{l+1}$. For a monotone word of length $l$ on $q$ letters the difference of weights is at most

```math
2(l+q)e^{(l+q)y} y^{l+1}
```

by telescoping over the larger letters, including unused ones. The connected series sum exactly over transitive words with the specified target, for the modified weight as well: unused-letter constants multiply on disjoint orbits, and the merge in increasing order is unique. In particular $l\ge q+a-2$. There are at most $\binom{l+q-1}{q-1}q^l\le2^{l+q}q^l$ monotone words of length $l$. As $qy\le1/15$, summing the resulting geometric bound gives at most $K^q y(qy)^{q+a-2}$, proving (D3).

For fixed $q$, summing (D3) over choices of ordinary cycles for the block gives at most

```math
K^q\sum_{a=1}^q\frac{d^a}{a!}(q/d)^{q+a-1}
 \le (Ke)^q(q/d)^{q-1}.                                  \tag{D4}
```

There is no restriction here from contacts with other selected blocks, since ignoring disjointness gives an upper bound after taking absolute values.

### Blocks meeting the extra permutation

For fixed remaining ordinary cycles on $l_0$ letters with $a_0$ cycles, consider the sum over all $\rho\in S_i$ and all partitions of these ordinary and extra cycles in which every block meets $\rho$. Every compatible word on $l_0+i$ letters has length at least $l_0+a_0$, by adding the transitive lower bounds on the blocks. Its target determines $\rho$, and its orbit partition determines the blocks. Thus the total of the absolute word weights is at most

```math
K^h(h/d)^{l_0+a_0},
```

by the same geometric sum, now using weights bounded by $e^{(l+l_0+i)y} y^l$ at length $l$. When the entire set is empty use the unit term. Summing over choices of these ordinary cycles costs at most $\sum_{a_0}h^{a_0}/a_0!\le e^h$ after taking out $(h/d)^{l_0}$. This argument is why the factor $1/i!$ in (8) can be retained.

### Combining the blocks

The fixed points separated in (10) contribute at most $K^{t_0}/t_0!$ after counting their choices. The row and dimensional factors of (8), after division by $d^h$, give at most $1/v!$. Thus for given $v,i,t_0,l_0$ and sizes $q_1,\ldots,q_s\ge2$ of the ordinary nonsingleton blocks, a bound for the absolute contribution is

```math
\frac{K^h}{v!\,i!\,t_0!}(h/d)^{l_0}
       \prod_{\nu=1}^s(q_\nu/d)^{q_\nu-1},\qquad
 v+i+t_0+l_0+\sum q_\nu=h.                               \tag{D5}
```

One may order blocks by their least labels before dropping disjointness. The number of tuples of sizes is at most exponential in $h$ by counting compositions.

Put $z=\max(h/d,1/h)$, $e'=l_0+\sum q_\nu$. For $2\le q\le h$,

```math
(q/d)^{q-1}\le q z^q \min(1,h^2/d).
```

For $h^2\ge d$ divide by $(h/d)^q$ and use $q^{q-1}\le q h^{q-2}$. For $h^2\le d$, multiply by $h^q$ and use $q^{q-1}h^q/d^{q-1}\le q(h^2/d)^{q-1}$. Also $(h/d)^{l_0}\le z^{l_0}\min(1,h^2/d)$ when $l_0>0$. Thus for $e'>0$ the product in (D5) is at most $K^h z^{e'}\min(1,h^2/d)$. If $h^2\le d$, use $h^{-e'}/(h-e')!\le1/h!$, summing the three factorials by the multinomial theorem. If $h^2>d$, use $z^{-(h-e')}/(h-e')!\le e^{1/z}\le e^h$. This proves the second bound of (D2), including $e'=0$, and the required error in the first bound from every $e'>0$.

For the remaining terms $e'=0,\ h\le\sqrt d$, we have $v+i+t_0=h$. In (8) use the following approximations:

```math
\begin{aligned}
 d!/(L!\,d^{h-v})&=1+O(h^2/d),\\
 v! D_v/d^v&=(1-p)^v+O(h^2/d),\\
 t_0!\binom f{t_0}\delta_v(y)^{t_0}
    &=[(f/d)(1-2p)]^{t_0}+O(K^h h^2/d),\\
 \sum_\rho\operatorname{sgn}(\rho)\,U'_y(\rho)
    &=p^i+O(K^h h^2/d).
 \end{aligned}                                             \tag{D6}
```

The second line follows by expanding the product of factors $(l+j(1-p))/d$, $1\le l\le v$, all in $[0,1]$. In the third line $d\delta_v(y)=1-2p+O(h/d)$ by the exact formula following (15). Use the falling factorial $(f)_{t_0}/d^{t_0}=(f/d)^{t_0}+O(h^2/d)$, also when $f<t_0$ by telescoping the product. For the fourth line apply the sign representation to (7), giving a product of $i$ weights at $X=1-b,\ 1\le b\le i$, each differing from $p$ by $O(h/d)$. This notation for $U'_y$ refers to the coefficient for a fixed target, as in (8). Multiplying (D6) with sign $(-1)^i$ and factorial denominators $v!\,t_0!\,i!$, then summing, gives the main term from $(1-p)-p+(f/d)(1-2p)$ and the error in (D2).

## 2. Comparing the amplitudes for logarithmically growing $u$

For an absolute $c>0$ to be chosen small, first work under the condition

```math
r\ge m(\log d-\log\log d-\log c).
```

Then $0<u\le c\log d$. Use $a_h,\bar a_h,R_h,\bar R_h,Z_r,Z_*$ from (26)–(29). For each fixed weight $K_1>1$, if $c$ is sufficiently small depending on $K_1$, we have

```math
\sum_{h\ge1}K_1^h\big(\|a_h-\bar a_h\|
             +\|\bar a_h\|\|R_h-\bar R_h\|\big)
 \le \frac{u\log d}d\exp\{K_2(1+u)\}.                     \tag{D7}
```

Here and below constants such as $K_2$ depend only on the fixed weight and the absolute constants in (D2).

For $h\le\sqrt d$, the integral argument of (21) gives

```math
R_h=e^{h\mathcal H(p)}(1+O(h\log d/d)).
```

Indeed each ratio $I_l/I_{l-1}$ with $m-h<l\le m$ lies between $e^{-\mathcal H(p)}((1-1/l)^l/l)^{1/l}$ and $e^{-\mathcal H(p)}$. For $r\le 2m\log d$, expanding logarithms in (28) gives $0\le1-\eta_h\le K h^2\log d/d$ throughout this range of $h$. Apply (D2) and sum the exponential series with the indicated polynomial factors in $h$. For $r>2m\log d$, $u\le1/d$, so the terms $h\ge2$ are $O_{K_1}(u^2)$ in total and $\eta_1=1$. This proves (D7) up to $\sqrt d$.

Beyond $\sqrt d$ the comparison terms have a factorial tail by $u\le c\log d$ and $R_h\le2\cdot4^h$ on the original range. For the true coefficients in that range, (D2) and (28) give

```math
K_1^h\|a_h\|\le u^h\big[K K_1(h/d)\exp(-h\log d/(8d))\big]^h
             \le u^h\big[8 K K_1/(e\log d)\big]^h.
```

We used $r/m\ge(\log d)/2$ and $h-1\ge h/2$. Choose $c$ so the resulting geometric ratio is below $1/2$. Keeping one factor $u$, the tail is $o(u d^{-N})$ for every fixed $N$. This completes (D7).

## 3. Relative phase estimates and interlacing

Only finitely many weights $K_1$ in (D7) will be needed: the exponential factors from $R_h$, (24), and powers of $h$ up to degree three can all be covered, for example, by $K_1=10^4$. In what follows $c$ is decreased a fixed finite number of times. Set $b=b_0 e^{\mathcal H}$, $w(p)=|1-2p|\sin(\pi p)$ and $\zeta=b(p)e^{-i\pi p}$. The argument of (29), applied to (D7), gives for a fixed absolute $K_3$ and $\epsilon=d^{-1}(\log d)e^{K_3(1+u)}$

```math
\begin{aligned}
 Z_r&=e^{-u\zeta}+E_1,\qquad
 (m/2)(Z_{r+2}-Z_r)=u\zeta e^{-u\zeta}+E_2,\\
 |E_\nu|&\le u\epsilon,\qquad
 |\operatorname{Im}E_\nu|\le u\epsilon\, w(p),\qquad
 |Z'_r|\le u(\log d)e^{K_3(1+u)} .
 \end{aligned}                                             \tag{D8}
```

For clarity, the second estimate for $E_\nu$ comes from multiplying each coefficient difference by $\sin(h\pi p)$. At even $h$ this sine is bounded by $2h w(p)$. At odd $h$ the polynomial factor vanishes at $1/2$, so (24) gives the missing factor $|1-2p|$, and $|\sin(h\pi p)|\le h\sin(\pi p)$. The additional multiplier $-h+h^2/(2m)$ in the scaled difference produces an error with the same bounds from the $h^2/(2m)$ term, by summing $\sum K_1^h\|a_h\|\le u e^{K_3(1+u)}$ after increasing $K_3$. The derivative assertion uses (21) on the finite original series.

The contour error in (19) still satisfies $E_r=o(u d^{-N})$ for every fixed $N$. Indeed the two negative coefficients of $m\log d$ in the proof of (20) are unchanged. Reducing $r$ by $O(m\log\log d)$ from $m\log d$ costs at most $\exp(O(d\log\log d))$ in each normalized term, since $M_i/(m-1)$ is bounded below by a positive absolute constant.

Since $|b|\le4$, both $e^{u\zeta}$ and $e^{-u\zeta}$ have modulus at most $e^{4u}$ and imaginary part bounded by $4u w(p)e^{4u}$. The elementary inequality

```math
|\operatorname{Im}(x y)|\le
        |x|\,|\operatorname{Im} y|+|y|\,|\operatorname{Im} x|
```

therefore preserves the factor $w(p)$ in (D8) after division by the leading exponential, with new constants in the exponential bound. Choose $c>0$ small enough that $(1+u)^4 e^{12u}\epsilon\le d^{-2/3}$ for all sufficiently large $d$, and $4c<1/4$. Then $|Z_r|\ge e^{-4u}/2\ge d^{-1/4}/2$. The continuous argument fixed to be zero at $p=0$ is

```math
\theta_r=u b(p)\sin(\pi p)+\operatorname{Im}\log(1+E_1 e^{u\zeta}).
```

With $\phi_r=\pi mp+\theta_r$, equations (D8) give

```math
\begin{aligned}
 \theta_r&=u b(p)\sin(\pi p)+O(u d^{-1/2} w(p)),\\
 \phi_r'&=\pi m+O(u d^{1/3}),\\
 \theta_{r+2}-\theta_r&=-2u b(p)\sin(\pi p)/m+
                           O(u d^{-1/2}w(p)/m).
 \end{aligned}                                             \tag{D9}
```

In the second line use $\theta_r'=\operatorname{Im}(Z'_r/Z_r)$. For the last line, divide the second expression in (D8) by $Z_r$: subtracting $u\zeta$ leaves $(E_2-u\zeta E_1)/Z_r$. The preceding bounds and the identity for the imaginary part of a reciprocal control this by $O(u d^{-2/3})$ in modulus and $O(u d^{-2/3}w(p))$ in imaginary part. Take the logarithm of $1+(Z_{r+2}-Z_r)/Z_r$ near 1. For small $z$, $\operatorname{Im}\log(1+z)=\operatorname{Im} z+O(|z|\,|\operatorname{Im}z|)$. The arguments agree at 0, so there is no branch ambiguity.

The phase now increases strictly from 0 to $m\pi$, with derivative $\pi m(1+o(1))$. Alternating signs at the half-integer phases, the two endpoint zeros, and the degree bound of (2) give simplicity as in §8 of the large-genus proof, since the contour error divided by $|Z_r|$ is still $o(u d^{-N})$ for each fixed $N$. Thus (31) holds. For $x_k=k/m\ne1/2$, $w(x_k)\ge2/m^2$. Apply the mean value theorem to (D9) at $x_k$ and the corresponding root to obtain the first estimate of (B2). In particular $|p_k(r)-x_k|=O(u w(x_k)/m)$. This is $o(w(x_k))$, which suffices to replace $b(p_k(r))\sin(\pi p_k(r))$ by its grid value with relative error $o(1)$, by the Lipschitz and uniform continuity estimates following (31). The third line of (D9) now gives the second estimate of (B2) by the same mean value argument. Central roots are fixed by symmetry (3).

Finally, take $C=1-\log c$ in (D1), so that for sufficiently large $d$ both the parent and the child $d'=d+1,\ m'=m+1,\ r'=r+1$ satisfy the condition used to prove (D7). For $r\le2m\log d$ the change in $\log u$ is $O((\log d)/d)$, and hence the change in $u$ is $O((\log d)^2/d)$. For larger $r$ both values are $O(1/d)$. The change in $b$ is $O(1/d)$, and $u d^{-1/2}=o(1)$. The first line of (D9) therefore gives the phase comparison (32), with error $o(\sin(\pi p))$ uniformly up to the endpoints. At the parent roots $p,1-p\ge1/(2m)$ by the displacement estimate. The distance to the two bounding child phases is at least $\pi/(4m)$ for large $d$, dominating the errors in (31). This proves strict interlacing. The signs in (B2) and convergence as $r\to\infty$ give the remaining assertions. $\square$
