# A linear length bound for deformed monotone Hurwitz roots

**Theorem H.** There are absolute constants $C,d_0$ such that for all $d\ge d_0$, every target profile $\mu$ of $n$ cycles on $d$ letters, and every genus $g\ge0$ with

```math
r=d+n-2+2g\ge C(d-1),                               \tag{H1}
```

the polynomial $H_{g,\mu}$ has degree $d-1$, a simple zero at zero and $d-2$ simple negative zeros. The latter strictly interlace those of $H_{g,\mu+e_i}$ for every $i$. On increasing $g$ by one each noncentral negative zero moves strictly towards its limiting grid point, from the side specified in Theorem A of [HIGH-GENUS.md](HIGH-GENUS.md); a central zero is fixed. The uniform relative-error formulas (B2) hold as $d\to\infty$ whenever $r/d\to\infty$.

There is no restriction on the number of parts or their multiplicities. This gives a sufficient genus bound linear in degree. The constant in (H1) is existential. The bounded values of $r/d$ below that constant, including fixed positive genera with growing $d$, are not covered by this argument.

The proof uses (1)–(9) of [HIGH-GENUS.md](HIGH-GENUS.md) and the diagonal estimates of [POWER-WINDOW.md](POWER-WINDOW.md). The new step is to keep the factorial saving on the coefficient contour itself. We work with the rational group algebra functions in (4). To treat a pole of arbitrary multiplicity we mark rows by their content endpoints. Removing the marked rows leads to a rational weight of the same type on a smaller alphabet. The power in a Taylor subtraction is chosen to match the induction bound at *every* pole scale.

## 1. A family of rational weights

The integer $d$ will stay fixed throughout an induction on $q\le d$. Write

```math
J=d^{9/10},\qquad b_q=\lfloor(d-q)/J\rfloor,\qquad
          \nu_q=20+50b_q,\qquad B=200 .
```

For complex $p,D,M_1,\ldots,M_b$ and signs $\epsilon_j=\pm1$, set

```math
W(X)=\frac{pD-X}{D-X}\prod_{j=1}^b\left(1-\frac1{M_j-\epsilon_j X}\right),
 \qquad P=\max(1,|p|),\qquad L=\min(|D|,|M_1|,\ldots,|M_b|).
```

The minimum includes just $|D|$ when $b=0$. For any target $\sigma$ on $q$ letters put

```math
U^W(\sigma)=\sum_{\lambda\vdash q}\frac{f^\lambda}{q!}
                    \chi^\lambda(\sigma)\prod_{c\in\lambda}W(c),
 \qquad C^W=\log_* U^W .                                                     \tag{H2}
```

The contents are taken with multiplicity, $U^W(\varnothing)=1$, and the convolution is on subsets of the labelled target cycles. The notation $C^W$ always refers to this connected series, including on smaller sets.

**Contour lemma.** For some absolute $A\ge1$ and all sufficiently large $d$, if

```math
\begin{gathered}
  1\le q\le d,\quad 0\le b\le b_q,\quad J\le L\le2d,\\
  \operatorname{dist}(Z,\mathbb Z\cap[-d,d])\ge d^{-\nu_q}
                         \quad(Z=D,M_1,\ldots,M_b),
 \end{gathered}
```

then for every target with $a$ cycles on $q$ letters

```math
|C^W(\sigma)|\le
          (A P)^q d^{1-q}(d/L)^{B q}(q/L)^{a-1}.                            \tag{H3}
```

All constants denoted by $K$ below are absolute, may increase, and are independent of $A$. We will choose $A$ only at the end of the induction. The deliberately large power $B$ enables the use of a crude bound at the innermost scale $J$. At $q=d$, $L$ a fixed positive fraction of $d$, the right hand side is $d^{-d}\exp(O(d))$ for bounded $P$.

### 1.1. Two elementary estimates

First, whenever $L\ge J$ and $b\le 2d^{1/10}$, we have for $q\le c L$, with a sufficiently small absolute $c>0$,

```math
|C^W(\sigma)|\le(KP)^q L^{1-q}(q/L)^{a-1}.                              \tag{H4}
```

Indeed on $|X|\le L/2$ the product of the last $b$ factors has modulus at most $\exp(2b/L)$, and $|W(X)|\le K P$. Cauchy bounds its Taylor coefficient of order $s$ by $KP(2/L)^s$. On $q\le cL$ letters this Taylor expansion at the Jucys–Murphy elements converges absolutely. The orbit argument of (1)–(2) gives the transitive words with these coefficients, and (G2) of [POWER-WINDOW.md](POWER-WINDOW.md) bounds their sum. This proves (H4).

We will also use (H4) for a changed weight

```math
W^\dagger(X)=W(X-l)\prod_{i=1}^l(1-1/(T_i-X)),
                 \qquad 1\le l\le d^{1/10},\qquad T_i\ge L/2,              \tag{H5}
```

where the $T_i$ are positive real. On $|X|\le L/4$ its difference from $W$ is $O(P l/L)$ by Cauchy differentiation of $W$ and the elementary product bound for the new factors. The coefficient difference at order $s$ is at most $KP(l/L)(4/L)^s$. Telescoping the product over letters in each word and using (G2) gives, after decreasing $c$,

