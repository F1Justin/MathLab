# The exact rank-four minima for large orders

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

We continue [the stability argument for rank four](LATIN.md) for the problem of [Horn, Paprzycki and Walsh, Question 3](https://arxiv.org/pdf/2612.22488v1#page=21). With ground set $[n]$, put $F_0(n)=t(n,4)$ for the minimum sum of layer densities of a cover of the four-sets by nonempty sets of size at most four. Put $F_1(n)=L_{n,4}$ for the minimum sum of layer densities of a maximal antichain of rank at most four. Maximality refers to the full Boolean lattice. The parameters are

```math
\begin{aligned}
 a&=(\sqrt7-2)/3,\qquad d=1-3a,\qquad A=4/3+2a,\\
 \beta_e&=12a^2+e\big((16d-4)a-24a^2\big),\qquad
 r_e=3an-\beta_e/(2A) \quad(e=0,1).
 \end{aligned}
```

For an integer $r$ split $r$ into three integers $m_1\le m_2\le m_3$ as equally as possible. Put $D=n-r$. Define

```math
G_e(r)=
 \frac{\sum_{i=1}^3\binom{m_i}2+\binom D2}{\binom n2}
  +\frac{m_1m_2m_3}{\binom n3}
  +e\left(\frac D{\binom n4}-\frac1{\binom n3}\right)m_2m_3.           \tag{1}
```

**Theorem.** For every sufficiently large $n$ and $e=0,1$,

```math
F_e(n)=\min\{G_e(\lfloor r_e\rfloor),
                                 G_e(\lceil r_e\rceil)\}.             \tag{2}
```

All minimizers arise as follows. Take any minimizing choice in (2) and four classes of sizes $m_1,m_2,m_3,D$. Select all within-class pairs and the triples of type $123$, meaning one vertex in each of the first three classes. For $e=0$ this finishes the construction.

For $e=1$, delete $m_2m_3$ triples of type $123$ whose projections onto **each** two small classes cover all cross pairs of those classes. Add every extension of a deleted triple by a vertex of class 4. Equivalently, choose an $m_2$ by $m_3$ array over the first class in which every symbol occurs in every row and every column. The entry at $(j,k)$ specifies the deleted triple at that pair. In the equal-size case these arrays are exactly the Latin squares.

The threshold in this result is not made explicit. The proof gives the entire structure for large $n$ from the qualitative stability gap. We also determine the residual rounding oscillations below.

## 1. Competitors with prescribed sizes

Until the last step allow any positive integers

```math
m_1\le m_2\le m_3,\qquad m_i=an+O(1),\qquad
 D=n-\sum_{i=1}^3m_i=dn+O(1).
```

We still use the right side of (1) for their cost. The family for $e=0$ covers every four-set. For $e=1$ the array exists, since taking $(j+k)\bmod m_1$ with indices starting at zero works. After the change the family is an antichain. The only four-sets that lost coverage are the extensions now selected. Every triple with no selected subset is either a deleted triple or of type $ij4$ for two distinct small classes $i,j$. Each of these triples belongs to a selected extension by the projection property. Every cross pair is likewise in a selected extension. This proves maximality and establishes (1) as a competing cost at the **same** sizes.

## 2. The size of the exceptions

Take any optimum. For large $n$ the empty set alone is too expensive. Both kinds of optima are covers of the four-sets with pairwise incomparable members. For the covering optimum, any member containing a smaller one could be dropped at a saving. For a maximal antichain, comparability with every four-set gives coverage since the rank is at most four. In particular every four-set with no selected proper subset is selected.

We recall exactly what is needed from [the stability estimate and its Section 6](LATIN.md). One can partition the vertices into four classes of the sizes above. No singleton is selected. The number of exceptional pairs, namely selected cross pairs or unselected within-class pairs, is $O(1)$. There are only $O(n)$ selected triples outside type $123$. These facts are given there for $e=1$. For $e=0$ they follow from the same inequality (11) there by dropping its nonnegative term $\kappa W$, absorbing the size error into half the term $c'R$, and comparing with the covering upper bound. This gives $R=O(n^{-2})$ in that case too. The uniform vertex masses then exclude every singleton and exceptional vertex, and give the stated counts. The order of the three small classes can be chosen freely.

Use counts rather than densities and multiply all costs by $N=\binom n4$. A pair and a triple now cost

```math
p=\frac{(n-2)(n-3)}{12},\qquad q=\frac{n-3}{4},
```

respectively. Let $P_s$ count selected cross pairs between small classes and $P_d$ selected cross pairs to class 4. Let $Z$ count the selected triples of types $124,134,234$. Let $H$ count missing triples of type $123$ that contain no selected pair. At most $m_3 P_s$ further triples of type $123$ are missing. The number of selected four-sets of type $1234$ is at least

```math
D H - m_2m_3P_d - m_3 Z,                            \tag{3}
```

since these are all possible obstructions when the $H$ triples are extended.

For each unselected within-class pair $b$ use the following disjoint contributions $B_b$.

* Charge $-p$ for the missing pair and $q$ for each selected triple consisting of $b$ and a vertex of another class.
* Charge one for each selected four-set with exactly three classes represented, including class 4, whose repeated pair is $b$.

All other unused terms are nonnegative. Let $G$ be (1) evaluated at the present sizes, even before balancing. Combining the counts gives

```math
\begin{aligned}
 N(F_e(n)-G)\ge{}&
 (p-qm_3)P_s+(p-m_2m_3)P_d+(q-m_3)Z\\
 &+(D-q)(H-e m_2m_3)+\sum_b B_b .                                     \tag{4}
 \end{aligned}
```

The first two coefficients are positive of order $n^2$ and the next is positive of order $n$. Also $D-q>0$. For maximality the possible saving from $H<m_2m_3$ still has to be paid for.

## 3. Charging a single projection

Let $E_4$ consist of vertices of class 4 incident with an exceptional pair and write $D'=D-|E_4|=D-O(1)$. If $b$ is in class 2 or 3 let $U_b$ be the number of four-sets charged to $B_b$ of type $2234$ or $2334$, respectively. For all other $b$ put $U_b=0$.

Assume $e=1$. Take every pair between classes 2 and 3 outside the projection of the $H$ triples. There are at least $m_2m_3-H$ such pairs. Extend each by all $D'$ retained vertices of class 4. At most $D' P_s$ triples have a selected pair, and at most $Z$ triples are themselves selected. Each remaining triple must extend to a selected four-set by maximality. Extension by class 1 is impossible by the definition of the projection. Extension by class 4 would repeat a class at a retained vertex, which is impossible as well. A four-set with class 2 or 3 repeated accounts for at most two of the triples. Thus

```math
D'(m_2m_3-H)\le D' P_s+ Z+2\sum_b U_b .              \tag{5}
```

Discarding the exceptional class-4 vertices only in this count is important. Repeated pairs in class 4 cannot replace a missing projection throughout class 4.

Use (5) in (4) for $e=1$. For $e=0$ simply drop $(D-q)H$. The lower bound becomes

```math
\begin{aligned}
 N(F_e(n)-G)\ge{}&
 (p-qm_3-e(D-q))P_s+(p-m_2m_3)P_d\\
 &+\left(q-m_3-e\frac{D-q}{D'}\right) Z
  +\sum_b\left(B_b-2e\frac{D-q}{D'}U_b\right).                        \tag{6}
 \end{aligned}
```

The first three coefficients still have strictly positive leading terms. In particular, a triple paid for directly in (5) cannot offset its own cost.

## 4. Each unselected within-class pair is costly

Fix such a pair $b$ in class $i$. For each $j\ne i$ let $u_j$ be the fraction of class $j$ vertices that do not form a selected triple with $b$. Write $m_4=D$. For distinct $j,k$ different from $i$ with $4\in\{i,j,k\}$ there are at least

```math
m_jm_k u_j u_k-O(n)
```

selected four-sets of type $iijk$ through $b$. Indeed, among the indicated choices a selected cross pair spoils at most $n$ choices per pair. Any remaining obstructing triple uses just one endpoint of $b$ and has three distinct classes including class 4. There are only $O(n)$ such triples in total, each spoiling at most one choice for this fixed $b$.

Every counted four-set has positive net coefficient in (6), since even for one counted by $U_b$ the coefficient is at least

```math
1-2(D-q)/D' = c+o(1),\qquad c=1/(2d)-1>0 .
```

We divide the summand for $b$ by $n^2$ in what follows. The errors below are uniform $o(1)$.

If $i$ is small write $u,v$ for the fractions at the other small classes, with $v$ at class 3 if $i=2$ and at class 2 if $i=3$. For $i=1$ choose either order. Write $h=u_4$. A lower bound, using the smaller coefficient on the second term even if $U_b=0$, is

```math
-\frac1{12}+\frac a4(2-u-v)+\frac d4(1-h)+ad h(u+cv)+o(1).
```

At $h=0$ its minimum without the error is $d/4-1/12>0$. At $h=1$ the coefficient of $u$ is positive and that of $v$ is negative since $cd=1/2-d<1/4$. The minimum is

```math
a(3/4-d)-1/12>0.0018.
```

Linearity in $h$ suffices between these endpoints. For $i=4$ the corresponding bound is

```math
-\frac1{12}+\frac a4\sum_{j=1}^3(1-u_j)
                           +a^2\sum_{1\le j<k\le3}u_j u_k+o(1).
```

It suffices by multilinearity to check $l=0,1,2,3$ ones at a vertex of the cube. All four values $-1/12+a(3-l)/4+a^2\binom l2$ exceed $0.016$. The strict numerical comparisons follow already from $0.21525<a<0.21526$ and $0.35422<d<0.35425$.

Section 1 gives $F_e(n)\le G$. Inequality (6) now forces $P_s=P_d=Z=0$ and leaves no unselected within-class pairs. In particular there are no selected triples with a repeated class. For $e=1$ the argument of (5) forces **every** pair between classes 2 and 3 to occur in the projection, so $H\ge m_2m_3$. The same argument applies to all three projections. For either $e$, (4) yields $H=e m_2m_3$. All selected four-sets are exactly the extensions of these missing triples, and for $e=1$ each pair of classes 2 and 3 occurs exactly once among the deleted triples. This proves the asserted description before optimizing the sizes.

## 5. Balancing and rounding

If $m_3-m_1\ge2$, move one vertex from class 3 to class 1. In the first two terms of (1) the saving is

```math
(m_3-m_1-1)\left(\frac1{\binom n2}-\frac{m_2}{\binom n3}\right)>0.
```

If $m_1=m_2$, the product of the largest two small sizes increases from $m_2m_3$ to $(m_2+1)(m_3-1)$. The array cost therefore increases by

```math
e\,\frac{D-q}{N}(m_3-m_1-1).
```

This is strictly smaller than the saving, since $p-qm_2=\Theta(n^2)$ while $D-q=O(n)$. If $m_1<m_2$ the top product cannot increase. Hence the optimum is balanced at fixed sum $r$.

To complete the calculation write $S=3a^2+d^2$, $C=S+6a^3$, and define

```math
\begin{aligned}
 c_e&=S-1+18a^3+e(24d-6)a^2,\\
 h_e&=S-1+42a^3+e(144d-18)a^2,\\
 \delta_e(j)&=\frac d3 j(3-j)+e(8d-2)a j,\qquad j=0,1,2 .
 \end{aligned}
```

For $r=3an+z$, $z=O(1)$, and $j=r\bmod 3$, expansion of (1) gives

```math
G_e(r)=C+\frac{c_e}{n}
    +\frac{h_e+\beta_e z+A z^2+\delta_e(j)}{n^2}+O(n^{-3}).            \tag{7}
```

For details, at equal real sizes $r/3$ the pair contribution to the coefficient of $n^{-2}$ is $S-1+(2a-2d)z+4z^2/3$. The triple contribution is $42a^3+18a^2 z+2a z^2$. The array correction contributes $e((144d-18)a^2+((16d-4)a-24a^2)z)$. The terms linear in $z$ at order $1/n$ cancel by $d=a+3a^2$. For balancing, the three displacements from $r/3$ sum to zero and have squared sum $j(3-j)/3$. Their contributions from pairs and triples give $1-3a=d$ times that sum. Finally $m_2m_3-(r/3)^2=an j/3+O(1)$, giving the other term of $\delta_e$.

Complete the square to replace $A z^2+\beta_e z$ by $A(r-r_e)^2-\beta_e^2/(4A)$. We have $0\le\delta_e(j)<0.6$ and $A/4+0.6<A$. So the nearest integer beats every integer outside the floor and ceiling for all sufficiently large $n$, using (7) uniformly in the bounded range forced by stability. This proves (2). $\square$

## 6. Rounding is visible in the next term

Define the continuous function of period three

```math
\Phi_e(x)=\min_{k\in\mathbb Z}
        \{A(k-x)^2+\delta_e(k\bmod 3)\}.
```

In particular,

```math
F_e(n)=C+\frac{c_e}{n}+
       \frac{h_e-\beta_e^2/(4A)+\Phi_e(r_e)}{n^2}+O(n^{-3}).             \tag{8}
```

This term cannot be replaced by a constant coefficient of $1/n^2$. The function has value zero at 0 and is positive at $1/2$. The arguments $r_e$ are uniformly distributed modulo three since $a$ is irrational.

More precisely, the residues $j$ of the optimal total small-class size have natural densities

```math
\frac13\left(1+
    \frac{\delta_e(j+1)+\delta_e(j-1)-2\delta_e(j)}{2A}\right)
```

with indices modulo three, for **any** choice at a tie. To see this, between consecutive integers $k,k+1$ the two quadratics cross at

```math
k+\frac12+\frac{\delta_e(j+1)-\delta_e(j)}{2A},
                \qquad j=k\bmod 3 .
```

No other integer can win. By (7) the exact choice agrees off arbitrarily small fixed neighborhoods of these boundaries for all sufficiently large $n$. Uniform distribution gives the lengths between successive crossings divided by three, and gives density zero to ties. In particular, equal small-class sizes occur with positive density, and each of the two unequal patterns also occurs with positive density.
