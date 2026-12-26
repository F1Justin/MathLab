# The two-parameter monotone Hurwitz conjectures at small genus

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

**Theorem L.** Let $b\in\mathbb R\setminus\{0,-1\}$. For the $bt$-monotone Hurwitz polynomials of [Coulter–Do, Conjectures 4.21 and 4.22](https://arxiv.org/pdf/2506.04002#page=32) the following assertions hold.

* In genus zero the conjectures hold for every profile.
* At each of $g=1/2$ and $g=1$, they hold for every single cycle $(d)$ with $d\ge2$.

In these cases the polynomial in $t$ has degree $d-1$, with $d$ the sum of the parts. If $d\ge2$, it has a simple zero at zero, and its other roots are simple and negative. Increasing any one part gives strict interlacing of the negative roots. The $d=1$ polynomial in positive genus is identically zero and is excluded.

[Bowen Zuo](https://doi.org/10.5281/zenodo.24567411) previously proved the one-part half-genus case, as recorded in [SymCat](https://github.com/PerAlexandersson/symmetricfunctions.com/blob/master/tex-source/realRootedOpenProblems.tex#L716-L727). We include a short derivation for comparison. The reduction to $\lambda=(1+b)/b^2$ and finite tests are due to [Vlad Podoliako](https://doi.org/10.5281/zenodo.25540709). In genus one the proof below works uniformly in this parameter, with strict estimates even at $b=-2$.

## 1. The one-cycle formulas

Use $x=(1+t)/(1-t),\ \Delta=x^2-1,\ p=(1+x)/2$. For a profile $(a,\nu)$ of size $d$ and length $l=1+\ell(\nu)$, define

```math
Q_{g,a;\nu}(x)=\frac{a\,p^d}{(1+b)^{l-1} b^{2g}}\,
               \vec H^{(bt)}_{g,l}\big(a,\nu;(p-1)/p\big),
       \qquad \lambda=(1+b)/b^2 .
```

The argument after the semicolon denotes evaluation of the polynomial variable $t$. For an empty list $\nu$ write $Q_{g,a}$. We can start directly from [Coulter–Do, Corollary 4.16](https://arxiv.org/pdf/2506.04002#page=29). In these variables the recursion is

```math
\begin{aligned}
 Q_{g,a;\nu}={}&\mathbf{1}_{g=0,a=1,\nu=\varnothing}\,p-Q_{g,a-1;\nu}
       +\sum_i Q_{g,a+\nu_i;\nu\setminus i}+(a-1)Q_{g-1/2,a;\nu}\\
 &+\sum_{r+s=a,\ r,s\ge1}
  \left(\lambda s Q_{g-1,r;(s,\nu)}
    +\sum_{h+k=g,\ I\sqcup J=[l-1]}Q_{h,r;\nu_I}Q_{k,s;\nu_J}\right).
\end{aligned}                                                     \tag{L1}
```

Nonpositive first parts and negative genera give zero, and the genus indices are nonnegative half-integers in the inner sum. In particular the join has no remaining factor $1+b$, and only the connected cut has a factor $\lambda$. The $t-1$ term supplies the minus sign, since $p(t-1)=-1$. In genus zero (L1) coincides with the planar recurrence in [PROOF.md, §2](https://github.com/F1Justin/MathLab/blob/23f29a45ca23a8a3fda24fb6876060787134b6c5/research/phase-twelve/hurwitz/PROOF.md), so the first assertion follows from Theorem 1 there. For $d=1$ the positive-genus recursion vanishes.

Use the generating series

```math
B=(1-2xz+z^2)^{1/2},\quad
 A=\sum_{a\ge1}Q_{0,a}z^a=(1+z-B)/2,\quad
 D=z\partial_z-1,\quad L=(1-xz)/B.
```

The equation for $A$ is $(1+z)A=pz+A^2$. The one-cycle half-genus series $U=\sum_{a\ge1}Q_{1/2,a}z^a$ satisfies $BU=DA$. The connected planar cut needed at genus one is

```math
W=\sum_{r,s\ge1}s Q_{0,r;(s)}z^{r+s}
        =-\frac{z^2 B''}{4B}=\frac{\Delta z^2}{4 B^4}.
```

Indeed, in the notation $[\,\cdot\,]_+$ for strictly positive powers of $z$, (L1) gives $B\sum_{r\ge1} Q_{0,r;(s)}z^r=[z^{-s} A]_+=-[z^{-s}B]_+/2$ for $s\ge1$. At total degree $a$, the sum of the multipliers $s$ is $a(a-1)/2$. Here $B''=\partial_z^2 B$.

Thus if $F=\sum_{a\ge1}Q_{1,a}z^a$, (L1) is exactly

```math
U=\frac{L-1}{2B},\qquad BF=U^2+DU+\lambda W .
```

Use $z\partial_z L=\Delta z^2/B^3,\ L^2-1=\Delta z^2/B^2$, to obtain

```math
\begin{aligned}
 F&=\frac{(5+\lambda)\Delta z^2}{4B^5}
                     +\frac{(1-L)(1+B)}{B^3}\\
  &=\frac{(5+\lambda)\Delta z^2}{4B^5}
                     +\frac{xz}{B^3}-\frac z2\partial_z(B^{-2}).
 \end{aligned}
```

For example, in the first equality the two terms $4B^2(U^2+DU)$ combine to $(L-1)(5L+1-4B)$.

Let $P_d$ be Legendre, $T_d$ and $U_d$ Chebyshev of the first and second kind, respectively, normalized by

```math
\sum_{d\ge0}P_d z^d=B^{-1},\quad
 T_d(\cos\theta)=\cos(d\theta),\quad
 U_d(\cos\theta)=\sin((d+1)\theta)/\sin\theta .
```

The corresponding Chebyshev generating series are $(1-xz)B^{-2}$ and $B^{-2}$. Extracting coefficients and differentiating in $x$ gives the formulas

```math
\begin{aligned}
 2Q_{1/2,d}&=T_d-P_d,\\
 4Q_{1,d}&=\gamma\Delta P_d''+4xP_d'-2d U_d,\qquad
                 \gamma=(5+\lambda)/3\ge19/12 .
 \end{aligned}                                                       \tag{L2}
```

Here and below primes on $P_d$ denote $x$-derivatives. The bound uses $\lambda+1/4=(b+2)^2/(4b^2)$.

We use the elementary identities

```math
\Delta P_d''+2xP_d'=d(d+1)P_d,\qquad
 P_{d+1}=xP_d+\Delta P_d'/(d+1),\qquad
 P_{d+1}'=(d+1)P_d+xP_d'.                                       \tag{L3}
```

They follow directly from $B^{-1}$. Orthogonality of the $P_d$ on $[-1,1]$ follows by integrating the first equation in self-adjoint form against $P_j$ and exchanging indices. Orthogonality implies $d$ simple interior roots by testing against the product of the interior sign-change factors. In particular $P_d'$ has exactly $d-1$ simple interior roots.

## 2. Half genus

The function $E=P_d^2+(1-x^2)(P_d')^2/(d(d+1))$ has derivative $2x(P_d')^2/(d(d+1))$ by (L3). Since $P_d(\pm1)=(\pm1)^d$, it follows that $E<1$ in the open interval for $d\ge1$.

For $d\ge2$, $T_d-P_d$ vanishes at both endpoints and has sign $(-1)^j$ at $x=\cos(j\pi/d)$ for $1\le j<d$. Thus it has a root in each intervening gap, and these roots together with the two endpoints exhaust the degree bound. All are simple. At an interior root $x=\cos\theta$,

```math
(T_{d+1}-P_{d+1})(x)
                 =-\sin\theta\left(\sin(d\theta)
                             -\sin\theta\,P_d'(x)/(d+1)\right).
```

There $\sin^2(d\theta)=1-P_d^2>(1-x^2)(P_d')^2/(d+1)^2$. Consequently the sign is $-\operatorname{sgn}\sin(d\theta)$. At the root in $j\pi/d<\theta<(j+1)\pi/d$ this is $(-1)^{j+1}$, opposite to the sign of $T_{d+1}-P_{d+1}$ at its first interior extremum grid point $\theta=\pi/(d+1)$ when $j=1$. After the last root the sign at $d\pi/(d+1)$ is again opposite. Alternation gives strict interlacing. For $d=2$ the assertion has an empty smaller set.

## 3. Two Legendre bounds

Let $d\ge3,\ N=d+1/2,\ x=\cos\theta,\ s=\sin\theta,\ R=Ns$ with $0<\theta<\pi$. Write $P=P_d(x)$ and $S=s^2P_d'(x)$. We claim that

```math
(R^2+1/4)P^2+(S-xP/2)^2\ \ge\ 2R/\pi .                 \tag{L4}
```

Indeed $w(\theta)=\sqrt{s}P_d(\cos\theta)$ satisfies

```math
w''+q w=0,\qquad q=N^2+1/(4s^2)
```

by (L3). The derivative of $w'^2+q w^2$ equals $q'w^2$, so this quantity is smallest at $\theta=\pi/2$. Multiplying it by $s$ gives the left side of (L4).

To check the central value, let $c_j=4^{-j}\binom{2j}{j}$. The value of $(w'^2+q w^2)/N$ at the center is

```math
(N^2+1/4)c_j^2/N\quad(d=2j),\qquad
             d^2 c_j^2/N\quad(d=2j+1).
```

This follows by setting $x=0$ in the generating series and its first derivative. Each parity sequence decreases to $2/\pi$ by the Wallis limit. For the even sequence the ratio at $d+2$ to the value at $d$ is at most 1 because

```math
(N+2)(N^2+1/4)(N+3/2)^2
  -N((N+2)^2+1/4)(N+1/2)^2=(N+1)^2/2+5/8 .
```

For the odd sequence use $(d+1)^2(N+2)-(d+2)^2N=1/2$. This proves (L4).

The second bound is

```math
R\ge31/10\quad\text{on the closed interval spanned by the roots of }P_d'.
                                                                    \tag{L5}
```

It suffices to verify the bound at the most extreme root. For $d=3,4$ the squares of the extreme roots are $1/5,3/7$. For $d\ge5$ put $h=(d-1)(d+2)/4$. Differentiating the first equation of (L3) once and then twice at $x=1$ gives, with $L_0=P_d'$,

```math
L_0'(1)/L_0(1)=h,\qquad L_0''(1)/L_0(1)=2h(h-1)/3 .
```

Use the logarithmic derivative over the roots $\rho$ of $L_0$ to obtain
$\sum(1-\rho)^{-2}=h^2/3+2h/3$ and $\sum(1-\rho)^{-1}=h$. By symmetry the difference of the two sums is $\sum 2\rho^2/(1-\rho^2)^2$. Each nonzero root comes in a pair, giving

```math
\frac{\rho^2}{1-\rho^2}
        \le \sqrt{h(h-1)/12}\le\frac{N^2-17/4}{8\sqrt3}.
```

It follows that $1/R^2\le N^{-2}+(1-17/(4N^2))/(8\sqrt3)<100/961$ at every root, using $N\ge11/2$. This proves (L5).

## 4. Genus one

By (L2)–(L3) the polynomial $4Q_{1,d}/(\gamma d)$ equals

```math
F_d(x;a)=(d+1)P_d+\frac{a}{d}xP_d'-k U_d,\qquad
      a=\frac4\gamma-2,\quad k=1+\frac a2,\quad -2<a\le10/19 .    \tag{L6}
```

We also allow $a=-2$ by continuity. At both endpoints $F_d=0$, since $P_d'(1)=d(d+1)/2$ and each term has parity $d$. For $d=2$ direct substitution gives $F_2=(1-a)(x^2-1)/2$.

For $d\ge3$, at each root of $P_d'$, (L4)–(L5) give

```math
(d+1)s|P_d|
       \ \ge\ \sqrt{\frac{2R/\pi}{1+1/(2R^2)}}
       \ >\ 24/19\ \ge\ k .
```

Since $|sU_d|\le1$, $F_d$ has the sign of $P_d$ at these extrema. These signs alternate. There are $d-2$ gaps and the two endpoints, proving the exact degree, simplicity and confinement of every interior root to (L5).

### 4.1. Ruling out a common root

Suppose that $F_d,F_{d+1}$ have a common interior root for some $a\in[-2,10/19]$, with $d\ge3$. Multiply $F_d=0$ by $s$ and form $F_{d+1}-xF_d=0$. Using (L3) and $U_{d+1}-xU_d=T_{d+1}$, we obtain

```math
\begin{aligned}
 (d+1)sP+\frac{a x}{ds} S&=k\sin((d+1)\theta),\\
 (1+a)xP-(1+\delta)S&=k\cos((d+1)\theta),\\
 \delta&=\frac1{d+1}+\frac{a x^2}{d(d+1)s^2}.
\end{aligned}                                                        \tag{L7}
```

In particular the Euclidean norm of the first two left sides is $k$.

Put $q_0=\sqrt{R^2+1/4}$, $V=q_0P,\ W=S-xP/2$. The two linear forms on the left side of (L7) have matrix, in the coordinates $(V,W)$,

```math
\begin{pmatrix} A&B_1\\ C&-D_1\end{pmatrix},\quad
 A=\frac{(d+1)s}{q_0}+\frac{a x^2}{2dsq_0},\quad
 B_1=\frac{a x}{ds},\quad C=\frac{(1/2+a-\delta/2)x}{q_0},\quad D_1=1+\delta .
```

Reverse the sign of the second row and take the scalar product of the resulting vector with $(V,W)$. The norm in (L7) is at least

```math
\left(\min(A,D_1)-\tfrac12|B_1-C|\right)
                               \sqrt{V^2+W^2}.                    \tag{L8}
```

Here (L4)–(L5) give $\sqrt{V^2+W^2}\ge\sqrt{2R/\pi}>7/5$.

We record rational estimates for the other factor. From $ds\ge 6R/7,\ d(d+1)s^2\ge48R^2/49,\ R\ge31/10$ one has

```math
\frac R{q_0}\ge0.986,\quad 0\le\frac{q_0}{ds}-1\le0.19,\quad
 \frac1{d(d+1)s^2}\le0.11,\quad \frac1{2dsq_0}\le0.061 .
```

In particular

```math
B_1-C=\frac{x}{q_0}\left(
                 a\left(\frac{q_0}{ds}-1\right)-\frac12+\frac\delta2\right).
```

For $a\ge0$, the two positive contributions inside the parentheses sum to at most
$0.19(10/19)+(1/4+0.11(10/19))/2<1/2$. Thus

```math
\min(A,D_1)-\tfrac12|B_1-C|
           \ge0.986-\frac1{4R}>0.905 .
```

For $a=-y\le0$, where $0\le y\le2$, the same expression is bounded below by

```math
0.986-0.11y-\frac{1/2+(0.19+0.055)y}{2R}
                                                >0.905-0.16y .
```

Indeed in this case $-0.11y\le\delta\le1/4$, so the parentheses above are negative. The resulting lower bound (L8) exceeds $k$ in both cases:

```math
0.905(7/5)>24/19,\qquad
     (0.905-0.16y)(7/5)>1-y/2 .
```

This contradicts (L7).

### 4.2. Completing the comparison

At $a=-2$ we have $F_d=\Delta P_d''/d$. After division by $\Delta$, consecutive polynomials strictly interlace. Indeed the $P_d''$, $d\ge2$, are orthogonal for weight $(1-x^2)^2$: integrate twice by parts against a polynomial of degree below $d-2$ times this weight and use Legendre orthogonality. At both endpoints the weight and its first derivative vanish. For completeness, successive monic orthogonal polynomials for a positive weight on the interval satisfy

```math
p_{j+1}=(x-c_j)p_j-b_j p_{j-1},
       \qquad b_j=\|p_j\|^2/\|p_{j-1}\|^2>0 .
```

This follows by expanding $xp_j$ in the orthogonal basis and moving $x$ to the other factor under the integral. Evaluating at the successive roots of $p_j$ shows strict interlacing by induction, including the two exterior gaps by monicity.

As $a$ varies over the closed interval in (L6), each ordered interior root varies continuously by the simplicity and location just proved. A change in the interlacing order would require an interior common root, excluded by §4.1. This proves strict interlacing throughout the parameter range.

Finally the inverse substitution $t=(x-1)/(x+1)$ maps the open interval increasingly onto the negative half-line. A factor $x-r$ becomes proportional after clearing one denominator to $(1-r)+(1+r)t$. The endpoint $-1$ contributes a constant and $1$ contributes a simple factor $t$. This proves Theorem L. $\square$