```math
|C^{W^\dagger}|\le(KP)^q L^{1-q}(q/L)^{a-1},\qquad
 |C^{W^\dagger}-C^W|\le(KP)^q l L^{-q}(q/L)^{a-1}
                                   \quad(q\le c L).                        \tag{H6}
```

We fix $c<1/128$ so that even $4/L$ lies in the range $z\le1/(32q)$ of (G2). The extra factor $q^{-2}$ there can be dropped in (H4) and (H6).

Second, when $L\ge J,\ b\le 2d^{1/10}$ and each parameter has distance at least $d^{-100d^{1/10}}$ from the integers in $[-d,d]$, we have

```math
|C^W|\le P^q d^{6q}.                            \tag{H7}
```

Here is a check accounting for possible very small distances. In a product of diagrams of total size $q$, a given content $s$ occurs at most $q/(|s|+1)$ times as in the proof of (G3). The first factor of $W$ is bounded by $P(1+2|s|/|D-s|)$. Except for at most one integer within $1/2$ of $D$ this is at most $P d^2$. That exceptional content has multiplicity at most $2q/J$, costing $O((q/J)d^{1/10}\log d)$ more in the logarithm. For a modifier $M_j$, a content within $1/2$ of its signed parameter costs at most the same logarithmic amount. The others cost at most

```math
\sum_{s\ {\rm with\ multiplicity},\ |M_j-\epsilon_j s|\ge1/2}
                                |M_j-\epsilon_j s|^{-1}
                         \le K(q/J)(1+\log d).
```

For $|s|<J/2$ bound each term by $2/J$. For the other integers use multiplicity $2q/J$ and the harmonic sum of reciprocal distances, bounded also for nonreal parameters by ordering the distances. With all modifiers the extra cost is $o(q\log d)$. Now use the character norm bound following (4) and at most $d^q$ set partitions with logarithm coefficients at most $d^q$. This gives (H7).

In particular (H7) implies (H3) at $J\le L\le3J$ for large $d$, since $(d/L)^{Bq}\ge d^{(20-o(1))q}$ and $(q/L)^{a-1}\ge d^{-q}$. Also (H4) implies (H3) for $q\le cL,\ L\le2d$ by a sufficiently large choice of $A$.

## 2. Marking a pole without a multiplicity assumption

Fix an integer $k\ge1$. We consider the singular part caused by a weight at **positive** content $k$. The substitution $W(X)\mapsto W(-X)$ transposes diagrams and multiplies (H2) by the sign of the target, for $C^W$ as well as $U^W$, by §9 of [HIGH-GENUS.md](HIGH-GENUS.md). Consequently estimates for a single negative content follow from the positive case.

Multiply the weight of every box of content $k$ by $1+u$. Denote the modified functions by $U^{[u]},C^{[u]}$ and put

```math
D_l=[u^l]\big(U^{[u]}*(U^W)^{*-1}\big)\quad (l\ge1),\qquad
   C^{[u]}-C^W=\log_*\left(1_*+\sum_{l\ge1}D_l u^l\right).                \tag{H8}
```

These are polynomial identities on finite target sets, and $D_l$ vanishes below $l(k+1)$ letters. At $u=-1$, every diagram using this content drops out. When a coefficient contour surrounds only a singularity at this one content, $C^{[-1]}$ is regular inside it. Thus integration of $C^W$ around that contour can use the negative of the right side of (H8) at $-1$, even when several rows or several components contribute to a pole. In applying this observation we will separate the poles belonging to distinct denominator parameters.

### 2.1. Row insertion for $D_l$

We give the exact identity used for the estimate. Work on a set $I$ of ordinary target cycles with $n$ letters. Choose integers

```math
L_1\ge\cdots\ge L_l\ge k+l,\qquad
     a_i=L_i-i,\qquad A_0=\sum_i L_i\le n .
```

They represent the selected rows after being moved to the top, with their content endpoints $a_i$ held fixed. Define

```math
\begin{aligned}
 V_L&=\frac{\prod_{i<j}(a_i-a_j)}{\prod_i(a_i+l)!}
                 \prod_{i=1}^l\prod_{s=1-i}^{a_i} W(s),\\
 W_L(X)&=W(X-l)\prod_{i=1}^l\left(1-\frac1{a_i+l+1-X}\right),\\
 Q_{E,\rho}^{\,L}&=\sum_{T\subseteq E}
     U^{W_L}(\sigma_T\oplus\rho)\,(U^W)^{*-1}(E\setminus T).
 \end{aligned}                                                             \tag{H9}
```

A factor of $W_L$ at an integer parameter in the product over a diagram is evaluated by telescoping over its rows. For any positive integer $M$ the product of $1-1/(M-X)$ along a row of length $\lambda_j$ starting at content $1-j$ is

```math
\frac{M+j-1-\lambda_j}{M+j-1}.
```

This is a holomorphic extension near $M$, including the case where an individual box denominator vanishes.

