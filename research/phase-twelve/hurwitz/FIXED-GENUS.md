# The one-cycle problem at every fixed genus

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

We keep the convention of [DIAGONAL.md](DIAGONAL.md):

```math
x=\frac{1+t}{1-t},\qquad n=d-2,\quad m=n+1,\qquad
  H_{g,(d)}(t)=\frac{t(1-t)^n}{d}J_{g,n}(x).
```

**Theorem T.** For every integer $g\ge0$ there is $n_0(g)$ such that for all $n\ge n_0(g)$ the polynomial $J_{g,n}$ has $n$ simple roots in $(-1,1)$, strictly interlacing those of $J_{g,n+1}$. Equivalently, after the simple common zero at zero is removed, the one-cycle negative roots in [Coulter–Do–Moskovsky, Conjectures 3.13 and 3.14](https://arxiv.org/pdf/2308.04015#page=17) satisfy strict interlacing at every sufficiently large degree for each fixed genus.

The order of quantifiers here is different from the large-genus results of [HIGH-GENUS.md](HIGH-GENUS.md) and [LINEAR-WINDOW.md](LINEAR-WINDOW.md). The proof does not use their estimates. It takes the full-cycle residue identity (K6)–(K7) from [DIAGONAL.md](DIAGONAL.md), proved there from the hook character formula. For earlier Legendre expansions at small genera and the issues with multiplier approaches see [Abdelli, §§2–5](https://github.com/1khvled/symcat-open-problems/blob/4c14afafb52b266a6b1bb42b1af7e9636e247918/monotone-hurwitz-general-genus/paper/monotone_hurwitz_general_genus.tex).

We give the edge law as well. For $j\ge0$ define the entire function

```math
\mathcal B_j(w)=\sum_{a\ge0}\frac{(-w)^a}{a!(a+j)!}.
```

Let $\vartheta=w\,d/dw$, and let $D_0(z)=1$, with

```math
D_g(z)=(2g-1+z\partial_z)(2g-2+z\partial_z)((1+z)D_{g-1}(z)).
                                                                    \tag{T1}
```

Write $D_{g,k}=[z^k]D_g(z)$. Put

```math
\mathcal F_0=\mathcal B_1,\qquad
 \mathcal F_g(w)=3^g g!\sum_{k=1}^g
       \frac{D_{g,k}}{(2g+k)!}
            \vartheta^{\underline{k-1}}\mathcal B_{2g}(w) \quad(g\ge1),
                                                                    \tag{T2}
```

where $a^{\underline{k}}=a(a-1)\cdots(a-k+1)$, with the empty product 1. For example $\mathcal F_1=\mathcal B_2$.

**Theorem U.** All zeros of $\mathcal F_g$ are simple and positive, and there are infinitely many. If $0<\rho_1<\rho_2<\cdots$ are those zeros and $t_i(d)$ is the $i$-th negative root counted from 0 of the one-cycle polynomial, then for every fixed $g,i$

```math
(d-1)^2 t_i(d)\longrightarrow -\rho_i.
```

The corresponding roots from $-\infty$ are the reciprocals. The coefficients $D_{g,k}$ count permutations of $2g+k$ letters with $k$ odd cycles of length at least three.

The proof has three ingredients. A finite Legendre expansion gives a small perturbation away from the ends of the interval. The end regions have a different limit, with the odd-cycle polynomials providing the real-rootedness needed there. Finally a cancellation in consecutive degrees lets us compare the zeros even where their separation is much smaller than the perturbation of either polynomial.

## 1. A finite identity

Let $P_l$ be the Legendre polynomial, with $P_l(1)=1$ and with superscripts in parentheses denoting derivatives. We use Rodrigues' identity

```math
P_l(x)=\frac{1}{2^l l!}\frac{d^l}{dx^l}(x^2-1)^l .
```

It implies orthogonality to lower degrees by integration by parts, hence $l$ simple zeros in $(-1,1)$ by the sign-change argument. Every derivative of order $j\le l$ has $l-j$ simple interior zeros by Rolle's theorem. The differential equation and the two shifts below follow, for example, by differentiating the generating function $(1-2xz+z^2)^{-1/2}=\sum_l P_l(x)z^l$:

```math
\begin{aligned}
 &(1-x^2)P_l''-2xP_l'+l(l+1)P_l=0,\qquad
                  P_{l-1}'=xP_l'-lP_l,\\
 &(l-j+1)P_{l+1}^{(j)}
          =(l+j+1)xP_l^{(j)}-(1-x^2)P_l^{(j+1)}.                  \tag{T3}
 \end{aligned}
```

For the last equation, differentiate the case $j=0$ and use $P_{l+1}'=(l+1)P_l+xP_l'$, or extract directly from the differentiated generating function.

For a formal variable $v$, set

```math
\begin{aligned}
 f(v,y)&=\frac{2(\cos(v\sqrt{1-y})-\cos v)}{y v\sin v},\\
 A_i(m)&=[v^{2g}y^i] f(v,y)^m,\qquad
 L=m+g,\quad j=g+1,\quad
 Q_k=P_{L-k}^{(j+k)},\quad P=Q_0 .
 \end{aligned}
```

In this paper $Q_k,P$ depend on $m,g$ and $P$ without an index denotes this derivative. The constant term of $f$ in $v$ is 1. Its $v^{2a}$ coefficient has degree at most $a$ in $y$, by the cosine series, and $f(v,0)=1$. Also

```math
[y] f(v,y)=\frac{1-v\cot v}{4}=:a(v),\qquad [v^2]f(v,y)=y/12.
```

For fixed $g$, $A_i(m)=0$ at $i>g$, and for $0\le i\le g$ it is a polynomial in $m$ of degree at most $i$, with leading coefficient at that degree

```math
\beta_i=[v^{2g}]\frac{a(v)^i}{i!},\qquad
       \beta_g=\frac{1}{12^g g!}.                                   \tag{T4}
```

Indeed nonconstant factors at $y=0$ use at least one power of $y$, and selecting $i$ linear terms is the only contribution of degree $i$ in $m$.

We claim the exact identity

```math
J_{g,m-1}(x)=\frac{2}{m(m+1)!}
               \sum_{k=0}^g (-1)^k2^{g-k}(m+g-k)!\,A_{g-k}(m)Q_k(x).
                                                                    \tag{T5}
```

To verify it use $N=m+2g$. Equations (K6)–(K7) give

```math
J_{g,m-1}=\frac{2}{m(m+1)!}\partial_z^{N+1}
         \operatorname{Res}_{w=0}
             \left(\frac{\cosh(z+xw)-\cosh w}{\sinh w}\right)^m
                   \bigg|_{z=0}.
```

The residue extracts the coefficient of $w^{-1}$. Inside this expression $\partial_z=w^{-1}\partial_x$. At $z=0$ the expression being raised to power $m$ is $w(x^2-1)f(\mathrm i w,1-x^2)/2$. We obtain

```math
J_{g,m-1}=\frac{2^{1-m}}{m(m+1)!}
    \frac{d^{m+2g+1}}{dx^{m+2g+1}}
       \sum_{i=0}^g (-1)^{g+i} A_i(m)(x^2-1)^{m+i}.
```

Taking $k=g-i$ and applying Rodrigues' identity proves (T5), also when a derivative vanishes.

For the rest of the proof $g$ is fixed and $m$ grows. Implied constants may depend on $g$. By (T4) we may assume $A_g(m)>0$. Divide (T5) by the positive factor of its $k=0$ term, writing

```math
F_m=P+\sum_{k=1}^g(-1)^k c_k(m) Q_k,\qquad
     c_0=1,\qquad
     c_k(m)=\frac{A_{g-k}(m)}{2^k L^{\underline{k}} A_g(m)} .         \tag{T6}
```

The coefficients are rational functions with

```math
c_k(m)=m^{-2k}\left(\frac{\beta_{g-k}}{2^k\beta_g}+O(m^{-1})\right).
                                                                    \tag{T7}
```

The degree of $F_m$ is $m-1$, its leading coefficient is positive, and it is even or odd according to $m-1$. For $g=0$ there is no perturbation.

## 2. The endpoint limit

On every compact subset of the complex $w$-plane,

```math
2^{j+k}m^{-2j-2k}Q_k(1-2w/m^2)\ \longrightarrow\
                                            \mathcal B_{j+k}(w).
                                                                    \tag{T8}
```

Indeed
$P_l^{(b)}(1)=(l+b)!/[2^b b!(l-b)!]$ for $b\le l$ by the generating function. Taylor expansion gives the $w^a$ coefficient on the left as

```math
\frac{(-1)^a}{a!(j+k+a)!}
  \frac{(L+j+a)!}{(L-j-2k-a)!\, m^{2(j+k+a)}}
```

when the factorials are defined and zero otherwise. The last fraction tends to 1 for every fixed $a$, and is bounded by $3^{2(j+k+a)}$ for large $m$ uniformly over the nonzero coefficients. This proves (T8), including convergence of all derivatives on compact subsets.

It follows that the limit of $2^jm^{-2j}F_m(1-2w/m^2)$ is

```math
\frac1{\beta_g}\sum_{k=0}^g
                  \frac{(-1)^k\beta_{g-k}}{4^k}\mathcal B_{j+k}(w).
                                                                    \tag{T9}
```

We identify this with (T2). The case $g=0$ is immediate. For $g\ge1$, the coefficient of $(-w)^a/a!$ in (T9) equals

```math
\begin{aligned}
 &\frac{(-1)^g}{4^g\beta_g(a+2g+1)!}[v^{2g}](v\cot v)^{a+2g+1}\\
 &\qquad=\frac{1}{4^g\beta_g(a+2g)!}\,
         \frac1{a+1}[u^{2g}]
                       \left(\frac{\operatorname{atanh}u}{u}\right)^{a+1}.
 \end{aligned}                                                       \tag{T10}
```

For the first line expand $(1-4a(v))^{a+2g+1}$ by (T4), using the function $a(v)$ defined above. For the second line change variable to $s=\tan v$ in the coefficient residue. It becomes

```math
[s^{a+2g}]\frac{(\arctan s)^a}{1+s^2}
      =\frac{a+2g+1}{a+1}[s^{a+2g+1}](\arctan s)^{a+1}.
```

Putting $s=\mathrm i u$ cancels the sign.

Define $b_{g,k}$ by

```math
\exp\left(z\sum_{h\ge1}\frac{v^h}{2h+1}\right)
                         =\sum_{g,k\ge0} b_{g,k}v^g z^k .
```

The last factor of (T10), including $1/(a+1)$, equals
$\sum_{k=1}^g b_{g,k} a^{\underline{k-1}}$ by the binomial formula. The exponential counts permutations with $k$ cycles of lengths $2h+1\ge3$ for which $\sum h=g$, with coefficients divided by $(2g+k)!$. Indeed ordered cycles of prescribed lengths give $(2g+k)!/\prod(2h+1)$ possibilities, and division by $k!$ forgets the order.

Acting by $2v\partial_v+z\partial_z$ on the exponential multiplies it by $zv/(1-v)$. Thus

```math
(2g+k)b_{g,k}=(2g-2+k)b_{g-1,k}+b_{g-1,k-1}
```

with coefficients outside the range set to zero. After multiplication by $(2g+k-1)!$ this is (T1) for $D_{g,k}=(2g+k)! b_{g,k}$. In particular $4^{-g}/\beta_g=3^g g!$ gives precisely (T2). This proves the endpoint convergence, in the form

```math
2^jm^{-2j}F_m(1-2w/m^2)\longrightarrow\mathcal F_g(w)             \tag{T11}
```

locally uniformly, also after differentiation in $w$.

## 3. Real and simple zeros of the limiting functions

We first record two elementary preservation arguments.

1. For $c\ge0$, the operator $c+z\partial_z$ maps polynomials with nonpositive roots and positive leading coefficient to polynomials of the same kind or zero. For $c>0$, this follows by applying Rolle's theorem to $t^c f(-t)$ on $t\ge0$ between its zeros including 0, keeping multiplicities; the case $c=0$ is ordinary differentiation and multiplication by $z$. The new roots lie between the old roots and zero. It follows by (T1) that $D_g$ has all roots in $[-1,0]$, and for $g\ge1$ it has a simple zero at 0 by the positive count of one long cycle.
2. For an integer $a\ge0$, dividing the coefficient of $z^k$ by $(a+k)!$ preserves nonpositive zeros, and likewise nonnegative zeros. For a degree $l$ polynomial $P$, apply the differential operator with symbol $z^lP(1/z)$ to $z^{l+a}$ and divide by $(l+a)!z^a$. The result is exactly the indicated polynomial. The operator factors into real first-order terms, each preserving real-rootedness: $f'/f$ has strictly negative imaginary part above the axis for nonconstant real-rooted $f$. Signs of coefficients then give the claimed half-line after factoring out initial zeros.

In particular $\mathcal B_j$ is the locally uniform limit of the polynomials

```math
B_{M,j}(w)=\sum_{a=0}^M
                      \binom Ma\frac{(-w/M)^a}{(a+j)!},
```

whose roots are positive by the second argument applied to $(1-w/M)^M$. Thus all its zeros are positive. They are simple by the differential equation

```math
w\mathcal B_j''+(j+1)\mathcal B_j'+\mathcal B_j=0,
            \qquad \mathcal B_j'=-\mathcal B_{j+1},                 \tag{T12}
```

which follows directly from the series. Existence of infinitely many is also proved in §4.

For $g\ge1$, the polynomial

```math
C_g(z)=\sum_{k=1}^g b_{g,k}z^{k-1}
```

has only negative zeros, by dividing the coefficients of $D_g(z)/z$ by $(2g+1+(k-1))!$ as above. Write $C_g=C_g(0)\prod_i(1+\delta_i z)$ with $\delta_i>0$. Define the finite differential operator

```math
\mathcal T f(w)=\sum_{k=1}^g b_{g,k} w^{k-1} f^{(k-1)}(w).
```

It preserves real-rootedness. In fact apply
$\prod_i(1+\delta_i w\partial_y)$ to $f(y)$, multiply by $C_g(0)$, then take $y=w$. At every step the polynomial is nonvanishing when $w,y$ are both above the real line. With $w$ fixed there, the logarithmic derivative in $y$ has nonpositive imaginary part, whereas $-1/(\delta_i w)$ has positive imaginary part. This proves the assertion, including the case of a constant input in $y$. Alternating coefficients are preserved, and the constant multiplier is positive. Since $\vartheta^{\underline a} f=w^a f^{(a)}$, (T2) and approximation by $B_{M,2g}$ show that all zeros of $\mathcal F_g$ are positive.

For simplicity, put $f=\mathcal B_{2g}$ and suppose $r$ is a multiple zero of $\mathcal T f$. For any zero $s\ne r$ of $f$, the function

```math
f(w)+\epsilon\frac{f(w)}{w-s}
```

is a locally uniform limit of real-rooted polynomials for every real $\epsilon$. Indeed choose a root $s_M$ tending to $s$ in $B_{M,2g}$, and move it to $s_M-\epsilon$. The quotients converge locally uniformly, first on circles around $s$ and then inside by the maximum modulus principle. Applying $\mathcal T$ preserves this approximation and hence reality of all zeros. It follows that

```math
\mathcal T\!\left(\frac{f(w)}{w-s}\right)(r)=0.
```

Otherwise, near a zero of order $l\ge2$ rescale $w-r=|\epsilon|^{1/l}z$ and divide by $|\epsilon|$. The resulting limit is a nonzero multiple of $z^l$ plus a nonzero real constant, with a choice of sign giving a nonreal root. Local uniform convergence gives a contradiction.

There are infinitely many choices of $s$. The last displayed value is a polynomial in $1/(r-s)$. If $f(r)\ne0$ its degree is $g$, with nonzero leading coefficient
$(-1)^{g-1}(g-1)!b_{g,g}r^{g-1}f(r)$. If $f(r)=0$, then $f'(r)\ne0$. For $g\ge2$ the degree is then $g-1$, with nonzero leading coefficient
$(-1)^{g-2}(g-1)! b_{g,g}r^{g-1} f'(r)$.
Both cases contradict infinitely many zeros of that polynomial. For $g=1$, $\mathcal T$ is already scalar. This proves simplicity.

## 4. Matching the number of roots at an endpoint

We prove that for arbitrarily large positive zeros $R$ of $\mathcal B_j'$ the functions $\mathcal F_g,\mathcal B_j$ have the same number of zeros in $|w|<R$, with none on its boundary. This count will fix the index of the first root in the remaining interval.

For $s>0$ put $V(s)=s^{j+1/2}\mathcal B_j(s^2/4)$. By (T12),

```math
V''+\left(1-\frac{j^2-1/4}{s^2}\right)V=0 .
```

For large $s$ a continuous argument $\omega$ of $V'+\mathrm i V$ has derivative

```math
\omega'=1-\frac{j^2-1/4}{s^2}\sin^2\omega\in[1/2,2].
```

The two components cannot vanish together. Thus $V$ has infinitely many positive zeros, with consecutive large zeros separated by at least $\pi/2$. Between consecutive zeros of $\mathcal B_j$ take any zero $R$ of its derivative by Rolle. At $S=2\sqrt R$, $V'/V=(j+1/2)/S$, so $\omega(S)$ is bounded away from integer multiples of $\pi$. Consequently $S$ stays a fixed positive distance from every zero of $V$ for all large such $R$.

We next bound the logarithmic derivatives on the whole circle. Let $r$ run over positive zeros of $\mathcal B_j$. For the above choices of $R$,

```math
\sum_{r\le 2R}\frac1{|R-r|}
                                  =O\left(\frac{\log R}{\sqrt R}\right).
```

Indeed $|R-r|\ge S|S-2\sqrt r|/4$ and the separated $s$-zeros give a harmonic sum. For the approximants $B_{M,j}$ use their positive zeros $r_M$ counted with multiplicities. The same bound holds in the limit superior over $M$ for $r_M\le2R$, by local convergence and simplicity, allowing a slightly enlarged cutoff to avoid boundary zeros. For the remaining roots use

```math
\sum_{r_M>2R}\frac1{r_M-R}\le 3\sum_{r_M}\frac1{r_M+R}
  =-3\,\frac{B_{M,j}'(-R)}{B_{M,j}(-R)}
     \ \longrightarrow\ 3\,\frac{\mathcal B_{j+1}(-R)}{\mathcal B_j(-R)}
     \le\frac{3}{\sqrt R}.
```

For the inequality, give the nonnegative integers probabilities proportional to $R^a/[a!(a+j)!]$. Then $\mathbb E[a(a+j)]=R$ by shifting the index, so $\mathbb E[a]\le\sqrt R$, and the ratio of functions is $\mathbb E[a]/R$.

On $|w|=R$, $|B_{M,j}^{(k)}(w)/B_{M,j}(w)|$ is bounded by $(\sum |R-r_M|^{-1})^k$, by the product rule. Taking the limit at fixed $R$ and using (T12) we obtain

```math
\max_{|w|=R}\left|\frac{\mathcal B_{j+k}(w)}{\mathcal B_j(w)}\right|
                         \le \left(K_j\frac{\log R}{\sqrt R}\right)^k
                         \qquad(1\le k\le g)
```

for an absolute constant at each fixed $j$. Now (T9) has leading term $\mathcal B_j$, so Rouché's theorem gives the asserted count for all sufficiently large such $R$. It follows also that $\mathcal F_g$ has infinitely many positive zeros.

## 5. The interval between the endpoints

Write $W=1-x^2$. At a real point with $|x|<1,\ m\sqrt W\ge1$, put

```math
b=\sqrt W/m,\qquad E=|P|+b|P'|.
```

For all fixed $k\le g$, uniformly on this range,

```math
|Q_k|+b|Q_k'|\le K_g b^{-k}E.                \tag{T13}
```

In fact differentiating the first equation in (T3) gives

```math
W P^{(h+2)}=2(j+h+1)xP^{(h+1)}
                      -(n-h)(n+2j+h+1)P^{(h)}.
```

Multiplying by $b^{h+2}/W$ on the solved right hand side bounds $b^i|P^{(i)}|$ by $K_gE$ for $i\le g+1$, since $b/W\le1$ and $m^2 b^2/W=1$. The shift for $P_{l-1}'$ gives

```math
Q_{k+1}=(x\partial_x-(n-2k))Q_k.
```

Iterating these first-order operators gives a sum of terms $x^i P^{(i)}$ with coefficients $O_g(m^{k-i})$ in $Q_k$. Since $mb\le1$, the derivative bounds prove (T13).

It follows from (T6)–(T7) that

```math
|F_m-P|+b|F_m'-P'|
                           \le \frac{K_g}{m\sqrt W} E.               \tag{T14}
```

Choose $R$ as in §4 so large that at $m\sqrt W\ge\sqrt R$ the factor on the right is less than $1/4$. Write $h$ for the common number of zeros in §4. The zero $R$ of $\mathcal B'_j=-\mathcal B_{j+1}$ is simple, so by (T8) for all sufficiently large $m$ there is a real zero $x_m=1-2R_m/m^2$ of $P'$ with $R_m\to R$. Since $R$ is not a zero of either limiting function, (T8), (T11) and simplicity show that $P,F_m$ each have exactly $h$ roots in $(x_m,1)$, all real and simple. Indeed in the $w$ variable each limiting zero lies in a small disjoint disk centered on the positive axis with exactly one approximating zero. Reality follows by conjugation. A closed annulus about $|w|=R$ can be kept free of zeros. Parity gives the same statement at the left end.

On $[-x_m,x_m]$ we have $m\sqrt W\ge\sqrt R$ for large $m$. At every critical point of $P$ in this interval the sign of $F_m$ agrees with that of $P$, by (T14). These signs alternate. The first and last critical points are $-x_m,x_m$, and each interval between consecutive critical points contains exactly one zero of $P$, by its simplicity and Rolle's theorem. There are therefore $n-2h$ such intervals, each giving at least one zero of $F_m$ by the sign comparison. Together with the endpoint counts this exhausts $\deg F_m=n$. This proves the simple-root assertion in Theorem T.

For any prescribed index in Theorem U we may take $R$ even larger. The local convergence now gives $m^2(1-x_i)/2\to\rho_i$ for the $i$-th root counted from 1, which implies the stated law since $t=(x-1)/(x+1)$. Parity gives the reciprocal statement. This completes Theorem U. $\square$

## 6. Neighboring degrees

The small separation of neighboring extreme roots requires a comparison that keeps the common perturbation. In (T6) set $c_0=1$, as already specified. Using the last identity in (T3) at $l=L-k$ and derivative order $j+k$, we get exactly

```math
\begin{aligned}
 mF_{m+1}
   &=(L+j+1)xF_m-WF_m'+\mathcal E_m,\\
 \mathcal E_m
   &=\sum_{k=1}^g (-1)^k\delta_k
                       \big[(L+j+1)xQ_k-WQ_k'\big],\\
 \delta_k&=\frac{m}{m-2k}c_k(m+1)-c_k(m)=O_g(m^{-2k-2}).            \tag{T15}
 \end{aligned}
```

Here $m>2g$. To see the cancellation in the last bound, expand the rational function $m^{2k}c_k(m)$ at infinity through the linear term in $1/m$. Replacing $m$ by $m+1$ changes this function by $O(m^{-2})$, and

```math
\frac{m}{m-2k}(1+1/m)^{-2k}=1+O_g(m^{-2}).
```

The coefficient $L+j+1$ in the shift is independent of $k$, which gives the same derivative acting on the entire sum.

At a zero of $F_m$ in $[-x_m,x_m]$, (T14) implies $|P|\le E/4$ and $b|F_m'|\ge E/2$. Hence

```math
W|F_m'|\ge\tfrac12 m\sqrt W E.
```

On the other hand, (T13) gives

```math
|\mathcal E_m|\le K_g\sum_{k=1}^g
          m^{-2k-2}(m+W/b)b^{-k} E
                \le K_g' m^{-1}E
```

since $m\sqrt W\ge1$ and $W/b\le m$. Thus the error is smaller in modulus than $WF_m'$ for all sufficiently large $m$.

At the $h$ right endpoint roots, write $x=1-2w/m^2$. Each $w$ tends to a positive simple zero of $\mathcal F_g$. Consequently $W\asymp_g m^{-2}$ and $|F_m'|\asymp_g m^{2j+2}$ there by (T11), where $R$ is now fixed in terms of $g$. Equation (T8) also gives $|Q_k|=O_g(m^{2j+2k})$ and $|Q_k'|=O_g(m^{2j+2k+2})$. Thus

```math
W|F_m'|\asymp_g m^{2j},\qquad
                    |\mathcal E_m|=O_g(m^{2j-1}).
```

Parity covers the left endpoint. These estimates prove at every zero $\xi$ of $F_m$ that

```math
\frac{F_{m+1}(\xi)}{F_m'(\xi)}<0 .
```

The signs alternate at consecutive zeros and force one root in each intervening interval. At the two extreme zeros the signs, compared with the positive leading coefficient of $F_{m+1}$, force one further root on either side. All these zeros are interior to $(-1,1)$ by §5 applied at $m+1$. This proves strict interlacing. Since $F_m$ is a positive multiple of $J_{g,m-1}$ and $t=(x-1)/(x+1)$ is strictly increasing on this interval, Theorem T follows. $\square$
