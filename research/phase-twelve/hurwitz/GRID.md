# The worst Hurwitz target and the last grid error

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Let $\mu$ be a profile of size $d$, put $m=d-1$ and write

```math
r=d+\ell(\mu)-2+H,\qquad H=2g,\qquad x_k=k/m,\quad 1\le k<m .
```

We use $p=(1-t)^{-1}$ and measure the distance of the $k$-th interior root $p_k$ (in increasing order) to $x_k$ in units of the grid spacing $1/m$. For the $bt$-polynomial of Coulter and Do we allow every nonnegative integer $H$ and every real $b\ne0,-1$. Write $\alpha$ for the member of $\{1+b,1/(1+b)\}$ in $[-1,1]$. For the ordinary $t$-polynomial use $\alpha=1$ and only even $H$. These conventions are as in [Theorem Q](BT-LINEAR.md).

All comparisons of targets here are at the same **length** $r$. Thus the genus changes with the number of cycles. For the identity target $1^d$ the two parameters are related by $r=2m+H$.

**Worst target theorem.** There are absolute $C,d_0$ such that for $d\ge d_0$ and integer $r\ge Cm$ the following statements hold for every noncentral index $k$.

* At fixed $b$ the largest $m|p_k-x_k|$ over all profiles is uniquely attained by $1^d$. If $b$ varies as well, the unique joint maximum is at $1^d$ and $b=-2$.
* For the ordinary polynomial the unique maximum over compatible profiles is at $1^d$ for even $r$ and $(2,1^{d-2})$ for odd $r$. The latter maximum is the same as the next even maximum at length $r+1$.

Consequently the worst error for **all** subsequent lengths and all roots reduces exactly to one profile at the first allowed length, with the indicated adjustment to even length for the ordinary case.

## 1. An explicit rounding formula for the threshold

For $\varepsilon>0$ let $R_d(\varepsilon;b)$ denote the least nonnegative integer $R$ for which every profile and every $r\ge R$ with admissible $H$ have the simple roots of Theorem Q and

```math
\max_{1\le k<m} m|p_k-x_k|\le\varepsilon .
```

Use $R_d^{\rm all}$ if all $b$ are allowed and $R_d^\circ$ for the ordinary case. These thresholds concern accuracy. The sufficient length for real-rootedness itself is linear.

Let $\mathcal H(x)=-x\log x-(1-x)\log(1-x)$, with the continuous endpoint convention. On $[0,1/2]$ let

```math
F(x)=\pi^{-1} e^{\mathcal H(x)}(1-2x)\sin(\pi x),\qquad
 \Lambda=F(y)=\max F.
```

Here $y$ is unique, lies strictly between the endpoints and satisfies

```math
\log((1-y)/y)-2/(1-2y)+\pi\cot(\pi y)=0 .
```

Indeed $\log F$ has strictly negative second derivative, and $F$ vanishes at both endpoints. Define

```math
\begin{aligned}
 L&=\log(2\Lambda d/\varepsilon),\qquad B=\pi\varepsilon\cot(\pi y),\\
 T_d(\alpha)&=mL+(B-1/2)L+1/2-\alpha
          -\frac{B}{2}\left(\frac{5y(1-y)}{(1-2y)^2}-1\right).
 \end{aligned}                                                       \tag{1}
```

**Threshold theorem.** For any fixed $\varepsilon>0$, as $d\to\infty$,

```math
\begin{aligned}
 R_d(\varepsilon;b)
      &=\left\lceil T_d(\alpha)+O_\varepsilon((\log d)^2/d)\right\rceil,\\
 R_d^{\rm all}(\varepsilon)&=R_d(\varepsilon;-2),\\
 R_d^\circ(\varepsilon)
      &=2\left\lceil T_d(1)/2+O_\varepsilon((\log d)^2/d)\right\rceil-1 .
 \end{aligned}                                                       \tag{2}
```

The first error is uniform over $b$, even when it depends on $d$. A ceiling containing an error denotes a bound by the two ceilings with that error subtracted and added. They coincide away from a shrinking neighborhood of the rounding boundary. In particular, the coefficient of the additional logarithmic term changes sign at $\varepsilon=\tan(\pi y)/(2\pi)$.

