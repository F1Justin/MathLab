# The cost of maximality at rank four

*Candidate proof generated and internally checked by OpenAI Codex. Independent review is welcome.*

For a family of nonempty sets of sizes at most four on $[n]$, write its weight as the sum of its densities in the four layers. Let $t(n,4)$ be the minimum weight to cover every four-set by an included subset. Let $L_{n,4}$ be the minimum over antichains maximal in the full Boolean lattice whose members have size at most four. We use [the rank-four constant theorem](rank4.md) and the notation of [the covering reduction](rank.md). The problem comes from [Horn, Paprzycki and Walsh, Question 3](https://arxiv.org/pdf/2612.22488v1#page=21).

Put

```math
a=(\sqrt7-2)/3,\quad d=1-3a,\quad C=7a^2,\quad
 S=3a^2+d^2,\quad B=6a^3,\quad \lambda=2d.
```

In particular $d=a+3a^2$, $C=S+B$ and $2S+3B=\lambda$.

**Theorem.** As $n$ tends to infinity,

```math
\begin{aligned}
 t(n,4)&=C+\frac{-1+S+3B}{n}+O(n^{-2}),\\
 L_{n,4}&=C+\frac{-1+S+3B+(24d-6)a^2}{n}+O(n^{-2}).
 \end{aligned}                                                     \tag{1}
```

The extra cost of maximality is $(24d-6)a^2/n+O(n^{-2})$, with positive leading coefficient $0.115923\ldots$.

There is also a structural conclusion. Every minimizing maximal antichain, for all sufficiently large $n$, has no singletons. Its vertices admit a partition into classes of sizes $an+O(1),an+O(1),an+O(1),dn+O(1)$, respectively. Label the classes $1,2,3,4$ in that order. We write $123$ for a triple with one vertex in each small class.

* All but $O(1)$ pairs follow the rule of selecting exactly the pairs within classes.
* There are $a^2 n^2+O(n)$ missing triples of type $123$, and only $O(n)$ selected triples of other types. Between each two small classes, all but $O(n)$ pairs occur in exactly one missing $123$. Even the total incidence excess above one is $O(n)$.
* The four-sets differ in $O(n^2)$ places from all extensions of the missing $123$ by one vertex of the fourth class.

Thus a Latin square supplies the first correction, and a near-complete incidence pattern of this kind is forced at the optimum. No extension of a partial Latin square to an exact one is asserted.

## 1. Upper bounds

Take three classes of the same size $m=an+O(1)$ and a fourth of size $n-3m$. Select the within-class pairs and the triples $123$. This covers all four-sets. Its weight is

```math
\frac{3m(m-1)+(n-3m)(n-3m-1)}{n(n-1)}+\frac{m^3}{\binom n3}.
```

The derivative of $3x^2+(1-3x)^2+6x^3$ at $a$ is zero. Thus rounding costs only $O(n^{-2})$, and expansion gives the first upper bound of (1).

For maximality, index each small class by residues modulo $m$. Delete the $m^2$ triples $(i,j,i+j)$ and take all their extensions by a vertex of class 4. The resulting family is an antichain and covers every four-set. A triple with no selected subset is either deleted or of type $ij4$ for distinct small classes $i,j$. Every such triple lies in one of the extensions, since any two entries determine the third. Every cross-class pair lies in an extension as well. This proves maximality. The weight change is

```math
-\frac{m^2}{\binom n3}+\frac{m^2(n-3m)}{\binom n4}
             =\frac{(24d-6)a^2}{n}+O(n^{-2}).
```

## 2. A weighted formulation

Give the vertices of a finite cover arbitrary masses summing to 1. Keep only minimal sets. Collect the singleton vertices into a special part of mass $w$. On the remaining ordinary vertices let $P$ be the symmetric relation of selected pairs, including **all loops**. Write $\mathcal B$ for the selected triples, which contain no pair in $P$. Let $\mathcal U$ be all four-sets containing no selected pair or triple. On ordinary vertices these are exactly the selected four-sets. The cost is

```math
F=w+S_2+S_3+S_4 ,
```

where $S_j$ denotes ordered mass in layer $j$. Thus $S_2$ sums products over $P$ including the diagonal, $S_3$ is six times the sum of products on $\mathcal B$ and $S_4$ is 24 times that on $\mathcal U$. The fixed-rank theorem gives $F\ge C$ also with the off-diagonal pairs allowed, by [Section 1 of its proof](rank4.md). We use $\|{\cal E}\|$ for the sum of mass products over an **unordered** family $\mathcal E$.

For a partition of the ordinary vertices into four classes with masses $s_i$, put $p=(a,a,a,d)$. Define

```math
\begin{aligned}
 \rho&=w+\sum_i(s_i-p_i)^2+\text{ordered pair disagreement},\\
 E&=\rho+\text{ordered triple disagreement}+S_4 .
 \end{aligned}
```

The comparisons are with all within-class pairs and all $123$ triples. Disagreement is the ordered mass of the symmetric difference. Always choose a partition minimizing $\rho$, breaking ties arbitrarily. In particular $\rho$ depends only on the pair relation, singleton part and masses. It is continuous in the masses for a fixed finite pattern, including when some of them vanish.

A **required triple** will mean a triple of types $124,134,234$ with no selected subset. For a specified set of good ordinary vertices count only required triples entirely on those vertices. Define

```math
W=\sum_{U\in\mathcal U}\left(\prod_{v\in U}x_v\right)
       \#\{\text{good required triples in }U\},\qquad
 \kappa=8-2/d>0,                                                    \tag{2}
```

where $x_v$ is the mass of a vertex. At uniform masses, maximality will give a lower bound for $W$. A set of type $1234$ on good vertices contributes three incidences. A set with exactly three good vertices contributes one if they form a required triple.

**Stability estimate.** There exist absolute positive constants $c,c',K$ such that for all $F$ sufficiently close to $C$,

```math
F-C\ge c E.                                      \tag{3}
```

One can choose the good vertices, writing $b$ for the total mass of the other ordinary vertices, so that

```math
\begin{aligned}
 R&=w+b+\sum_i(s_i-p_i)^2+
       \text{ordered pair disagreement on good vertices}\\
   &\hspace{12mm}+6\|\{\text{selected good triples other than }123\}\|,\\
 F-C&\ge c'R+\kappa W-K E^2 .                                      \tag{4}
 \end{aligned}
```

A good set or tuple here has all its vertices good. We first prove (3)–(4) near the four-class pattern, then show that no other pattern can approach the minimum.

## 3. Detecting exceptional vertices

We work along arbitrary sequences with $\rho\to0$ and $F\to C$. First $E\to0$. Let $M$ be the mass of missing $123$ and $Z$ the mass of other chosen triples, both unordered. Among $1234$ sets, extending each missing $123$ by class 4 gives mass $s_4 M$. Except for an error of at most a constant times the cross-class pair mass, all extensions either belong to $\mathcal U$ or contain one of the other selected triples. Each such triple accounts for at most $(a+o(1))$ times its mass in extensions. Hence, with $F_0(s)=\sum s_i^2+6s_1s_2s_3$,

```math
F\ge F_0(s)+(24d-6-o(1))M+(6-24a-o(1)) Z-o(1).
```

Both coefficients are positive, so $M,Z\to0$, and the identity for $F$ gives $S_4\to0$.

For each vertex $v$ sample four independent representatives, one from each class according to its normalized masses. Call class $i$ paid if $v$ and its representative are in $P$, and let $I$ be the other classes. Put an edge $ij$ on $I$ when $v$ and the two representatives form a selected triple. Use the loop convention even if a representative equals $v$. A type consists of the paid classes and this graph $J$. It is a **copy of class $i$** when just $i$ is paid and the following link rule holds. For $i=4$ the link is empty. For $i$ small it is the one edge joining the other two small classes.

For a type consider its cost

```math
T=2\sum_{i\notin I}p_i+6\sum_{ij\in J}p_i p_j
       +(24-\kappa)\!\!
        \sum_{\substack{ijk\subseteq I,\ ijk\ne123\\
                          J[ijk]\text{ has no edge}}}p_i p_j p_k .
                                                                    \tag{5}
```

Each triple of indices is counted once. We claim $T\ge\lambda$ with equality exactly on the four copy types. Two paid classes cost at least $4a>2d$. If only class 4 is paid the assertion is immediate. If one small class is paid, the cheapest link edge has cost $6a^2$ and gives equality since $2a+6a^2=2d$. With no link edge the last term is $(24-\kappa)a^2d>6a^2$.

If no class is paid, three link edges cost at least $18a^2>2d$. Two edges including one incident to class 4 cost at least $6a(a+d)>2d$. Two edges among the small classes leave a triple in the last sum, giving at least $12a^2+(24-\kappa)a^2d>2d$. With one edge the alternatives are $6ad+(24-\kappa)a^2d$ and $6a^2+2(24-\kappa)a^2d$. Both exceed $2d$, as does $3(24-\kappa)a^2d$ with no edge. For these and subsequent strict numerical comparisons one may use $0.21525<a<0.21526$, $0.35422<d<0.35425$ and $2.35<\kappa<2.36$, directly from the quadratic $3a^2+4a=1$.

Fix a sufficiently small constant $\eta>0$. A vertex of class $i$ is good if it has the copy type of $i$ with probability at least $1-\eta$. All others are exceptional. Their mass $b=O_\eta(E)$, since the probability, integrated over ordinary $v$, of a sampled pair or triple violating the reference rule is $O(E)$ by $s_i\to p_i>0$ and a union bound. A good vertex consequently has incident pair disagreement of mass at most $4\eta$, and the mass of its selected nonreference triples using two **different** representative classes is at most $6\eta$.

In fact at every exceptional vertex there is probability bounded away from zero, depending only on $\eta$, of a type other than any copy. Otherwise take a sequence of exceptions with this probability tending to zero, with a fixed assigned class along a subsequence. The four paid indicators are independent. In the limit their sum must be one almost surely, so its variance vanishes and each indicator is deterministic. Thus the vertex has a single copy type with probability tending to one, necessarily of a different class. Its mass must go to zero, since its disagreement with its assigned class costs a fixed positive amount per unit of mass. Moving this vertex to the other class decreases ordered pair disagreement by a positive constant times its mass, while changing the sum of squared class deviations by $o(x_v)$. This contradicts minimality of $\rho$.

Consider the terms using exactly one exceptional vertex, other vertices good, in $F-\kappa W$. The contribution per unit mass of that vertex is at least

```math
\mathbb E T-o(1) .
```

Indeed terms with a paid pair or a link edge give the first two terms of (5) in expectation, using actual class masses in place of $p_i$. A triple in the last sum gives an uncovered four-set unless the representatives themselves contain a paid cross pair or form a selected nonreference triple. Such samples have probability $o(1)$, uniformly in the exceptional vertex. The same applies to samples containing another exceptional representative. For all retained four-sets at most one good required triple is counted. These observations prove the bound, also when the three representative classes are not all different in the discarded nonnegative terms. By the strict gap in the finite list of types, this part of $F-\kappa W$ is at least $(\lambda+c_\eta)b$ for some $c_\eta>0$. Terms using two or more exceptions can simply be dropped.

Write $s_i'$ for the good masses of the classes. The gradient of $F_0$ at $p$ is $(\lambda,\lambda,\lambda,\lambda)$. Its Hessian there is positive definite, with diagonal 2 and off-diagonal $6a$ between small classes and zero otherwise. Therefore, for an absolute $c_0>0$,

```math
F_0(s')\ge C-\lambda(w+b)+c_0\sum_i(s_i-p_i)^2-O(b^2).               \tag{6}
```

The singleton term $w$ and the exceptional bound compensate the linear loss with a positive margin. We next compare the all-good terms with $F_0(s')$.

## 4. Good vertices and the price of an extension

We give the comparison for $F-\theta W$, for both $\theta=0$ and $\theta=\kappa$. The former will give (3), the latter (4). The preceding estimates apply in both cases. Use the following unordered masses restricted to the good vertices.

* $P_s$ counts paid cross pairs between small classes and $P_d$ paid pairs from small classes to class 4.
* $M_0$ counts missing $123$ with no paid pair. Missing $123$ containing a paid pair have mass at most $(a+o(1))P_s$.
* $Z_0$ counts selected triples of types $124,134,234$.

The mass of uncovered good $1234$ is at least

```math
s'_4 M_0-(a^2+o(1))P_d-(a+o(1)) Z_0.                      \tag{7}
```

This follows by extending the missing triples counted by $M_0$. Each obstruction from a paid pair to class 4 leaves at most two small classes to fill, and each obstruction from a selected triple leaves one. Each uncovered $1234$ contributes three incidences to (2). The net cost over the reference in these terms and the cross pairs is at least

```math
\begin{aligned}
 &(2-6a-o(1))P_s
  +(2-(24-3\theta)a^2-o(1))P_d\\
 &\quad +(6-(24-3\theta)a-o(1))Z_0
       +((24-3\theta)s'_4-6)M_0 .                                     \tag{8}
 \end{aligned}
```

The first three coefficients are strictly positive in the limit. The fourth tends to a positive number at $\theta=0$. At $\theta=\kappa$ we have $(24-3\kappa)d=6$ exactly. The possible loss in the fourth term is at most a constant times

```math
(|s_4-d|+b)M_0
       \ \le\ \epsilon (s_4-d)^2+O_\epsilon(M_0^2+b^2)
```

for any fixed $\epsilon>0$ by the elementary quadratic inequality. We may therefore keep half the quadratic gain in (6) at a cost $O_\eta(E^2)$.

It remains to pay for the missing within-class pairs. Fix such a good pair $v,w$ in class $i$ and factor out its mass product. It saves 2. For $j\ne i$ put $u_j$ equal to the fraction by mass of good class $j$ vertices $z$ for which $vwz$ is **not** selected. The contributions of the selected triples are exactly $6\sum_{j\ne i}s'_j(1-u_j)$.

For each choice of distinct $j,k$ different from $i$ such that $ijk$ contains 4, we can use the four-sets of type $iijk$. Choosing a vertex in class $j$ and one in class $k$ with both indicated triples absent gives uncovered mass at least

```math
s'_j s'_k u_j u_k-O(\eta)-o(1)                 \tag{9}
```

per unit pair product. Indeed the two fixed good vertices each have incident cross-pair disagreement and selected nonreference triples on distinct other classes of total mass $O(\eta)$. The cross pair between the two new vertices has paid mass $o(1)$. Those are all other obstructions. Each uncovered set used in (9) has two required triples. None is used for a second missing pair since its repeated class is unique.

For a small $i$ write $u,v_0$ for the fractions at the other two small classes and $h$ for that at class 4. With $\theta=\kappa$, the resulting lower bound per unit missing pair product, up to $O(\eta)+o(1)$, is

```math
-2+6a(2-u-v_0)+6d(1-h)
               +(24-2\kappa)ad h(u+v_0).
```

This is positive throughout the unit cube. At $h=0$ the minimum is $6d-2>0$. At $h=1$ the coefficient of $u+v_0$ is positive, and $12a-2>0$. For $i=4$ the bound is

```math
-2+6a\sum_{j=1}^3(1-u_j)
                  +(24-2\kappa)a^2\sum_{j<k}u_j u_k.
```

By multilinearity it suffices to check $j=0,1,2,3$ ones among the three fractions. The values $-2+6a(3-j)+(24-2\kappa)a^2\binom j2$ are all greater than $0.18$. These estimates also hold at $\theta=0$. Choose $\eta$ small enough to preserve strict positive margins. This covers every missing pair, at a net positive cost proportional to its mass product. All other contributions that have not been used are nonnegative.

For clarity, the quantities just controlled account for the whole discrepancy. A selected good triple with a repeated class and every uncovered good four-set other than $1234$ contain a missing within-class pair. A good uncovered $1234$ contains a missing $123$. Ordered terms involving an exceptional vertex have total mass $O(b)$. Thus $E$ is bounded above by a fixed multiple of the sum of $w,b$, the squared class deviations, $P_s,P_d$, missing within-class pair mass, $Z_0$ and $M_0$. The same holds for $R$ without $M_0$. Combining (6)–(9) proves (3) and (4) whenever $\rho\to0$ and $F\to C$, with uniform positive constants. Equivalently both estimates hold in a fixed neighborhood defined by $\rho$ and $F-C$ sufficiently small.

## 5. Why every near minimizer is close to the four classes

Here we use the margins in [the proof of the rank-four theorem](rank4.md). We give details because the exact value alone would not justify (3). All numbered sections and equations mentioned in this section, except our (3)–(4), refer to that proof.

Fix $\delta>0$ small enough that (3) holds at $\rho=\delta$ for $F$ sufficiently close to $C$. In particular no sequence with $F\to C$ can have $\rho=\delta$. We claim that the infimum on $\rho\ge\delta$ is strictly greater than $C$.

Otherwise, imposing successively finite bounds on the number of ordinary vertices, take minima on $\rho\ge\delta$ approaching $C$. These minima exist by compactness for each finite bound and finiteness of the choices of relations and triples. Choose a minimizer with fewest positive masses at each bound. For large indices $\rho>\delta$ strictly, so ordinary mass redistributions have no active distance constraint locally. Minimizers have $w=0$ by Section 3, since the rescaling there is convex in the total ordinary mass and can lower the cost if $w>0$. A paid pair of distinct vertices would give an affine redistribution by Section 1. It must be constant at an interior minimum, and it can then be continued to a zero mass because it cannot pass through $\rho=\delta$. Thus there are no paid pairs except loops.

The same reasoning on a concave redistribution proves (17), with strict inequality since otherwise a smaller support is possible. Changing the chosen triples on these vertices does not affect $\rho$. We can therefore use (18) with ties maximizing the number of chosen triples, as well as stationarity (21). The strict convexity on any two-label redistribution also forces equality of masses interchanged by a symmetry fixing the other vertices.

If the largest mass $x$ is at least $1/3$, (17) excludes all selected triples through it, and (18) forces all triples on the other vertices. Their masses are equal. Formula (13) with $t=1-x$ then forces exactly three other masses and $t\to3a$. In fact one or two give a cost at least $1/3$. For four or more, the comparison with three is uniform near $3a>6/11$ since $1/p\le1/4$ there for the number $p$ of other vertices in (13). Away from $3a$ the three-vertex cost has a strict gap, and below $6/11$ the separate bound in Section 2 applies. The forced four masses give $\rho\to0$, a contradiction.

With at most five ordinary vertices there is also no such sequence. In the enumeration in Section 5, four vertices with a single triple again require its three equal masses to tend to $a$. All larger-cost cases on at most five vertices have a uniform gap. In particular the single star on five uses (13) with $p=4$, and the two-edge star with a disjoint edge has the explicit bound (19). This argument uses only (17), (18), the tie choice and equality under symmetries. It also proves, by taking the restricted minima with at most five vertices from the outset, a strict gap on $\rho\ge\delta$ in that class.

We may take $\delta$ smaller than the minimum of $\rho$ over all systems with at most five vertices, only loops paid, $w=0$ and largest mass at most $5/16$. This minimum is positive by compactness. Indeed zero disagreement with the pair rule would require exactly one positive atom per class, with largest mass $d>5/16$. The preceding gap therefore covers every such system.

For the remaining cases Section 6, equation (23), gives $x<5/16$ as soon as the cost falls below $649/2000$. For all large indices we have both this and $36F<292/25$. The rest of the rank-four proof now applies with these strict bounds, as follows.

* When no mass is at least $1/6$, (24) contradicts the first bound.
* With four or more heavy labels, Section 9 gives a contradiction to the second bound, except when it replaces all light labels by one in the four-heavy case with scaled excess at least $11/8$. There the replacement has scaled light mass at most $5/8$, all four original masses are less than $5/16$ before scaling, and the replacement has at most five vertices with only loops paid. Its cost cannot be larger. The gap just proved rules this out.
* With one to three heavy labels, Section 10 forces scaled excess strictly greater than $1/2$ by (29). Sections 11 and 12 contradict $36F<292/25$ with one and two heavy labels, respectively. For three heavy labels, (26), (18) and stationarity give (42)–(43), and $36F<292/25$ gives (44). The estimates (45)–(48) contradict this same bound.

In particular these last steps only use the numerical margins, stationarity and the stated minimal-support and tie conditions. No comparison with systems having arbitrary other pair relations is needed. This contradiction proves the claimed gap for every sufficiently small fixed $\delta$. Hence $F\to C$ implies $\rho\to0$, proving (3)–(4) without a distance assumption.

## 6. The finite asymptotics

Give every vertex of a cover whose members are pairwise incomparable on $n$ points mass $1/n$ and let $L$ be its Lubell weight. Then $S_2=(1-w)/n+(1-1/n)L_2$, where $L_j$ is its weight in layer $j$. Also $S_j=(n)_j L_j/n^j$ for $j=3,4$, using falling factorials. In particular, uniformly over such covers,

```math
L=F+\frac{-(1-w)+S_2+3S_3+6S_4}{n}+O(n^{-2}).                         \tag{10}
```

An optimal maximal antichain for large $n$ is such a cover, since the family consisting of the empty set alone costs 1. For either optimum the upper bounds and (10) give $F-C=O(1/n)$, so $E=O(1/n)$ by (3).

Put $\Delta_s=(\sum_i(s_i-p_i)^2)^{1/2}$. The disagreement bounds show that $S_2=S+O(\Delta_s+E)$, $S_3=B+O(\Delta_s+E)$, and $S_4=O(E)$. Thus by (4) and (10)

```math
L\ge C+\frac{-1+S+3B}{n}
         +c'R+\kappa W-O(\Delta_s/n+n^{-2}).                           \tag{11}
```

As $R\ge\Delta_s^2$, the last error is absorbed by half the $R$ term and $O(n^{-2})$. This proves the first lower bound.

For maximality, each required triple has to lie in a selected four-set. The unordered mass of good triples with class types $124,134,234$ is $3a^2d+O(\Delta_s+b)$. Removing those containing a selected pair or triple loses $O(E)$, since the relevant pairs are cross pairs and the triples are outside the reference family. Since $b=O(E)$, this gives

```math
W\ge \frac{3a^2d-O(\Delta_s+E)}{n}.                   \tag{12}
```

The extra factor is the mass of a fourth vertex. Insert (12) into (11) before absorbing the error, and use $3\kappa d=24d-6$. This proves (1).

At the maximal-antichain optimum the matching upper bound now implies $R=O(n^{-2})$ and $W=3a^2d/n+O(n^{-2})$. Thus $\Delta_s=O(1/n)$, and uniform vertex mass gives $w=b=0$ for all large $n$. There are $O(1)$ pair exceptions and $O(n)$ selected triples outside $123$. Each uncovered four-set with a repeated class needs an exceptional within-class pair, so there are only $O(n^2)$ such sets. All others contribute three incidences each to $W$. It follows that the number of selected $1234$ is $a^2d n^3+O(n^2)$. There are $O(n^2)$ missing $123$ by (3), each with $dn+O(1)$ potential extensions. The cross-pair and extra-triple obstructions in (7), including those from paid pairs already within a missing triple, remove only $O(n^2)$ extensions in total. Thus the number of missing triples is $a^2 n^2+O(n)$.

Finally fix two small classes. Discard their $O(n)$ pairs meeting an endpoint of an exceptional pair. For each remaining pair and each of the $dn+O(1)$ fourth-class vertices also avoiding those endpoints, the three vertices cannot be extended by repeating one of their classes. Unless the small pair occurs in a missing $123$, all these triples must themselves be selected, using up $\Omega(n)$ nonreference triples per such pair. There are only $O(1)$ further pairs of this kind. Comparing the number of distinct covered pairs with the count of missing triples proves the claimed $O(n)$ incidence excess. This completes the proof. $\square$
