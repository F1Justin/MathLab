# Root distances on both parameter rays

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

The [cut-join-flip normalization in issue 88](https://github.com/1337isnot1337/solved-conjectures/issues/88#issuecomment-7047848529) uses $z=b^2/(1+b)$. We give a rational coordinate in this parameter in which the movement of **every** noncentral root, measured in ordinary genus steps, is nearly linear. The estimate is relative even between arbitrarily close parameters.

Use $H=2g,\ m=d-1,\ n=\ell(\mu),\ r=d+n-2+H,\ j=\lfloor H/2\rfloor$. The $k$-th negative zero is ordered in the increasing coordinate $p=(1-t)^{-1}$. Let $\Delta_k=p_k^\circ(j+1)-p_k^\circ(j)$ for the ordinary problem at the same profile. Put

```math
w=\frac{1}{z+2}=\frac{1+b}{1+(1+b)^2},\qquad
 L_0=1,\quad L_1=0,\quad L_{h+2}(w)=\frac{w}{1-w L_h(w)}.            \tag{1}
```

Thus $z\le -4$ corresponds to $-1/2\le w<0$, and $z>0$ to $0<w<1/2$. We include 0 and $1/2$ by normalized continuation as in [Theorem S](SENSITIVITY.md). In particular at odd $H$ one divides out the vanishing scalar at $b=0$ first. Both limits $z\to\pm\infty$ give the same roots at $w=0$.

**Theorem.** For $H\ge2$, $L_H$ is strictly increasing on $[-1/2,1/2]$, with nowhere vanishing derivative. There are absolute $C,d_0$ such that for every $d\ge d_0,\ r\ge Cm$, every profile, every $1\le k<m$ except $k=m/2$, and all distinct $w_1,w_2$ in this closed interval,

```math
\frac{p_k(w_2)-p_k(w_1)}{\Delta_k}
  =\frac{L_H(w_2)-L_H(w_1)}2
   \left(1+O\left((1+r/m)(1-1/m)^r+\frac{\log(2d)}d\right)\right).   \tag{2}
```

The estimate holds for derivatives as well, including one-sided derivatives at either endpoint. Its relative error tends to zero if $d\to\infty,\ r/d\to\infty$. The sign is exact throughout the stated linear range.

In particular at each fixed noncentral index the two open parameter rays have disjoint ranges. For $k<m/2$ the negative ray gives the smaller values of $p_k$. For $k>m/2$ it gives the larger values. One such zero determines $z$ exactly when the profile, index and genus are known. The central root, if present, is constant. The rational scale also gives an explicit size for the full variation. Writing $a_H=(H-1)/(H+1)$, the endpoint values of $L_H$ are $-a_H$ on the left and $1$ for even $H$, $a_H$ for odd $H$, on the right.

**Proof.** Write $\alpha=1+b$ or $1/(1+b)$, whichever lies in $[-1,1]$. The roots agree under inversion by (M5) of [the coefficient formulas](BT-WINDOW.md). Then $w=\alpha/(1+\alpha^2)$ increases from $-1/2$ to $1/2$. In (1), $|L_h|\le1$ and the denominators are at least $1/2$ by induction. Direct substitution gives

```math
L_H(w)=\frac{\alpha+(-\alpha)^H}{1+\alpha(-\alpha)^H}.       \tag{3}
```

At removable points this identity holds by continuity. For $s=|\alpha|\in(0,1)$ let $\sigma=-1$ on the negative side and $\sigma=(-1)^H$ on the positive side. Multiplication by $\operatorname{sgn}\alpha$ changes the right side into $(s+\sigma s^H)/(1+\sigma s^{H+1})$, giving the asserted endpoint values. With $x=H\log(1/s)$ we have

```math
\begin{aligned}
 \partial_\alpha L_H(w(\alpha))
 &= \frac{1-s^{2H}+\sigma Hs^{H-1}(1-s^2)}
                 {(1+\sigma s^{H+1})^2}\\
 &= \frac{\sinh x+\sigma x}{\cosh x+\sigma}
    \frac{\sinh x+\sigma H\sinh(x/H)}{\sinh x+\sigma x}
    \left(\frac{1+\sigma s^H}{1+\sigma s^{H+1}}\right)^2 .          \tag{4}
\end{aligned}
```

The second factor is positive and differs from 1 by at most $H^{-2}$. Indeed termwise comparison gives

```math
0\le H\sinh(x/H)-x\le H^{-2}(\sinh x-x).
```

The unsquared ratio in the last factor differs from 1 by at most $1/(H+1)$, since

```math
\frac{s^H(1-s)}{1-s^{H+1}}=\frac{s^H}{1+s+\cdots+s^H}
                            \le\frac{1}{H+1}.
```

The first factor is precisely $\mathcal X_H(\alpha)$ of Theorem S. It is positive and tends to 1 at $s=0$. At $s=1$, divide (4) by $dw/d\alpha=(1-s^2)/(1+s^2)^2$ and take the limit. Since the first factor is asymptotic to $x$ for $\sigma=+1$ and $x/3$ for $\sigma=-1$, the endpoint derivative in $w$ is

```math
L_H'(\pm1/2)=
       \begin{cases}
       2H,&\sigma=+1,\\
       2H(H-1)/(3(H+1)),&\sigma=-1,
       \end{cases}                                                  \tag{5}
```

using the sign for that side. This proves strict positivity including the endpoints.

Now apply (S1). The relative estimate (4) has error $O(1/H)$ after retaining its first factor, and $H\ge c d$ upon taking $C$ large since $n\le d$. Therefore $\partial_\alpha p_k/\Delta_k$ is one half of (4) with the relative error in (2). The uniformity allows integration over any interval without loss because (4) has constant sign. The derivatives in $w$ at the ends exist as well. In $\alpha$ the branches are analytic with zero first derivative there, and $w(\alpha)$ has a simple stationary point at each end. Dividing the two first derivatives and taking the limit gives the endpoint estimate. Finally $\Delta_k$ is positive below the central index and negative above it by [Theorem H](LINEAR-WINDOW.md), enlarging $C,d_0$ as needed. This proves all the assertions. $\square$
