# A quadratic sufficient degree for strict one-cycle interlacing

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Use the notation $J_{g,n}$, $H_{g,n}$ of [FIXED-CERTIFICATE.md](FIXED-CERTIFICATE.md). In particular $n=d-2$, and the polynomial in the two [one-parameter conjectures of Coulter–Do–Moskovsky](https://arxiv.org/pdf/2308.04015#page=17) at a full cycle is

```math
\frac t d H_{g,n}(t)=
                  \frac{t(1-t)^n}{d}J_{g,n}\left(\frac{1+t}{1-t}\right).
```

All genera here are nonnegative integers. The results do not require a computation.

**Theorem X (positive Taylor formula).** For $a\in\{0,\ldots,n\}$, define

```math
\begin{aligned}
 q_h(a)&=\frac1{a+1}[v^{2h}]
                    \left(\frac{\operatorname{atanh}v}{v}\right)^{a+1},\\
 U_b(n,a,h)&=[v^{2b}]\operatorname{sinhc}(v)^{n+a+2h+2}
                                  \cosh(v)^{n-a-2h},
                 \qquad \operatorname{sinhc}(v)=\sinh(v)/v .
 \end{aligned}
```

Then

```math
[x^a]J_{g,n}(1+2x)
   =\frac{(n+a+2g+2)!}{4^g (n+2)! a!}
       \sum_{h=0}^g\binom n{a+2h}U_{g-h}(n,a,h)\,q_h(a).               \tag{X1}
```

Terms with $a+2h>n$ are zero. Every remaining term is positive. For $h\ge1$, the factor $q_h(a)$ is a polynomial in $a$ of degree $h-1$, given by the odd-cycle counts in (T1)–(T2) of [FIXED-GENUS.md](FIXED-GENUS.md).

**Theorem Y.** There is an absolute constant $K$ such that, whenever $n\ge K g^2$, the polynomials $H_{g,n},H_{g,n+1}$ have simple negative zeros and strictly interlace. This includes $g=0$ with the constant convention. In particular, the assertion holds uniformly for $g=o(\sqrt d)$ as $d\to\infty$, over all such integer genera. For $g\ge2$, the stronger coefficient and matrix conditions in Theorem V hold in this range.

Theorem X comes from an exact finite difference which removes every but one of the admissible indices in an intermediate sum. The proof of Theorem Y uses the polynomial dependence on $n$ from Theorem V, the leading coefficients (W2) and the logarithmic spacing (W4). We prove the additional facts about the limiting polynomials and the full perturbation estimate below. All constants denoted by $K$ may increase from line to line but are absolute.

## 1. Proof of Theorem X

For this section put $m=n+1,\ N=a+2g+1,\ T(v)=v\cot v$. Use $f(v,y)$ and $A_i(m)=[v^{2g}y^i] f(v,y)^m$ from (T4)–(T5), taking $A_i=0$ for $i>g$. By (T5) and the formula for Legendre derivatives at 1, the coefficient on the left of (X1) is

```math
\frac{(m+N)!}{4^g m(m+1)!a!}
   \sum_{i=0}^N(-1)^{g-i}4^i A_i(m)
               \frac{(m+i)!}{(N-i)!(m-N+2i)!}.                      \tag{X2}
```

A reciprocal factorial at a negative integer means zero.

Change the coefficient variable $y$ to $4s(1-s)$. Since $\sqrt{1-y}=1-2s$ at zero, the cosine difference gives

```math
f(v,4s(1-s))=
        \frac{\operatorname{sinc}(vs)\cos(vs)
                 -T(v)s\operatorname{sinc}^2(vs)}{1-s},
               \qquad \operatorname{sinc}(u)=\sin(u)/u .
```

In extracting $4^i[y^i]$, multiply the transformed series by
$(1-2s)/(1-s)^{i+1}$ and take $[s^i]$, by changing variables in the residue. Select $j$ of the $m$ factors to contribute $-T(v)s\operatorname{sinc}^2(vs)$. Define

```math
V_{b,j}=[z^{2b}]\operatorname{sinhc}(z)^{m+j}\cosh(z)^{m-j}.
```

The combined sinc and cosine power has coefficient $(-1)^bV_{b,j}$ at $(vs)^{2b}$. Put $l=j+2b$. We need $l\le i,\ 0\le b\le g,\ 0\le j\le m$. The remaining $s$-coefficient is

```math
[s^{i-l}]\frac{1-2s}{(1-s)^{m+i+1}}
          =\frac{(m+l)(m+2i-l-1)!}{(m+i)!(i-l)!}.
```

Thus for fixed $j,b$ the sum over $i$ in (X2) contains the factor

```math
(m+l)\sum_{i=l}^N (-1)^{i-l}
             \frac{(m+2i-l-1)!}{(m+2i-N)!}
                        \frac1{(i-l)!(N-i)!}.                        \tag{X3}
```

For $l<N$ the factorial ratio is a monic falling product in $m+2i-l-1$ of length $N-l-1$. This includes the convention at a negative denominator argument, since the product then passes through zero and the upper argument is nonnegative. The alternating sum is a constant times a difference of order $N-l$ of a polynomial of smaller degree, hence is zero. For $l=N$ the single term gives 1. The sign remaining outside (X3) is $(-1)^{g-b}$.

Only $j=N-2b=a+2h+1$ with $h=g-b$ survives. As in (T10), changing variables to $\tan v$ gives

```math
(-1)^h[v^{2h}](v\cot v)^{a+2h+1}
                        =(a+2h+1) q_h(a).
```

Now use $j\binom mj=m\binom n{j-1}$ and $V_{b,j}=U_b(n,a,h)$ to obtain (X1). In particular all used exponents of $\cosh$ are nonnegative. The claim about $q_h$ follows from the binomial expansion of $\operatorname{atanh}(v)/v$ around 1, or (T10). This proves Theorem X. $\square$

## 2. The polynomials from the odd cycles

For $h\ge1$, use the unscaled polynomials

```math
C_h(z)=\sum_{k=1}^h b_{h,k} z^{k-1},\qquad
 b_{h,k}=\frac{[z^k]D_h(z)}{(2h+k)!}
   =[v^{2h}]\frac{1}{k!}
          \left(\frac{\operatorname{atanh}v}{v}-1\right)^k .
```

Thus $C_1=1/3$ and the $C$ of (W2)–(W4) is $4^{-g}C_g$. Set $\theta=z\partial_z,\ \mathcal D=\theta+z$. Two identities used below are

```math
\begin{aligned}
  e^{-z}\sum_{a\ge0}q_h(a)\frac{z^a}{a!}&=C_h(z),\\
  (\mathcal D+2h+1) C_h&=(\theta+2h+3) C_{h+1}.                       \tag{Y1}
 \end{aligned}
```

The first is $q_h(a)=\sum_{k\ge1} b_{h,k} a^{\underline{k-1}}$. The second follows by comparing coefficients using the recurrence for $b_{h,k}$ just after (T10). In exponential sums as on the first line, multiplication by $a$ before summation is $\mathcal D$ after multiplication by $e^{-z}$.

### 2.1. Interlacing in $h$

We prove that $C_{h-1}$ strictly interlaces $C_h$ for $h\ge2$. Let $A=D_{h-1}(z)/z$, with $D_{h-1}$ of (T1), and put $c=2h-1$. All roots of $A$ are simple in $(-1,0)$ if the degree is positive. Indeed $D_1/z=2$, and multiplying by $1+z$, then applying two operators $\theta+\lambda$ with $\lambda>0$ gives this by strict Rolle on the negative intervals, as in §3 of [FIXED-GENUS.md](FIXED-GENUS.md).

Put $B=(\theta+c+2)A$, $F=(\theta+c)((1+z)A)$. These have degrees $h-2,h-1$. At any root $x$ of $B$ one has $F(x)=-(2+x)A(x)$. Also $A(x)/B'(x)>0$, since $B/A$ is a positive constant plus a sum of terms $z/(z+\rho)$ with $\rho>0$, and is strictly increasing off its poles. Thus $F(x)/B'(x)<0$, proving strict interlacing by leading signs. Both polynomials have negative roots by the construction. The constant case is immediate.

Apply $\theta+c+1$ and then coefficient division by $(2h+1+k)!$ in degree $k$ to both. The first operation preserves reality for every real linear combination: use the derivative of $z^{c+1}f(z)$ and remove the factor $z^c$. The second gives strict interlacing by the argument of Theorem V, §2, since both constant terms stay nonzero. By (T1) the outputs are $C_{h-1}$ and $C_h$. Indeed in the former the two factors are $k+2h+1,k+2h$, exactly removing the extra factorial factors. This proves the claim.

### 2.2. Deleting factors

Let $-\rho_i$ be the roots of $C_g$ in increasing magnitude, $1\le i\le r=g-1$. For $1\le h\le g$ the normalized polynomial $C_h(z)/C_h(0)$ is a convex combination of the products

```math
\prod_{i\in I}(1+z/\rho_i),\qquad |I|=h-1.         \tag{Y2}
```

Here and below the empty product is allowed. We include a proof to justify the simultaneous use of *one* set of root positions. Take the monic polynomials proportional to $C_h(-x)$. We can realize them as characteristic polynomials of nested compressions of the positive diagonal matrix with entries $\rho_i$. For one step with larger polynomial $P$ and smaller $Q$, the residues of $Q/P$ at the simple eigenvalues are positive by interlacing and sum to 1 by the leading coefficients. In an orthonormal eigenbasis take a unit vector with entries the positive square roots of these residues. The resolvent in this direction is $Q/P$, and by the cofactor formula its numerator is the characteristic polynomial of the compression to the perpendicular space. Iterate this construction. For a final subspace let $V$ have its orthonormal basis as columns. Cauchy–Binet gives

```math
\det(V^{\mathsf T}\operatorname{diag}(z+\rho_i)V)
             =\sum_{|I|=h-1}\det(V_I)^2\prod_{i\in I}(z+\rho_i).
```

This polynomial is proportional to $C_h(z)$. Dividing by the value at zero proves (Y2).

### 2.3. A bound at each root

We need three estimates:

```math
\rho_r\le8g,\qquad
 \log(\rho_{i+1}/\rho_i)\ge 1/(2g),\qquad
 \left|\sum_{j\ne i}\frac{\rho_i}{\rho_i-\rho_j}\right|\le K g .
                                                                    \tag{Y3}
```

The middle one is (W4). The last one is a signed sum, which matters in avoiding a logarithmic loss. We prove the other two together.

Put $a=2g+1$. The negatives of the roots of $D_g(z)/z$ are distinct numbers $0<\lambda_j\le1$. The factorial division formula in §2 of [FIXED-CERTIFICATE.md](FIXED-CERTIFICATE.md) shows that the monic polynomial

```math
p(x;\lambda)=x^{-a}\prod_{j=1}^r (1-\lambda_j\partial_x)x^{a+r}
```

is proportional to $C_g(-x)$. Call the numerator $F$, and $F_j$ the same product with factor $j$ omitted, before division by $x^a$. For any positive $\lambda_j$'s the nonzero roots of $F$ are positive and simple by the logarithmic derivative argument for factorial division. Indeed at each step the logarithmic derivative to be attained is $1/\lambda_j>0$, impossible at negative points when all old roots are nonnegative. The order at zero drops by one at each step.

A root $x>0$ is increasing in each $\lambda_j$: its derivative is $F_j'(x)/F'(x)>0$. For positivity note $F_j(x)\ne0$ by simplicity of nonzero roots of $F_j$, $F_j'/F_j=1/\lambda_j$ there and $F'/F_j=-\lambda_j(F_j'/F_j)'>0$. When every $\lambda_j=1$, the polynomial $p$ is proportional to the Laguerre polynomial $L$ used in §4.2 of [FIXED-CERTIFICATE.md](FIXED-CERTIFICATE.md). The differential equation there in $s=\log x$ has nonpositive potential at $x\ge8g$, and the transformed solution tends to zero at $+\infty$. It cannot have a last zero there, since after such a zero a positive solution is convex with positive initial derivative, and one can change the sign for a negative solution. Thus the largest root in this special case is at most $8g$, giving the first bound.

At the given distinct $\lambda_j$, the derivative of any ordered root under the common change $\lambda\mapsto\lambda+t\mathbf1$ is also at most $8g$. To prove this assertion for every real $t$, first note that the $r$ roots of $p(x;\lambda+t\mathbf1)$ are real and simple. The factors preserve real-rootedness also for negative parameters, with every newly created nonzero root simple. At most one factor becomes the identity, so the order at zero after division is at most one. The roots thus form $r$ differentiable ordered branches. For any real $x_0$ and any $c>8g$, the line $x_0+ct$ is below every branch at large negative $t$, above every branch at large positive $t$. Indeed after scaling by $t$, the leading homogeneous polynomial is $p(x;\mathbf1)$. The polynomial $p(x_0+ct;\lambda+t\mathbf1)$ in $t$ has degree $r$, with leading coefficient $p(c;\mathbf1)\ne0$. It must therefore meet each branch exactly once and transversely, crossing upward relative to the branch. Taking the line through any prescribed point gives the derivative bound by letting $c\downarrow8g$.

Finally the product rule or commutation with $x\partial_x$ gives

```math
xF'=(a+r)F+\sum_j\lambda_j F_j',\qquad
        xF''=(a-1)F'+\sum_j F_j'.
```

For the second identity differentiate the first and use $\lambda_j F_j''=F_j'-F'$. Thus at any positive root

```math
x\frac{p''(x)}{p'(x)}
        =-a-1+\sum_j\frac{F_j'(x)}{F'(x)}.
```

The last sum is the derivative in the common direction, between 0 and $8g$ at the given parameters. The left side equals twice the signed sum in (Y3). This completes the proof of those estimates.

## 3. Polynomial estimates around the limiting zeros

Fix $g\ge2$. Let $\Omega$ be the closed disk $|z|\le16g$ with the open disks $|z+\rho_i|<\rho_i/(64g)$ removed. They are disjoint by (Y3). For any polynomial define

```math
\|P\|=\max_{z\in\partial\Omega}|P(z)/C_g(z)|.
```

For polynomials of degree at most $100g$ the following bounds hold, with a constant independent of $g$:

```math
\begin{aligned}
   \|zP\|&\le16g\|P\|,\qquad \|\theta P\|+\|\mathcal D P\|\le K g \|P\|,\\
   \|C_h\|&\le (K g)^{g-h}/(g-h)!\qquad(1\le h\le g).
 \end{aligned}                                                       \tag{Y4}
```

For the first line only the derivative assertion needs proof. At $z$ on the boundary put $u_i=z/(z+\rho_i)$. We have

```math
\left|\sum_i u_i\right|\le K g,\qquad
                   \sum_i|u_i|^2\le K g^2 .
```

On the outer circle this follows from the first bound in (Y3). On the $i$-th inner circle the $i$-term has modulus at most $65g$. At its center $\xi=-\rho_i$, the remaining terms satisfy

```math
\left|\frac{\xi}{\xi+\rho_j}\right|\le\frac{8g}{|i-j|},
     \qquad \left|\frac{\rho_j}{\xi+\rho_j}\right|\le\frac{8g}{|i-j|}
                        \quad(j\ne i)
```

by the same hyperbolic tangent bound as in (W7). On moving to the circle, these denominators shrink by at most a factor two, and the change in each remaining term is bounded by $K g/|i-j|^2$ by subtraction of fractions. Sum the changes and use the signed bound in (Y3), proving both estimates.

If $|w-z|\le 3|z|/g$, the product formula and
$|1+b|\le\exp(\Re b+|b|^2/2)$ give

```math
|C_g(w)/C_g(z)|
         =\prod_i |1+((w-z)/z)u_i|\le K .
```

For $|w-z|\le |z|/g$ we claim $|P(w)|\le K\|P\||C_g(z)|$. On $\Omega$ apply the maximum modulus principle to the ratio. In a deleted disk apply it to $P$ itself, since every point of that disk's boundary is within $3|z|/g$ of $z$ if the disk meets $|w-z|\le |z|/g$. Outside the outer circle apply the principle to the ratio multiplied by $(16g/w)^{100g}$, bounded at infinity; the cost of reversing this multiplier is at most $(1+1/g)^{100g}$. Now Cauchy's inequality at $z$ proves the derivative bound.

For the last bound in (Y4), use (Y2). Deleting $l=g-h$ normalized factors costs a product of $l$ of the ratios $\rho_i/|z+\rho_i|$. On every boundary component, when sorted in decreasing order, the $j$-th largest of all these ratios is at most $Kg/j$ by the preceding separation estimates (at most two indices at any one distance from a given index). The ratio of the constant coefficients is $(2g+1)/(2h+1)\le 3^l$. This proves (Y4).

## 4. Bounding the perturbation

### 4.1. The factorial shifts

Here is the main cancellation in the bounds. For $1\le h\le g$, $b=g-h$ and $0\le j\le5r$, we have

```math
\left\|\prod_{i=1}^{2b+j}(\mathcal D+2h+i)\, C_h\right\|
                                       \le (Kg)^{2b+j}.              \tag{Y5}
```

Applying (Y4) directly to all $2b+j$ operators would retain an unwanted factor $g^b$. Instead use the $b$ operators with $i=1,3,\ldots,2b-1$ first, allowed since the factors commute. After $p$ of these operators, expand into terms $z^l A(\theta) C_{h+k}$, with $0\le l\le k\le p$ and $\deg A\le k-l$. The initial term uses $p=k=l=0,\ A=1$. The next operator has shift $2h+2p+1$. The rule $\theta z=z(\theta+1)$ and (Y1) give three terms:

```math
\begin{aligned}
 &z^l A(\theta)(\theta+2h+2k+3) C_{h+k+1},\\
 &(l+2p-2k)z^l A(\theta) C_{h+k},\\
 &-z^{l+1}(A(\theta+1)-A(\theta)) C_{h+k}.
 \end{aligned}                                                       \tag{Y6}
```

A zero difference is simply omitted. This verifies the degree bounds stated above.

For a polynomial $A$ in an auxiliary variable define $|A|_D=\sum|A_i|D^i$, where $D=K_0g$ with a sufficiently large absolute $K_0$ dominating the operator bounds in (Y4). In particular $\|A(\theta)P\|\le |A|_D\|P\|$ on the degrees used here, and the same holds for $A(\mathcal D)$ provided all degrees stay below $100g$. For degree at most $b$,

```math
|A(X+1)-A(X)|_D
              \le ((1+1/D)^b-1)|A|_D\le Kb |A|_D/D .
```

In the first line of (Y6) the multiplier costs $KD$. The second costs $K b$ and the third $Kb/D$. At $p=b$, terms ending at $k,l$ therefore have

```math
|A|_D\le K^b D^{k-l} b^{b-k}
```

with $0^0=1$. Now use (Y4). The norm of such a term is bounded by

```math
K^b D^{k-l}(16g)^l b^{b-k}
                           \frac{(K g)^{b-k}}{(b-k)!}\le(K' g)^b
```

because $b^{b-k}/(b-k)!\le e^b$. The number of terms is at most $3^b$. This proves the bound for the first $b$ operators. The remaining $b+j$ factors have norm cost $Kg$ each by (Y4), proving (Y5).

We also need $h=0,\ b=g$. In that case interpret the input as

```math
e^{-z}\sum_{a\ge0}\frac{z^a}{a!}\,
                       \frac{\prod_{i=1}^{2g+j}(a+i)}{a+1}.
```

Cancel the factor $a+1$ first. The result is the product of operators with shifts $2,\ldots,2g+j$ on $1=3C_1$. The shifts starting at 3 satisfy (Y5) with $h=1$. The extra shift 2 costs at most $Kg$, so the bound $(Kg)^{2g+j}$ still holds.

### 4.2. The expansion in reciprocal degree

Let $S_n,B_i,R_n$ be as in Theorem V, and set $v=1/n$ formally. The following is a genuine polynomial in $v,z$:

```math
P(v,z)=4^g\sum_{i=0}^r v^{4r+i} B_i(1/v) z^i ,
          \qquad \deg_v P\le 5r,\qquad P(0,z)=C_g(z).                \tag{Y7}
```

Indeed this follows from the exact degrees and leading coefficients in (W2). The scaling by $4^g$ reverts the normalization of $C$ in that formula. We prove

```math
\|[v^k]P\|\le (Kg)^{2k}
                                      \qquad(1\le k\le5r).           \tag{Y8}
```

For this purpose introduce a formal series $G(v,z)$ by

```math
G(v,z)=e^{-z}(1+vz)^{1/v}P\big(v,z/(1+vz)^2\big).
                                                                    \tag{Y9}
```

The coefficients at any fixed $z$-degree agree for $v=1/n$ and large integers $n$ with those of $4^g n^{-4r}e^{-z}S_n(z/n)$ by (V1). This comparison is made at each **fixed** $z$-degree and so works for arbitrarily large such degrees. The expressions on the right of (Y9) use the expansion of $\log(1+vz)/v$ at zero.

We record explicitly the factors in the expansion from (X1). For integers $a,j\ge0,\ 0\le h\le g,\ b=g-h$, let

```math
\begin{aligned}
 E_{a,j,h}(v)
      &=
    \frac{n^2}{(n+1)(n+2)}
    \frac{(n+2g+2+a)!}{(n+2g+2)!\,n^a}
    \frac{(n+2g-a-j)!}{(n+2)!\,n^{2g-a-j-2}}
    \frac{n^{\underline{a+2h}}}{n^{a+2h}}
    \frac{(n-a)^{\underline{j}}}{n^j},\\
 V_{a,h}(v)&=n^{-b}U_b(n,a,h).
 \end{aligned}                                                       \tag{Y10}
```

These are expanded at $v=1/n=0$, interpreting the factorial ratios at fixed indices as finite products or their reciprocals. In particular $E(0)=1$, and $V$ is a polynomial of degree at most $b$. Using (X1) in

```math
H_{g,n}(t)=
     \sum_{a=0}^n [x^a]J_{g,n}(1+2x)\ t^a(1-t)^{n-a}
```

and then (V1) gives the formal identity

```math
G(v,z)= e^{-z}
    \sum_{h=0}^g\ \sum_{j,a\ge0}
       \frac{(-1)^j z^{a+j}}{j!a!}\,v^{b+j}
       E_{a,j,h}(v)V_{a,h}(v)
       \frac{(a+2g+j)!}{(a+2h)!} q_h(a).
                                                                    \tag{Y11}
```

To see the powers, selecting the extra $j$ factors of $-t$ costs $(n-a)^{\underline j}/j!$. The pair $a+2h$ in the binomial coefficient of (X1) contributes $n^{\underline{a+2h}}/(a+2h)!$. The factorials on top in (V1) are now $(a+j+2g)!(n+2g-a-j)!$. Extracting the powers in (Y10), including $n^b$ from $U_b$, leaves $n^{-b-j}$. These identities at every fixed coefficient hold for all sufficiently large integers $n$, and all expressions are rational in $1/n$ there. This proves the formal identity without any assertion about convergence of the full right side.

We need two elementary polynomial estimates, with $D=K_0g$ from §4.1 and the coefficient norm taken in the variable $a$. For $0\le l,j\le 5r$,

```math
\begin{array}{ll}
 \deg_a [v^l] E_{a,j,h}\le 2l,\qquad&
 |[v^l] E_{a,j,h}|_D\le (Kg)^{2l},\\
 \deg_a [v^l] V_{a,h}\le l,\qquad&
 |[v^l] V_{a,h}|_D\le K^b (Kg)^l .
 \end{array}                                                        \tag{Y12}
```

Here and below a bound on the degree of the zero polynomial is automatic. For the first line each normalized factorial quotient is a product of $1+v t$ over consecutive integer $t$, or the inverse if the bounds are reversed. Its logarithm at degree $i>0$ in $v$ is a signed power sum of order $i$ divided by $i$, so a polynomial of degree at most $i+1$ in $a$. The power sum is polynomial also across a reversal of bounds, by taking the difference of a polynomial antiderivative for the unit finite difference (obtain it on the binomial basis). Exponentiating gives the degree bound $2l$. For $l\ge1$ evaluate this polynomial at $2l+1$ nodes

```math
a_i=i\lfloor D/(2l)\rfloor,\qquad 0\le i\le2l ,
```

increasing $K_0$ so $D\ge 4l$. At these nodes there are at most $K g$ individual factors or inverses and $|t|\le Kg$. On $|v|=c/g^2$ their product has modulus at most $K$, by summing the logarithmic bounds $2|vt|$. Thus the coefficient at $v^l$ is at most $(Kg)^{2l}$ at all nodes. Passing from these values to the norm $|\cdot|_D$ costs at most $K^{2l}$: rescale by $D$ to nodes in $[0,1]$ at distance at least $1/(4l)$ and use the Lagrange basis coefficient sum bound $(16l)^{2l}/(2l)!$. This proves the first line, including $l=0$ directly.

For the second line, put $s(w)=\log\operatorname{sinhc}(w)$, $t(w)=\log\cosh w$. These even series start in order two and are analytic on a fixed disk. For $0\le l\le b$ the required polynomial equals

```math
[w^{2b}]\frac{(s(w)+t(w))^{b-l}}{(b-l)!}
                 \exp\big(2s(w)+(a+2h)(s(w)-t(w))\big).
```

Only the first $l$ powers of $a+2h$ and the constant term of that part can contribute. Taking a fixed small circle in $w$ and summing the resulting bounds with $|a|_D=D$ gives $K^b(Kg)^l$, as claimed. For $l>b$ the coefficient is zero.

### 4.3. Completion of the bound

For $k\le5r$ there are only finitely many choices

```math
b+j+l_1+l_2=k,\qquad b=g-h,\quad b,j,l_1,l_2\ge0
```

in (Y11), with $l_1,l_2$ the orders from $E,V$, respectively. At these orders write $E_{l_1}(a),V_{l_2}(a)$ for the polynomials in (Y12). For each choice the entire sum over $a$, after multiplication by $e^{-z}$, is the following polynomial:

```math
\frac{(-z)^j}{j!}\,
       E_{l_1}(\mathcal D)V_{l_2}(\mathcal D)
             \prod_{i=1}^{2b+j}(\mathcal D+2h+i)\, C_h .
```

Here $h=0$ uses the cancelled product in §4.1 in place of the last product acting on $C_h$. This assertion follows by the exponential sum in (Y1) and the factorial ratio in (Y11). The degrees throughout are bounded by $r+2b+2j+2l_1+l_2\le11g$, including the intermediate steps of (Y6). By (Y4), (Y5) and (Y12) the norm of the displayed term is at most

```math
K^b(Kg)^{j+2l_1+l_2+2b+j}\le (K'g)^{2k}.
```

At $k=0$ there is just $C_g$. Absorbing the at most $(k+1)^3$ terms at each $k\ge1$ into the constant proves

```math
G(0,z)=C_g(z),\quad \deg_z[v^k]G\le 11g,\quad
                \|[v^k]G\|\le(K g)^{2k}\qquad(0\le k\le5r).        \tag{Y13}
```

To invert (Y9), let $q=q(v,z)$ solve $q=z(1+vq)^2$ with $q(0,z)=z$. This gives

```math
P(v,z)=\exp\left(q-\frac{\log(1+v q)}v\right)G(v,q).
                                                                    \tag{Y14}
```

It suffices to substitute the truncation of $G$ at order $5r$ on the right, as the coefficients through that order are unchanged. For $z\in\partial\Omega$ and $|v|\le c/g^2$ with a sufficiently small absolute $c>0$, the branch $q$ is analytic in $v$, and

```math
|q-z|\le K |v|\,|z|^2\le |z|/g,\qquad
          \left|q-\frac{\log(1+v q)}v\right|\le K |v|\,|z|^2\le K .
```

Indeed $q/z$ is a fixed analytic function of $v z$ near zero, equal to 1 there, and $|z|\le16g$. By the local bound on polynomials proved in §3 at $w=q$, (Y13) bounds the truncated sum divided by $C_g(z)$ by a constant times $\sum_{k\le5r}(K^2 g^2 |v|)^k$. Reduce $c$ so this is bounded absolutely. Cauchy's inequality on $|v|=c/g^2$ for the truncated right side of (Y14) divided by $C_g(z)$ proves (Y8), since the degrees in $v$ needed on the left are at most $5r$.

## 5. Motion and alternation

By (Y8) and (Y7), for $|v|\le c_1/g^2$ and sufficiently small absolute $c_1>0$,

```math
\|P(v,\cdot)-C_g\|<1/2 .
```

Rouché's theorem on each of the $r$ inner circles gives one simple root $-s_i(v)$ there, accounting for the full degree. Each $s_i$ is analytic in $v$ on this disk by simplicity and uniqueness. For real $v$ the roots are real by conjugation. Every coefficient then stays strictly positive by continuity of the leading coefficient, the full degree and negativity of every root. The radius bound and Cauchy's inequality give

```math
|s_i(v)-\rho_i|\le\frac{\rho_i}{64g},\qquad
       |s_i'(v)|\le K g\rho_i\qquad (|v|\le c_1/(2g^2)).
```

For real $n\ge2g^2/c_1$, (Y7) gives the roots of $R_n$ as $-s_i(1/n)/n$. Their magnitudes have logarithmic gaps at least $1/(3g)$ by (Y3). Moreover

```math
\frac{d}{d\log n}\log\left(\frac{s_i(1/n)}n\right)
               =-1-\frac{s_i'(1/n)}{n\,s_i(1/n)}
               =-1+O(g/n).
```

For $n\ge K g^2$ with $K$ sufficiently large, each logarithmic magnitude thus decreases strictly in passing to $n+1$, by less than $2/n<1/(3g)$. The two root sets alternate with each new root strictly to the right of the corresponding old root. Evaluating (V2) at the old roots in both arguments gives a positive diagonal matrix: the diagonal values are $-R_n'(\xi)R_{n+1}(\xi)>0$ by this alternation and the leading signs. The evaluation matrix is Vandermonde and invertible, so $M(n)$ is positive definite. Coefficient positivity was proved above. Theorem V now gives both conclusions for $g\ge2$. Genera 0 and 1 follow from their Legendre derivative formulas in [FIXED-GENUS.md](FIXED-GENUS.md). This proves Theorem Y. $\square$
