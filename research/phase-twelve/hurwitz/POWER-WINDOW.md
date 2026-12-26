# Below the logarithmic length scale

This paper continues [HIGH-GENUS.md](HIGH-GENUS.md). We use its fixed-target convention and its equations (1)–(9), (19), (21), and (B2). The only inputs from (19) needed here are the normalization, the contributions of a pair of simple poles, and the lower bound on $B_m$. A new contour and a new estimate of the logarithm of the whole near-pole sum will be proved below.

**Theorem G.** There are absolute $C,d_0>0$ such that for $d\ge d_0$ and

```math
r\ge C(d-1)\sqrt{\log d}                         \tag{G1}
```

all the conclusions of Theorem B in [HIGH-GENUS.md](HIGH-GENUS.md) hold, uniformly in the profile. In particular, if $\mu$ has $n$ cycles on $d$ letters and $r=d+n-2+2g$, then $H_{g,\mu}$ has a simple zero at zero and $d-2$ simple negative zeros. These strictly interlace the negative zeros for every $\mu+e_i$. All noncentral negative zeros move strictly towards their limiting points when $g$ increases by one. The two uniform relative-error formulas (B2) hold, even for the zeros nearest the endpoints and the center.

Here and below $m=d-1,\ p=1/(1-t),\ f=\#\{i:\mu_i=1\}$. Recall that

```math
\begin{gathered}
 u=d(1-1/m)^r,\qquad x_k=k/m,\qquad
 w(p)=|1-2p|\sin(\pi p),\\
 b(p)=(1+f/d)(1-2p)e^{\mathcal H(p)},\qquad
 \mathcal H(p)=-p\log p-(1-p)\log(1-p).
 \end{gathered}
```

At the lower end of (G1), $u$ can be larger than $d^{1-\epsilon}$ for every fixed $\epsilon>0$. The leading exponential used in Theorem B can then be exponentially small. An absolute approximation of its individual coefficients no longer controls either its phase or the change of phase between two profiles. We will construct a logarithm directly. Its linear term determines movement in the genus, while comparison of *all* its coefficients controls interlacing between profiles.

For reference, [Theorem D](WINDOW.md) treats $u\le c\log d$ by separating small connected blocks. The proof here uses the same distinction between ordinary and marked blocks from (8), together with a transitive majorant, a three-circles argument after clearing poles, and a second connected expansion for a diagonal sum. No estimate from that intermediate argument is required.

## 1. A bound for transitive words with prescribed target

Let $N_\sigma(z)$ be the generating series by length of unweighted transitive monotone words for a fixed target $\sigma$ on $q$ letters, with $a$ cycles. We claim

```math
N_\sigma(z)\le (32z)^{q+a-2} q^{a-3}
             \qquad(0\le z\le1/(32q)).                                      \tag{G2}
```

The left side includes the empty word for $q=1$. The powers of $q$ in (G2) matter when many target cycles are singletons.

For a proof truncate by length and induct on the truncation, simultaneously for all targets. Class independence and the final-transposition decomposition follow as in [PROOF.md, §2.1](PROOF.md), now with weight 1, allowing a cut that stays connected. The singleton case is immediate. Let the cycle containing the largest letter have size $b$, and index the other $a-1$ cycles by $I$. Divide each contribution by the right side of (G2), first taking $z>0$. The join terms give at most
$(q-b)/(32q)$, since there are $q-b$ choices, each with $a-1$ new cycles in total. The connected cut terms give at most $32z^2q(b-1)\le1/32$, since the new cycle count is $a+1$.

In a disconnected cut choose the length $l\in[1,b-1]$ of the piece containing the largest letter and the subset $S\subseteq I$ of cycles on its side. There is one last transposition for each split of the distinguished cycle. Write $q_1=l+\sum_{i\in S}\mu_i,\ q_2=q-q_1$. The two transitive words merge uniquely, and ignoring the bound on their combined length can only increase the result when each is truncated one step earlier. Their total normalized contribution is at most

```math
\begin{aligned}
 &\frac1{32}\sum_{l=1}^{b-1}\sum_{S\subseteq I}
          \frac{q^2}{q_1^2q_2^2}
          (q_1/q)^{\# S}(q_2/q)^{a-1-\# S}\\
 &\quad\le\frac1{32}\sum_{j=1}^{q-1}\frac{q^2}{j^2(q-j)^2}
           \sum_{S\subseteq I}(j/q)^{\# S}(1-j/q)^{a-1-\# S}
       <\frac12 .
 \end{aligned}
```

