# What the zeros determine about the target

We use the notation and fixed-target conventions of [HIGH-GENUS.md](HIGH-GENUS.md). In particular $m=d-1,\ f_j=\#\{i:\mu_i=j\},\ r=d+\ell(\mu)-2+2g$, and $p=1/(1-t)$. The profile is an unordered multiset of positive cycle lengths. We give two inverse results. The first uses fixed degree and no uniform contour bound. The second describes the limiting distribution when length grows linearly in degree.

## 1. Exact coincidences at fixed degree

**Theorem I.** For each $d\ge4$ there is an integer $g_0(d)$ such that for any two profiles $\mu,\nu$ of $d$ and any two genera $g,g'\ge g_0(d)$, the full multisets of zeros of $H_{g,\mu}$ and $H_{g',\nu}$ are equal if and only if $g=g'$ and one of the following holds:

* $\mu=\nu$.
* For some positive integers $k,s$ with $ks=d-1$, the two profiles in either order are

```math
(1,k^s),\qquad (k+1,k^{s-1}).                     \tag{I1}
```

The pairs (I1) are the equalities explained by [EP, Proposition on removing a fixed point](https://github.com/ipitchford/deformed-monotone-hurwitz-root-motion/blob/fdbe9348013bd2e5a39bd92eae231a0519650d6c/manuscript.tex). They have proportional polynomials at **every** common genus. The new assertion is necessity, including identification of the genus when it is not given. The exclusion of $d=2,3$ is necessary: in those degrees the zeros do not distinguish genera.

### 1.1. The first occurrence of a cycle count

Recall the residue polynomial $S_h(p)$ in (6) and (8) of [HIGH-GENUS.md](HIGH-GENUS.md), for $0\le h\le\lfloor m/2\rfloor$. It depends on the profile only through $f_1,\ldots,f_h$, as already in [EP, short-cycle theorem]. Formula (8) shows further that $f_h$, $h\ge1$, enters linearly with a coefficient independent of the other cycle counts: a selected subset using a cycle of length $h$ must be that cycle alone, with $i=v=0$. We have the exact endpoint identity

```math
S_h(0)=[z^h](1+z)^{d-2}
                              \prod_{b\ge1}(1-(-z)^b)^{f_b}.              \tag{I2}
```

In particular the coefficient of $f_h$ at $p=0$ is $(-1)^{h-1}$.

For a proof of (I2), put $j=m-h,\ L=j+1+v,\ q=|E|+i=h-v$ in (8). At $p=0$, $U_y$ vanishes on nonempty sets from the box of content zero. Its convolution inverse is therefore the unit. The modified weight at $y=1/j$ has a zero at content 1; only the one-column diagram survives in $U'_y$. Its weight, including $1/q!$ but before the character sign, equals

```math
\frac1{q!}\prod_{b=1}^{q}\frac{b}{j+b}\frac{L+b-1}{L+b}
                        =\frac{j!}{(j+q)!}\frac{L}{L+q}.
```

This also holds at $q=0$. The character sign on $\rho$ cancels the sign already in (8). Using $D_v=\binom{j+v}{v}$, $L+q=d$ and $j+q=d-1-v$, the prefactor becomes $\binom{d-1}{v}$. The remaining factors are $(-1)^i$ and the sign of $\sigma_E$. Summing in $v,i,E$ gives (I2).

### 1.2. Comparing polynomials up to scale

Put

```math
F_{r,\mu}(p)=\frac{d!}{2m^r}[z^r]C(B_0;z,p),\qquad
       A_j(p)=\frac{\prod_{i=0}^j(jp-i)}{j\,j!},\qquad q_h=1-h/m .
```

Only in this section $F_{r,\mu}$ is a polynomial without the beta normalization of (19). By (2) it is a nonzero multiple of $p^d H_{g,\mu}((p-1)/p)$ at the lengths under consideration. For fixed $d$ and $1\le h<m/2$ the simple poles of (6) give, in coefficient norm,

```math
F_{r,\mu}
            =A_m+\sum_{j=1}^h q_j^r A_{m-j} S_j^\mu+o_d(q_h^r)
                                         \quad(r\to\infty).                \tag{I3}
```

Indeed one may stop the coefficient contour strictly between the two adjacent pole radii. The contour works uniformly for the finitely many profiles at fixed $d$. Polynomial coefficient bounds follow also by interpolation at $d+1$ fixed real points. The expansion applies by linearity to a fixed convex combination of profiles with the same admissible $r$.

If $1\le h<m/2$ and $T$ is any nonzero polynomial of degree at most $h$, then $A_m$ and $A_{m-h}T$ are linearly independent. The point $p=1/(m-h)$ is a zero only of the latter, since $1<m/(m-h)<2$. Compare two expansions at the **same** $r$, allowing convex combinations, whose coefficients agree up to $h-1$ and differ at $S_h$. Their alternating product in the exterior square of the degree-$\le d$ polynomial space has leading term

```math
q_h^r\, A_m\wedge (A_{m-h}\Delta S_h),
```

which is nonzero by this independence. Equivalently one may take a nonzero two-by-two coefficient minor of these leading polynomials. Thus the two polynomials cannot be proportional for arbitrarily large common $r$.

### 1.3. Recovering the length and genus

It suffices to analyze any sequence of equal zero multisets with both genera tending to infinity. By finiteness, pass to fixed profiles and order them so their lengths $r_1\le r_2$ are in that order throughout. For large genera the degrees are $d-1$ by Theorem A, so equal root multisets imply proportionality. Set $\Delta=r_2-r_1$. Use (I3) at $h=1$ for the two lengths and (9) for $S_1$. Divide the alternating product by $q_1^{r_1}$. By independence of $A_m$ and $A_{m-1}(1-2p)$ we must have

```math
(d-2+f^{(1)}_1)-(d-2+f^{(2)}_1)((m-1)/m)^\Delta\longrightarrow0.
```

An unbounded $\Delta$ along a subsequence is impossible. Pass to a constant difference and the limit is an equality. Since $m$ and $m-1$ are coprime and $m-1\le d-2+f_1\le2m$, $m\ge3$ gives only these possibilities:

```math
\begin{array}{c|c}
 \Delta& (f^{(1)}_1,f^{(2)}_1)\\ \hline
 0&\text{equal}\\
 1&(0,1)\ \text{or}\ (d-2,d).
 \end{array}                                                               \tag{I4}
```

Indeed for $\Delta>0$, $m^\Delta$ divides $d-2+f^{(2)}_1$.

First let $\Delta=0$. All counts $f_h$ for $h<m/2$ agree by taking a first difference and applying (I2)–(I3). The remaining parts have lengths at least $\lceil m/2\rceil$, and there are at most two of them because $3\lceil m/2\rceil>d$ for $d\ge4$. Their total mass is known and their count has known parity since the two lengths $r_1,r_2$ coincide. This determines the count, with empty remainder distinguished by its mass. A pair of parts is determined too, since its sum is at most $d\le2\lceil m/2\rceil+1$. Hence the profiles coincide and the common length forces equality of genera.

Now let $\Delta=1$. If $f^{(2)}_1=d$, the other profile is $(2,1^{d-2})$ and the genus is the same, giving (I1). In the remaining case the second profile is $(1,\lambda)$, all parts of $\lambda$ at least 2, of sum $m$. The last transposition involving the distinguished singleton gives exactly

```math
F_{r_2,(1,\lambda)}
                =\sum_{i=1}^{\ell(\lambda)}\frac{\lambda_i}{m}
                       F_{r_1,\lambda+e_i}.                                \tag{I5}
```

Here the fixed-target join has $\lambda_i$ choices, and the extra factor $1/m$ comes from normalization. Equivalently this is [EP, fixed-point identity] after restoring the product of cycle lengths.

If the parts are all equal, the right side is a single profile at length $r_1$; the common-length argument proves (I1) and genus equality. Otherwise put $h=\min_i\lambda_i$, so $h<m/2$. No child in (I5) has a shorter part. If the first profile has one, its smallest part gives a difference in (I2)–(I3). If it has none, the coefficient at $h$ detects the average number of parts of length $h$ on the right:

```math
f_h(\lambda)-\frac{h f_h(\lambda)}{m}.
```

This is not an integer, since $0<h f_h(\lambda)<m$. At $p=0$, (I2) therefore distinguishes the right side of (I5) from any such single profile. Equation (I3) contradicts proportionality. This rules out every other case of (I4). Conversely, (I5) proves the equal-root statement for all pairs (I1), completing Theorem I. $\square$

## 2. The limiting distribution at linear length

Let $d\to\infty$, retaining the coordinates $p=(1-t)^{-1}$. Normalize the counting measure of the $d-2$ interior roots to total mass one. Write

```math
\lambda_d=r/(d-1),\qquad \alpha_{j,d}=f_j/d,\qquad
    \mathcal P=\{\alpha_j\ge0:\ \sum_{j\ge1}j\alpha_j\le1\}.
```

The inequality allows a positive fraction of the letters to lie on cycles whose lengths tend to infinity. The space $\mathcal P$ is given the coordinatewise topology.

**Theorem J.** For an absolute $\lambda_*>0$, suppose

```math
\lambda_d\longrightarrow\lambda\in[\lambda_*,\infty),
               \qquad \alpha_{j,d}\longrightarrow\alpha_j\quad(j\ge1),      \tag{J1}
```

where $\lambda$ is finite. The normalized root measures converge to a distribution with continuously differentiable distribution function $V_{\lambda,\alpha}$ and strictly positive density on $[0,1]$. It is real analytic in the interior. Write $p_0=0,\ p_m=1$ and order the interior roots $p_1,\ldots,p_{m-1}$. Then

```math
\max_{0\le k<m}
         \left|m(p_{k+1}-p_k)-\frac1{V_{\lambda,\alpha}'(p_k)}\right|
                                                        \longrightarrow0.    \tag{J2}
```

The limiting distribution determines $\lambda$ and **all** the $\alpha_j$ uniquely. In particular, if the $\lambda_d$'s stay in a fixed compact subinterval of $[\lambda_*,\infty)$, convergence of the root measures is equivalent to convergence of $\lambda_d$ and every cycle frequency. It also determines the limiting genus per letter,

```math
\frac{\lambda-1-\sum_j\alpha_j}{2}.
```

Only frequencies of fixed lengths are asserted recoverable. If instead $\lambda_d\to\infty$, the limiting measure in $p$ is uniform for every sequence of profiles, by Theorem H.

The proof supplies a convergent series and a triangular inversion. It uses [Theorem H](LINEAR-WINDOW.md), in particular its estimates and those of [§§4–6 of the diagonal argument](POWER-WINDOW.md). All constants below are uniform for fixed compact intervals of $\lambda$ in the stated range unless stated otherwise.

### 2.1. Polynomial coefficients of the limiting phase

Use $\eta_h$ from (G14) and the coefficients $g_h$ of (G16). For a fixed $h\ge1$ define a polynomial by removing the beta ratios:

```math
\widehat g_h(p)=[z^h]\log\left(
                  \sum_{i=0}^h\eta_i\,\frac{S_i(p)}{d^i}z^i\right).
```

Its degree in $p$ is at most $h$, and it has parity $(-1)^h$ under $p\mapsto1-p$, by (6). We will show there are polynomials $a_h(p;\lambda,\alpha)$ of degree at most $h$ in $p$, depending on $\alpha_1,\ldots,\alpha_h$ only, such that under (J1)

```math
\begin{aligned}
   d^{h-1}\widehat g_h(p)&\longrightarrow a_h(p;\lambda,\alpha)
                                  &&\text{coefficientwise},\\
   d^{h-1}g_h(p)&\longrightarrow a_h(p;\lambda,\alpha)
                                  &&\text{in }C^1\text{ on compact interior intervals}.
 \end{aligned}                                                              \tag{J3}
```

There is an absolute $K$ with

```math
\|a_h\|_{[0,1]}+\|a_h'\|_{[0,1]}
                          \le K^h(1+\lambda)^{h-1}.                         \tag{J4}
```

The coefficient of $\alpha_h$ in $a_h(0;\lambda,\alpha)$ is $(-1)^{h-1}$, and this dependence is affine, with the other terms involving only the lower frequencies and $\lambda$.

To verify the first assertion, use (8) at each fixed $i\le h$. The number of ways to select $e_b$ labelled cycles of length $b$ is $\prod_b\binom{f_b}{e_b}$. After setting $f_b=d\alpha_{b,d}$ and $r=(d-1)\lambda_d$, the resulting expression for $d^{h-1}\widehat g_h$ has a convergent Laurent expansion in $1/d$ with a finite principal part, polynomial coefficients in $p,\alpha_{1,d},\ldots,\alpha_{h,d},\lambda_d$, and local uniform convergence in these parameters. Indeed the scalar weights and the finite-dimensional products in (8) are rational in $d,p$, the factorial ratio is a falling factorial of fixed length, and

```math
\eta_i=\exp\Big((d-1)\lambda_d
        [\log(1-i/(d-1))-i\log(1-1/(d-1))]\Big)
```

is analytic at $1/d=0$. Taking the formal logarithm through degree $h$ requires only finitely many operations.

The negative powers in that Laurent expansion vanish identically. To see this, omit the beta logarithm from (G13). The same estimates (G15)–(G16), at scale $d/(1+\lambda_d)$ as in §5 of [LINEAR-WINDOW.md](LINEAR-WINDOW.md), give the bound (J4) for $d^{h-1}\widehat g_h$ with $\lambda_d$ in place of $\lambda$. These algebraic estimates allow arbitrary real $r=(d-1)\lambda$ for fixed positive $\lambda$, independently of admissible word lengths. For any rational vector of the first $h$ frequencies in the interior $\sum_{j=1}^h j\alpha_j<1,\ \alpha_j>0$, take $d$ along multiples of their denominators and put all remaining letters on one cycle of length $>h$. Boundedness on these sequences forces each coefficient in the principal part to vanish on a dense set of parameters and therefore identically. The constant term is the desired $a_h$, and (J4) follows. The top-frequency assertion follows from (I2) since $\eta_h\to1$ and no lower index uses $f_h$. In particular

```math
a_1=(1+\alpha_1)(1-2p).                           \tag{J5}
```

For the second assertion of (J3), on every compact subinterval of $0<p<1$ the last line of $\mathcal A$ in (G13), the beta difference, has Taylor coefficients of total degree $k\ge2$ in $N,V$ bounded by $K_0^k d^{-k}$, with the same bound for the derivative in $p$. The degree-one coefficient is $O(d^{-2})$. Here $K_0$ may depend on the subinterval. In fact uniformly for $|s-d|\le d/3$ on such a subinterval,

```math
|\beta''(s)|+|\partial_p\beta''(s)|=O(d^{-2}).
```

Use the displayed expression for $\beta''$ in §4.1 of [POWER-WINDOW.md](POWER-WINDOW.md). In the series for $\psi'(1+x)$ and $\psi''(1+x)$, replacing the sums by integrals gives $x^{-1}+O(d^{-2})$ and $-x^{-2}+O(d^{-3})$ respectively for $x=sp,s(1-p),s$. The errors follow by integrating the absolute derivative of each summand as a function of its summation index. The leading terms cancel in $\beta''$ and its derivative. Integrate twice, using the zero values at $N+V=0,1$, then apply Cauchy's inequalities. The claimed coefficient bounds follow.

For fixed $h$, take the difference of the two connected expansions in (G18)–(G19), with and without this beta term. At least one changed interaction occurs. Its weight and its $p$-derivative have the additional factor $O(1/d)$ compared with the majorant in (G15), after increasing the fixed constant there. Telescoping the products as in (G16) gives

```math
|g_h-\widehat g_h|+
                   |\partial_p(g_h-\widehat g_h)|=O_h(d^{-h})
```

on the compact subinterval, proving (J3).

### 2.2. The density and spacings

The distribution function in Theorem J is

```math
V_{\lambda,\alpha}(p)=p+
    \frac1\pi\sum_{h\ge1}(-1)^{h+1}
             e^{h(\mathcal H(p)-\lambda)}
                    a_h(p;\lambda,\alpha)\sin(h\pi p).                     \tag{J6}
```

Take $\lambda_*$ sufficiently large compared with the bounds of Theorem H and with all absolute constants in (J4). On increasing it if necessary, the geometric ratio $K(1+\lambda)e^{-\lambda}$ is as small as needed for the bounds below. The series converges uniformly on $[0,1]$ together with its first derivative, by (J4) and boundedness of $\sin(\pi p)\mathcal H'(p)$ in the interior, with limit zero at the endpoints. The function is real analytic in the open interval: for a polynomial $P_h$ of degree at most $h$, interpolation at $0,1/h,\ldots,1$ gives

```math
\max_{|p|\le2}|P_h(p)|\le(6e)^h\max_{[0,1]}|P_h|.
```

Indeed bound each numerator by $3^h$ and sum the reciprocal denominators $h^h/(j!(h-j)!)$. This elementary inequality, the holomorphic extension of the entropy at any interior point, and the sine bound on small complex disks give local uniform convergence of holomorphic series. The same real bounds give $1/2\le V'\le3/2$ by a sufficiently large $\lambda_*$, and the endpoint values are 0 and 1.

For the actual phases in (H22), we have

```math
\phi_r/(\pi m)\longrightarrow V_{\lambda,\alpha}
                                      \quad\text{in } C^1[0,1].             \tag{J7}
```

To see this, $u/d\to e^{-\lambda}$ and $R_1\to e^{\mathcal H}$ uniformly by (21). The convergence of $R_1$ is also $C^1$ on compact interior intervals: in the proof of (H24) the digamma difference tends uniformly to $\log(p/(1-p))$ by integrating the preceding estimate of $\psi'$, and the contributions of $sp\psi'(1+sp)$ and $s(1-p)\psi'(1+s(1-p))$ cancel to order $o(1)$. For a fixed $h$, (J3) now gives convergence of the normalized $h$-th term and its derivative on such intervals. The uniform derivative bound in (G16) gives uniform convergence of $d^{h-1}g_h$ up to the endpoints by equicontinuity. In derivatives, $\partial_p g_h$ occurs multiplied by $\sin(h\pi p)$. The derivative of $\log R_1$ occurs with the same factor, which by the proof of (H24) leaves a bound tending uniformly to zero at either endpoint, of order $O_h(x(1+|\log x|))$ with $x=\min(p,1-p)$. This proves uniform derivative convergence of each fixed normalized term including the endpoints. Finally (G16), (H24) bound the entire tail and its derivative by a geometric sum times a fixed polynomial in $h$, uniformly for all large $d$. Since $H_*\to\infty$, this gives (J7).

The root phases differ from $k\pi$ by $O(e^{-c_2d})$, also allowing the exact endpoints. Hence the distribution function of the $m-1$ interior roots differs from $\phi_r/(\pi m)$ by $O(1/m)$, by monotonicity between consecutive roots. This proves the convergence of measures. Applying the mean value theorem to each adjacent phase gap and using the positive lower derivative bound gives (J2), by uniform continuity of $V'$.

### 2.3. Separating the frequencies

First the distribution function determines the entire sequence of polynomials

```math
B_h(p)=e^{-h\lambda}a_h(p;\lambda,\alpha).         \tag{J8}
```

Suppose two parameter pairs gave the same function, and write $\Delta B_h$ for their polynomial differences. Form

```math
F(p,z)=\sum_{h\ge1}(-1)^{h+1}\Delta B_h(p)\,z^h
                                           \frac{\sin(h\pi p)}{\pi p}.
```

This is holomorphic for $|p|<1/4,\ |z|<2$, using the polynomial estimate in §2.2, (J4), and a sufficiently large choice of $\lambda_*$. The quotient at 0 has its removable value $h$. By (J6), $F(p,e^{\mathcal H(p)})=0$ for small positive $p$. A holomorphic germ at $(0,1)$ vanishing on this curve is identically zero. Indeed

```math
e^{\mathcal H(p)}-1=p(\log(1/p)+1+o(1)).
```

If the first nonzero homogeneous part in $p,z-1$ had degree $N$, take its largest exponent $j$ of $z-1$ with nonzero coefficient. After substitution and division by $p^N\log(1/p)^j$, that coefficient survives alone. The higher degree tail is $O((p\log(1/p))^{N+1})$ before division, a contradiction. Thus $F$ vanishes on the connected bidisk. The Taylor coefficients in $z$ imply $\Delta B_h=0$ for all $h$. This separation is the reason for retaining the entropy term even at the edge.

It remains to separate $\lambda$ from the unknown singleton frequency in $B_1$. Put $a=\alpha_1,\ c=\alpha_2$. We need just two evaluations:

```math
\begin{aligned}
 a_2(0)&=-\tfrac12(1+a)-c-\tfrac\lambda2(1+a)^2,\\
 a_2(1/2)&=\tfrac14+\tfrac a2+\tfrac{a^2}2+\tfrac c2 .
 \end{aligned}                                                             \tag{J9}
```

For the first, use (I2), $S_1(0)=d-2+f_1$, and
$S_2(0)=\binom{d-2+f_1}{2}-f_2$. The defining formula is

```math
d\,\widehat g_2=\big(\eta_2 S_2-S_1^2/2\big)/d,
                 \qquad \eta_2=1-\lambda_d/d+O(d^{-2}).
```

For the second evaluation $S_1(1/2)=0$. The exact expression

```math
S_2(1/2)=
 \frac{(d-1)\{2 f_2(d-2)+(d-3)(d-4)+2 f_1(d+f_1-5)\}}
                         {4(d-4)(d-2)}
```

is also the third pole from [EP, third residue](https://github.com/ipitchford/deformed-monotone-hurwitz-root-motion/blob/fdbe9348013bd2e5a39bd92eae231a0519650d6c/third-residue.tex) after transforming $p$. For a direct check in (8) the row terms $v=2,1,0$, respectively, are

```math
\begin{aligned}
 & (d^2-1)/8,\\
 &-d(d-1)/4+(d-1)(f_1-1)/(4(d-2)),\\
 &(d^2-1)/8+\frac{(d-1)f_1}{4(d-2)}
        +\frac{(d-1)\binom{f_1}{2}}{(d-2)(d-4)}
        +\frac{(d-1) f_2}{2(d-4)} .
 \end{aligned}
```

In the last line $R'_y(0)=1/2$. For the size-two group, $U$ at the identity and transposition is $R_y(0)(R_y(1)\pm R_y(-1))/2$, and likewise for the modified weight. This gives the four contributions according as $i=2$, $i=1$, two ordinary singletons or one ordinary two-cycle. Summing and dividing by $d$ gives the second limit in (J9).

Now $b=B_1(0)=e^{-\lambda}(1+a)>0$. By (J9),

```math
\frac{2(B_2(0)+2B_2(1/2))}{b^2}-\log b
          =\frac{a+2a^2}{(1+a)^2}-\log(1+a).                              \tag{J10}
```

The derivative of the right side is $a(1-a)/(1+a)^3$, so it is strictly increasing on $[0,1]$, including uniqueness at the endpoints. We recover $a$, then $\lambda=\log((1+a)/b)$. Successively recover each $\alpha_h$, $h\ge2$, from $e^{h\lambda}B_h(0)=a_h(0)$ by the nonzero triangular coefficient in §2.1. This proves injectivity.

For the last equivalence in Theorem J, any sequence with $\lambda_d$ in a fixed compact subinterval has subsequences on which $\lambda_d$ and all fixed cycle frequencies converge, by a diagonal subsequence argument. The limits belong to $\mathcal P$. If the measures converge, any two such subsequences have the same parameters by injectivity, hence the whole sequence of parameters converges. Conversely (J7) proves convergence for every such parameter limit. Finally $\sum_{j>K}f_j/d\le1/(K+1)$ uniformly. Thus $\ell(\mu)/d\to\sum_j\alpha_j$, which gives the stated formula for $g/d$. This completes Theorem J. $\square$
