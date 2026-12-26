# Exact rank-four antichains for sufficiently large ground sets

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

Let $t(n,4)$ denote the minimum Lubell weight of a family of nonempty sets of size at most four that covers every four-set by a subset. Let $L_{n,4}$ be the minimum for an antichain of rank at most four that is maximal in the whole Boolean lattice. We use [Theorem 9](rank4.md), including its strict inequalities, with

```math
a=\frac{\sqrt7-2}{3},\qquad d=1-3a=a+3a^2,\qquad C=7a^2.
```

In particular $1/5<a<1/4<1/3<d$. A partition into parts $A,B,C_0,D$ gives the following **four-part cover**: take all pairs inside parts and all triples meeting $A,B,C_0$ once each. Call the latter triples $ABC_0$ triples, with analogous conventions for other part patterns.

**Theorem 10 (stability).** Every sequence of covers with weight tending to $C$ admits partitions with part sizes $(a+o(1))n,(a+o(1))n,(a+o(1))n,(d+o(1))n$ such that, on each level $j=1,2,3,4$, its symmetric difference from the four-part cover has size $o(n^j)$. Equality in the weighted problem (12) of [rank4.md](rank4.md) requires exactly four positive ordinary labels of masses $a,a,a,d$, zero singleton mass and the unique triple on the three smaller labels. If pairs between distinct labels are allowed, exactly the refinements of these four parts give equality.

**Theorem 11 (exact minima).** For all sufficiently large $n$, put

```math
\mu=\frac3{n-2},\qquad \nu=\frac{12}{(n-2)(n-3)} .
```

For each integer $3\le s\le n-1$, take

```math
x=\lfloor s/3\rfloor,\qquad y=\lfloor (s+1)/3\rfloor,\qquad
 z=\lfloor(s+2)/3\rfloor,\qquad u=n-s .
```

Then

```math
\begin{aligned}
 B_s&=\binom x2+\binom y2+\binom z2+\binom u2+\mu xyz,\\
 W_s&=B_s+(\nu u-\mu)yz,\\
 \binom n2\, t(n,4)&=\min_s B_s,\qquad
 \binom n2\, L_{n,4}=\min_s W_s .                       \tag{F1}
 \end{aligned}
```

Both lists have strictly increasing first differences. Each minimum is attained at a single integer or two consecutive integers. All minimizing sizes are within $O(1)$ of their limiting proportions times $n$.

All minimizers are as follows, up to permutations of points.

* For $t(n,4)$, use the four-part cover with $(|A|,|B|,|C_0|,|D|)=(x,y,z,u)$ from a minimizing $s$.
* For $L_{n,4}$, choose a minimizing $s$ for $W_s$. In the corresponding cover delete a family $\mathcal H\subseteq A\times B\times C_0$ of $yz$ triples projecting onto every pair of parts. Add every four-set consisting of a deleted triple and a point of $D$. Any such $\mathcal H$ works. Equivalently, $\mathcal H$ is the graph of a map $B\times C_0\to A$ which uses every symbol in every row and every column.

In particular

```math
\begin{aligned}
 t(n,4)&=C+\frac{C-1+12a^3}{n}+O(n^{-2}),\\
 L_{n,4}-t(n,4)&=\frac{6a^2(4d-1)}{n}+O(n^{-2}).       \tag{F2}
 \end{aligned}
```

Thus whole-lattice maximality has a strictly positive first-order cost at this rank.

## 1. The constructions and the role of projections

For arbitrary positive sizes $x\le y\le z$ and $u$, the four-part cover covers every four-set: either there is a repetition of a part or all four parts occur. After deleting $\mathcal H$ and adding its extensions as above, the resulting family is an antichain, since the new four-sets have neither a repeated part nor a retained triple. Every four-set still contains a member. For a triple from $D$ and two distinct smaller parts, a member containing it is supplied by the projection condition. A deleted triple has every extension into $D$. All pairs across parts occur in a new four-set, and each point also belongs to a member. These checks give maximality in the whole Boolean lattice.

The projection onto $B\times C_0$ requires $|\mathcal H|\ge yz$. Number each part starting from zero. Sending $(b,c)$ to $b+c\bmod x$ gives the required projections with equality because $y,z\ge x$. Measuring weights in units of $1/\binom n2$, each pair costs 1, each triple $\mu$, each four-set $\nu$, and each singleton $(n-1)/2$. This gives (F1) as upper bounds.

## 2. Near equality for weighted labels with no pairs between distinct labels

We first justify a compactness step needed even when the number of weighted labels is unbounded. In this section the singleton mass is zero. A sequence of templates as in (12), with $F\to C$, must have four labels with masses approaching $d,a,a,a$, all other mass tending to zero. The selected triples and uncovered sets on these four labels eventually agree with the four-part cover.

### A uniform gap below $5/16$

At any label of mass $x\in[5/16,1/3]$ one may add the opposite triple of every uncovered set through that label without increasing $F$. The mass $x$ does not change. This leaves no uncovered set through that label. For a sequence with $F\to C$, the new cost also tends to $C$.

Keep the relative masses of all other labels fixed and vary the chosen mass. The cost is a polynomial on $[0,1]$ of degree at most four with uniformly bounded second derivative, independently of the number of labels. Indeed the contributions involving any fixed number of other labels have coefficients bounded by their ordered sampling counts with the remaining mass normalized to 1. Since $F\ge C$ throughout the interval, the derivative at the given interior point tends to zero. For example, take the two difference quotients at distance $\sqrt{F-C}$ when $F>C$. This derivative is $(\partial_x F-\sum_i x_i\partial_i F)/(1-x)$. Hence (21) of [rank4.md](rank4.md) holds at the chosen label up to $o(1)$. The remainder of the argument for (23) only needs this one identity, the absence of uncovered sets through the label and the graph inequality (22). It gives $F\ge649/2000-o(1)>C$ eventually. This excludes the entire interval.

Suppose there were a sequence tending to $C$ with every mass at most $5/16$. For each template minimize with the same upper bounds on support size and on each mass. Choose the smallest support attaining that minimum, then maximize the number of selected triples. The costs still tend to $C$. The preceding paragraph excludes a saturated mass for all sufficiently late minima. Thus the ordinary stationarity condition and the strict pair condition (17) apply. In the latter, if the quadratic on a redistribution segment were flat, moving to an endpoint of the truncated segment would discard a positive label or produce a saturated mass at the same minimum.

For precision, the strict estimates in [rank4.md](rank4.md) apply as follows.

