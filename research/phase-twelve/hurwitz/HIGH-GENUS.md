# A uniform large-genus range for the zeros of deformed monotone Hurwitz polynomials

## 1. Results

Use the fixed-target convention of [the planar proof](PROOF.md), now with any genus $g\ge0$. Thus a permutation with $n$ cycles of positive lengths $\mu_i$ on $d=\sum\mu_i$ letters is factored transitively into

```math
r=d+n-2+2g
```

monotone transpositions. Write $H_{g,\mu}(t)$ for the enumerator by the number of distinct larger letters, divided by $\prod_i\mu_i$. Put

```math
m=d-1,\qquad p=\frac1{1-t},\qquad f=\#\{i:\mu_i=1\}.
```

On the negative $t$-axis, $p$ increases from 0 to 1. The limiting grid $p=k/m$ corresponds to $t=-(m-k)/k$.

**Theorem A.** Let $d\ge4$. For every profile, if $r\ge m(\log d+256)$, then $H_{g,\mu}$ has a simple zero at 0 and $m-1$ simple negative zeros. Number the latter by increasing $p$, and write $p_k(r)$ for their coordinates. For $1\le k<m$, put $x_k=k/m$ and $w(x)=|1-2x|\sin(\pi x)$. Then

```math
|p_k(r)-x_k|\le \frac{w(x_k)}{10m}.
 \tag{A1}
```

The central point, when present, is fixed. If $x_k<1/2$, then

```math
p_k(r)<p_k(r+2)<x_k .
```

If $x_k>1/2$, both inequalities reverse. In both cases the roots converge to $x_k$. Under the common sufficient condition

```math
r\ge d\big(\log(d+1)+256\big)
 \tag{A2}
```

the negative zeros of $H_{g,\mu}$ strictly interlace those of every $H_{g,\mu+e_i}$. The two polynomials share only their zero at 0.

**Theorem B.** For each fixed real $A$, all the conclusions on simple roots, strict interlacing, monotone direction and limits hold for sufficiently large $d$, uniformly over all profiles and

```math
r\ge m(\log d-A).
 \tag{B1}
```

The smaller intervals (A1) are not asserted in this range. Put

```math
u=d(1-1/m)^r,\qquad
 \mathcal H(x)=-x\log x-(1-x)\log(1-x),\qquad
 b(x)=(1+f/d)(1-2x)e^{\mathcal H(x)}
```

with $0\log0=0$. Uniformly over the same range and all noncentral $k$,

```math
\begin{aligned}
 p_k(r)-x_k
   &=-\frac{u\,b(x_k)\sin(\pi x_k)}{\pi m}(1+o(1)),\\
 p_k(r+2)-p_k(r)
   &=\frac{2u\,b(x_k)\sin(\pi x_k)}{\pi m^2}(1+o(1)).
 \end{aligned}\tag{B2}
```

Here the errors are relative, including for the roots next to the endpoints and the center. The coordinates in (B2) use the actual $d,f,r$, with no convergence assumption on the profiles.

