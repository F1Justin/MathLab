# A uniform linear length bound and the effect of the Jack parameter

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Use the two-parameter normalization of [BT-WINDOW.md](BT-WINDOW.md). Thus

```math
n=\ell(\mu),\quad d=|\mu|,\quad m=d-1,\quad H=2g,\quad
 r=d+n-2+H,\quad p=(1-t)^{-1},\quad f=\#\{i:\mu_i=1\}.
```

For $b\in\mathbb R\setminus\{-1,0\}$ let $\alpha$ be $1+b$ if $|1+b|\le1$, and $1/(1+b)$ otherwise. This reduction preserves all roots by (M5). We also use $\alpha=1$ with even $H$ for ordinary one-parameter monotone Hurwitz numbers. Put

```math
\lambda=r/m,\qquad u=d(1-1/m)^r,\quad \eta=(1+\lambda)u/d,\quad
 x_k=k/m,\quad \mathcal H(p)=-p\log p-(1-p)\log(1-p),
 \qquad b_*(p)=(1+f/d)(1-2p)e^{\mathcal H(p)}
```

with endpoint entropy zero. No restriction is imposed on the number of parts.

**Theorem Q.** There are absolute constants $C,d_0$ such that if $d\ge d_0,\ r\ge Cm$, then for every profile and every admissible real $b$, the $bt$-monotone Hurwitz polynomial has degree $d-1$ with a simple zero at 0 and simple negative zeros. The negative zeros strictly interlace those of every $\mu+e_i$ at the same $b,H$. In increasing $p$-order the zeros $p_{k,b}(H)$, $1\le k<m$, lie to the left of $x_k$ for $k<m/2$, and to its right for $k>m/2$. Every such root moves strictly toward $x_k$ on increasing $H$ by one, i.e. increasing genus by $1/2$. The central zero when present stays at $1/2$. If $d\to\infty,\ r/d\to\infty$, uniformly over the parameters, profiles and all noncentral indices,

```math
\begin{aligned}
 p_{k,b}(H)-x_k
        &=-\frac{u b_*(x_k)\sin(\pi x_k)}{\pi m}(1+o(1)),\\
 p_{k,b}(H+1)-p_{k,b}(H)
        &= \frac{u b_*(x_k)\sin(\pi x_k)}{\pi m^2}(1+o(1)).
 \end{aligned}                                                       \tag{Q1}
```

The first-order distribution alone loses the deformation parameter. The next comparison retains it. Write $p_k^\circ(j)$ for the root of the ordinary one-parameter polynomial at **integer genus** $j$.

**Theorem R.** Under the same linear length condition, increasing $C,d_0$ if necessary, let $j=\lfloor H/2\rfloor,\ \epsilon=H-2j$. Uniformly for all noncentral indices,

```math
\frac{p_{k,b}(H)-p_k^\circ(j)}
        {p_k^\circ(j+1)-p_k^\circ(j)}
            =\frac{\epsilon-1+\alpha}{2}
                       +O(\eta+1/d).                                \tag{R1}
```

In particular when $d\to\infty,\ r/d\to\infty$, one relative displacement recovers the reduced parameter up to $o(1)$ with the parity specified, including the roots nearest the endpoints and the center. At bounded sufficiently large $\lambda$, the empirical distribution and the leading scaled spacings are the same as for the ordinary profiles of the same sizes at genus $j$. More precisely, under (J1) of [INVERSE.md](INVERSE.md), with its cycle frequencies and sufficiently large lower bound on $\lambda$, (J2) and (J6) hold for any sequence of admissible deformation parameters. The inverse conclusion about the limiting length parameter and all fixed cycle frequencies remains valid. The symbol $\alpha$ here is the reduced Jack parameter, separate from the cycle frequencies $\alpha_i$ there.

The proof uses the exact rectangle formula, the contour estimate (P12) of [RECTANGLES.md](RECTANGLES.md), and the elementary connected-coefficient argument (G18)–(G19) of [POWER-WINDOW.md](POWER-WINDOW.md). Only the last distribution assertion uses Theorem J.

## 1. Near-axis coefficients

Write $A_j,B_j,a_j$ as in (M9), (M11), and put $R_h=B_{m-h}/B_m$. We will use an integer $Q=\lfloor\delta d\rfloor$, with a sufficiently small absolute $\delta>0$; for an edge the same cutoff is used for both sizes. For $0\le h\le Q,\ j=m-h$, define $S_h^\alpha$ by

```math
[(1-jz)C_\mu(z,p;\alpha)]_{z=1/j}
                       =A_j(p)a_m(\alpha) S_h^\alpha(p).           \tag{Q2}
```