For variables $x_1,\ldots,x_l$, put $p_s(x)=\sum_{i=1}^l x_i^s$ for positive or negative integers $s$. We have

```math
\begin{aligned}
D_l(I)={}&\sum_L V_L\,[x_1^{L_1}\cdots x_l^{L_l}]
       \prod_{i<j}(1-x_j/x_i)\\
 &\quad\cdot\sum_{\substack{R\subseteq I\\ |R|\ge A_0}}
       \Big(\prod_{c\in R}p_{\mu_c}(x)\Big)
       \frac1{t!}\sum_{\rho\in S_t}
          \Big(\prod_{\gamma\ {\rm cycle\ of}\ \rho}(-p_{-|\gamma|}(x))\Big)
          Q_{I\setminus R,\rho}^{\,L},\qquad t=|R|-A_0 .
\end{aligned}                                                              \tag{H10}
```

Here $|R|$ counts letters. The coefficient operator in this formula applies to both lines, including the entire sum over $R$. The letter $t$ in (H10) is a nonnegative integer, unrelated to the variable of the root polynomial.

To prove (H10), in each diagram $\nu$ choose $l$ rows reaching content $k$. Its row endpoints $\nu_j-j$ are strictly decreasing. Move the chosen endpoints to the top in their original order, leaving the others in order below them. The resulting sequence of row lengths is $(L_1,\ldots,L_l,\lambda)$ for a partition $\lambda$, with the bounds just given. Conversely, given these lengths and $\lambda$, sorting the endpoints recovers the diagram and the chosen rows, unless two endpoints coincide. In that event the alternating determinant vanishes. In the other cases, the signs of the sorting permutation in the Jacobi–Trudi determinant and its dimension specialization cancel in their product. All lengths before and after sorting are positive: the smallest endpoint in a tuple of length $N$ is at least $1-N$. The content multiset is unchanged, since the row starts are fixed and the multiset of row endpoints is unchanged.

The Vandermonde formula (33) of [HIGH-GENUS.md](HIGH-GENUS.md) applies to the possibly unsorted tuple with its sign. Dividing its normalized dimension by $f^\lambda/|\lambda|!$ gives

```math
\frac{\prod_{i<j}(a_i-a_j)}{\prod_i(a_i+l)!}
                  \prod_{i=1}^l\prod_{j=1}^{\ell(\lambda)}
                         \frac{a_i+l+j-\lambda_j}{a_i+l+j}.
```

The tail has contents shifted by $-l$. Combining with the last product gives $W_L$ precisely. There is no upper bound on $\lambda_1$ in this sum.

For completeness, with $P_s$ the power sums and $H(P;x)=\exp(\sum_{s\ge1}P_s x^s/s)$, the character determinant is

```math
s_{(L_1,\ldots,L_l,\lambda)}(P)
  =[x^L]\prod_{i<j}(1-x_j/x_i)\prod_i H(P;x_i)\,
                  s_\lambda\big((P_s-p_{-s}(x))_{s\ge1}\big).
```

Indeed the full determinant is extracted from the product of $H$'s times the alternating product over all its variables, by expansion of the Vandermonde. The factors between the first $l$ variables and every tail variable $y$ multiply $H(P;y)$ by $\prod_i(1-y/x_i)$, which is exactly the displayed substitution. In the power sum expansion the first $l$ variables receive the cycles in $R$; each contributes $p_{\mu_c}(x)$. Cycles taken from the substituted terms give the permutation $\rho$ and the indicated factors in (H10), with $1/t!$ from the class-function expansion. The total Laurent degree forces $t=|R|-A_0$. The binomial coefficients for allocating equal cycles count subsets of the labelled cycles, as in §9 of [HIGH-GENUS.md](HIGH-GENUS.md). Summing over all $\lambda$ now gives $U^{W_L}$. The convolution inverse on the ordinary complement gives $Q^L$, proving (H10).

A final consequence of (H9) is useful. In the partition expansion of $Q^L$ over ordinary cycles and cycles of $\rho$, an entirely ordinary block has weight $C^{W_L}-C^W$; one meeting a cycle of $\rho$ has weight $C^{W_L}$. This follows from $U^{W_L}=\exp_* C^{W_L}$ and multiplying by the inverse on ordinary cycles only.

## 3. Contours for the induction

Assume (H3) at all smaller sizes. We need only consider $L>3J,\ q>cL$. We keep $p$ fixed. The following separation convention allows uniform use of the induction hypothesis on the small circles around poles.

### 3.1. Separating the denominator parameters

Write $Z_0=D,\ Z_j=M_j$ for $1\le j\le b$. By moving each $Z_j$ a relative distance at most $2d^{-\nu_q-5}$, we may suppose that all the numbers

```math
Z_i/s\qquad (0\le i\le b,\quad 1\le |s|\le 2d)
```

for integer $s$ are separated from each other by at least $d^{-\nu_q-12}$ times the larger of their moduli. Moreover the new absolute value of $C^W$ can be taken at least as large as its original value. To see this, move parameters successively on circles centered at their original values. When moving $Z_i$, choose a relative radius between $d^{-\nu_q-5}$ and $2d^{-\nu_q-5}$ whose distance from each of

