# The exponential rate of the minimum Lubell weight of a maximal antichain

Let $n\ge1$. A maximal antichain in $2^{[n]}$ consists of pairwise incomparable sets and is maximal under inclusion of families. Equivalently, every subset of $[n]$ is comparable with at least one member. Write

```math
L(\mathcal F)=\sum_{A\in\mathcal F}\binom n{|A|}^{-1},
\qquad
L_n=\min_{\mathcal F\text{ maximal antichain}}L(\mathcal F).
```

Horn, Paprzycki and Walsh [HPW, Theorems 1.2 and 1.3] found bounds with exponential bases $1/\sqrt 2$ and $4/5$. They attained the lower base for families satisfying just the comparability requirement. Questions 1 and 2 in their Section 6 ask whether the antichain constraint increases the exponential base and whether a limit exists.

**Theorem 1.** For $m=\lceil n/2\rceil$ and every integer $1\le r\le n$,

```math
\binom m{\lfloor m/2\rfloor}^{-1}\ \le\ L_n\
 \le\ r\,2^{-r}+(n-r+3)2^{r-1-n}-2^{-n}.          \tag{1}
```

In particular $L_n=2^{-n/2+O(\log n)}$ and

```math
\lim_{n\to\infty} L_n^{1/n}=1/\sqrt2.
```

The lower bound is the middle-layer argument of [HPW, Theorem 3.2], with rounding made explicit. For the upper bound a random binary matrix produces two mutually compatible types of witnesses. A witness on one side is a representation of a fixed vector. On the other side it is a linear functional separating that vector from a span.

## 1. The two boundaries of an increasing property

Call the members of an increasing family $\mathcal U\subseteq2^{[n]}$ positive and the other sets negative. Let $\mathcal P$ be the inclusion-minimal positive sets and $\mathcal N$ the inclusion-maximal negative sets.

**Lemma 2.** The family

```math
\mathcal P\ \cup\
 \{N\in\mathcal N:\text{ there is no }P\in\mathcal P\text{ with }N\subseteq P\}
                                                        \tag{2}
```

is a maximal antichain.

**Proof.** Each boundary separately is an antichain. Positivity is increasing, so no positive set is contained in a negative one. The deletion in (2) precludes the opposite comparison. Every positive set contains a member of $\mathcal P$. Every negative set is contained in a member of $\mathcal N$, by finiteness. If this member was deleted, the negative set is still contained in the member of $\mathcal P$ that caused its deletion. These alternatives prove maximality. $\square$

## 2. Binary witnesses

Fix $y\ne0$ in $V=\mathbb F_2^r$. Choose $v_1,\ldots,v_n$ independently and uniformly in $V$, including zero as a possible value. A set $X$ is positive if $y$ belongs to the span of its columns $v_i$, $i\in X$. This property is increasing.

**Positive boundary.** If $P$ is minimal positive, each representation of $y$ on $P$ uses every column. As 1 is the only nonzero scalar, this gives

```math
\sum_{i\in P}v_i=y.                                    \tag{3}
```

The columns on $P$ are independent. Indeed, a nonempty subcollection summing to zero could be removed from (3). Thus $1\le |P|\le r$. For each fixed nonempty set $S$ the sum of its columns is uniform on $V$, as is seen by conditioning on all but one of those columns. Hence

```math
\mathbb E L(\mathcal P)
 =\sum_{j=1}^r\binom nj^{-1}\sum_{|S|=j}\Pr(S\in\mathcal P)
 \le r2^{-r}.                                           \tag{4}
```

**Negative boundary.** For any negative $N$ there is a linear functional $\lambda:V\to\mathbb F_2$ which vanishes on the span of its columns and has $\lambda(y)=1$. To see this, append $y$ to a basis of that span, extend to a basis of $V$, and give value 1 to $y$ and 0 to all other basis vectors. The set

```math
Z_\lambda=\{i:\lambda(v_i)=0\}
```

contains $N$ and is itself negative. For maximal negative $N$, equality follows.

For a fixed set $S$ of size $j$, let $D_S$ count the functionals with $\lambda(y)=1$ and $Z_\lambda=S$. There are $2^{r-1}$ choices with $\lambda(y)=1$, by specifying the remaining basis values. For each such choice the bits $\lambda(v_i)$ are independent and fair. Thus

```math
\mathbb E D_S=2^{r-1-n}.                               \tag{5}
```

If $S\in\mathcal N$ and its columns have rank $d$, the basis construction leaves $r-d-1$ values free and every resulting zero set equals $S$. Hence $D_S\ge 2^{\max(0,r-1-j)}$ on this event. From (5) we obtain

```math
\Pr(S\in\mathcal N)\le 2^{\min(j,r-1)-n}.              \tag{6}
```

Summing (6) over ranks, using an empty sum if $r=1$, gives

```math
\mathbb E L(\mathcal N)
 \le 2^{-n}\sum_{j=0}^{r-2}2^j+(n-r+2)2^{r-1-n}
 =(n-r+3)2^{r-1-n}-2^{-n}.
```