This is an identity at generic parameters and determines the continued coefficients. Actual pole orders may change at special parameters. At a generic parameter the pole is at most simple since it requires a column of length $j+1>d/2$. The following formula also gives holomorphy of $S_h^\alpha$ in a disk containing $[-1,1]$.

Allow $\xi,N$ to be independent complex variables with $|\xi-d|,|N|\le\delta_0d$, where $\delta_0>0$ is small and $\delta$ is much smaller. Write

```math
j=\xi-1-N,\quad
    C_\tau^0=C_\tau(1/j,p;\alpha),\qquad
    C_\tau^+=C_\tau\left(\frac1{j+2\alpha},
                        \frac{jp+\alpha}{j+2\alpha};\alpha\right).
```

For a subset $B$ of the labelled ordinary cycles $I$ and an integer $i\ge0$, let $q=|\mu_B|+i$. For $1\le q\le Q$ put

```math
A_{B,i}=
 \begin{cases}
   (C_{\mu_B}^+-C_{\mu_B}^0)/\alpha,&i=0,\\
   \displaystyle\frac1{i!}\sum_{\rho\in S_i}
       (-2)^{\ell(\rho)}\alpha^{\ell(\rho)-1}
                    C_{\mu_B\sqcup\rho}^+,&i>0 .
 \end{cases}                                                        \tag{Q3}
```

Put $W_B(Z)=\sum_i A_{B,i} Z^{|\mu_B|+i}$ over the allowed indices. Use the polynomial sum over pairwise disjoint nonempty subsets of $J\subseteq I$, including the empty family:

```math
\mathcal Z(J)=\sum_{\mathcal B}\prod_{B\in\mathcal B}W_B(Z),\qquad
   \Xi(N;Z)=e^{Z+W_\varnothing(Z)}\mathcal Z(I).
```

Then at $\xi=d$

```math
S_h^\alpha(p)=\frac{\Gamma(d+\alpha)}{\Gamma(d+\alpha-h)}
                         [Z^h]\Xi(h;Z).                             \tag{Q4}
```

In fact use (P9)–(P10) at $l=1,\ M=j+1,\ c=j$. Only the linear term of (P10) contributes to the pole. The rectangle factor is $A_j a_j$, and the power sums become monomials in one variable. The remaining degree $h$ records the exponential $e^Z$, the ordinary block sizes and the marked letters. Distribution of the $i$ marked letters gives the local factorial divisors as in (P8)–(P9). This yields $\Xi$, and $a_j/a_m=\Gamma(d+\alpha)/\Gamma(d+\alpha-h)$. In particular

```math
S_0^\alpha=1,\qquad
 S_1^\alpha=(m-1+f)(1-2p)\frac{m+\alpha}{m-1+2\alpha},\qquad
 S_h^\alpha(1-p)=(-1)^h S_h^\alpha(p).                              \tag{Q5}
```

Use (N2), or simply the degree-one terms in (Q3). The parity follows from (Q2) and (M3), as in Theorem N. It holds by continuation for these coefficient polynomials of degree at most $h$ in $p$.

### 1.1. A saving for changes of the deformation parameter

For $|\alpha|\le2,\ |p|\le2$, the activities in (Q3) are holomorphic in the indicated parameters, with

```math
|A_{B,i}|+d|\partial_\alpha A_{B,i}|
                     \le K^q q^a d^{1-q-a},
           \qquad a=\ell(\mu_B).                                    \tag{Q6}
```

Here and below $K$ denotes absolute constants that may change. To prove the estimate, use (P13) with $|\alpha|\le3$ and a slightly enlarged $p$-disk. A block with $a'$ total cycles has bound

```math
M_{q,a'}=K^q q^{a'-1}d^{2-q-a'} .
```

Its first possible length is $q+a'-2$, whose coefficient is independent of $\alpha$ by (M3). After that length the whole remainder has bound $K^q(q/d)M_{q,a'}$: apply (P13) first on a circle of radius $c_0/(2q)$ in the series variable, then take the Cauchy bounds from degree $q+a'-1$ onward at modulus $O(1/d)$. The same bounds on a smaller domain hold for the $p$ derivative and for derivatives with respect to the series variable measured in units $1/d$, by Cauchy's inequalities.

For $i=0$ consider the analytic function of $w$

```math
C_{\mu_B}\left(\frac1{j+2w},\frac{jp+w}{j+2w};\alpha\right)
```

on a disk of radius a small constant times $d$. The difference quotient in (Q3) is its difference between $w=\alpha$ and $w=0$ divided by $\alpha$. Its leading length supplies a linear coefficient in $w$ independent of $\alpha$ with magnitude at most $K^q M_{q,a}/d$. All further powers of $w$ cost at most $K^q M_{q,a}/d^2$ after division for $|\alpha|\le 5/2$; the length remainder costs at most $K^q q M_{q,a}/d^2$. This proves the desired magnitude and derivative bounds by Cauchy in $\alpha$, also at zero.