```math
|Z_i-(s/s') Z_j|/|Z_i|,\qquad j<i,\quad
                            1\le |s|,|s'|\le2d ,
```

using the previously fixed $Z_j$, is greater than $d^{-\nu_q-10}$. The excluded lengths total $O(d^{2+1/10}d^{-\nu_q-10})$, so this is possible. The triangle inequality gives the claimed separation for all points on the circle; the numbers belonging to a single parameter are separated already. No pole of (H2) occurs on or inside these tiny parameter circles, by the original distances if $|Z_i|\le2d$, and by size otherwise. The maximum modulus principle therefore permits the desired choice of point at each step.

In what follows $L$ refers to the new minimum. It belongs to $[(3-o(1))J,3d]$; the ratio between the right sides of (H3) before and after these moves is $1+o(1)$, uniformly, since the exponent of $L$ is $O(d)$. We obtain a factor of slack below. The new distances to integers in $[-d,d]$ are at least $d^{-\nu_q}/2$.

### 3.2. Scaling all parameters

Use a single complex variable $z$. Let $W_z$ be the weight with $D,M_j$ replaced by $D/z,M_j/z$, so $W_0(X)=p$, and set $F(z)=C^{W_z}(\sigma)$. It is rational with possible poles among $Z_i/s$, $1\le |s|\le q-1$. Choose $M_0\in[2J,5J/2]$ such that

```math
\operatorname{dist}(|Z_i|M_0/L,\mathbb Z\cap[0,2d])
                                        \ge d^{-4}\quad\text{for all } i .
```

Each slope is at least one and there are $O(d^{1+1/10})$ exclusions, so such a choice exists. The outer circle $|z|=L/M_0$ encloses $1$, with a fixed positive margin. Put

```math
R_0=B q+a-1,\qquad
                \mathcal T=(AP)^q d^{1-q}(d/L)^{B q}(q/L)^{a-1}.
```

Cauchy subtraction gives

```math
F(1)=\sum_{s=0}^{R_0-1}[z^s]F(z)
       +\frac1{2\pi i}\int_{|z|=L/M_0}\frac{F(z)}{(z-1)z^{R_0}}\,dz
       -\sum_*\frac1{2\pi i}\int_{\Gamma_*}\frac{F(z)}{(z-1)z^{R_0}}\,dz .    \tag{H11}
```

All circles are positively oriented. The sum is over distinct potential poles $z_*=Z_i/s$ inside the outer circle, with
$\Gamma_*:\ |z-z_*|=d^{-\nu_q-20}|z_*|$. They are disjoint and inside the outer circle by separation and the choice of $M_0$. They exclude 0 and 1, the latter since $|Z_i-s|\ge d^{-\nu_q}/2$ for the possible poles. The identity follows by taking the residues at 0 and 1 as well as the enclosed poles.

The Taylor sum is at most $\mathcal T/8$ for sufficiently large $A$. Indeed on $|z|=L/(K_0 d)$, with a fixed $K_0\ge 8/c$, (H4) gives

```math
|F(z)|\le(KP)^q d^{1-q}(q/d)^{a-1}.
```

Here the minimum scaled parameter is $K_0d$. Sum the Cauchy bounds for the coefficients, using $K_0d/L>2$; the factor $(K_0d/L)^{R_0}$ costs at most a fixed constant to the power $q$ times the required scale change. The outer integral is $o(\mathcal T)$ by (H7). In detail, after division by $\mathcal T$ it is bounded by

```math
K d^{7q}(M_0/d)^{B q}(M_0/q)^{a-1}=o(1),
```

since $M_0\le (5/2)d^{9/10}$, $B=200$, and $(M_0/q)^{a-1}\le d^q$ for large $d$.

### 3.3. Parameters on a small pole circle

Fix such a circle, and put $k=|s|$ for its pole and $M=L/|z|$ on the circle. After reflection of the weight if needed, the pole is at the box content $k$. We have

```math
M\ge (2-o(1))J,\qquad M\le(1+o(1))k,\qquad
          M/k\le1+2d^{-\nu_q-20}.
```

All scaled parameters have distances at least $d^{-\nu_q-22}$ from the integers of modulus at most $2d$: for a nonzero integer $s'$ use $|Z_i/z-s'|=|s'||Z_i/s'-z|/|z|$ and the separation, using the small-circle radius for its own center. These statements apply equally after reflection. Use (H9)–(H10) with $W=W_z$ in that orientation.