For fixed $S$ each $q_1$ occurs at most once. The inner sum in the enlarged expression is 1. For $j\le q/2$ the prefactor $q^2/(j^2(q-j)^2)$ is at most $4/j^2$. Reflecting the other half gives a total less than $8\sum_{j\ge1} j^{-2}<16$. The extra $q^{-2}$ in (G2) makes this convolution summable. The unadjusted powers $q^{a-1}$ alone cancel exactly against the two block powers and would not yield a saving of $1/q$. The three contributions suffice for the induction. Monotone passage to the full series and the case $z=0$ prove (G2).

## 2. A contour with almost the full factorial saving

Fix a small absolute constant $0<\epsilon<1/8$, to be decreased in §3. Let

```math
Q=\lfloor\epsilon d\rfloor,\qquad M=m-Q-\tfrac12,\qquad
 T=\left\lfloor d\,e^{-\sqrt{\log d}}\right\rfloor+\tfrac12 .
```

All statements below are for sufficiently large $d$. For real $0\le p\le1$ put $C_0(z)=C(B_0;z,p)$, the connected series of (1)–(2). We prove

```math
\max_{|z|=1/M}|C_0(z)|
                 \le d^{-d}\exp\{O(d\sqrt{\log d})\}.                     \tag{G3}
```

There is a large saving at radius $1/(64d)$ from (G2), since each individual word weight in (1) has modulus at most one after the length monomial is removed. Thus $|C_0|\le d^{-d}e^{O(d)}$ there.

Clear the poles inside the larger circle of radius $1/T$ by the polynomial

```math
D(z)=\prod_{T< j\le m}(1-j^2z^2)^{\lfloor d/(j+1)\rfloor}.
```

Indeed each occurrence of content $j>0$ requires $j+1$ boxes in its row, with distinct rows for different occurrences. The analogous statement for $-j$ uses columns. The combined size of all diagrams in a term of the cycle-set logarithm (4) is $d$. Hence $D C_0$ is holomorphic on the closed disk of radius $1/T$.

On the inner circle, $\log^+|D|\le\sum_{j\le m}(d/j)(j/(64d))^2=O(d)$. On the outer circle it is at most

```math
\sum_{T<j\le m}(d/j)\log(1+(j/T)^2)
                  =O\big(d(1+\log(d/T))^2\big)=O(d\log d).
```

There every content weight has modulus at most $1+2T$, since $T$ is a half-integer and the weights equal $1+(p-1)/(1-cz)$. Formula (4) and $\sum(f^\lambda)^2/q!=1$ then bound $U$ on $q$ letters by $(1+2T)^q$. Summing over at most $d^d$ set partitions of the target cycles with logarithm coefficients at most $d!$ gives $|C_0|\le e^{O(d\log d)}$. The three-circles inequality for $D C_0$ now gives the bound in (G3) for that product. The outer weight in the logarithmic interpolation is

```math
\frac{\log(64d/M)}{\log(64d/T)}=O(1/\sqrt{\log d}).
```

Equivalently the inequality follows by applying the maximum principle to the log modulus minus the affine interpolant in $\log |z|$.

To divide by $D$ at radius $1/M$, the factors with $j<M/2$ cost $O(d)$ in the logarithm by $-\log(1-(j/M)^2)\le2(j/M)^2$. The others have bounded multiplicity. Their moduli before taking powers are at least $|M-j|/M$, with each half-integer distance occurring at most twice. Consequently the sum of the positive logarithmic losses is $O(d)$, by $\sum_{a=1}^{\lceil M\rceil}\log(2\lceil M\rceil/a)=O(d)$. This proves (G3).

Enlarge the coefficient contour to radius $1/M$ in (19). Only the simple pole pairs $j=m-h,\ 0\le h\le Q$, are crossed. Thus, with the same normalization $F_r$ as in (19),

```math
\begin{aligned}
 F_r(p)&=\operatorname{Im}\big(e^{i\pi mp} Z_r(p)\big)+E_r(p),\\
 Z_r(p)&=\sum_{h=0}^{Q}(-1)^h(1-h/m)^r S_h(p)\,R_h(p)e^{-i\pi hp},
               \qquad R_h=B_{m-h}/B_m,\\
 |E_r(p)|&\le\exp\{O(d\sqrt{\log d})\}(M/m)^r .
 \end{aligned}                                                             \tag{G4}
```

For the last line use $d!\le d^d$ and $1/B_m\le\pi m 2^m$. Once $\epsilon$ is fixed, there is $C_1>0$ such that the last bound is at most $\exp(-d\sqrt{\log d})$ for

```math
r\ge C_1m\sqrt{\log d}.                             \tag{G5}
```

