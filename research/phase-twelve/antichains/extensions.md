# A constraint on conditionally independent extensions

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

The rate problem at the middle layer is [Horn–Paprzycki–Walsh, Question 4](https://arxiv.org/pdf/2612.22488v1#page=21). Here we give a converse for a class of random constructions. It needs no linearity, independence between tests or fixed alphabet. It bounds the expectation before selecting a particularly good realization. We state it for all caps $K=\lfloor\rho n\rfloor$, $0<\rho<1$.

Choose a random increasing property on sets of size at most $K$, invariant in distribution under relabeling. Call the two states positive and negative. For every fixed $S$ of size $j<K$, suppose one can reveal information determining the state of $S$ such that, on the negative event, the states of the $n-j$ one-point extensions are conditionally independent with identical conditional law. This holds for any property determined by the labels of a set when the points receive independent identically distributed labels. One may also put independent random data on every subset, with law depending only on its size, and let the sign depend in a permutation-invariant way on the data induced on the set. Reveal all data on subsets of $S$. The remaining data used by two distinct one-point extensions are then disjoint.

Take the minimal positives and the maximal negatives in the truncated lattice. Delete the maximal negatives lying below a minimal positive. The result $\mathcal F$ is a maximal antichain of the whole lattice, by [Lemma 4](rank.md). Put $W=\mathbb E\sum_{F\in\mathcal F}\binom n{|F|}^{-1}$. For $0<t<1$, write

```math
v(t)=-\log_2(2^t-1),\qquad I(t)=\int_0^t\frac{ds}{v(s)}.
```

The integrand extends continuously to zero by the value 0. Write $\ln$ for the natural logarithm.

**Theorem 14.** There is a unique $b=b(\rho)$ in $(0,\min(\rho,1/2))$ satisfying

```math
I\bigg(\frac b{1-b}\bigg)=\ln\frac{1-b}{1-\rho}.                  \tag{E1}
```

Every sampling law as above satisfies

```math
W\ \ge\ 2^{-b n-O_\rho(\log n)} .
```

In particular $0.35<b(1/2)<0.36$, strictly below the single-layer counting obstruction in [HPW, Theorem 4.13](https://arxiv.org/pdf/2612.22488v1#page=15). Attainability of (E1) by such a sampling law is open in this argument. The deterministic middle-layer problem remains open.

**Proof.** The left side of (E1) is strictly increasing from zero, and tends to infinity at $b=1/2$, since $v(t)/(1-t)\to 2$ there as $t\to1$. The right side decreases from a positive value to zero at $b=\rho$, giving existence and uniqueness.

Let $p_j$ be the probability a given $j$-set is negative. The expected density of the minimal positives at each rank is at most $W$. Since every positive has a minimal positive subset,

```math
p_j\ge1-2^jW,\qquad p_K\le W.                                   \tag{E2}
```

The second assertion holds because every negative $K$-set survives. Further, any deleted maximal negative of size $j<K$ lies precisely one step below some minimal positive: every larger set in the truncated lattice containing it is positive. Each minimal positive of size $j+1$ has $j+1$ immediate predecessors. The ratio $(j+1)\binom n{j+1}/\binom nj=n-j$ therefore bounds the expected density of all maximal negatives of size $j$ by $(n-j+1)W$.

Condition on a negative $j$-set and let $q$ be the random conditional probability that one new point keeps it negative, given the revealed information. Then $p_j\mathbb E q=p_{j+1}$, with the expectation taken on this event, by monotonicity and exchangeability. The chance of no such extension, times $p_j$, is the density of maximal negatives in expectation. Convexity gives the key recurrence

```math
p_j(1-p_{j+1}/p_j)^{n-j}
 \ \le\ p_j\mathbb E(1-q)^{n-j}
 \ \le\ (n+1)W \qquad (p_j>0,\ j<K).                            \tag{E3}
```

Put $w=(n+1)W$, $l=\log_2(1/w)$, and $u_j=\log_2(p_j/w)/(n-j)$ when $p_j>0$. If $l<1$ the theorem is immediate. For $u_j>0$, (E3) implies $p_{j+1}\ge p_j(1-2^{-u_j})>0$, hence

```math
u_{j+1}\ge u_j+\frac{\log_2(2^{u_j}-1)}{n-j-1}.                  \tag{E4}
```

Once $u_j\ge1$ this forces $u_K\ge1$, contrary to (E2). Thus every positive $u_j$ lies below 1. Since $1/v$ increases, (E4) shows that $I(u_j)$ can decrease by at most $1/(n-j-1)$ in a step, where $I(u)$ is interpreted as 0 for $u\le0$. Indeed the interval of decrease has length at most $v(u_j)/(n-j-1)$. Use $I=0$ at any zero of $p_j$ as well.

Take $j_0=\lfloor l\rfloor$. If $j_0\ge K$, (E2) implies $p_K\ge1-1/(n+1)>W$ for $n\ge2$. Hence $j_0<K$ and (E2) gives $p_{j_0}\ge1-1/(n+1)$. With $z=(l-1)/n$, we have $u_{j_0}\ge z/(1-z)$. Summing the step bound up to $K$ yields

```math
I\bigg(\frac z{1-z}\bigg)\le
 \sum_{j=j_0}^{K-1}\frac1{n-j-1}
 \le\ln\frac{1-z}{1-\rho}+O_\rho(1/n).
```

The derivative in $z$ of the left side minus the logarithm is at least 1. Therefore $z\le b+O_\rho(1/n)$, as claimed. $\square$

### Elementary checks on the numerical interval

Write $f(t)=1/v(t)$. It is convex for $t\ge1/5$, since $2(v')^2-vv''$ has the sign of $2\cdot2^t+\ln(2^t-1)$, positive at $1/5$ and increasing. For the estimates below these loose bounds suffice:

```math
\begin{array}{c|ccccccccc}
t&.05&.10&.15&.20&.30&.40&.48125&.50&7/13\\ \hline
 f(t)>&.20&.26&.31&&.47&&.73&&\\
 f(t)<&.21&.27&.32&.37&.48&.61&&.79&.90
\end{array}
```

For example $f(t)>c$ is equivalent to $2^t>1+2^{-1/c}$. All entries can be checked by $0.693147<\ln2<0.693148$ and bounding $e^x$ for $0\le x\le4$ by the degree-20 Taylor sum with error at most $x^{21}/(21!(1-x/22))$. The displayed logarithm bounds follow by summing the first six terms of $2\sum_{i\ge0}3^{-2i-1}/(2i+1)$ with the geometric remainder.

At $b=.35$ the upper endpoint is $7/13$. Use right endpoints at spacing .05 up to .2, then trapezoids on the consecutive intervals ending at .3, .4, .5, $7/13$. This gives

```math
I(7/13)<.05(1.17)+.05(.85+1.09+1.40)+1.69/52
 <.26<\ln(1.30).
```

At $b=.36$ use left endpoints at spacing .05 up to .2, then midpoints on $[.2,.4]$ and $[.4,9/16]$. Thus

```math
I(9/16)>.05(.20+.26+.31)+.2(.47)+.1625(.73)
 >.25>\ln(1.28).
```

The two comparisons to logarithms follow from the alternating series of $\ln(1+x)$.

### Why conditional independence matters

Even random relabeling of a deterministic property need not satisfy (E3). Choose a uniform set $D$ of size $n-K$ and call any set intersecting $D$ positive. For $0\le j<K$ a negative $j$-set has exactly $K-j$ negative one-point extensions. Its chance of being maximal is zero, while $(1-p_{j+1}/p_j)^{n-j}>0$. This violates the Jensen comparison with the actual maximal-negative density. The simultaneous reserve in [the reserve construction](RESERVE.md) likewise fixes the number of inactive points in advance. The distinction also matters for any use of conditioning to exclude rare configurations.
