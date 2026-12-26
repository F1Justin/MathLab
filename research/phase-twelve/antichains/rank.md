# Rank limits for maximal antichains

Use the notation of [Theorem 1 and Lemma 2](proof.md). For $1\le K\le n$, let $L_{n,K}$ minimize the Lubell weight among antichains maximal in the **whole** Boolean lattice with every member of size at most $K$. We address [HPW, Section 6, questions 3 and 4](https://arxiv.org/pdf/2612.22488v1#page=21).

[The trureturing registration of 15 December 2026](https://github.com/the-omega-institute/trureturing/issues/44573) already reports existence of the fixed-rank limit and its iterated exponential rate $1/2$, using a reserve of $K$ vertices and independent middle-layer sampling. Section 1 gives a one-vertex completion, explicit approximation from both sides and a smaller prefactor. Sections 2–4 concern caps depending on $n$.

## 1. A finite formula for the fixed-rank limit

For $m\ge K\ge2$, let $t(m,K)$ minimize

```math
\sum_{j=1}^K\frac{|\mathcal H\cap\binom{[m]}j|}{\binom mj}
 \quad\text{subject to}\quad
 \sum_{\varnothing\ne E\subseteq X}{\bf1}_{E\in\mathcal H}\ge1
 \quad\text{for all }X\in\binom{[m]}K.                  \tag{7}
```

Here $\mathcal H$ ranges over families of nonempty sets of size at most $K$. In particular (7) is a finite zero-one optimization, with neither a maximality nor an antichain constraint. By complementation **of the edge family within each layer**, this is the complement problem to the nonuniform Turán problem for the hypergraph of all nonempty subsets of a $K$-set. The Lubell-density framework for nonuniform Turán problems is due to Johnston and Lu [JL].

**Theorem 3.** For every $K\ge2$, define $c_K=\sup_{m\ge K}t(m,K)$. Then

```math
\begin{aligned}
 t(m,K)&\le c_K\le t(m,K)+1/m                 &&(m\ge K),\\
 c_K-1/n&\le L_{n,K}\le c_K+K/n               &&(n>K).
 \end{aligned} \tag{8}
```

Thus $L_{n,K}\to c_K$ for fixed $K$, with the limiting constant determined to any prescribed additive precision by a finite instance of (7). Moreover, for $B_K=\binom K{\lfloor K/2\rfloor}$,

```math
\frac1{B_K}\le c_K\le\frac{K-1}{2^{K-1}-1},
 \qquad \lim_{K\to\infty}c_K^{1/K}=\frac12.              \tag{9}
```

**Proof.** Restrict a covering family on $[n]$ to a uniformly random $m$-subset, $K\le m\le n$, retaining edges contained in the subset. Every $K$-set in the restriction remains covered. Expected density on each layer stays unchanged, proving $t(m,K)\le t(n,K)$. Taking all singletons gives $t(n,K)\le1$.

In the other direction, independently label each point of $[n]$ uniformly from $[m]$. Include all equal-label pairs. Also include each set with distinct labels whose label set is an edge of an optimal family on $[m]$. Any $K$-set either contains an equal-label pair or has $K$ distinct labels, so is covered. The expected extra cost of the pairs is $1/m$. A fixed $j$-set, conditional on having distinct labels, has a uniform $j$-set of labels. Thus the remaining expected cost is at most $t(m,K)$. This proves the first line of (8) by taking $n$ arbitrarily large.

Any eligible maximal antichain without the empty set covers each $K$-set by a subset, since all its members have size at most $K$. The family $\{\varnothing\}$ has cost 1. Hence $L_{n,K}\ge t(n,K)$, proving the lower bound.

For the upper bound, start with an optimal cover on $[n-1]$ and retain only its inclusion-minimal edges $\mathcal P$. Let $\mathcal I$ be the inclusion-maximal subsets containing no edge. Every $I\in\mathcal I$ has size at most $K-1$. Adjoin a single new point $n$ and use

```math
\mathcal P\ \cup\ \{I\cup\{n\}:I\in\mathcal I\}.         \tag{10}
```

The new members are incomparable with the old ones because of the extra point and independence. Any set either contains an old edge or, after deleting $n$ if present, extends to some $I\in\mathcal I$. Thus (10) is maximal and satisfies the cap. Old edges cost no more than before. The new cost is

```math
\sum_{I\in\mathcal I}\frac{|I|+1}{n}\binom{n-1}{|I|}^{-1}
 \le\frac Kn.
```

Indeed $\mathcal I$ is an antichain, so a random full chain on $[n-1]$ meets it at most once, and each $I$ lies on such a chain with probability $\binom{n-1}{|I|}^{-1}$. This proves (8).

For (9), a uniform $K$-set contains an expected $\binom Kj$ times the density of the $j$-edges. The sum of these expectations is at least 1 and all multipliers are at most $B_K$.

Conversely assign to each point an independent uniform **nonzero** vector of $\mathbb F_2^{K-1}$. Select the minimally dependent sets of columns. Every $K$ columns are dependent, and every selected set has size between 2 and $K$. For a fixed $(j+1)$-set to be selected, its first $j$ columns must be independent and its last must be their sum. This is sufficient too. Under independence their sum is nonzero. Thus the expected weight, and hence an upper bound for $c_K$, is

```math
\frac1{2^{K-1}-1}\sum_{j=1}^{K-1}
 \prod_{h=0}^{j-1}\frac{2^{K-1}-2^h}{2^{K-1}-1}
 \le\frac{K-1}{2^{K-1}-1}.
```

Now $2^K/(K+1)\le B_K\le2^K$, giving the limit. $\square$

By the usual central binomial estimate the multiplicative gap in (9) is $O(\sqrt K)$. For comparison, choosing each $\lfloor K/2\rfloor$-set independently with probability $p=\ln(B_K)/B_K$ and adding the uncovered $K$-sets costs $p+(1-p)^{B_K}\le(1+\ln B_K)/B_K$, a gap of order $K$. Further bounds specific to rank four are in [rank4.md](rank4.md).

## 2. Several independent binary span tests

For $1\le r_1\le\cdots\le r_t\le K$, choose independent random matrices as in Theorem 1, one of dimension $r_i$ for each $i$. Make $X\subseteq[n]$ positive if it passes **at least one** of the $t$ span tests. Write $\mathcal P$ for the minimal positive sets, and $\mathcal N_K$ for the inclusion-maximal negative sets among sets of size at most $K$.

**Lemma 4.** Applying the deletion in (2) to $\mathcal P,\mathcal N_K$ yields a maximal antichain in $2^{[n]}$ of rank at most $K$. For a fixed $j$-set $S$, put

```math
A_j=\sum_{i=1}^t(j-r_i+1)_+,
 \qquad
 Q_j=1-\prod_{i=1}^t(1-2^{-\max(1,r_i-j)}),
 \quad a_+=\max(a,0).
```

Then

```math
\begin{aligned}
 \mathbb E L(\mathcal P)&\le\sum_{i=1}^t r_i2^{-r_i},\\
 \Pr(S\in\mathcal N_K)&\le
 \begin{cases}
 2^{-A_j}Q_j^{n-j},&j<K,\\
 2^{-A_K},&j=K .
 \end{cases}
 \end{aligned}                                        \tag{11}
```

**Proof.** A minimal positive set is minimal for any test that it passes. Hence its size is at most $K$ and (4) gives the first bound by summation. The proof of Lemma 2 applies within ranks at most $K$. Every $K$-set therefore contains a surviving member, so every larger set does too.

In test $i$, a negative $S$ is contained in at least one zero set $Z_\lambda$, by separation as in Section 2 of the main proof. Each of the $2^{r_i-1}$ possible functionals vanishes on these $j$ columns with probability $2^{-j}$. The probability of being negative is thus at most $\min(1,2^{r_i-1-j})$. Independence of the tests bounds the probability of failing all of them by $2^{-A_j}$. This proves the cap case.

For $j<K$, reveal only the columns of $S$ in each test. If all tests fail, their respective column spans $W_i$ have dimensions at most $\min(j,r_i-1)$. Adding a point $x\notin S$ passes test $i$ precisely if its column belongs to $y_i+W_i$, since the target $y_i$ was outside $W_i$ and the only nonzero scalar is 1. Its conditional probability is at most $2^{-\max(1,r_i-j)}$. The new columns in different tests are independent. The conditional probability that adding $x$ passes any test is consequently at most $Q_j$. These events for different outside points are conditionally independent. All $n-j$ must occur for maximality. Multiplication by the prior bound on failing all tests proves (11). $\square$

**Theorem 5.** Whenever $K=K(n)\to\infty$ and $K=o(n)$,

```math
L_{n,K}=2^{-K+o(K)}.
```

**Proof.** The lower bound $1/B_K$ from (9) holds already for $L_{n,K}$. For the upper bound, for sufficiently large $n$ choose

```math
t=\min\left(K,\left\lfloor\log_2\frac{n-K}{K}\right\rfloor\right),
 \qquad r_i=r=\lfloor tK/(t+1)\rfloor.
```

Then $t\to\infty$, $r=K-o(K)$, and $Q_j\le1-2^{-t}$. For $j<K$, (11) is at most $\exp(-(n-K)2^{-t})\le e^{-K}$. At $j=K$, $A_K=t(K-r+1)\ge r$. Summing rank contributions bounds the expected weight by

```math
(tr+1)2^{-r}+K e^{-K}=2^{-K+o(K)},
```

since $tr\le K^2$. At least one outcome achieves the bound. $\square$

## 3. The middle-layer cap

**Theorem 6.** For $K=\lfloor n/2\rfloor$,

```math
L_{n,K}\le 2^{-(8/25)n+O(\log n)}.
```

This improves the upper base in [HPW, Corollary 5.5]. Their lower exponent $\beta_*$ is the unique solution in $(0,1/2)$ of
$\beta_*=(1-\beta_*)H_2((1/2-\beta_*)/(1-\beta_*))$, with $H_2$ the binary entropy. The interval between $8/25$ and $\beta_*$ remains.

**Proof.** Use three tests with $r_i=\lfloor a_i n\rfloor$, where

```math
(a_1,a_2,a_3)=(64,78,93)/200.
```

Take $n$ large enough that the ranks are distinct and positive. The first line of (11) costs $O(n)2^{-8n/25}$. At rank $K$, $A_K=(65/200)n+O(1)$. Below the cap put $u=\lceil\log_2 n\rceil$, and let $s$ count the indices with $r_i\le j+u$.

If $s=0$ then $Q_j\le3/n$, and $n-j\ge n/2$ makes the contribution smaller than $2^{-n}$ for all large $n$. Otherwise $Q_j\le1-2^{-s}+3/n$. Indeed, the first $s$ tests each have conditional pass probability at most $1/2$, while each remaining test has conditional pass probability at most $1/n$. For $b_s=-\log_2(1-2^{-s})$ this implies $Q_j^{n-j}\le e^6 2^{-b_s(n-j)}$, using $1-2^{-s}\ge1/2$. The exponent in (11) is therefore bounded below, up to an additive constant, by

```math
\sum_{i=1}^s(j-r_i)+b_s(n-j).
```

This affine expression has slope $s-b_s\ge0$, so evaluating at $j=r_s-u$ gives at least

```math
n\left[\sum_{i=1}^s(a_s-a_i)+b_s(1-a_s)\right]-O(\log n).
```

The bracket for $s=1$ is $136/200$. For $s=2$ it is $(14+122b_2)/200$, and for $s=3$ it is $(44+107b_3)/200$. Both exceed $64/200$. Exact checks are $b_2>7/17$, from $4^{17}>2^7 3^{17}$, and $b_3>3/16$, from $8^{16}>2^3 7^{16}$. In particular $122\cdot7>50\cdot17$ and $107\cdot3>20\cdot16$. Summing over $O(n)$ ranks and taking a realization of at most average weight proves the theorem. $\square$

## 4. Exact optimization of the independent-test expectation

The preceding choice of three tests does not exhaust (11). There is a limiting exponent for this construction, with a converse even if arbitrarily many tests are allowed.

For each $n$, take $K=\lfloor n/2\rfloor$ and let $W_n$ be the infimum of the **expected** Lubell weight after the deletion in Lemma 4, over all positive finite numbers of independent tests and all lists of dimensions in $[1,K]$. Use the target and column law of Theorem 1 in every test. Put

```math
b_s=-\log_2(1-2^{-s}),\quad
 R_1=1,\quad
 R_t=\prod_{s=2}^t\frac{(s-1)(s-b_s)}{s(s-1-b_s)},\qquad
 \eta_t=\frac12-\frac1{4R_t}.
```

**Theorem 7.** With $R_\infty=\lim_t R_t$ and $\eta=\tfrac12-1/(4R_\infty)$,

```math
\frac8{25}<\eta<\frac13,\qquad
 2^{-\eta n-O(\log n)}\le W_n\le 2^{-\eta n+O((\log n)^2)}.
                                                        \tag{12}
```

In particular $L_{n,K}\le 2^{-\eta n+O((\log n)^2)}$. The lower bound in (12) concerns the expectation for this sampling law. It gives no lower bound on the weight of the best individual matrix realization.

**Proof, the product.** Each factor is $1+b_s/[s(s-1-b_s)]$. For $s\ge3$, $b_s<2^{1-s}$ follows by integrating $1/(1-u)$ and using $\ln 2\ge2/3$. The logarithm of the product after $t$ is $O(2^{-t}/t^2)$ for $t\ge2$. Also $b_2<5/12$ since $4^{12}<2^5 3^{12}$, and hence $R_2<19/14$. The logarithm of the product from 3 onward is less than
$\tfrac4{21}\sum_{s\ge3}2^{1-s}=2/21$, so $R_\infty<(19/14)(21/19)=3/2$, using $e^x\le1/(1-x)$ for $0\le x<1$. The inequalities $b_2>7/17,\ b_3>3/16$ of Theorem 6 give $R_3>(27/20)(30/29)>25/18$. These prove the asserted strict bounds on $\eta$.

**Achievability.** For a list of $t\ge2$ tests let $E=\eta_t$. Choose real dimension fractions $a_i=1-d_i$ as follows, writing $S_s=\sum_{i=1}^s d_i$:

```math
d_1=1-E,\qquad d_s=\frac{S_{s-1}-E}{s-1-b_s}\quad(2\le s\le t).
```

Then

```math
S_s-E=s(1-2E)R_s,\qquad S_t-E=t/2.
```

The sequence $d_s$ is decreasing. Indeed $d_2\le d_1$ follows from $E\ge\eta_2=1/(4-2b_2)\ge b_2/(1+b_2)$, since $b_2<1/2$. For $s\ge2$, $d_{s+1}/d_s=(s-b_s)/(s-b_{s+1})<1$. Also $d_t=t/[2(t-b_t)]>1/2$. Consequently $E=a_1\le\cdots\le a_t<1/2$. By construction,

```math
\sum_{i=1}^t(1/2-a_i)=E,\qquad
 \sum_{i=1}^s(a_s-a_i)+b_s(1-a_s)\ge E\quad(1\le s\le t), \tag{13}
```

with equality for $s\ge2$. For $s=1$ the left side is $1-E$.

Take $t=\lceil\log_2 n\rceil$, $r_i=\lfloor n a_i\rfloor$ and $u=\lceil\log_2(nt)\rceil$. The proof of Theorem 6 still applies when some rounded dimensions coincide. With $s=\#\{i:r_i\le j+u\}$, the inactive tests contribute at most $1/n$ to $Q_j$ by the union bound. The resulting exponent at $j<K$ with $s\ge1$ is at least

```math
\sum_{i\le s}(j-r_i)+b_s(n-j)-O(1)
 \ \ge\ nE-O(t(u+1))
```

by evaluating at $j=r_s-u$ and using (13). For $s=0$ use $Q_j\le1/n$. The cap term has $A_K\ge nE-O(t)$, and the positive term is at most $2nt\,2^{-nE}$. Summing and using $n(\eta-\eta_t)=O(1)$ proves the upper bound of (12).

**Converse.** Take an arbitrary nondecreasing list $r_1,\ldots,r_p$, with no bound on $p$. Write $w$ for its expected weight. A fixed singleton passes the first test with probability $2^{-r_1}$ and if positive is always retained. Thus $w\ge2^{-r_1}$. For $0\le j\le K$, put

```math
T(j)=\sum_{i=1}^p \min(1,2^{j-r_i}),\qquad
 D(j)=\sum_{i=1}^p (j-r_i)_+ .
```

For a given $j$-set $X$ with $j\ge1$, impose the following conditions on its columns, independently in each test.

* If $r_i\le j$, require that the columns span a hyperplane avoiding the target. The probability is at least $c\,2^{r_i-1-j}$ for an absolute $c>0$. Indeed, there are $2^{r_i-1}$ choices of hyperplane. Their spanning events are disjoint, and after restricting the columns to any one of them the probability of spanning it is $\prod_{h=0}^{r_i-2}(1-2^{h-j})\ge c$. This formula follows by exposing the rows of the coordinate matrix successively. The infinite product $\prod_{v\ge1}(1-2^{-v})$ is positive by convergence of the logarithmic sum.
* If $r_i>j$, require that the columns be independent modulo the line through the target. This has probability $\prod_{h=0}^{j-1}(1-2^{h+1-r_i})\ge\exp(-4\cdot2^{j-r_i})$, by $\ln(1-z)\ge-2z$ on $[0,1/2]$.

The joint event has probability at least $2^{-D(j)-O(T(j))}$ and makes $X$ negative. At the cap this suffices for retention. Below the cap require that for each outside point $z$, $X\cup\{z\}$ contain a **proper** positive subset. This makes $X$ maximal negative and also prevents deletion. Indeed, any positive set properly containing $X$ then already contains a smaller positive set.

Conditionally on the exposed columns, the first type of test supplies such a proper subset with probability $1/2$, since a passing set contains a minimal positive of size at most $r_i\le j$. The second type supplies one with probability at least $2^{j-r_i}(1-2^{-j})$. Of the $2^j$ column choices in the passing coset, just one uses all $j$ original columns in the unique representation. The tests are independent and the outside points use independent fresh columns. Hence, if $j<K$ and $s\ge1$ tests have $r_i\le j$, the conditional probability of retention is at least

```math
(1-2^{-s})^{n-j},
 \qquad\text{and in all cases below the cap it is at least}\qquad
 (1-e^{-T(j)/2})^{n-j}.                               \tag{14}
```

Let $M=4\ln n$. If $T(0)\ge M$, the singleton probability is at least $1-e^{-M}$ and the desired lower bound follows. Otherwise let $\ell$ be the first positive $j\le K$ with $T(j)\ge M$, or $K$ if there is no such $j$. Then $T(\ell)\le2M$, since it at most doubles at each step. The joint event at $\ell$ and the last bound of (14) when $\ell<K$ give

```math
w\ge 2^{-D(\ell)-O(\log n)}.
```

All these probabilities lower bound the expected Lubell weight because every set within a layer has the same law. Write $t=\#\{i:r_i<\ell\}$. If $t=0$ we are done. Otherwise put $a_i=r_i/n$ for $i\le t$. We have $D(\ell)\le n\sum_{i\le t}(1/2-a_i)$. At each $j=r_s<\ell$, $D(j)=n\sum_{i\le s}(a_s-a_i)$, including ties. The first bound of (14) applies with at least $s$ tests. All losses here are at most $C_0\log_2 n$ in the exponent for one absolute $C_0$, independently of the number of tests. Thus for $E=(-\log_2 w-C_0\log_2 n)/n$,

```math
E\le a_1,\quad E\le\sum_{i\le t}(1/2-a_i),\quad
 E\le\sum_{i\le s}(a_s-a_i)+b_s(1-a_s)\quad(2\le s\le t).
```

Set $d_i=1-a_i,\ S_s=\sum_{i\le s}d_i$. Then $S_1-E\le1-2E$ and

```math
(s-1-b_s)d_s\le S_{s-1}-E,\quad
 S_s-E\le\frac{s-b_s}{s-1-b_s}(S_{s-1}-E).
```

Consequently $t/2\le S_t-E\le t(1-2E)R_t$, or $E\le\eta_t\le\eta$. The lower bound follows uniformly over the lists, proving (12). $\square$

## 5. A near-central lower bound for mixed edge sizes

The next result improves the first bound in (9) by a factor tending to two. The argument adapts the clique extension method of de Caen [dC]. One cannot simply use the uniform theorem at a single rank, since no rank of the cover need cover all $K$-sets by itself.

**Theorem 8.** Uniformly for $n\ge2K$, as $K\to\infty$,

```math
B_{K-1}\,t(n,K)\ \ge\
 1-O\!\left(\frac1K+\frac{\log K}{n-K}\right).
                                                        \tag{15}
```

In particular,

```math
c_K\ \ge\ \frac{1-O(1/K)}{B_{K-1}}
       =\frac{2-O(1/K)}{B_K}.
```

There is also a concentration conclusion. Suppose that a cover in (7) has edge densities $q_j$, total cost $w=\sum_j q_j$ and $B_{K-1}w\le1+\epsilon$, where $0\le\epsilon\le1/10$. Then

```math
\frac1w\sum_{j=1}^K q_j
   \min\!\left(1,\frac{(j-(K+1)/2)^2}{K}\right)
 =O\!\left(\epsilon+\frac1K+\frac{\log K}{n-K}\right).
                                                        \tag{16}
```

**Proof.** Call a set independent if it contains no edge, and let $p_i$ be the probability that a uniform $i$-set is independent. Put

```math
h_i=1-\frac{p_i}{p_{i-1}},\qquad
 m_i=\sum_j\binom{i-1}{j-1}q_j,\qquad e_i=h_i-m_i,
```

using $h_i$ only when $p_{i-1}>0$. Thus $h_i$ is the conditional probability that the next point destroys independence. Counting edges and edges through the new point gives

```math
p_i\ge1-B_iw,\qquad h_i\le m_i/p_{i-1}.                \tag{17}
```

For an independent uniform $t$-set followed by a random new point, if independence fails, designate one witnessing edge, by any fixed rule. Let $u_j$ be the conditional probability of designating an edge of size $j$, with the conditioning only on the original $t$-set being independent. Then

```math
\sum_j u_j=h_{t+1},\qquad p_t u_j\le \binom{t}{j-1}q_j=:l_j.
```

The following inequality keeps track of the sizes of the designated edges:

```math
\sum_j (t+1-j)u_j\le t\,\rho_t h_t,
 \qquad \rho_t=\frac{n-t+1}{n-t}.                      \tag{18}
```

To prove it, start with a uniform $(t-1)$-set $A$ and sample two distinct new points $x,z$ uniformly in order. Count the event that $A+x$ is independent but $A+z$ is not. Conditional on $A+x$ and $z$, the omitted point $x$ is uniform in the $t$-set $A+x$. When an edge of size $j$ was designated in $A+x+z$, exactly $t+1-j$ choices keep that edge after omitting $x$. The event therefore has probability at least $p_t\sum_j(t+1-j)u_j/t$. On the other hand, conditional on an independent $A$ with fraction $v$ of its extensions independent, this probability is $\rho_t v(1-v)$. Averaging by concavity gives an upper bound $p_{t-1}\rho_t(p_t/p_{t-1})h_t$. This proves (18).

The model quantities satisfy $\sum_j(t+1-j)l_j=t m_t$ exactly. For any real $r<t+1$, subtraction of this identity in (18) gives

```math
e_{t+1}\le
 \frac{t\rho_t}{t+1-r}e_t+
 \frac{t(\rho_t-1)m_t+
 \sum_j(r-j)_+l_j+(p_t^{-1}-1)\sum_j(j-r)_+l_j}{t+1-r}.
                                                        \tag{19}
```

Indeed $u_j-l_j\in[-l_j,(p_t^{-1}-1)l_j]$. The freedom to move $r$ below the middle rank as $t$ decreases will make the total error small.

Write

```math
L=\lceil\log_2 K\rceil,\quad T=K-L,\quad
 z=(K+1)/2,\quad M=B_{K-1}w,\quad D=M-m_K,\quad X=1+KD.
```

Assume $M\le11/10$, as we may throughout. Then $D\ge0$. For $T\le t<K$, write $a=K-t$. We use the bounds

```math
\sum_j l_j=O(2^{-a}),\qquad
 \sum_j (j-z)^2 l_j=O(2^{-a}X).                        \tag{20}
```

Here and below constants are absolute. The first follows from
$B_t/B_{K-1}=2^{1-a}(1+O(L/K))$, obtained by multiplying consecutive ratios. To verify the second, put $d=|j-z|$ and $\delta_j=1-\binom{K-1}{j-1}/B_{K-1}$. We claim

```math
\delta_j\ge c\min(1,(d-1)_+^2/K),\qquad
 d^2\binom t{j-1}/B_t\le C(1+K\delta_j)                \tag{21}
```

for constants $c,C>0$. In a row of length parameter $b$, reflect an index to $\lfloor b/2\rfloor-h$. The ratio to the central coefficient is the product of $(\lfloor b/2\rfloor-i)/(\lceil b/2\rceil+i+1)$ over $0\le i<h$. Each factor is at most $\exp(-(2i+1)/(b+1))$, giving $\exp(-h^2/(b+1))$ for the product. This proves the first assertion, which implies the second for $d\le\sqrt K$. For $d>\sqrt K$ the index in row $t$ is at least $d/2$ steps from a central coefficient for all large $K$, unless outside the row where the coefficient is zero. Thus $d^2\binom t{j-1}/B_t=O(K)$, as needed. Now sum the second inequality against $q_j B_t$, using $B_{K-1}\sum_j\delta_j q_j=D$, to prove (20).

Take $r=z-Aa^2$ in (19), for a fixed absolute $A\ge1$ to be chosen. By (20) and Cauchy–Schwarz,

```math
\sum_j(r-j)_+l_j=O\!\left(2^{-a}\frac{X}{Aa^2}\right),
 \qquad
 \sum_j(j-r)_+l_j=O\!\left(2^{-a}(\sqrt X+Aa^2)\right). \tag{22}
```

For the first inequality use $(r-j)_+\le(j-z)^2/(Aa^2)$.

For $t\le K-2$ in this range, (17) gives $p_t\ge2/5$ and $p_t^{-1}-1=O(2^{-a})$ for all large $K$. Also $e_T\le O(2^{-2L})$ by (17). Every product of $b$ successive coefficients of $e_t$ in (19) is at most $2^b(1+O(L^2/K))$ because $r\le z,\ n\ge2K$. Iterating (19) up to $i=K-1$, with $t+1-r\ge K/3$, gives

```math
e_i\le C_1\left[
 \frac1K+\frac{L}{n-K}+
 \frac{X/A+\sqrt X+A}{K}\right].                      \tag{23}
```

In detail, the contribution at a step with $a=K-t$, multiplied by at most $O(2^a)$ for propagation to the endpoint, is

```math
O\!\left(\frac1{n-K}+
 \frac{X/(Aa^2)+2^{-a}(\sqrt X+Aa^2)}{K}\right).
```

Both $\sum_{a\ge1}a^{-2}$ and $\sum_{a\ge1}a^2 2^{-a}$ converge. This proves (23) with an absolute $C_1$ independent of $A$.

Since $X\le1+11K/10$, taking $A$ sufficiently large and then $K$ sufficiently large gives $h_{K-1}\le3/4$, by $m_{K-1}\le 11/20+o(1)$. In particular $p_{K-1}\ge1/10$. Thus $p_{K-1}^{-1}-1\le 18\cdot 2^{-1}$, so the very same iteration gives (23) for $i=K$, with an absolute constant $C_2$ independent of $A$. Choose $A$ large enough for both steps and for $C_2/A\le1/4$. The elementary bound $C_2\sqrt X\le X/4+C_2^2$ gives

```math
e_K\le D/2+O(1/K+L/(n-K)).
```

Since $p_K=0$, we conclude that

```math
1=h_K=m_K+e_K\le M-D/2+O(1/K+L/(n-K)).
```

This proves (15), and also (16) by the first inequality of (21) and $D/M=\sum_j\delta_j q_j/w$. Letting $n$ tend to infinity gives the assertion for $c_K$. $\square$

## References

[JL] T. Johnston and L. Lu, [*Turán Problems on Non-Uniform Hypergraphs*](https://arxiv.org/abs/1301.1870), *Electronic Journal of Combinatorics* 21 (2014), P4.22. No external Turán density theorem is needed in the proofs above.

[dC] D. de Caen, *Extension of a theorem of Moon and Moser on complete subgraphs*, Ars Combinatoria 16 (1983), 5–10. The swap count for uniform edges is presented in [Conlon, Lecture 14, Lemma 1](https://www.its.caltech.edu/~dconlon/EGT14.pdf#page=1). For the distinction between uniform and mixed covers compare [Liu and Pikhurko, Section 1](https://wrap.warwick.ac.uk/id/eprint/195536/1/WRAP-note-minimum-size-turan-systems-2025.pdf#page=2).