We shall prove the assertions first for (G5) with $r\le m\log d$, allowing also lengths up to $m\log d+2$ for comparisons. Theorem B covers $r\ge m\log d$. A fixed increase of $C_1$ at the end will allow both ends of every profile edge.

## 3. Summing the auxiliary blocks with two free parameters

For the near poles, (8) has three indices $v+i+e=h$. Set $n_0=i+e$. In this section $N,V$ are **independent complex variables** which will later be evaluated at $n_0,v$. Allow a further complex parameter $\xi$ near $d$ so that we can compare $d$ and $d+1$ before making this evaluation. Put

```math
j=\xi-1-N-V,\qquad y=1/j .
```

In (7) use $v=V$. The unmodified and modified scalar weights will be denoted by $R_y(X)=(p-Xy)/(1-Xy)$ and $R'_y(X)$, and their connected counts by $C_y,C'_y$ as in §3.2 of [HIGH-GENUS.md](HIGH-GENUS.md).

Throughout the estimates, $K$ denotes absolute positive constants which may increase from line to line. Work initially on

```math
|\xi-d|,\ |N|,\ |V|\le \delta d,\qquad |p|\le2                        \tag{G6}
```

for a sufficiently small absolute $\delta>0$. We use the same $Q$ in the block construction for a profile and for a child of size $d+1$. We may and do choose $\epsilon$ much smaller than $\delta$.

### 3.1. Activities of single blocks

For a subset $B$ of the labelled ordinary target cycles and an integer $l\ge0$, put $q=|B|+l$, where $|B|$ counts letters, and $a=\ell(B)$, its number of cycles. For $1\le q\le Q$ define

```math
A_{B,l}=
 \begin{cases}
 C'_y(B)-C_y(B), & l=0,\\
 \displaystyle\frac{(-1)^l}{l!}
 \sum_{\rho\in S_l}\operatorname{sgn}(\rho)\,
 C'_y(\sigma_B\oplus\rho),&l>0 .
 \end{cases}
```

Then

```math
\begin{aligned}
 |A_{B,l}|&\le K^q q^a\, d^{1-q-a},\\
 \sum_{|B|+l=q}|A_{B,l}|&\le K^q d^{1-q},\qquad
 \sum_{\substack{|B|+l=q\\B\ni i}}|A_{B,l}|\le K^q d^{-q}
                       \quad\text{for every fixed cycle }i .
 \end{aligned}                                                             \tag{G7}
```

To see the first bound, the coefficient of $X^s$ in either scalar weight is bounded by $K(K/d)^s$, and the difference by $K d^{-1}(K/d)^s$. In fact the first factor in (7) has constant $(p+y)/(1+y)$ and higher coefficients $(p-1)y^s/(1+y)^{s+1}$. Use

```math
|(1+y)^{-s-1}-1|\le(s+1)|y|\max(1,|1+y|^{-1})^{s+1},
 \qquad
 \frac{1+(V+1-X)y}{1+(V+2-X)y}=1-\frac{y}{1+(V+2-X)y}.
```

The last denominator at $X=0$ stays bounded away from zero in (G6). Telescoping over $q$ weights, including unused letters, gives the same bounds $K^q(K/d)^s$ and $K^q d^{-1}(K/d)^s$ for a word of length $s$, after increasing $K$. The series count precisely the transitive words, as the orbit expansion of (1) applies to either scalar weight. Choose $\epsilon$ small enough that (G2) applies at $K/d$ for every $q\le Q$. This gives absolute convergence and holomorphy in (G6), with the bound for $l=0$

```math
K^q d^{-1}q^{a-1}d^{-(q+a-2)} .
```

For $l>0$ each $\rho$ has $b\ge1$ cycles, giving the bound

```math
K^q q^{a+b-1}d^{-(q+a+b-2)}
              \le K^q q^a d^{1-q-a}
```

before averaging over $\rho$. This proves the first line. There are at most $(d+1)^a/a!$ choices of the ordinary cycles, or $(d+1)^{a-1}/(a-1)!$ if a specified cycle must occur. For each such choice $l=q-|B|$ is forced. Summing the resulting exponential series in $a$ gives the second line.

### 3.2. The block polynomial and its logarithm

Let $I$ be the set of labelled ordinary cycles. For $B\ne\varnothing$ put $W_B(Z)=\sum_l A_{B,l}Z^{|B|+l}$, retaining only the indicated block sizes $1,\ldots,Q$. Define

