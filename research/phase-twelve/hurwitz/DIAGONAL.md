# A stable polynomial for the one-cycle diagonals

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

For $d=n+2\ge2$ and $g\ge0$ use the one-cycle convention

```math
H_{g,(n+2)}(t)=\frac{t(1-t)^n}{n+2}\,J_{g,n}(x),
       \qquad x=\frac{1+t}{1-t},\qquad p=\frac{1+x}{2}.
```

Thus $p^d d H_{g,(d)}((p-1)/p)=(x^2-1)J_{g,d-2}(x)/4$.
Here the length of the transposition word is $N=d-1+2g$.
Consider all admissible degrees at a common length:

```math
K_N(x,u)=\sum_{g=0}^{\lfloor(N-1)/2\rfloor}
                \frac{(N-2g+1)!}{2}\,J_{g,N-2g-1}(x)u^g,\qquad N\ge1.
                                                              \tag{K1}
```

For instance $K_1=1,\ K_2=3x,\ K_3=15x^2-3+u$.

**Theorem K.** Define $\alpha=(1,1,\tfrac12,\tfrac12)$ and

```math
T_1=1,\qquad
   T_{N+1}=\sum_{i=1}^4\big(\alpha_i N X_i T_N-X_i^2\partial_i T_N\big).
                                                              \tag{K2}
```

These are homogeneous real stable polynomials of degree $N-1$ with nonnegative coefficients. They satisfy the polynomial identity

```math
K_N(x,u)=T_N\big(x-1,x+1,x-\sqrt{1-u},x+\sqrt{1-u}\big).       \tag{K3}
```

At every real $u\le1$, $K_N(\cdot,u)$ has simple real roots strictly interlacing those of $K_{N+1}(\cdot,u)$. For $0\le u\le1$ all roots lie in $(-1,1)$.

More generally for arbitrary real $a_i$ with $a_1\ne a_2$, the polynomials $T_N(x-a_1,\ldots,x-a_4)$ have simple roots strictly inside the convex hull of the shifts and strictly interlace their successors. Their ordered roots are nondecreasing in each shift, and changing the shifts by at most $\delta$ changes each ordered root by at most $\delta$.

The one-cycle problem for fixed genus asks about the individual coefficients of $u$ in (K1). The theorem concerns the sums at a common length. Its proof does not assume any root conjecture for these coefficients.

## 1. A residue identity for a full cycle

