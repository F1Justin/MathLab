# Rank limits for maximal antichains

Use the notation of [Theorem 1 and Lemma 2](proof.md). For $1\le K\le n$, let $L_{n,K}$ minimize the Lubell weight among antichains maximal in the **whole** Boolean lattice with every member of size at most $K$. We address [HPW, Section 6, questions 3 and 4](https://arxiv.org/pdf/2612.22488v1#page=21).

[trureturing issue 44573](https://github.com/the-omega-institute/trureturing/issues/44573) already reports existence of the fixed-cap limit and the iterated exponential rate, using restriction, a reserve of $K$ vertices and a random middle-layer cover. Its relaxed objective is equivalent to (7) after adding the uncovered $K$-sets. The additions here are an effective two-sided estimate, a one-point completion, a binary construction with a smaller prefactor, and simultaneous limits. The case $c_3=1/2$ is covered by [trureturing PR 44544](https://github.com/the-omega-institute/trureturing/pull/44544).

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

## Reference

[JL] T. Johnston and L. Lu, [*Turán Problems on Non-Uniform Hypergraphs*](https://arxiv.org/abs/1301.1870), *Electronic Journal of Combinatorics* 21 (2014), P4.22. No external Turán density theorem is needed in the proofs above.
