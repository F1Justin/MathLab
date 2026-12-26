# Separable permutations with prescribed cells

How many separable permutations contain a given partial permutation? The formula here allows the prescribed points to have arbitrary relative order. It keeps track of both position gaps and value gaps. When all marks are fixed points, taking a constant term recovers the tree formula in [Zixuan He's abstract](https://api.datacite.org/dois/10.5281/zenodo.24665800) for [Vatter's Problem 4.4](https://arxiv.org/pdf/2602.16355v4#page=19). The proof also gives an inclusion–exclusion formula for an arbitrary board of forbidden cells.

## 1. Two sets of gaps

Fix $j\ge1$ prescribed cells $(a_i,b_i)$, in increasing order of position $1\le a_1<\cdots<a_j\le n$. The values $b_i\in[n]$ must be distinct. Write the increasing rearrangement of the values as $b_{(1)},\ldots,b_{(j)}$, and let $b_i=b_{(\beta_i)}$. Add endpoints 0 and $n+1$ to the position and sorted value lists. Define

```math
g_r=a_{r+1}-a_r-1,\qquad h_r=b_{(r+1)}-b_{(r)}-1
 \qquad (0\le r\le j).
```

We seek the number of permutations avoiding $2413,3142$ with $\sigma(a_i)=b_i$ for all $i$.

Use the ordinary series

```math
T(z)=\frac{1+z-\sqrt{1-6z+z^2}}4,\qquad U(z)=(1-T(z))^{-1}.
```

A nonempty separable permutation has a unique ordered tree with internal arities at least two. Internal signs alternate along edges. A positive vertex takes a direct sum of its children, a negative vertex a skew sum. For a prescribed starting sign, the tree of one leaf is included once. Thus $T=z+T^2/(1-T)$ counts trees with a prescribed starting sign and $U$ counts lists of those trees.

For completeness, the inversion graph of an avoiding permutation contains no induced four-vertex path. Among the six four-point patterns with three inversions only the two forbidden patterns give a path. A connected graph on at least two vertices without such a path has disconnected complement. For the induction, the case of two vertices is immediate. Otherwise remove a leaf of a spanning tree, preserving connectivity. If the full complement were connected, the removed vertex would have a nonneighbor in the graph in each component of the smaller complement. In one component it also has a neighbor. Two consecutive vertices on a complement path where adjacency to the removed vertex changes, together with the removed vertex and a nonneighbor from another component, induce a four-vertex path. This proves the induction. Components of a disconnected inversion graph are consecutive blocks, since a position between the endpoints of an inversion is adjacent to at least one endpoint. Their values increase between blocks. Reversing values gives the skew case from the complement. These two splits are mutually exclusive, and taking the full component decomposition recursively gives uniqueness. Conversely the forbidden patterns admit neither split.

## 2. The finite formula

Use variables $x_0,\ldots,x_j$ for the position gaps and $y_0,\ldots,y_j$ for the value gaps. Sum over ordered rooted trees with leaves $1,\ldots,j$ in order and no unary vertices. Retain only trees satisfying both rules below.

* The descendant leaves of each vertex form a position interval $[l,r]$ whose $\beta$-values form an interval $[u,v]$.
* At each branching vertex the child value intervals in left-to-right order are increasing (sign $+$) or decreasing (sign $-$). The signs at adjacent branching vertices of this smaller tree need not alternate.

For each vertex $w$, including leaves, use its own four endpoints to define

```math
A_w^+=U(x_{l-1}y_{u-1})U(x_ry_v)-1,\qquad
 A_w^-=U(x_{l-1}y_v)U(x_ry_{u-1})-1,\qquad
 D_w=1-A_w^+ A_w^- .
```

These are series with $D_w(0)=1$. Write $s$ for the sign of a branch at $w$ and $p$ for the sign of its parent when present. Give each vertex the factor $B_w/D_w$, where

```math
B_w=
 \begin{cases}
 (1+A_w^+)(1+A_w^-), &\text{root leaf},\\
 1+A_w^{-p}, &\text{nonroot leaf},\\
 1+A_w^{-s}, &\text{root branch},\\
 1, &\text{nonroot branch with }p\ne s,\\
 A_w^{-s}, &\text{nonroot branch with }p=s.
 \end{cases}
 \tag{P1}
```

A superscript $-s$ means the opposite sign.

Each branch also contributes one list factor for each gap between or outside its children. If the children have intervals $[l_i,r_i]$ and $[u_i,v_i]$, $1\le i\le m$, use

```math
J_w=
 \begin{cases}
 U(x_{l-1}y_{u-1})\prod_{i=1}^m U(x_{r_i}y_{v_i}),&s=+,\\
 U(x_{l-1}y_v)\prod_{i=1}^m U(x_{r_i}y_{u_i-1}),&s=- .
 \end{cases}
 \tag{P2}
```

Set $J_w=1$ at a leaf.

**Theorem.** The required number is

```math
\left[\prod_{r=0}^j x_r^{g_r} y_r^{h_r}\right]
 \sum_{\tau}\prod_{w\in\tau} \frac{B_w J_w}{D_w}.
 \tag{P3}
```

In particular an incompatible pattern gives an empty sum. For $j=0$ the count is $[z^n]\big(1+2T(z)-z\big)$, including the empty permutation.

**Proof.** Mark the specified leaves in the full alternating tree. Delete every subtree containing no mark, recording the deleted lists at each retained vertex. Suppress vertices having just one marked child, including those above the first branch. The resulting tree satisfies both rules because the full child blocks are intervals in both coordinates. The signs at its branches are forced by the marked pattern.

At a retained branch, the $m+1$ lists of unmarked children have precisely the gaps in (P2). An unmarked subtree of size $a$ contributes $(x_r y_t)^a$ in position gap $r$ and value gap $t$. At a suppressed vertex, the two lists on either side of the unique marked child cannot both be empty. Their generating function is $A_w^+$ or $A_w^-$, with the same marked intervals as the vertex $w$ below the chain.

The suppressed signs alternate. At a nonroot branch an even chain is required for opposite endpoint signs and an odd chain for equal signs. Their sums are $1/D_w$ and $A_w^{-s}/D_w$. With only one endpoint sign imposed the empty and all even chains give $1/D_w$, and odd chains give the opposite-sign factor divided by $D_w$. Above a single marked leaf neither endpoint fixes a sign. Each positive even length now has two orders, each odd length has two initial signs and length zero occurs once. The sum is

```math
1+\frac{A_w^++A_w^-+2A_w^+A_w^-}{D_w}
 =\frac{(1+A_w^+)(1+A_w^-)}{D_w}.
```

This proves (P1). Conversely, insert the chosen alternating chains and lists. All adjacent internal signs alternate, each restored vertex has at least two children, and each list belongs to a specified gap in both coordinates. The coefficient conditions force exactly the prescribed cells. The two operations are inverse since the original permutation has a unique signed tree and the prescribed positions determine its marks uniquely. Each suppressed vertex costs at least one unmarked leaf, so every coefficient involves finitely many choices. $\square$

**Example.** Prescribe $\sigma(1)=2,\ \sigma(2)=4$ for $n=4$. The gaps are $(0,0,2)$ and $(1,1,0)$. Set $x_0=x_1=y_2=0$. The only tree is a positive binary root with two leaves. Its surviving weight is $U(x_2y_0)U(x_2y_1)$, with coefficient 1 at $x_2^2y_0y_1$. The two completions are $2413$ and $2431$, of which only $2431$ is separable.

For a mixed-sign example, prescribe the first three values $2,4,1$ for $n=4$. Their relative order is $231$. The only reduced tree is a negative root with a positive left branch and a right leaf. Only $x_3,y_2$ can be nonzero. Every list factor and every chain factor then equals 1, so the coefficient of $x_3y_2$ vanishes. Indeed the forced fourth value 3 gives $2413$.

**Forbidden boards.** Let $C(S)$ denote (P3) for a partial permutation $S$, zero for incompatible cell constraints, and the unmarked count for $S=\varnothing$. With required cells $S$ and forbidden cells $F$ the answer is $\sum_{A\subseteq F}(-1)^{|A|}C(S\cup A)$. This follows by expanding the avoidance indicators. It is a finite expression and can be exponential in the number of constraints.

## 3. From gaps to Vatter's generating function

For increasing marks $\beta_i=i$, let $G_j(\mathbf x,\mathbf y)$ denote the sum in (P3). Introduce Laurent variables $q_i$ and size variable $z$. Substitute

```math
x_r=z\prod_{i>r}q_i^{-1},\qquad y_r=\prod_{i>r}q_i .
```

The exponent of $q_i$ is $\sum_{r<i}(h_r-g_r)=b_i-a_i$. Each unmarked leaf contributes one power of $z$. At each degree all Laurent supports are finite. Marking a subset of the hits on an arbitrary fixed displacement $d$ therefore gives

```math
\begin{aligned}
 &1+\sum_{n\ge1}z^n\sum_{\sigma\in\operatorname{Av}_n(2413,3142)}
        (1+t)^{\#\{i:\sigma(i)-i=d\}}\\
 &\qquad=1+2T(z)-z+\sum_{j\ge1}(tz)^j
       [q_1^d\cdots q_j^d]G_j(\mathbf x,\mathbf y).
 \end{aligned}
 \tag{P4}
```

Every such selection has increasing values, and every term with the given exponents selects precisely a subset of the hits. At degree $n$ only $j\le n$ occurs. Setting $t=-1,d=0$ gives the ordinary generating function of separable derangements.

In (P4) all branches have sign $+$. For a vertex on $[l,r]$, put $Q=\prod_{i=l}^r q_i$. The factors simplify to

```math
A^+=U(z)^2-1,\quad A^-=U(zQ)U(z/Q)-1,\quad
 J=U(z)^{m+1}\ \text{at a branch of arity }m.
```

The four possible numerators in (P1) are $(1+A^+)(1+A^-)$ for a root leaf, $1+A^-$ for a nonroot leaf or a root branch, and $A^-$ for a nonroot branch. This identifies the specialization term by term with [He, DataCite metadata, 30 November 2026](https://api.datacite.org/dois/10.5281/zenodo.24665800). The formula for fixed points is credited to that abstract. The present argument supplies the two-coordinate extension and a direct proof. See also [the marked-tree proposal in trureturing](https://github.com/the-omega-institute/trureturing/issues/44516).

## 4. Finite checks

For the single-diagonal specialization we compared direct enumeration by the two forbidden patterns against the marked-tree expansion for every $1\le n\le8,\ -n\le d\le n,\ 0\le j\le n$. For a direct hit histogram $N_l$ the marked coefficient is $\sum_l N_l\binom lj$. Binomial inversion recovered each histogram. The following rows give the main diagonal, starting at zero hits.

| Size | All separable | Counts by number of fixed points |
|---:|---:|:---|
| 1 | 1 | 0, 1 |
| 2 | 2 | 1, 0, 1 |
| 3 | 6 | 2, 3, 0, 1 |
| 4 | 22 | 7, 8, 6, 0, 1 |
| 5 | 90 | 30, 29, 20, 10, 0, 1 |
| 6 | 394 | 124, 136, 78, 40, 15, 0, 1 |
| 7 | 1,806 | 560, 588, 396, 170, 70, 21, 0, 1 |
| 8 | 8,558 | 2610, 2732, 1814, 936, 325, 112, 28, 0, 1 |

The computational check concerns (P4). The proof of (P3) is combinatorial, with the two four-letter examples above as hand checks. OpenAI Codex generated and internally checked the arguments. No human review or Lean verification is claimed.