For $i>0$, write $b'=\ell(\rho)$. The terms with $b'=1$ have no explicit parameter power, and once again the leading length at $w=0$ is independent of $\alpha$, while a shift and the higher lengths cost at most an additional $K^q q/d$. For $b'\ge2$ use $M_{q,a+b'}=M_{q,a+1}(q/d)^{b'-1}$. The marked factors are bounded by $6^q$ on the larger $\alpha$-disk, and the permutation sum is an average. Absorb fixed powers of $q$ into $K^q$. These bounds prove (Q6).

Consequently the sum of the left side of (Q6) for fixed $q$ is at most $K^q d^{1-q}$, or $K^q d^{-q}$ when a specified ordinary cycle must be used. Indeed there are at most $(d+1)^a/a!$ choices of the cycles, or $(d+1)^{a-1}/(a-1)!$ with the specified cycle, and $i$ is then forced. Summation costs at most a constant to the power $q$.

### 1.2. Logarithms and the diagonal

For $|Z|\le c d$, with absolute $c>0$ sufficiently small, the logarithm vanishing at $Z=0$ satisfies

```math
|\log\Xi|\le Kd,\qquad |\partial_\alpha\log\Xi|\le K,\qquad
 |\log\Xi_I-\log\Xi_{I\setminus\{i\}}|\le K .                         \tag{Q7}
```

Indeed (Q6) gives $\sum_{B\ni i}2^{\ell(\mu_B)}|W_B|\le1/2$ there. The identity

```math
\frac{\mathcal Z(J)}{\mathcal Z(J\setminus\{i\})}
   =1+\sum_{i\in B\subseteq J} W_B
                 \frac{\mathcal Z(J\setminus B)}{\mathcal Z(J\setminus\{i\})}
```

shows inductively that each quotient on the left is within $1/2$ of 1, since the quotient on the right is a product of at most $\ell(\mu_B)-1$ inverse ratios on smaller sets. This proves the first and last bounds after summing logarithms. For the middle bound use

```math
\partial_\alpha\log\mathcal Z(I)
       =\sum_{\varnothing\ne B\subseteq I}(\partial_\alpha W_B)
                                       \mathcal Z(I\setminus B)/\mathcal Z(I)
```

and the derivative in (Q6). The free exponential factors satisfy the same bounds directly. Also the series in (Q4) is coefficientwise majorized in absolute value by $\exp(\sum_{q=1}^Q K^q d^{1-q}Z^q)$ by ignoring disjointness in the unordered sum. Evaluating this majorant at $Z=h/(2K)$, using a larger $K$ if necessary for the gamma ratio, gives

```math
|S_h^\alpha|/d^h\le (K/h)^h\qquad(1\le h\le Q).   \tag{Q8}
```

For the moment consider the length range

```math
\lambda_0\le\lambda\le K_1\log(2d),\qquad
        \mathcal L=d/(1+\lambda),                                   \tag{Q9}
```

where $K_1$ is a fixed sufficiently large absolute constant from Theorems M,N, and $\lambda_0$ will be chosen large. In this range $d^{-2K_1}\le u\le d e^{-\lambda}$ for all large $d$. For comparisons we can use the same $\mathcal L$ up to a bounded factor. Write

```math
\begin{aligned}
 \eta_h&=\exp\left(r[\log(1-h/m)-h\log(1-1/m)]\right),\\
 U_h^\alpha&=\eta_h\frac{S_h^\alpha}{d^h}\frac{R_h}{R_1^h},
 \qquad
 g_h^\alpha=[z^h]\log\left(\sum_{i=0}^Q U_i^\alpha z^i\right).
 \end{aligned}
```

Here $z$ in the logarithm is formal and $U_0^\alpha=1$. The following estimates hold at $0\le p\le1,\ |\alpha|\le 3/2$, for $1\le h\le c_2\mathcal L$ with an absolute small $c_2$:

```math
\begin{aligned}
 |g_h^\alpha|+|\partial_p g_h^\alpha|
                 &\le K^h\mathcal L^{1-h},\\
 |\nabla g_h^\alpha|+|\partial_p\nabla g_h^\alpha|
                 &\le K^h\mathcal L^{1-h}/d.                         \tag{Q10}
 \end{aligned}
```

The symbol $\nabla$ denotes any one of $\partial_\alpha$, a length increase by one, or the change to $(d+1,\mu+e_i,r+1)$. At $h=1$, $g_1^\alpha=S_1^\alpha/d$ is independent of length. For all $h$ the parity in $p$ is $(-1)^h$.

Here are details justifying the diagonal estimates. For $S=\xi-1,\ \beta(s)=\log B_s(p)$ continued using the gamma formula (M9), set

```math
\begin{aligned}
 \mathcal F(N;Z)={}&\log\Xi(N;Z)
       +r[\log(1-N/S)-N\log(1-1/S)]\\
 &+\log\Gamma(\xi+\alpha)-\log\Gamma(\xi+\alpha-N)-N\log\xi\\
 &+\beta(S-N)-\beta(S)-N[\beta(S-1)-\beta(S)] .
 \end{aligned}                                                       \tag{Q11}
```

Use branches real on positive real arguments in the gamma expressions. Then $U_h^\alpha=[Z^h]\exp\mathcal F(h;Z)$ at $\xi=d$. The coefficients of $N^a Z^b$ in $\mathcal F$ obey the bounds on the right of (Q10) with $h$ replaced by $k=a+b\ge1$, including both derivative bounds and all changes. There is no constant term. For $\log\Xi$ this is (Q7) and Cauchy on disks of radii proportional to $d$ in $N,Z,\xi$, with a fixed-radius disk for $p$. For an edge, compare the ordinary profiles first by deleting the cycle that changes length and then vary $\xi$ by one. For the length term use its bound $O(d(1+\lambda))$ on the same disks and its change $O(1+\lambda)$. Its linear coefficient $r[-1/S-\log(1-1/S)]$ is $O((1+\lambda)/d)$ with changes $O((1+\lambda)/d^2)$.

In the second line of (Q11) the second derivative in $N$ is $O(1/d)$, the value at zero is zero, and the value at one is $\log((\xi+\alpha-1)/\xi)=O(1/d)$. Thus the expression is $O(d)$ on the disks, with $\xi$- and $\alpha$-derivatives $O(1)$ there. For the latter one may directly subtract the two digamma functions. On $|s-d|\le d/3$, the last line uses $|\beta''(s)|+|\partial_p\beta''(s)|\le K/d$, proved in [POWER-WINDOW.md, §4.1](POWER-WINDOW.md) by the series for the digamma derivative. It vanishes at $N=0,1$, giving the same $O(d)$ bounds, including $\partial_p$. Cauchy in $\xi,N,Z$ proves the coefficient estimates, using $d^{1-k}(1+\lambda)\le\mathcal L^{1-k}$ when $k\ge2$.

For completeness the connected-coefficient argument of (G18)–(G19) now needs only one vertex color. A term of type $(a,b)$ uses $a$ ordered auxiliary slots and $b$ ordered primary slots. On $h$ labelled vertices the primary slots of a list of terms use each vertex exactly once, and each auxiliary slot uses an arbitrary vertex with repetition. Dividing by $h!$ and the list length factorial gives $[Z^h]\exp\mathcal F(h;Z)$: the primary assignments cancel $h!$ and the auxiliary choices implement the powers of $N=h$. Splitting the incidence graph of vertices and terms into connected components gives the exponential of the connected sum by the multinomial rule for both label assignments and list interleavings. The logarithm therefore uses just connected graphs. Each satisfies $\sum(k-1)\ge h-1$, by counting edges with multiplicity. Mark a type of size $k$ by $x^{k-1}$ with $x=c_3\mathcal L/h\ge1$. The full marked absolute sum is bounded by

```math
h^{-h}\exp\left(\sum_{k\ge1}(k+1)K^k\mathcal L^{1-k}x^{k-1}h^k\right)
                   \le h^{-h} e^{K' h}
```

for $c_2\le c_3$ sufficiently small. This comes from evaluating at $Z=h$ after taking the coefficient majorant. Divide by $x^{h-1}$ for the connected sum. A derivative or telescoping difference marks one term for the $1/d$ gain, and a $p$-derivative marks at most one more. The resulting quadratic list factors are absorbed by enlarging $K'$, as in (G19). This proves (Q10), with absolute convergence for the coefficient operations.

## 2. Combining the two ends of the content range

For a fixed real parameter $\alpha_0\in[-1,1]$, use the circle in (P11) about it. Define $L_H$ by (M13) with cutoff $9/10$ in place of $2/3$. In particular if $|\alpha_0|<9/10$, use only $a_m(\alpha)$ on the whole disk. Otherwise use both terms. Bound (M15) applies unchanged at the center. Let

```math
Z(\alpha)=\sum_{h=0}^{Q}(-1)^h(1-h/m)^r S_h^\alpha(p)R_h(p)e^{-\mathrm i\pi hp}.
```

We claim that at the real center, now writing $\alpha=\alpha_0$, one has

```math
\begin{aligned}
 \frac{(-1)^m m^{-r}c_{\mu,H}(\alpha,p)}{B_m(p)L_H(\alpha)}
   &=\Im\left[e^{\mathrm i\pi mp}
          \left(Z(\alpha)+\omega[Z(1/\alpha)-Z(\alpha)]\right)\right]
                       +O(e^{K d-c_4 r}),\\
 \omega&=\frac{(-\alpha)^H a_m(1/\alpha)}{L_H(\alpha)}
                        \qquad (|\alpha|\ge9/10).
 \end{aligned}                                                       \tag{Q12}
```

When $|\alpha|<9/10$ the term with $\omega$ is omitted. At a removable value take the indicated combination by continuity, including division of numerator and denominator on the left by $(1-\alpha)^\epsilon$ when necessary. The constant $c_4>0$ is absolute.

To prove the formula, first use a complex parameter on the small circle. Move the coefficient contour in (M2) to modulus $1/L$, where $m-Q-3/4\le L\le m-Q-1/4$ and $L$ has distance at least $d^{-4}$ from every content modulus. Such a choice exists by counting at most $d^2$ moduli. On this contour (P12) gives $|C_\mu|\le d^{-d}e^{K d}$. Division by $m^r$ in the resulting coefficient bound gives the additional factor $(L/m)^r\le e^{-c_4r}$. Only long columns and rows are crossed, since for an interior box $i,j\ge2$, $i+j-2\le d/2$. All poles crossed are simple under (P11).

Exactly the columns $m-h,\ 0\le h\le Q$, occur; (Q2) gives their contributions with $A_{m-h}$ from (M9). A row contribution equals the analogous column term at $1/\alpha$ multiplied by $(-\alpha)^H$, by (M5). There is no crossed row for $|\alpha_0|<9/10$, upon taking $\delta$ sufficiently small. Otherwise every crossed row has index $m-h,\ h\le Q$. Include also all missing rows in that range and subtract their terms as an error. Each missing term has

```math
|\alpha|^H(1-h/m)^r\le e^{K d}(L/m)^r ,
```

since $|\alpha|>0.89$ and $r-H\le 2d$. The other factors there cost at most $e^{Kd}B_m/d!$ by (Q8), (M9), and $|a_m(1/\alpha)|\le e^{Kd}/d!$. For the last bound all but a bounded number of the factors $k+1/\alpha$ have modulus at least $k/2$, and the remaining ones use (P11).

In the complex parameter argument the pole sum is written with the real sine factors from (M9) multiplied by the analytic coefficients, without an imaginary-part operation. Subtract the indicated sums before applying the maximum modulus principle. The singularities of the two terms at $-1$ are removable in their sum since $S_h^\alpha$ is regular and the two parameters coincide there. At $+1$ the numerator difference vanishes for odd $H$, as do the combined pole terms. Division by $(1-\alpha)^\epsilon$ costs at most $d^{30}$ on the circle. Consequently the bound $e^{Kd-c_4 r}B_m/d!$ for the normalized error before division by $L_H B_m$ holds for the divided difference at the center too. Here $1/B_m\le2\pi\,4^m$ absorbs the original circle integral. Use (M15) at the real center and write the sine sum as an imaginary part. This proves (Q12).

### 2.1. Replacing the pole sums by exponentials

Fix the same integer cutoff $h_*=\lfloor c_5\mathcal L\rfloor$ for each comparison, with sufficiently small absolute $c_5>0$, so $h_*<Q$ and (Q10) applies. Put

```math
T_p=-uR_1(p)e^{-\mathrm i\pi p},\qquad
               P_\alpha=\sum_{h=1}^{h_*}g_h^\alpha(p) T_p^h .
```

Then for $|\alpha|\le 3/2$,

```math
Z(\alpha)=e^{P_\alpha}+O(e^{-c_6d}),\qquad |P_\alpha|\le Ku.   \tag{Q13}
```

Indeed $Z=\sum_{h\le Q}U_h^\alpha T_p^h$. By (Q8) and (M9), the tail above $h_*$ is bounded by $2(Ku/h_*)^{h_*}$. The coefficients of the exponential through $h_*$ are the same. Its tail at $T_p$ is at most $2 e^{K h_*}(Ku/h_*)^{h_*}$ by (Q10) applied on the circle of radius $h_*$ in the argument of the polynomial exponent. As

```math
\log(h_*/u)\ge\lambda-\log(1+\lambda)+\log(c_5/2),
```

these tails are $O(e^{-c_6d})$ for a fixed $c_6>0$ when $\lambda_0$ is sufficiently large. The geometric sum of (Q10) gives the other bound. By Cauchy in the parameter, the error in (Q13) has derivative $O(e^{-c_6d})$ for $|\alpha|\le5/4$. This last fact allows use of (Q13) inside the difference in (Q12) as the parameters coalesce.

For $9/10\le|\alpha|<1$ put $x=|\alpha|,\ \zeta=1-x$, and $\Delta P=P_{1/\alpha}-P_\alpha$. From the proof of (M15),

```math
|\omega|\le \frac1{e^{H\zeta/2}-1}.
```

Thus multiplying the difference of the errors in (Q13) by $\omega$ costs only $O(e^{-c_6d}/H)$ by the derivative bound. For the exponents themselves the parameter derivative in (Q10) gives

```math
\begin{aligned}
      |\Delta P|&\le K\zeta u/d,\qquad
      |\Im\Delta P|\le K\zeta (u/d)w(p),\\
      |\partial_p\Delta P|&\le K\zeta (u/d)\log(2d),\qquad
                       w(p)=|1-2p|\sin(\pi p).
 \end{aligned}                                                       \tag{Q14}
```

Indeed the even-index sines satisfy $|\sin(h\pi p)|\le2h w(p)$. At odd indices both the coefficient and its parameter derivative have the factor $1-2p$ in the bound, by their parity and their $p$-derivative bounds. Now use $|\sin(h\pi p)|\le h\sin(\pi p)$. For the full complex derivative in $p$, the real derivative of $\log R_1$ is $O(\log(2d))$, as in (H24) of [LINEAR-WINDOW.md](LINEAR-WINDOW.md).

We can therefore take the logarithm near 1 in

```math
\Psi=\log\big(1+\omega(e^{\Delta P}-1)\big),
```

using $\Psi=0$ when no second term is retained. In fact $H\ge r-2d$ and $\zeta|\omega|\exp(K\zeta u/d)=O(1/H)$; hence the argument differs from 1 by $O(u/(dH))$. By (Q14),

```math
|\Psi|\le K u/(dH),\qquad |\Im\Psi|\le K u\,w(p)/(dH),
      \qquad |\partial_p\Psi|\le K u\log(2d)/(dH).                    \tag{Q15}
```

For the middle estimate use that $\omega$ is real and that the imaginary part of $e^{\Delta P}$ is bounded by $e^{|\Delta P|}|\Im\Delta P|$. These bounds extend to the two coalescence parameters since the exponential difference vanishes there and the apparent singularities after normalization are removable, also after differentiation in $p$.

Define the real phase

```math
\Phi_{d,\mu,r,\alpha}(p)
                    =\pi mp+\Im(P_\alpha+\Psi).
```

Choosing $\lambda_0$ large enough to absorb $e^{Ku}$ in (Q12)–(Q13), one obtains for fixed $c_7>0$

```math
\frac{(-1)^m m^{-r}c_{\mu,H}(\alpha,p)}
      {B_m(p)L_H(\alpha)\exp(\Re(P_\alpha+\Psi))}
                              =\sin\Phi_{d,\mu,r,\alpha}(p)+O(e^{-c_7d}).
                                                                    \tag{Q16}
```

The exponential precision is uniform in (Q9). All later comparisons at a prescribed finite list of neighboring sizes or lengths use a common $Q,h_*$. The same proof applies when either cutoff constant is varied by a fixed factor sufficiently close to 1.

## 3. Roots, signs and interlacing

Write $\Phi_r^\alpha$ for the phase of the current profile; let

```math
B_d^\circ(p)=\frac{m-1+f}{d}(1-2p)R_1(p),\qquad
    B_d^\alpha(p)=B_d^\circ(p)\frac{m+\alpha}{m-1+2\alpha}.
```

Uniformly on the interval, $|B_d^\alpha(p)\sin(\pi p)|$ is between constant positive multiples of $w(p)$, and the signed function $B_d^\alpha(p)\sin(\pi p)$ has a uniform Lipschitz constant. For the latter use

```math
\sin(\pi p)|\partial_p\log R_1(p)|\le K       \tag{Q17}
```

from (H24), which follows by integrating the $s$-derivative of $s(\psi(1+sp)-\psi(1+s(1-p)))$ from $s=m-1$ to $m$, with $\psi=\Gamma'/\Gamma$. The bound on that derivative is $K(1+\log((1+s)/(1+s\min(p,1-p))))$ by the series for $\psi'$, giving (Q17). Also $B_d^\alpha(p)=b_*(p)(1+o(1))$ uniformly off its central zero, by (21) of [HIGH-GENUS.md](https://github.com/F1Justin/MathLab/blob/23f29a45ca23a8a3fda24fb6876060787134b6c5/research/phase-twelve/hurwitz/HIGH-GENUS.md) and the explicit rational factor.

The estimates needed below are

```math
\begin{aligned}
 \Phi_r^\alpha(p)&=\pi mp+u B_d^\alpha(p)\sin(\pi p)
                           +O\big(u(\eta+1/(dH))w(p)\big),\\
 (\Phi_r^\alpha)'(p)&=\pi m+O(u),\\
 \Phi_{r+1}^\alpha(p)-\Phi_r^\alpha(p)
       &=-\frac u m B_d^\alpha(p)\sin(\pi p)
                           +O\big((u/d)(\eta+1/H) w(p)\big),\\
 \Phi_{r+1}^{\alpha,\mathrm{child}}(p)-\Phi_r^\alpha(p)
       &=\pi p+O\big((\eta+u/(dH)) w(p)\big).
 \end{aligned}                                                       \tag{Q18}
```

The third line keeps the profile fixed. Its two phases are for half a genus apart. All these estimates also apply to the primary phase $\pi mp+\Im P_\alpha$ alone, with the errors coming from $\Psi$ omitted.

To check (Q18), the $h$-th correction in the primary phase is

```math
(-1)^{h+1}g_h^\alpha(p)(uR_1)^h\sin(h\pi p).
```

The $h=1$ term uses (Q5). The sum from $h=2$ is $O(u\eta w(p))$ by the geometric bound (Q10), using the even and odd estimates of §2.1. Termwise differentiation costs $O(u)$ for the sum starting at 1 by (Q17). For the length change, the power $u^h$ is multiplied by $(1-1/m)^h$, changing it by at most $h/m$ in relative units. Use also the second line of (Q10) on $h\ge2$. This gives the third line for the primary phase. For an edge the child has $m'=m+1,\ d'=d+1,\ r'=r+1$. The log change of $u$ is $O((1+\lambda)/d)$ by its definition, and that of $R_1$ is $O(1/d)$ by the second derivative bound used in (Q11). Thus $(uR_1)^h$ changes by at most $Kh(1+\lambda)/d$ in relative units for $h\le h_*$. Together with (Q10) this gives $O(\eta w(p))$ for the change apart from $\pi p$. Finally (Q15) handles each secondary term separately, including in the half-genus comparison where its parity may change. This proves (Q18).

The phase runs from 0 to $m\pi$, and its derivative is between $\pi m/2$ and $3\pi m/2$ by enlarging $\lambda_0$. At half-integer multiples of $\pi$ the signs in (Q16) alternate. This gives $m-1$ distinct interior zeros. The two endpoints exhaust the remaining degree by (M2)–(M4), so the roots are simple and the transformed $t$-polynomial has the stated degree. Denote each interior root temporarily by $p_k$. Then

```math
\Phi_r^\alpha(p_k)=k\pi+O(e^{-c_7d}).
```

Parity gives the central zero and its exact phase. For all other indices $w(x_k)\ge2/m^2$. The lower bound on $u$ in (Q9) makes any residual exponential error negligible even in the relative estimates at the closest roots.

Using the first two lines of (Q18) at the grid and between it and the root gives

```math
\begin{aligned}
   p_{k,b}(H)-x_k
       &=-\frac{u B_d^\alpha(x_k)\sin(\pi x_k)}{\pi m}
                                (1+O(\eta+1/d)),\\
   p_{k,b}(H+1)-p_{k,b}(H)
       &= \frac{u B_d^\alpha(x_k)\sin(\pi x_k)}{\pi m^2}
                                (1+O(\eta+1/d)).
 \end{aligned}                                                       \tag{Q19}
```

For the second formula use the third line of (Q18) at the old root, and the derivative of the new phase between the two roots. The displacement $O((u/m)w(x_k))$ and the uniform Lipschitz estimate allow the replacement of the signed factor at the old root by the grid value with relative error $O(u/m)$. This also keeps $w(p_k)$ comparable to $w(x_k)$. For all large $d$ the relative errors are below $1/2$ on increasing $\lambda_0$; the inequalities and directions in Q follow. If $r/d\to\infty$, $\eta\to0$ and the first-order factors can be replaced by $b_*$, proving (Q1) in (Q9).

The first formula also gives $p_k,1-p_k\ge1/(2m)$ since $w(x_k)\le\pi\min(x_k,1-x_k)$. The last line of (Q18), applied at this root, places the child's phase strictly between $k\pi$ and $(k+1)\pi$ with margin at least $\pi/(4m)$ by choosing $\eta$ small. This dominates the exponential phase errors at the two child roots, giving strict interlacing.

For lengths above (Q9) Theorems M,N give all the assertions, including (Q1) using $B_{m-1}/B_m\to e^{\mathcal H}$ uniformly. The range can overlap by choosing $K_1$ more than four times the larger of the constants of those theorems, using the just-proved estimates for $\lambda\le (K_1/2)\log(2d)$, and taking $C>2\lambda_0$ in the final statement to ensure both sides of each comparison lie in a valid range. This proves Theorem Q. $\square$

## 4. Comparing with an ordinary genus

To prove Theorem R, first stay in (Q9). A key point in (Q10) is the saving $1/d$ for the parameter derivative. Integrating in the parameter from 1 to $\alpha$ gives

```math
\Im(P_\alpha-P_1)=
     u B_d^\circ(p)\sin(\pi p)\frac{1-\alpha}{m-1+2\alpha}
                      +O\big((u/d)\eta w(p)\big).                    \tag{R2}
```

Indeed the first coefficient difference is exact by (Q5) and the rest follow from the derivative bound and parity. Here $P_1$ denotes the primary exponent evaluated at deformation parameter 1 and the given length $r$, even when $H$ is odd. It is a finite analytic sum, requiring no ordinary word of odd excess.

The ordinary polynomial at genus $j=\lfloor H/2\rfloor$ has length $r-\epsilon$. Its phase uses the primary exponent at 1 for that length, with $\Psi=0$ since the excess is even. By the length comparison for primary phases in (Q18) and (R2),

```math
\Phi_r^\alpha(p)-\Phi_{r-\epsilon}^{1}(p)
     =\frac{u}{m} B_d^\circ(p)\sin(\pi p)
                    (1-\alpha-\epsilon)
        +O\big((u/d)(\eta+1/d)w(p)\big).                            \tag{R3}
```

This uses (Q15) for the phase at $b$, and $u(r-1)=u(r)(1+O(1/d))$. The ordinary phase change for increasing $j$ to $j+1$ is the same calculation with main coefficient $-2$, summing two primary increments. Evaluate these two phase differences at the ordinary root for $j$ and use the respective phase derivatives between roots. Both derivatives are $\pi m+O(u)$. By (Q19) the signed factor can be replaced by its grid value with relative error $O(\eta+1/d)$. Dividing the two root displacements proves (R1), with **additive** error in the ratio even when its main coefficient vanishes.

For larger lengths we can use (N1) directly. For even excess at $\alpha=1$ that proof applies as stated and gives the ordinary polynomial by (M3). The leading factor in its displacement at $j$, relative to the common $q^r$ with $q=1-1/m$, is $q^{-\epsilon}$. The corresponding factor at $b$ is $(m+\alpha)/(m-1+2\alpha)$. Their difference is

```math
\frac{1-\alpha-\epsilon}{m}+O(m^{-2}).
```

The ordinary displacement difference to genus $j+1$ uses $q^{-\epsilon}(1-q^2)=2/m+O(m^{-2})$; the relative errors in the individual displacements from (N1) are $O(1/(mH))$. This gives (R1) in the larger range and proves the parameter-recovery claim.

Finally assume convergence of $r/m$ to a sufficiently large finite $\lambda$ and of the cycle frequencies as in (J1). The ordinary length $r-\epsilon$ has the same limiting ratio. The primary and secondary estimates (Q10), (Q15) show that the phases at $b$ and at the ordinary $j$, divided by $\pi m$, differ by $o(1)$ in $C^1[0,1]$. More explicitly (R3) gives a uniform difference $O(u/d)$ before division, and termwise differentiation with the parameter and length bounds in (Q10) gives $O((u/d)\log(2d))$ there for the derivative difference, using $|\partial_p\log R_1|\le K\log(2d)$.

To relate this ordinary phase to (J7), observe that the generating series (M3) at $\alpha=1$ is exactly the ordinary connected series (1)–(2) of [HIGH-GENUS.md](https://github.com/F1Justin/MathLab/blob/23f29a45ca23a8a3fda24fb6876060787134b6c5/research/phase-twelve/hurwitz/HIGH-GENUS.md), with odd excess absent. Its long-pole coefficients in (Q2) at $\alpha=1$ therefore agree with (6) there, since $a_m(1)=1/d!$. Indeed at that parameter $j>m/2$ still occurs only as a single positive axis content, so the continuation gives the same residue. The primary phase coefficients coincide with the ordinary ones in (J7); we can use the same cutoffs or discard the uniformly negligible tails by (Q10) and (Q17). Thus (J7) gives the same $C^1$ limit here. The quantized phase errors in (Q16) and the mean value theorem on each phase gap (including the endpoints) give (J2) and the identical distribution function (J6). Injectivity in the limiting frequencies and length follows from Theorem J. This proves Theorem R. $\square$