```math
\begin{aligned}
 \mathcal Z(J)&=\sum_{\mathcal B}\prod_{B\in\mathcal B} W_B(Z),\\
 \Xi(N,V;Z)&=\exp\left(\sum_{l=1}^Q A_{\varnothing,l}Z^l\right)
                          \mathcal Z(I),
 \end{aligned}                                                             \tag{G8}
```

where $\mathcal B$ ranges over unordered families of pairwise disjoint nonempty subsets of $J\subseteq I$, including the empty family. For $n_0\le Q$ the coefficient of $Z^{n_0}$ is exactly

```math
\sum_{i+e=n_0}\frac{(-1)^i}{i!}\sum_{|E|=e}
              \sum_{\rho\in S_i}\operatorname{sgn}(\rho)\,Q_{E,\rho}(y).
                                                                            \tag{G9}
```

Indeed expand $Q$ into blocks as in (10) of [HIGH-GENUS.md](HIGH-GENUS.md). Blocks with no ordinary cycles are a free set of marked blocks. For an ordered list of marked block sizes $l_j$ the distribution of the $i$ marked letters has $i!/\prod l_j!$ choices. The signs multiply. Forgetting the order supplies the exponential for the pure marked blocks and the unordered sum for the remaining blocks. No block exceeds $Q$ in the stated coefficients.

Two consequences of (G7) will be used. First, coefficientwise in absolute values the series (G8) is bounded by

```math
\exp\Big(\sum_{q=1}^Q K^q d^{1-q} Z^q\Big).        \tag{G10}
```

Ordering the blocks and dividing by their number factorial, one can drop disjointness and allow repetitions to get this bound. Second, for some constant $\delta_1>0$ on (G6) and $|Z|\le\delta_1 d$, there is a holomorphic logarithm with

```math
|\log\Xi|\le Kd,\qquad
           |\log\Xi_I-\log\Xi_{I\setminus\{i\}}|\le K .                     \tag{G11}
```

All logarithms of (G8) here vanish at $Z=0$. In fact make $\delta_1$ small enough that
$\sum_{B\ni i}2^{\ell(B)}|W_B|\le1/2$, by (G7). For $i\in J$ the identity

```math
\frac{\mathcal Z(J)}{\mathcal Z(J\setminus\{i\})}
  =1+\sum_{i\in B\subseteq J} W_B
                    \frac{\mathcal Z(J\setminus B)}{\mathcal Z(J\setminus\{i\})}
```

shows inductively that every such ratio is within $1/2$ of 1. The quotient inside the sum is a product of at most $\ell(B)-1$ inverse ratios on smaller sets, so has modulus at most $2^{\ell(B)-1}$. This gives a bounded analytic logarithm for each ratio. Summing over removals and using (G7) on pure marked blocks gives (G11). Logarithms from different orders of removal agree since they vanish at zero. In particular changing the length of a single ordinary cycle at fixed $\xi$ changes the log by $O(1)$, by comparison to the same set with that cycle removed.

We also have for $1\le h\le Q,\ 0\le p\le1$,

```math
|S_h|/d^h\le (K/h)^h .                           \tag{G12}
```

In (8), $d!/(L!d^{h-v})\le1$, and $D_v/d^v\le1/v!$. Apply (G10) to (G9) at $N=h-v,\ V=v,\ \xi=d$, where its coefficient majorant is uniform in the parameters. Therefore the bound is the $h$-th coefficient of (G10) multiplied as a series by $e^Z$. Evaluating the positive majorant at $Z=h/(2K)$, and increasing $K$, gives (G12).

## 4. An analytic diagonal representation

Restrict now to real $p\in[0,1]$. Write $S=\xi-1,\ H=N+V$ temporarily, and set

```math
B_s(p)=\frac{\Gamma(1+sp)\Gamma(1+s(1-p))}
                    {\pi s\Gamma(1+s)},\qquad \beta(s)=\log B_s(p).
```

This agrees with (5). For complex $s$ close to $d$ use the analytic branches on the right half-plane that are real on the positive axis. With the same convention for the other logarithms, define

```math
\begin{aligned}
 \mathcal A(N,V)={}&
 r\big[\log(1-H/S)-H\log(1-1/S)\big]\\
 &+\log\Gamma(1+\xi)-\log\Gamma(1+\xi-N)-N\log\xi\\
 &+\beta(S-H)-\beta(S)-H\big[\beta(S-1)-\beta(S)\big],\\
 \mathcal F(N,V;Z,W)={}&\mathcal A(N,V)
       -[1+(\xi-1-N-V)(1-p)]\log(1-W/\xi)+\log\Xi(N,V;Z).
 \end{aligned}                                                             \tag{G13}
```