* At most five labels are excluded by Section 5. The four-label one-triple value in (13) has its unique minimum at $t=3a$, whereas the cap gives $t\ge11/16>3a$. The five-label star uses $p=4$ in (13), with strict inequality above $C$ on the compact interval of possible $t$. All other bounds in that classification have a fixed margin or contradict (17).
* Section 8 excludes the case of no mass at least $1/6$. In Section 9 the only argument using a weak comparison with $36C$ is the reduction to five labels for four heavy labels and scaled excess at least $11/8$. There the merged light mass is at most $(2-11/8)/6<5/16$, so that reduction contradicts the smallest support choice. All other bounds in Section 9 exceed $11.68$ in scaled units.
* Sections 10–13 exclude the remaining cases using $36F<11.68$, which holds eventually. Their pair and triple switches preserve the hypotheses just verified. In particular the sampled unit masses in Sections 10–12 need no optimality assumption.

This proves the uniform gap. Combined with the first paragraph it forces a mass $x>1/3$ in every sufficiently late template tending to equality.

### The large label

Apply the reduction of Section 2 of [rank4.md](rank4.md) with this label kept fixed. Its cost cannot increase. With $t=1-x$, the minimum of (13) over the possible other support sizes $p$ forces $t\to3a$ and $x\to d$. To see uniformity, take $1/p$ in the compact set $\{1,1/2,\ldots\}\cup\{0\}$. The same comparisons with $p=3$ apply at $1/p=0$, and equality requires $t=3a,\ p=3$.

During the reduction, merging two masses $v,w$ sharing a selected triple with the large label saves at least $(6x-2)vw$. This follows by comparing the original quadratic with the weighted average of its endpoint values. Since $x\to d>1/3$, the sum of the increases $2vw$ in the sum of squares tends to zero. After all merges, insert every missing triple away from this label. These insertions do not increase cost either. The resulting cost, with other masses $y_i$, is

```math
x^2+t^3+\sum_i \big[(1-3t)y_i^2+2y_i^3\big].
```

Pass to a subsequence on which the decreasing rearrangement of the $y_i$, padded by zeros, converges coordinatewise. The tails of the sums of squares beyond position $j$ are at most $1/(j+1)$. Thus the limit has the same displayed cost $C$ at $t=3a$, even if the limiting masses sum to less than $t$.

Every sequence of nonnegative masses summing to at most $t$ gives value at least $C$ in this limiting expression: keep its first $j$ entries and divide the remaining mass into $j$ equal pieces, then let $j$ grow. At equality there can be no lost mass, since allocating a sufficiently small positive amount of it to a new label would give a negative extra summand. Nor can there be infinitely many positive entries, since merging two with sum less than $t-1/3$ changes the value by $2vw(1-3t+3v+3w)<0$.

For a finite minimizing vector, a two-mass redistribution is symmetric quadratic. At the smallest support the positive entries must therefore be equal, giving exactly three entries $a$. Any other minimum could be reduced to this one by flat redistributions: two unequal positive entries must lie on a flat segment, and an equal vector attaining the minimum must already have length three by (13). The final merge of a flat reduction would have to merge two masses summing to $a$, but flatness requires their sum to be $3a-1/3\ne a$.

Thus the merged masses have three entries tending to $a$. Each of these entries came from a group of original labels of total mass $m\to a$ whose sum of squares tends to $a^2$, by the bound on the increases. Its largest original entry is at least that sum of squares divided by $m$, and hence tends to $a$. Finally, on four labels of limiting masses $d,a,a,a$, a selected triple through the largest label could be strictly improved by merging its other two labels, and absence of any selected triple could be strictly improved by inserting the triple on the three smaller labels. All terms using labels of vanishing total mass vanish. This proves the asserted convergence of the template, including its pattern on the four labels.

## 3. Recovering the four classes before merging pairs

Consider any sequence of covers of weight tending to $C$. We may drop nonminimal edges since $t(n,4)\to C$ and hence dropped edges have density $o(1)$ on each level. Make the weighted model of Section 1 of [rank4.md](rank4.md), with each point of mass $1/n$ and with ordinary pairs between distinct labels allowed. Its cost tends to $C$. Let $w$ be the mass of the singleton part. We first show $w=o(1)$.

Merge ordinary pairs to cheaper endpoints, preserving $w$. The cost tends to $C$ also after merging. If $w$ stayed bounded away from zero, pass to a subsequence on which $t=1-w$ and the normalized moments $s,b,q$ of Section 3 of [rank4.md](rank4.md) converge. Here $t$ is bounded away from zero since $w$ itself is a cost. The limiting polynomial $1-t+t^2s+t^3 b+t^4q$, viewed as a function of $t$, is at least $C$ everywhere, and equals $C$ at an interior point. This is precisely the contradiction in (14)–(16). All inequalities used there pass to the limit, taking subsequences also for the third and fourth moments if needed. Hence $w=o(1)$. We may discard these points and renormalize the others uniformly. This changes each density by $o(1)$. Denote the remaining number by $N$.

### Random merging and degrees

On the $N$ points let $P$ be the graph of selected pairs with a loop at every point. The $P$-degree $p_i$ is the size of its closed neighborhood divided by $N$. Use the weighted cost $F$ counting loops, pairs, triples and uncovered four-sets as above. It differs from the original normalized cover cost by $O(1/N)$.

Whenever two distinct vertices of positive masses $x_i,x_j$ form a pair in $P$, transfer their combined mass to $i$ with probability $x_i/(x_i+x_j)$, and otherwise to $j$, removing the other vertex. The cost is affine in this redistribution, so has unchanged conditional expectation. For every fixed set of distinct vertices containing no pair of $P$, the product of its masses also has unchanged conditional expectation, with deleted vertices counted as mass zero. The set uses at most one of the two vertices. In particular the ordered densities of selected triples, uncovered four-sets, and lists of any fixed length of pairwise nonadjacent vertices all have unchanged expectation. The pair density, including loops, has the same property.

The terminal model has no selected pairs between distinct labels, and has cost at least $C$. Its expected excess tends to zero, so Section 2 applies in probability. The limiting pair density, triple density and uncovered four-set density are respectively

```math
p_*=3a^2+d^2,\qquad 6a^3,\qquad 0 .
```

For three independent draws the probability of no adjacency tends to $1-3p_*+2u_*$, where $u_*=3a^3+d^3$. For five draws it tends to zero. These quantities are bounded, so the same limits hold in the original graph before merging.