These results concern [CDM, Conjectures 3.13–3.15]. At fixed $d$, eventual real-rootedness and interlacing follow from [ALR], and the next coefficient and eventual directions were obtained in [D] and [EP]. See [the fixed-profile argument](https://github.com/1337isnot1337/solved-conjectures/blob/a0449daf99d36cea693938af2ee2c0aa8c20ac06/research/2026-11-21-combinatorics-coulter-moskovsky/ASYMPTOTIC.md) and [the scope discussion](https://github.com/1337isnot1337/solved-conjectures/issues/193). In particular [EP, Theorem 4.4] gives the sufficient bound $200d^2\log(20d)$ for the root locations and movement. The proof here concerns joint growth. At $r=m(\log d+c)$ with bounded $c$, $u$ is of order one, so keeping a fixed number of poles need not give a vanishing relative error. We sum the near poles to an exponential and estimate the rest on two circles. No all-genus assertion for arbitrary degree is made.

**Corollary C (sharp threshold for accuracy in grid spacings).** Let $\varepsilon>0$ be fixed. Let $R_d(\varepsilon)$ be the least nonnegative integer $R$ such that, for every profile of size $d$ and every genus with $r\ge R$, the roots are as in Theorem A in number and simplicity and $\max_k m|p_k(r)-x_k|\le\varepsilon$. Define

```math
\Lambda=\frac1\pi\max_{0\le x\le1} e^{\mathcal H(x)}|1-2x|\sin(\pi x).
```

Then

```math
R_d(\varepsilon)=m\big(\log d+\log(2\Lambda/\varepsilon)+o(1)\big).
 \tag{C}
```

The threshold concerns accuracy of all roots at once. It does not give a necessary condition for real-rootedness alone.

**Proof from Theorem B.** For each fixed $c$, uniformly over profiles and $r\ge m(\log d+c)$, (B2) gives

```math
\max_k m|p_k(r)-x_k|=\Lambda(1+f/d)u(1+o(1)).
```

The discrete maximum tends to the continuous one by uniform continuity, and $\Lambda>0$. The supremum over profiles and admissible lengths in this range is therefore at most $2\Lambda e^{-c}(1+o(1))$. The identity profile has $f=d$, and for large $d$ an admissible $r$ within 2 above the bound, since its minimal length is $2d-2$ and lengths increase in steps of two. For this choice $u=e^{-c}(1+o(1))$, giving the matching lower bound. Apply the two bounds with $c=\log(2\Lambda/\varepsilon)\pm\delta$ for each fixed $\delta>0$. This proves (C). $\square$

## 2. Connected series and characters

For a set $B$ of the labelled target cycles, let $|B|$ denote its total number of letters and $\ell(B)$ its cycle count. Let $\sigma_B$ denote the restricted permutation up to increasing relabelling. For functions on sets of cycles use the commutative convolution

```math
(F*G)(B)=\sum_{T\subseteq B}F(T)G(B\setminus T).
```

Its unit $1_*$ is supported at the empty set. Exponentials of functions vanishing on the empty set, and logarithms and inverses of functions taking value 1 there, are finite under this convolution.

For $q=|B|$, take the coefficient of $\sigma_B$ in the following group algebra product:

```math
U(B;z,p)=[\sigma_B]\prod_{b=1}^q\frac{p-zJ_b}{1-zJ_b},
 \qquad J_b=\sum_{c<b}(c\,b).
 \tag{1}
```

A factor expands as $p+(p-1)\sum_{l\ge1}(zJ_b)^l$. Each orbit of a word is a union of target cycles, and the monotone merge of words on disjoint letter sets is unique. The factors $p$ for unused letters multiply across orbits too. Thus $C=\log_* U$ counts transitive words and, for the full cycle set $B_0$,

```math
[z^r]C(B_0;z,p)=p^d\Big(\prod_i\mu_i\Big)H_{g,\mu}((p-1)/p).
 \tag{2}
```

A transitive word has the stated parity of $r$. For $d\ge2$ its polynomial in $p$ has factors $p,1-p$ and degree at most $d$. Also

```math
C(B_0;z,1-p)=(-1)^d C(B_0;z,p).
 \tag{3}
```

Here is a direct check of (3). Remove the last transposition as in the planar proof, allowing a transitive cut at genus $g-1$ and every split of genus between disconnected pieces. The length lower bound and parity on each orbit justify these alternatives. For $d=2$ the only word is a repetition of the unique transposition, with factor $p(p-1)$. For $d>2$ the two disconnected terms isolating a singleton cut piece combine with the $t-1$ correction into a factor $t+1$ on a word of size $d-1$. In the $p$ normalization this contributes the odd factor $2p-1$. If the distinguished length is 1, none of these three terms occur. All other terms have either one shorter word of the same size or two shorter words of sizes at least 2 summing to $d$. Induction on length gives (3). This is the symmetry of [CDM, Proposition 3.9].

For a partition $\lambda\vdash q$, let $f^\lambda$ be the dimension and $\chi^\lambda$ the character of the corresponding irreducible of $S_q$. The content of a box is column minus row. We use

```math
U(B;z,p)=\sum_{\lambda\vdash q}
 \frac{f^\lambda}{q!}\chi^\lambda(\sigma_B)
 \prod_{c\in\lambda}\frac{p-cz}{1-cz}.
 \tag{4}
```

The product runs over boxes with multiplicity. The same identity holds for products of ratios of scalar affine functions of the $J_b$, with the corresponding change of weights in (4). The character ingredients and their derivations are in §9. In particular $|\chi^\lambda|\le f^\lambda$, $\sum_\lambda(f^\lambda)^2=q!$.

## 3. The near poles and their cancellation

For $1\le j\le m$ put

```math
\begin{aligned}
 A_j(p)&=\frac{(jp)(jp-1)\cdots(jp-j)}{j\,j!}
       =(-1)^j B_j(p)\sin(\pi jp),\\
 B_j(p)&=\frac{j+1}{\pi j}\int_0^1 [t^p(1-t)^{1-p}]^jdt .
 \end{aligned}
 \tag{5}
```

The equality follows from Euler's beta integral and reflection formula, including the endpoints by continuity. The first expression is the contribution of the first $j+1$ boxes of a row to (4) after multiplication by $1-jz$ and evaluation at $z=1/j$.

For $0\le h\le\lfloor m/2\rfloor$ set $j=m-h$. There is at most one box of content $j$ in any product over a partition of the cycles. Indeed two such boxes, even in different diagrams, would require at least $2j+2>d$ letters. Define $S_h$ by

```math
d!\left[(1-jz)C(B_0;z,p)\right]_{z=1/j}=A_j(p)S_h(p).
 \tag{6}
```

Every summand that contributes has a row of length at least $j+1$. Thus $S_h$ is polynomial of degree at most $h$ and (3) gives $S_h(1-p)=(-1)^hS_h(p)$. This defines (6) also where $A_j=0$. In particular $S_0=1$.

### 3.1. An exact formula

Fix the surplus $v\ge0$ of the active first row, of length $L=j+1+v$. Use a temporary variable $y$. Let $U_y$ denote (1) with $z=y$. Define $U_y'$ by using instead the weight

```math
R'_y(X)=\frac{p+(1-X)y}{1+(1-X)y}
          \frac{1+(v+1-X)y}{1+(v+2-X)y}
 \tag{7}
```

on each $J_b$. A prime on $U_y'$ or $R'_y$ is a name for the modified weight, not a derivative. For $E\subseteq B_0$ and an additional disjoint permutation $\rho\in S_i$, write

```math
Q_{E,\rho}(y)=\sum_{T\subseteq E} U'_y(\sigma_T\oplus\rho)\,
                                      U_y^{*-1}(E\setminus T).
```

Only instances with $|E|+i+v=h$ are needed. In these instances all factors are regular at $y=1/j$. Set $D_v=\prod_{l=1}^v(1+j(1-p)/l)$. We have

```math
S_h(p)=
 \sum_{\substack{v+i+e=h\\v,i,e\ge0}}
 \frac{d!}{L!}\,D_v\,\frac{(-1)^i}{i!}
   \sum_{|E|=e}\ \sum_{\rho\in S_i}\operatorname{sgn}(\rho)\,Q_{E,\rho}(1/j).
 \tag{8}
```

To prove (8), pick the unique component of a log term with the active row. For a log term with $b+1$ blocks, the weight of the other $b$ blocks is $(-1)^b b!$, exactly the convolution inverse on their union. For the active diagram $(L,\lambda)$, $|\lambda|=w$, the dimension formula in §9 gives

```math
\frac{f^{(L,\lambda)}}{(L+w)!}
 =\frac{f^\lambda}{L!\,w!}\prod_{c\in\lambda}\frac{L-c}{L+1-c}.
```

The tail contents are shifted down by 1, so their weights together with this last product are precisely (7) at $y=1/j$. The first row supplies $A_j D_v$. By the character expansion in §9, the tail character is summed over target subsets $T$ of size $w-i$ with the extra permutation $\rho$, sign and factor $(-1)^i/i!$. Summing over $\lambda$ now gives $U'_y$ by (4). All partitions of $w$ occur because $w\le h\le j<L$. The remaining cycles in the active block are the complement of $E$, and they have size $L+i$. This proves (8).

For $h=1$, the three contributions, indexed by $v,i,e$ equal to 1 respectively, give

```math
S_1=1+j(1-p)-(jp+1)+ f(jp+1-dp)=(j+f)(1-2p).
 \tag{9}
```

This is the second term from [D, EP] in these coordinates.

### 3.2. Orders of vanishing

Let $C_y=\log_* U_y$, $C'_y=\log_* U_y'$. On expanding $Q_{E,\rho}$ into partitions of the cycles of $E$ and $\rho$, a block meeting $\rho$ has weight $C'_y$, and a block containing only ordinary cycles of $E$ has weight $C'_y-C_y$. This follows by multiplying $\exp_* C'_y$ by $\exp_*(-C_y)$, where the second factor can use only ordinary cycles.

For a block on $q$ letters with $b$ cycles, both connected series vanish to order at least $q+b-2$ in $y$, and their difference to order at least $q+b-1$. Indeed the coefficient of $X^l$ in (7) agrees with that in $(p-Xy)/(1-Xy)$ through order $y^l$. For $l=0$ the common constant is $p$. For $l\ge1$, expansion of the first quotient gives leading term $(p-1)y^l$, and the second quotient equals $1-y/(1+(v+2-X)y)$. The minimum length of a transitive word gives the asserted orders, including the contribution of all unused letters.

In particular $Q_{E,\rho}=O(y^{\ell(E)})$. A stronger estimate follows by separating ordinary singleton blocks consisting of one fixed point. Put

```math
\delta_v(y)=R'_y(0)-p,\qquad
 Q_{E,\rho}(y)=\sum_{J\subseteq\mathrm{Fix}(E)}
       \delta_v(y)^{\#J} Q^\circ_{E\setminus J,\rho}(y),
 \tag{10}
```

where $Q^\circ$ forbids such singleton blocks and $\mathrm{Fix}(E)$ denotes the cycles of length 1 in $E$. If $E'$ has $b$ cycles on $e'$ letters then

```math
\operatorname{ord}_0 Q^\circ_{E',\rho}\ \ge\ b+e'/2 .
 \tag{11}
```

An ordinary block in this expansion has $q\ge2$ and contributes at least $q+b_{\rm block}-1\ge q/2+b_{\rm block}$. A block meeting $\rho$ has at least one extra letter and one extra cycle, giving at least the number of ordinary letters plus ordinary cycles in that block. This proves (11).

## 4. Uniform bounds and the leading part of $S_h$

Throughout, $\|P\|$ is the supremum for $0\le p\le1$. For $1\le h\le\lfloor m/2\rfloor$ we claim

```math
\frac{\|S_h\|}{d^h}\le e^{20h},
 \qquad
 \frac{\|S_h\|}{d^h}\le C_0^h
 \left(\frac1{\lfloor h/2\rfloor!}+(h/d)^{h/4}\right)
 \tag{12}
```

with absolute $C_0$. For each fixed $h$, uniformly over $p$ and the profile,

```math
\frac{S_h(p)}{d^h}
 =\frac{[(1+f/d)(1-2p)]^h}{h!}+o(1).
 \tag{13}
```

We give the details because bounds on separate absolute character contributions would lose powers of $d$. In (8),

```math
\frac{d!}{L!}\le d^{h-v},\qquad
 D_v\le d^v/v!.
```

For each $E$, the sum over $\rho$ of the absolute values of $U'_y(\sigma_T\oplus\rho)$ is at most the group algebra $\ell^1$-norm of the product of weights. All those targets are distinct. In particular this bound incurs no factor $i!$.

On $|y|\le1/(8h)$, the norm of the product of modified weights on at most $h$ letters is at most $3^h$. Indeed $\|J_b\|_1=b-1$. In (7) the first quotient has norm at most $(9/8)/(7/8)$, and the second at most $(5/4)/(5/8)$, using geometric series for the denominators. Also the absolute value of $U_y^{*-1}$ on $q\le h$ letters is at most

```math
\prod_{\ell=0}^{q-1}(1-\ell |y|)^{-1}\le 2^q .
```

To see this, expand $\exp_*(-C_y)$, drop signs, and bound each word by $|y|$ to its length. The orbit partition is determined by that word and the merge is unique. The product on the right counts all monotone words with no target restriction. Consequently

```math
\sum_\rho |Q_{E,\rho}(y)|\le12^h,\qquad
 \sum_\rho |Q^\circ_{E,\rho}(y)|\le60^h.
 \tag{14}
```

For the second bound use inclusion-exclusion in (10), replacing $\delta_v$ by $-\delta_v$, and $|\delta_v|\le4$.

A separate bound holds at $y=1/j$ without a restriction that $h/j$ be small. Here the two factors in (7) are $(jp+1-X)/(j+1-X)$ and $(L-X)/(L+1-X)$. Their constant terms have modulus at most one, and the coefficients of $X^l$, $l>0$, have moduli at most $(j+1)^{-l}$ and $(L+1)^{-l}$, respectively. Thus the norm of the modified product is at most

```math
\prod_{\ell=0}^{h-1}(1-\ell/h)^{-2}\le e^{2h}
```

since $j\ge h$. The inverse has bound $e^h$ by the same word estimate. Hence $\sum_\rho|Q_{E,\rho}(1/j)|\le(2e^3)^h$. If $h>m/16$, use at most $2^d$ subsets and $\sum_{v,i}1/(v!i!)\le e^2$ in (8). This gives the first bound of (12) since $d\le16h$. It also gives the second after enlarging $C_0$.

Suppose $h\le m/16$. The bounds in (14) at $1/j$ now gain factors

```math
(8h/j)^{\ell(E)},\qquad (8h/j)^{\ell(E)+|E|/2}
 \tag{15}
```

respectively by §3.2. Indeed choose constant phases on the summands so that their sum at $1/j$ is the sum of absolute values, divide by the common power of $y$, and apply the maximum modulus principle. Round the order up when needed. For fixed $v,i$ the sum of the first factor over allowed subsets is at most

```math
(1+8h/j)^d\le e^{12h}.
```

Here $d/j\le 3/2$, since $h\ge1,\ m\ge16$. Together with $12^h e^2$ this proves the first bound.

For the finer estimate separate $t$ fixed points in (10), leaving $b$ ordinary cycles on $e'$ letters. The number of choices is at most $d^t d^b/(t!\,b!)$. Direct substitution gives

```math
\delta_v(1/j)=\frac{(jp+1)L}{(j+1)(L+1)}-p,\qquad
 |\delta_v(1/j)|\le 2/j .
```

Use the second estimate of (14) with (15), and sum $(8dh/j)^b/b!$ over $b$. This yields

```math
\frac{\|S_h\|}{d^h}
 \le C_1^h \sum_{v+i+t+e'=h}
       \frac{(h/d)^{e'/2}}{v!\,i!\,t!}
 \tag{16}
```

for an absolute constant $C_1$. The terms with $e'\ge h/2$ have at least the power $(h/d)^{h/4}$. For $e'<h/2$ sum the three factorial denominators to $3^{h-e'}/(h-e')!$. These two bounds imply the second assertion of (12).

Finally fix $h$. By (16) only $e'=0$ can contribute to (13) at order one. In these terms

```math
\begin{aligned}
 Q^\circ_{\varnothing,\rho}(1/j)&=\mathbf1_{\rho=\mathrm{id}}p^i+O_h(d^{-1}),\\
 d\delta_v(1/j)&=1-2p+O_h(d^{-1}),\\
 d!/(L!\,d^{h-v})&=1+O_h(d^{-1}),\qquad
 D_v/d^v=(1-p)^v/v!+O_h(d^{-1}).
 \end{aligned}
```

The first line follows by evaluating the finitely many weights (7) at $y=0$ and using their uniform regularity there. The number of choices of fixed points is $\binom ft$, with $\binom ft/d^t=(f/d)^t/t!+O_h(1/d)$. The resulting multinomial expansion has base $(1-p)-p+(f/d)(1-2p)$, proving (13).

## 5. The remaining poles

Define

```math
J=\lceil m/2\rceil,\quad T=\lceil m/3\rceil,\quad
 M_1=J-\tfrac12,\quad M_2=T-\tfrac12 .
```

Thus $d/8\le M_2\le M_1\le m/2$. On all cycle subsets let $\widetilde U$ be (4) restricted to diagrams with $|c|<T$ for every box. It is regular throughout $|z|\le1/M_2$. Write $\widetilde C=\log_*\widetilde U$. We will prove

```math
\sup_{|z|=1/M_2}|\widetilde C(B_0)|\le e^{26d},\qquad
 \sup_{|z|=1/M_1}|C(B_0)-\widetilde C(B_0)|\le e^{26d}/T!.
 \tag{17}
```

First, for $M=M_1,M_2$, every full product of weights in (4) is bounded by $e^{6d}$ on $|z|=1/M$. For $|c|\le M/2$ the factor has modulus at most one by

```math
|1-cz|^2-|p-cz|^2=(1-p)(1+p-2\operatorname{Re}(cz)).
```

For $|c|>M/2$ its modulus is at most $1+M/|M-|c||$. A content $c$ of multiplicity $a$ forces a rectangle with $a(a+|c|)$ boxes. Thus the multiplicity is at most $d/(|c|+1)\le16$. Any half-integer distance $l-1/2$, $l\ge1$, occurs at most 64 times, counting both signs and both sides of $M$. In increasing order of these distances the $i$-th bound is at most $1+64d/i$, since $M\le d/2$ and $l-1/2\ge i/128$. The entire product is bounded by $(65d)^d/d!\le(65e)^d<e^{6d}$. Since $|\chi^\lambda|\le f^\lambda$, both $U,\widetilde U$ satisfy this same bound, uniformly on each subset.

Each omitted diagram has a first row or column of length at least $T+1$. For first row length $L$, the dimension ratio in §3.1 yields $f^{(L,\lambda)}\le\binom qL f^\lambda$. Column lengths obey the same bound by conjugation of diagrams (also derived in §9). Hence the sum of $(f^\lambda)^2/q!$ over omitted diagrams of size $q$ is bounded by

```math
2\sum_{L\ge T+1}\binom qL/L!\le 2^{q+1}/T!.
```

In particular $|U-\widetilde U|\le e^{7d}/T!$ at $M_1$.

We must control the logarithm without losing this factorial. Let $C_{\le T}$ be $C$ on sets with at most $T$ letters and zero elsewhere. It agrees there with the corresponding truncation of $\widetilde C$. Put $W=\exp_* C_{\le T}$. On either circle

```math
|W^{*-1}(B)|\le e^{4d}.
 \tag{18}
```

Indeed expand $\exp_*(-C_{\le T})$ over partitions of the cycles into blocks of sizes at most $T$ in letters. These blocks can be packed in at most six labelled bags, each holding at most $T$ letters. In a packing using the fewest bags, the sizes of every two sum to at least $T+1$. Thus if the bag count is $a\ge2$, then $a(T+1)\le2d$ and $a\le6$. Overcount by summing over at most $6^d$ assignments of cycles to bags. Within a bag of size $q\le T$, the absolute sum over block partitions is bounded by the unrestricted word sum

```math
\prod_{\ell=0}^{q-1}(1-\ell/M)^{-1}\le(2e)^q,
```

because $M\ge q-1/2$. The word argument of §4 applies since this series converges absolutely. Multiplication over bags proves (18).

Use $D=U*W^{*-1}-1_*$ and $\widetilde D=\widetilde U*W^{*-1}-1_*$. These are supported on sets of sizes greater than $T$, so their third convolution powers vanish, as $3(T+1)>d$. Each convolution on one subset involves at most $2^d$ terms. The bounds just proved give $|D|,|\widetilde D|\le e^{12d}$ and at $M_1$, $|D-\widetilde D|\le e^{12d}/T!$. At the full set, the identity

```math
C=C_{\le T}+D-D^{*2}/2
```

and its counterpart for $\widetilde C$ give (17), including the difference by factoring $D^{*2}-\widetilde D^{*2}$.

Now extract the coefficient of $\widetilde C$ at radius $1/M_2$ and enlarge the small coefficient contour for $C-\widetilde C$ to radius $1/M_1$. Only the poles $\pm1/j$, $J\le j\le m$, are crossed, all at most simple. The pole pair contributes twice $j^r A_j S_{m-j}/d!$, since $[z^l]C$ vanishes for $l\not\equiv r\bmod2$. We obtain

```math
\begin{aligned}
 F_r(p)&=\frac{(-1)^m d!}{2m^r B_m(p)}[z^r]C(B_0)
     =\operatorname{Im}\big(e^{i\pi mp} Z_r(p)\big)+E_r(p),\\
 Z_r(p)&=\sum_{0\le h\le\lfloor m/2\rfloor}
      c_h(p)e^{-i\pi hp},\\
 c_h(p)&=(-1)^h(1-h/m)^r S_h(p)\frac{B_{m-h}(p)}{B_m(p)},\\
 |E_r(p)|&\le e^{31d}\left[d^d (M_2/m)^r+d^{d-T}(M_1/m)^r\right].
 \end{aligned}\tag{19}
```

Here $E_r$ is real. For the last estimate we used $d!\le d^d$, $1/T!\le e^{2d}d^{-T}$, and $B_m(p)\ge 2^{-m}/(\pi m)$ by integrating $\min(t,1-t)^m$ in (5).

Two consequences will be used:

```math
\begin{array}{ll}
 |E_r|\le u e^{-20d},& r\ge m(\log d+256),\\
 |E_r|=o(u d^{-N}),& r\ge m(\log d-A)
 \quad\text{for every fixed }A,N .
 \end{array}\tag{20}
```

Indeed after dividing by $u=d(1-1/m)^r$ the ratios in the powers become

```math
M_2/(m-1)\le (1+3/(2(m-1)))/3\le7/12,\qquad
 M_1/(m-1)\le (1+1/(m-1))/2\le3/4 .
```

At $r=m\log d$, the exponents of $d$ in the two resulting terms, excluding the common $e^{31d}$, are bounded respectively by

```math
(1-\log3)m+9/4,\qquad (2/3-\log2)m+3/2 .
```

Both linear coefficients are negative. Reducing the threshold by $Am$ costs at most an exponential in $d$ for fixed $A$, proving the second line. For the first, use $2e^{31d}d^{9/4}(3/4)^{256m}\le e^{-20d}$, since $m\ge3d/4$ and $d\ge4$.

## 6. Amplitudes and the explicit bound

Write $I_l(p)=\int_0^1 [t^p(1-t)^{1-p}]^l\,dt$, $R_h=B_{m-h}/B_m$. Then

```math
1\le R_h\le 2\cdot4^h,\qquad
 R_h=e^{h\mathcal H(p)}+o(1)\quad (h\ \text{fixed}),
 \qquad
 |\partial_p\log R_h|=O(h\log d).
 \tag{21}
```

For the first two statements, $I_l/I_{l-1}$ is nondecreasing by Cauchy–Schwarz, at least $I_1\ge1/4$, and lies between $I_l^{1/l}$ and the maximum $e^{-\mathcal H(p)}$ of the integrand before taking the $l$-th power. For $l\ge2$ integrate over $(1-1/l)p+[0,1/l]$. There the unpowered integrand is at least $(1-1/l)e^{-\mathcal H(p)}$. The resulting lower bound gives uniform convergence of the ratios. The prefactors in $B_l$ have ratio in $[1,2]$ tending to 1 for fixed $h$.

For the derivative, with $\psi=\Gamma'/\Gamma$, the beta integral gives

```math
\partial_p\log I_l=l\{\psi(1+lp)-\psi(1+l(1-p))\}.
```

Use $\psi'(1+x)=\sum_{k\ge1}(x+k)^{-2}\le2/(1+x)$ for $x\ge0$. Differentiating the last display in real $l\in[m-h,m]$ gives a bound $O(\log d)$ by integration of this inequality for the difference of the $\psi$'s, and a bound of 4 for the two terms from the inner derivatives. This proves (21). The beta, reflection and logarithmic derivative identities used here and in (5) are [DLMF, 5.12.1, 5.5.3, 5.15.1].

Use (9) to write

```math
c_0=1,\qquad c_1=-u b_d(p),\qquad
 b_d(p)=\frac{m-1+f}{d}(1-2p)R_1(p),\qquad
 \tfrac12\le\frac{b_d(p)}{1-2p}\le16.
 \tag{22}
```

At the midpoint the quotient means its continuous extension. By (12), (21) and $1-h/m\le(1-1/m)^h$,

```math
\|c_h\|\le e^{23h}u^h,\qquad
 |c_h(p)\sin(h\pi p)|\le e^{27h}u^h w(p)\quad(h\ge1).
 \tag{23}
```

For the second inequality, if $h$ is even, use

```math
|\sin(h\pi p)|\le h\sin(\pi p)|\cos(\pi p)|\le 2h w(p).
```

For odd $h$, $S_h(1/2)=0$ and $|\sin(h\pi p)|\le h\sin(\pi p)$. For every polynomial $P$ of degree at most $h$, Lagrange interpolation at $a/h,\ 0\le a\le h$, gives

```math
\|P'\|\le h\sum_{a=0}^h\frac{h^h}{a!(h-a)!}\|P\|
       \le h(2e)^h\|P\|
 \tag{24}
```

since each differentiated numerator product is bounded by $h$ on $[0,1]$. Apply this to $S_h$ before multiplying by $R_h$. These estimates give (23), with room to spare.

Assume the hypothesis of Theorem A. Then $u\le e^{-256}$. Set $\Delta Z=Z_{r+2}-Z_r$, $\kappa=2/m-1/m^2$. The multiplier in $\Delta Z$ at index $h$ is $-2h/m+h^2/m^2$. Summing (23) as geometric series, with $2h\le e^{2h}$ for the differences, gives

```math
\begin{aligned}
 |Z_r-1|&\le e^{24}u,&
 |\operatorname{Im}Z_r-u b_d\sin(\pi p)|&\le e^{60}u^2 w(p),\\
 |\Delta Z|&\le e^{26}u/m,&
 |\operatorname{Im}\Delta Z+\kappa u b_d\sin(\pi p)|&\le e^{62}u^2 w(p)/m.
 \end{aligned}\tag{25}
```

For the noncentral grids $w_k=w(x_k)\ge2/m^2$, since $|1-2x_k|\ge1/m$ and $\sin(\pi x_k)\ge2/m$. On the closed interval

```math
I_k=[x_k-w_k/(10m),\,x_k+w_k/(10m)]
```

we have $4w_k/5\le w(p)\le6w_k/5$ by the Lipschitz bound 6. In particular each interval stays on one side of $1/2$, and (20) gives $|E_r|\le10^{-3}u w(p)/m$ there. The intervals are disjoint and interior to $(0,1)$.

At the two ends of $I_k$, $|\sin(\pi mp)|\ge w_k/5$. The sign of $F_r$ from (19), (25) is that of this sine, since $\operatorname{Re} Z_r\ge 9/10$ and $|\operatorname{Im} Z_r|\le17u w(p)$. At $x_k$ the sign of $F_r$ is $(-1)^k\operatorname{sgn}(1-2x_k)$ by (22), (25). Hence there is a root on the asserted side. For the central grid point, present when $m$ is even, (3) forces a root there. Together with 0 and 1 these give $d$ distinct roots of the polynomial in (2), whose degree is at most $d$. They are all simple and there are no others. In particular (2) has a simple root at $p=0$, so the degree in $t$ is $d-1$. The point $p=1$ gives its simple root at $t=0$.

At a noncentral root $p=p_k(r)$, (19), (25) imply $|\sin(\pi mp)|\le40u w(p)$. This also gives convergence to the grid as $r$ increases. The cosine at that root has sign $(-1)^k$ and modulus at least $9/10$. Evaluate $F_{r+2}-F_r$ there. Its principal term is

```math
-\cos(\pi mp)\,\kappa u b_d(p)\sin(\pi p)
```

of modulus at least $0.45u w(p)/m$. All other terms together have modulus at most

```math
\big(40e^{26}u+e^{62}u+0.002\big)u w(p)/m.
```

Consequently $F_{r+2}$ has opposite signs at $p_k(r)$ and $x_k$. Its unique root between them proves strict monotone movement.

Finally, for a child profile the parameters become $d+1,m+1,r+1$. Condition (A2) allows the preceding argument for both profiles. The grid point $k/m$ lies between $k/(m+1)$ and $(k+1)/(m+1)$. For each adjacent pair the sum of their interval half-widths divided by the gap is at most

```math
\frac{\pi}{10}\left(\frac{m+1}{m}+\frac{m}{m+1}\right)<1.
```

For the left gap use $w(x)\le\pi x$, for the right gap $w(x)\le\pi(1-x)$. This proves the asserted strict interlacing and completes Theorem A.

## 7. Summing the entire near-pole range

Assume (B1) with fixed $A$, so $0<u\le e^A$. We will prove, uniformly on $[0,1]$,

```math
\begin{aligned}
 Z_*&=\exp\{-u b(p)e^{-i\pi p}\},\\
 Z_r&=Z_*+o(u),\\
 \frac m2\Delta Z&=u b(p)e^{-i\pi p} Z_*+o(u),\\
 |Z_r'|&=O_A(u\log d).
 \end{aligned}\tag{26}
```

In both lines with error $o(u)$, the imaginary part of the error is $o(u w(p))$. Such a bound means a uniform inequality with right side $\epsilon_d u w(p)$, $\epsilon_d\to0$, including exact vanishing where $w=0$. These stronger bounds will distinguish motion on the two sides of the center even when $u$ is arbitrarily small.

Separate the coefficients as $c_h=a_h R_h$, and introduce comparison functions

```math
\begin{aligned}
 a_h&=(-1)^h(1-h/m)^r S_h,\qquad
 \bar a_h=\frac{[-u(1+f/d)(1-2p)]^h}{h!},\\
 \bar R_h&=e^{h\mathcal H(p)},\qquad
 \bar c_h=\bar a_h\bar R_h .
 \end{aligned}
```

For $h>\lfloor m/2\rfloor$ extend by $a_h=0,\ R_h=\bar R_h$. For each fixed $K>1$,

```math
\sum_{h\ge1}K^h \left(
   \|a_h-\bar a_h\|
    +\|\bar a_h\|\|R_h-\bar R_h\|\right)=o(u).
 \tag{27}
```

For fixed $h$ in the original range, $(1-h/m)^r=u^h d^{-h}\eta_h$, where

```math
\eta_h=\left(\frac{1-h/m}{(1-1/m)^h}\right)^r
 \le \exp\left(-\frac{r h(h-1)}{2m^2}\right).
 \tag{28}
```

This follows by expanding the logarithms and keeping the quadratic term. For $r\le2m\log d$, $\eta_h=1+O_h(\log d/d)$. For larger $r$, $u\le1/d$, making both $a_h,\bar a_h$ of order $o(u)$ for each fixed $h\ge2$. Also $\eta_1=1$ identically. Now apply (13), (21) to deduce (27) for a fixed finite sum.

For the tails, the comparison terms after division by $u$ are bounded by a constant to the $h$-th power divided by $h!$, using $R_h\le2\cdot4^h$. By (12) and (28), $\|a_h\|/u$ for $h\ge2$ is bounded by

```math
C_A^h\left(\frac1{\lfloor h/2\rfloor!}
 +\left[(h/d)^{1/4}
       \exp\{- (\log d-A)(h-1)/(2m)\}\right]^h\right).
```

For large $d$ the bracket is at most $(h/d)^{1/4}\exp(-h\log d/(8d))\le C(\log d)^{-1/4}$ by maximization over $h/d\ge0$. Thus even with weight $K^h$ this last contribution is bounded by a summable geometric tail for sufficiently large $d$. This proves (27). In particular multiplying the summands by any fixed polynomial in $h$ does not change the conclusion, by increasing $K$.

Now

```math
c_h-\bar c_h=(a_h-\bar a_h)R_h+\bar a_h(R_h-\bar R_h).
```

Each polynomial factor in parentheses or preceding a ratio difference has degree at most $h$ and parity $(-1)^h$ about $1/2$. The same even and odd sine estimates used for (23), with (24) applied to these polynomial factors, give

```math
\sum_{h\ge1}|c_h-\bar c_h|=o(u),\qquad
 \sum_{h\ge1}|(c_h-\bar c_h)\sin(h\pi p)|=o(u w(p)).
 \tag{29}
```

In each estimate one may insert $h$ or $h^2$ in the summand. Also (27) gives $\sum_{h\ge1} K^h\|a_h\|=O_{K,A}(u)$, so (21), (24) applied to the finite original series give the derivative bound in (26). This step only differentiates the actual amplitudes. In particular no derivative bound for the entropy at 0 or 1 is used.

Summing the comparison series gives $Z_*$. For $m\Delta Z/2$, the multiplier of the original $h$-th term is $-h+h^2/(2m)$. The $h^2/(2m)$ part has absolute sum $O_A(u/m)$, with imaginary contribution $O_A(u w(p)/m)$ by the same sine estimates. For the other part use (29) and sum $-h\bar c_h e^{-i\pi hp}$. This proves (26).

## 8. Phase, motions and interlacing

The modulus of $Z_*$ is bounded below by $\exp(-4e^A)$ and above by $\exp(4e^A)$. For sufficiently large $d$ there is therefore a specific continuous argument of $Z_r$ given by

```math
\theta_r(p)=u b(p)\sin(\pi p)+\operatorname{Im}\log(Z_r/Z_*),
 \qquad \phi_r(p)=\pi mp+\theta_r(p),
```

using the logarithm near 1. By (26),

```math
\begin{aligned}
 \theta_r(p)&=u b(p)\sin(\pi p)+o(u w(p)),\\
 \phi_r'(p)&=\pi m+O_A(u\log d),\\
 \theta_{r+2}(p)-\theta_r(p)
 &=-2u b(p)\sin(\pi p)/m+o(u w(p)/m).
 \end{aligned}\tag{30}
```

Indeed $|\operatorname{Im}Z_*|=O_A(u w(p))$, so dividing the error in $Z_r$ by $Z_*$ preserves the imaginary bound. For a complex $\epsilon$ near zero,
$\operatorname{Im}\log(1+\epsilon)=\operatorname{Im}\epsilon+O(|\epsilon|\,|\operatorname{Im}\epsilon|)$.
The derivative of the continuous argument is $\operatorname{Im}(Z'_r/Z_r)$. To obtain the third line divide the difference formula in (26) by $Z_r$. The quotient $Z_*/Z_r=1+o(u)$ has imaginary part $o(u w(p))$, and $\operatorname{Im}(b(p)e^{-i\pi p})=O(w(p))$. Thus

```math
\frac m2\frac{\Delta Z}{Z_r}
 =u b(p)e^{-i\pi p}+o(u)
```

with imaginary error $o(u w(p))$. Take the logarithm of $1+\Delta Z/Z_r$. Its imaginary part is the difference of the specified arguments because they agree modulo $2\pi$ and the continuous difference is zero at $p=0$. This proves (30).

In particular the phase increases strictly from 0 to $m\pi$. At the $m$ points $\phi_r(p)=(k+1/2)\pi$, $0\le k<m$, (19), (20) have alternating signs, since $|Z_r|$ is bounded below by a positive constant depending only on $A$. The $m-1$ intervening roots and the endpoints give $d$ distinct roots of (2), again proving simplicity. At these roots

```math
\phi_r(p_k(r))=k\pi+o(u d^{-N})
 \quad\text{for each fixed }N
 \tag{31}
```

by (19), (20) and their location between the half-integer phases. At $x_k=1/2$, the phase is exactly $k\pi$ and (3) gives the central root.

For noncentral $k$ we have $w_k\ge2/m^2$ and

```math
w_k\le |b(x_k)\sin(\pi x_k)|\le4w_k.
```

Subtract $\phi_r(x_k)$ from (31) and apply the mean value theorem with (30). This yields the first line of (B2), in particular $|p_k(r)-x_k|=O_A(u w_k/m)$. The signed function $(1-2p)\sin(\pi p)$ is Lipschitz and $e^{\mathcal H(p)}$ is uniformly continuous and at least 1. It follows that

```math
b(p_k(r))\sin(\pi p_k(r))=b(x_k)\sin(\pi x_k)(1+o(1))
```

uniformly on noncentral grids. Compare $\phi_{r+2}$ at $p_k(r)$ and $p_k(r+2)$ by (30), (31). The mean value theorem gives the second line of (B2). The signs give strict monotonicity from the claimed side. For each such sufficiently large $d$, convergence as $r\to\infty$ also follows from Theorem A.

For the child profile put $m'=m+1,\ d'=d+1,\ r'=r+1,\ f'\in\{f,f-1\}$, using primes in this paragraph as labels. The child satisfies (B1) with $A+1$ for large $d$. Its parameter $u'=d'(1-1/m')^{r'}$ satisfies

```math
|u'-u|=O_A(\log d/d).
```

For $r\le2m\log d$ this follows by subtracting logarithms and using the mean value theorem on $\log(1-1/m)$. For larger $r$, both terms are $O(1/d)$ by the exponential bound. Also $\sup_p|b'(p)-b(p)|=O(1/d)$, where $b'$ here denotes the child's function. By (30),

```math
\phi_{r'}^{\rm child}(p)-\phi_r(p)=\pi p+o(\sin(\pi p)).
 \tag{32}
```

The error bound holds even next to either endpoint. Indeed the leading differences carry the explicit factor $\sin(\pi p)$, and both errors in the first line of (30) are $o(\sin(\pi p))$.

At $p=p_k(r)$, both $p$ and $1-p$ are at least $1/(2m)$ for large $d$, by the displacement bound and $w_k\le\pi\min(x_k,1-x_k)$. Thus by (31), (32), the child's phase is strictly between $k\pi$ and $(k+1)\pi$ with distance at least $\pi/(4m)$ from either end for large $d$. This dominates the errors in (31) at the two corresponding child roots. Strict increase of the child phase gives the desired interlacing. This completes Theorem B.

## 9. Derivation of the character identities

We include the finite-dimensional identities used in §§2–5 to specify the normalizations, including the signs in (8). In this section $P_a$ denotes the $a$-th power sum in symmetric functions. Put $P_\nu=\prod_i P_{\nu_i}$ and $z_\nu=\prod_a a^{m_a}m_a!$ for multiplicities $m_a$ in $\nu$. A permutation of type $\nu$ has centralizer size $z_\nu$, from cycle rotations and permutations of equal-length cycles. For class functions on $S_q$ the map

```math
\operatorname{ch}(\chi)=\sum_{\nu\vdash q}\chi(\nu)P_\nu/z_\nu
```

is isometric for the group average inner product and $\langle P_\nu,P_\tau\rangle=\mathbf1_{\nu=\tau}z_\nu$. These power sums are a basis in degree $q$, for instance by triangularity in the monomial symmetric basis, since multiplying sums only merges parts when indices coincide. Set

```math
\sum_{a\ge0} h_a t^a=\exp\left(\sum_{j\ge1}P_j t^j/j\right),
 \qquad h_a=0\quad(a<0).
```

Then $h_a$ corresponds to the trivial character. Multiplication of two images corresponds to taking the sum of the two character values multiplied together over invariant subsets of the prescribed size, using one value on the subset and the other on its complement. Indeed this counts choices of equal cycles by the binomial factors in the ratios of $z_\nu$'s. For actual characters it is the character of the direct sum of tensor product spaces indexed by subsets, with the group transporting the spaces, equivalently induction from the two symmetric groups.

For $\lambda\vdash q$, pad with zeros to $N\ge\ell(\lambda)$ and put

```math
s_\lambda=\det(h_{\lambda_a-a+b})_{a,b=1}^N .
```

These are images of virtual characters by determinant expansion. We recall a proof of orthonormality. In $N$ variables let $\Delta(x)=\det(x_a^{N-b})$. The elementary Cauchy determinant identity is

```math
\det((1-x_a y_b)^{-1})
  =\Delta(x)\Delta(y)\prod_{a,b}(1-x_a y_b)^{-1}.
```

After clearing denominators the alternating polynomial on the left is divisible by both Vandermondes and has degree at most $N-1$ in each variable. The constant quotient is 1 by the lowest nonzero total degree term from the geometric series expansion. In that expansion, grouping by strictly decreasing exponents gives

```math
\det((1-x_a y_b)^{-1})
 =\sum_{\ell(\lambda)\le N}
 \det(x_a^{\lambda_b+N-b})\,\det(y_a^{\lambda_b+N-b}).
```

After dividing by $\Delta(x)$, compare the coefficient of $\prod_a y_a^{\lambda_a+N-a}$. The determinant definition above follows on the product side from the generating function of $h_a$. Therefore

```math
s_\lambda(x)=\frac{\det(x_a^{\lambda_b+N-b})}{\Delta(x)},\quad
 \sum_\lambda s_\lambda(x)s_\lambda(y)
 =\prod_{a,b}(1-x_a y_b)^{-1}
 =\sum_\nu P_\nu(x)P_\nu(y)/z_\nu.
```

In each fixed degree take $N$ at least that degree. The identity of the two kernels gives an orthonormal basis, by the square change-of-basis matrix.

The value at the identity of the corresponding virtual character is $f^\lambda$, where, with $l_a=\lambda_a+N-a$,

```math
\frac{f^\lambda}{q!}
 =[P_1^q]s_\lambda
 =\det\left(\frac1{(\lambda_a-a+b)!}\right)
 =\frac{\prod_{a<b}(l_a-l_b)}{\prod_a l_a!}>0 .
 \tag{33}
```

Use $1/k!=0$ for negative $k$. Multiplying row $a$ by $l_a!$ gives falling factorials of consecutive degrees $N-1,\ldots,0$, proving the last equality. A virtual character of norm one and positive dimension is irreducible. For completeness, unitary structures follow by finite group averaging, so representations decompose into orthogonal irreducibles. The average of conjugation on the space of maps between two representations is the projection onto the intertwining maps, with trace the character inner product. Between irreducibles this space has dimension zero or one by invariance of the kernel and image and the eigenvalue argument for endomorphisms. Thus virtual characters have integral irreducible coefficients and norm squared the sum of their squares. The basis above accounts for all irreducibles. In the regular representation the multiplicity is $f^\lambda$ by its character, giving $\sum(f^\lambda)^2=q!$, and unitarity gives $|\chi^\lambda|\le f^\lambda$.

For the ratio of dimensions on adjoining a row $L\ge\lambda_1$, (33) gives, with $w=|\lambda|$,

```math
\frac{f^{(L,\lambda)}}{(L+w)!}\frac{w!}{f^\lambda}
 =\frac{\prod_{a=1}^N(L+a-\lambda_a)}{(L+N)!}
 =\frac1{L!}\prod_{c\in\lambda}\frac{L-c}{L+1-c}.
```

The last product telescopes along each row.

Specializing the alternant to $M\ge\ell(\lambda)$ variables all equal to 1 gives

```math
s_\lambda(1^M)=
 \prod_{1\le a<b\le M}\frac{\lambda_a-a-\lambda_b+b}{b-a}
 =\frac{f^\lambda}{q!}\prod_{c\in\lambda}(M+c).
```

For the first step use variables $1,x,\ldots,x^{M-1}$ and take the Vandermonde ratio at $x\to1$. For the second use (33) with $N=M$. The group algebra identity

```math
\prod_{b=1}^q(M+J_b)=\sum_{\sigma\in S_q}M^{\ell(\sigma)}\sigma
```

follows by inserting letter $q$ as a fixed point or immediately next to a chosen smaller letter in its cycle. The $J_b$'s commute since $J_b$ is invariant under conjugation by $S_{b-1}$. The last display is central and acts on $\lambda$ by the scalar $q!s_\lambda(1^M)/f^\lambda=\prod_{c\in\lambda}(M+c)$, by taking its trace. Equality for integers $M$ gives the polynomial identity. In particular twisting by the sign character sends the contents to their negatives since it negates the transpositions. The content multiset determines the diagram. The multiplicity of 0 counts diagonal boxes, and the multiplicities at distances $\pm i$, $i>0$, count how many diagonal arms and legs have length at least $i$. The arm and leg lists are strictly decreasing and determine the diagram. The twist therefore gives the transpose and preserves the dimension.

By rescaling and taking ratios of the central products, every weight used in (1), (7) acts after multiplication over all $b$ by the corresponding product over contents. To extract a coefficient of $\sigma$, multiply by $\sigma^{-1}$, take the regular trace and divide by $q!$. The inverse has the same cycle type, giving (4).

It remains to justify the tail character expansion in (8). Substitute $P_j\mapsto P_j+(-1)^{j-1}s^j$ into $s_\lambda$. Denote the resulting function by $s_\lambda^{[s]}$. Each $h_l$ becomes $h_l+s h_{l-1}$. In the determinant, selecting the shifted term in column $b>1$ forces the shifted term in column $b-1$, to avoid repeated columns. Thus $[s^i]s_\lambda^{[s]}$ shifts exactly the first $i$ columns. These are the minors in the expansion along the first row of the determinant for $(L,\lambda)$, giving

```math
s_{(L,\lambda)}=\sum_{i\ge0}(-1)^i h_{L+i}[s^i]s_\lambda^{[s]} .
```

In the power sum expansion, the cycles assigned to the new variable carry the product of their signs. The same binomial factors as above give the class function of $[s^i]s_\lambda^{[s]}$ on a permutation $\sigma_T$ of size $w-i$ as

```math
\frac1{i!}\sum_{\rho\in S_i}\operatorname{sgn}(\rho)
                           \chi^\lambda(\sigma_T\oplus\rho).
```

Multiplication by $h_{L+i}$ sums over all such invariant $T$ in the active component. This is exactly the character evaluation used in (8).

## References

- [CDM] X. Coulter, N. Do and E. Moskovsky, [Integration on complex Grassmannians, deformed monotone Hurwitz numbers, and interlacing phenomena](https://doi.org/10.4153/S0008414X25101168), *Canadian Journal of Mathematics*. See also [§3 of the preprint](https://arxiv.org/abs/2308.04015).
- [ALR] D. Accadia, D. Lewański and G. Ruzza, [On the large genus of Hurwitz numbers](https://arxiv.org/abs/2604.12880).
- [D] OpenAI Codex and Cinna Davis, [Solved Conjectures, issue 193, eventual direction of approach](https://github.com/1337isnot1337/solved-conjectures/issues/193).
- [EP] Anonymous, [How the zeros of deformed monotone Hurwitz polynomials approach their limits](https://doi.org/10.5281/zenodo.24546686), November 2026. See [the manuscript used for comparison](https://github.com/ipitchford/deformed-monotone-hurwitz-root-motion/blob/fdbe9348013bd2e5a39bd92eae231a0519650d6c/manuscript.tex).
- [DLMF] NIST Digital Library of Mathematical Functions, [beta integral](https://dlmf.nist.gov/5.12#E1), [reflection formula](https://dlmf.nist.gov/5.5#E3), [trigamma series](https://dlmf.nist.gov/5.15#E1).
