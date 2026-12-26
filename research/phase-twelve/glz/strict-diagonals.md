# Strict interlacing on the Jacobi–Stirling diagonals

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Put $B_{k,i}$ for the internal-descent sum over all sets of $i$ deleted barred letters in a Jacobi–Stirling permutation of order $k$. For $k>0$ the numerator in [Gessel, Lin and Zeng, Conjecture 15](https://arxiv.org/pdf/1201.0622#page=17) is $xB_{k,i}$. At a fixed integer $N\ge2$ write

```math
d=\lfloor N/2\rfloor,\qquad
 f_h(x)=B_{N-h,N-2h}(x),\qquad
 Q(x,z)=\sum_{h=0}^d f_h(x)z^h.
```

Thus $h$ counts retained bars and $N=2k-i$. Each $f_h$ has degree $N-1$, positive leading coefficient and positive constant term.

**Theorem.** Suppose $Q(x,c(1-x))$ is real-rooted for every real $c$. Then each $f_h$ has simple negative zeros. For $h<d$ the zeros in increasing order satisfy

```math
\lambda_{h+1,1}<\lambda_{h,1}<\lambda_{h+1,2}<\lambda_{h,2}
       <\cdots<\lambda_{h+1,N-1}<\lambda_{h,N-1}<0.
```

More precisely

```math
\frac{f_{h+1}(x)}{f_h(x)}
     =a+\sum_{j=1}^{N-1}\frac{b_j}{x-\lambda_{h,j}},
                       \qquad a>0,\quad b_j>0 .
```

In particular the $j$th zero of $f_h+t f_{h+1}$ decreases strictly from $\lambda_{h,j}$ to $\lambda_{h+1,j}$ as $t$ goes from $0$ to $+\infty$.

**Scope.** The hypothesis is the spectral assertion of [Z. Tang and M. Ding, v1.2.0](https://doi.org/10.5281/zenodo.24660096), Proposition 2.2 and Corollary 4.2, for $N\ge400$. Their Proposition 2.3 gives stability, and their Theorem 1.1 gives real-rootedness of the original numerators. The extra steps below exclude multiple nonzero roots and prove *strict* separation on a diagonal. This comparison changes $k$ and $i$ simultaneously. In particular it is distinct from the fixed-$k$ interlacing claimed by [Q. Xie](https://doi.org/10.5281/zenodo.24703806). The implication here does not require checking any finite certificates. An application at $N\ge400$ uses the cited spectral assertion. For $N<400$ the archive checks individual columns, which alone does not supply the pencil hypothesis. The [earlier MathLab comparison](https://doi.org/10.5281/zenodo.25117280) treated $h=0,\ldots,\min(4,d)$ at every admissible time.

## 1. A strictness lemma for stable polynomials

Let $Q(x,z)=\sum_{h=0}^d f_h(x)z^h$ be real stable, with $d\ge1$. Suppose all $f_h$ have the same positive degree and positive leading coefficients. Suppose also that

* $f_0$ and $f_d$ have only simple zeros,
* $f_0$ and $f_1$ have no common zero.

Then every adjacent pair is strictly interlacing in the order above, without the assertion of negativity unless coefficient signs supply it.

First, each $f_h$ is real-rooted by differentiation and real specialization. Since $f_0$ and $f_1$ are coprime, no complex number can be a common zero of every coefficient. We show that $f_d,f_{d-1}$ have no common zero either. Form

```math
P(x,t)=t^d Q(x,-1/t).
```

This is stable since $-1/t$ preserves the upper half-plane. At a simple real zero $r$ of $f_d$, the equation $P(x,t)=0$ defines a unique holomorphic branch $x(t)$ near zero with $x(0)=r$ and real Taylor coefficients. The branch cannot be constant, as that would make every $f_h(r)$ zero. Its imaginary part is nonpositive when $\operatorname{Im}t>0$ near zero. Its first nonconstant term must therefore have degree one and negative coefficient. Indeed the imaginary part of any real nonzero multiple of $t^j$ for $j\ge2$ takes both signs on rays in the upper half-plane. In particular $P_t(r,0)\ne0$, as required.

Now fix a real $r$ and put $p(z)=Q(r,z)$. It is nonzero and real-rooted. If a pair $f_h(r),f_{h+1}(r)$ vanishes, either $\deg p<h$ or $p^{(h)}$ has a zero of multiplicity at least two at zero. The first possibility forces $f_{d-1}(r)=f_d(r)=0$. The second forces $p$ to vanish to order at least $h+2$ at zero. Indeed between distinct real roots of a real-rooted polynomial there is exactly one simple derivative root, counting multiplicities at the original roots separately. Iterating backwards proves the assertion. This would give $f_0(r)=f_1(r)=0$. Both cases are impossible.

For completeness, fix $x$ in the upper half-plane. The polynomial $\partial_z^h Q(x,z)$ has roots $\rho_j$ in the closed lower half-plane by stability and Gauss–Lucas. It is nonzero at $z=0$. Hence

```math
(h+1)f_{h+1}(x)/f_h(x)=\sum_j -1/\rho_j
```

has imaginary part at most zero. A real rational function with this property has only simple real poles with positive residues whenever its denominator is real-rooted and there is no cancellation. This follows by the same ray argument at a pole. The equal degrees supply a positive constant at infinity. Thus every denominator has simple zeros, and the last numerator is simple by assumption. Between poles the ratio decreases strictly. It goes from a positive value at $-\infty$ to $-\infty$ on the leftmost interval, and from $+\infty$ to $-\infty$ on each interior interval. This gives the claimed order. Solving for the level $-1/t$ proves the motion statement.

## 2. Verifying the endpoints directly

Use the insertion operator

```math
D_a p=(1+ax)p+x(1-x)p'.
```

If $p$ has degree $b<a$, positive leading coefficient, positive value at zero and simple negative roots, then $D_ap$ has degree $b+1$ with those same properties. Its zeros strictly surround the zeros of $p$, by the signs at those zeros, zero and negative infinity. In particular $p/(D_ap)$ has positive simple residues.

Here is a comparison for two strings of operators. Suppose $p,q$ have the above properties, the same degree and

```math
R=p/q=C+\sum_r b_r/(x-r),\qquad C>0,\quad b_r\ge0.
```

All $r$ are distinct negative roots of $q$. Take parameters $a$ for $q$ and $a-\delta$ for $p$ with $\delta=0$ or $1$, both larger than the degree. At each root $s$ of $D_a q$,

```math
\frac{D_{a-\delta}p(s)}{q(s)}
             = -s\big(\delta R(s)-(1-s)R'(s)\big).
```

For $\delta=1$ the bracket is

```math
C+\sum_r \frac{b_r(1-r)}{(s-r)^2}>0 .
```

For $\delta=0$ it is strictly positive unless $R$ is constant. Multiplying by $q(s)/(D_aq)'(s)>0$ proves that the new quotient has the same partial fraction property, with every residue positive as soon as one parameter was smaller. When all parameters agree the quotient stays constant.

Tile a row of $N$ places by $h$ dominoes and $N-2h$ singletons. Read each singleton as a deleted bar, giving one insertion of length two. A domino means a retained bar, giving an insertion of length one followed by one of length two. The parameter of $D$ at each place is the total length so far. The first insertion has parameter zero and sends $1$ to $1$. At place $j\ge2$ the parameter is

```math
2(j-1)-\#\{\text{domino starts before }j\}\ \ge j-1,
```

which is larger than the current degree $j-2$. Each insertion has the stated operator because the new maximum can be inserted in $1+\mathrm{des}$ gaps without creating a descent, and in all other gaps with one new descent. Removing maxima in reverse order is unique. Summing the products over tilings gives exactly $f_h$.

The all-singleton tiling gives $f_0$. Every one-domino tiling reduces its parameters by one beginning at the second half of the domino. The comparison above gives strictly positive residues at every root of $f_0$ for each such term divided by $f_0$. Summing proves the required coprimality.

For even $N$ there is only one all-domino tiling, so $f_d$ is simple. For odd $N$ compare to the tiling with the unique singleton at the beginning. Its dominoes start at $2,4,\ldots,2d$. Moving the singleton later moves an initial segment of those starts one place earlier. At each prefix the number of starts grows by zero or one. Thus every other term divided by the first term has positive residues at all its roots. The same is true of the whole sum divided by the first term. The partial fraction argument of Section 1 proves that $f_d$ is simple as well.

## 3. From the pencil to stability

We recall the short hyperbolicity step of Tang and Ding to make the use of the spectral hypothesis precise. Homogenize $Q$ to degree $D=N-1+d$ by

```math
H(X,Y,Z)=Y^D Q(X/Y,Z/Y).
```

Its coefficients are nonnegative and $H(1,1,0)>0$. In direction $(1,1,0)$ the line restriction at a real point $(X,Y,Z)$ with $\Delta=Y-X\ne0$ is

```math
(Y+t)^D P_{Z/\Delta}\left(1-\frac{\Delta}{Y+t}\right),
                   \qquad P_c(x)=Q(x,c(1-x)).
```

Every root of $P_c$ is real by hypothesis, and $P_c(1)=f_0(1)>0$. Factoring into real linear factors proves hyperbolicity, including the remaining powers of $Y+t$. The case $\Delta=0$ follows by continuity. The strictly positive orthant is in the same component of $H>0$ as $(1,1,0)$ by the nonnegative coefficients. Gårding's hyperbolicity cone theorem gives hyperbolicity in every strictly positive direction, equivalently stability. Specializing $Y=1$ gives the stable polynomial in Section 1. Sections 1 and 2 now prove the result, since positive coefficients exclude nonnegative real roots.

For $N=1$ there is only the constant internal polynomial. In the original GLZ normalization one must always restore the common simple zero at zero before describing any interlacing.

## 4. Weights on the number of retained bars

Under the same pencil hypothesis the result persists under a family of arbitrary-length weighted sums. Let

```math
W(z)=w_0+w_1z+\cdots+w_m z^m
```

have nonnegative coefficients, positive constant and leading terms and only real zeros. Put $f_h=0$ outside $[0,d]$. All the sums

```math
g_\ell(x)=\sum_{j=0}^m w_j f_{\ell-j}(x),
                              \qquad 0\le\ell\le d+m
```

have simple negative zeros, with the same strict order and positive residues for consecutive sums.

Indeed, $W(z)Q(x,z)$ is real stable. Its coefficient polynomials have degree $N-1$ and positive leading terms. At the two ends they are $w_0 f_0$ and $w_m f_d$. At a zero of $f_0$ its next coefficient is $w_0 f_1\ne0$. Apply Section 1. This also covers a monomial factor in the weight after shifting the indices and dropping the empty sums.

For example, let $S$ be the number of successes in $d$ independent Bernoulli trials with probabilities $p_1,\ldots,p_d$. Then

```math
\mathbb E[f_S(x)]
             =[z^d]\, Q(x,z)\prod_{j=1}^d\big((1-p_j)z+p_j\big)
```

has only simple negative zeros. Every ordered zero moves strictly to the left as **any one** probability increases from $0$ to $1$, with the others fixed anywhere in $[0,1]$. In fact after omitting trial $i$ the two relevant consecutive coefficients $A,B$ have indices $d-1,d$. Both are nonempty even if all the other trials are deterministic. The expectation is $(1-p_i)A+p_i B$. Apply Section 1 with $t=p_i/(1-p_i)$ and use the endpoint $B$ at $p_i=1$. Thus if two probability vectors are ordered coordinatewise and differ anywhere, every ordered zero decreases strictly.

These weights apply to whole equal-weight columns on one diagonal. Assigning independent weights to deletion sets within a column is a different problem.