For the ordinary polynomial, [Corollary C](HIGH-GENUS.md) gives $m(L+o(1))$. The proof below keeps the second term of the logarithm of the pole sum. It also resolves a parity effect invisible at the earlier precision.

## 2. Strict comparison of nearby profiles

Use (Q4)–(Q19) from [the linear-length proof](BT-LINEAR.md). In particular put

```math
\lambda=r/m,\quad u=d(1-1/m)^r,\quad
 \eta=(1+\lambda)u/d,\quad \mathcal L=d/(1+\lambda),\quad
 w(p)=|1-2p|\sin(\pi p).
```

Write $f$ for the number of singletons. Compare the proposed maximizing profile, with $f_*$ singletons, to any other admissible profile with the same $d,r$ and parameter. Thus $f_*=d$ or $d-2$ according to the statement, and $\Delta=f_*-f\ge1$. For the ordinary case the parity constraint is $r\equiv d-\ell(\mu)\pmod 2$, so an odd $r$ excludes the identity and there is only one profile with $d-2$ singletons.

First take $\lambda_0\le\lambda\le K_1\log(2d)$ as in (Q9). Each change of a cycle set by deletion or insertion of a single cycle, **holding the external size and length fixed**, changes the logarithm coefficients $g_h^\alpha$ and their first $p$-derivatives by at most

```math
K^h\mathcal L^{1-h}/d,\qquad 1\le h\le h_* .      \tag{3}
```

This is the deletion step of (Q10). To see that it applies apart from an edge comparison, use the subset polynomial of (Q3)–(Q4) on any subset of the cycles, keeping $\xi=d$ and $r$ fixed in (Q11). No profile of that smaller size at length $r$ is needed. The last estimate of (Q7), by Cauchy in $N,Z,p$, bounds a change in a term of total degree $j\ge1$ of (Q11) by $K^j d^{-j}$, also for the derivative. The other terms of (Q11) have not changed. The connected expansion following (Q11), telescoping the difference at one marked term, gives (3). The parity of the difference between the two terminal coefficient lists is $(-1)^h$ under $p\mapsto1-p$.

Retain the common $f$ singletons and delete the remaining cycles on both sides. This requires at most $O(\Delta)$ operations in total, since $d-f\le\Delta+2$ and $\Delta\ge1$. Write $\Phi_*,\Phi$ for the two real phases. By (Q5) the difference at $h=1$ is exactly the main term of

```math
\begin{aligned}
 \Phi_*(p)-\Phi(p)
   ={}&\frac{\Delta u}{d}(1-2p)\sin(\pi p)R_1(p)
                       \frac{m+\alpha}{m-1+2\alpha}\\
     &+O\left(\frac{\Delta u}{d}(\eta+1/d) w(p)\right),
 \end{aligned}                                                       \tag{4}
```

where $R_1=B_{m-1}/B_m$ is the beta ratio from (Q2). For $h\ge2$, sum (3) with the factors $(uR_1)^h\sin(h\pi p)$ of (Q18). The sine supplies the $w$ bound at even $h$. At odd $h$ use the derivative bound and parity to supply the central factor as well. The sum is $O(\Delta u\eta w/d)$, since $u/\mathcal L=\eta$ is sufficiently small. The two secondary phases in (Q15) have combined size $O(uw/(d\min(H_*,H)))$, where $H_*,H$ here denote the two excesses. Both are bounded below by $r-2d$.

Increase $\lambda_0$ so the first line of (4) determines the sign off the endpoints and center. At a noncentral root of the second profile we have $w(p)\gg d^{-2}$ by (Q19), while $u\ge d^{-2K_1}$. Thus the phase difference dominates the exponential quantization errors of both roots in (Q16). By strict increase of both phases, the first root with the same index lies strictly farther left for $k<m/2$, and strictly farther right for $k>m/2$. Both were on the prescribed side of $x_k$ by Theorem Q.

For greater lengths use (N1) of [the large-genus estimate](BT-WINDOW.md). At fixed $r$ and parameter the only profile dependence of the leading displacement is the factor $m-1+f$. Its relative increase for the proposed maximizer is at least $1/(2d)$, while each relative error is $O(1/(mH))=o(1/d)$. The ranges overlap after increasing $K_1$. This proves the fixed-parameter comparison.

