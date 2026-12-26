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

## 6. The first correction and root motion

Here and in this section reduce $1+b$ to $\alpha\in[-1,1]$ by (M5). Write $f=\#\{i:\mu_i=1\}$, $q=(m-1)/m$ and $x_k=k/m$.

**Theorem N.** There is an absolute $C$ such that for $d\ge5,\ r\ge C d\log(2d)$, with all other quantifiers as in Theorem M, put

```math
\mathcal D_k(\alpha)=
   \frac{m-1+f}{\pi m}\frac{m+\alpha}{m-1+2\alpha}\,
      (1-2x_k)\sin(\pi x_k)\frac{B_{m-1}(x_k)}{B_m(x_k)} .
```

For all noncentral $k$, writing $p_k(H)$ for the root at $g=H/2$,

```math
\begin{aligned}
 p_k(H)-x_k&=-q^r\mathcal D_k(\alpha)
                         \left(1+O\left(\frac1{mH}\right)\right),\\
 p_k(H+1)-p_k(H)&=\frac{q^r}{m}\mathcal D_k(\alpha)
                         \left(1+O\left(\frac1H\right)\right).
 \end{aligned}                                                      \tag{N1}
```

The constants are absolute and the errors relative. Thus at fixed $b$ every noncentral root moves strictly toward its limit at each half-unit increase in genus. When $m$ is even the central root stays at $1/2$. This theorem allows $b$ to depend on $d,H$ in the error estimates, using the same parameter for the two roots in the second line.

The symmetry $c_{\mu,H}(1-p)=(-1)^d c_{\mu,H}(p)$ follows from (M3). For $d>2,\ a>1$, the two products splitting off a singleton, together with $-C_{a-1,\nu}$, give $(2p-1)C_{a-1,\nu}$. All other products have factors of sizes at least two. For $a=1$ no such terms occur. Use (M4) to start the induction on length. This proves the central assertion in view of (M1).

### 6.1. Exact next column

For $j=m-1$, the exact next residue is

```math
R_j(\alpha,p)
        = A_j(p)\,a_m(\alpha)\,(j+f)(1-2p)\,U(\alpha),\qquad
                      U(\alpha)=\frac{m+\alpha}{j+2\alpha}.         \tag{N2}
```

We prove the identity for generic parameters. A diagram with the required column has at least $d-1$ boxes. The three possibilities in (M6) are the full column, a column of size $d-1$ accompanied by an isolated singleton, and the shape $(2,1^{d-2})$. Dividing out $A_j a_m(\alpha)$, the first two contribute

```math
m-jp,\qquad -\frac{f(m+\alpha)}{\alpha}p .
```

For the latter term one can also multiply the two connected column terms with the additional disconnected multiplier $-1/\alpha$ from (M6).

For $\lambda=(2,1^{d-2})$,

```math
J_\lambda=(m+\alpha)(d-2)!\,m_\lambda+d!\,e_d .
```

The first coefficient is the ordinary hook product in the integral normalization, and the squarefree coefficient counts the $d!$ fillings by distinct labels, with no critical box. There are no other shapes of monomials because the first column has length $d-1$. Using $m_\lambda=P_1 e_{d-1}-d e_d$, one gets

```math
z_\mu[P_\mu]J_\lambda
       =(-1)^{d-n}(d-2)!\big((m+\alpha)f-\alpha d\big).
```

The hook products are $(m+\alpha)(d-2)!$ and
$(j+2\alpha)\alpha^2\prod_{i=1}^{j-1}(i+\alpha)$.
The extra box has content $-\alpha$. The third contribution is therefore

```math
\frac{((m+\alpha)f-\alpha d)(jp+\alpha)}
                                      {\alpha(j+2\alpha)} .
```

