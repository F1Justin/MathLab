# The first logarithmic correction for separable derangements

For a uniform separable permutation, the chance of having no fixed points has order $(\log n)^{-2}$. The first relative correction is positive and of size $\log\log n/\log n$. Its coefficient is $2(\pi+4\log 2)$. The proof gives the same correction, with the appropriate marking parameter, for the generating function of hits on any displacement bounded away from the extreme corners.

## 1. Statement and attribution

Let $\sigma_n$ be uniform on $\mathcal S_n=\operatorname{Av}_n(2413,3142)$, put $s_n=|\mathcal S_n|$ and write

```math
X_n(d)=\#\{i:\sigma_n(i)-i=d\},\qquad b_n=s_n\Pr(X_n(0)=0).
```

The sign $\epsilon=+$ or $-$ specifies a direct or skew root, respectively. These are the two equally likely possibilities at size $n\ge2$. A singleton counts under either sign. By inversion we may assume $d\ge0$. We use natural logarithms, $0^0=1$, and

```math
D=1\vee d,\qquad L_u(R)=1+(u/\pi)\log R\quad(R\ge1),\qquad \rho=3-2\sqrt2 .
```

**Theorem 1.** There are continuous positive functions $K_{d,\epsilon}(u)$ on $[0,1]$ given in (30) and (34), uniformly bounded above and away from zero. Write $K$ for the average of $K_{0,+}$ and $K_{0,-}$, and put $I=\pi+4\log 2$. For fixed $0<c<1$, uniformly in $0\le u\le1$, $0\le d\le(1-c)n$ and either sign,

```math
\mathbb E_\epsilon(1-u)^{X_n(d)}
=K_{d,\epsilon}(u)
 \left(\frac{L_u(D)}{L_u(n)}\right)^2
\left(1+\frac{2Iu\log L_u(n)}{\pi L_u(n)}+O_c(1/\log n)\right).
\tag{1}
```

In particular

```math
\boxed{\displaystyle
\frac{b_n}{s_n}=
\frac{\pi^2 K(1)}{(\log n)^2}
\left(1+\frac{2(\pi+4\log 2)\log\log n}{\log n}
+O(1/\log n)\right).}
\tag{2}
```

The coefficient of the correction is substantial. The expansion gives no explicit threshold for numerical accuracy.