[Theorem S](SENSITIVITY.md) now gives the unique worst $b=-2$. The singleton rule (O1) in [the large-genus estimate](BT-WINDOW.md) gives proportional polynomials for $1^d$ and $(2,1^{d-2})$ at the same $H$. Their lengths differ by one. This proves the assertion about odd ordinary lengths. Finally Theorem Q gives strict decrease of each noncentral error on increasing $H$ by one for fixed $b$, and the ordinary version gives it for increases by two. This proves the worst target theorem. $\square$

## 3. The first two terms at the identity

We now take $\mu=1^d$ and work at $\lambda=\log d+O(1)$, so $u$ is bounded above and below by positive constants. The estimates are uniform in the parameter. On a compact subinterval of $0<p<1/2$ put

```math
z=1-2p,\qquad K(p)=e^{2\mathcal H(p)}\sin(2\pi p)/\pi .
```

For the phase of (Q16) we claim

```math
\begin{aligned}
 \frac{\Phi(p)-\pi mp}{\pi}
  ={}& 2u F(p)\left(1+\frac{1/2-\alpha}{m}\right)\\
     &-\frac{u^2}{m}K(p)\{5p(1-p)-(1+2\lambda) z^2\}
                                   +O((\log d)^2/d^2).
 \end{aligned}                                                       \tag{5}
```

First, the beta formula (M9) and Stirling expansion give

```math
R_1=e^{\mathcal H(p)}(1+1/(2m)+O(m^{-2})),\qquad
       R_2/R_1^2=1+O(m^{-2}).
```

Indeed $\log B_s=-s\mathcal H(p)-\tfrac12\log s+c(p)+c_1(p)/s+O(s^{-2})$ uniformly here. Also

```math
g_1^\alpha=\frac{2m}{m+1}z\frac{m+\alpha}{m-1+2\alpha}
                =2z(1-\alpha/m+O(m^{-2}))
```

by (Q5). This proves the first line of (5).

For $g_2^\alpha$ we may substitute parameter 1 with error $O((1+\lambda)/d^2)$ by (Q10). This use of parameter 1 is for the primary coefficients only and works for either parity. Write $S_1,S_2$ for the ordinary residues of (Q2) at that parameter. We have $S_1=2mz$. By (I2) and the evaluations preceding (J10) in [the inverse calculation](INVERSE.md),

```math
\begin{aligned}
 S_2(0)&=\binom{2m}{2},\\
 S_2(1/2)&=\frac{(d-1)((d-3)(d-4)+2d(2d-5))}
                                     {4(d-4)(d-2)}=\tfrac54 m+O(1).
 \end{aligned}
```

These two values determine $S_2$ since it is symmetric about $1/2$ and has degree at most two. Hence

```math
\frac{S_2-S_1^2/2}{d^2}
     =\frac{-z^2+5p(1-p)}{m}+O(m^{-2}).
```

The length factor $\eta_2$ preceding (Q10) is $1-\lambda/m+O(\lambda^2/m^2)$ by the logarithm series. Thus

```math
\begin{aligned}
 g_2^1&=\eta_2\frac{S_2}{d^2}\frac{R_2}{R_1^2}-\frac{S_1^2}{2d^2}\\
      &=\frac{5p(1-p)-(1+2\lambda)z^2}{m}+O((\log d)^2/d^2).
 \end{aligned}
```

The $h=2$ phase term is $-g_2^\alpha (uR_1)^2\sin(2\pi p)$. The sum of all $h\ge3$ terms is $O(u^3/\mathcal L^2)$ by (Q10), and the secondary phase is $O(u/(dH))$ by (Q15). This proves (5).

## 4. Maximizing over the actual roots

Let $E_d(r,\alpha)$ be the maximum grid error of the identity at the given length. The ordinary case here always uses even $r$. The maximization can be restricted to the lower half by symmetry. By (Q1), uniformly at all indices the errors are $2u F(x_k)+o(1)$ in that half, including the central zero if present. Thus any maximizing root must approach $y$ as $d\to\infty$. In particular we may use (5) on a compact interval about $y$.