We have suppressed the dependence on $p,\xi,r,\mu$. For $\xi=d$ let

```math
\begin{aligned}
 \eta_h&=\exp\{r[\log(1-h/m)-h\log(1-1/m)]\},\\
 U_h(p)&=\eta_h\, \frac{S_h(p)}{d^h}\frac{R_h(p)}{R_1(p)^h}
      =\sum_{n_0+v=h}[Z^{n_0}W^v]\exp\mathcal F(n_0,v;Z,W)
                    \qquad(0\le h\le Q).
 \end{aligned}                                                              \tag{G14}
```

In particular $U_0=1$. To verify the equality, the $W^v$ coefficient of $(1-W/d)^{-1-j(1-p)}$ is $D_v/d^v$; the gamma ratio in the second line of (G13) after exponentiation gives $d!/(L!d^{n_0})$ with $L=d-n_0$. Now use (G9) and (8). This evaluation of *both* parameters at coefficient indices will be crucial.

### 4.1. Bounds on the Taylor coefficients

Let $\mathcal L=d/\log d$. Expand $\mathcal F=\sum F_{\alpha,\gamma} N^{\alpha_1}V^{\alpha_2} Z^{\gamma_1}W^{\gamma_2}$, where $\alpha,\gamma$ are pairs of nonnegative integers. The constant term vanishes. For $k=|\alpha|+|\gamma|\ge1$,

```math
\begin{aligned}
 |F_{\alpha,\gamma}|+|\partial_p F_{\alpha,\gamma}|
           &\le K^k\mathcal L^{\,1-k},\\
 |\Delta F_{\alpha,\gamma}|+|\partial_p\Delta F_{\alpha,\gamma}|
           &\le (K^k/d)\mathcal L^{\,1-k}.
 \end{aligned}                                                              \tag{G15}
```

Here $\Delta$ is either the change $r\mapsto r+2$ or the change $(d,\mu,r)\mapsto(d+1,\mu+e_i,r+1)$ at fixed $p$, using a common $Q$. We only require $0\le r\le 2d\log d$, with the comparison lengths allowed. Throughout, $\partial_p$ at an endpoint can be read as a one-sided derivative.

Here are the details of these uniform bounds. For $\log\Xi$, use the polydisk (G6), (G11) and Cauchy's inequalities, also in $p$ for its derivative. Changing the ordinary cycle length costs $O(1)$ there and changing $\xi$ from $d$ to $d+1$ costs $O(1)$ on a slightly smaller disk by the Cauchy estimate in $\xi$. We can separate the changes, since (G7)–(G11) hold for either ordinary profile on the same polydisk. The explicit term with $\log(1-W/\xi)$ has the same bounds on a polydisk of radius a small constant times $d$ in all four variables.

For the two gamma terms in $\mathcal A$, both the functions and their $p$-derivatives have modulus $O(d)$ on a possibly reduced polydisk of radius a constant times $d$, also allowing $\xi$ to vary there. To check this, write $\psi=\Gamma'/\Gamma$. Differentiating the convergent series for $\psi'$ gives

```math
|\psi'(1+sp)|\le K/(1+dp),\qquad
 |\psi''(1+sp)|\le K/(1+dp)^2
```

when $|s-d|\le d/3$, by comparison with integrals. The same holds for $1-p$. Hence

```math
\beta''(s)=p^2\psi'(1+sp)+(1-p)^2\psi'(1+s(1-p))
                    +s^{-2}-\psi'(1+s),\qquad
  |\beta''(s)|+|\partial_p\beta''(s)|\le K/d .
```

For example the differentiated $p^2$ term costs $O(p/(1+dp)+dp^2/(1+dp)^2)$. The second $N$-derivative of the other gamma term has the same bound $K/d$. Both differences vanish at arguments 0 and 1 in their scalar variables $H,N$ respectively. A bound on the second derivative therefore bounds the derivative at 0 by $O(1/d)$, and the stated $O(d)$ bounds follow by integrating twice. This proves the assertions including $p=0,1$. By Cauchy in $\xi$, changing the size parameter by one costs $O(1)$, also for the $p$-derivative.

Finally the length term in $\mathcal A$ has modulus $O(d\log d)$ in that polydisk and changes by $O(\log d)$, by Cauchy in $\xi$ and linearity in $r$. For $k\ge2$ this gives the required bounds since $d^{1-k}\log d\le\mathcal L^{1-k}$. For $k=1$ the linear coefficient of the bracket is $-1/S-\log(1-1/S)=O(d^{-2})$, with derivative in $\xi$ of order $O(d^{-3})$. The length term is independent of $p$. This proves (G15).