We claim that for all but $o(N)$ points, $p_i$ is within $o(1)$ of $\{a,d\}$. First, for any $\delta>0$ the fraction $t$ of vertices with $p_i<\delta$ is at most $4\delta+o(1)$. Otherwise five pairwise nonadjacent draws would have probability bounded away from zero, by choosing successively within this subset with remaining fractions at least $t,t-\delta,\ldots,t-4\delta$.

If the claim fails, some positive fraction of vertices have degrees at least a fixed $\delta>0$ and separated from $a,d$ by a fixed positive distance. Take a subset of these of mass $\kappa\to0$, with $1/N=o(\kappa)$ and $F-C=o(\kappa)$. Complete the subset to a clique of $P$, removing all higher edges made redundant. This adds at most $\kappa^2$ to the cost. First merge this clique to a single representative by random merging. Then successively merge the representative with its neighbors, for as long as it survives. Conditional on its identity, the chance that it survives all these merges is

```math
\frac{\kappa}{p'_i}\ge\kappa,
```

by telescoping, where $p'_i$ is its degree just after completing the clique. This degree differs from $p_i$ by at most $\kappa$. Upon survival it has mass $p'_i$, and no future merge involves it. Finish merging arbitrarily by the random rule. On the survival event the terminal cost is bounded away from $C$ by Section 2, since this mass stays positive and separated from $a,d$. This contradicts the expected excess $o(\kappa)+\kappa^2$. The claim follows.

### From the degree distribution to a partition

Since the average of $p_i$ tends to $p_*$, the limiting proportions of degrees near $a,d$ are $3a,d$. Thus the mean of $p_i^2$ tends to $u_*$. Let $T_P$ be the probability that three independent points are pairwise adjacent, including loops. Inclusion and exclusion give

```math
\Pr(\text{no adjacency})=1-3\,\mathbb E_i p_i+3\,\mathbb E_i p_i^2-T_P.
```

It follows that $\mathbb E_i p_i^2-T_P=o(1)$, the probability of an ordered path of two edges with nonadjacent ends. For all but $o(N)$ vertices $i$, the neighborhood of $i$ therefore has $o(N^2)$ missing internal pairs and $o(N^2)$ incident pairs to its exterior. For the latter count, take $i$ as an end of the path.

Take the neighborhood of such a vertex of typical degree as a first part. While a positive fraction of the vertices remain, choose another such vertex with only $o(N)$ neighbors in the removed parts and take its remaining neighborhood. This is possible by the bounds on the crossing pairs. Formally one may work along any subsequence, passing at each step to a further subsequence with a limit for the remaining proportion. There are at most four steps since $5a>1$. The resulting parts have limiting sizes $a$ or $d$ as proportions, and sum to 1. By $3a+d=1$ and irrationality there are exactly three small parts and one large. The unused $o(N)$ vertices can be assigned arbitrarily. This proves the pair conclusion of Theorem 10, since any sequence violating it would also violate it on every subsequence.

Among the $(a^3 d+o(1))N^4$ four-sets meeting every part, only $o(N^4)$ contain a selected pair or are uncovered by triples and pairs. A selected triple of the three small parts covers at most $(d+o(1))N$ of these four-sets, and every other triple at most $(a+o(1))N$. There are $(a^3+o(1))N^3$ selected triples in total. As $a<d$, all but $o(N^3)$ must be of the first type. This proves the triple conclusion. Restoring the discarded singleton points and any nonminimal edges finishes stability.

For weighted equality, replace each label by an integer class of size equal to its mass times $n$, rounded with bounded errors and total $n$. Use all indicated edges, including all pairs within ordinary label classes. The limiting weight is the weighted cost. A singleton part must have mass zero by stability. Each fixed positive ordinary class is concentrated in a single one of the four stability parts, or it gives a positive density of incorrect pairs. Pass to a subsequence on which these assignments are fixed. Every incidence between original labels of positive mass is then determined exactly by the four-part description, since any exception gives a positive limiting density of disagreements. Conversely every such refinement has cost $C$ by summing masses within the four parts. This proves Theorem 10. $\square$

## 4. A local estimate for covers

In the remainder, all costs are multiplied by $\binom n2$. Consider a sequence of covers of weight tending to $C$, with no member properly containing another. Let $\mathcal S,P,\mathcal B,\mathcal U$ denote the selected singletons, pairs (now without loops), triples and four-sets. Write

```math
W=\tfrac{n-1}2|\mathcal S|+|P|+\mu|\mathcal B|+\nu|\mathcal U|.
```

Start with the partition in Theorem 10. We will adjust $o(n)$ vertices, then use $x,y,z,u$ for the actual sizes of the four parts, naming the three small parts in increasing order. They need not yet be balanced. Set

```math
B_0=\binom x2+\binom y2+\binom z2+\binom u2+\mu xyz,\qquad
 \nu_0=\mu/u,\qquad \zeta=\nu u-\mu .
```

Here $\nu_0<\nu$ and $\zeta>0$ for large $n$. In the units used, $n\mu\to3,\ n^2\nu\to12,\ n^2\nu_0\to3/d$.

**Local estimate.** There is an exceptional set $E$ of $o(n)$ vertices containing all selected singletons. Among the other, good, vertices let $M$ be the number of missing pairs within parts, $G$ the number of selected crossing pairs and $R$ the number of selected triples other than $ABC_0$ triples. There is a constant $\eta>0$ such that

```math
W-(\nu-\nu_0)|\mathcal U|
 \ \ge\ B_0+\eta\big(n|E|+M+G+\mu R\big)                \tag{F3}
```

for all sufficiently large members of the sequence.

We prove this estimate in three steps. Charging $\nu_0$ per four-set exactly compensates the deletion of an $ABC_0$ triple when all $u$ of its extensions are needed.

### Exceptional vertices

Fix a sufficiently small constant $\varepsilon>0$. Declare a vertex exceptional if it is a selected singleton or if its pair neighborhood differs from every original part in at least $\varepsilon n$ positions. Every good vertex is assigned to a closest part, and the exceptional vertices are assigned arbitrarily. By stability, $|E|=o(n)$ and only $o(n)$ vertices move. Each good vertex has at most $2\varepsilon n$ pair errors with other good vertices in the new partition. All estimates below allow $n$ to tend to infinity after fixing $\varepsilon$.

For $v\in E$ we count terms of cost $W-(\nu-\nu_0)|\mathcal U|$ containing $v$ and no other exceptional vertex. They have total at least $(d+\delta)n$ for some $\delta=\delta(\varepsilon)>0$. For a singleton this follows from $d<1/2$. Otherwise choose independently one uniform good representative of each part. With probability $1-o(1)$ their internal pairs and triples agree with the four-part description, uniformly in $v$. Call a part blocked if its representative forms a selected pair with $v$. For this sample count