We derive (K3) from the fixed-permutation character formula (4) in [HIGH-GENUS.md](https://github.com/F1Justin/MathLab/blob/23f29a45ca23a8a3fda24fb6876060787134b6c5/research/phase-twelve/hurwitz/HIGH-GENUS.md). The ingredients of that formula are reviewed there in §9. Put $m=d-1\ge1$, and let $C_{N,m}$ be the coefficient for the fixed $d$-cycle in length $N$, including the $p$-normalization. Every such word is transitive. Only hooks $(m+1-a,1^a)$, $0\le a\le m$, contribute, with dimensions $\binom ma$, characters $(-1)^a$ and contents $-a,\ldots,m-a$. The character assertion also follows by extracting the single power sum in Jacobi–Trudi. All entries except one must then be $h_0$, forcing $\lambda_i=1$ for $i\ge2$ and the nonconstant entry to be the last in the first row. The dimension counts the choices of labels below the corner.

Each hook term is bounded at infinity and has only simple poles. To take its coefficient at length $N\ge1$, index the content by $j=b-a$ with $0\le b\le m$. Multiplying by $1-jz$ and evaluating at $1/j$ gives the content product

```math
\frac{\prod_{i=0}^m(a+jp-i)}
                         {j\,(-1)^{m-b} b!(m-b)!}
```

when $j\ne0$. Consequently

```math
C_{N,m}=\frac1{(m+1)!\,m!}
       \sum_{a,b=0}^m(-1)^{m-a-b}\binom ma\binom mb
       (b-a)^{N-1}\prod_{i=0}^m(a+(b-a)p-i).
                                                              \tag{K4}
```

The $a=b$ summand is zero even at $N=1$, using $0^0=1$. Therefore

```math
C_{N,m}=\frac{(-1)^m(N-1)!}{m!}[v^{m+1}z^{N-1}]
 \big((1-e^{-z}(1+v)^{1-p})(1-e^z(1+v)^p)\big)^m .
```

With $1+v=e^{2w}$, the inner product becomes
$2e^w(\cosh w-\cosh(z+xw))$. Set

```math
R=\frac{\cosh(z+xw)-\cosh w}{\sinh w},\quad Y=\coth w,\quad
    A_m=\operatorname {Res}_{w=0}\frac{R^m}{\sinh^2 w},\quad
    B_m=\operatorname {Res}_{w=0} R^m ,
```

where residues denote the coefficient of $w^{-1}$. The change of variable in the coefficient integral, including $dv=2e^{2w}dw$, gives

```math
C_{N,m}=\frac{\partial_z^{N-1}A_m(0)}{2m!}.
```

Write $D=\partial_w-x\partial_z$. Direct differentiation yields

```math
DR=-1-YR,\quad DY=1-Y^2,\quad R_{zz}=R+Y,\quad R_z^2=R^2+2YR+1.
```

Hence $(D^2-\partial_z^2)R^m=m(m+1)(Y^2-1)R^m$. The residue of a $w$-derivative vanishes, giving

```math
m(m+1) A_m=(x^2-1)\partial_z^2 B_m.        \tag{K5}
```

## 2. The implicit function and its derivatives

Lagrange inversion applied to $W=y(wR)|_{w=W}$ gives

```math
W=\sum_{m\ge1}\frac{y^m}{m}B_m,\qquad
                \sinh W+y\cosh W=y\cosh(z+xW).                \tag{K6}
```

The expression $wR$ is regular at the origin. Since its constant term as a series in $w$ is $\cosh z-1$, Lagrange inversion can first be applied over the Laurent series field in $z$, and the result has no negative powers of $z$. At $z=0$, $W=W_z=0$ by (K6).

Combining (K4)–(K6) with $C_{N,m}=(x^2-1)J_{g,m-1}/4$ gives

```math
[y^m]\,\partial_z^{N+1} W(0)
                   =\frac{(m+1)!}{2}J_{g,m-1}(x)
                \qquad(N=m+2g,\ g\ge0).
```

The other coefficients are zero by length and parity of factorizations of a full cycle. Thus

```math
\partial_z^{N+1} W(0)=y^N K_N(x,y^{-2}). \tag{K7}
```

Put $v=W_z,\ s=z+xW,\ E=\cosh W+y\sinh W$, and
$\Gamma(v)=(1+(x-1)v)(1+(x+1)v)$. Then

```math
E^2=1+y^2\sinh^2s,\qquad
    \frac{v}{1+xv}=\frac{y\sinh s}{E},\qquad
    \Gamma(v)=\frac{(1+xv)^2}{E^2}.
```

Differentiate the quotient identity, using $s_z=1+xv$:

```math
v_z=y\Gamma(v)^{3/2}\cosh s
               =y\Gamma(v)\sqrt{\Gamma(v)+v^2/y^2}.             \tag{K8}
```

All square roots of power series in $v$ here have constant term 1. If $X_i$ are the four arguments in (K3) with $u=y^{-2}$, the last side equals $y\varphi(v)$ for $\varphi(v)=\prod_i(1+X_i v)^{\alpha_i}$. Iterating the chain rule gives

```math
\partial_z^N v
            =y^N \varphi(v)^N
                 T_N\left(\frac{X_1}{1+X_1v},\ldots,
                            \frac{X_4}{1+X_4v}\right).
```

Indeed the derivative of each argument in $v$ is minus its square, and the logarithmic derivative of $\varphi$ is the $\alpha$-weighted sum of the arguments. At $z=0$, $v=0$, so (K7) proves (K3). Symmetry in the two half-weight coordinates removes the square root in (K3).

## 3. Stability and strictness

Each monomial $X^b$ in $T_N$ contributes $(\alpha_i N-b_i)X^{b+e_i}$ in direction $i$ with its existing coefficient. For $i=1,2$ the degree is at most $N-1$ by homogeneity, and $X_i^{N-1}$ has coefficient 1. In each half-weight variable the degree is at most $\lfloor N/2\rfloor$: at even $N$ the top exponent cannot increase and at odd $N$ it can increase by one. These facts follow simultaneously by induction and show nonnegativity.

Real stability means nonvanishing when every variable has positive imaginary part. Assume this for $T_N$. With all variables in the upper half-plane, fix the other three and let $b$ run over the $\ell$ roots, with multiplicities, of $T_N$ in $X_i$. They have nonpositive imaginary part. The $i$-th contribution to the quotient $T_{N+1}/T_N$ is

```math
(\alpha_i N-\ell)X_i
                         +\sum_b \frac{-X_i b}{X_i-b}.          \tag{K9}
```

For $b\ne0$ the summand is the reciprocal of $1/X_i+1/(-b)$, of strictly negative imaginary part before reciprocation. A zero $b$ contributes zero. The linear term has nonnegative imaginary part, strictly positive for either full-weight variable. This proves that the quotient has positive imaginary part, and establishes stability by induction from $T_1$.

For strictness allow a subset $S$ of active coordinates containing at least one full-weight coordinate. Specialize them to $x-a_i$ with real shifts and the others to zero. Write the result as $F_N(x)$. Its degree is $N-1$ with positive leading coefficient by the pure powers already exhibited. It is real-rooted by stability and passage to the limit from positive imaginary parts in the zero coordinates. Similarly $F_{N+1}/F_N$ maps the upper half-plane into its closure. It has the form

```math
A x+B-\sum_c\frac{w_c}{x-c},
                       \qquad A>0,\quad w_c>0,                  \tag{K10}
```

where $c$ runs over the actual poles after cancellation. In fact the poles must be real and simple with negative residues, by considering the sign of the imaginary part on a small upper semicircle around each pole. The slope follows at infinity by the degrees and leading coefficients. In particular the derivative is positive away from the poles.

At a simple real root $r$ of $F_N$, the ratios $\partial_i T_N/F_N'(r)$, evaluated at the specialized point, are nonnegative for $i\in S$, and sum to 1. To see this, increase just the $i$-th argument by $i_{\mathbb C}\epsilon$, where $i_{\mathbb C}^2=-1,\ \epsilon>0$. The nearby root moves by $-i_{\mathbb C}\epsilon\,\partial_i T_N/F_N'(r)+O(\epsilon^2)$. Stability prevents it from entering the open upper half-plane. This argument still works with the other inactive coordinates zero by specialization and the nonvanishing leading coefficient.

We claim inductively that at every real $r$ with all **active** values $r-a_i\ne0$, any root of $F_N$ is simple and cannot be shared with $F_{N+1}$. The simplicity assertion starts at $N=1$. At a simple root, (K2) and the sign property just proved give

```math
\frac{F_{N+1}(r)}{F_N'(r)}
                 =-\sum_{i\in S}(r-a_i)^2
                               \frac{\partial_i T_N}{F_N'(r)}<0 .
```

At a root of $F_{N+1}$ with the same condition, $F_N\ne0$, and (K10) shows that this new root is simple. This completes the induction.

Now take all four shifts with $a_1\ne a_2$. At any real $r$, delete the coordinates vanishing there. At least one full-weight coordinate remains. The values of $T_N,T_{N+1}$ at $r$ are unchanged by deletion, so the claim excludes any common root. All roots of $T_N(x-a_1,\ldots,x-a_4)$ are then actual poles of (K10), and hence simple. The quotient increases from $-\infty$ to $+\infty$ between any two consecutive poles and on the two exterior intervals. This gives strict interlacing. Homogeneity, nonnegativity and the pure powers exclude roots at and beyond either extreme shift.

For a simple root its derivative in the shift $a_i$ is $\partial_i T_N/F_N'$, already shown nonnegative. Ordering the roots continuously extends monotonicity through coincidences of the two full-weight shifts by approximation. More explicitly, when moving just $a_1$ or $a_2$ there is at most one exceptional value, and when moving a half-weight shift with $a_1=a_2$ one can first separate the full-weight shifts and then take the limit. Increasing all shifts by the same number increases each root by that number. The sup-norm bound follows by comparison with the two common shifts $\pm\delta$. Applying these statements to (K3) completes the proof. $\square$