## 5. Taking the logarithm after the diagonal

Define real coefficients

```math
g_h=[t^h]\log\Big(\sum_{j=0}^{Q}U_j t^j\Big)
                     \quad(1\le h\le Q)
```

formally, using (G14). We claim there is a small absolute $a_0>0$ such that for $1\le h\le a_0\mathcal L$

```math
\begin{aligned}
 |g_h|+|\partial_p g_h|&\le K^h \mathcal L^{1-h},\\
 |\Delta g_h|+|\partial_p\Delta g_h|&\le(K^h/d)\mathcal L^{1-h}.
 \end{aligned}                                                              \tag{G16}
```

Here $\Delta$ has the two meanings of (G15). Moreover (6), (9) give

```math
g_h(1-p)=(-1)^h g_h(p),\qquad g_1=\frac{m-1+f}{d}(1-2p).            \tag{G17}
```

Indeed $R_h$ is even about $1/2$, and $\eta_1=1$.

### 5.1. Connected terms

We give the argument for this logarithm, since an ordinary absolute bound on the diagonal would lose the factor $\mathcal L^{1-h}$. For an interaction of type $(\alpha,\gamma)$ put $k=|\alpha|+|\gamma|$. It has $k\ge1$ ordered slots, in four ordered groups. On $h$ labelled vertices with two possible colors, the rules are as follows.

* The $\gamma_1$ primary slots require vertices of color 1 and the $\gamma_2$ primary slots vertices of color 2. Over all interactions together, each vertex is used in a primary slot exactly once.
* The $\alpha_1,\alpha_2$ secondary slots may use any vertices of their respective colors, with repetitions allowed, including vertices in primary slots of the same interaction.
* Multiply the coefficients $F_{\alpha,\gamma}$ over interactions. Sum over ordered lists of $s$ interactions with the factor $1/s!$, over vertex colors and slot assignments, and divide by $h!$.

For $n_0$ vertices of color 1 and $v$ of color 2, the choices of colors and primary assignments give $\binom{h}{n_0}n_0!v!=h!$ if the primary counts match, and zero otherwise. Secondary slots in an interaction give $n_0^{\alpha_1}v^{\alpha_2}$. Thus the sum is precisely the coefficient $U_h$ in (G14), including the empty case $h=0$. For $h\le a_0\mathcal L$, the Taylor expansions are absolutely convergent by (G15) with $a_0$ small; an explicit bound is given below. One may also truncate the types and the list length for the coefficient calculations before taking absolutely convergent limits.

Connect each interaction to its incident vertices. Every component has at least one vertex, as no constant type is present. All rules restrict independently to the components. Partitioning the vertex labels between the components and interleaving their lists gives the multinomial factors canceled by $1/h!$ and $1/s!$, while forgetting the order of the components gives the exponential series. More explicitly an ordered collection of components on $h_j$ vertices with $s_j$ interactions can be assembled in $h!/\prod h_j!$ choices of labels and $s!/\prod s_j!$ interleavings. An assembly with $b$ components is counted $b!$ times in this order. Thus the logarithm $g_h$ is the sum restricted to connected incidence graphs. For every such term,

```math
\sum_{\text{interactions}} (k-1)\ge h-1.           \tag{G18}
```

This follows by counting the $h+s$ nodes and at least $h+s-1$ edges, including any repeated incidences.

### 5.2. Absolute estimates with a marker

For $1\le h\le a_0\mathcal L$ introduce the real marker $x=c_0\mathcal L/h\ge1$, with $c_0>0$ small and $a_0\le c_0$. Replace each interaction weight by $K^k\mathcal L^{1-k}x^{k-1}$. The full sum of the resulting nonnegative terms, including disconnected terms, is at most

```math
(h+1)h^{-h}\exp\left\{\sum_{k\ge1}\binom{k+3}{3}
                             K^k\mathcal L^{1-k}x^{k-1}h^k\right\}
                   \le(h+1)h^{-h}e^{K_1 h}.                               \tag{G19}
```

For the first inequality use the diagonal expression with $n_0,v\le h$, and bound each coefficient of total degree $h$ by evaluating at $Z=W=h$ and dividing by $h^h$. The binomial counts the four-slot types. Choose $c_0$ so that $Kc_0<1/2$. The second inequality follows by summing a geometric series with its cubic factor. The same estimate with a changed $K_1$ holds after inserting $1+s+s^2$ in the contribution with $s$ interactions, since $1+s+s^2\le 4^s$ for $s\ge0$.