At an actual root $p=p_k<1/2$, (Q16) implies that the left side of (5) is precisely $m(x_k-p)$ up to an exponentially small error. This is why it is convenient to maximize in $p$ instead of the unperturbed grid coordinate. On the compact interval, the leading term $2uF(p)$ loses at least $c(p-y)^2$ compared with $2uF(y)$ for a uniform $c>0$. The explicit corrections in (5) vary by at most $O((\log d)|p-y|/d)$. Completing the square, the continuous maximum exceeds the value at $y$ by at most $O((\log d)^2/d^2)$. Conversely a grid point within $1/m$ of $y$ has its root within $O(1/m)$ by (Q19), giving the matching lower bound by Taylor expansion. Consequently, writing $W=(1-2y)^2$ and $D=5y(1-y)-W$,

```math
E_d(r,\alpha)=2u\Lambda\left(1+\frac{1/2-\alpha}{m}\right)
       -\frac{u^2}{m}K(y)(D-2\lambda W)+O((\log d)^2/d^2).             \tag{6}
```

Take $v=\varepsilon/(2\Lambda)$ and put $r=mL+s$ with $s=O_\varepsilon(\log d)$, where $L=\log(d/v)$. Then

```math
u=v\left(1-\frac{s+L/2}{m}
                             +O_\varepsilon((\log d)^2/d^2)\right).
```

Substituting in (6) and using $2v^2K(y)W/\varepsilon=\pi\varepsilon\cot(\pi y)$ gives

```math
E_d(r,\alpha)-\varepsilon
       =\frac{\varepsilon}{m}\left(T_d(\alpha)-r
                                    +O_\varepsilon((\log d)^2/d)\right).   \tag{7}
```

In particular the crossing lies within this window, by taking the implied constant in $|s|\le C_\varepsilon\log d$ sufficiently large. The worst target theorem makes the errors strictly decreasing in $r$ there and for all larger lengths at fixed $b$. Thus (7) proves the first two statements of (2).

For the ordinary case let $r_0$ be the first acceptable even length in this window. By (7) it equals $2\lceil T_d(1)/2+O_\varepsilon((\log d)^2/d)\rceil$. The preceding even length fails. Length $r_0-1$ already passes, by the exact odd-length comparison. Therefore the least threshold is $r_0-1$, proving (2). $\square$

## 5. What the parity adjustment costs

**Corollary.** Fix $\varepsilon>0$. The difference $R_d^{\rm all}(\varepsilon)-R_d^\circ(\varepsilon)$ takes the values 2 and 3 each on a set of degrees of natural density $1/2$. All other values together occur on a set of density zero. More generally if the parameter is fixed with reduced value $\alpha$ and $1+\alpha=j+\rho$ with $j$ integral and $0\le\rho<1$, the difference $R_d^{\rm all}-R_d(\varepsilon;b)$ takes the values $j$ and $j+1$ with respective densities $1-\rho$ and $\rho$.

Indeed $T_d(1)$ is uniformly distributed modulo two. Here is a short proof. Its extension to real $x>1$ has the form $T(x)=x\log x+c_1x+c_2\log x+c_3$. Fix any nonzero integer $a$ and set $z_n=\exp(\pi\mathrm i a T(n))$. For a fixed positive integer $h$,

```math
T(n+h)-T(n)=h\log n+h(1+c_1)+O_h(1/n).
```

Thus the limsup of the modulus of the mean of $z_{n+h}\overline{z_n}$ through $N$ is at most $(1+\pi^2a^2 h^2)^{-1/2}$. This follows by replacing the sum of $n^{\mathrm i\pi ah}$ by its integral with error $O_{a,h}(\log N)$. Replace $z_n$ in the original mean by the average of $z_{n+1},\ldots,z_{n+J}$ at a cost $O(J/N)$. By Cauchy–Schwarz the limsup of the squared modulus of the mean is bounded by

```math
\frac1J+\frac2{J^2}\sum_{h=1}^{J-1}
                      \frac{J-h}{\sqrt{1+\pi^2a^2h^2}} .
```

Let $J\to\infty$ and apply the Fourier criterion for uniform distribution.

Since $T_d(-1)=T_d(1)+2$, away from shrinking neighborhoods of the integers the first difference is 2 when $T_d(1)$ modulo two belongs to $(0,1)$ and 3 when it belongs to $(1,2)$. Those neighborhoods have density zero by bounding them by arbitrary fixed neighborhoods. The fixed-parameter assertion follows similarly by taking $T_d(\alpha)$ modulo one and using $T_d(-1)-T_d(\alpha)=1+\alpha$. $\square$