**Scope.** [Dougherty-Bliss, Galván, Polley and Shuster](https://arxiv.org/pdf/2608.27583v1) proposed a power-law correction to the exponential growth in Conjecture 14. OpenAI Codex and Cinna Davis's [limit proof](https://itsdavis.com/solved-conjectures/results/separable-derangements-limit/proof/) establishes the zero limit. The [companion argument](https://itsdavis.com/solved-conjectures/results/separable-derangements-asymptotic/proof/) excludes every exponent in Conjecture 14. A [further supplement](https://itsdavis.com/solved-conjectures/results/separable-derangements-limit/logarithmic-bounds/) gives two inverse powers of $\log n$ as bounds with unspecified exponents and obtains the order of the critical diagonal occupation probability. We take these results as prior work. The signed tree, displacement walk, Green kernel, occupation equation at $u=1$ and finite record weights below come from this line of work. We give the details to make the proof independent of the online notes.

H. Huilgolkar's manuscripts dated 3 December 2026 already establish the [logarithmic exponent](https://github.com/hrishikeshio/math-proof-collection/blob/af3cc586a35b40b81eae784be554934db08aaa43/derangement-proportions/separable-derangement-exponent.md) and an [asymptotic equivalent](https://github.com/hrishikeshio/math-proof-collection/blob/af3cc586a35b40b81eae784be554934db08aaa43/derangement-proportions/separable-derangement-constant.md) for avoidance at all $|d|=o(n)$. Thus the negative answer to [Cowan's Conjectures 11–12](https://zenodo.org/records/22044502/files/separable-derangements.pdf#page=7) and the leading law at $d=0$ are prior results. The earlier [moving-diagonal argument](https://github.com/hrishikeshio/math-proof-collection/blob/af3cc586a35b40b81eae784be554934db08aaa43/derangement-proportions/separable-moving-diagonals.md) and [range estimates](https://github.com/hrishikeshio/math-proof-collection/blob/af3cc586a35b40b81eae784be554934db08aaa43/derangement-proportions/separable-occupied-range.md) also concern this setting. Our objective here is the first relative correction, uniform in the marking parameter and in all displacements at fixed positive relative distance from the corners.

Our approach keeps track of two spatial sums. The first measures the quadratic loss in counting independent branches that hit the same diagonal. The second measures where a walk first encounters a marked side branch. Their difference equations have leading coefficients in the ratio $1:2$. Controlling the summable errors in the second equation gives the positive leading constant. The passage to fixed size uses smoothing jointly in the remaining size and displacement. It preserves probabilities as small as $(\log n)^{-2}$.

The proof below is self-contained. OpenAI Codex generated and internally reviewed the argument. There has been no human refereeing or Lean verification of this extension.

## 2. Trees and a displacement walk

A direct sum places the next block to the right and above, a skew sum to the right and below. We recall why the class has the tree representation used here. The inversion graph has positions as vertices and an edge for each inversion. An induced four-vertex path corresponds to $2413$ or $3142$. Indeed a path has three edges, and among the six permutations with three inversions, $1432,3214$ give a triangle, $2341,4123$ a star, and the two remaining ones a path.

A finite graph with at least two vertices and no induced four-vertex path is disconnected or has disconnected complement. To see this, consider a connected such graph and take a vertex $v$ whose removal leaves it connected, for instance a leaf of a spanning tree. For two vertices the statement is immediate. Otherwise, by induction the complement after deletion has at least two components. If the whole complement were connected, $v$ would have a nonneighbor in the original graph in every one of these components. In one component it also has a neighbor by connectedness of the original graph. Along a complement path in that component choose a consecutive neighbor $a$ and nonneighbor $b$ of $v$. A nonneighbor $c$ of $v$ in a different component gives the induced path $v,a,c,b$, a contradiction.

Components of a disconnected inversion graph are intervals of positions. Any position between the ends of an inversion is adjacent to at least one endpoint, and connected paths then fill the intervals. Across intervals all values increase, giving the unique decomposition into maximal direct-sum components. The complement graph gives the skew decomposition by value reversal. The two decompositions cannot coexist. Conversely neither of the forbidden patterns splits as a nontrivial direct or skew sum, so both operations preserve the class. Recursion gives an ordered tree whose internal vertices have at least two children and alternating signs down internal edges. A leaf is a singleton, with either prescribed starting sign giving the same singleton. For $n\ge2$ there are two equiprobable root signs independent of the unsigned shape.

Let $t_n$ count unsigned shapes with $n$ leaves. Then $s_1=t_1=1$, $s_n=2t_n$ for $n\ge2$, and

```math
T(z)=\sum_{n\ge1}t_n z^n=z+\frac{T(z)^2}{1-T(z)}
=\frac{1+z-\sqrt{1-6z+z^2}}4.
```

Set $s=T(\rho)=1-1/\sqrt2$. Factoring the discriminant at $z=\rho v$ as $(1-v)(1-\rho^2 v)$ gives

```math
t_n\rho^n=\frac{\sqrt{1-\rho^2}}{8\sqrt\pi}\,n^{-3/2}(1+O(n^{-1})).
\tag{3}
```

For example, the coefficients of $(1-v)^{1/2}$ for $n\ge1$ are $-\binom{2n}n/(4^n(2n-1))$. Stirling's formula gives the stated order and error. In the convolution with the analytic factor, the ratio of the coefficients at $n-j$ and $n$ is $1+O((j+1)/n)$ for $j\le n/2$, and the omitted analytic tail is exponentially small.

Give a shape with $N$ leaves probability $\rho^N/s$. This defines a finite random tree, called the Boltzmann tree. The root offspring probabilities are

```math
p=p_0=\rho/s,\qquad p_1=0,\qquad p_j=s^{j-1}\quad(j\ge2).
```

Given the arity the children are independent copies, by factoring the weights. In particular $\Pr(N>r)\le C/\sqrt r$ for $r\ge1$ and

```math
\sum j p_j=1,\qquad b=\sum j(j-1)p_j=\frac{2s}{(1-s)^3}.
```

A *record* consists of the arity $j\ge2$, a distinguished continuing child $i\in[1,j]$, and all the other child shapes. Choose the pair $(j,i)$ with probability $p_j$ for each $i$, and choose all side shapes independently with the preceding Boltzmann law. The resulting probability of a specified record is $\rho^Q$, with $Q$ the total number of side leaves. Take independent records along an infinite path, called the spine, alternating the signs.

For a point its displacement is its value minus its position. A $+$ vertex does not shift any child's displacement. At a $-$ vertex the shift of child $i$ is

```math
J_i=\sum_{a>i}N_a-\sum_{a<i}N_a.
```

The intervals $[J_i-N_i+1,J_i+N_i-1]$ are pairwise disjoint since $J_i-J_{i+1}=N_i+N_{i+1}$. For the continuing child the shift $J$ uses only the side sizes. Its symmetric law will be denoted by $\nu$. Inversion of a permutation reverses displacement and preserves its root sign, so all single-diagonal statistics below are even in the target.

For $m$ records, the following bound holds with no conditioning on the sizes.

```math
\Pr\left(\sum_{i=1}^m Q_i>R\right)\le C m/\sqrt R\qquad (R\ge1).
\tag{4}
```

Indeed given arity $j$ the one-step tail is at most $C(j-1)^{3/2}/\sqrt R$ by a union bound. The size-biased arity has exponential tails. Exclude any $Q_i>R$ and use Markov's inequality with $\mathbb E[Q_i\,1_{Q_i\le R}]\le C\sqrt R$. The same bound holds with $|J_i|$ in place of $Q_i$ at successive negative records.

### Green kernel and concentration

Let $S_m$ be a walk starting at zero with independent increments of law $\nu$ and let $G(y)=\sum_{m\ge0}\Pr(S_m=y)$. With $q(\theta)=T(\rho e^{i\theta})$, summing over the two side lists of a record and excluding the pair of empty lists gives

```math
\widehat\nu(\theta)=\frac1{|1-q(\theta)|^2}-1,\qquad
\mathbb E e^{i\theta Q}=\frac1{(1-q(\theta))^2}-1.
```

Both laws have positive mass at every positive integer, hence modulus strictly below one for $0<|\theta|\le\pi$. Near $0^+$,

```math
q(\theta)=s-\tfrac14\sqrt{1-\rho^2}\, e^{-i\pi/4}\sqrt\theta+O(\theta),
\qquad
1-\widehat\nu(\theta)=\sqrt{1-\rho^2}\,\sqrt\theta+O(\theta).
```

These expansions converge in powers of $\sqrt\theta$ sufficiently near zero. The characteristic function of $Q$ also has a strictly negative real part in its first correction of order $\sqrt\theta$. Thus both moduli are at most $\exp(-c\sqrt{|\theta|})$ on the circle for some $c>0$. Fourier inversion gives

```math
\sup_y\Pr(S_m=y)+\sup_l\Pr\left(\sum_{i=1}^m Q_i=l\right)\le C m^{-2}\qquad(m\ge1).
\tag{5}
```

The geometric sums defining the Green transform are dominated by $2/(1-\widehat\nu)$, integrable on the circle. Inverting gives

```math
G(y)=g|y|^{-1/2}+O(|y|^{-1}),\qquad
g=\frac1{\sqrt{2\pi(1-\rho^2)}},\qquad
G(y)\asymp (1+|y|)^{-1/2}.
\tag{6}
```

For details, subtract from $(1-\widehat\nu)^{-1}$ a smooth cutoff of $(1-\rho^2)^{-1/2}|\theta|^{-1/2}$ equal to it near zero. The difference extends continuously across zero and has derivative $O(|\theta|^{-1/2})$ there. Integration by parts bounds its Fourier coefficients by $O(1/|y|)$. The same bound controls the change from the cutoff cosine integral to the full improper integral on the half-line, by integrability of the derivative of the discarded tail. The latter full integral uses $\int_0^\infty t^{-1/2}\cos t\,dt=\sqrt{\pi/2}$, obtained by exponential damping and the Gaussian integral. Positivity of $G$ on every finite interval follows from the support of $\nu$.

Use the constants

```math
\kappa=b g^2,\qquad \eta=2pu,\qquad
a(r)=\frac{\eta}{1+\kappa\eta\log r}\quad(r\ge1).
\tag{7}
```

Since $\rho^{-1}-\rho=4\sqrt2$ and $(1-s)^{-1}=\sqrt2$, we have $2p\kappa=1/\pi$, so $L_u(r)=1+\kappa\eta\log r$. In estimates we write $a(0)=a(1)$. The constants $C,c$ may change from line to line. Unless specified they are uniform in $u,d,n$.

## 3. A convolution estimate

For an even nonnegative sequence $M$, set
$M_{\le R}=\sum_{|y|\le R}M(y)$ and $\mathcal R M(r)=(G*M)(r)/G(r)$, for positive integer $r$. We allow real cutoffs throughout by taking the indicated inequalities literally. Equation (6) and convexity of $t^{-1/2}$ give, for $|y|\le r/2$,

```math
1-C r^{-1/2}
\le \frac{G(r-y)+G(r+y)}{2G(r)}
\le 1+C\left((y/r)^2+r^{-1/2}\right).
\tag{8}
```

Indeed the leading powers have this bound by Taylor expansion, and the error terms after division are $O(r^{-1/2})$. In particular

```math
\mathcal R M(r)\ge(1-C r^{-1/2}) M_{\le r/2}.
\tag{9}
```

We will also use the following estimate with a variable initial interval.

**Lemma 2.** Suppose $R_0\ge1$, $F$ is positive and nonincreasing on $[1,\infty)$, and
$F(t)\le C(r/t)^{1/4}F(r)$ for $1\le t\le r$. Suppose

```math
M_{\le R_0}\le C F(R_0),\qquad M(y)\le C F(|y|)/|y|\quad(|y|>R_0).
```

Then for integers $r\ge 2R_0$,

```math
\mathcal R M(r)=M_{\le r}+O(F(r)).
\tag{10}
```

The implicit constant depends only on the preceding comparison constants and the kernel.

**Proof.** In the inner range $|y|\le r/2$, (8) bounds the error by the sum of $M(y)((y/r)^2+r^{-1/2})$ times a constant. On $|y|\le R_0$ this is $O(F(r))$ by the hypothesis on $F$. On $R_0<|y|\le r/2$ bound $M(y)$ by $C F(r) r^{1/4}|y|^{-5/4}$ and sum the two powers separately. For $r/2<|y|\le2r$, $M(y)\le C F(r)/r$ and $\sum_{|j|\le3r}G(j)=O(\sqrt r)$. This handles both the convolution and the mass in that annulus. On $|y|>2r$, the ratio $G(r-y)/G(r)$ is $O(\sqrt{r/|y|})$, and summing $C F(r)\sqrt r\,|y|^{-3/2}$ finishes the proof. $\square$

We record an elementary way to obtain the slow variation required here. For a positive nonincreasing $F$ and $q=2^{1/8}$, if $F(2^{j-1})\le qF(2^j)$ for all $j$ from a fixed starting index onward, then $F(t)\le C(r/t)^{1/8}F(r)$ for $1\le t\le r$, allowing the bounded initial ratio in $C$. This follows by rounding the endpoints outward to powers of two. Also

```math
a(t)/a(r)\le 1+\kappa\eta\log(r/t)\le C(r/t)^{1/8}\qquad(1\le t\le r,\ u>0).
\tag{11}
```

## 4. The first spatial sum

For a Boltzmann tree with prescribed root sign, let $Y_\pm(y)$ count the leaves on displacement $y$. Set

```math
h_\pm(y)=\mathbb E[1-(1-u)^{Y_\pm(y)}],\qquad
f(v)=\sum_{j\ge2}p_j[1-(1-v)^j],\qquad
W(y)=h_-(y)-f(h_-(y)).
```

One can mark each leaf independently with probability $u$. Then $h_\pm$ is the probability of at least one marked hit. Independence at a positive vertex and disjointness of child displacement intervals at a negative vertex give

```math
h_+=pu\delta_0+f(h_-),\qquad h_-=pu\delta_0+\nu*h_+.
\tag{12}
```

For the second identity the shift for a specified child is independent of that child's shape, and summing over the choice of child gives exactly the record law. For $0\le v\le1$,

```math
p_2v^2\le v-f(v)\le(b/2)v^2,\quad
v-f(v)=(b/2)v^2+O(v^3),\quad 1-f'(v)=bv+O(v^2).
\tag{13}
```

These follow by isolating the binary term, bounding the second derivative, and using the finite third factorial moment.

Both $h_\pm$ vanish at infinity by finiteness of the tree. Iterate
$h_+=\eta\delta_0+\nu*h_+-W$. The remainder $\nu^{*m}*h_+$ tends to zero by (5), truncating to a finite interval first. The loss sums are increasing and bounded by the positive source sum plus this remainder, so

```math
h_+=\eta G-G*W,\qquad h_+\le\eta G,\qquad
h_-\le pu\delta_0+\eta(G-\delta_0)\le\eta G.
\tag{14}
```

Define
```math
A(R)=\eta-W_{\le R}.
```
We work with $u>0$ until the limiting formulas, which hold directly at $u=0$.

### Saturation and uniform comparison

In (14) first retain only a finite set of summands in the loss, divide by $G(r)$ and let $r\to\infty$. Each fixed shift has ratio tending to one. Thus $\sum W\le\eta$. In fact

```math
\sum W=\eta,\qquad A(R)=\sum_{|y|>R}W(y).
\tag{15}
```

To prove this, $W(y)\le C\eta^2/(1+|y|)$ by (13)–(14). For fixed $0<\delta<1/2$, the contribution to $\mathcal R W(r)$ of $|r-y|\le\delta r$ is $O(\eta^2(\sqrt\delta+r^{-1/2}))$ using (6). Outside this range the ratio is bounded by $C/\sqrt\delta$ and converges pointwise to one. Summability followed by $\delta\downarrow0$ gives $\mathcal R W(r)\to\sum W$. If the sum were strictly less than $\eta$, (14) would give $h_+(r)\ge c_u G(r)$ for all large $r$. Off zero $h_-\ge h_+$, so (13) would force a divergent harmonic sum. This proves (15).

Both $h_-$ and $v-f(v)$ increase weakly with their respective arguments $u$ and $v$. Thus the tail in (15) is nondecreasing in $u$. The bound $W_{\le R}\le C_0\eta^2\log(2+R)$ implies

```math
A(R)\ge c\,a(R)\qquad(R\ge1).
\tag{16}
```

Indeed apply the bound first at $\eta'=\min(\eta,(2C_0\log(2+R))^{-1})$ to obtain at least $\eta'/2$, then use monotonicity.

We first obtain an upper bound at $u=1$ only. Denote the resulting values by $A_*,h_{\pm,*},W_*$. From (9), (14) and $h_-=h_++W$ off zero,

```math
h_{-,*}(r)/G(r)\le A_*(r/2)+C r^{-1/2}\le C A_*(r/2).
```

The last inequality uses (16). Equations (6) and (13) now imply

```math
A_*(R)-A_*(2R)\le C A_*(R/2)^2.
\tag{17}
```

Write $A_j=A_*(2^j)$. There are arbitrarily large $j$ with $A_{j-1}\le q A_j$, since otherwise $A_j$ would decay exponentially in $j$, contradicting (16). Choose one so large that $Cq^2 A_j\le1-1/q$ in (17), possible by (15). Then $A_{j+1}\ge A_j-C q^2 A_j^2\ge A_j/q$, and induction continues by monotonicity. Consequently $A_*(t)\le C (r/t)^{1/8}A_*(r)$ for $1\le t\le r$. Lemma 2 with $F=A_*^2$, $R_0=1$ applies to $W_*$, since $A_*(r/2)\le C A_*(r)$. We obtain

```math
h_{+,*}(r)/G(r)= A_*(r)+O(A_*(r)^2).
```

Since $A_*(r)\to0$, (13) gives $A_*(r-1)-A_*(r)=2W_*(r)\ge c A_*(r)^2/r$ for large $r$. The dyadic comparison bounds $A_*(r-1)/A_*(r)$, so $1/A_*(r)-1/A_*(r-1)\ge c'/r$. Summing proves $A_*(r)\le C/\log(2+r)$.

For general $u$, use $A\le\min(\eta,A_*)$ and $h_-\le\min(\eta G,h_{-,*})$, together with (16). Thus

```math
A(r)\asymp a(r),\quad h_\pm(r)\le C a(r)G(r),\quad
W(r)\le C a(r)^2/(1+r).
\tag{18}
```

These bounds include $r=0$ for $h_\pm,W$. With $F=a^2$ in Lemma 2, (11), (14) and $h_-=h_++W$ off zero now give, uniformly,

```math
h_\pm(r)/G(r)=A(r)+O(a(r)^2)\qquad (r\ge2).
\tag{19}
```

### The leading coefficient

By (6), (13), (18) and (19),

```math
A(r-1)-A(r)=2W(r)
=\frac{\kappa}{r} A(r)^2\big(1+O(a(r)+r^{-1/2})\big).
```

In particular $A(r-1)/A(r)=1+O(a(r)/r)$. Divide by the product of the two successive terms, and sum from 2 to $r$. We have $1/A(1)=1/\eta+O(1)$ by $W_{\le1}=O(\eta^2)$ and (16). Also $\sum_{2\le t\le r}a(t)/t\le C\log L_u(r)$ by integration. Therefore

```math
\begin{aligned}
1/A(r)&=1/\eta+\kappa\log r+O(1+\log L_u(r)),\\
A(r)&=a(r)+O\big(a(r)^2(1+\log L_u(r))\big),\\
h_\pm(r)&=G(r)\big(a(r)+O(a(r)^2(1+\log L_u(r)))\big)\qquad(r\ge2).
\end{aligned}
\tag{20}
```

The second line uses the two-sided comparison in (18). For $u=1$ the last line yields $h_{\pm,*}(r)\sim 1/(b g\sqrt r\log r)$. We will also use the direct consequence

```math
\sum_{|y|\le n}h_{\pm,*}(y)\le C\sqrt n/\log n\qquad(n\ge3)
\tag{21}
```

obtained by splitting the sum at $\sqrt n$.

## 5. The second spatial sum

For a positive record, if the local target displacement is $y$, the probability that none of its side trees contains a marked hit is

```math
w(y)=\sum_{j\ge2} j p_j(1-h_-(y))^{j-1}=f'(h_-(y)).
```

Write $V=1-w$. Uniformly $w\ge c>0$. For $y\ne0$ the singleton fails to hit, and for $y=0$ a two-leaf negative tree fails to hit. These probabilities are positive independently of $u$, and the binary term in $w$ suffices. Equations (13), (18), (20) give

```math
\begin{aligned}
0\le V(y)&\le C a(|y|)G(y),\\
V(r)&=b G(r)a(r)\left(1+O(a(r)(1+\log L_u(r)))\right)\quad(r\ge2).
\end{aligned}
\tag{22}
```

Start the $\nu$-walk at $d$ or $-d$ with equal probabilities, writing $\mu_d=(\delta_d+\delta_{-d})/2$ and $Z_j$ for its position. At each time $j\ge0$, before jumping, kill it with probability $V(Z_j)$ independently conditional on the walk. The survival probabilities equal those for a deterministic start $d$ by reflection. Define the pre-killing potential, killing measure and surviving potential by

```math
U(y)=\sum_{j\ge0}\mathbb E\!\left[1_{\{Z_j=y\}}\prod_{i<j}w(Z_i)\right],
\qquad M=VU,\qquad Y=wU.
```

All are even. Here $U\le G*\mu_d$, $M$ is the distribution of the first killing site, with total mass at most one, and $Y=U-M$. The identities $U=\mu_d+\nu*Y$ and $Y=\mu_d+\nu*Y-M$ give

```math
Y=G*\mu_d-G*M,\qquad B(R)=1-M_{\le R}.
\tag{23}
```

The iteration is justified as in (14) since $Y\le G*\mu_d$ vanishes at infinity. The event measured by $B(R)$ includes a possible infinite lifetime.

### A lower bound and comparison across scales

We prove uniformly for $R\ge D=1\vee d$ that

```math
B(R)\ge c\left(\frac{L_u(D)}{L_u(R)}\right)^C,\qquad
M_{\le4D}\le C a(D).
\tag{24}
```

For the second bound use $U\le G*\mu_d$ and (22). On $|y|\le D/2$, the translated Green kernel is at most $C/\sqrt D$ and $\sum_{|y|\le D/2}a(|y|)G(y)\le C a(D)\sqrt D$ by (11). On $D/2<|y|\le4D$, use $V(y)\le C a(D)/\sqrt D$ and sum the translated kernel, of mass $O(\sqrt D)$ on this interval. Constants cover $D=1$. These bounds also apply to the unrestricted expected cumulative $V$ in this interval.

For the first bound set $H=\lceil R^2\rceil$. The expected sum of $V(Z_j)$ for $0\le j<H$ is at most

```math
C+C\sum_{4D<r\le R^6}\frac{a(r)}r
   +H\sup_{|y|>R^6}V(y)
\le C+C\log\frac{L_u(R)}{L_u(D)}.
```

Indeed use the full translated Green kernel up to $R^6$, the preceding local estimate, and $L_u(R^6)\le6 L_u(R)$. As $-\log w\le C V$, Jensen's inequality gives the lower bound in (24) for survival through these $H$ trials. The probability of a first killing at a site $|y|\le R$ at any later trial is at most

```math
\sum_{j\ge H} C j^{-2}\sum_{|y|\le R}V(y)
\le C\sqrt R/H
```

by (5). Since $L_u(R)\le C\log(2+R)$ this error is uniformly smaller than half the survival lower bound for large $R$. For bounded $R$ apply monotonicity of $B$ and the result at a sufficiently large fixed radius. This proves (24).

For $r\ge2D$, (8), (9) and (23) imply

```math
\frac{Y(r)}{G(r)}\le B(r/2)+C\big((D/r)^2+r^{-1/2}\big)\le C B(r/2).
\tag{25}
```

To see the last inequality, (24) implies $B(r/2)\ge c(1+\log(r/D))^{-C}$, and $r^{-1/2}\le (D/r)^{1/2}$. In view of $w\ge c$, (22) yields

```math
M(r)\le C a(r)B(r/2)/r\quad(r\ge2D),\qquad
B(R)-B(2R)\le C a(R)B(R/2)\quad(R\ge2D).
\tag{26}
```

We detail the uniformity in the following doubling estimate.

```math
B(t)\le C(r/t)^{1/8}B(r)\qquad(1\le t\le r).
\tag{27}
```

Write $B_j=B(2^j)$ and choose $j_0$ the smallest index with $2^{j_0}\ge\max(2D,R_*)$, where $R_*$ is absolute and so large that $C q\, a(R)\le1-1/q$ in (26) for all $R\ge R_*$. This is possible because $a(R)\le1/(\kappa\log R)$. For $j\ge j_0$, $B_{j-1}\le qB_j$ implies $B_{j+1}\ge B_j/q$ by (26). There is such a $j$ within an absolute number of steps from $j_0$. Otherwise $B_{j_0+l}$ would be at most $q^{-l}$ throughout an arbitrarily long interval, whereas (24) gives $B_{j_0+l}\ge c(1+l)^{-C}$ since $2^{j_0}/D$ is uniformly bounded. At and before the first such $j$ the ratio to $B(1)$ is bounded below by an absolute positive constant, again by (24) and monotonicity. Dyadic rounding now proves (27).

### The exact exponent and a convergent constant

Take $F(r)=B(r)a(r)$ and $R_0=4D$. Conditions (11), (24), (26), (27) verify all the hypotheses of Lemma 2, including $M_{\le4D}\le C B(4D)a(4D)$. Thus for $r\ge8D$ equations (8), (10), (23) give

```math
\frac{Y(r)}{G(r)}=B(r)+O\big(B(r)a(r)+(D/r)^2+r^{-1/2}\big).
```

Since (24), (27) imply $B(r)\ge c(D/r)^{1/8}$, division by $B(r)$ and then by $w(r)$ yields

```math
\frac{U(r)}{G(r)}=B(r)\left(1+O\big(a(r)+(D/r)^{1/4}\big)\right).
```

The two sites of absolute value $r$ contribute equally, so

```math
\begin{aligned}
\frac{B(r-1)-B(r)}{B(r)}
&=\frac{2V(r)U(r)}{B(r)}\\
&=\frac{2\kappa\,a(r)}r
\left(1+O\left(a(r)(1+\log L_u(r))+(D/r)^{1/4}\right)\right).
\end{aligned}
\tag{28}
```

The factor $2$ relative to the first equation in Section 4 comes from $1-f'(v)\sim bv$, compared with $v-f(v)\sim (b/2)v^2$.

For integer $r>8D$ set

```math
e_r=\log \frac{B(r)}{B(r-1)}+2\log\frac{L_u(r)}{L_u(r-1)}.
```

The derivative of $\log L_u(t)$ is $\kappa a(t)/t$. Its derivative in turn is $O(a(t)/t^2)$ for $t\ge1$. Using (28) and the quadratic error in $\log(1+v)$ for $v\ge0$ gives

```math
|e_r|\le C\left[
\frac{a(r)^2(1+\log L_u(r))}{r}
+\frac{a(r)}{r}(D/r)^{1/4}\right].
\tag{29}
```

For $R\ge8D$ the tail of the first term is at most $C a(R)(1+\log L_u(R))$ by integrating with variable $L_u(t)$. The second tail is at most $C a(R)(D/R)^{1/4}$. In particular the series

```math
\log C_d(u)=
\log B(8D)+2\log\frac{L_u(8D)}{L_u(D)}
+\sum_{r>8D}e_r
\tag{30}
```

converges absolutely, and

```math
B(R)= C_d(u)\left(\frac{L_u(D)}{L_u(R)}\right)^2
\left(1+O\left(\frac{1+\log\log R}{\log R}\right)\right)\quad(R\ge8D).
\tag{31}
```

For real $R$ the rounding error in the logarithmic factor is $O(1/R)$. Furthermore $\log C_d(u)=O(a(D)(1+\log L_u(D)))$. For this, (24) and (26) imply $M_{\le8D}\le C a(D)$ and $B(8D)\ge c$, and (29) controls the remaining series. Thus $C_d$ is uniformly bounded above and below and tends uniformly to one as $d\to\infty$.

At $u=0$, $V=M=0$, $B=C_d=1$ directly. For each fixed $d$, $C_d$ is continuous in $u$. Each $h_\pm(y)$ is continuous by bounded convergence. The summands defining $U(y)$ are continuous and bounded by a summable sequence for fixed $y$ by (5). Therefore finite partial sums in (30) are continuous. The tail bound is uniform since $a(R)\le 1/(\kappa\log R)$ and $L_u(R)\le1+\pi^{-1}\log R$.

## 6. Survival through a prescribed number of records

Write $P_m=\mathbb E\prod_{j=0}^{m-1}w(Z_j)$. For $m$ large let

```math
R_-=\frac{m^2}{(\log m)^{10}},\qquad
R_+=\max(D,m^2)(\log m)^{10}.
```

A killing before trial $m$ outside $[-R_+,R_+]$ requires total travel at least $R_+-d$. A killing at or after trial $m$ inside $[-R_-,R_-]$ is bounded by the late-trial argument in (24). Thus (4)–(5) give

```math
B(R_+)-C(\log m)^{-5}\le P_m\le B(R_-)+C(\log m)^{-5}.
\tag{32}
```

If $R_-\ge8D$, apply (31) to both radii. Otherwise $D>R_-/8$ and $C_d(u)=1+O((1+\log\log m)/\log m)$. In this case $B(R_-)\le1$ suffices while (31) applies at $R_+$. In either case changing a logarithmic argument of size at least $m^2/(\log m)^{10}$ by a fixed power of $\log m$ changes $L_u$ by a relative $O((1+\log\log m)/\log m)$ uniformly in $u$. The prospective main term is at least $c/(\log m)^2$, so the additive errors are smaller than required. We obtain

```math
P_m=C_d(u)\left(\frac{L_u(\min(D,m^2))}{L_u(m^2)}\right)^2
\left(1+O\left(\frac{1+\log\log m}{\log m}\right)\right).
\tag{33}
```

In $m$ consecutive pairs of alternating records, let $F_m$ be $(1-u)$ to the power of the total number of hits in all *positive-record side trees* on the desired global diagonal. The local target equals $d$ minus the accumulated negative shifts. This has the reflected walk law used above since the increments are symmetric. Conditional on the negative records, the positive records contribute independent factors with means $w$ at these targets. For a positive start the tested walk times are $0,\ldots,m-1$, while for a negative start they are $1,\ldots,m$. Consequently

```math
\mathbb E F_m=
\begin{cases}
P_m &(\epsilon=+),\\
P_{m+1}/w(d)&(\epsilon=-).
\end{cases}
\qquad
K_{d,+}=C_d,\qquad K_{d,-}=C_d/w(d).
\tag{34}
```

Here $P_m$ refers to the walk with killing, and $F_m$ to the ordinary record process before any killing. The local factors tend uniformly to one as $d\to\infty$ by (22). At $d=0$ this gives
$K(u)=C_0(u)(1+1/w(0))/2$. Together with (30) it specifies the constant in Theorem 1.

## 7. Transfer at fixed size away from the extreme corners

Follow the largest child in a tree with $n$ leaves, breaking ties by first position. In a prescribed sequence of $2m$ records let $L_m$ be the total side size, and $S_m$ the sum of the $m$ negative shifts. For $L_m<n/2$ every specified continuing child must be the unique largest, since the residual tree already has $n-L_m$ leaves. Every residual unsigned shape is possible and gives a distinct completion. For either initial sign the ratio between the finite probability and the infinite-record probability of this sequence is exactly

```math
\frac{t_{n-L_m}}{t_n\,\rho^{L_m}}
=\left(\frac n{n-L_m}\right)^{3/2}(1+O(1/n))
\ge 1-C/n.
\tag{35}
```

The estimate follows from (3). Conditional on such a record the residual tree is uniform at its size, with prescribed sign $\epsilon$ after the even number of records.

Set $k=n-d\ge cn$. On $L_m\le k/8$, no side child of a negative record can hit the target. Indeed its shift includes a continuing size at least $n-L_m$ with one sign. All other siblings, the incoming shift and its internal displacement each have magnitude at most $L_m$, so the absolute global displacement is at least $n-4L_m>d$.

## 8. A sharper transfer to fixed size

The useful observation is that a record taking a large fraction of the whole tree has to be charged only when a hit is lost. We use a random size threshold to make the crossing probability proportional to the size of that record.

**Proposition 3.** Fix $0<c<1$. For $0\le d\le(1-c)n$, $0\le u\le1$ and either starting sign, use the first-killing tail $B$ from (23) with parameters $d,u$. Then

```math
\mathbb E_\epsilon(1-u)^{X_n(d)}
=w(d)^{-1_{\{\epsilon=-\}}} B(n)
 \left(1+O_c(1/\log n)\right).
\tag{36}
```

We keep $c$ fixed in the proof. Write $h=\log n$.

### 8.1. Occupation of an arbitrary set of targets

For a nonnegative function $g$ on the integers write
$\|g\|_{[Y]}=\sup_{I:\,|I|\le Y}\sum_{i\in I}g(i)$ for integer $Y\ge1$, with the supremum taken over arbitrary finite sets. We first establish

```math
\begin{aligned}
\|\mathbb E_\epsilon X_r(\cdot)\|_{[Y]}
   &\le C Y(1+\log_+(r/Y)),\\
\|H_{r,\epsilon}\|_{[Y]}
   &\le \frac{C Y(1+\log_+(r/Y))}{\log(r+2)}
   \quad(Y\ge r^{7/8}),
\end{aligned}
\tag{37}
```

where $H_{r,\epsilon}$ is the probability of a hit, and $\log_+ t=\max(0,\log t)$.

For the first bound, distinguish a hit at size $r$. Its path consists of alternating independent records followed by a singleton of probability $p$. The total side size must be $r-1$ and the sum of negative shifts must equal the target displacement. Every pointed tree occurs once in this sum, since record probabilities multiply to the probability of the entire specified tree after including the terminal singleton. Given $m$ negative records and $t$ positive records with $m,t\ge1$, we claim

```math
\Pr\Big(\sum Q_i=l,\ S_m=y\Big)
\le C\,a_m(l),\qquad
a_m(l)=m^{-4}\min\big(1,(m^2/l)^{3/2}\big).
\tag{38}
```

To justify the joint estimate, first note that one list has weights $c_i=[z^i]\big(1-T(\rho z)\big)^{-1}$, with $c_i\le C(1+i)^{-3/2}$ and $\sum_i c_i=(1-s)^{-1}$. Indeed for $a$ trees in a list of total size $i\ge1$, some tree has size at least $i/a$. Fixing the other sizes and using (3) bounds the mass by $C a^{5/2} i^{-3/2}s^a$. Sum over $a$. The joint mass of left and right sizes $l_1,l_2$ of a record is $c_{l_1}c_{l_2}$ for $l_1+l_2>0$. In particular $Q$ also has masses bounded by $C(1+i)^{-3/2}$.

A sum of $k\le C_0\sqrt l$ independent such $Q$'s has mass $O(k l^{-3/2})$ at $l\ge1$. Choose a largest variable in $(L/2,L]$, $L=l2^{-a}\ge1$, and fix all the others. The required value costs $O(L^{-3/2})$. For $a\ge1$ the remaining variables must be at most $L$ and total at least $l/2$. This costs at most $\exp(-l/(2L)+Ck/\sqrt L)$ by the truncated moment bound $\mathbb E[e^{Q/L}1_{\{Q\le L\}}]\le1+C/\sqrt L$. Sum over dyadic scales, using $k/\sqrt L\le C_0 2^{a/2}$, then over the $k$ indices.

The size sum in (38) uses both signs with $|t-m|\le1$, and we take $a_m(0)=m^{-4}$. For $l\le m^2$ use (5) on the negative shift sum and, conditional on all negative records, on the positive size sum. For $l>m^2$ there are two possibilities. When the positive size sum is at least $l/2$, its prescribed mass costs at most $C t l^{-3/2}$, while the negative shift constraint costs $C/m^2$.

When the negative size sum is at least $l/2$, choose a largest of the $2m$ negative list sizes, again in $(L/2,L]$ with $L=l2^{-a}\ge1$. Given all other lists the shift equation fixes its size, with coefficient $1$ or $-1$, at cost $C L^{-3/2}$. The other list in that record has weights $c_i$ of bounded total mass. For $a\ge2$ the remaining lists total at least $l/4$, with every remaining record at most $2L$. The same truncated moment bound with cutoff $2L$ gives $C\exp(-l/(4L)+Cm/\sqrt L)$, normalizing the single list by its total mass. Summing and counting the choices gives $O(m l^{-3/2})$. The positive size sum costs another $O(t^{-2})$ by (5). Thus both cases give $O(l^{-3/2}/m)$ as required. Dropping the shift constraint gives the separate bound $C m^2 a_m(l)$ by (5) and the size sum estimate above.

Set $l=r-1$. For $m\le\sqrt l$ sum the smaller of the two bounds $C m l^{-3/2}$ and $C Y l^{-3/2}/m$ over $m$, splitting at $\sqrt{Y}$. For $m>\sqrt l$ use $C Y\sum_{m>\sqrt l} m^{-4}$. There are at most two length choices per $m$, and the cases with no step of one sign cost $O(l^{-3/2})$ for $l\ge1$. Multiplying by $p$ and dividing by the size mass $\Pr(N=r)\asymp r^{-3/2}$ from (3) proves the first bound of (37), with the singleton immediate.

For the second bound choose a uniform distinguished leaf, with its own displacement $d_0$, and write $X^*=X_r(d_0)$. For any target set $I$ of size at most $Y$,

```math
\sum_{y\in I} H_{r,\epsilon}(y)
=r\int_0^1\mathbb E_\epsilon[1_{\{d_0\in I\}}(1-v)^{X^*-1}]\,dv .
```

Read the first $2m$ records **upward** from this leaf, with $m=\lfloor r^{1/4}\rfloor$. It suffices to bound the mixture over the two root signs, at a cost of a factor two for either prescribed sign. Retain words of side size $l\le r/8$. Contracting such a word to a distinguished leaf leaves a uniform pointed shape of size $r-l$. For each remaining pointed shape, exactly one of the original root signs gives the prescribed first upward sign. Relative to independent records with fair first sign, the probability ratio is therefore

```math
\frac{(r-l)t_{r-l}}{r t_r \rho^l}
 =\left(\frac{r}{r-l}\right)^{1/2}(1+O(1/r)).
 \tag{39}
```

Conversely each insertion is unique. By (4) and the lower bound on this ratio the probability of a short path or excess side size is $O(r^{-1/4})$.

At negative steps no side leaf can share the distinguished displacement. At positive steps the target in every side subtree is the sum of the negative shifts already encountered from below. Hence the integrand on retained words is bounded by the record weight $F_m$ of (34) at displacement zero, with parameter $v$ and reflected shifts, times the indicator that the contracted leaf has displacement in a specified translate of $I$. Given the word, the probability of the latter is at most $C Y(1+\log_+(r/Y))/r$ by the first bound in (37), summing the two possible root signs on the remaining shape. The ratio (39) is bounded above. Integrating the independent record expectation costs $O(1/\log(r+2))$ by (33)–(34), since $\log(m^2)\sim\frac12\log r$. The failure contribution $O(r^{3/4})$ is absorbed at $Y\ge r^{7/8}$. This proves (37).

### 8.2. A size-weighted bound at one pair of steps

Throughout this subsection suppose $n/h^{14}\le Y\le n$, and write

```math
D_Y=\frac{Y(1+\log(n/Y))}{h}.
```

For any prescribed sign and any subtree size $r\le n^{1+1/32}$, (37) gives
```math
\|H_{r,\epsilon}\|_{[Y]}
\le C\frac{Y}{h}(1+\log_+(r/Y)).
\tag{40}
```

Indeed $Y\ge r^{7/8}$ for large $n$ in this range. When $r<\sqrt n$ use simply $\|H_{r,\epsilon}\|_{[Y]}\le r\le C Y/h$. Thus for $r\le n$ the bound is $C D_Y$.

For one infinite pair let $q$ be its combined side size, let $A$ be the sum of its two arities, and let $\Delta(y)$ be one minus the weight of the positive side trees for incoming target $y$, including the shift of the negative record if it comes first. Then

```math
\left\|\mathbb E\Delta\right\|_{[Y]}\le C\sqrt Y/h,\qquad
\left\|\mathbb E[\Delta\min(1,q/n)]\right\|_{[Y]}
\le C D_Y/\sqrt n.
\tag{41}
```

The first bound follows from (18), (22) and summation of $C(1+|y|)^{-1/2}/\log(2+|y|)$ over its largest $Y$ values. Averaging translates by an independent negative shift preserves the bound. For the second, condition on arities, indices and side sizes. By a union bound over the positive side trees, (40) bounds the sum of the conditional expected loss on any translated set of $Y$ targets by
$C A (Y/h)(1+\log_+(q/Y))$ for $q\le n^{1+1/32}$. The tail $\Pr(q>n^{1+1/32})$ contributes at most $C Y n^{-(1+1/32)/2}$, which is absorbed in (41). The proof of (4) gives $\mathbb E[A1_{\{q>z\}}]\le C/\sqrt z$ for all $z\ge1$, since the arities have exponential tails. It follows that

```math
\mathbb E[A\min(1,q/n)(1+\log_+(q/Y))]
\le C(1+\log(n/Y))/\sqrt n.
```

For $q\le n$ use the truncated first moment, and for $q>n$ group $q$ in dyadic intervals starting at $n$. These estimates prove (41).

We need a finite-tree counterpart. For $7n/8\le r\le n$, take a uniform tree with $r$ leaves and follow at most two largest-child steps, stopping if a leaf is reached. Let $q^{\rm fin}$ be the total side size exposed in these steps. Then

```math
\left\|\mathbb E_\epsilon\left[1_{\{X_r(\cdot)>0\}}\, q^{\rm fin}/n\right]\right\|_{[Y]}
\le C D_Y/\sqrt n.
\tag{42}
```

To verify this, denote by $J$ the arity at the first root of a uniform tree of size $R$, and by $q_1$ the size outside its largest child, setting both to zero at a leaf. We have uniformly

```math
\mathbb E J\le C,\qquad \mathbb E[J q_1]\le C\sqrt R.
```

For $R\ge2$, condition the Boltzmann tree on size $R$, and fix the arity $j\ge2$. Sum over the $j$ possible largest indices. Given the other sizes, the remaining one must be a particular integer at least $R/j$, with mass at most $C j^{3/2}R^{-3/2}$. Divide by the size probability, at least $c' R^{-3/2}$. For the second expectation also bound the sum of the other sizes on the event by its truncated expectation $Cj\sqrt R$ before conditioning, using their individual cutoffs $R$. Summing the polynomial factors against $p_j$ gives both bounds. Given the first sizes the largest subtree is uniform. Applying the same estimates there gives
$\mathbb E[(1+J+J')q^{\rm fin}]\le C\sqrt r$ with $J'$ the second arity. For instance the cross terms use $\mathbb E[J'\mid\text{first sizes}]\le C$ and $\mathbb E[q_2\mid\text{first sizes}]\le C\sqrt r$ for the second decrement $q_2$.

Conditional on the two successive lists of child sizes, the remaining pieces are independent uniform trees of their sizes and appropriate signs. Any hit in the original tree lies in one of at most $1+J+J'$ such pieces. Its target there is translated by a shift fixed by these sizes. Apply (40) to each piece and the preceding weighted bound to prove (42).

### 8.3. Averaging over the block before a possible loss

Let $a=\lfloor\sqrt n/h^6\rfloor$, $m=\lfloor\sqrt n\rfloor$. For $2a\le j\le m$ put $b=j-a$ and $Y=b^2$, in the range of (40). Conditional on the first $a$ pairs of independent records, the following $b$ pairs have combined size $l$ and shift $s$ with law as in (38). For any family of nonnegative functions $g_l$ with $\sup_l\|g_l\|_{[Y]}\le D'$ and any incoming shift $z$, one has

```math
\mathbb E g_l(z-S_b)\le C D'/Y,\qquad
\mathbb E[\min(1,l/n)g_l(z-S_b)]\le C D'/(b\sqrt n).
\tag{43}
```

Here $S_b$ refers only to the block. For each $l$ the joint masses at individual shifts are bounded by $C a_b(l)$ and their sum is at most $C Y a_b(l)$ by (38). Thus their integral against $g_l(z-\cdot)$ is bounded by $C a_b(l)$ times the sum of its largest $Y$ values, or the supremum of such sums. This follows by putting the maximal allowable mass first at the largest values, and then by finite approximation. Now $\sum_l a_b(l)\le C/b^2$ and
$\sum_l\min(1,l/n)a_b(l)\le C/(b\sqrt n)$ by splitting at $b^2$ and $n$. This proves (43). In particular $g_l$ may depend on the size constraint in the remaining tree.

### 8.4. The random threshold and telescoping losses

Use $F_j,L_j,S_j$ as in Section 7, with starting displacement $d$. For the independent records write
$F_j-F_{j+1}=F_j\Delta_{j+1}(d-S_j)$.
Write $p^*=K_{d,\epsilon}(u)(L_u(D)/L_u(n))^2$. Equations (33)–(34) give $\mathbb E F_a\asymp\mathbb E F_m\asymp p^*\ge c' h^{-2}$.

Choose a threshold $T_0$ uniformly on the real interval $[cn/16,cn/8]$, independently. Retain successive pairs in the finite tree while the total side size stays at most $T_0$. Denote by $G_j$ the event that at least $j$ pairs are retained. Every retained word has the ratio $R(l)=t_{n-l}/(t_n\rho^l)=1+O((1+l)/n)$ from (35), and none of its negative side trees can hit. The probability of $G_{2a}^c$ is $O_c(h^{-6})$ by (4), (35). Also
```math
\mathbb E_\epsilon[F_{2a}1_{G_{2a}}]=\mathbb E F_{2a}+O_c(h^{-6})
```
since the independent expectation of $\min(1,L_{2a}/n)$ is $O(a/\sqrt n)$ by (4).

On $G_{2a}$ start with weight $F_{2a}$ and subtract the successive losses $F_j-F_{j+1}$ for $2a\le j<m$ whenever $G_{j+1}$ holds. On $G_j\setminus G_{j+1}$ the remaining loss is exactly $F_j$ times one minus the weight of the entire residual tree after $j$ pairs. On $G_m$ there is the analogous residual loss at $m$. This accounts for the full weight, since every retained pair has no negative side hit and weights multiply over the pieces.

After averaging over $T_0$, the difference of each retained increment expectation from its unrestricted independent value is bounded by

```math
C_c\mathbb E\left[F_j\Delta_{j+1}(d-S_j)
\left(\frac1n+\min(1,L_j/n)+\min(1,q_{j+1}/n)\right)\right],
\tag{44}
```

where $q_{j+1}=L_{j+1}-L_j$. Indeed the multiplier on the independent increment for a specified word of size $l$ is $R(l)\Pr(T_0\ge l)$ on $l\le cn/8$ and zero beyond. Its difference from one is at most $C_c(1/n+\min(1,l/n))$. The $1/n$ terms sum to $O(1/n)$ by telescoping.

For the other two terms replace $F_j$ by $F_a$ from above and condition on the first $a$ pairs. In the $L_j$ term bound $\min(1,L_j/n)$ by $\min(1,L_a/n)+\min(1,l/n)$ for the intervening size $l$. Apply (43) with $D'=C b/h$ by the first part of (41). This gives a bound for the $L_j$ term of
```math
C\left(\frac{a}{\sqrt n}\frac1{b h}
       +\frac{p^*}{\sqrt n\,h}\right).
```

For the $q_{j+1}$ term use the second bound of (41) and the first bound of (43). The result is at most
```math
C p^*\,\frac{1+\log(n/b^2)}{\sqrt n\,h}.
```

For a finite exit after $j$ pairs, $r=n-L_j\ge7n/8$. Reveal the first two largest-child steps of the remaining tree, taking the total side size $q^{\rm fin}$ as in (42). For fixed prefix and remaining tree the threshold condition for exit is
$L_j\le T_0<L_j+q^{\rm fin}$.
If the path ends in fewer than two steps then $L_j+q^{\rm fin}=n-1$ and this formula still holds for large $n$. The unconditional probability over the threshold of this interval is at most $C_c q^{\rm fin}/n$. In particular we do not condition the threshold on survival to $j$. Use (35) from above on the prefix, bound the additional loss by the indicator of a residual hit at $d-S_j$, and drop all prefix weights beyond $F_a$. The residual function for each possible $l$ is bounded in $\|\cdot\|_{[Y]}$ by $C D_Y/\sqrt n$ by (42), taking the function zero for inadmissible sizes. The first bound of (43) therefore gives the same upper bound
$C_c p^*(1+\log(n/b^2))/(\sqrt n\,h)$ for the exit term. For the final residual loss on $G_m$, use (40) with $Y=(m-a)^2\asymp n$ instead of (42), obtaining $O_c(p^*/h)$.

The sum of $1+\log(n/b^2)$ for $1\le b\le m$ is $O(\sqrt n)$ by integration. The sum of $1/b$ for $a\le b\le m$ is $O(1+\log h)$. Thus the errors above total $O_c(p^*/h)$, including the initial error $O_c(h^{-6})$. The unrestricted increments telescope, giving

```math
\mathbb E_\epsilon(1-u)^{X_n(d)}=\mathbb E F_m+O_c(p^*/h).
\tag{45}
```

To finish, for either $k=m$ or $k=m+1$, compare $P_k$ with $B(n)$ directly. The probability of a first killing before trial $k$ outside $[-n,n]$ is at most
```math
\sup_{|y|>n} V(y)\sum_{i<k}P_i
\le \frac{C k P_k}{\sqrt n\,h}.
```
In fact $\sum_{i<k}P_i\le C k P_k$ by (33), using $P_i\le1$ below $\sqrt k$ and $P_i\le C P_k$ above. The probability of a first killing at or after trial $k$ inside $[-n,n]$ is at most
```math
C P_{\lfloor k/2\rfloor}
\sum_{i\ge k}i^{-2} \sum_{|y|\le n}V(y)
\le C P_k\,\frac{\sqrt n}{k h}.
```
Here we kept survival through the first $\lfloor k/2\rfloor$ trials, applied (5) to the later walk and used (21)–(22). The two estimates give $P_k=B(n)(1+O(1/h))$. Equations (34) and (45) prove (36). $\square$

## 9. The first logarithmic correction

### 9.1. The difference between convolution and truncation

Work first with $0<u\le1$. For $r,y\ge1$ set
```math
D_r(y)=\frac{G(r-y)+G(r+y)}{G(r)}-2\,1_{\{y\le r\}}.
```

Then
```math
\sum_{y\ge1}\frac{D_r(y)}{y}
=I+O(r^{-1/4}).
\tag{46}
```

Indeed the term $y=r$ is $O(r^{-1/2})$. For the other terms replace the two ratios by $|1-y/r|^{-1/2}$ and $(1+y/r)^{-1/2}$. By (6) the error of each ratio with argument $l=|r-y|$ or $r+y$ is at most $C(\sqrt r/l+1/\sqrt l)$. After division by $y$ their sum over $y\ne r$ is $O(r^{-1/2}\log(2r))$, by splitting at $r/2$ and $2r$. The resulting Riemann sum with mesh $1/r$ tends to

```math
\int_0^\infty
\frac{|1-t|^{-1/2}+(1+t)^{-1/2}-2\,1_{\{t<1\}}}{t}\,dt.
```

The Riemann error is $O(r^{-1/2})$. The part within distance $2/r$ of $1$ has this bound for both the integral and the sum omitting $1$. Elsewhere the mesh times the integral of the absolute derivative is $O(r^{-1/2})$, since the integrand is smooth at zero after filling in its limit, the derivative is $O(|t-1|^{-3/2})$ near $1$, and the derivative is integrable at infinity. To evaluate the integral, give one subtraction to each term below $1$. The $|1-t|$ term gives $2\log2$ on $(0,1)$ by $x=\sqrt{1-t}$ and $\pi$ on $(1,\infty)$ by $x=\sqrt{t-1}$. For the other term the substitution $x=\sqrt{1+t}$ gives $-2\log((1+\sqrt2)/2)$ followed by $2\log(1+\sqrt2)$. This proves (46).

The more precise version of (19) is
```math
\frac{h_\pm(r)}{G(r)}
=A(r)-\frac{\kappa I}{2}A(r)^2+
O\big(a(r)^2(a(r)+r^{-1/4})\big).
\tag{47}
```

For the plus sign, (14) and evenness give exactly
$h_+(r)/G(r)=A(r)-\sum_{y\ge1} D_r(y)W(y)$.
For $y\ge1$, (13), (18)–(19) give
```math
W(y)=\frac{\kappa}{2y}A(y)^2+
 O\left(\frac{a(y)^3}{y}+\frac{a(y)^2}{y^{3/2}}\right),
```
using bounded constants at $y=1$. Furthermore, summing (18) between the two radii yields
```math
|A(y)^2-A(r)^2|
\le C\, a(\min(y,r))^3(1+|\log(y/r)|).
```

We detail the weighted error in replacing $W(y)$ by $\kappa A(r)^2/(2y)$. On $r/2<y\le2r$ one has $\sum |D_r(y)|\le Cr$ by (6), while on $y>2r$ one has $|D_r(y)|\le C\sqrt{r/y}$. Together these ranges cost $O(a(r)^3+a(r)^2r^{-1/2})$. On $y\le r/2$ use (8), (11). After dividing by $C a(r)^3$, the cubic and variation errors are bounded by
```math
\sum_{y\le r/2}
 \big((y/r)^2+r^{-1/2}\big)
 \frac{(r/y)^{3/8}(1+\log(r/y))}{y}=O(1).
```
Here the first term is bounded by dyadic summation and the second is $O(r^{-1/8}(1+\log r))$. The remaining error after dividing by $C a(r)^2$ is at most
```math
\sum_{y\le r/2}\big((y/r)^2+r^{-1/2}\big)
  (r/y)^{1/4}y^{-3/2}=O(r^{-1/4}).
```
This proves (47) by (46). The minus sign follows since $W(r)/G(r)=O(a(r)^2 r^{-1/2})$ off zero.

### 9.2. Refining both spatial sums

Since $A(r)\asymp a(r)$, squaring (47) in $2W(r)$ and using (13), (6) gives
```math
\frac1{A(r)}-\frac1{A(r-1)}
=\frac{\kappa}{r}
  \left(1-\kappa I A(r)+O(a(r)^2+r^{-1/4})\right).
```
In this division, $A(r-1)/A(r)=1+O(a(r)/r)$ as in Section 4. The error after replacing $A(r)$ in the linear correction by $a(r)$ is absolutely summable by (20) and the tail estimate following (29). Integration of $\kappa a(t)/t$ now gives
```math
\frac{1}{A(R)}=\frac1\eta+\kappa\log R
-\kappa I \log L_u(R)+O(1)
\tag{48}
```
uniformly, since $\sum a(r)^2(1+\log L_u(r))/r$ is uniformly bounded for $r\ge2$. More precisely, the bounded remainder in (48) tends to a limit $\mathfrak d(u)$ with tail $O(a(R)(1+\log L_u(R))+R^{-1/4})$ by the same summation and the integral comparison. Inverting (48) gives
```math
A(R)=a(R)
\left(1+\kappa I a(R)\log L_u(R)+O(a(R))\right).
\tag{49}
```
The quadratic inversion error is absorbed since $a(R)(1+\log L_u(R))^2$ is bounded uniformly.

It remains to propagate (49) through the second spatial sum. We have
```math
B(R)=C_d(u)L_u(D)^2\left(\frac{A(R)}{\eta}\right)^2
 \big(1+O(a(R))\big)\qquad(R\ge D).
\tag{50}
```
In fact for $r>8D$, use $V(r)=bG(r)(A(r)+O(a(r)^2))$ from (19) and (13) in the first line of (28). The estimate of $U$ immediately before (28) gives
```math
\log\frac{B(r-1)}{B(r)}
=\frac{2\kappa A(r)}{r}
+O\left(\frac{a(r)^2+a(r)(D/r)^{1/4}}{r}\right).
```
Twice the log decrement for $A$ has the same main term and satisfies the same error estimate by Section 4. Their difference summed beyond $R\ge8D$ is $O(a(R))$. The limiting value of $B(R)/A(R)^2$ for fixed $d,u>0$ is $C_d(u)L_u(D)^2/\eta^2$ by (20), (31). The uniform tail bound proves (50) there. For $D\le R\le8D$, the total change of $\log B$ up to $8D$ is $O(a(D))$ by (24), (26) and the lower bound on $B(8D)$. For $\log A$ the same follows from (18) and (16). Since $a(D)\asymp a(8D)$ this proves (50) throughout.

Apply (36), (49)–(50), using $\kappa a(n)=u/(\pi L_u(n))$ and $a(n)\le C/\log n$. This gives (1) for $u>0$ and it holds directly for $u=0$. Taking $u=1,d=0$, averaging the two signs and expanding $L_1(n)$ proves (2). $\square$