By (G18) the original connected sum is bounded by (G19) times $x^{1-h}$, which is at most $K_2^h\mathcal L^{1-h}$. The derivative in $p$ costs at most $s$ choices of the differentiated interaction by (G15). For either change $\Delta$, the product difference telescopes with $s$ choices of a changed factor, costing $1/d$ there. Differentiating adds at most $s$ choices, also when the changed factor is differentiated. The same nonnegative majorant with $1+s+s^2$ proves (G16), including absolute convergence of the operations. The formal coefficients of the logarithm through order $h$ depend only on $U_0,\ldots,U_h$; there is no need to sum diagonal terms with larger indices in this argument.

## 6. A relative approximation and the phase

For comparisons use a common cutoff $H_*=\lfloor a\mathcal L\rfloor$, where $a>0$ is an absolute constant smaller than $a_0/2$ and small compared with the constants in (G16). This cutoff is also used for the child when comparing two sizes. In the range (G5) up to $m\log d+2$ we have

```math
1/2\le u\le d\exp(-C_1\sqrt{\log d}),\qquad
         u/\mathcal L\longrightarrow0 .                                   \tag{G20}
```

The lower bound follows from $\log(1-1/m)=-1/m+O(1/m^2)$; the upper bound is immediate. Define

```math
T_p=-u R_1(p)e^{-i\pi p},\qquad
     P_r(t)=\sum_{h=1}^{H_*}g_h(p)t^h,\qquad
     \phi_r(p)=\pi mp+\operatorname{Im}P_r(T_p).
```

Then, for every fixed $N_1>0$,

```math
F_r(p)e^{-\operatorname{Re}P_r(T_p)}
                        =\sin\phi_r(p)+o(d^{-N_1})                         \tag{G21}
```

uniformly in $p$, profiles and lengths in this range.

Indeed $Z_r=\sum_{h=0}^{Q}U_h T_p^h$. By (G12), $0<\eta_h\le1$ for integer $h\ge1$, and $1\le R_h\le 2\cdot4^h$ from (21), the terms with $h>H_*$ are bounded in total by $2(Ku/H_*)^{H_*}$ for large $d$. The Taylor coefficients of $\exp P_r(t)$ through order $H_*$ coincide with $U_h$. On $|t|=H_*$, (G16) gives $|P_r(t)|\le K H_*$ by the choice of $a$. Thus the tail of this exponential at $T_p$, where $|T_p|\le8u$, is at most $2e^{K H_*}(8u/H_*)^{H_*}$. Both tails are bounded by $\exp(-c_1d/\sqrt{\log d})$ for some $c_1>0$, as $\log(H_*/u)\ge C_1\sqrt{\log d}-\log\log d+O(1)$. At $T_p$, $|P_r(T_p)|\le K u=o(d/\sqrt{\log d})$. This gives the required relative precision after division by the exponential, including the contour error of (G4).

For the linear term put $b_d(p)=g_1(p)R_1(p)$. By (21)–(22),

```math
b_d(p)=(1-2p)\big((1+f/d)e^{\mathcal H(p)}+o(1)\big),\qquad
        |\partial_p\log R_1|\le K\log d.                                   \tag{G22}
```

In a comparison between sizes, the ratio of the child's $R_1$ to the parent's is $1+O(1/d)$, since their log difference is a second difference of $\beta(s)$, bounded in §4.1.

We now derive

```math
\begin{aligned}
  \phi_r(p)&=\pi mp+u b_d(p)\sin(\pi p)+O((u^2/\mathcal L)w(p)),\\
  \partial_p\phi_r(p)&=\pi m+O(u\log d),\\
  \phi_{r+2}(p)-\phi_r(p)
     &=-(2/m-1/m^2)u b_d(p)\sin(\pi p)
                   +O((u^2/(d\mathcal L))w(p)),\\
  \phi^{\rm child}_{r+1}(p)-\phi_r(p)&=\pi p+o(\sin(\pi p)).
 \end{aligned}                                                             \tag{G23}
```

As usual an error with a vanishing factor is a uniform bound, with exact zero at the zeros of the factor.

For the first line, the $h$-th term in the phase after $\pi mp$ is

```math
(-1)^{h+1}g_h(p)(uR_1(p))^h\sin(h\pi p).
```