* the mass $a$ or $d$ for each blocked part,
* three times the product of part masses for each selected triple on $v$ and two representatives,
* $3/d$ times the product of the three part masses for each selected four-set on $v$, the representative of $D$ and two small-part representatives.

The expectation, up to a uniform $o(1)$, is at most the indicated cost through $v$ divided by $n$. This follows by counting the number of choices of the representatives in each term and using the limits of $n\mu,n^2\nu_0$. We only omitted nonnegative costs.

On a sample agreeing with the four-part description the count is at least $d$, with a fixed positive margin unless exactly one part is blocked. In fact two blocked parts cost at least $2a>d$. Blocking $D$ alone costs $d$. If only one small part is blocked, the remaining three representatives together with $v$ must be covered. The cheapest triple or four-set costs $3a^2$, so the total is at least $a+3a^2=d$. If no part is blocked, there are three four-sets through $v$ and the representative of $D$ to cover. A triple through both of those points costs $3ad$ and can cover two. Every other admissible choice covers at most one and costs at least $3a^2$. Thus the count is at least

```math
\min(9a^2,\ 3ad+3a^2,\ 6ad)>d.
```

These strict comparisons follow from $d=a+3a^2$ and $0.215<a<0.216$.

The four blocking indicators are independent before discarding the samples with incorrect internal edges. Their sum cannot equal one with probability tending to 1 for exceptional vertices. Indeed, taking a subsequential limit of their four probabilities would give four independent Bernoulli variables of sum identically one. Each would be constant by their variance sum, with exactly one equal to one. This makes the pair neighborhood differ from one part by $o(n)$, contrary to the definition even after the $o(n)$ moves. This proves the claimed uniform excess.

In the four-part cover the cost incident with any vertex is $(d+o(1))n$, since $a+3a^2=d$. Summing over exceptional vertices therefore pays for all baseline terms touching $E$, leaving at least $\delta n|E|/2$ for large $n$.

### Missing triples on the three small parts

Work now on good vertices only. Write $H$ for the number of missing $ABC_0$ triples there, $\mathcal U_0$ for the selected four-sets meeting all four good parts, and $u_g$ for the good size of $D$. Let $R_D$ count selected good triples on $D$ and two distinct small parts. We have

```math
u_g H\le |\mathcal U_0|+
   (ad+o(1))n^2G+(a+o(1))n R_D .                        \tag{F4}
```

Each extension of a missing triple to a point of $D$ must contain a crossing pair, one of those extra triples, or be selected itself. A crossing pair has at most $(ad+o(1))n^2$ completions and a triple at most $(a+o(1))n$. Also $H=o(n^3)$, by stability. Thus replacing $u_g$ on the left by $u$ incurs an error of $o(n|E|)$ after multiplication by $\nu_0$. Since $\nu_0 u=\mu$, (F4) yields

```math
G+\mu R_D-\mu H+\nu_0|\mathcal U_0|
 \ge (1-3a-o(1))G+(1-a/d-o(1))\mu R_D-o(n|E|).         \tag{F5}
```

Both coefficients have positive limits.

### Missing pairs within parts

Fix one of the $M$ missing good pairs $p$ in a part $I$. Test four-sets with this pair and two other good vertices in distinct parts different from $I$, requiring that $D$ occur. If $I$ is small the two test patterns use $D$ and either other small part. If $I=D$, the patterns use any two distinct small parts. Let $R_p$ count selected good triples using $p$ and one vertex outside $I$, and $U_p$ count selected four-sets among its tests. The counts for distinct missing pairs are disjoint, since the repeated part occurs exactly twice.

A test not containing a crossing pair or a selected triple of type counted by $R_D$ must be covered by a triple counted by $R_p$ or by its own four-set. Let $J_p$ count the tests containing such a crossing pair or a triple counted by $R_D$. Then

```math
\sum_p J_p=O\big(\varepsilon n^2 G+\varepsilon n R_D\big).
                                                               \tag{F6}
```

Indeed a crossing pair involving one member of $p$ has at most $2\varepsilon n$ choices for the other member and at most $n$ choices for the fourth vertex, for either endpoint. If the crossing pair avoids $p$, there are at most $M=o(n^2)$ choices. For a triple in $R_D$, choose its vertex in the repeated part in at most three ways and complete a missing pair there in at most $2\varepsilon n$ ways. The implicit constant in (F6) is absolute.

For each $p$, sample one uniform good representative from each of the other three parts. Count $3$ times the part mass for each triple formed with $p$ and an outside representative. For each test with neither such triple add $3/d$ times the product of its two outside part masses. The expectation is at most

```math
\mu R_p+\nu_0 U_p+\nu_0 J_p+o(1),
```

uniformly in the pair. Indeed a required test lacking both triples is selected or counted by $J_p$. The same calculation works with other coefficients for these tests by replacing $3/d$ by the limit of the coefficient times $n^2$.

In every pattern the count is strictly greater than 1, the cost of the missing pair.
* For small $I$, choosing the triple with the representative of $D$ costs $3d>1$. Otherwise each of the two tests costs at least $3a$, either by a triple or by the test itself.
* For $I=D$, the three tests form the three pairs of the small representatives. Choosing zero, one, or at least two triples costs, including the tests still needed, at least $9a^2/d,\ 3a+3a^2/d,\ 6a$, respectively. All exceed 1.

There is consequently a fixed $\xi>0$ such that

```math
\mu R_p+\nu_0 U_p+\nu_0 J_p\ge1+\xi
```

for every $p$ eventually. Use a proportion $(1+\xi/2)/(1+\xi)$ of this estimate and retain the remaining proportion of the triple costs. This pays $M$ with a positive margin proportional to $M$, leaving a fixed positive fraction of $\mu\sum_p R_p$. The deductions for $J_p$ are absorbed in the margins in (F5) by (F6), choosing $\varepsilon$ small enough. The choice uses only the absolute constants in (F6) and the two limiting coefficients in (F5), so is independent of $\delta(\varepsilon)$. Good triples lying within one part have not been charged at all. Finally the $o(n|E|)$ loss in (F5) is absorbed by the exceptional-vertex margin. This proves (F3).

## 5. From stability to exact maximal antichains

For minimum covers, (F3) already forces the four-part form. Indeed $B_0$ itself is an attainable cover cost. Thus $E$ is empty and $M=G=R=|\mathcal U|=0$. All $ABC_0$ triples must then be selected.

