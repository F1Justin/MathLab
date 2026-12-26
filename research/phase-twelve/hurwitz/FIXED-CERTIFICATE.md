# A finite all-degree certificate for one cycle

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

We give an algebraic criterion reducing the full infinite sequence at a fixed genus to integer arithmetic on bounded-degree polynomials. Unlike the asymptotic argument in [FIXED-GENUS.md](FIXED-GENUS.md), this uses both ends of the coefficient list symmetrically. Its statement and proof do not require Theorem T, the endpoint limit, or a genus induction hypothesis.

Let $n=d-2,\ m=n+1,\ N=n+2g+2$, and

```math
H_{g,n}(t)=(1-t)^n J_{g,n}((1+t)/(1-t))=\sum_{a=0}^n h_{g,n,a}t^a .
```

Thus the one-cycle polynomial of [Coulter–Do–Moskovsky, §3](https://arxiv.org/pdf/2308.04015#page=17) is $tH_{g,n}(t)/d$. Fix an integer $g\ge2$, and set $r=g-1$ in this paper only.

**Theorem V (finite criterion).** There are real polynomials $B_0(s),\ldots,B_r(s)$ of degree at most $5r$ such that for every integer $n\ge0$,

```math
\begin{aligned}
 S_n(t)&=\frac{n!}{(n+2)!\,N!}
       \sum_{a=0}^n (a+2g)!(n-a+2g)!\,h_{g,n,a} t^a\\
       &=\sum_{0\le j\le\min(r,\lfloor n/2\rfloor)}
                       B_j(n)\,t^j(1+t)^{n-2j},\\
 B_j(n)&=0\quad(2j>n).
 \end{aligned}                                                       \tag{V1}
```

Put $R_n(z)=\sum_{j=0}^r B_j(n) z^j$, allowing also formal or real $n$ on this right side. Let $M(n)$ be the real symmetric $r\times r$ matrix defined by

```math
(1,x,\ldots,x^{r-1}) M(n) (1,y,\ldots,y^{r-1})^{\mathsf T}
     =\frac{R_{n+1}(x)R_n(y)-R_n(x)R_{n+1}(y)}{x-y}.                 \tag{V2}
```

Its leading principal minor of order $k$ is a polynomial of degree at most $10rk$ in $n$.

For any integer $n\ge 2r$, suppose all $B_j(n), B_j(n+1)$ are strictly positive and $M(n)$ is positive definite. Then $H_{g,n}, H_{g,n+1}$ have simple negative roots strictly interlacing. In particular if the finite algorithm of §3 verifies all the prescribed inequalities and direct checks at $g$, this conclusion holds at that genus for **every** $n\ge0$.

The conditions are sufficient. Failure of a condition for a particular degree is allowed, in which case one can test that edge directly. The proof of the criterion, including the finite scope of every calculation, follows.

## 1. The degree reduction

Put $\operatorname{sinhc}(z)=\sinh(z)/z$, with constant term 1. Introduce the homogeneous degree $2g$ part of a bivariate series:

```math
\left[\frac{\operatorname{sinhc} A\operatorname{sinhc} B}
                {\operatorname{sinhc}(A-B)}\right]^m_{\deg 2g}
      =\sum_{i=1}^{2g-1} e_i(m) A^i B^{2g-i}.                        \tag{V3}
```

Here the bracket means first raise the series to power $m$, then take the indicated homogeneous part. With either variable zero the series is 1, so the pure powers do not occur. The ratio is 1 plus terms starting in degree two and is symmetric in $A,B$. The binomial expansion shows that each $e_i(m)$ is a polynomial of degree at most $g$, divisible by $m$, and $e_{2g-i}=e_i$.

The exact identity behind (V1) is, with $b=n-a$,

```math
h_{g,n,a}=\frac{N!}{4^g m(m+1)!}
            \sum_{i=1}^{2g-1} e_i(m)
                        \binom{m+i}a\binom{m+2g-i}b .                \tag{V4}
```

Use the residue identity just before (T5) in [FIXED-GENUS.md](FIXED-GENUS.md), or (K6)–(K7) of [DIAGONAL.md](DIAGONAL.md). It gives

```math
J_{g,n}(x)=\frac{2}{m(m+1)!}\partial_x^N [w^{m+2g}]
                    \left(\frac{\cosh(xw)-\cosh w}{\sinh w}\right)^m .
```

Set $A=(x+1)/2,\ B=(x-1)/2$. The ratio is

```math
2w AB\,\frac{\operatorname{sinhc}(Aw)\operatorname{sinhc}(Bw)}
                            {\operatorname{sinhc}((A-B)w)},
```

and $\partial_x=(\partial_A+\partial_B)/2$ along this line. Therefore after taking the indicated coefficient we must apply $(\partial_A+\partial_B)^N$ to the sum of $e_i A^{m+i} B^{m+2g-i}$, times $2^{m+1-N}/[m(m+1)!]$. The coefficient of $A^a B^b$ after this differentiation is $N!$ times the sum of binomial products in (V4). Finally $x=(1+t)/(1-t)$ gives $A=1/(1-t),\ B=t/(1-t)$. The coefficient of $t^a$ is the same by symmetry, and $m+1-N=-2g$. This proves (V4).

For a number $z$, use $z^{\underline k}$ and $z^{\overline k}$ for the falling and rising products of $k$ consecutive factors, starting at $z$. Divide the coefficient of $t^a$ in $S_n$ by $\binom n a$. By (V4) it equals the evaluation at $a,b$ of

```math
P(a,b)=\frac{1}{4^g}\sum_{i=1}^{2g-1}
   \frac{e_i(m)}{m}
     (m+2)^{\overline{i-1}}(m+2)^{\overline{2g-i-1}}
     (a+2g)^{\underline{i-1}} (b+2g)^{\underline{2g-i-1}},
        \qquad m=a+b+1.                                             \tag{V5}
```

Indeed $m+i-a=b+1+i$ and $m+2g-i-b=a+1+2g-i$. These are precisely the two factorials left from the binomial coefficients. The common normalization in (V1) removes $(m+1)!^2$ from the numerator of the product in (V4).

This is a symmetric polynomial in $a,b$ of total degree at most $5r$. Keeping $a+b=n$ fixed it has degree at most $2r$ in $a$, since only the last two factors depend on $a$ in that substitution. Consequently it has a unique expansion

```math
P(a,b)=\sum_{j=0}^r p_j(n)\,a^{\underline j}b^{\underline j},
                         \qquad \deg p_j\le5r-2j.                   \tag{V6}
```

Indeed the ring of symmetric polynomials is generated by $n=a+b$ and $ab$, of degrees one and two. In $ab$, the factor $a^{\underline j}b^{\underline j}=\prod_{k=0}^{j-1}(ab-kn+k^2)$ is monic of degree $j$ and has total degree $2j$. The degree in $ab$ is at most $r$ because $ab=a(n-a)$ has degree two in $a$ at fixed $n$. Triangular substitution proves (V6) with the stated bounds.

Finally

```math
\sum_{a=0}^n\binom n a a^{\underline j}(n-a)^{\underline j} t^a
            = n^{\underline{2j}} t^j(1+t)^{n-2j}
```

for $n\ge2j$ by the binomial theorem, with zero left side for $n<2j$. Thus (V1) holds with $B_j(n)=n^{\underline{2j}}p_j(n)$, of degree at most $5r$. This degree bound also gives the asserted bound for the leading minors, since each entry of (V2) has degree at most $10r$.

## 2. The Bézout matrix and factorial divisions

Suppose $n\ge2r$ satisfies the test of Theorem V. If $\zeta$ were a nonreal zero of $R_n$, the right hand side of (V2) would vanish at $x=\zeta,y=\overline\zeta$, contrary to positive definiteness. All roots are therefore real, and they are negative by coefficient positivity. At any root $\xi$ the diagonal value in (V2) is $-R_n'(\xi) R_{n+1}(\xi)>0$. This proves simplicity and absence of common roots. The quotient $R_{n+1}/R_n$ thus has simple poles with negative residues, and positive limit at infinity. It increases between poles, with a zero in each gap. After the last pole it increases from $-\infty$ to a positive value at 0, giving the last zero. In particular the $r$ roots for $n+1$ are strictly to the right of the corresponding ones for $n$, with alternation.

Now $z=t/(1+t)^2$ increases from $-\infty$ to 0 on $(-1,0)$, and is unchanged by $t\mapsto1/t$. By (V1), on $(-1,0)$ the same alternation holds for $S_n,S_{n+1}$, with the first root belonging to $S_n$ and the last to $S_{n+1}$. The reciprocal roots alternate in reverse order below $-1$. At $-1$ the two multiplicities are exactly $n-2r$ and $n-2r+1$, respectively, since both leading $B_r$'s are positive. Thus $S_n,S_{n+1}$ weakly interlace with no zero at zero.

We explain why reverting the factorial factors gives *strict* interlacing. The following elementary facts also cover the possible repeated root at $-1$.

* If two real-rooted polynomials of degrees $l,l+1$ weakly interlace, then every nonzero real linear combination has only real zeros. Cancel their common factors to obtain strictly interlacing polynomials or a constant and a linear polynomial. At the roots of the lower-degree member a combination with nonzero higher-degree coefficient has the alternating signs of the higher-degree member up to a common sign, and the two outside intervals are decided by the leading term.
* For $c\ge0$ integral, let $T_c$ divide the coefficient of $t^a$ by $(a+c)!$. For every nonzero real-rooted polynomial it gives a real-rooted polynomial whose nonzero roots are simple. Indeed for $p$ of degree $l$,

```math
T_c p(t)=\frac{1}{(l+c)!t^c}
                   \big[t^lp(1/t)\big]_{t=\partial_t} t^{l+c}.
```

The symbol is the reversal of $p$, with nonzero constant term. Starting with the pure power, factor the differential operator into factors $\partial_t-\lambda$ with $\lambda\ne0$ real. At each step roots away from existing roots come from a logarithmic derivative equaling $\lambda$, hence are real and simple by the strictly negative derivative there. A root of multiplicity $h$ is kept with multiplicity $h-1$ if $h>1$, and otherwise disappears. Thus the only possible repeated root throughout the procedure is zero.
* After the same $T_c$ on an interlacing pair with no zero at zero, the members have simple real roots and cannot share one. Otherwise a suitable nontrivial linear combination cancels the derivative at that common root, contradicting the preceding fact applied to the original combination. They strictly interlace. To see this last assertion, the quotient of the larger by the smaller is analytic off the real axis and cannot take a real value there, by the first two facts. After making both leading coefficients positive it has positive imaginary part high on the imaginary axis, hence on the whole upper half-plane. Each simple real pole has negative residue by approaching from above, forcing strict alternation including the two exterior intervals. The constant and linear case is immediate.

Apply these facts to $S_n,S_{n+1}$ with $c=2g$. The results have positive coefficients hence all roots negative. Reverse the two polynomials separately in their own degrees: inversion on the negative half-line reverses the order and preserves strict alternation. Apply $T_{2g}$ again, then reverse again. This divides the original coefficients by both factorials in (V1). We obtain positive multiples of $H_{g,n}, H_{g,n+1}$ with the required strict negative interlacing.

## 3. Verification algorithm for all subsequent integers

The algorithm uses the one-cycle recurrence of [Coulter–Do–Moskovsky, §3](https://arxiv.org/pdf/2308.04015#page=15) in the following notation, or equivalently [Abdelli's recurrence for $J_{g,n}$, §2](https://github.com/1khvled/symcat-open-problems/blob/4c14afafb52b266a6b1bb42b1af7e9636e247918/monotone-hurwitz-general-genus/paper/monotone_hurwitz_general_genus.tex):

```math
\begin{aligned}
 H_{g,0}&=1,\\
 (n+2)H_{g,n}
  &=(2n+1)(1+t)H_{g,n-1}-(n-1)(1-t)^2 H_{g,n-2}\\
  &\hspace{10mm}+(n+2)(n+1)^2 H_{g-1,n}\qquad(n\ge1).
 \end{aligned}                                                       \tag{V7}
```

A negative index means zero. This follows directly from the one-point recurrence on replacing the original polynomial at $d=n+2$ by $t H_{g,n}/(n+2)$. Check all divisions by $n+2$ for exactness.

The following algorithm describes the finite operations. No example run or machine verification is claimed here.

1. For $n=0,\ldots,5r+2$ use (V7) to calculate the coefficient list, apply (V1) and successively subtract multiples of $t^j(1+t)^{n-2j}$ using the current coefficient at $t^j$. The full remainder is checked to be zero. Zero-padding gives all $r+1$ values, scaled by a single positive common denominator across all nodes and all indices. The scale does not affect signs or definiteness.
2. Form the tables of forward differences of each column and check degrees at most $5r$. By the proved degree bound, the first $5r+1$ values uniquely specify the entire polynomial. Consecutive rows at arbitrary nonnegative integers are computed exactly by updating the differences from lower index to higher, adding the next entry to each entry. This is the identity $\Delta^k f(n+1)=\Delta^k f(n)+\Delta^{k+1} f(n)$, with $\Delta f(n)=f(n+1)-f(n)$.
3. Use a starting integer $s\ge 2r$ and evaluate the $k$-th leading minor at $s,\ldots,s+10rk$. For each row pair the entries in (V2) are obtained from the terms with $i>j$, using

```math
(x^i y^j-x^j y^i)/(x-y)=
                   \sum_{l=0}^{i-j-1} x^{i-1-l}y^{j+l}.
```

The leading minors are computed by fraction-free symmetric elimination. For the first step take previous pivot 1, and after step $k$ use the current pivot as the next denominator. Each new entry is the pivot times the old entry minus the product of the two cross entries, divided by the previous pivot. These entries are bordered minors of the original matrix: this follows by eliminating the common leading submatrix in a determinant of size two larger than that submatrix, giving its determinant times the corresponding $2\times2$ Schur complement determinant. Thus the successive pivots are precisely the leading minors. Each division must be exact. If a pivot needed as a divisor vanishes, a later start is selected and all earlier edges are tested directly.
4. The coefficient and minor polynomials are now known in forward differences by the degree bounds. At a node $s_0$, positivity of each value and nonnegativity of all its forward differences imply positivity at every integer $n\ge s_0$, since

```math
f(s_0+l)=\sum_{k\ge0}\binom lk \Delta^k f(s_0)
                   \qquad(l\in\mathbb Z_{\ge0}).
```

This identity follows by expanding the $l$-th power of the shift operator $1+\Delta$. Advance until this sufficient check holds. Test each intervening value before the cutoff. A nonpositive value marks both adjoining edges for direct testing, which in particular covers a deficient $B_j(n+1)$ at the right end of an edge. Positivity of all the leading minors gives positive definiteness by symmetric elimination.
5. All earlier and marked edges are tested on the original $H$'s by signed polynomial remainders. For $p,q$ of degrees $l+1,l$ with positive leading coefficients, take the negative remainder of $p$ modulo $q$ and require degree $l-1$ and positive leading coefficient. Repeat with $q$ and that negative remainder until a positive constant is reached. This proves strict interlacing by backwards induction, evaluating at the successive roots of $q$. For an integral calculation, the negative remainder can first be multiplied by $\operatorname{lc}(q)^2>0$ before removal of its positive content. Both starting polynomials have positive coefficients as checked directly. Thus all their roots are negative.

A certificate requires all these steps for the specified $g$. This proves the finite criterion. $\square$

## 4. Highest terms and termination

We can prove the eventual success of the polynomial tests for **every** fixed $g$ without running any script. We will also give an explicit general bound.

**Theorem W.** For every $g\ge2$, the coefficient and matrix conditions of Theorem V hold for all

```math
n\ge 2^{100g}.                         \tag{W1}
```

Thus whenever $g\le(\log_2(d-2))/100$ the two one-cycle assertions of Theorem T hold at that $d$, including $g=0,1$ by their direct Legendre formulas. The coefficient polynomials of (V1) have degree $4r+j$, and the leading minor of order $k$ in (V2) has degree $8rk+k(k-1)$. All their leading coefficients are positive. Consequently the finite test for any single genus terminates if its resource caps are lifted. The constants in (W1) are deliberately loose.

### 4.1. The leading coefficients

Write $b_{g,k}=D_{g,k}/(2g+k)!$ using (T1), and

```math
C(z)=4^{-g}\sum_{j=0}^r b_{g,j+1}z^j
                        =\sum_{j=0}^r L_j z^j .
```

By (T1)–(T2) and the real-root arguments in §3 of [FIXED-GENUS.md](FIXED-GENUS.md), $C$ has only simple negative roots. Simplicity here also follows from §2 above, since the coefficient division of $D_g/z$ is by $(2g+1+j)!$. We claim

```math
B_j(n)=L_j n^{4r+j}+O_g(n^{4r+j-1}).             \tag{W2}
```

Only the elementary limit (T11) and its identification by (T10) are needed for (W2), without any zero analysis at the endpoint. By the leading prefactor in (T5)–(T7) and the scaling in (T11),

```math
n^{-4g}H_{g,n}(z/n^2)\longrightarrow
                                    \beta_g\mathcal F_g(-z)
```

locally uniformly in $z$. Indeed $m=n+1$, the argument of $J_{g,n}$ is $1+2z/n^2+O(n^{-4})$ on compact sets, and the extra factor $(1-z/n^2)^n$ tends to 1. Hence for each fixed $a\ge0$,

```math
\lim_{n\to\infty}n^{-4g-2a} h_{g,n,a}
       =\frac{4^{-g}}{a!(a+2g)!}
             \sum_{j=0}^r b_{g,j+1} a^{\underline j}.
```

The factorials in (V1) now give the coefficientwise limit

```math
n^{-4r}S_n(z/n)\longrightarrow e^z C(z).
```

Dividing out $(1+z/n)^n$ and using (V1), the left side becomes

```math
\sum_{j=0}^r \frac{B_j(n)}{n^{4r+j}}
                        z^j(1+z/n)^{-2j}.
```

Comparing coefficients successively from $j=0$ to $r$ gives (W2), including the error bound since these are polynomials in $n$. All $L_j$ are positive because permutations with $j+1$ odd cycles of size at least three exist when $j+1\le g$.

In (V2) substitute $x=X/n,\ y=Y/n$. Coefficientwise for some polynomial $C_1$ and fixed $g$, (W2) gives

```math
\begin{aligned}
 n^{-4r}R_n(X/n)&=C(X)+n^{-1}C_1(X)+O_g(n^{-2}),\\
 n^{-4r}R_{n+1}(X/n)&=C(X)+n^{-1}(4rC(X)+XC'(X)+C_1(X))+O_g(n^{-2}).
 \end{aligned}
```

Consequently $n^{-8r-i-j}M_{ij}(n)$, with indices starting at zero, tends to the $X^iY^j$ coefficient of

```math
\frac{XC'(X)C(Y)-C(X)YC'(Y)}{X-Y}
    = \sum_{\rho}\rho\frac{C(X)}{X+\rho}\frac{C(Y)}{Y+\rho},
                                                                    \tag{W3}
```

where $-\rho$ runs over all roots of $C$. This limiting matrix is positive definite: the polynomials $C(X)/(X+\rho)$ are linearly independent by evaluation at those distinct roots. Scaling rows and columns of each leading submatrix therefore gives its exact polynomial degree $8rk+k(k-1)$ and positive leading coefficient. The same conclusion holds if all columns in (V1) were multiplied by a common positive constant.

Since all nonzero successive finite differences through the degree of a polynomial with positive leading coefficient are themselves eventually positive, the Newton tests of §3 must terminate for each $g$ after a finite shift, when the stopping bound is removed. This asserts termination of the test, not that the possible initial exceptional edges have passed it. We next prove (W1) by controlling the roots themselves rather than bounding all the coefficients of the minors.

### 4.2. A lower bound on the limiting logarithmic gaps

Write $0<\rho_1<\cdots<\rho_r$ for the negatives of the roots of $C$ in magnitude order. We prove

```math
\log(\rho_{i+1}/\rho_i)\ge 1/(2g).              \tag{W4}
```

The assertion is empty at $r=1$. First consider

```math
L(z)=\sum_{k=0}^r\binom rk \frac{(-z)^k}{(a+k)!},
                               \qquad a=2g+1.
```

By §2 its zeros are simple and positive. Its coefficient ratios give the Laguerre equation
$zL''+(a+1-z)L'+rL=0$.
In the variable $s=\log z$, the function $v(s)=\exp((a s-e^s)/2)L(e^s)$ satisfies

```math
v''+\big((r+(a+1)/2)e^s-e^{2s}/4-a^2/4\big)v=0.
```

The coefficient of $v$ is at most $(r+(a+1)/2)^2=4g^2$. On an interval of length $\delta$ between two consecutive zeros, integration by parts and Cauchy–Schwarz give

```math
\int v'^2\le4g^2\int v^2\le4g^2\delta^2\int v'^2 .
```

Thus every log gap is at least $1/(2g)$.

Here are details for transferring that bound to $C$. If $p(z)=\prod_{i=1}^r(1+\lambda_i z)=\sum p_k z^k$ with $\lambda_i>0$, then

```math
\sum f_k z^k \longmapsto
                          \sum_{k=0}^r f_k\frac{p_k}{\binom rk}z^k   \tag{W5}
```

preserves real-rootedness up to degree $r$. Indeed the output is the symmetric multiaffine polarization of the input at $(\lambda_i z)_i$. To see the nonvanishing property of polarization, split one of $l$ equal slots $y$ off into a new variable $w$ by applying

```math
F(y)\longmapsto F(y)+(w-y)F'(y)/l .
```

Iteration for $l=r,r-1,\ldots,1$ gives the polarization, as seen on each $y^k$ by the recursion of elementary symmetric functions. With all the other slots fixed above the axis, suppose $\deg_y F\le l$ and all roots $b_i$ lie on or below the real line. At $\Im y>0$, let $S=l^{-1}\sum_i1/(y-b_i)$. Then

```math
-\Im S\ge(\Im y)\,l^{-1}\sum_i |y-b_i|^{-2}
                               \ge(\Im y)|S|^2.
```

Hence $w=y-1/S$ cannot be above the axis, and the case $S=0$ is immediate. This proves (W5) by iteration.

Take $p$ proportional to $D_g(z)/z$ with constant term 1. Its roots are negative by (T1). For $1<q<\exp(1/(2g))$, the polynomials $L(z), L(qz)$ have strictly alternating zeros of the same degree. Every real linear combination has real roots, as follows from the fixed sign of all residues of their quotient (or by evaluating signs at the zeros of one of them). By (W5) the same holds for $C(-z),C(-qz)$. For all $q$ except a finite number the two latter polynomials have no common zeros. Their roots must then alternate: their quotient cannot attain a real value above the real axis, hence has residues all of the same sign at its simple poles and is strictly monotone between them. The two ordered lists are $\rho_i$ and $\rho_i/q$, so this forces $\rho_i<\rho_{i+1}/q$. Letting $q$ increase to $\exp(1/(2g))$ proves (W4).

### 4.3. Controlling the coefficients for nonintegral sizes

For a real variable $s\ge 2^{100g}$, put

```math
P_s(z)=s^{-4r}R_s(z/s),\qquad
   \epsilon_s=2^{70g}/s .
```

We will need the two relative coefficient estimates

```math
\left|\frac{[z^j]P_s}{L_j}-1\right|\le\epsilon_s,\qquad
 \left|\frac{[z^j]s\partial_s P_s}{L_j}\right|\le\epsilon_s
                       \qquad(0\le j\le r).                         \tag{W6}
```

They follow by interpolation on the first few multiples of $g$, as follows.

Let $T=5g$. At every integer $0\le n\le5r$, the coefficients of $H_{g,n}$ are nonnegative by the word definition, and

```math
H_{g,n}(1)\le4^n\binom{n+g}{g}(n+1)^{2g}
                     \le2^{16g}T^{2g}.
```

The first inequality follows inductively by (V7) at $t=1$, using $2(2n+1)/(n+2)\le4$ and Pascal's rule. For $0\le a\le\min(n,r)$,

```math
\frac{n!(a+2g)!(n-a+2g)!}{(n+2)!N!}
   \le\frac{(2g+a)!}{(2g)^{a+2}}
   \le (2g)!\,(3/2)^a\le2^g T^{2g}.
```

These bound each needed coefficient of $S_n$ by $2^{17g}T^{4g}$. For $1\le j\le r$ with $2j\le n$, Lagrange inversion in $y=t/(1+t)^2$ gives

```math
B_j(n)=\frac1j [t^{j-1}](1+t)^{2j-n-1}
                                \big((1+t)S_n'(t)-n S_n(t)\big).
```

This follows also by changing variables in the residue for $[y^j]$ and integrating by parts. The absolute coefficients of $(1+t)^{2j-n-1}$ through index $j-1$ are at most $2^n$, by the negative binomial expansion. The coefficient of $t^l$ in the last parentheses for $0\le l<j$ is $(l+1)[t^{l+1}]S_n-(n-l)[t^l]S_n$. Consequently the extra cost is at most $(n+1)2^n\le2^{7g}$, including the division by $j$. The same bound is immediate at $j=0$ or $2j>n$. Thus

```math
|B_j(n)|\le2^{24g} T^{4g}.
```

Taking $j$ cycles of length three and one of length $2(g-j)+1$ in the defining exponential for $b_{g,j+1}$ gives

```math
L_j\ge\frac{4^{-g}}{3^j(2g+1)(j+1)!}.
```

With $M=4r+j\le5r$ this shows

```math
\left|\frac{B_j(n)}{L_j T^M}\right|\le2^{38g}
                             \qquad (0\le n\le M).
```

Indeed $4^g3^j\le2^{4g}$, $(j+1)!/T^j\le j+1$, and $(2g+1)g(5g)^4\le 2^{10g}$ for $g\ge2$ (check $g=2$, then the successive ratio is at most $(3/2)^6$).

Interpolate $B_j(Tx)/(L_j T^M)$ at $x=i/T,\ 0\le i\le M$. The sum over the Lagrange basis polynomials of their absolute coefficient sums is at most

```math
\sum_{i=0}^M\frac{2^M T^M}{i!(M-i)!}
                       =\frac{(4T)^M}{M!}\le e^{4T}\le2^{29g}.
```

The interpolated polynomial is monic by (W2) and has absolute coefficient sum at most $2^{67g}$. Evaluate it at $x=s/T$, dividing by $(s/T)^M$. Each lower term contains a factor $(T/s)^l$ for $l\ge1$; applying $s\partial_s$ costs a factor $l$, and $l(T/s)^l\le T/s$ for $T/s\le1/2$. Using $T\le2^{2g}$ proves (W6).

### 4.4. The moving roots

On the circle $|z+\rho_i|=\rho_i/(32g)$, the gap estimate (W4) implies

```math
|C(z)|\ge 2^{-14g}C(|z|).                   \tag{W7}
```

Indeed in the product of factors $|z+\rho_j|/(|z|+\rho_j)$ the $i$-th one is at least $1/(96g)$. For $j\ne i$ the unperturbed ratio $|\rho_i-\rho_j|/(\rho_i+\rho_j)$ is at least $\tanh(|i-j|/(4g))\ge |i-j|/(8g)$, so the perturbed ratio is at least $|i-j|/(16g)$. The resulting product is bounded below by

```math
\frac{1}{96g}\frac{(r-1)!}{(32g)^{r-1}}\ge2^{-14g}.
```

For the last inequality use $r-1=g-2\ge g/3$ if $g\ge3$, the factorial bound $l!\ge(l/e)^l$, $96e<2^9$ and $96g\le2^{5g}$, and handle $g=2$ by the empty product.

For $s\ge 2^{100g}$, (W6) gives $|P_s(z)-C(z)|\le\epsilon_s C(|z|)$ with $\epsilon_s\le2^{-30g}$. These circles are disjoint by (W4). Rouché's theorem and conjugation give one simple real negative zero $-\rho_i(s)$ in each corresponding disk. Their consecutive log gaps are at least $1/(3g)$ because each logarithm moved by at most $1/(16g)$. Also all coefficients of $P_s$ are positive by (W6).

We need one more estimate, uniform at these moving roots. Factoring $P_s$ gives

```math
\frac{\rho_i(s)|P_s'(-\rho_i(s))|}{P_s(\rho_i(s))}
       =\frac12\prod_{j\ne i}
          \frac{|\rho_j(s)-\rho_i(s)|}{\rho_j(s)+\rho_i(s)}
                        \ge2^{-14g}
```

by the same calculation, now with $\tanh(|i-j|/(6g))\ge |i-j|/(12g)$. The roots are differentiable by simplicity. Differentiation at the moving root followed by (W6) yields

```math
\left|\frac{d\log \rho_i(s)}{d\log s}\right|
                  \le 2^{14g}\epsilon_s/(1-\epsilon_s)<1/2.
```

The magnitude of the corresponding zero of $R_s$ is $\rho_i(s)/s$. Its logarithmic derivative with respect to $s$ is between $-3/2$ and $-1/2$. From $s=n$ to $s=n+1$ each magnitude strictly decreases, and its logarithmic change is smaller than $2/n<1/(3g)$. Thus the moving roots cannot pass the previous location of the next root.

It follows that the two lists of negative zeros of $R_n$ and $R_{n+1}$ strictly alternate with the latter list shifted toward zero, in the precise ordering of §2. Hence $M(n)$ is positive definite: in the basis of evaluation vectors at the $r$ negative roots of $R_n$, (V2) gives zero off-diagonal entries and positive diagonal entries by strict alternation and the leading signs. The evaluation vectors form a basis by the Vandermonde determinant. The coefficients of both polynomials are positive by (W6). This proves (W1) and Theorem W. $\square$