For even $h$, $|\sin(h\pi p)|\le h\sin(\pi p)|\cos(\pi p)|\le2h w(p)$. For odd $h$, (G17) and the derivative in (G16) give a factor $|1-2p|$ in the bound on $g_h$; use $|\sin(h\pi p)|\le h\sin(\pi p)$. Both arguments work for $\Delta g_h$ as well. Summing the geometric majorant from $h=2$ proves the first line. Differentiate the exact terms using (G16), (G22); the resulting sum is $O(u\log d)$ by (G20). For the length change the factor $u^h$ is multiplied by $(1-1/m)^{2h}$, changing it by at most $2h/m$ in relative units. The $g_1$ term is unchanged in its coefficient. Use the second line of (G16) on the other coefficient differences. The geometric sum from $h=2$ now gives the error in the third line.

For the child, $m'=m+1,\ d'=d+1,\ r'=r+1$. Subtracting logarithms gives $\log(u'/u)=O((\log d)/d)$ since $r\le m\log d+2$. Together with the second-difference estimate for $R_1$ this gives

```math
\left|\Big(\frac{u'R_1^{\rm child}}{u R_1}\Big)^h-1\right|
                   \le K h(\log d)/d\qquad(h\le H_*).
```

The upper bound on $h$ makes the exponential of the log change bounded. By (G16) the total phase change apart from $\pi p$ is $O(u(\log d)w(p)/d)=o(\sin(\pi p))$. This last step uses the coefficient comparison for *the whole logarithm*. The separate quadratic errors in the first line of (G23) can grow without bound.

## 7. Zeros, motion and comparison

By (G20), (G23) the phase is strictly increasing, with derivative $\pi m(1+o(1))$, and it runs from $0$ to $m\pi$. The $m$ half-integer multiples of $\pi$ give alternating signs by (G21). There is a zero in each of the $m-1$ intervening intervals. Together with $p=0,1$, these give $d$ distinct zeros of the degree-at-most-$d$ polynomial (2), so all are simple and there are no others. The nonvanishing of that polynomial also follows from the alternating signs. The simple zero at $p=0$ gives degree $d-1$ in $t$, and $p=1$ gives its simple zero at $t=0$. For the interior zeros in increasing order,

```math
\phi_r(p_k(r))=k\pi+o(d^{-N_1})\qquad(1\le k<m)                 \tag{G24}
```

for every fixed $N_1$, by (G21) and their half-integer phase brackets. At $x_k=1/2$, symmetry (3) gives the exact central zero and (G17) the exact phase.

For all other indices $w(x_k)\ge2/m^2$. Apply the mean value theorem to the first two lines of (G23) between $x_k$ and $p_k(r)$, using (G22), (G24) and $u/\mathcal L=o(1)$. This yields

```math
p_k(r)-x_k=-\frac{u b(x_k)\sin(\pi x_k)}{\pi m}(1+o(1)).
```

In particular $|p_k(r)-x_k|=O(u w(x_k)/m)=o(w(x_k))$. The signed factor $(1-2p)\sin(\pi p)$ is Lipschitz, and $e^{\mathcal H(p)}$ is uniformly continuous and bounded below by 1. It follows that $b_d(p_k(r))\sin(\pi p_k(r))=b(x_k)\sin(\pi x_k)(1+o(1))$. Compare the phases for $r$ and $r+2$ at the old zero by the third line of (G23), and apply the mean value theorem to $\phi_{r+2}$ between the old and new zeros. We obtain

```math
p_k(r+2)-p_k(r)=\frac{2u b(x_k)\sin(\pi x_k)}{\pi m^2}(1+o(1)).
```

Both estimates are relative since the phase errors in (G24) are smaller than either principal term, using $u\ge1/2$ and $w(x_k)\ge2/m^2$. The signs give the stated directions and sides. For the larger lengths Theorem B applies, including convergence as $r\to\infty$.

Finally, take $C=2C_1$ in (G1). For large $d$ this allows (G5) for both the parent and the child. In the range $r\le m\log d$ the corresponding child satisfies $r+1\le (m+1)\log(d+1)+2$. The common cutoff $Q=\lfloor\epsilon d\rfloor$ used for both profiles changes the child's contour ratio by $O(1/d)$ from the separate choice. All estimates hold with that cutoff, taking $C_1$ sufficiently large for $Q\ge\epsilon(d+1)/2$. The common $H_*$ likewise meets the smaller constant requirements for both. At a parent zero $p=p_k(r)$, $p,1-p\ge1/(2m)$ by the displacement estimate and $w(x_k)\le\pi\min(x_k,1-x_k)$. The last line of (G23) and (G24) place the child's phase at this $p$ strictly between $k\pi$ and $(k+1)\pi$, with distances at least $\pi/(4m)$ for large $d$. These dominate the errors in the two corresponding child phases in (G24). Strict increase therefore gives strict interlacing. This proves Theorem G. $\square$