Consider instead a sequence of minimum maximal antichains at rank at most four. By Theorem 9 their weights tend to $C$, so they have no empty member for large $n$. Maximality forces every four-set to contain a member. Conversely, if a triple contains no member, it must extend to a selected four-set. The latter fact will be used twice, first on average and then for a particular choice of three parts.

### A first bound on the errors

Put $S=xy+xz+yz$. There are $uS$ triples with one point from $D$ and one each from two distinct small parts. All but at most

```math
O\big(n^2|E|+nG+R_D\big)
```

must extend to selected four-sets, since a good triple of this form could otherwise only be covered by a crossing pair or by itself. Each four-set contains at most three such triples. Multiplying the resulting bound on $|\mathcal U|$ by $\nu-\nu_0=O(n^{-2})$ and using (F3), we obtain for large $n$

```math
W\ge B_0+\zeta S/3+\tfrac{\eta}2(n|E|+M+G+\mu R).     \tag{F7}
```

Write $\mathbf h=(x-an,y-an,z-an)$, so $u=dn-\sum_i h_i$ and $\|\mathbf h\|=o(n)$. For real sizes satisfying the sum constraint use the quadratic extension $\binom v2=v(v-1)/2$. The function

```math
B_0+\zeta S/3
```

at these sizes exceeds its value at $\mathbf h=0$ by at least $c\|\mathbf h\|^2-O(\|\mathbf h\|)$ for a fixed $c>0$. To check this, the three first derivatives of $B_0$ at the center are $n(a-d)+\mu a^2n^2=O(1)$, and the derivatives of $\zeta S/3$ are also $O(1)$. The Hessian of $B_0$ along the segment has diagonal 2 and off-diagonal $1+3a+o(1)$. Its least eigenvalue tends to $1-3a>0$. The other Hessian has entries $O(1/n)$.

The construction of Section 1 with $x=y=z$ a nearest integer to $an$ has cost within $O(1)$ of this center value. Indeed $yz=S/3$ for these sizes. It follows from (F7) that

```math
\|\mathbf h\|=O(1),\qquad E=\varnothing,\qquad
 M+G=O(1),\qquad R=O(n).                              \tag{F8}
```

For minimum covers the same size conclusion holds by comparing just $B_0$ with its rounded center value.

### The largest projection

We next force the errors in (F8) to vanish. The reason to focus on $B\times C_0$ is that it is the largest projection, of size $yz$. Retain $H,\mathcal U_0,R_D$ from Section 4. All vertices are now good. Write $U_{B},U_{C_0}$ for the numbers of selected four-sets of patterns $BB C_0 D$ and $B C_0 C_0 D$.

At least $yz-H$ pairs $bc\in B\times C_0$ have **no** missing $abc$ triple with $a\in A$. For each such pair, use points of $D$ not incident with any missing pair in $D$, of which there are at least $u-2M$. The resulting triples $bcd$ cannot extend to a selected four-set using $A$, since the $abc$ triple is present. Nor can they extend using a second point of $D$, since the corresponding pair is selected. Unless already covered by a crossing pair or selected themselves, they therefore extend to a four-set counted in $U_B+U_{C_0}$. Each such four-set accounts for at most two of the triples. Thus

```math
(u-2M)(yz-H)\le2(U_B+U_{C_0})+O(nG+R_D).             \tag{F9}
```

The inequality also holds when the left side is negative. The removal of the at most $2M$ incident points is important: it prevents four-sets repeating $D$ from receiving this extra deduction.

There are at most $uH$ selected four-sets meeting all four parts, since each must omit a selected $ABC_0$ triple. Put $L=uH-|\mathcal U_0|$. By (F4),

```math
0\le L\le (ad+o(1))n^2G+(a+o(1))nR_D .
```

The exact cost identity is

```math
W-(B_0+\zeta yz)
 =G-M+\mu R+\nu|\mathcal U\setminus\mathcal U_0|
   -\nu L-\zeta(yz-H).                                 \tag{F10}
```

First deduct $\nu L$ from $G+\mu R_D$. Fixed positive proportions remain since $12ad<1$ and $4a<1$. The error term of (F9) multiplied by $\zeta/(u-2M)$ is $O(G/n+R_D/n^2)$ and can be absorbed in these margins.

By (F9) and (F10), the remaining four-set coefficients to use in the missing-pair tests of Section 4 are now $\nu$, except for the two patterns counted by $U_B+U_{C_0}$, where they are

```math
\nu_1=\nu-\frac{2\zeta}{u-2M},\qquad
 n^2\nu_1\longrightarrow 6/d-12>0 .
```

The costs per missing pair again have a fixed margin above 1:
* For a missing pair in $D$, all tests have coefficient $\nu\ge\nu_0$, so the previous estimates suffice. This also applies to a missing pair in $A$.
* For a missing pair in $B$ or $C_0$, a triple with the representative of $D$ already costs $3d>1$. Without this triple the test using $A$ costs at least $\min(3a,12ad)=3a$. The test using the other of $B,C_0$ costs at least $\min(3a,(6-12d)a)$. The sum is at least $(9-12d)a>1$, since $a>0.215$ and $d<0.355$.

For the deductions analogous to (F6), each vertex is now incident with at most $M=O(1)$ missing pairs. Hence $\sum_p J_p=O(nG+R_D)$, and multiplying by at most $\nu$ again gives an absorbable error $O(G/n+R_D/n^2)$. Applying the same positive-fraction argument as in Section 4 yields

```math
W\ge B_0+\zeta yz+\eta'\big(M+G+\mu R\big)             \tag{F11}
```

for a fixed $\eta'>0$. The right side without its last term is achievable at these very part sizes by Section 1. Thus $M=G=R=0$.

All pairs are now exactly the within-part pairs, and all selected triples are $ABC_0$ triples. A four-set meeting all four parts is selected if and only if its $ABC_0$ triple is missing. No other four-set can be selected. Maximality for the triples meeting $D$ and two distinct small parts forces all three projections of the missing family $\mathcal H$ to be full. Since $\zeta>0$, the construction of Section 1 forces $|\mathcal H|=yz$ at a minimum. This proves necessity and sufficiency at the given sizes.

## 6. Integer choices and the expansion

It remains to balance $x,y,z$ with $s=x+y+z$ fixed. If $z-x\ge2$, transferring one point from the largest to the smallest part decreases $B_0$ by

```math
(z-x-1)(1-\mu y).
```

Here $1-\mu y\to1-3a>0$. After reordering the three sizes, the product of the two largest does not increase if $x<y$, and increases by at most $z-x-1$ if $x=y$. Since $\zeta=O(1/n)$, this also strictly improves $B_0+\zeta yz$. Thus the balanced sizes in (F1) are necessary. Since the proof applies to any sequence of minimizing families with $n\to\infty$, the resulting descriptions hold for all sufficiently large $n$.