By Lemma 2 each outcome yields a maximal antichain of weight at most $L(\mathcal P)+L(\mathcal N)$. Its minimum over the sample space is at most its mean. Combining with (4) proves the upper bound in (1).

## 3. The lower bound

Put $h=\lfloor n/2\rfloor$ and take $X$ uniformly among the $h$-sets. For any fixed $A$ of size $j$, counting pairs of nested sets gives

```math
\Pr(X\text{ comparable with }A)
 =\binom nj^{-1}
 \begin{cases}
 \binom hj & j\le h,\\
 \binom {n-h}{n-j}&j>h.
 \end{cases}
```

Both numerators are at most $\binom m{\lfloor m/2\rfloor}$. By maximality the union of the events over $A\in\mathcal F$ has probability 1. Summing proves the first inequality of (1). Since the largest entry in row $m$ lies between $2^m/(m+1)$ and $2^m$, taking $r=m$ in the upper bound proves both asymptotic assertions. $\square$

## 4. Complement symmetry can also be imposed

The rate in Theorem 1 survives an extra constraint. In the construction below the lower half comes from one intersecting family, and every two of its members even meet in an odd number of points.

**Symmetric form of Theorem 1.** For every $n\ge4$, let $m=2d+1$ be the largest odd integer strictly below $n$. There is a family $\mathcal A$ of subsets of $[m]$ of size at most $d+1$ such that

```math
\mathcal F=\mathcal A\cup\{[n]\setminus A:A\in\mathcal A\}
```

is a maximal antichain in $2^{[n]}$, $|A\cap B|$ is odd for all $A,B\in\mathcal A$ (including $A=B$), and

```math
L(\mathcal F)
 \le \frac{2}{2^d+1}
   \sum_{\substack{1\le j\le d+1\\j\ {\rm odd}}}
   \frac{\binom mj}{\binom nj}
 =O(n2^{-n/2}).
```

In particular the minimum for complement-closed maximal antichains has the same exponential rate.

**Proof.** Work on $\mathbb F_2^m$ with its ordinary dot product, let $u$ be the all-ones vector and put $E=u^\perp$, the space of even-weight vectors. The form on $E$ is alternating since $v\cdot v=v\cdot u=0$ for $v\in E$. It is nondegenerate since $E^\perp$ in the whole space is spanned by $u$ and $u\cdot u=1$. We have $\dim E=2d$.

Choose uniformly among the $d$-dimensional subspaces $D\subseteq E$ whose vectors have zero dot product with one another. Such a subspace exists by taking the span of the vectors $e_{2i-1}+e_{2i}$, $1\le i\le d$. Every nonzero $v\in E$ has the same probability of belonging to $D$. Indeed, choose $w\in E$ with $v\cdot w=1$. The span of $v,w$ is a nondegenerate plane, and its orthogonal complement in $E$ is again nondegenerate and alternating. Repeating the operation gives a basis of pairs with all pairings zero except for the two orders of a matched pair. Sending one such basis to another preserves the form and sends any chosen nonzero vector to any other. Counting nonzero vectors now gives

```math
\Pr(v\in D)=\frac{2^d-1}{2^{2d}-1}=\frac1{2^d+1}.
```

The orthogonal complement of $D$ in the full space equals $D+\langle u\rangle$, by containment and dimension. Consequently the coset $C=u+D$ is precisely the set of vectors orthogonal to $D$ with dot product 1 against $u$. Any two vectors of $C$ have dot product 1.

For any $X\subseteq[m]$, either $X$ or its complement contains the support of a vector of $C$. In fact, if no vector in $C$ is supported on $X$, the restriction of $u$ to $[m]\setminus X$ is outside the corresponding projection of $D$. A functional separating them, extended by zero on $X$, has coefficient vector in $D^\perp$ with dot product 1 against $u$. This vector lies in $C$ and is supported outside $X$.

Take $\mathcal A$ to consist of the inclusion-minimal supports of $C$. For such a support $A$, the projection from $D$ to coordinates outside $A$ is injective, since adding a nonzero vector of $D$ supported in $A$ would strictly shrink the support. Thus $d\le m-|A|$, giving $|A|\le d+1<m$. The odd intersections prevent $A\subseteq[n]\setminus B$. The unused point in $[n]\setminus[m]$ prevents the reverse comparison. Within each of the two parts incomparability follows from minimality. Applying the dichotomy to $X\cap[m]$ for any $X\subseteq[n]$ proves maximality on the full ground set.

Each odd support of size below $m$ corresponds, after addition of $u$, to a nonzero vector of $E$. Its probability of occurring in $\mathcal A$ is therefore at most $1/(2^d+1)$. Counting by size and doubling for complements proves the estimate. The lower exponential bound is inherited from Theorem 1. $\square$

## Reference

[HPW] P. Horn, A. Paprzycki and S. L. Walsh, [*Maximal antichains of small LYM weight*](https://arxiv.org/abs/2612.22488v1), arXiv:2612.22488v1, 14 December 2026, [Section 6, questions 1–4](https://arxiv.org/pdf/2612.22488v1#page=21).
