# All real deformation parameters at large genus

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Here we work with [Coulter–Do, equation (14), Corollary 4.16 and Conjectures 4.21–4.22](https://arxiv.org/pdf/2506.04002#page=27). The half-integer genera are included. The proof uses two inputs about Jack symmetric functions, the defining generating series (14) and the [Knop–Sahi tableau formula, Theorem 5.1](https://arxiv.org/pdf/q-alg/9610016#page=13). It does not require the conjectures concerning deformed Jucys–Murphy operators. Our parameter inversion is equivalent to that in [Podoliako](https://doi.org/10.5281/zenodo.25540709).

**Theorem M.** There is an absolute constant $C$ with the following property. For every list $\mu$ of $n\ge1$ positive integers, $d=|\mu|\ge2$, every real $b\ne0,-1$, and every $g\in\tfrac12\mathbb Z_{\ge0}$, put

```math
m=d-1,\qquad H=2g,\qquad r=d+n-2+H .
```

If $r\ge C d\log(2d)$, then $\vec H^{(bt)}_{g,n}(\mu)$, as a polynomial in $t$, has degree $d-1$ and simple nonpositive roots, one of them 0. Its negative roots strictly interlace those for $\mu+e_i$ at the same $b,g$, for every $i$. In the coordinate $p=(1-t)^{-1}$, the negative roots $p_1<\cdots<p_{m-1}$ satisfy

```math
\max_{1\le k<m}|m p_k-k|\le \exp(-r/(3m)).           \tag{M1}
```

For $m=1$ this location condition is empty. In particular the limiting zeros on the negative axis at fixed $d$ are $-j/(d-1-j)$, $1\le j\le d-2$, uniformly in the real deformation parameter. The intermediate coefficient normalization below can have either sign.

The uniformity includes $b=-2$, where the two extreme contents agree, as well as sequences tending to $b=0$, where the two leading contributions at odd $H$ cancel. We give details of both effects.

## 1. The connected generating series

Write $\alpha=1+b$. Use a formal series, polynomial in $p$ at each length,

```math
C_\mu(z,p;\alpha)=\sum_{H\ge0} z^{d+n-2+H} c_{\mu,H}(p;\alpha),\qquad
    c_{\mu,H}=
       \frac{(-1)^H p^d\prod_i\mu_i}{\alpha^{n-1}}\,
         \vec H^{(bt)}_{H/2,n}(\mu;(p-1)/p).                         \tag{M2}
```

For $\mu=(a,\nu)$, the cut-join-flip recursion gives

```math
\begin{aligned}
 C_{a,\nu}={}&\mathbf{1}_{a=1,\nu=\varnothing}\,p+
 z\left(-C_{a-1,\nu}+\sum_i\nu_i C_{a+\nu_i,\nu\setminus i}
           +(1-\alpha)(a-1)C_{a,\nu}\right)\\
 &+z\sum_{u+v=a,\ u,v\ge1}
       \left(\alpha C_{u,v,\nu}
          +\sum_{I\sqcup J=[n-1]} C_{u,\nu_I} C_{v,\nu_J}\right).
\end{aligned}                                                       \tag{M3}
```

First parts of size zero give zero. This follows also by restoring the product of the remaining cycle lengths and multiplying by $(1-\alpha)^H$ in (L1) of [BT.md](BT.md). A connected cut lowers $H$ by two and a flip by one. Each coefficient is therefore a polynomial in $\alpha,p$, of degree at most $d$ in $p$. For $d\ge2$ it is divisible by $p(p-1)$ by induction, starting at $d=2$, where

```math
C_{(2)}=\frac{z p(p-1)}{(1-z)(1+\alpha z)},\qquad C_{(1,1)}=z C_{(2)}.
                                                                    \tag{M4}
```

These also give the root assertion at $d=2$ for every $H$ and $-1\le\alpha<1$, since $\sum_{j=0}^H(-\alpha)^j>0$ there.

More precisely, each $c_{\mu,H}$ is a sum of terms of the form
$\alpha^j(1-\alpha)^{H-2j}$ times polynomials in $p$, for $0\le 2j\le H$. Thus for $\alpha\ne0$,

```math
c_{\mu,H}(\alpha)=(-\alpha)^H c_{\mu,H}(1/\alpha),\qquad
 C_\mu(z;\alpha)=(-\alpha)^{-(d+n-2)} C_\mu(-\alpha z;1/\alpha).
                                                                    \tag{M5}
```

We suppress $p$ when convenient. Also $(1-\alpha)^\epsilon$ divides $c_{\mu,H}$, where $\epsilon=H\bmod2\in\{0,1\}$. It suffices to prove the claims for real $-1\le\alpha\le1$, using the divided coefficients at $\alpha=1$. Continuation to $\alpha=0,1$ is used in estimates only.

## 2. Contents and the long-column estimate

Use formal power sums $P_j$, and $P_\sigma=\prod_iP_{\sigma_i}$ for a profile $\sigma$ of $q$ letters. Put $z_\sigma=\prod_{j\ge1} j^{f_j} f_j!$, where $f_j$ is its number of parts $j$. For a Young diagram $\lambda\vdash q$, let $J_\lambda$ be the integral Jack polynomial with parameter $\alpha$. Write $h_\lambda,h'_\lambda$ for its two hook products, whose factors at a box with arm $a$ and leg $l$ are $\alpha a+l+1,\ \alpha(a+1)+l$. For a box in row $i$, column $j$, put

```math
c(i,j)=i-1-\alpha(j-1)
```

(the negative of the $b$-content of Coulter–Do). Define

```math
W_\sigma(z)=\sum_{\lambda\vdash q}
       \frac{z_\sigma [P_\sigma]J_\lambda}{h_\lambda h'_\lambda}
        \prod_{(i,j)\in\lambda}\frac{p-c(i,j)z}{1-c(i,j)z}.
```

For generic $\alpha$, equation (14) of Coulter–Do yields

```math
C_\mu(z)=(-1)^{d-n}\alpha\!
      \sum_{\pi}(-1)^{|\pi|-1}(|\pi|-1)!\prod_{B\in\pi} W_{\mu_B}(z).
                                                                    \tag{M6}
```

The sum runs over partitions of the labelled set of cycles. To check the constants, replace the length variable $\hbar$ in that equation by $-z$, multiply the size variable by $\hbar p$, and set $t=(p-1)/p$. The coefficient in the disconnected series, multiplied by $z_\sigma$, is $W_\sigma$. The logarithm on labelled cycles gives the displayed partition weights, since $z_\sigma$ restores both the factorials for repeated parts and the product of the parts. For the full profile the sign of $(-z)^r$ differs from $(-1)^H$ by $(-1)^{d-n}$, and the denominator $\alpha^n$ in (14) differs from (M2) by the remaining factor $\alpha$. Equations (M3) and (M6) agree as rational identities. We only estimate individual summands away from their parameter singularities.

**Lemma M.1.** Let $d\ge3,\ q\le d,\ |\alpha|\le2$. If the first column of $\lambda\vdash q$ has length $L$ and $v=q-L$, then

```math
|z_\sigma[P_\sigma]J_\lambda|
                                      \le q!\,d^{K v}              \tag{M7}
```

for an absolute $K$, for every $\sigma\vdash q$.

**Proof.** The Knop–Sahi formula expresses $J_\lambda$ as a sum over admissible fillings of shape $\lambda$. Entries in each column are distinct. Only boxes outside the first column can be critical, and each critical box contributes one hook polynomial bounded in modulus by $4d$ for $|\alpha|\le2$. This is the ordinary $J$ formula in their Theorem 5.1, with the partition itself as the indexing composition. For a fixed monomial there are at most $q^v$ ways to fill the extra boxes. The entries of the first column are then determined as a multiset, with at most $L!$ orders. Thus every monomial symmetric function coefficient is bounded by $q!(4d^2)^v$; its index $\nu$ has at least $L$ parts. The number of such indices is at most $2^v$ by subtracting one from every part and summing the partition counts for sizes $0,\ldots,v$.

For clarity we bound the power-sum conversion without a factorial cost for the long column. Write $\nu=(a_1,\ldots,a_s,1^t)$ with $a_i\ge2$, so $s\le v$. Up to division by the factorials of multiplicities of the $a_i$'s,

```math
m_\nu=\sum_{i_1,\ldots,i_s\ {\rm distinct}}
       x_{i_1}^{a_1}\cdots x_{i_s}^{a_s}
                           e_t(X\setminus\{x_{i_1},\ldots,x_{i_s}\}).
```

Expand the excluded alphabet by multiplying the generating series of $e_j(X)$ by $\prod_{k=1}^s(1+z x_{i_k})^{-1}$. This gives at most $(d+1)^s$ choices of extra exponents and one factor $e_{t'}(X)$. For each choice, the distinct-index sum is a linear combination of products of at most $s$ power sums, with coefficient absolute sum at most $s!$: inclusion-exclusion over set partitions has absolute weights $\prod_B(|B|-1)!$, counting permutations by their cycle sets. Finally $[P_\tau]e_{t'}=(-1)^{t'-\ell(\tau)}/z_\tau$. Appending at most $s$ parts to $\tau$ to form $\sigma$ multiplies $z_\tau$ by at most $d^s$, since each added part $j$ multiplies the current weight by $j(f_j+1)\le d$. Thus $|z_\sigma [P_\sigma]m_\nu|\le d^{O(v)}$, with bound 1 at $v=0$. The estimates prove (M7). $\square$

## 3. A contour away from singular parameters

In the rest of the proof take $d\ge3,\ D=d+r$, and $r\ge C d\log(2d)$, increasing the absolute constant $C$ as needed. A bound $D^{O(v)}$ means $D^{K v}$ with an absolute $K$, independent of every parameter. Initially allow complex $\alpha$ satisfying

```math
|\alpha|\le1+2D^{-4},\qquad
 |a+b\alpha|\ge D^{-12}
   \quad(0<|a|+|b|\le 8d,\ a,b\in\mathbb Z).
                                                                    \tag{M8}
```

These inequalities hold on a small circle about *any* real $\alpha_0\in[-1,1]$ with a suitable radius between $D^{-4}$ and $2D^{-4}$. Indeed a nonconstant affine factor excludes a radial interval of length at most $2D^{-12}$, and there are $O(d^2)$ factors. This observation will allow uniform estimates even at negative rational parameters. When $|\alpha|\ge 0.65$, its reciprocal satisfies $|1/\alpha|<2$ and the affine lower bound with $D^{-13}$.

Set, for integers $j\ge1$,

```math
A_j(p)=\frac{\prod_{i=0}^j(jp-i)}{j\,j!}=(-1)^j B_j(p)\sin(\pi jp),
 \qquad
 B_j(p)=\frac{j+1}{\pi j}\int_0^1 [t^p(1-t)^{1-p}]^jdt .
                                                                    \tag{M9}
```

This is the beta integral and the reflection formula. Uniformly for $0\le p\le1$, we have $B_m\ge 4^{-m}/(2\pi)$ by restricting the integral to $[1/4,3/4]$, and $B_j/B_m\le(16/3)^{m-j}$ for $j\le m$. In fact consecutive integral ratios are nondecreasing by Cauchy–Schwarz, and the ratio at index zero is at least $\int_0^1\min(t,1-t)\,dt=1/4$. The prefactor ratio at a positive index is at least $3/4$.

### 3.1. Large contents occur on the axes

For $i,j\ge2$, $ij\le d$ implies $i+j-2\le d/2$. Thus under (M8) all contents with modulus above $0.69m$ are on the first row or first column. Indeed for $d\ge4$, $(1+2D^{-4})d/2<0.69m$, and there are no such interior boxes for $d=3$. Along these axes the nonzero contents are $j$ or $-\alpha j$, for $1\le j\le m$. Distinct boxes with distinct coordinate pairs have distinct contents by (M8). A given axis box of index $j>2m/3$ occurs at most once even across the different factors in (M6), since two copies would use at least $2(j+1)>d$ boxes.

Choose a real $s$ between $0.70m$ and $0.73m$ whose distance from every possible $|c(i,j)|$ is at least $D^{-4}$. There are at most $d^2$ such moduli so this is possible. On $|z|=1/s$, each content factor is bounded by $D^{O(1)}$, by the reverse triangle inequality. Both hook products in every summand have factors bounded below by $D^{-12}$. Lemma M.1 gives $D^{O(q)}$ for the power-sum numerator at size $q$. A set of $n\le d$ labels has at most $d^d$ partitions, $(|\pi|-1)!\le d!$, and the sum over shapes in the product has at most $2^d$ choices per partition. Consequently the circle integral for $[z^r]C_\mu$, divided by $m^r$, has modulus at most

```math
0.73^r D^{O(d)} .                         \tag{M10}
```

Moving the coefficient contour to this circle adds simple-pole terms $c^r [(1-cz)C_\mu]_{z=1/c}$ for $|c|>s$. A row pole crossed in this way has $|\alpha|\ge0.70$, and its index $j$ exceeds $2m/3$.

### 3.2. Column residues

For $j=m-h>2m/3$ write

```math
R_j(\alpha,p)=\left[(1-jz)C_\mu(z,p;\alpha)\right]_{z=1/j}.
```

We allow here any $|\alpha|\le2$ satisfying the affine lower bound in (M8) with $D^{-13}$. The pole is still simple or absent, since the only possible box for this content is the axis box at $(j+1,1)$. We claim

```math
\begin{aligned}
  R_m(\alpha,p)&=A_m(p)\,a_m(\alpha),\qquad
                     a_m(\alpha)=\prod_{k=1}^m(k+\alpha)^{-1},\\
  |R_{m-h}(\alpha,p)|&\le \frac{B_m(p)}{d!}D^{O(h)}
                  \qquad (1\le h<m/3).
 \end{aligned}                                                       \tag{M11}
```

At $j=m$ only one block and shape $(1^d)$ occur. Its Jack polynomial is $d!e_d$, its hook products are $d!$ and $\prod_{k=0}^{m}(k+\alpha)$, and $z_\mu[P_\mu]e_d=(-1)^{d-n}$. The first $m+1$ boxes after pole removal give $A_m$, proving the first line including the factor $\alpha$ of (M6).

For the second line, the block containing the marked column has size $q\ge j+1=d-h$, with first-column length $L\ge j+1$. At most $h$ boxes in total lie beyond the first $j+1$ boxes of this column. Those first boxes give $A_j$ after removing the pole; the remaining content factors at $1/j$ are bounded by $D^{O(h)}$ by the affine lower bound. The first column has at most $h$ boxes with nonempty arms. At all others its hook factors are $l+1,l+\alpha$, where $l$ runs without repetition through a subset of $0,\ldots,L-1$. For $l\ge3$ their moduli are at least $l+1,l-2$. The at most three small legs, the missing factors and all other boxes cost $D^{O(h+1)}$. Hence the reciprocal hook product of this block is at most

```math
\frac{D^{O(h+1)}}{(d!)^2}.
```

For example, before omitting the $h$ exceptional rows, the product from $l=3,\ldots,L-1$ is bounded below by $L!(L-3)!/6$. Replacing the two factorials by $d!$ costs only $d^{2h+3}$. The power-sum numerator is at most $d!d^{O(h)}$ by Lemma M.1.

The remaining blocks use at most $h$ letters and cost $D^{O(h)}$ altogether. This bound also covers the number of choices: select the at most $h$ cycles outside the large block, partition them, choose their shapes and choose the at most $h$ boxes beyond the first column in the large block. The partition multiplier is at most $h!$. Finally $|A_j|\le B_j\le(16/3)^h B_m$. This proves (M11).

### 3.3. Row residues and the error estimate

Fix a center $\alpha_0\in[-1,1]$ and take $\alpha$ on the circle of (M8) about that center. When $|\alpha_0|<2/3$, no row pole is crossed. Otherwise $|\alpha|\ge0.65$, and (M5) converts a row pole of index $j$ exactly to a column pole at $1/\alpha$. Including the factor $m^{-r}$, its coefficient contribution is

```math
(j/m)^r (-\alpha)^H R_j(1/\alpha,p).
```

Here $|\alpha|^H\le (1+2D^{-4})^r\le2$. In particular, when $|\alpha_0|\ge2/3$ the term at $j=m$ is

```math
A_m(p)(-\alpha)^H a_m(1/\alpha)
        =A_m(p)(-\alpha)^H \alpha^m
                       \prod_{k=1}^m(1+k\alpha)^{-1}.              \tag{M12}
```

If this pole is not crossed, we include its term and subtract it in the error. In that case $|\alpha|\le0.73$, so $|\alpha|^H\le0.73^r D^{O(d)}$ since $r-H\le2d$, and the affine bound gives the same error as (M10).

Define the local leading factor

```math
L_H(\alpha)=
        \begin{cases}
          a_m(\alpha),&|\alpha_0|<2/3,\\
          a_m(\alpha)+(-\alpha)^H a_m(1/\alpha),&|\alpha_0|\ge2/3 .
        \end{cases}                                                 \tag{M13}
```

Only the center determines which expression is used on the whole disk. Combining (M10)–(M12), with an absolute $K$ large enough, gives on its boundary

```math
\left|\frac{m^{-r} c_{\mu,H}(\alpha,p)-A_m(p)L_H(\alpha)}
                   { (1-\alpha)^\epsilon}\right|
  \le\frac{B_m(p)}{d!}\left(
     D^{Kd}\,0.73^r+
          \sum_{1\le h<m/3}D^{Kh}(1-h/m)^r\right).
                                                                    \tag{M14}
```

Division by $1-\alpha$ when $\epsilon=1$ costs at most $D^{12}$, absorbed by increasing $K$. In (M10) we can insert $B_m/d!$ by our lower bound on $B_m$, also at a cost $D^{O(d)}$.

## 4. Returning to all real parameters

The quotient inside the absolute value in (M14) is holomorphic on the disk just used, with removable values understood. For $c_{\mu,H}$ this follows from (M3)–(M5). In the second branch of (M13), the possible simple poles at $-1$ have residues $1/(m-1)!$ and $-1/(m-1)!$ by (M12). They cancel. At $\alpha=1$ the sum vanishes when $H$ is odd. All other poles of the selected leading factor are outside the disk in either branch. Thus (M14) holds at $\alpha_0$ by the maximum modulus principle.

We need a lower bound for the divided leading term at the real center. For $H\ge 14\log(2d)$,

```math
\frac{L_H(\alpha_0)}{(1-\alpha_0)^\epsilon}
                                               \ge\frac1{4d!}.     \tag{M15}
```

For the first branch this follows from $a_m(\alpha_0)\ge1/d!$. For $2/3\le\alpha_0=x\le1$, even $H$ gives a sum of positive terms. For odd $H$, the magnitude of the second term divided by the first is at most $x^H$, since $x(k+x)\le1+kx$. Thus the difference is at least $a_m(x)(1-x)$, and the divided bound follows including $x=1$.

Finally let $\alpha_0=-x,\ 2/3\le x<1$. Then

```math
L_H(-x)=\frac{1}{(1-x)\prod_{k=2}^m(k-x)}
     \left(1-x^{H+1}\prod_{k=2}^m\frac{x(k-x)}{kx-1}\right).
```

Each factor in the product in parentheses is $1+(1-x^2)/(kx-1)$, with $kx-1\ge k/6$. Its logarithm is at most $12(1-x)/k$. Since $\sum_{k=2}^m k^{-1}\le\log m$, the subtracted expression is at most $\exp(-(1-x))$. Hence the parenthesis is at least $(1-x)/2$. Divide by at most 2 for odd $H$ and take the removable limit at $x=1$. This proves (M15), including the double-pole case.

## 5. Localization and interlacing

Choose the absolute $C$ in the theorem sufficiently large. Since $n\le d$, this ensures $H\ge14\log(2d)$. For $r\ge C d\log(2d)$ one can make $K\log D\le r/(100d)$ with the fixed $K$ in (M14). To see this write $r=dy$ and use $\log D=\log d+\log(1+y)$, with $y\ge C\log(2d)$. The sum in (M14) is then bounded by a geometric series starting at $\exp(-0.99r/m)$. The first term there is at most $\exp(-0.30r)$. For $m\ge2$ this gives, after using (M15),

```math
\left|\frac{m^{-r} c_{\mu,H}(\alpha_0,p)}
                          {L_H(\alpha_0)B_m(p)}
                       -(-1)^m\sin(\pi m p)\right|< e^{-r/(2m)}.
                                                                    \tag{M16}
```

For odd $H$ at $\alpha_0=1$ interpret the quotient by using the two divided expressions.

Set $\delta=\exp(-r/(3m))$. At $p=(k\pm\delta)/m,\ 1\le k<m$, the two sine values in (M16) have opposite signs and magnitude at least $2\delta$ since $\delta\le1/2$. This places a root in each of the indicated disjoint intervals. Together with $p=0,1$ they exhaust the degree bound $d$. All roots are therefore simple. Removing the factor $p^d$ in (M2) gives degree $d-1$ in $t$, with the endpoint $p=1$ giving the simple zero at $t=0$. This proves (M1).

For the edge $\mu\to\mu+e_i$, apply the individual-root argument with length $r+1$ and size $d+1$ as well. Enlarging $C$ by an absolute factor in the joint assertion ensures both individual bounds and $\delta<1/(4(m+1))$ for the parent and child. Consecutive fractions $k/(m+1), k/m, (k+1)/(m+1)$ have successive gaps at least $1/(m(m+1))$ for $1\le k<m$. The retained intervals therefore give strict interlacing. For $m=1$ use (M4) and the child argument. Inversion (M5) handles $|1+b|>1$, completing Theorem M. $\square$