For the asserted rule to find the minimizing $s$, write $s=3m+r,\ r\in\{0,1,2\}$ and put $w_s=m,m+1,0$, respectively. Direct subtraction gives

```math
\begin{aligned}
 B_{s+1}-B_s&=x-u+1+\mu yz,\\
 W_{s+1}-W_s&=x-u+1+(\mu-\nu)yz+(\nu(u-1)-\mu)w_s.
 \end{aligned}
```

The first line is strictly increasing. The successive increments of the second line, according as $r=0,1,2$, are

```math
1+(\mu-2\nu)m+\nu(u-2)-\mu,\quad
 1+(2\mu-\nu u)(m+1),\quad
 2+(\nu(u-2)-\mu)(m+1).
```

The first and third are positive for all sufficiently large $n$ uniformly in $s$, since $m\le n/3$. In the middle expression $u=n-3m-1$. Putting $v=m+1$, use $12v^2-(2n+14)v\ge-(n+7)^2/12$ to bound the expression below by $1-(n+7)^2/[4(n-2)(n-3)]>0$ for large $n$. Thus the first nonnegative difference determines a minimizer, with a tie exactly when it vanishes.

Finally, the bounded displacements in (F8) change $B_0$ by $O(1)$ in our scaled cost units. At the center, dividing by $\binom n2$ gives

```math
\frac{n(3a^2+d^2)-1}{n-1}
 +\frac{6a^3 n^2}{(n-1)(n-2)}
 = C+\frac{C-1+12a^3}{n}+O(n^{-2}).
```

For the additional cost divide $\zeta yz$ by the same binomial coefficient, using $u=dn+O(1)$, $yz=a^2n^2+O(n)$. This proves (F2) and Theorem 11. $\square$

## 7. The two kinds of ties

The independent derivations in [the weighted stability proof](LATIN.md) and [its integer formula](EXACT.md) give the same first-order terms and exact part patterns. Its expansion shows that ties have density zero. The difference formulas above allow a full distinction between the two problems.

**Theorem 12.** For all sufficiently large $n$, the minimizing ordered sizes $x\le y\le z,\ u$ for $L_{n,4}$ are unique. For $t(n,4)$ there are infinitely many orders with two minimizing choices. Apart from finitely many initial terms, all these orders are given by the following four sequences. Put $\epsilon=8+3\sqrt7$. For the indicated $r$ and $j=0,1,2,\ldots$, read $X,v$ from

```math
\begin{array}{c|c}
 r & X+v\sqrt7\\ \hline
 0 & (-2+\sqrt7)\epsilon^{2j}\\
 1 & 3\epsilon^{2j}\\
 2 & (-6+3\sqrt7)\epsilon^{2j}\\
 2 & (1+2\sqrt7)\epsilon^{2j+1}
\end{array}
```

and take

```math
m=\frac{X-5r+2}{14},\qquad n=\frac{4m+r+3+v}{2}.
```

The tying totals of the three small parts are $3m+r$ and $3m+r+1$. The number of orders with a tie up to $N$ is

```math
\frac{2\log N}{\log(8+3\sqrt7)}+O(1).
```

Uniqueness of the sizes for maximal antichains allows many choices of the deleted triples.

**Proof.** By strict increase of the differences it suffices to test consecutive totals $s=3m+r,s+1$. Put $P=m^2+rm+\mathbf1_{r=2}=yz$, and use $w_s$ from Section 6. A tie for $W_s$ gives

```math
(4m+r+1-n)(n-2)(n-3)+3(n-7)P+
                 3(3n-12m-4r-1)w_s=0.                   \tag{F12}
```

For $r=0,1$ the coefficient of $m^2$ is $3(n-19)$. Reducing (F12) modulo $n-19$, we obtain the respective divisibilities

```math
n-19\ \mid\ 1256m-4896,\qquad n-19\ \mid\ 1244m-4468 .
```

For $r=2$, reducing modulo $n-7$ gives $n-7\mid80(m-1)$. Along any infinite sequence of ties with fixed $r$ one has $m/n\to a$. The corresponding integer quotient would tend to $1256a,\ 1244a$ or $80a$, all irrational. Thus no such sequence exists.

For $B_s$ the tie equation is

```math
(n-2)(n-4m-r-1)=3P .
```

For large $m$ the only positive root for $n$ is $(4m+r+3+v)/2$, where $v>0$ and $v^2=(4m+r-1)^2+12P$. Writing $X=14m+5r-2$ converts this to

```math
X^2-7v^2=\begin{cases}-3&r=0,\\9&r=1,\\-27&r=2.\end{cases}
 \qquad X\equiv5r-2\pmod {14}.                          \tag{F13}
```

Conversely these equations and congruences recover the tie equation. The parity of $v$ agrees with that of $r-1$, so the recovered $n$ is integral. For the large positive solutions the derived $s,s+1$ are in range because $n/m\to 2+\sqrt7=1/a$.

Here is the reduction showing that the table is exhaustive. Write $D_0=X^2-7v^2$ and $\xi=X+v\sqrt7>0$. Multiplication by $\epsilon$ or its inverse preserves integer coefficients, norm and $X\bmod 7$. Choose a unique power for which

```math
\sqrt{|D_0|/\epsilon}\le \xi<\sqrt{|D_0|\epsilon}.
```

For $D_0<0$, this gives $v>0$ and $v^2\le 9|D_0|/14$, by $2v\sqrt7=\xi+|D_0|/\xi$ and $\epsilon+\epsilon^{-1}=16$. For $-3$ only $v=1$ is possible, with $X=-2$ by the residue modulo 7. For $-27$, $1\le v\le4$ gives $X^2=-20,1,36,85$, retaining $(X,v)=(1,2),(-6,3)$ by the same residue. For $D_0=9$ we have $X>0$ and $v^2\le9\cdot7/14$, using $2v\sqrt7=\xi-9/\xi$. The choices $v=0,\pm1,\pm2$ give $X^2=9,16,37$ and the residue requires $X=3,v=0$.

Multiplication by $\epsilon^2=127+48\sqrt7$ preserves $X\bmod14$. One multiplication by $\epsilon$ sends $X$ to $8X+21v$. Testing the four reduced representatives gives exactly the parities of the exponents in the table. Large solutions use positive exponents. Conversely all sufficiently late entries of each sequence give a zero difference and hence a tie by Section 6. The reduced representations are distinct, and no two different tie positions can occur at the same order. Each sequence grows asymptotically as a positive constant times $\epsilon^{2j}$, proving the count. $\square$