For every nonzero term $A_0\ge l(k+1)\ge lJ$. In particular $l\le d^{1/10}$. All sizes in $Q^L$ are at most $q-A_0$. For $W_z$ itself the induction hypothesis at these smaller sizes is valid, since $\nu_{q'}\ge\nu_q+50$ when $q'\le q-J$. For the shifted weight $W_L$, the old parameters change by signed integers of absolute value $l$; the minimum lies between $M-l$ and $M+l$ before the extra factors. The principal factor after substitution $X\mapsto X-l$ has parameter $D_z+l$ and scalar

```math
p'=(p D_z+l)/(D_z+l),
```

where $D_z$ includes any reflection. Thus $\max(1,|p'|)\le P(1+K l/M)$. The new parameters $a_i+l+1$ in (H9) are at least $k+l+1$, hence at least $M$. They are integers, but the telescoping formula in §2.1 shows holomorphy at these parameters on every diagram. To bound a connected coefficient, apply the maximum principle in each such parameter on a circle of radius $d^{-\nu_q-30}$. All the requirements in the induction hypothesis then hold at each $q'\le q-A_0$: the minimum is between $M-l-1$ and $M+l+1$, in $[J,2d]$; the distances exceed $d^{-\nu_{q'}}$, and $b+l\le b_{q'}$. The old parameters meet the distance requirement by the range $2d$ above. The same bounds follow at the integer values. For small blocks we can instead use (H6) directly, with scale $M$.

## 4. Bounding the marked terms

This section works on one of the small circles. We retain $M,k,l$ from §3.3. The tuple subscript $L$ in (H9) denotes the selected row lengths; the unsubscripted scale in these estimates is $M$. We will obtain a cost proportional to the number of selected row letters $A_0$. A cost exponential in the full size $q$ at each recursive step would not suffice.

### 4.1. The chosen rows

The first ratio in $V_L$ is at most $1/\prod_i L_i!$. For a fixed $i$, the $l-i$ factors $a_i-a_j$, $j>i$, are bounded in product by $(a_i+l)!/(a_i+i)!$. For a row of length $L_i$ each content in it has modulus at most $L_i$. The principal weight contributes a product bounded by

```math
(KP)^{L_i}\exp\{O((\nu_q+1)\log d)\}.
```

In fact if the principal parameter has modulus $>2L_i$ use the uniform bound $3P$. Otherwise apply $P(1+2L_i/|D_z-s|)$ at content $s$. Except for the nearest integer, the ordered distances are bounded below by constant multiples of $1,2,\ldots,L_i-1$, so the product costs a constant to the power $L_i$ by the factorial estimate. Use the distance from §3.3 for the nearest integer. Each modifier telescopes along the row, for either sign of its content coefficient. Its product is a quotient of two linear factors differing by $L_i$, with denominator bounded below by $d^{-\nu_q-22}$, so it costs $\exp\{O((\nu_q+1)\log d)\}$ at most. Since $l,b,\nu_q=O(d^{1/10})$, all of these last logarithmic costs are $O(d^{3/10}\log d)=o(J)$. With $L_i\ge k\ge M/2$ and $L_i!\ge(L_i/e)^{L_i}$ we obtain

```math
|V_L|\le (KP)^{A_0} M^{-A_0} e^{o(J)} .             \tag{H12}
```

### 4.2. Blocks in the tail

Consider (H10) on $n\le q$ letters with $a_*$ ordinary cycles. Take absolute values of the Laurent coefficients. The alternating product has sum of absolute coefficients at most $l!$ by the Vandermonde expansion. Each $p_{\pm s}(x)$ costs at most $l$. Thus a removed ordinary cycle costs $l$ and a cycle of the marked permutation also costs $l$. The latter weight is included below.

For a tail block of size $v$, let $a'$ be the number of ordinary cycles in it, and $i$ its number of marked letters. We sum over the permutations of those $i$ letters, with weight $l^{b'}/i!$ where $b'$ is their number of cycles. For $i=0$ we take the ordinary difference as in §2.1. These local factorials are exact after assigning the labels of the $t$ marked letters in (H10), since the factor $t!/\prod i!$ cancels $t!$. One can order the blocks and divide by the factorial of the number of blocks, separately for large and small blocks. The gains from this division will only be needed for small blocks.

Call a block large when $v>cM$, with $c$ from (H6). For each such block the bound (H3) from the induction, with §3.3, gives for a specified marked permutation a bound

```math
(AP)^v d^{-v}(d/M)^{Bv}(v/M)^{a'+b'}\;
                  Kd\,\exp(K v(l+1)/M).                                   \tag{H13}
```

This covers the ordinary difference by adding the two bounds and using $v/M>c$ to change the exponent $a'+b'-1$ to $a'+b'$. For a marked block, the sum over permutations with the local factorial and weight changes $(v/M)^{b'}$ into

```math
\frac1{i!}\sum_{\rho\in S_i}(lv/M)^{\ell(\rho)}
          =\prod_{j=1}^i\frac{lv/M+j-1}{j}
          \le \exp\{(lv/M)(1+\log d)\}.                                   \tag{H14}
```

The identity follows by inserting a new letter into a cycle or making it a singleton; the inequality uses $1+x\le e^x$. For $i=0$ use 1. The number of large blocks is at most $d/(cM)=O(d^{1/10})$. Thus the entire product of the extra factors $Kd$, the exponentials in (H13) and the right sides of (H14) is at most $\exp\{O(d^{2/10}\log d)\}$, since $\sum v\le d$ and $l\le d^{1/10}$.

For a small block, (H6) gives the following bound after summing over its marked permutations:

```math
(KP)^v l M^{1-v}(v/M)^{a'}.                          \tag{H15}
```

For a purely ordinary block, multiply the second bound of (H6) by 1 and use $M^{-v}(v/M)^{a'-1}=M^{1-v}(v/M)^{a'}/v$. If $i\ge1$, the extra marked-cycle factor in the first bound of (H6), after summation, is at most

```math
\frac1{i!}\sum_{\rho\in S_i}l^{\ell(\rho)}(v/M)^{\ell(\rho)-1}
       = l\prod_{j=2}^i \frac{lv/M+j-1}{j}
       \le l\exp\{(lv/M)(1+\log d)\}\le l K^v .
```

Here $l(1+\log d)/M=o(1)$, so the constant in (H15) suffices.

### 4.3. Allocating the ordinary cycles

For fixed row lengths, sum the absolute bound in (H10) over the allocation of ordinary cycles. We explain why this sum can be estimated by factoring out $(n/M)^{a_*}$, with only a cost $\exp(O(A_0))$ besides the displayed letter weights. For each fixed choice of the number, sizes and marked-letter counts of the large blocks there are at most $d^{O(d^{1/10})}$ possible such lists in total. Order the large blocks, and drop their ordering divisor. For each set of ordinary cycles left for these blocks, sum over assignments, ignoring size restrictions. The product of their factors $(v/M)^{a'}$ in (H13) sums to at most $(n/M)^{a_{\rm large}}$, since $\sum v\le n$.

For a removed set $R$ of ordinary cycles, divide its weight $l^{\ell(R)}$ by $(n/M)^{\ell(R)}$. Summing over the possible subsets costs at most

```math
(1+lM/n)^{a_*}\le e^{lM}.
```

For one small block of size $v$, after division by $(n/M)^{a'}$ the sum over choices of $a'$ ordinary cycles and over $a'$ costs at most $\sum_{a'\ge0} n^{a'}(v/n)^{a'}/a'!=e^v$. Given $v$ and the cycles chosen, $i$ is forced. We have ignored disjointness to upper bound these sums. More explicitly one can choose $R$ and the small-block subsets first and then assign the remaining cycles to the large blocks, applying the preceding bound for every such choice before enlarging the sums. The total size of the small blocks $v_s$ is fixed by $n-A_0$ minus the prescribed large sizes. For $s$ ordered small blocks, the positive compositions of $v_s$ give at most $2^{v_s}$ possibilities. From (H15) the total small-block contribution after removing its share of $(n/M)^{a_*}$ is therefore at most

```math
(KP)^{v_s} M^{-v_s}\sum_{s\ge0}\frac{(lM)^s}{s!}
                         =(KP)^{v_s} M^{-v_s}e^{lM}.                       \tag{H16}
```

The bound includes $v_s=0$. In the original terms all marked-letter constraints and block sizes hold, so this enlargement of the nonnegative sums preserves the upper bound.

Since $M\le d$ on a pole circle for large $d$ (indeed $k\le d-1$), $M^{-v_s}\le d^{-v_s}(d/M)^{Bv_s}$. Take $A$ larger than the absolute constant in (H16). Combining (H12)–(H16), $lM\le 2A_0$, and $l!\le d^l$, the contribution to (H10) for a fixed row tuple is bounded by

```math
e^{o(J)}(K P)^{A_0}(A P)^{n-A_0}
       d^{-n}(d/M)^{B(n-A_0)+A_0}(n/M)^{a_*}.                            \tag{H17}
```

All factors in the $o(J)$ can be bounded by $O(d^{3/10}\log d)$ in its exponent. In particular the constants there and $K$ are independent of $A$.

### 4.4. Returning to the pole integral

Take $A$ so large that $K/A\le e^{-4}$ in (H17). Compare the common majorant

```math
(A P)^n d^{-n}(d/M)^{B n}(n/M)^{a_*}.
```

The ratio in (H17) is at most $e^{o(J)-4A_0}(M/d)^{(B-1)A_0}\le e^{-3A_0}$ for large $d$. There are at most $d^l$ tuples of the row lengths for a prescribed $l$; each has $A_0\ge l(k+1)\ge lJ$. Summing them gives

```math
|D_l(I)|\le e^{-2lJ}(A P)^n d^{-n}(d/M)^{B n}(n/M)^{a_*}.            \tag{H18}
```

In (H8) the number of convolution factors and the sum of all their $l$'s are at most $d/(k+1)$. For any prescribed list of their sizes $n_j$ and their $l$'s, sum over assignments of the original $a$ cycles. Dropping size constraints, the product of the factors $(n_j/M)^{a_j}$ sums to $(q/M)^a$ by $\sum n_j=q$. The number of possible lists, including the number of factors, is $d^{O(d^{1/10})}$. Thus on this pole circle

```math
|C^{[-1]}-C^{W_z}|\le
              e^{-J}(AP)^q d^{-q}(d/M)^{B q}(q/M)^a .                    \tag{H19}
```

Use this difference in place of $F$, with the appropriate sign as in (H8) and the sign twist if needed, inside the last integral of (H11). The discarded function is regular through the disk, since the only possible pole there arises at the designated signed content. Pointwise on that circle,

```math
\frac{(AP)^q d^{-q}(d/M)^{B q}(q/M)^a\,|z|^{-R_0}}{\mathcal T}
                              =\frac q{dM}.
```

This exact cancellation uses $M=L/|z|$. The remaining lengths of the circles and factors $1/|z-1|$ cost at most $\exp(O((\nu_q+1)\log d))$, by §3.2, and there are at most $2d(b+1)$ circles. Their total in (H11) is therefore $o(\mathcal T)$.

The Taylor sum and outer integral together with this estimate bound $|F(1)|$ by $\mathcal T/2$ for large $d$. This leaves the slack needed for the parameter perturbations in §3.1. All size requirements and constants were independent of the induction stage. This proves (H3).

## 5. Application to the root polynomial

We write out how the strengthened contour estimate is used. Retain $Q=\lfloor\epsilon d\rfloor$ with the absolute $\epsilon$ of §3 of [POWER-WINDOW.md](POWER-WINDOW.md), $m=d-1$, and $p=(1-t)^{-1}\in[0,1]$. For the weight in (1) the contour parameter on $|z|=1/(m-Q-1/2)$ is $D=1/z$, with $b=0$ modifiers. Its distance to all integers is at least $1/2$, since its modulus is a half-integer. Apply (H3) at $q=d$:

```math
\max |C(B_0;z,p)|\le d^{-d}e^{K d}.                     \tag{H20}
```

The same argument applies with a common $Q$ on both ends of a profile edge. Thus (G4) holds with the improved contour error

```math
|E_r(p)|\le\exp(K d-c_1 r)                           \tag{H21}
```

for a fixed $c_1>0$, since $(m-Q-1/2)/m\le1-\epsilon/2$ for large $d$. The rest of the proof deals with

```math
\lambda=r/m,\qquad
              \lambda_0\le\lambda\le\log d+2/m,\qquad
              \mathcal L=d/(1+\lambda),\qquad
              u=d(1-1/m)^r,\qquad \eta=u/\mathcal L .
```

Here $\lambda_0$ is an absolute constant to be chosen sufficiently large. Then $1/2\le u\le de^{-\lambda}$ and $\eta\le(1+\lambda)e^{-\lambda}$. Comparisons may use the same $\mathcal L$ for both polynomials. For $r\ge m\log d$ the conclusion with actual relative errors $o(1)$ already follows from Theorem B.

### 5.1. Uniform phase estimates at the new scale

Use the definition of $U_h,g_h$ in (G14)–(G17), with $R_1=B_{m-1}/B_m$, and $w(p)=|1-2p|\sin(\pi p)$. Equations (G15)–(G17) hold with the present $\mathcal L$, with the same form of absolute constants. To check the scale change in §4.1 of that proof, the length term in (G13) is $O(d(1+\lambda))$ and both its changes are $O(1+\lambda)$, on the same complex polydisk. For total Taylor degree $k\ge2$ this gives $K^k d^{1-k}(1+\lambda)\le K^k\mathcal L^{1-k}$, with an additional $1/d$ for changes. At $k=1$ the extra cancellation from the logarithm gives the same bounds as before. Other terms have bounds independent of the length. The incidence-graph proof of (G16) uses just these estimates, so carries over, taking the cutoff constant below $\epsilon$ as well.

Take the common cutoff $H_*=\lfloor a_0\mathcal L\rfloor$, with a sufficiently small fixed $a_0>0$. Define as in (G21)

```math
T_p=-u R_1(p)e^{-i\pi p},\qquad
          P_r(t)=\sum_{h=1}^{H_*}g_h(p)t^h,\qquad
          \phi_r(p)=\pi mp+\operatorname{Im}P_r(T_p).
```

On increasing $\lambda_0$ if necessary, there is an absolute $c_2>0$ such that

```math
F_r(p)e^{-\operatorname{Re}P_r(T_p)}
                         =\sin\phi_r(p)+O(e^{-c_2 d}).                      \tag{H22}
```

In fact (G12) and (21) give the same tail $2(Ku/H_*)^{H_*}$ from the actual pole terms as in §6 of [POWER-WINDOW.md](POWER-WINDOW.md). The Taylor tail of $\exp P_r(T_p)$ is at most $2e^{K H_*}(8u/H_*)^{H_*}$. Now

```math
\log(H_*/u)\ge\lambda-\log(1+\lambda)+\log(a_0/2).
```

For sufficiently large $\lambda_0$ both tails are at most $e^{-\lambda H_*/2}\le e^{-c_3 d}$ with $c_3>0$ independent of $\lambda_0$, since $H_*\ge a_0d/(2(1+\lambda))$. Also $|P_r(T_p)|\le K u\le Kd e^{-\lambda_0}$. Increase $\lambda_0$ once more to absorb this last exponent in both the tails and (H21). This proves (H22).

Write $b_d(p)=g_1(p)R_1(p)$, where $g_1=(m-1+f)(1-2p)/d$, $f$ the number of singleton cycles. We claim

```math
\begin{aligned}
  \phi_r(p)&=\pi mp+u b_d(p)\sin(\pi p)+O(u\eta\,w(p)),\\
  \phi_r'(p)&=\pi m+O(u),\\
  \phi_{r+2}(p)-\phi_r(p)
      &=-(2/m-1/m^2)u b_d(p)\sin(\pi p)+O(u\eta\,w(p)/d),\\
  \phi^{\rm child}_{r+1}(p)-\phi_r(p)&=\pi p+O(\eta\,w(p)).
 \end{aligned}                                                              \tag{H23}
```

The first and third estimates follow from the corresponding geometric sums in (G23); those arguments need only a sufficiently small bound on $u/\mathcal L$. For the child $d'=d+1,\ m'=m+1$, $\log(u'/u)=O((1+\lambda)/d)$, and $\log(R_1^{\rm child}/R_1)=O(1/d)$ by the second derivative bound of (G13). Thus for $h\le H_*$ the relative change in $(uR_1)^h$ is at most $Kh(1+\lambda)/d$, since $h(1+\lambda)/d$ is bounded. With (G16)–(G17), this gives the fourth line of (H23), including the vanishing factor as in (G23).

For the second estimate the crude derivative bound $O(\log d)$ on $\log R_1$ needs a refinement. We have

```math
\sin(\pi p)\,|\partial_p\log R_1(p)|\le K .            \tag{H24}
```

Indeed for real $s\in[m-1,m]$ the $s$-derivative of

```math
\partial_p\beta(s)
               =s\{\psi(1+sp)-\psi(1+s(1-p))\}
```

has modulus at most $K[1+\log((1+s)/(1+s\min(p,1-p)))]$ by integration of $\psi'(1+x)\le 2/(1+x)$ and differentiation of the two inner arguments. Integrate in $s$ and use boundedness of $x\log(1/x)$ at zero. This gives (H24), including the endpoints by continuity. In the phase each term involving $\partial_p\log R_1$ is multiplied by $\sin(h\pi p)$, of modulus at most $h\sin(\pi p)$. The geometric majorant in (G16) then gives $O(u)$ for the total derivative of the correction, proving (H23). It also follows that $p\mapsto b_d(p)\sin(\pi p)$ is uniformly Lipschitz. Its absolute value is between fixed positive multiples of $w(p)$, by (21) and the explicit linear $g_1$.

### 5.2. Completion of the proof

Increase $\lambda_0$ so the phase derivative in (H23) lies between $\pi m/2$ and $3\pi m/2$. The phase runs from 0 to $m\pi$. Equation (H22) gives alternating signs at every half-integer phase. The $m-1$ intervening zeros and the two endpoint zeros exhaust the degree bound in (2), proving simplicity and the stated degree in $t$, as in §7 of [POWER-WINDOW.md](POWER-WINDOW.md). With $x_k=k/m$, the interior zeros in increasing $p$ satisfy

```math
\phi_r(p_k(r))=k\pi+O(e^{-c_2 d}).
```

A central point is an exact zero by (3) and (G17). On the noncentral grids $w(x_k)\ge2/m^2$. By (H23), the mean value theorem and $u\ge1/2$, we obtain

```math
\begin{aligned}
 p_k(r)-x_k&=-\frac{u b_d(x_k)\sin(\pi x_k)}{\pi m}
                                \left(1+O(\eta)+O(d^4 e^{-c_2 d})\right),\\
 p_k(r+2)-p_k(r)&=\frac{2u b_d(x_k)\sin(\pi x_k)}{\pi m^2}
                               \left(1+O(\eta+1/d)+O(d^4 e^{-c_2 d})\right).
 \end{aligned}                                                              \tag{H25}
```

For the second formula first use the third line of (H23) at the old root. The first formula gives a displacement $O(u w(x_k)/m)$, so the Lipschitz property after (H24) allows replacement of $b_d(p_k(r))\sin(\pi p_k(r))$ by its grid value with relative error $O(u/m)$. This also keeps $w(p_k(r))$ comparable to $w(x_k)$. Apply the derivative estimate for the new phase between the two zeros. Since $u/m=O(\eta)$, the stated error follows. All constants in (H25) can be fixed independently of a further increase of $\lambda_0$. Choose it so both relative errors are below $1/2$ for large $d$. The signs give the strict sides and motion asserted in Theorem H. If $r/d\to\infty$, then $\eta\to0$; now (G22) changes $b_d$ to $b$ with relative error $o(1)$ away from its zero, yielding (B2) uniformly over all noncentral indices. Theorem B supplies the larger lengths and convergence at every sufficiently large fixed $d$.

Finally $w(x_k)\le\pi\min(x_k,1-x_k)$. Increase $\lambda_0$ if necessary so (H25) gives $p_k(r),1-p_k(r)\ge1/(2m)$, also true for the central zero. Because $w(p)\le\pi\min(p,1-p)$, the last line in (H23) places the child's phase there between $k\pi$ and $(k+1)\pi$ with a margin of at least $\pi/(4m)$ for large $d$, by the same choice of sufficiently small $\eta$. This dominates the exponential errors at the two bounding child zeros. Strict increase of the child phase gives strict interlacing. Take $C=2\lambda_0$ in (H1) to allow both profiles throughout the proof. This completes Theorem H. $\square$
