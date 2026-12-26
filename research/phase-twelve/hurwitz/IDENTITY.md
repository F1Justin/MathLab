# Strict interlacing at every size for identity targets in genus one

## 1. Statement and reduction to a coefficient

Use the fixed-target convention of [the planar and two-cycle proof](PROOF.md), in which $H_{g,\mu}$ sums $t^{|\{b_j\}|}/\prod_i\mu_i$ over transitive monotone transposition words of length $|\mu|+\ell(\mu)-2+2g$. The notation $1^k$ denotes a profile of $k$ fixed points, and

```math
G_{g,\mu}(x)=(1-t)^{-|\mu|}H_{g,\mu}(t),\qquad x=(1+t)/(1-t).
```

**Theorem E.** For every integer $k\ge2$, the two genus-one polynomials for $1^k$ and $(2,1^{k-1})$ have degrees $k-1,k$, each with a simple zero at 0. Their other roots are simple, negative and strictly interlace. This proves the corresponding cases of [Coulter–Do–Moskovsky, Conjectures 3.13 and 3.14](https://doi.org/10.4153/S0008414X25101168) with unbounded cycle count at fixed positive genus.

Removing the final transposition at a distinguished fixed point of $1^{k+1}$ joins it to one of the other $k$ fixed points. The resulting shorter word is transitive, and the largest upper letter was already used there. Restoring the factors $\prod\mu_i$ gives

```math
H_{1,1^{k+1}}=2k H_{1,2,1^{k-1}} .
 \tag{1}
```

Thus it suffices to compare consecutive identity targets. Put $n=k-2$. We will show

```math
\begin{aligned}
 G_{1,1^{n+2}}(x)&=\frac{(n+1)!}{4}(x^2-1)P_n(x),\\
 P_n(x)&=[z^n]\frac{(1-z^2)^{2n+4}}
 {(1-xz)^{2n+5}(1-3xz+3z^2-xz^3)} .
 \end{aligned}\tag{2}
```

Here $P_n$ is local to this proof. It has parity $(-1)^n$ and degree at most $n$. In particular it is not a Legendre polynomial.

To derive (2), take the additional variables of [equation (26) of the two-cycle proof](PROOF.md) all of length 1, and denote their sum by $q$. This amounts to the exponential generating convention, since the coefficient of a product of $j$ distinct variables in $q^j$ is $j!$. To allow our $z$ below, call the length variable of that equation $Z$. In this specialization its quantities satisfy

```math
V=1-qY/V,\quad VY=x-q/V,\qquad
 B(Z)^2=1-2YZ/V+Z^2/V^2,\qquad R(Z)=V-q/Z .
```

The coefficient of $Z$ in the genus-one series (26) is

```math
\sum_{j\ge0}\frac{G_{1,1^{j+1}}}{j!}q^j
 =\frac{q(Y^2-1)}{4V^4 B(q/V)^4}.
```

Indeed $B(0)=1$ and in the strictly positive projection the coefficient of $Z$ in $Z^2 B(Z)^{-4}/(1-q/(VZ))$ is $(q/V)B(q/V)^{-4}$. Set $z=q/V^2$, $H(z)=1-3xz+3z^2-xz^3$. Solving the two linear equations for $V,VY$ gives

```math
V=\frac{1-xz}{1-z^2},\quad Y=\frac{x-z}{1-xz},\quad
 B(q/V)^2=\frac{H(z)}{1-xz},\quad
 \frac{dq}{q}=\frac{H(z)}{(1-xz)(1-z^2)}\frac{dz}{z}.
```

Extracting the coefficient of $q^{n+1}$ by this change of variables in the residue gives (2). The change is regular and tangent to the identity at 0.

## 2. Two conjugate poles

For $-1<x<1$, set

```math
a=\frac{1+x}{1-x}>0,\quad b=a^{1/3},\quad
 \ell=e^{i\pi/3}/b^2,\quad \phi=3\arg(1+\ell).
```

Then $\phi$ decreases continuously from $\pi$ to 0 as $x$ runs from $-1$ to 1, and $\phi(-x)=\pi-\phi(x)$. In (2) change variables by $w=(1+z)/(1-z)$, and put

```math
h(w)=(w^2-1)(1+a/w)^2,\qquad B_*(w)=\frac{w^3+a}{(w+a)^3}.
```

Up to a strictly positive factor, $P_n(x)$ is the residue at $w=1$ of

```math
\frac{w^{2n+4}\,dw}{(w^2-1)^{n+1}(w+a)^{2n+5}(w^3+a)}
    =\frac{h(w)^{-k}}{3a}\,d\log B_*(w),\qquad k=n+2 .
 \tag{3}
```

Indeed $1-xz=(1-x)(w+a)/(w+1)$ and $H(z)=4(1-x)(w^3+a)/(w+1)^3$. In the open sector $|\arg w|<\pi/3$ the only pole is 1. On the boundary rays there are two simple poles $w_\pm=b e^{\pm i\pi/3}$, also critical points of $h$. The upper critical value is $h(w_+)=a^2(1+\ell)^3$ of argument $\phi$.

For $r>0$, define

```math
F(r)=\frac{h(rw_+)}{h(w_+)}
     =\frac{(1+\ell/r^2)(1+\ell r)^2}{(1+\ell)^3},
 \qquad L(r)=\frac{3r^2}{r^3-1}-\frac{3\ell}{1+\ell r}.
```

Let the upper ray run from 0 to infinity with a small indentation into the sector at $w_+$, excluding that pole. In the $r$ variable the indentation is a lower semicircle from $1-\epsilon$ to $1+\epsilon$, contributing $i\pi$ after dividing by $h(w_+)^{-k}$ in the logarithmic integral. Use the conjugate on the lower ray. The positively oriented contour goes out on the lower ray and returns along the upper ray. The arcs at 0 and infinity vanish by (3), so the sign of $P_n$, including its zeros, is the sign of

```math
-\operatorname{Im}(e^{-ik\phi} M_k),\qquad
 M_k=i\pi+\operatorname{PV}\int_0^\infty F(r)^{-k} L(r)\,dr .
 \tag{4}
```

The notation $\operatorname{PV}$ uses symmetric exclusions about $r=1$.

The singularity in (4) can be removed exactly. In fact

```math
F(r)-1=\frac{\ell (r-1)^2(2r+1+\ell r(r+2))}
                   {r^2(1+\ell)^3}.
```

The arguments of $F(r)-1$ stay strictly between $-\pi,\pi$ for $r\ne1$, since the argument of $2r+1+\ell r(r+2)$ lies in $(0,\pi/3)$. The same holds for $F(r)$. The principal value integral of $F^{-k}d\log(F-1)$ is zero. An antiderivative is

```math
\log(F-1)-\log F+\sum_{j=1}^{k-1} F^{-j}/j .
```

Use the principal logarithms. The two endpoint limits are zero and the two values at $1\pm\epsilon$ differ by $o(1)$ because the zero is double. Subtract half of this integral from (4). With $r=e^v$ we obtain

```math
\begin{aligned}
 M_k&=i\pi+\int_{\mathbb R}F(e^v)^{-k}D(e^v)\,dv,\\
 D(r)&=r L(r)-\frac{r F'(r)}{2(F(r)-1)}
      =D_0(r)-3J(\ell r)-H_0(r)J(\ell g(r)),\\
 D_0(r)&=1+\frac{r(2r+1)}{r^2+r+1}-\frac r{2r+1},\qquad
 J(z)=\frac{z}{1+z},\\
 H_0(r)&=\frac{r^2+r+1}{(r+2)(2r+1)},\qquad
 g(r)=\frac{r(r+2)}{2r+1}.
 \end{aligned}\tag{5}
```

In particular $D$ is regular at 1. The second equality follows by differentiating the factored expression for $F-1$.

## 3. A uniform integral estimate

By parity we can work with $x\ge0$, so $\sigma=|\ell|\le1$ and $0<\phi\le\pi/2$. First,

```math
|D(r)|\le D_0(r),\qquad
 D_0(r)+D_0(1/r)=3+H_0(r)\le 7/2.
 \tag{6}
```

For the bound, note that if $|J|^2\le c\operatorname{Re}J$, then $J$ lies in the disk of center and radius $c/2$. For $z=t e^{i\pi/3}$, $t>0$,

```math
|J(z)|^2/\operatorname{Re}J(z)=t/(t+1/2).
```

Thus with a common upper bound $c$ for this ratio at both arguments in (5), the subtracted terms lie in the disk of center and radius $c(3+H_0)/2$. It suffices that this center be at most $D_0$. The identity in (6) is direct, and $D_0$ increases from 1, since
$D_0'=(r^2+4r+1)/(r^2+r+1)^2-1/(2r+1)^2>0$.
For $r\ge1$, use $c=1$ and $D_0(r)\ge D_0(1/r)$. For $1/2\le r\le1$, both moduli are at most 1 since $g$ increases and $g(1)=1$, so $c=2/3$ works since $D_0(1/2)>7/6$. For $r\le1/2$, use $g(1/2)=5/8$, $c=5/9$ and $D_0\ge1$. This proves (6).

Define

```math
\delta=\frac{\sigma(1+2\sigma)(2+\sigma)}
                  {4(1+\sigma+\sigma^2)^2},\qquad \alpha=19/8 .
```

We will use

```math
|F(e^v)|\ge 1+\alpha\delta v^2,\qquad
 |1-F(e^v)^{-1}|\le 2(1-|F(e^v)|^{-1}).
 \tag{7}
```

For the first inequality take the tangent line at $\sigma$ to the convex function $|1+t e^{i\pi/3}|=\sqrt{1+t+t^2}$. With $l=\sigma(1+2\sigma)/(2+\sigma)$ it gives

```math
\frac{|1+\ell y|}{|1+\ell|}\ge\frac{1+l y}{1+l}\qquad(y>0).
```

Put $A(v)=e^{-2v}+2e^v-3$. The three factors in $F$ give

```math
|F(e^v)|\ge1+\frac{l}{(1+l)^3}\{A(v)+l A(-v)\}.
```

Now $A(0)=A'(0)=0$ and $A''(v)=4e^{-2v}+2e^v\ge3\cdot4^{1/3}>19/4$. Use $l/(1+l)^2=\delta$ to obtain the first inequality in (7).

For the second inequality, let $\psi(v)=\log(1+\ell e^v)$. The values of $\psi''(v)=\ell e^v/(1+\ell e^v)^2$ belong to the closed sector $|\arg z|\le\pi/3$. By Taylor's formula with integral remainder, the same is true, allowing zero, of $\xi=\psi(-2v)+2\psi(v)-3\psi(0)$, since the linear terms cancel. Thus $|\xi|\le2\operatorname{Re}\xi$. Integrating $\xi e^{-t\xi}$ from 0 to 1 and using $F=e^\xi$ proves (7).

The following numerical constants are included to handle every size with a short finite initial check. Put

```math
I_k=\int_0^\infty (1+y^2/k)^{-k}\,dy .
```

By (5)–(7), for $k\ge8$,

```math
\begin{aligned}
 |M_k-i\pi|&\le\frac{7 I_k}{2\sqrt{\alpha k\delta}},\\
 k|M_{k+1}-M_k|
 &\le\frac{7}{2\sqrt{\alpha k\delta}}
 \left[\left(1+\frac{2k}{k+1}\right)(1+1/k)^{-k}
      +\int_1^\infty (1+y^2/k)^{-k}\,dy\right].
 \end{aligned}\tag{8}
```

The first bound pairs $v,-v$ and takes $y=\sqrt{\alpha k\delta}|v|$. For the second use the maximum of $2k(T-1)T^{-k-1}$ over $T\ge1+y^2/k$ in (7). This maximum is at $1+1/k$ if $y\le1$, and at the lower endpoint otherwise. Integrating the latter part by parts gives

```math
\int_1^\infty 2y^2(1+y^2/k)^{-k-1}\,dy
 =(1+1/k)^{-k}+\int_1^\infty(1+y^2/k)^{-k}\,dy ,
```

which yields (8).

Here $I_k$ decreases with $k$ by monotonicity of $(1+y^2/k)^k$, and

```math
I_8=\frac{\pi\sqrt8}{2}\binom{14}7\,4^{-7}<0.931
```

by $y=\sqrt8\tan\theta$ and integration by parts. The tail integral in (8) is at most $0.931-(1-1/3+1/10-1/42)$ by integrating the alternating lower bound through the cubic term of $e^{-y^2}$ on $[0,1]$. The other term in brackets is at most $3/e<1.104$: use $k\log(1+1/k)\ge1-1/(2k)$ and $\log(1-2/(3(k+1)))\le-2/(3(k+1))$. Since $(7/2)\sqrt{3\sqrt3/\alpha}<5.18$, (8) implies the following bounds with $Y=3\sqrt3\,k\delta$:

```math
|M_k-i\pi|\le\frac{4.83}{\sqrt Y},\qquad
 k|M_{k+1}-M_k|\le\frac{6.70}{\sqrt Y}.
 \tag{9}
```

All decimal inequalities here and below can use $3.14159<\pi<3.14160$, $1.73205<\sqrt3<1.73206$, $1.41421<\sqrt2<1.41422$, $e>2.718$. The bounds for $\pi$ follow for instance from $\pi/4=4\arctan(1/5)-\arctan(1/239)$, using the alternating series through the term of degree 11.

We have $Y\ge k\sin\phi$, since

```math
\sin\phi=\frac{3\sqrt3\,\sigma(1+\sigma)}{2(1+\sigma+\sigma^2)^{3/2}},
 \quad (1+2\sigma)(2+\sigma)\ge2(1+\sigma)\sqrt{1+\sigma+\sigma^2}.
```

The last inequality follows by squaring. We also have

```math
Y\ge k\phi\qquad\text{if }\phi\le 4.6/k,\ k\ge8 .
 \tag{10}
```

Indeed $\phi=3\arctan(\sqrt3\,\sigma/(2+\sigma))$ and $\phi\le0.575$ imply $\sigma<1/2$. Use $\arctan z\le z$ for $z\ge0$ and

```math
(1+2\sigma)(2+\sigma)^2-4(1+\sigma+\sigma^2)^2
 =\sigma(4-3\sigma-6\sigma^2-4\sigma^3)\ge0
```

in this range.

## 4. Size-uniform signs and the comparison

Let $k=n+2\ge8$. At each of the $k-1$ points $\phi=j\pi/k,\ 1\le j<k$, we have

```math
\operatorname{sgn}P_n(x)=(-1)^{j+1}.
 \tag{11}
```

For $\phi\le\pi/2$, $Y\ge k\sin(\pi/k)\ge 8\sin(\pi/8)>3$, so $|M_k-i\pi|<\pi$ by (9). Equation (4) gives the sign. For the other half use parity and $\phi(-x)=\pi-\phi(x)$. It follows by the degree bound that $P_n$ has degree $n$ with one simple root in each gap and no others. Its leading coefficient is positive, since the sign nearest $x=1$ is positive.

We need the effect of changing $k$ at each of these roots. Put $p=k\phi$ and restrict first to roots with $x\ge0$. We claim that

```math
d_*=\frac{|M_{k+1}-M_k|}{\sin\phi}< |M_k|.
 \tag{12}
```

If $p\ge4.6$, $k\sin\phi\ge8\sin(4.6/8)>4.34$, using $\sin z\ge z-z^3/6$ and monotonicity of $\sin z/z$ on $(0,\pi/2]$. Then

```math
|M_k-i\pi|+d_*\le 4.83/\sqrt{4.34}+6.70/(4.34)^{3/2}<\pi
```

by (9). This proves (12) in that range.

In the remaining range $\pi<p<4.6$, (9)–(10) and $\sin\phi\ge0.94\phi$ yield

```math
|M_k-i\pi|^2<24/p,\qquad d_*\le d_0=7.2/p^{3/2}.
```

In particular $\operatorname{Im}M_k>0$. By the root condition (4), $M_k$ has argument $\eta=p-\pi\in(0,\pi/2)$. Its distance to $i\pi$ is at least $\pi\cos\eta$, so $\pi\sin\eta\ge\sqrt{\pi^2-24/\pi}>7.2/\pi^{3/2}\ge d_0$. If $|M_k|\le d_0$, its distance squared to $i\pi$ is therefore at least

```math
\pi^2+d_0^2-2\pi d_0\sin(p-\pi).
```

This is strictly greater than $24/p$. To check the last comparison, set

```math
R(p)=\frac{\pi^2 p^{3/2}-24 p^{1/2}+7.2^2p^{-3/2}}{14.4\pi}.
```

It suffices that $\sin(p-\pi)<R(p)$. The function $R$ is convex for $p>0$, whereas the sine here is concave. At $p_0=4\pi/3$,

```math
R(p_0)>0.91,\qquad 0.48<R'(p_0)<0.52
```

by direct substitution, using $2.046<\sqrt{4\pi/3}<2.047$. The sine has value $\sqrt3/2<0.867$ and slope $1/2$. The two tangent lines stay strictly ordered for $|p-p_0|\le1.05$, which contains the required interval. This proves (12).

Now $e^{-ik\phi}M_k$ is real and nonzero at a root. Its sign in the gap $j\pi<p<(j+1)\pi$ is $(-1)^j$ since $\operatorname{Im}M_k>0$ by (9) throughout these gaps in the half under consideration. Multiplying this real value by $e^{-i\phi}$ gives imaginary part of modulus $|M_k|\sin\phi$, strictly larger than the error of replacing $M_k$ by $M_{k+1}$, by (12). Hence (4) gives

```math
\operatorname{sgn} P_{n+1}(x)=(-1)^j
 \quad\text{at the root of }P_n\text{ in gap }j .
 \tag{13}
```

For $x<0$ this follows from the reflected gap $k-1-j$ by the parity of $P_{n+1}$. Thus the child has alternating signs at all parent roots. At its nearest point to $x=1$ in (11), now $\phi=\pi/(k+1)$, the sign is positive, opposite to the first sign in (13). The reflected point handles the other end. This proves strict interlacing.

## 5. Initial sizes and the endpoint factors

For $n=0,1$, $P_n=1,10x$ respectively. For $2\le n\le6$ the table gives $P_n(x)/x^{n\bmod 2}$ as a polynomial in $y=x^2$, with rational open intervals bracketing the positive roots in $y$.

| $n$ | Polynomial | Intervals |
|---|---|---|
| 2 | $81y-11$ | $(0.1,0.2)$ |
| 3 | $610y-190$ | $(0.3,0.4)$ |
| 4 | $4436y^2-2237y+111$ | $(0,0.1), (0.4,0.5)$ |
| 5 | $31626y^2-22330y+2716$ | $(0.1,0.2), (0.5,0.6)$ |
| 6 | $222681y^3-203343y^2+41813y-1091$ | $(0,0.05), (0.2,0.4), (0.6,1)$ |

For example the entries follow directly by expanding the cubic reciprocal in (2), whose coefficients satisfy $u_j=3x u_{j-1}-3u_{j-2}+x u_{j-3}$ with $u_0=1$ and $u_j=0$ for $j<0$. The signs at the endpoints of each listed interval are opposite by substitution. The intervals, symmetry, and the simple zero of the odd polynomials at 0 give all comparisons up to $P_5,P_6$. Sections 3–4 handle all later pairs.

By (2), the only remaining factors of $G_{1,1^{n+2}}$ are the simple endpoints $x=\pm1$. As in §7 of the planar proof, $x=-1$ becomes a nonzero constant and $x=1$ gives a single factor $t$. The interior zeros keep their order. Equation (1) now proves Theorem E. $\square$

## 6. Limiting distribution and the zeros nearest 0

The same comparison determines two scales of the root locations. In the following corollary write the negative roots of the identity polynomial as $-s_{j,n}$, with $0<s_{1,n}<\cdots<s_{n,n}$ and $k=n+2$.

**Corollary F.** The empirical law of the $s_{j,n}$ converges to the probability measure on $s>0$ of density

```math
\frac{\sqrt3}{\pi}\frac{s^{-1/3}}{1+s^{2/3}+s^{4/3}}.
 \tag{14}
```

For each fixed $j\ge1$, $n^{3/2}s_{j,n}\to \zeta_j$. The $\zeta_j$ are all the zeros, in increasing order, of the entire function

```math
W(z)=\Gamma(5/2)\sum_{h\ge0}(-z)^h
               \sum_{i=0}^h\frac{2^i}{i!\,\Gamma((5+3h)/2-i)}.
 \tag{15}
```

Each is simple and positive, and exactly one lies in each interval specified by

```math
j\pi<\frac{3\sqrt3}{2}\zeta_j^{2/3}<(j+1)\pi,\quad j\ge1.
```

The roots at the other end are given by $s_{n+1-j,n}=1/s_{j,n}$.

**Proof.** The angle as a function of $s=-t>0$ is $\phi(s)=3\arg(1+s^{2/3}e^{i\pi/3})$, increasing from 0 to $\pi$. The root brackets in (11) give

```math
j\pi+\epsilon\le k\phi(s_{j,n})\le (j+1)\pi-\epsilon,\qquad
 \epsilon=\arccos(4.83/(\pi\sqrt3))>0,\quad k\ge8 .
 \tag{16}
```

Indeed at a root with $x\ge0$, $M_k$ lies on the line of angle $k\phi$ by (4), and $\pi|\cos(k\phi)|\le |M_k-i\pi|\le4.83/\sqrt3$. Reflect the other half by parity. Thus the empirical distribution functions converge uniformly to $\phi(s)/\pi$, giving (14) by differentiation. Parity also gives the reciprocal relation.

To identify the finer scale, introduce $W_n(z)=P_n(1-2z/n^{3/2})/P_n(1)$ for $n\ge1$. We first show coefficientwise convergence to (15). For fixed integers $l\ge0,\ \beta\ge1$,

```math
\frac{[y^{n-l}](1+y)^{2n+4}(1-y)^{-\beta}}
      {4^n n^{(\beta-1)/2}}
 \longrightarrow
 \frac{16}{\sqrt\pi\,(\beta-1)!}
    \int_0^\infty v^{\beta-1}e^{-v^2}\,dv
 =\frac{16\cdot2^{-\beta}}{\Gamma((\beta+1)/2)} .
 \tag{17}
```

To see this, let $N=n+2$ and expand $(1-y)^{-\beta}$. At power $r\ge0$ its coefficient is $\binom{r+\beta-1}{\beta-1}$, and the complementary binomial coefficient divided by $\binom{2N}N$ is

```math
\prod_{\nu=0}^{l+1+r}\frac{N-\nu}{N+1+\nu}
 \ \le\ \exp\{-(l+2+r)^2/(2N)\}
```

when $l+2+r\le N$, and is 0 thereafter. For $r/\sqrt n\to v$ the product tends to $e^{-v^2}$ by expanding its logarithm. The Gaussian bound gives integrable tails in the resulting Riemann sum, and $\binom{2N}N\sim4^N/\sqrt{\pi N}$ gives (17). The last equality follows by integration by parts for successive integer values of $\beta$.

In (2) substitute $x=1-2q$. Factoring the two denominators gives

```math
P_n(1-2q)=[y^n]\frac{(1+y)^{2n+4}}{(1-y)^4}
     \left(1+\frac{2qy}{1-y}\right)^{-2n-5}
     \left(1+\frac{2qy(3+y^2)}{(1-y)^3}\right)^{-1}.
```

For the coefficient of $(-q)^h$, choose powers $i,h-i$ respectively in the last two factors. The prefactor then is $2^h\binom{2n+4+i}{i}$, the coefficient index is $n-h$, and (17) applies with $\beta=4+3h-2i$ and the extra polynomial $(3+y^2)^{h-i}$, which multiplies the limit by $4^{h-i}$. Since $\binom{2n+4+i}{i}\sim(2n)^i/i!$, division by $4^n n^{3/2+3h/2}$ gives the inner sum of (15). The case $h=0$ supplies the normalization at 1. This proves coefficientwise convergence.

All zeros of $W_n$ are positive by Theorem E. In its product expansion with constant term 1, the sum of reciprocals of those zeros is $-W_n'(0)$, bounded by a fixed constant $C$ by the convergence just proved. The absolute coefficient at degree $h$ is therefore at most $C^h/h!$. This proves local uniform convergence, in particular that $W$ is entire. Its zeros can only be positive real by local uniform convergence and $W(0)=1$.

The individual zeros of $W_n$ are $z_{j,n}=n^{3/2}s_{j,n}/(1+s_{j,n})$. On fixed bounded positive $z$-intervals,

```math
k\phi\big(z/(n^{3/2}-z)\big)\longrightarrow (3\sqrt3/2)z^{2/3}
```

uniformly. By (16) each fixed $j$ has $z_{j,n}$ in a compact subinterval of the stated open interval for all large $n$. Each limit point is a zero of $W$, and the uniform gap in (16) excludes zeros on the boundary of any interval or below the first one. By the argument principle on a small contour enclosing each limiting zero, the count with multiplicity is at most one in each interval, since $W_n$ has only one there for large $n$. Thus each such zero is simple and the sequence converges to it. The same limit holds for $n^{3/2}s_{j,n}$ since $s_{j,n}\to0$ for fixed $j$. $\square$