## 8. Counting the minimizing antichains

For $m\le p\le q\le m+1$, let $T_{p,q}$ count $p$-by-$q$ arrays on $m$ named symbols in which every row and every column contains every symbol. The parameter $m$ is suppressed, and $\mathcal L_m=T_{m,m}$ counts Latin squares. Regard an array as the set of triples (symbol, row, column) specifying its entries. Write $b_j$ for the multiplicity of $j$ among $m,p,q$ and put

```math
g=m!p!q!\prod_j b_j! .
```

This is the order of the group permuting within the three parts and interchanging equally sized parts. Interchanging two parts of equal size preserves the class of arrays: after interchange the full projection onto the last two parts has size $pq$, the number of triples, so every cell again has exactly one entry.

**Theorem 13.** For all sufficiently large $n$, put $(m,p,q,u)=(x,y,z,u)$ for the unique minimizing sizes of the maximal antichain. The number $N_n$ of minimum maximal antichains of rank at most four on $[n]$, and their number $I_n$ up to relabeling, satisfy

```math
N_n=\frac{n!}{u!\,g}\,T_{p,q},\qquad
 I_n=(1+o(1))\frac{T_{p,q}}{g}.
```

For either $J_n=N_n$ or $J_n=I_n$, with natural logarithms,

```math
\log J_n=a^2 n^2\log n+a^2(\log a-2)n^2+O(n\log^2 n).
```

In both counting conventions the proportion whose only automorphisms are permutations of the large part tends to one.

More precisely, let $B_{p,q}$ be the number of arrays with a nonidentity symmetry of the three parts, and let $S_{p,q}$ count pairs of an array and one such symmetry. In the two unequal patterns

```math
\begin{aligned}
 B_{m,m+1}\sim S_{m,m+1}&\sim \binom{m+1}2\mathcal L_m,\\
 B_{m+1,m+1}\sim S_{m+1,m+1}&\sim 2\binom{m+1}2 T_{m,m+1}.
 \end{aligned}                                        \tag{F14}
```