Summing the three expressions gives (N2). At $\alpha=1$ the rational factor $U$ is 1, as in the one-parameter residue formula of [HIGH-GENUS.md](https://github.com/F1Justin/MathLab/blob/23f29a45ca23a8a3fda24fb6876060787134b6c5/research/phase-twelve/hurwitz/HIGH-GENUS.md).

### 6.2. Separating the two second terms

Take the same parameter disk and leading expression $L_H$ as in (M13). Use the following local second coefficient:

```math
Y_H(\alpha)=a_m(\alpha)U(\alpha)
      +{\bf1}_{|\alpha_0|\ge9/10}(-\alpha)^H a_m(1/\alpha)U(1/\alpha).
                                                                    \tag{N3}
```

For $m\ge4$, $j=m-1\ge3$ ensures that $U(\alpha)$ has no pole on these disks and that $U(1/\alpha)$ has none on the disks where it is used. The two terms have opposite residues at $-1$, as $U(1/\alpha)=U(\alpha)$ there. At $+1$ they cancel for odd $H$. Thus $Y_H/(1-\alpha)^\epsilon$ is holomorphic on the selected disk.

The estimate (M14), after subtracting also the $j=m-1$ contributions, becomes

```math
\begin{aligned}
 &\left|\frac{m^{-r}c_{\mu,H}
          -A_m L_H-q^r A_j(j+f)(1-2p)Y_H}
                {(1-\alpha)^\epsilon}\right|\\
 &\hspace{8mm}\le \frac{B_m(p)}{d!}q^r
 \left(D^{Kd}(0.73/q)^r+D^{K}(0.91)^H
      +\sum_{2\le h<m/3}D^{Kh}
                           \left(\frac{m-h}{m-1}\right)^r\right).
 \end{aligned}                                                      \tag{N4}
```

Indeed the second column is always crossed since $q\ge3/4$. The second row contribution, if not crossed but retained, is bounded by $D^{O(d)}(0.73)^r$ before extracting $q^r$, using $q|\alpha|\le0.73$ and $r-H\le2d$. If crossed but omitted in (N3), it is estimated using (M11) at the reciprocal parameter and $|\alpha|^H\le0.91^H$. The earlier contour bounds cover all other terms. These estimates hold first on the circle of (M8) and then at $\alpha_0$ by holomorphy. Since $0.73/q\le 0.73/0.75<1$ and $(m-h)/(m-1)\le \exp(-(h-1)/(m-1))$, increasing $C$ makes the parentheses $O(D^{-12})$ uniformly. The same argument works with any fixed power in place of 12.

At the real center we have, uniformly,

```math
\frac{Y_H}{L_H}
                             =U(\alpha_0)+O(1/(mH)).               \tag{N5}
```

Here and below at a removable value we take the quotient after analytic continuation of the divided expressions. If $|\alpha_0|<2/3$ this is exact. For $2/3\le|\alpha_0|<9/10$, the absolute ratio of the second term of $L_H$ to the first is exponentially small in $H$, by the estimates in (M15) with $H\ge C' \log(2d)$ sufficiently large. In detail it is at most $x^H$ for $x=\alpha_0>0$ and at most $\exp(-(1-x)(H+1-12\log m))$ for $x=-\alpha_0>0$.

For $|\alpha_0|=x\ge9/10$ this ratio is at most $e^{-H(1-x)/2}$. Moreover

```math
|U(1/\alpha_0)-U(\alpha_0)|=O((1-x)/m)
```

by the derivative $-(m+1)/(m-1+2\alpha)^2$ on each of the two relevant intervals. For $x<1$, subtract $U(\alpha_0)$ from the quotient in (N5) and bound the magnitude by

```math
O\left(\frac{1-x}{m(e^{H(1-x)/2}-1)}\right)
                                      =O(1/(mH)).
```

Pass to the limits at the two exceptional endpoints. This proves (N5).

### 6.3. Linearization at the grid

On $[0,1]$, $1\le B_{m-1}/B_m\le16/3$. Also
$\left|\partial_p\log B_i\right|=O(i\log(2i))$. For the latter, the beta expression is $B_i=\Gamma(1+ip)\Gamma(1+i(1-p))/(\pi i\,\Gamma(1+i))$, with $i$ a positive integer. The digamma function is increasing on $[1,\infty)$ by log-convexity of $\Gamma$, and its difference between 1 and $i+1$ is the $i$-th harmonic number. These facts give the stated bound.

At the root $p=p_k(H)$, (M1) and a large enough $C$ give $m|p-x_k|\le D^{-15}$. Use (N4), (M15), (N5), and divide by $B_m(p)$. In the first term the sine equals

```math
(-1)^m\sin(\pi m p)
          =(-1)^{m+k}\pi m(p-x_k)(1+O(D^{-20})).
```

In the second term $(-1)^j\sin(\pi jx_k)=(-1)^{m+k}\sin(\pi x_k)$. For a noncentral index, $\sin(\pi x_k)\ge 2/m,\ |1-2x_k|\ge1/m$. Thus replacing $p$ by $x_k$ in this second term changes its nonzero factors by relative $O(D^{-10})$, by the derivative bound and the grid estimate. Since $U(\alpha_0)$ is bounded above and bounded away from zero uniformly, the additive error from (N4) after division is $O(q^r D^{-12})$, also negligible in relative terms. Solving the two-term equation proves the first line of (N1). Subtract the two estimates at $H,H+1$, keeping $1-q=1/m$, for the second line. The errors are strictly below 1 in magnitude after increasing the absolute threshold. This proves Theorem N. $\square$

## 7. Small sizes at every genus

**Theorem O.** For $2\le d\le5$, the two-parameter polynomials have the simplicity, degree and sign assertions of Theorem M for every $H\ge0$. In these sizes the negative roots for size $d$ strictly interlace those of size $d+1$ whenever $2\le d<5$, even if the two profiles, genera and admissible parameters are chosen independently. At $d=4$ the strict motion conclusion of Theorem N holds for all sufficiently large $H$, uniformly in $b$.

### 7.1. Four elementary series

Use the reduction (M5) and $-1\le\alpha<1$. Put

```math
x=2p-1,\quad D=p(p-1),\quad u=(1-\alpha)z,\quad v=\alpha z^2,\qquad
 E_j=1-ju-j^2v=(1-jz)(1+j\alpha z).
```

Here $D$ is local to §7. Write $F_\mu=z^{-(d+n-2)}C_\mu$; thus $[z^H]F_\mu=c_{\mu,H}$. By (M3),

```math
F_{1,\nu}=\sum_i \nu_i F_{\nu+e_i}\qquad(\nu\ne\varnothing).
                                                                    \tag{O1}
```

So it suffices to find the series for profiles with no singleton. In sizes 2 and 3 they are

```math
F_2=D/E_1,\qquad F_3=xD/(E_1E_2).
```

For example the second follows by substituting $F_{2,1}=2F_3$ in (M3). In sizes 4 and 5 put $A=F_4,\ B=F_{2,2},\ J=F_5,\ R=F_{3,2}$, and define

```math
\begin{aligned}
     L&=\frac1{(1-u)E_1}, & X&=L/E_2,& Y&=L/E_3,& Z&=L/E_1,\\
     T&=X/E_4,            & W&=X/E_3,& V&=X/E_1.
 \end{aligned}
```

We obtain

```math
\begin{aligned}
 A&=\tfrac D4\big((9x^2-1)Y-4x^2 X\big),\\
 B&=\tfrac {2D}4\big((9x^2-1)(3Y-Z)/2-4x^2(X-Z)\big),\\
 J&=\tfrac{xD}4\big(4(4x^2-1)T-(9x^2-1)W\big),\\
 R&=\tfrac{xD}4\big(16(4x^2-1)T-3(9x^2-1)W+(1-x^2)V\big).
 \end{aligned}                                                       \tag{O2}
```

For verification, the two systems from (M3), using (O1), are

```math
\begin{aligned}
  (1-3u-6v)A-vB&=xF_3+F_2^2,&
            E_1 B-2(1+3v)A&=2xF_3,\\
  (1-4u-8v)J-2vR&=xA+2F_2F_3,&
            E_1 R-3(1+4v)J&=3x A.
 \end{aligned}                                                       \tag{O3}
```

For instance the connected cuts in the equation of $B$ use $F_{2,1,1}=6A+B$; those in the equation of $R$ use $F_{3,1,1}=12J+R$. The determinants are $(1-u)E_3$ and $(1-u+v)E_4$, respectively. To solve the first, its numerator for $A$ is $(1-u+v)xF_3+E_1 F_2^2$, and the second row now gives $B$ using $2(1+3v)=3E_1-E_3$. In the second system the numerator for $J$ is $(1-u+5v)x A+2E_1F_2F_3$. Use

```math
2(1-u+2v)E_3-(1-u+5v)E_2=(1-u+v)E_4 .
```

The last row gives $R$ via $3(1+4v)=4E_1-E_4$ and $E_2-(1+4v)=E_3-E_1$. This yields (O2).

At a fixed $H$ denote coefficients by the corresponding subscript $H$. Since $[z^h]E_j^{-1}=j^h\sum_{i=0}^h(-\alpha)^i>0$, we have

```math
0<Z_H\le X_H\le Y_H,\qquad 0<V_H\le W_H\le T_H .
```

Consequently the two positive-normalization quadratic factors at size 4, viewed as linear polynomials in $x^2$, have root

```math
x^2=\frac1{9-4s},\qquad
    s=\frac{X_H}{Y_H}\quad\text{or}\quad
         \frac{X_H-Z_H}{(3Y_H-Z_H)/2}\ \in[0,1].
```

Thus $1/9\le x^2\le1/5$. At size 5 there is a central root and the other two interior roots satisfy

```math
x^2=\frac{4T_H-W_H}{16T_H-9W_H}
       \quad\text{or}\quad
         \frac{16T_H-3W_H-V_H}{64T_H-27W_H-V_H}.
```

Both ratios belong to $[1/4,3/7]$. For the second, the lower inequality reduces to $15W_H\ge3V_H$ and the upper to $80T_H\ge60W_H-4V_H$. All leading coefficients in the linear factors are strictly positive. Hence the same intervals work for the positive combinations in (O1). The disjoint intervals, symmetry and the size-3 central root give all the asserted interlacings and simplicity after removing the endpoints.

### 7.2. Motion at size four

The pole $j=m-1=2$ can now also meet an interior content, at $\alpha=-1$. We use (O2) in place of a simple-pole calculation. By (O1) every profile of size four has $F_\mu=aA+b_0B$ with fixed nonnegative coefficients, at least one positive. The number $s=s_H$ in the root formula is then

```math
s_H=\frac{(a+2b_0)X_H-2b_0 Z_H}
                            {(a+3b_0)Y_H-b_0 Z_H}.
```

It suffices to prove $s_H>0$ and $s_{H+1}<s_H$ uniformly for all large $H$. This implies that the two noncentral roots in $x$ move strictly toward $\pm1/3$ by (M1).

For $-1\le\alpha\le0$, let $\beta=-\alpha,\ A_0=1+\beta$. All the poles in $X,Y,Z$ have reciprocals in $[0,\infty)$, and each series is a product of five factors $(1-cz)^{-1}$. Since the largest reciprocal for $X$ is 2 and that for $Y$ is 3,

```math
\frac{X_{H+1}}{X_H}\le2\frac{H+5}{H+1},\qquad
             \frac{Y_{H+1}}{Y_H}\ge3 .
```

For the first bound sum each monomial $\prod_i c_i^{n_i}$, $\sum n_i=H$, with multiplier $\sum_i(n_i+1)c_i$. This gives exactly $(H+1)X_{H+1}$. The second bound follows by retaining the factor $(1-3z)^{-1}$. Also $Z_H/X_H=o(1)$ uniformly. For $A_0\le3/2$, use $Z_H\le\binom{H+4}4 (3/2)^H,\ X_H\ge2^H$. For $A_0\ge3/2$, use

```math
Z_H\le A_0^H (1-1/A_0)^{-4}\le81 A_0^H,
                  \qquad X_H\ge(H+1)A_0^H
```

by the two factors of $X$ with reciprocals $2,A_0$. Thus $s_H$ is asymptotic to $(a+2b_0)X_H/((a+3b_0)Y_H)$ with uniform relative error $o(1)$. Its consecutive ratio is at most $2/3+o(1)$.

For $0\le\alpha<1$, put $D_k=L/E_k$ for $k=2,3$. The contributions of the poles with reciprocals $k,-k\alpha$ to $[z^H]D_k$ are

```math
k^H A_k(\alpha)\big(1+(-\alpha)^H r_k(\alpha)\big),\quad
 A_k(\alpha)=\frac{k^3}{(1+\alpha)(k-1+\alpha)(k-1)(k+\alpha)},\quad
 r_k(\alpha)=\alpha^3\frac{(k-1+\alpha)(k+\alpha)}
                        {(1+(k-1)\alpha)(1+k\alpha)} .              \tag{O4}
```

In this paragraph $A_k$ denotes a scalar amplitude. For $\alpha\ge3/4$ both poles are crossed on moving the coefficient contour to $|z|=4/5$. The remaining integrand and its parameter derivative are bounded uniformly there. When $H$ is odd this remaining integral is zero at $\alpha=1$ since the rational function is even in $z$ and the two displayed terms also sum to zero. The remainder is $O((5/4)^H(1-\alpha)^\epsilon)$. The same bound applies to $Z_H$ by the same contour, with no poles crossed. For $\alpha\le3/4$, cross only the pole with reciprocal $k$, choosing $|z|=1/(0.9k)$. The omitted term in (O4) is $O((0.75 k)^H)$ and the contour costs $O((0.9 k)^H)$. The bound for $Z_H$ still follows on $|z|=4/5$.

Since $0\le r_k(\alpha)\le1$ by $\alpha(j+\alpha)\le1+j\alpha$, and $r_2(1)=r_3(1)=1$ with bounded derivatives, the ratio

```math
\frac{1+(-\alpha)^H r_2(\alpha)}
               {1+(-\alpha)^H r_3(\alpha)}=1+O(1/H)
```

uniformly for $H\ge1$. Indeed $(1-\alpha)\alpha^H/(1-\alpha^H)\le1/H$. In particular (O4) and the remainder bounds give $Z_H/X_H=o(1)$ and

```math
\frac{X_H}{Y_H}
                  =\left(\frac23\right)^H\frac{A_2(\alpha)}{A_3(\alpha)}
                                                     (1+O(1/H)).
```

The same comparison of $s_H$ with $X_H/Y_H$ proves the required strict decrease. This proves Theorem O. $\square$