The leading contribution comes from duplicating a row or a column. For ordinary Latin squares, scarcity of symmetries and the orbit encoding below are due to [McKay and Wanless, Section 7](https://arxiv.org/pdf/0909.2101#page=8). We include that case to treat all three shapes at once.

### Size of the array space

We use the following two classical permanent bounds. For a zero-one $m$-by-$m$ matrix with positive row sums $r_i$ the permanent is at most $\prod_i(r_i!)^{1/r_i}$. If all row and column sums are $k>0$, the permanent is at least $k^m m!/m^m$. Proofs are given below.

After $m-k$ rows of a Latin square have been filled, the incidence matrix of columns versus available symbols has all row and column sums $k$. Thus

```math
\mathcal L_m\ge (m!)^{2m}/m^{m^2}.
```

Any Latin square may be extended to the required shape by duplicating a row or a column as needed. For the upper bound, delete one occurrence of a repeated symbol from each row or column that has a repetition, marking all such occurrences before deleting. At most $2(m+1)$ cells are marked, and the residual array has distinct symbols wherever filled in each row and column. Keep the leading $m$-by-$m$ subarray. It has $h=O(m)$ holes. The positions of the holes and the original entries in the discarded cells can be recorded in $\exp(O(m\log m))$ ways.

For a fixed pattern of holes, fill the rows in order. When $m-k$ rows have been processed, each currently required column $j$ has at most $\min(m,k+h_j)$ available symbols, where $h_j$ is the total number of holes in that column. A hole in the current row can be given all $m$ symbols as options. Every legal partial row extends to a permutation for this count, since its unused symbols can be put in the holes and then forgotten. Write $f(k)=(k!)^{1/k}$, an increasing function. For column $j$ the product of factors from the upper permanent estimate over all rows is at most

```math
m^{h_j}\prod_{k=1}^m f(\min(m,k+h_j))
 \le m^{2h_j}\prod_{k=1}^m f(k).
```

The last comparison cancels the common factors, bounding each of at most $h_j$ additional factors by $m$. Consequently

```math
\frac{(m!)^{2m}}{m^{m^2}}\le T_{p,q}\le
 \exp(O(m\log m))\prod_{k=1}^m (k!)^{m/k}.
```

Using $\log(k!)=k\log k-k+O(\log(k+1))$ by integral comparison gives

```math
\log T_{p,q}=m^2\log m-2m^2+O(m\log^2 m).             \tag{F15}
```

### Symmetries

First fix a group element interchanging at least two of the parts. A fixed triple must pair a particular label of one part with its image in another part. There are at most $2(m+1)$ such triples, since any two entries of a triple determine at most two possible third entries. For an element preserving all parts but moving at least $m/4$ labels of one part, at least $m^2/4$ triples are moved, since each label occurs at least $m$ times. In either case there are at most $pq-m^2/8$ orbits on the triples of an invariant array for large $m$. Read the first unfilled cell in a fixed order, specify its symbol and then fill its entire orbit. This determines the array from at most one choice of symbol per orbit. Summing over at most $6((m+1)!)^3$ elements, the contribution to $S_{p,q}$ is

```math
\le \exp(O(m\log m))\,m^{pq-m^2/8+1}=o(\mathcal L_m).
```

For the remaining elements, fewer than $m/4$ labels move in each part. No symbol can move. Otherwise all occurrences of this symbol in fixed rows would have to be in moving columns, since an entry at a fixed row and column is fixed. More than $3m/4$ fixed rows require this symbol, while the moving columns can contain fewer than $m/2$ occurrences. Now consider a fixed column. The row permutation can only preserve this column by exchanging the two occurrences of the unique repeated symbol, if there is one. Thus it is the identity or a single transposition, the latter requiring $p=m+1$. The column permutation obeys the same restriction with $q$.

A column transposition alone requires identical columns. Deleting one of these leaves an array of the smaller shape, and conversely duplication always works. The same holds for a row transposition. These give exactly the right sides of (F14) in the count of pairs. In the shape $m,m$ neither transposition is possible. In the shape $m,m+1$ no two distinct column transpositions can work, since even one row has only one repeated symbol.

It remains to count simultaneous transpositions of both rows and columns for $p=q=m+1$. Fix the two pairs involved, say rows $i,i'$ and columns $j,j'$. Outside their intersection the respective rows and columns agree in pairs, and the two-by-two intersection has form


```math
\begin{pmatrix}x&y\\y&x\end{pmatrix}.
```

After deleting row $i'$ and column $j'$ we obtain an $m$-by-$m$ array in which every row except possibly $i$ and every column except possibly $j$ is a permutation. The exceptional row and column have the same multiset by counting the totals of each symbol. They are either permutations or each is missing $y$ and has the same repeated symbol $t$. In the first case at most $m\mathcal L_m$ arrays result, since the deleted entries are determined by the smaller array and $y$.

In the second case take the cells labeled $y,t$ as edges between their rows and columns. Each vertex has degree two. Every vertex has one incident edge of each kind except $i,j$, which both have two $t$'s. These two exceptional vertices are on the same cycle: on any component the number of $t$'s counted by the rows must agree with that counted by the columns, and each cycle has equally many of each kind of vertex. Exchange $y,t$ on one of the two paths between $i$ and $j$. All interior vertices retain one edge of each kind and the endpoints now have one of each. This produces a Latin square. Given the square, $y,t$ and one of the two paths on their cycle, the smaller array is recovered, and it determines the deleted entries using $y$. Thus the simultaneous transpositions together contribute only $m^{O(1)}\mathcal L_m$.

Finally $T_{m,m+1}\ge m!\mathcal L_m$ by appending any permutation column. Also $T_{m+1,m+1}\ge m!T_{m,m+1}$ by appending any row containing all symbols. Hence $S_{p,q}=o(T_{p,q})$, and the simultaneous case is negligible even compared with the single transpositions in the square shape $m+1,m+1$. Any overlap between a duplicated row and a duplicated column contributes to that simultaneous case. A single array has at most one duplicated pair in each direction. This proves both equivalences in (F14).

### Returning to antichains

The graph of selected pairs determines the four classes as its components. The large class is distinguished by its size. There are $n!/(u!g)$ partitions with equal-size parts unordered. For each such partition choose any fixed ordering of the small parts respecting their sizes. The array is then recovered uniquely from the missing triples. Every permutation of $D$ preserves the family. All other symmetries, modulo those permutations, are exactly the stabilizer of the array under the group of order $g$. This proves the labeled count. For the orbit count, summing stabilizer sizes over arrays gives $g$ per orbit by orbit-stabilizer, so $I_n=(T_{p,q}+S_{p,q})/g$. The number of orbits having a nonidentity stabilizer is at most $2S_{p,q}/g$, since a stabilizer of size at least two has at least half its elements nonidentity. The conclusions now follow from (F15), $m=an+O(1)$, and $\log(n!)=O(n\log n)$. $\square$

### The permanent estimates used above

For completeness, we give the arguments for both bounds. The permanent is the sum over permutations of the products of the entries selected by that permutation.

For the upper bound use [Radhakrishnan's entropy argument](https://doi.org/10.1006/jcta.1996.2727) for Brégman's theorem. If the set of admissible permutations is nonempty, choose one uniformly. Reveal its images in a random order of the rows, independent of the permutation. For any fixed row order, the negative logarithm of the probability of the permutation is the sum of the negative logarithms of the successive conditional probabilities, by multiplication. At a given step the conditional mean of this summand is at most $\log R$ if $R$ allowed images remain, by concavity of the logarithm applied to their reciprocal probabilities on the support. For each fixed permutation, the $r_i$ rows using images allowed at row $i$ include $i$ itself, and its relative position among these rows is uniform. Thus the number remaining when $i$ is exposed is uniform on $1,\ldots,r_i$. Taking expectations proves the upper bound.

For the lower bound use the polynomial method of [Gurvits](https://arxiv.org/abs/math/0504397) for the van der Waerden permanent theorem of Egorychev and Falikman. Divide the matrix by $k$ to get a doubly stochastic matrix $M$. The product of its row forms

```math
p(z)=\prod_{i=1}^m\sum_j M_{ij}z_j
```

is nonzero when all variables have positive imaginary parts. It is homogeneous of degree $m$ with nonnegative coefficients, and $\operatorname{cap}(p):=\inf_{z_j>0}p(z)/\prod_j z_j\ge1$ by weighted arithmetic-geometric means and the column sums.

We recall the elementary closure facts needed for the induction. A coefficientwise limit of polynomials of bounded degree nonvanishing on the product of upper half-planes is either identically zero or nonvanishing there. Otherwise restrict to a small complex disk on a line through a zero where the limit is not identically zero. On a disk centered at zero, every approximating univariate polynomial nonvanishing in the disk has modulus at most $2^{\deg p}$ times its modulus at the center, by factoring into linear terms and using that the roots are outside the disk. Passing to the limit gives a contradiction. Here the exponent may be replaced by any common degree bound.

For a polynomial with this property, specialization of one variable at a real number preserves it up to the zero polynomial, by taking limits from above. The same holds for a partial derivative. In fact, for degree $l>0$ in the last variable the leading coefficient is nonvanishing at all upper-half-plane choices of the other variables, by substituting $iT$, dividing by $(iT)^l$ and letting $T\to\infty$. For each such choice the logarithmic derivative in the last variable has negative imaginary part in the upper half-plane, being a sum of reciprocals of differences from roots in the closed lower half-plane. This gives the derivative assertion.

Suppose now that $p$ has $j\ge2$ variables, degree $j$, the stated homogeneity and nonnegativity, the nonvanishing property and positive capacity. Put $p_1=\partial_jp|_{z_j=0}$. Fix positive real values of the first $j-1$ variables and denote their product by $Z$. The resulting univariate $h(t)=p(z_1,\ldots,z_{j-1},t)$ has all roots real nonpositive by specialization, conjugation and positivity. Also $h(t)\ge t Z\operatorname{cap}(p)$ for $t>0$. If $h(0)=0$, let $t\downarrow0$ after division by $t$. Otherwise write $h(t)/h(0)$ as a product of $j$ factors $1+b_i t$ with $b_i\ge0$, padding by ones. Then

```math
t Z\operatorname{cap}(p)\le
 h(0)\left(1+\frac{t h'(0)}{j h(0)}\right)^j.
```

Here $h'(0)>0$, since the positive lower bound excludes a constant $h$. Substitution of $t=jh(0)/((j-1)h'(0))$ gives in both cases

```math
h'(0)\ge Z\operatorname{cap}(p)\left(\frac{j-1}{j}\right)^{j-1}.
```

Thus $p_1$ is nonzero, satisfies the same hypotheses in $j-1$ variables and has at least the corresponding fraction of the capacity. Iterating extracts the coefficient of $z_1\cdots z_m$, which is the permanent of $M$. The product of the factors is $m!/m^m$. Restoring the $k$'s proves the lower bound.
