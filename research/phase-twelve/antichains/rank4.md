# The four-point covering constant

This is a further analysis of $c_4$ from [Theorem 3](rank.md). Put

```math
a=(\sqrt7-2)/3,\quad d=1-3a,\quad C=7a^2.
```

We have $3a^2+4a=1$, $d-a=3a^2$, and $C<13/40$ since $a<14/65$ by substitution in the quadratic.

**Theorem 9.** The rank-four constant and the corresponding finite-size bounds are

```math
c_4=C,\qquad C-1/n\le L_{n,4}\le C+4/n\quad(n>4).
```

Section 1 reduces the problem to weighted labels and exhibits the four-label construction. Sections 2, 3, 5 and 6 restrict a least counterexample to labels of mass less than $5/16$ with no singleton part. Sections 7–12 use small covers, sampling and link inequalities to force exactly three labels of mass at least $1/6$. Section 13 excludes this last case using the sum of the three corresponding partial derivatives. Section 4 gives an independent, weaker bound which can be skipped.

## 1. Weighted labels

Use finitely many ordinary labels with masses $x_1,\ldots,x_m>0$, and a special label of mass $w\ge0$, with $w+\sum_i x_i=1$. Choose any collection $B$ of triples of distinct ordinary labels. Write $U$ for the four-element sets of ordinary labels which contain no triple of $B$. Define

```math
F=w+\sum_i x_i^2+6\sum_{ijk\in B}x_i x_j x_k+
 24\sum_{ijkl\in U}x_i x_j x_k x_l.                    \tag{12}
```

Here and below an edge in a collection is counted once unless the sum is explicitly over ordered indices.

**Claim.** The infimum of (12) over all such finite systems equals $c_4$.

**Proof.** Independently assign labels with these probabilities. Take every special-label singleton, every ordinary equal-label pair, every triple with labels in $B$, and every four-set with labels in $U$. Every four-set is covered and the expected weight is (12), proving one direction by (8).

Conversely, take an optimal four-set cover on an $n$-point ground set, keeping just its minimal edges. Give points mass $1/n$ and collect all selected singletons into the special part. Temporarily allow selected pairs of distinct ordinary labels $i,j$, costing $2x_ix_j$ each. The triple and quadruple terms are then counted only when no selected pair is present. The cost with this convention is at most $t(n,4)+1/n$. Indeed, the additional equal-label term is at most $1/n$, and the distinct-label contributions are the original edge densities multiplied by $(n)_j/n^j\le1$ at rank $j$, with $(n)_j=n(n-1)\cdots(n-j+1)$.

For any selected pair $i,j$, keep its total mass fixed. The two squares and pair term sum to $(x_i+x_j)^2$. No higher term contains both labels, so the remaining cost is affine in $x_i$. Moving to the cheaper endpoint and discarding the zero label preserves coverage on the remaining labels. Iterating removes all selected pairs. Letting $n$ tend to infinity proves the claim. $\square$

Taking ordinary masses $a,a,a,d$ with just the first three labels forming a triple gives $U=\varnothing$ and

```math
F=3a^2+d^2+6a^3=7a^2.
```

This proves the upper bound. For a deterministic version, round the class sizes on $n-1$ points, form the stated pairs and triples, and apply (10) with one additional point. The weight is $C+O(1/n)$.

## 2. A large label

**Claim.** If an ordinary label has mass $x\ge1/3$, then $F\ge C$.

**Proof.** Fix that label. If a triple of $B$ contains it and two other labels $i,j$, transfer the combined mass of $i,j$ to a single one of them. With their sum fixed the quadratic part involving both is

```math
x_i^2+x_j^2+6 b_{ij} x_ix_j+24u_{ij}x_ix_j,
```

where $b_{ij}$ is the total mass of labels completing this pair in $B$, and $u_{ij}$ is the sum of products of the two remaining masses over four-sets of $U$ using the pair. As $b_{ij}\ge x\ge1/3$, the cost along the segment is concave. At least one endpoint costs no more. Discard zero labels and repeat. Now no triple involving the fixed label is in $B$.

If a triple among the remaining labels is absent from $B$, adjoining the fixed label yields an element of $U$. Adding the triple to $B$ pays at most $1/(4x)$ of the cost saved on that four-set alone. Thus we can suppose all triples among the remaining labels are in $B$ and $U$ is empty.

Write $t=1-w-x$. For fixed $x,t$ and a fixed upper bound on the number of other labels, choose a minimizing vector with the smallest possible number $p$ of positive other masses. If $t=0$, the cost $1-x+x^2$ is at least $3/4$. Otherwise the positive other masses are all equal. Indeed, along the segment redistributing mass between any two of them, the objective is a symmetric quadratic. A minimum in the interior without an equally good endpoint must be at the midpoint. Consequently the minimum has the form

```math
1-x-t+x^2+t^2/p+(1-1/p)(1-2/p)t^3.                  \tag{13}
```

At a minimum with $x+t<1$ and $t>0$, varying $x$ forces $x=1/2$ since the derivative $2x-1$ is negative at $x=1/3$. But then $t<1/2$ and the derivative in $t$ is negative. For $p=1$ this follows from $2t<1$, and for $p\ge2$ from $1/p+3(1-1/p)(1-2/p)/4<1$. It suffices to consider $x=1-t$, $0\le t\le2/3$.

For $p=1,2$ the cost is at least $1/3$. For $p=3$, differentiating in $t$ gives the unique minimum at $t=3a$, of value $C$. For $p\ge4$ and $t\ge6/11$ the difference from the $p=3$ cost is

```math
t^2(1/p-1/3)\,[1-3t+2t(1/p+1/3)]\ge0.
```

For $0<t\le6/11$, putting $y=1/p$ gives

```math
1+(1/t-3)y+2y^2\ge1-7y/6+2y^2\ge1-49/288>4/5.
```

Thus (13) is at least $(1-t)^2+4t^3/5$, which decreases on this interval and is greater than $1/3$ at its right endpoint. $\square$

## 3. Removing the singleton part

**Claim.** Any system of cost at most $13/40$ with $w>0$ can be improved by changing the mass $w$ to zero and rescaling the ordinary labels proportionately.

**Proof.** Normalize the ordinary masses to total mass 1, writing them as $y_i$. Put

```math
s=\sum_i y_i^2,\quad u=\sum_i y_i^3,\quad v=\sum_i y_i^4,
 \quad b=6\sum_{ijk\in B}y_i y_j y_k,\quad
 q=24\sum_{ijkl\in U}y_i y_j y_k y_l.
```

As a function of the original total ordinary mass $t=1-w$, the objective is

```math
f(t)=1-t+t^2s+t^3b+t^4q.
```

It is convex and $f(0)=1$. If the claim fails, a minimum occurs at some $0<t<1$ with $f(t)\le13/40$. Hence

```math
2t^2s+3t^3b+4t^4q=t,\qquad
 2t^2s+t^3b=4f(t)-4+3t\le3t-27/10.                   \tag{14}
```

It follows that $9/10\le t\le1$ and

```math
2s+b\le(3t-27/10)/t^3\le3/10-2(1-t).
```

The last bound follows by integrating the derivative $(81/10-6t)/t^4\ge2$ on this interval. In particular $s\le3/20$.

For distinct ordinary labels $i,j$, let $B_{ij}=\sum_{k:ijk\in B}y_k$ and define ordered sums

```math
R=\sum_{i\ne j}y_i y_j B_{ij}^2,\qquad
 l=\sum_{i\ne j}y_i^2 y_j B_{ij}.
```

For an ordered triple of distinct labels $i,j,k$ outside $B$, a fourth random label either repeats a label of the triple, completes at least one of its pairs to a member of $B$, or gives a member of $U$. By the union bound,

```math
1-3s+2u-b\le
 3\sum_{i\ne j}y_i y_j(1-y_i-y_j-B_{ij})(y_i+B_{ij})+q.
```

The left side is the probability of the initial triple. On the right, summing out its third label gives the factor $1-y_i-y_j-B_{ij}$. Expanding,

```math
1\le 6s-8u+6v-3s^2+4b-9l-3R+q.                      \tag{15}
```

Apply Cauchy–Schwarz to $B_{ij}+3(y_i+y_j)/4$ with weights $y_i y_j$ on $i\ne j$. Its weighted sum is $b+3(s-u)/2$ and
$\sum_{i\ne j}y_i y_j(y_i+y_j)^2=2u+2s^2-4v$.
Substitution into (15) gives

```math
1\le 6s-\tfrac{37}8 u-\tfrac34 v+\tfrac38s^2+4b+q
 -\frac{3(b+3(s-u)/2)^2}{1-s}.
```

The right side decreases with $u$, since its derivative is
$-37/8+9(b+3(s-u)/2)/(1-s)<0$ by $2s+b\le3/10,\ s\le3/20$. By convexity for a variable taking value $y_i$ with probability $y_i$, $u\ge s^2$ and $v\ge s^3$. We deduce

```math
1\le 6s-11s^2+6s^3+(4-9s)b-3b^2/(1-s)+q.            \tag{16}
```

Equation (14) yields $q\le1/(4t^3)-s/2-3b/4$. After this substitution the derivative of the right side in $b$ equals

```math
13/4-9s-6b/(1-s)\ge13/4-9s-6(3/10-2s)/(1-s)\ge 1.
```

For the final inequality, multiplying by $1-s$ after subtracting 1 gives $9/20+3s/4+9s^2$. Thus replacing $b$ by $3/10-2s$ increases the expression by at least $2(1-t)$. This more than compensates for replacing $1/(4t^3)$ by $1/4$, since $3/(4t^4)<2$ for $t\ge9/10$. The resulting upper bound for the right side of (16), multiplied by $1-s$, is

```math
191/200-(53/40)s-(13/10)s^2-s^3-6s^4<1-s.
```

This contradiction proves the claim. $\square$

## 4. A universal lower bound

Suppose $F\le h=61/200$. By Section 3 we may suppose $w=0$, so $s+b+q\le h$. In deriving (16), the only use of (14) before that display was to bound the derivative in $u$. On $u\ge s^2$ we now have

```math
\frac{b+3(s-u)/2}{1-s}\le \frac{h-s}{1-s}+\frac32s
 \le \frac32h <37/72.
```

Here $1/(1-s)\le3/2$ since $s\le h<1/3$. Thus (16) holds. After bounding $q$ by $h-s-b$, the right side is increasing in $b$, since

```math
3-9s-\frac{6b}{1-s}
 \ge 3-9s-\frac{6(1/3-s)}{1-s}
 =\frac{(1-3s)^2}{1-s}.
```

Substitute $b=h-s$, subtract 1 and multiply by $1-s$. The resulting necessary inequality is

```math
0\le P(s)=4h-3h^2-1+(3-7h)s+(9h-7)s^2+8s^3-6s^4.
```

But $P''(s)=-51/100-72(s-1/3)^2$, $P'(1/6)=1/450$ and $P(1/6)=-751/1080000$. The upper quadratic Taylor bound about $1/6$ has maximum at most
$-751/1080000+(1/450)^2/(2\cdot51/100)<0$.
This contradiction gives $61/200\le c_4\le C$ on taking the infimum and using Section 1. $\square$

## 5. Restrictions on a least counterexample

If a system with $F<C$ exists, first discard the singleton part by Section 3. Choose the smallest upper bound on the number of ordinary labels that permits a counterexample. Minimize $F$ with this many labels, allowing zero masses. For each of the finitely many choices of $B$ the simplex is compact and (12) is continuous. Thus a minimizer exists. Its masses are positive by the choice of the number of labels. Write $x=\max_i x_i$, so $x<1/3$ by Section 2.

For any distinct $i,j$ set

```math
D_{ij}=\sum_{k:ijk\in B}x_k,\qquad
 W_{ij}=\sum_{\{k,l\}:ijkl\in U}x_kx_l.
```

By the two-label redistribution of Section 2,

```math
D_{ij}+4W_{ij}<1/3.                                    \tag{17}
```

Otherwise a minimizer with smaller support exists. Also any two labels interchangeable by a symmetry fixing all other labels have the same mass, since the quadratic on their redistribution segment is symmetric and strictly convex.

For a triple of distinct labels $T$, let $p_T$ be the total mass of fourth labels $l$ outside $T$ for which none of the other three triples of $T\cup\{l\}$ belongs to $B$. Inserting $T$ costs $6(\prod_{i\in T}x_i)(1-4p_T)$. Thus

```math
p_T\ge1/4\ \ (T\in B),\qquad p_T\le1/4\ \ (T\notin B). \tag{18}
```

If we break ties by maximizing $|B|$, every label in a member of $U$ has mass strictly below $1/4$. Indeed, removing one such label from the four-set gives a missing triple whose $p_T$ is at least that mass.

### At most five labels

**Claim.** Among systems with at most five ordinary labels, the exact infimum is $C$, attained by the four-label example of Section 1.

At most three positive labels give cost at least $1/3$ by their squares. With four positive labels and $B=\varnothing$, all masses equal $1/4$ at a least-support minimum, giving $11/32$. Otherwise only one triple is needed. Its three equal masses $t/3$ give precisely the case $p=3,\ x=1-t$ of (13), whose unrestricted minimum is $C$.

On five labels make a graph by taking the complement **within the five labels** of each triple of $B$ as an edge. The members of $U$ are just the complements of isolated vertices. An edge with both endpoints of degree at least two could be dropped without creating an isolate, strictly decreasing $F$. Thus the components are isolated vertices and stars, including single edges.

If an isolate occurs, every vertex of degree at least two would have mass at least $1/4$, by applying (18) to an edge to a leaf. Such a vertex lies in a member of $U$, which is impossible with the stated tie rule. Hence the graph is a matching.

- With no edge all masses equal $1/5$, violating (17) since $4W_{ij}=12/25$.
- With one edge let its two endpoint masses be $v,v$ and the three other masses $z,z,z$. For two of the latter, (17) gives $z+4v^2<1/3$. Since $2v+3z=1$, this forces $v<1/6$ and $z>2/9$. But for the endpoints of the edge, $4W_{ij}=12z^2>1/3$.
- With two edges let the endpoint masses be $v,v$ and $w,w$, and let the isolated mass be $z$. The cost is

```math
z^2+(2+6z)(v^2+w^2)+24v^2w^2 .
```

For fixed $v+w=(1-z)/2$ this decreases as $vw$ increases, since the derivative is $-4-12z+48vw\le-4-12z+3(1-z)^2<0$. At $v=w$ it equals
$(11-4z+10z^2+12z^3+3z^4)/32\ge53/160>C$.

With no isolate, a single star gives precisely all triples on four noncentral vertices. The central label is unused in $B$ and the four other masses are equal. This is (13) with $p=4$ and $x$ there denoting the central mass. That central mass is at least $1/4$ by (18). For $t\le2/3$ the comparison in Section 2 applies. For $t\ge2/3$ the same comparison with $p=3$ holds since $t\ge6/11$.

The remaining graph consists of a two-edge star and a disjoint edge. Put mass $y$ on the center, total $v$ on the two equal leaves, and $1-y-v$ on the two equal endpoints of the disjoint edge. By (17) for the latter pair, $v<1/3$. Direct substitution gives

```math
\begin{aligned}
 F&=y^2+\tfrac12(1+3y)v^2+\tfrac12(1+3v)(1-y-v)^2\\
  &\ge \frac{79}{243}+
   \frac{(v-2/9)^2(-45v^2+40v+4)}{24(1+v)}
  \ge\frac{79}{243}>C .                               \tag{19}
 \end{aligned}
```

The first inequality minimizes the quadratic in $y$ over all reals, using its leading coefficient $3(1+v)/2$ and linear coefficient $9v^2/2-2v-1$. The last strict comparison follows from $79/243>13/40>C$. This exhausts the possibilities and proves the claim. $\square$

### An intersecting link at a largest label

Suppose $1/4\le x<1/3$, and fix a label $o$ of mass $x$. We may choose a minimizing system with no element of $U$ containing $o$, by the tie choice after (18). Holding the masses fixed, among these minimizers now choose one with the fewest triples involving $o$. Let $G$ on the remaining labels have edges $ij$ when $oij\in B$. Every triple on the remaining labels with no edge of $G$ belongs to $B$, or it would give an uncovered four-set with $o$.

For each edge $ij\in G$, the other vertices adjacent to neither $i$ nor $j$ have total mass **greater than** $x$. Otherwise remove $oij$ and add $ijk$ for each such vertex $k$ for which $ijk$ is missing. This preserves coverage of every four-set containing $o$, has net cost at most zero, and reduces the number of triples involving $o$.

If $G$ is empty, all triples on the remaining labels are selected. By (17) and symmetry their masses are equal. Writing $t=1-x\in(2/3,3/4]$ gives (13). For $p\le3$ use its elementary bound or minimum, and for $p\ge4$ use the comparison with $p=3$ at $t\ge6/11$.

If $G$ is nonempty with no two disjoint edges, it is a star or a triangle, with possible isolated vertices. Indeed two intersecting edges force all the others to pass through their common endpoint or join their remaining endpoints. Write $R$ for the isolates. By the preceding edge condition their total mass exceeds $x$, so there are at least two. For any $i,j\in R$, all triples $ijk$ with $k\ne i,j,o$ are in $B$. Hence

```math
x_i+x_j>2/3-x>1/3                                      \tag{20}
```

by (17). Three isolates are impossible, since the pair consisting of one isolate and a nonisolated vertex would have the other two as completions, contradicting (17) and (20). Write $R=\{i,j\}$.

For a star, two leaves would also have both isolates as completions. Thus there is just one edge, leaving five labels in total, already excluded.

For a triangle, denote its vertices by $a,b,c$ and put $\delta=1/3-x>0$. Its total mass is at least $1-3x=3\delta$, since each isolate has mass at most $x$. Its own triple cannot be in $B$, as (17) on each triangle pair would force each of its masses below $\delta$. Neither can a triangle pair together with an isolate belong to $B$, since each isolate has mass greater than $2/3-2x=2\delta$ by (20). Thus both $abci$ and $abcj$ belong to $U$. Applying (17) to $a,b$ gives

```math
4 x_c(x_i+x_j)<\delta.
```

By (20) this forces $x_c<3\delta/4$, and likewise for the other two triangle masses, a contradiction. Therefore $G$ must contain two disjoint edges. $\square$

## 6. A link inequality at an interior optimum

For each label $i$ let $L_i$ be the probability that two independent labels together with $i$ form a specified triple, and $Q_i$ the probability that three independent labels together with it form a member of $U$. By stationarity and homogeneity the common partial derivative is

```math
2x_i+3L_i+4Q_i=2s+3b+4q=3F-s+q=4F-2s-b.              \tag{21}
```

At the largest label $o$ with $1/4\le x=x_o<1/3$ take the tie choice with $Q_o=0$. Set $t=1-x$, $g=L_o$, $W=s-x^2+g$ and $\gamma=1-3x$. Put a graph $H$ on the other labels with distinct $i,j$ adjacent if $oij\notin B$. Thus $W$ is the mass of ordered pairs of other labels which are not adjacent, including equal labels. Let $T$ be its ordered triangle mass. Every such triangle belongs to $B$ because $Q_o=0$, so $T\le b-3xg$.

The elementary graph inequality

```math
T+\tfrac32 t W\ge \tfrac{13}{18}t^3                    \tag{22}
```

follows by redistributing the combined mass of any two nonadjacent vertices. The left side is affine in this redistribution, since $W=t^2$ minus the ordered edge mass and no triangle or edge contains both vertices. One can therefore minimize on a clique. There the objective is symmetric and quadratic in each two-vertex redistribution. Choosing a minimizer of smallest support again forces equal positive masses. For a clique of size $p$ the objective divided by $t^3$ is $1-3/(2p)+2/p^2$, minimized among positive integers at $p=3$.

Now $F\ge x^2+W-\gamma g+T+q$ and (21) gives $2g=3F-x^2-W+q-2x$. Substituting and using $1+\gamma/2=3t/2$ gives

```math
(1+3\gamma/2)F\ge
 \tfrac32t x^2+\gamma x+\tfrac{13}{18}t^3+(1-\gamma/2)q,
 \qquad
 F\ge \frac{13-21x+12x^2-40x^3}{9(5-9x)}.              \tag{23}
```

On $5/16\le x\le1/3$ the last quotient exceeds $649/2000>C$. In fact its endpoint values are $3271/10080$ and $79/243$, and subtracting $649/2000$ times the denominator from the numerator leaves a concave cubic on this interval. Thus a least counterexample would have $x<5/16$.

## 7. Equal positive masses are separated from the optimum

**Claim.** When $w=0$ and all $m$ labels have mass $1/m$, every template in (12) satisfies $F\ge551/1680>C$.

Write $e=|B|$ and $f=|U|$. On five labels $e+f\ge3$, since each triple covers two of the five four-sets, and with two triples at least one four-set remains. Summing over five-subsets of seven labels gives $6e+3f\ge63$, hence

```math
2e+f\ge21\quad(m=7).
```

We also have $e+f\ge12$ on seven labels. To see this, it suffices to prove that 11 triples cannot cover all 35 four-sets, since one could add a triple for each uncovered four-set and then pad to 11 triples if necessary.

Suppose 11 triples cover all four-sets. On each five-subset there must be at least three of the triples. Summed over those subsets the excess over three is only $6\cdot11-3\cdot21=3$. If a four-subset contains three triples, then each of its three five-element extensions contains at least four triples. Indeed, the given three cover only the original four-set and three other four-sets in that extension. A four-subset with all four triples thus forces all three extensions to have exactly those four triples and all other five-subsets to have exactly three.

In fact four triples on a four-subset $A$ are impossible. The preceding equality leaves no triple meeting $A$ in exactly two points. For each pair outside $A$, a four-set consisting of that pair and any two points of $A$ must be covered by a triple containing the outside pair. At least three choices of its third vertex in $A$ are needed. This takes at least nine further triples, more than the seven available.

Consequently there is at most one four-subset with three triples, since each such subset requires all three excess units on its own three extensions, and two different four-subsets have at most one common extension of size five. If $n_i$ counts four-subsets with exactly $i$ triples, then $n_2+2n_3=4\cdot11-35=9$. Counting pairs of triples sharing a pair gives

```math
\sum_{\{i,j\}}\binom{\deg_B(i,j)}2=n_2+3n_3\le10.
```

But the sum of the 21 pair degrees is 33, so this sum is at least $33-21=12$. This contradiction proves $e+f\ge12$.

For $m\ge7$ sample seven distinct labels uniformly. The two seven-label inequalities imply

```math
\frac{e}{\binom m3}+\left(1-\frac3m\right)\frac{f}{\binom m4}
 \ge \frac{12-9/m}{35},
```

by taking weights $1-6/m$ and $3/m$ on $e+f\ge12$ and $2e+f\ge21$, respectively, and using $\binom73=\binom74=35$. Therefore, with $z=1/m$,

```math
F\ge z+\frac{(1-z)(1-2z)(12-9z)}{35}
 =\frac{12-10z+51z^2-18z^3}{35}
 \ge\frac{12-10z+48z^2}{35}\ge\frac{551}{1680}.
```

For $m=6$, summing $e+f\ge3$ over the six five-subsets gives $3e+2f\ge18$, hence $F\ge1/3$. For $m=5$, $e+f\ge3$ and $2e+f\ge5$ give $F\ge1/5+12/125+24/625>1/3$. For $m=4$ one needs either a triple or the entire four-set, giving at least $11/32$, while $m\le3$ is immediate. $\square$

This argument uses equal masses and the absence of selected pairs between distinct labels **simultaneously**. Splitting rational masses into equiprobable labels would introduce such selected pairs, so the claim does not settle the weighted problem.

## 8. Unequal masses at most one sixth

**Claim.** If $w=0$ and all $x_i\le1/6$, then

```math
F\ge \frac{529}{1620}+\frac1{4500}-\frac{7921}{3600000}
 >\frac{649}{2000}>C.                                \tag{24}
```

We first give an integer inequality. On $m$ distinct labels, as in Section 7, write $e=|B|$ and $f=|U|$. For $r=m-6$ we have

```math
e+\frac23 f\ \ge\
 \frac13\binom m3-\frac23+\frac{17}{250}r^2
             +\frac16r+\frac1{270}r^3.                \tag{25}
```

Here are the small bounds used to prove (25), shown after multiplication by 3 on the left:

| $m$ | 0–3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lower bound on $3e+2f$ | 0 | 2 | 8 | 18 | 34 | 56 | 87 | 124 |

The case $m=4$ is immediate. On five labels use $e+f\ge3,\ 2e+f\ge5$. On six labels sum the first five-label inequality over the six restrictions, giving $3e+2f\ge18$.

For seven labels Section 7 gives $e+f\ge12,\ 2e+f\ge21$. Equality $3e+2f=33$ would require $e=9,f=3$. Summing the six-label inequalities over the seven restrictions gives $12e+6f=126$, so every restriction attains equality. Thus its number of uncovered four-sets is divisible by 3. Since there are just three such sets altogether, every deletion preserves either all three or none. This would make three distinct sets have identical membership at every label, which is impossible.

On $m\ge7$ labels write $p=e/\binom m3,\ q'=f/\binom m4$. Averaging the two inequalities on seven labels gives

```math
35(p+q')\ge12,\qquad 35(2p+q')\ge21.
```

For $m=8$, take weights $2/3$ and $1/6$ to get $35(p+5q'/6)\ge23/2$, so $3e+2f\ge3\cdot56\cdot(23/70)>55$. For $m=9,10$, the coefficient of $q'$ in $(e+2f/3)/\binom m3$ is $(m-3)/6\ge1$, so $3e+2f\ge36\binom m3/35$. Rounding up gives the table.

Direct substitution in the table proves (25) for $0\le m\le10$. For $m\ge11$, use $e+f\ge20$ on eight labels. This follows by averaging $e+f\ge12$ on seven labels, since $e+4f/5\ge56\cdot12/35>19$ on eight. Averaging back up and using $(m-3)/6\ge5/4$ gives $e+2f/3\ge (5/14)\binom m3$. The difference between this bound and the right side of (25) is

```math
\frac87+r\left(\frac{r^2}{3780}-\frac{89r}{10500}+\frac8{63}\right)>0,
```

since the quadratic has negative discriminant. This proves (25).

Now select label $i$ independently with probability $6x_i$, obtaining $M$ labels. On the selected labels use their induced triples and uncovered four-sets, with counts $e,f$. Being uncovered depends only on the four labels themselves, so

```math
F=s+\frac1{36}\mathbb E(e+2f/3),\qquad
 s=\sum_i x_i^2,\quad u=\sum_i x_i^3 .
```

Independence gives

```math
\mathbb E M=6,\quad
 \mathbb E(M-6)^2=6-36s,\quad
 \mathbb E(M-6)^3=6-108s+432u,\quad
 \mathbb E\binom M3=36(1-3s+2u).
```

The second and third central moments are sums of the individual centered moments, since every mixed term contains a factor with zero mean. Substitution into (25) yields

```math
F\ge\frac{529}{1620}+\frac1{4500}
     -\frac{89}{1125}s+\frac{32}{45}u.
```

Use $u\ge s^2$ and minimize the resulting quadratic to obtain (24). $\square$

## 9. At most three labels can have mass at least one sixth

Work with a least counterexample as in Section 5, with ties settled by maximizing $|B|$. Scale masses to $v_i=6x_i$, so $\sum_i v_i=6$, $v_i<15/8$ by Section 6 and

```math
G:=36 F=\sum_i v_i^2+\sum_{ijk\in B}v_iv_jv_k+
                 \frac23\sum_{ijkl\in U}v_iv_jv_kv_l .
```

It suffices to reach $292/25=11.68$, since $36C=308-112\sqrt7<292/25$ by $463^2<7\cdot175^2$. Call a label heavy if $v_i\ge1$ and light otherwise. In these units (17) becomes

```math
\sum_{k:ijk\in B}v_k+\frac23\sum_{\{k,l\}:ijkl\in U}v_kv_l<2.
                                                        \tag{26}
```

In particular, each pair has at most one heavy completion in $B$. For a light label $t$, the heavy pairs $ij$ with $tij\in B$ form a matching $J_t$. Write $l$ for the total light mass in the new units. We need only the terms in $G$ using at most two light labels.

**Five heavy labels.** Six would force all masses equal and are already excluded. On five heavy labels, the complements of the chosen triples form a matching by (26). With at most one edge, some heavy pair would lie in three uncovered four-sets of heavy labels, contradicting (26). Thus the heavy triples are $oab,ocd$, with one uncovered four-set $abcd$.

Write $v_i=1+z_i$ on the heavy labels, $d=\sum z_i=1-l$, $p=d-z_o$. The constant, linear and quadratic terms on the heavy labels alone give a lower bound

```math
\frac{23}3+\frac{11}3d+\frac{z_o}3+
 z_o^2+z_o p+\frac58 p^2
 \ \ge\ \frac{23}3+\frac{11}3d+\frac58 d^2 .
```

Indeed, on each of the pairs $ab,cd$, the two squares and $5/3$ of their product contribute at least $11/12$ of the squared pair sum. Between pairs the coefficient is $2/3$. Minimizing at equal pair sums gives $5p^2/8$. The second inequality follows from $d\le1$.

The coefficient of each single light mass $v_t$ is at least $10/3+2d/3$. Of the eight missing heavy triples, the matching $J_t$ can meet at most $3|J_t|$. Every remaining triple contributes at least $2/3$ through an uncovered four-set with $t$. This proves the bound unless the matching covers six missing triples with two pairs. Then both pairs run between $ab$ and $cd$. For instance for $ac,bd$, the residual triples are $oad,obc$. The constant contribution is $10/3$ and every $z_i$ has coefficient at least $4/3$.

For a pair of light labels $s,t$, at most four heavy pairs are covered by $J_s\cup J_t$. If $sti\in B$ with heavy $i$, this covers at most four more heavy pairs, leaving at least two. Thus the coefficient of $v_s v_t$ is at least $1+4/3>2$, or at least $6\cdot2/3$ without that completion. Together with the light squares these terms give at least $l^2$. Consequently

```math
G\ge \frac{23}3+\frac{11}3d+\frac58d^2+
       (10/3+2d/3)(1-d)+(1-d)^2
 =12-d+\frac{23}{24}d^2\ge12-\frac6{23}>\frac{292}{25}.
```

**Four heavy labels.** Here $z_i=v_i-1,\ d=\sum z_i=2-l$. Complete each matching $J_t$ arbitrarily to one of the three perfect matchings on the heavy labels. This assigns the light labels to three classes. For light labels $s,t$ of the same class, the four heavy pairs outside that perfect matching form a cycle. A heavy completion of $st$ covers only two cycle edges. The coefficient of $v_s v_t$ is therefore at least 2, whether or not such a completion exists.

For distinct classes the two pairs of the third perfect matching remain. With no heavy completion of $st$ the coefficient is at least $4/3+2d/3$ by expanding the two products. If either $J_s$ or $J_t$ has fewer than two edges, at least three pairs remain and the bound 2 also applies in this case of no completion. With a heavy completion $i$, one pair $jk$ of the third matching avoids $i$, so the coefficient is at least

```math
v_i+\tfrac23 v_jv_k\ \ge\
 \tfrac53+\tfrac23(d-z_{\max}),\qquad z_{\max}=\max_i z_i.
```

Define

```math
q=\min(2,5/3+2(d-z_{\max})/3),\qquad
 q_2=\min(q,4/3+2d/3).
```

Thus between classes the coefficient is at least $q$ unless both matchings have size two, when it is at least $q_2$. Write $h$ for the total light mass having matchings of size two. The sum of pair products between distinct classes of total mass $l$ is at most $l^2/3$, by Cauchy–Schwarz on the three class masses. The same holds for the subfamily of mass $h$. Including the light squares, the contribution with exactly two light factors is at least

```math
\frac{1+q}{3}l^2-\frac{q-q_2}{3}h^2 .                \tag{27}
```

If $d\ge11/8$, then $q_2=2$ since $z_{\max}<7/8$. Choose a light label having the smallest coefficient in the terms with exactly one light factor. Replace all light mass by a single label with its matching. This leaves the heavy cost unchanged, can only decrease the linear terms, and costs exactly $l^2$ for the remaining terms. The resulting five-label cost is at least $36C$ by Section 5. We can assume $d<11/8$.

There is at most one chosen heavy triple by (26). First suppose there is none. All four heavy labels have $z_i<1/2$, since they are together in $U$. Their contribution is at least $14/3+8d/3+d^2/2$, by expanding the four squares and $2/3$ of the fourfold product and using $\sum z_i^2\ge d^2/4$. The coefficient of a single light label is at least $2+d$. A perfect matching gives this directly. A one-edge matching leaves two missing heavy triples, and the two triples together with its edge give constant term $7/3$ and linear coefficients at least 1. An empty matching leaves four such triples. Also $q_2\ge\min(2,4/3+2d/3)$. Hence

```math
G\ge\frac{14}3+\frac83d+\frac12d^2+(2+d)(2-d)
   +\left(\frac79+\frac29\min(d,1)\right)(2-d)^2 .
```

For $d\le1$, use $(2-d)^2\ge1$ in the term multiplied by $2d/9$ to get at least $106/9-2d/9+5d^2/18$. For $d\ge1$ the expression is $38/3-4d/3+d^2/2$. Both exceed $292/25$.

It remains to treat one chosen heavy triple. Call it $abc$, and write $o$ for the remaining heavy label, $z=z_o,\ p=d-z$. The heavy terms contribute at least

```math
H=5+3d-z+z^2+\frac23p^2+
                 \frac12\sum_{i=a,b,c}(z_i-p/3)^2 .
```

Indeed, this drops only the product $z_a z_b z_c$. For a perfect matching the coefficient of a single light mass is at least $L_2=2+d$. Otherwise it is at least

```math
L_1=5/3+2d/3+z+2zp/3 .
```

For one edge $oa$, this follows by expanding $v_o(v_a+2v_bv_c/3)$. For an edge $ab$ use $v_a v_b+2v_o v_c(v_a+v_b)/3$, with constant $7/3$, linear coefficients at least $4/3$, and the indicated cross terms at least $2zp/3$. For no edge all three missing triples through $o$ contribute.

Combining with (27) gives a concave quadratic lower bound in $h\in[0,l]$. Its minimum is at an endpoint, so it suffices to check

```math
G_i= H+L_i(2-d)+\frac{1+q_i}{3}(2-d)^2,\qquad
 i=1,2,\quad q_1=q.
```

For $G_2$, minimize the quadratic in $z$ over the reals after dropping the sum of squares in $H$. With $q_2$ replaced temporarily by $5/3$ this gives

```math
A(d)=\frac{2233}{180}-\frac{43}{45}d+\frac{13}{45}d^2.
```

On $0\le d\le1/2$ a valid bound is $A(d)-(1-2d)(2-d)^2/9$. It is concave there and both endpoint values exceed $292/25$. On $[1/2,1]$, use $A(d)\ge A(1)>292/25$. On $[1,11/8]$ a valid bound is

```math
A(d)+\tfrac29(d-7/8)(2-d)^2.
```

It decreases to $1869/160>292/25$. Indeed the correction has derivative $2(2-d)(15/4-3d)/9$, at most $1/6$ up to $5/4$ and nonpositive thereafter. On the first interval $A'(d)\le A'(5/4)<-1/6$.

For $G_1$ the bound is

```math
\frac{35}3+\frac89(d-1/2)^2+
 (1-d-2d^2/3)z+\frac{1+2d}3 z^2+
 \frac12\sum_{i=a,b,c}(z_i-p/3)^2+
 \frac29\min(1/2,d-z_{\max})(2-d)^2 .                 \tag{28}
```

For $d\le2/3$ the coefficient of $z$ is positive. Outside $[3/8,5/8]$ the first two terms alone exceed $292/25$. Inside this interval, if $d-z_{\max}\ge1/16$, the last term exceeds $1/75$, which suffices. Otherwise $z_{\max}>d-1/16$. If $z=z_{\max}$, the linear term in $z$ exceeds $1/75$. If the maximum is among $a,b,c$, the sum of squares with its factor $1/2$ is at least $3(2d/3-1/16)^2/4>1/75$.

Finally, for $2/3\le d\le11/8$, put $b=(d+2d^2/3-1)_+/(d-1/2)$. This is nondecreasing by differentiation. Minimizing the two terms in $z$ in (28) costs at most $3b^2(d-1/2)^2/[4(1+2d)]$. On the four intervals below the stated upper bounds follow by using the right endpoint for $b$ and the left for the denominator:

| Interval | $b$ at most | $3b^2/[4(1+2d)]$ at most |
| --- | --- | --- |
| $[2/3,3/4]$ | $1/2$ | $1/12$ |
| $[3/4,1]$ | $4/3$ | $8/15$ |
| $[1,5/4]$ | $31/18$ | $3/4$ |
| $[5/4,11/8]$ | $15/8$ | $4/5$ |

On each interval the remaining coefficient of $(d-1/2)^2$, multiplied by its value at the left endpoint, exceeds $1/75$. Thus $G_1>292/25$ as well. This finishes the exclusion of four or more heavy labels. $\square$

## 10. A lower bound on the total excess at heavy labels

Continue to use units of $1/6$ for masses. Suppose $1\le k\le3$ labels are heavy, with masses $1+z_i$, and put $d=\sum z_i$. We prove

```math
d\le1/2\quad\Longrightarrow\quad G>292/25.       \tag{29}
```

This step applies to any system in (12) with $w=0$ satisfying these mass constraints. Unlike Section 9 it uses no optimality conditions.

### An integer estimate with one distinguished vertex

For $m$ labels let $e,f$ have their earlier meanings. Write $e_i,f_i$ for the numbers of the respective sets containing label $i$, $g=e+2f/3$ and $\gamma_i=e_i+2f_i/3$. For $m\ge5$, counting four-sets through $i$ gives

```math
e+(m-4)e_i+f_i\ge\binom{m-1}3,\qquad
 \gamma_i\ge\frac{\binom{m-1}3-e}{m-4}\quad(m\ge6).    \tag{30}
```

In fact, a triple through $i$ contributes to $m-3$ such four-sets, and any other triple contributes to one.

We need the following integer bounds, which refine those in (25).

| $m$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $3g$ at least | 18 | 35 | 58 | 88 | 128 | 177 | 236 |
| $6g+3\gamma_i$ at least | 45 | 81 | 131 | 196 | 279 | 382 | 507 |

We verify the first row.

* For seven labels, the remaining ways to have $3g=34$ after imposing the two inequalities of Section 7 are $(e,f)=(10,2),(8,5)$. In the first, the two uncovered four-sets cannot share a triple, since adding it would give an eleven-triple cover. Sum $3e'+2f'-18$ over the six-label restrictions, with primed counts in each restriction. The total is $12e+6f-126=6$. Each of the two uncovered four-sets survives three deletions, and they can survive together at most once. At least four restrictions have $f'=1$, each costing at least two excess units by divisibility by 3, a contradiction. In the second case the total is zero. All $f'$ are multiples of 3. Thus the five complementary triples of the uncovered sets have degrees 0 or 3, so use just five vertices. Within these five vertices their complements are a 2-regular graph, a five-cycle. All uncovered four-sets consist of the remaining fixed pair and an edge of this cycle. Taking the fixed pair with each of three vertices meeting every cycle edge produces an eleven-triple cover, again impossible.
* On eight labels averaging $g\ge35/3$ from seven gives $e+8f/15\ge56/3$. Also $e+f\ge20$. The weighted average with weights $5/7,2/7$ gives $g>19$, so $3g\ge58$.
* On nine labels $e+f\ge30$ follows from averaging the eight-label bound 20 and using $f\ge0$. If equality holds, fill each uncovered four-set with a triple, avoiding one fixed vertex $i$ in every addition. A cover by at most 30 triples must have exactly 30, and each deletion leaves exactly 20 by averaging. The degree of $i$ in the original triples is therefore 10. As $i$ is arbitrary, $e=30$. Otherwise $e+f\ge31$. If $g\le29$, we have $f\ge6$, hence $e+4f/9\le29-12/9<28$, contrary to averaging $g\ge35/3$ from seven labels.
* On ten labels $e+f\ge44$. Indeed a cover by at most 43 triples would require exactly 43 by averaging over nine-subsets, with nine deletions giving 30 and one giving 31. Call the vertex with the latter deletion special. Its degree is 12 and every other degree is 13. After deleting any nonspecial vertex each remaining degree is 10 by the nine-label equality case. Hence every pair through the special vertex has degree 2. Their sum $18$ must equal twice its degree $24$, impossible. For the bound on $g$, averaging down to eight labels gives the coefficient $14/15$ on $f$ in the eight-label expression. Interpolating $g\ge58/3$ and $e+f\ge20$ there gives $g\ge(120/56)(298/15)>127/3$ on ten labels.
* On $m=11,12$, use $g\ge(5/14)\binom m3$ as in Section 8 and round upward in units of $1/3$. We will also use $e+f\ge61,82$, respectively, by successive averaging and rounding starting with 44 on ten.

For the second row, use (30), $e=3g-2(e+f)$ with the established lower bound for $e+f$, and integrality of $3\gamma_i$. When (30) is tight through $i$, two of the $e_i$ triples sharing another vertex would cover some four-set through $i$ twice. More generally, on the other $m-1$ vertices take the link graph with $e_i$ edges. At least
$\binom{m-1}3-(m-3)e_i$ triples there contain no link edge. This lower bound increases by at least one if the edges are not disjoint. All those triples must be selected or give one of the $f_i$ uncovered four-sets.

* At $m=6$, if $g\ge19/3$ then $g+\gamma_i/2\ge g+(10-g)/4\ge29/4$; to reach $15/2$, it suffices here to use $e\le5$ when $g=19/3$. For $g\ge20/3$ the bound with $e\le g$ already suffices. If $g=6$, either $e=4,f=3$ or $e=6,f=0$, by $3e+f\ge15$. In the former case the triples share no pair, every degree is 2 and $f_i=2$. In the latter case the complementary triples cover all pairs, hence every complementary degree is at least 3 and therefore exactly 3.
* At $m=7$, if $e\le9$, then $\gamma_i\ge11/3$ and $g\ge35/3$. For $e=10$ use $f\ge3$. For $e=11,f=1$ only $e_i=3,f_i=0$ could give $\gamma_i<11/3$. Then the three link edges must be disjoint, and the other eight selected triples must be precisely the transversals of these three pairs. Their three pairwise unions of two pairs are uncovered, a contradiction. If $e=11,f>1$ use (30). For $e=12$, $\gamma_i\ge3$ when $f=0$, and (30) suffices otherwise. Larger $e$ gives the bound directly or by (30).
* At $m=8$, for $g=58/3$ we have $e\le18$, even. If $e=18$, a value $\gamma_i<5$ would require $e_i=4,\ f_i\le1$, since $4e_i+f_i\ge17$. Four link edges on seven points leave at least 16 triples containing none of them, more than $18-4+1$. For $e\le16$ use (30) and its integer form $4e_i+f_i\ge19$ to get $\gamma_i\ge5$. For $g=59/3,\ e\le19$ we need $\gamma_i\ge13/3$, which fails only potentially for $e=19,e_i=4,f_i=0$, excluded by the same link count. For $g\ge20$ use (30) and round $6g+3\gamma_i$ upward.
* At $m=9$, $g=88/3$ implies $e\le26$, even. We need $\gamma_i\ge20/3$. For $e\le24$ use (30) and round. For $e=26$, $5e_i+f_i\ge30$ leaves only the possible exception $e_i=6,f_i=0$, but six link edges on eight points leave more than $56-6\cdot6=20$ triples. If $g=89/3$, then $e\le27$ and $\gamma_i\ge6$ by rounding. If $g\ge30$, round $6g+3(56-g)/5$ upward.
* For ten labels $g=128/3$ implies $e\le40$ and $6e_i+f_i\ge44$, hence $\gamma_i\ge8$. For $g\ge43$, round $6g+3(84-g)/6$ upward. For eleven labels and $g=59$ use $e\le55$; for twelve and $g=236/3$ use $e\le72$. Otherwise use (30) with $e\le g$ and round up.

### A polynomial valid for unequal masses

Let $r=m-6$, and set

```math
P_0(r)=6+4.27r+0.91r^2+0.06r^3,\qquad
 P_1(r)=7.5+4.95r+0.965r^2+0.0575r^3 .
```

All decimals in this proof are exact rationals. Give up to three labels masses $1+z_i$ with $z_i\ge0,\ \sum z_i=d\le1/2$, and the remaining labels mass 1. Write $\Psi$ for the total triple and four-set cost, with the same coefficients as in $G$. We claim that for $m\ge1$,

```math
\Psi\ge (1-2d)P_0(r)+2dP_1(r)+\frac23\sum_{i<j} z_i z_j.       \tag{31}
```

Indeed its constant and linear terms are $g+\sum z_i\gamma_i$. Each pair occurs with quadratic coefficient at least $2/3$ if it lies in any selected triple or uncovered four-set. If not, each pair among the remaining $m-2$ vertices must be completed by one of the two original vertices to a selected triple. Hence

```math
g\ge\binom{m-2}2+\min g_{m-2},
```

where the last term is the lower bound for the remaining labels. Thus we may use either the quadratic terms or a margin of $1/18$ in $g+\frac12\min_i\gamma_i\ge P_1$, since $(2/3)\sum_{i<j}z_i z_j\le 2d^2/9\le 2d/18$.

For $m=6,7$ the table gives $g\ge P_0,\ g+\gamma_i/2\ge P_1$. If some quadratic coefficient is zero, the preceding pair observation gives $g\ge20/3,38/3$, respectively. At six labels a missing pair requires $e\ge6$ and $g\ge20/3$, so $e=6$ gives $\gamma_i\ge2$ and $e\ge7$ gives $g+\gamma_i/2\ge7+3/4$. At seven labels (30) gives the required margin. For $8\le m\le12$ direct substitution into the table gives $g\ge P_0,\ g+\gamma_i/2\ge P_1+1/18$.

At $m=13$, averaging from ten uses coefficient $20/21$ on $f$ there. Interpolate $g\ge128/3,\ e+f\ge44$ on ten labels to get $g\ge (286/120)(44-4/21)>104$, and apply (30). For $m\ge14$, let $g_*=(11/30)\binom m3$, obtained by averaging $e+f\ge44$ from ten. Then $g\ge g_*>P_0$ by expansion, and

```math
g+\gamma_i/2-P_1\ge
 g_*+\frac{\binom{m-1}3-g_*}{2(m-4)}-P_1
 =\frac{13r^3}{3600}+\frac{r^2}{225}+\frac r{120}
             +\frac{37}{60}-\frac{7}{30(r+2)}>\frac1{18}.
```

For $m\le3$ both polynomials are below $-1/18$. For four labels with no triple the single uncovered set gives the claim by expansion. With a triple omitting vertex $i$, its cost is at least $1+d-z_i$, which suffices since $\sum_{j<k}z_j z_k\le d(d-z_i)$. On five labels $g\ge8/3>P_0$. If $e=2,f=1$, the two triples meet at one vertex, all pairs have the required quadratic coefficients and every $\gamma_i\ge5/3$. If $e=3,f=0$, the graph of complementary pairs has degrees $2,1,1,1,1$. Only one vertex $i$ has triple degree 1, so the linear terms contribute at least $d+(d-z_i)$, sufficient as for four labels. In every other case $g+\gamma_i/2\ge 11/3>P_1+1/18$ by $e+f\ge3,\ 2e+f\ge5,\ e+e_i+f_i\ge4$. This proves (31).

### Sampling only the light labels

Keep the $k$ heavy labels deterministically at their given masses. Independently retain each light label of mass $y$ with probability $y$, giving it mass 1 if retained. The expected triple and four-set cost is unchanged by independence. With $M$ the total number retained, the variable $r=M-6$ has mean $-d$, variance $V=\sum_{\rm light}y(1-y)$ and third centered moment $\sum_{\rm light} y(1-y)(1-2y)$. The original square cost is $6+d+\sum z_i^2-V$.

The cubic interpolated in (31) has constant $6+3d$, linear coefficient $4.27+1.36d$, quadratic coefficient $b=0.91+0.11d$ and cubic coefficient $c=0.06-0.005d$. Moreover $\sum z_i^2+(2/3)\sum_{i<j}z_i z_j\ge \sigma d^2$, where $\sigma=(1+2/k)/3$. Taking expectations in (31) now gives

```math
G\ge12-0.27d+(\sigma-0.45)d^2+0.05d^3+0.005d^4
 -\sum_{\rm light}y(1-y)(1-b+3dc-c+2cy).
```

For each light label the factor multiplying $y$ in the loss is at most

```math
\frac{(1-b+3dc+c)^2}{8c}
 =\frac{(0.15+0.065d-0.015d^2)^2}{0.48-0.04d}
 \le0.047+0.0455d .
```

The first estimate maximizes a quadratic in $y$. For the second the difference after clearing the denominator is
$0.00006+0.00046d-0.001545d^2+0.00195d^3-0.000225d^4$, positive since $d\le1/2$ and $0.00046-0.001545d+0.0018375d^2>0$.

As the light mass is $6-k-d$, we conclude

```math
G\ge12-0.047(6-k)
       -(0.223+0.0455(6-k))d+(\sigma-0.4045)d^2+0.05d^3 .
```

For $k=2,3$ this decreases through $d=1/2$, with both endpoint values greater than $292/25$. For $k=1$ the quadratic part is $11.765-0.4505d+0.5955d^2$. On $[0,1/4]$ use its endpoint value at $1/4$. On $[1/4,1/2]$ use its unrestricted minimum plus $0.05/64$. Both bounds exceed $292/25$, proving (29). $\square$

### Three heavy labels cannot themselves form a chosen triple

If $abc\in B$ are the three heavy labels, the light labels $s$ for which none of $abs,acs,bcs$ is in $B$ have total scaled mass at least $3/2$ by (18). Thus there are at least two, say $s,t$. Some heavy label $i$ must complete $st$ to a chosen triple. Otherwise adding $sti$ saves the two uncovered sets formed by adjoining either remaining heavy label, contradicting (18). By (26) the other two heavy labels $j,k$ do not complete $st$. Hence $stjk$ is uncovered and

```math
2>v_i+\tfrac23 v_jv_k\ge5/3+2d/3,
```

contrary to (29). In fact the same proof shows that when there are three heavy labels, at most one light label can have empty matching $J_s$.

## 11. The case of just one heavy label

Suppose only $o$ is heavy, with mass $H=1+d$ in the units of Section 9. By (29) and Section 6, $3/2<H<15/8$. Choose the tie rule maximizing $|B|$, so that no uncovered four-set contains $o$. Write $t=6-H$ for the sum of the light masses $y_i$, and put $V=\sum_i y_i(1-y_i)$. We will obtain incompatible restrictions on $V$.

### First bound, from the number of light labels retained

In the sampling of Section 10, we can use the following additional polynomial at root mass 2 when $f_o=0$:

```math
g+e_o\ge P_2(r)=\frac{26}3+\frac{509}{90}r+r^2+\frac2{45}r^3,\qquad r=m-6.  \tag{32}
```

Here the sampled template still has $f_o=0$. We prove (32) on every such template.

Let the root link be the graph on $m-1$ other vertices with $ij$ an edge when $oij\in B$. Write $h=e_o$. Every triple spanning no link edge is in $B$. The number of such triples is

```math
\binom{m-1}3-(m-3)h+
 \sum_i\binom{\deg(i)}2-\#\{\text{link triangles}\}.
```

The last two terms together are at least $2/3$ of the degree sum of binomial coefficients, since each triangle accounts for three pairs of incident edges. Also, if the link has two disjoint edges, their four vertices contain no triple spanning zero link edges. There must then be an extra cost of at least $2/3$ from this four-set or one of its triples.

* For $m\le3$, $P_2\le0$. For $m=4,5$, use $g+e_o\ge1,4$, respectively, by $f_o=0$ and counting four-sets through $o$.
* For $m=6$, $h\ge3$ gives $g+h\ge9$. If $h\le1$, there are at least $10-3h$ forced triples away from $o$, giving $g+h\ge10-h$. If $h=2$ there are at least five forced triples for adjacent edges, or four plus the extra cost $2/3$ for disjoint edges.
* For $m=7$, $h\ge4$ gives $g+h\ge35/3+4$, and $h\le2$ gives $g+h\ge20-2h$. With $h=3$ disjoint edges there are eight forced triples and three pairwise unions of two edges. These unions have pairwise intersection of size two, so each costs an additional $2/3$ or more. If $h=3$ and the edges are not disjoint there are at least nine forced triples, plus $2/3$ if there is a disjoint pair. Without a disjoint pair the link is a star or triangle and at least ten triples are forced.
* For $m=8$, $h\ge5$ gives $g+h\ge58/3+5$, and $h\le3$ gives $g+h\ge35-3h$. With $h=4$ at least sixteen triples are forced by overlap. A matching of two adds $2/3$, and without one the link is a star, forcing at least twenty triples.
* For $m=9$, $h\ge7$ gives $g+h\ge88/3+7$, and $h\le5$ gives $g+h\ge56-4h$. If $h=6$ the link degrees sum to 12 on eight vertices. The overlap correction is at least $8/3$, so at least 23 triples are forced, hence $e\ge29$. If $e=29$ then $f\ge2$ by the equality case on nine labels in Section 10. Thus $g+h\ge36$.
* For $m=10$, use $g+h\ge128/3+8$ if $h\ge8$, and $g+h\ge84-5h$ if $h\le6$. For $h=7$, add an overlap correction of at least $10/3$ to $84-5h$.
* For $m\ge11$, use $g+h\ge g+(\binom{m-1}3-g)/(m-4)$ by (30). Substitute $g\ge59,236/3,104$ for $m=11,12,13$, respectively. For $m\ge14$, substitution of $g_*$ from Section 10 leaves an excess over $P_2$ of $r^3/60+r^2/45-47r/180+7/30-7/[15(r+2)]>0$.

Since $f_o=0$, the triple and four-set cost with root mass $1+d$ is $g+d e_o$. Interpolating (31) at $d=1/2$ and (32), a lower bound is $(2-2d)P_1+(2d-1)P_2$. As in Section 10, $r$ has mean $-d$, variance $V$ and third centered moment at least $-V$. Adding the original square cost $6+d+d^2-V$ gives

```math
G\ge A(d)-B(d)V,
\quad
 \begin{aligned}
 A(d)&=\frac{37}3-\frac{41}{45}d+\frac{467}{900}d^2+
                \frac{47d^4-d^3}{1800},\\
 B(d)&=\frac{253+208d-141d^2}{1800}.
 \end{aligned}
```

On $[1/2,7/8]$, $A(d)>11.94$ and $B(d)<0.184$. For the first use $d^4\ge27d/16-243/256$ by the tangent at $3/4$, and $-d^3\ge-d^2$, then minimize the quadratic. For the second maximize the displayed quadratic. Consequently $G<292/25$ requires

```math
V>7/5.                                                \tag{33}
```

### Second bound, from pairs of disjoint link edges

Return to the actual masses. Write $a=2-H$ in this section only. Keep the root link graph just defined. Let $g_i$ be the total mass of neighbors of $i$, so $g_i<2$ by (26) on $oi$. Write

```math
\theta_i=y_i+g_i,\quad E=\sum_{ij\text{ edge}}y_i y_j,\quad
 S=\sum_i y_i^2,\quad W=S+2E=\sum_i y_i\theta_i,\quad
 D=\sum_i y_i^2 g_i^2.
```

Here all graph edges, triples, and four-sets are unordered. A weighted count of a configuration uses the product of its vertex masses. Let $T$ count triples spanning zero link edges. They are all in $B$. Let $B_j$ count the remaining selected triples away from $o$ spanning $j$ link edges, and let $q$ be $2/3$ of the weighted count of uncovered four-sets.

Every link triangle belongs to $B$. Indeed suppose its triple is absent, has mass sum $b$, and let $p\le3/2$ be the mass of labels giving an uncovered four-set with it, by (18). Summing (26) on its three pairs gives

```math
6>3H+t-b+(2b/3-1)p .
```

The root contributes $3H$, every other outside label contributing at least its mass unless it gives an uncovered set. We have $b<3$ since each pair sum is at most the third vertex's neighbor mass, less than 2. If $b\ge3/2$, the right side is at least $6+2H-b>6$. If $b<3/2$, it is at least $6+2H-3/2>6$. This proves the assertion. By (26) every vertex of any link triangle has mass less than $a$.

Let $P$ count open wedges, i.e. two incident link edges with nonadjacent other endpoints. Let $P_2'$ count all wedges, open or closed, with an additional factor equal to the center mass. Finally let $M$ count unordered pairs of disjoint link edges. We claim

```math
P/3+B_1+B_2+B_3+(1-a/4)q
      \ge M/3+P_2'/6=E^2/6-D/12 .                       \tag{34}
```

For the equality, the square $E^2$ contains once each squared edge product, twice $P_2'$, and twice $M$. The quantity $D$ contains twice each squared edge product and twice $P_2'$.

For the inequality allocate $1/3$ per wedge, including closed wedges since every triangle supplies three and belongs to $B_3$. Deduct $P_2'/6$ first. A wedge centered at $i$ now has coefficient $1/3-y_i/6$ available. We pay $1/3$ per matching of two disjoint edges, in the following order, using the same rule for all matchings on a given four-set.

1. If there is a selected triple of type 1, charge one such triple. Every matching must use its one edge. The fourth vertex must be a neighbor of the isolated vertex of the triple. Their total mass is less than 2, so the charge coefficient is at most $2/3$.
2. Otherwise if there is a selected triple of type 2, charge one such triple and its wedge, say centered at $i$ with ends $j,k$. The weighted number of matching completions per occurrence of the triple is at most $g_j+g_k-2y_i$. Its charge coefficient is at most $(4-2y_i)/3$, covered by $1+1/3-y_i/6$.
3. If a triangle remains, fix one, say $ijk$. A matching uses an edge from one triangle vertex, say $i$, to the fourth vertex $l$, and the opposite edge $jk$. Charge $1/6$ to each of the wedges $jil,kil$, centered at $i$. For a fixed wedge there are two choices of which end is in the triangle. For either choice, the other triangle vertex has total possible mass less than $a$, by (26) on the corresponding link edge which already has root completion $o$. The matching is determined by that choice and that extra vertex. Thus the total charge coefficient is at most $a/3\le1/6$. Such a center has $y_i<a\le1/2$, leaving at least $1/12$ of wedge coefficient.
4. All remaining four-sets with a matching are uncovered. Indeed a matching prevents a triple with zero link edges, and all other possibilities for selected triples were handled. Their available coefficient is $(1-a/4)2/3\ge7/12$, enough for a single matching. Two matchings in a triangle-free four-set form a four-cycle. Pay the remaining $1/12$ with $1/48$ from each of its four open wedges. Each wedge has possible fourth vertices of total mass less than 2, and thus spends at most $1/24$. Such wedges cannot have been charged in step 2, and even those charged in step 3 have sufficient coefficient left.

This accounts for all multiplicities and proves (34).

Inclusion and exclusion on ordered triples, counting equality also as adjacency, gives

```math
T=t^3/6-tW/2+\tfrac13\sum_i y_i\theta_i^2+P/3 .
```

Indeed the mass of triples with both incident pairs adjacent in this convention is $\sum_i y_i\theta_i^2$. Subtracting the mass with all three pairs adjacent leaves exactly $2P$. Put $\mu=3t/8$. Completing the square now yields

```math
T+tW/4=23t^3/192+\tfrac13\sum_i y_i(\theta_i-\mu)^2+P/3.
```

Since $y_i g_i\le\theta_i^2/4$ and $g_i<2$, another completion gives

```math
\begin{aligned}
 \tfrac13\sum_i y_i(\theta_i-\mu)^2-D/12
 &\ge \sum_i y_i\left((\theta_i-\mu)^2/3-g_i\theta_i^2/48\right)\\
 &\ge -\frac{\mu^2}{48}\sum_i\frac{y_i g_i}{1-g_i/16}
 \ge -\mu^2 E/21 .
 \end{aligned}
```

At the optimum the root derivative, by (21) in the new units, satisfies

```math
2H+E=(3G-H^2-S+q)/6 .
```

Use $4E=3G-H^2-W-12H+q$ in
$G=H^2+W-aE+T+B_1+B_2+B_3+q$. By (34) and the square completions,

```math
(1+3a/4)G\ge tH^2/4+3aH+23t^3/192+f(E),\qquad
 f(u)=u^2/6-3t^2u/448.                                 \tag{35}
```

Let $G_0=292/25$ and $E_0=(30.44-H^2-11H)/6$. We can replace $G,E$ in (35) by $G_0,E_0$. Indeed $S=t-V$ and (33) give $E_0-E\le(G_0-G)/2$. Both $E$ and $E_0$ lie in $[0,t]$ and $E_0>1$. If $E_0\le E$ the last term decreases. Otherwise $f'\le t/3\le3/2$ on this interval, so the increase is at most $3(G_0-G)/4$.

But with $z=H-3/2\in[0,3/8]$ the right side minus the left side of (35) at $G_0,E_0$ is strictly positive. Substituting $E_0=(11.69-14z-z^2)/6$, its coefficients from constant to cubic are respectively greater than $0.005,\ 0.21,\ -0.35,\ -0.24$, and the quartic coefficient is positive. Thus it exceeds

```math
0.005+z(0.21-0.35z-0.24z^2)>0.
```

This contradiction rules out one heavy label. $\square$

## 12. Two heavy labels

We prove that no counterexample has just two heavy labels. The argument here only needs the upper bound $15/8$ for the scaled masses and the lower bound $1/2$ for the total heavy excess. In particular, the optimality conditions need not hold after sampling.

Use the notation of Section 10, but write the two heavy masses as $1+d,1+z$, where $7/8\ge d\ge z\ge0$. Put $D=d+z\in[1/2,7/4]$ and $q=D-1$. On an $m$-label template consisting of the heavy pair and $m-2$ unit labels let $\Psi$ be its triple and four-set cost, and put

```math
\Phi=\Psi+(d-z)^2/2.
```

The added term will come from the two squares of heavy masses. Set $r=m-6,\ w=m-5$, and define

```math
\begin{aligned}
 A&=7.55+5.015r+0.9925r^2+0.0565r^3,\\
 B_*&=4.375+3.87w+0.909w^2+0.039w^3,\\
 J&=1.5+1.203w+0.18w^2-0.023w^3 .
 \end{aligned}
```

The key estimate, for every $m\ge2$, is

```math
\Phi\ \ge\
 P=\begin{cases}
 -2q A+(1+2q)B_* & -1/2\le q\le0,\\
 B_*+qJ & 0\le q\le3/4 .
 \end{cases}                                           \tag{36}
```

We give the implication first, followed by the integer proof of (36).

### Expectation

Sample the light labels as in Section 10. Now $w$ has mean $-q$, variance $V=\sum y(1-y)$ and third centered moment $\sum y(1-y)(1-2y)$, where $y$ runs over light masses, of total $3-q$. Since $d^2+z^2=D^2/2+(d-z)^2/2$,

```math
G=6+D+D^2/2-V+\mathbb E\Phi.
```

Write $P=p+a w+b w^2+c w^3$. Its coefficients are

```math
(p,a,b,c)=(4.375,3.87,0.909,0.039)+q\begin{cases}
 (1.808,1.341,0.172,-0.035)&q\le0,\\
 (1.5,1.203,0.18,-0.023)&q\ge0 .
 \end{cases}
```

In particular $c>0$. Completing a square as in Section 10 gives

```math
G\ge 7.5+2q+q^2/2+P(-q)-
       (3-q)\frac{(1-b+(3q+1)c)^2}{8c}.               \tag{37}
```

Here $P(-q)$ denotes evaluation at $w=-q$ with $q$ held fixed.

For $-1/2\le q\le0$, the expression before the loss is
$11.875-0.062q+0.068q^2+0.133q^3+0.035q^4\ge11.875$.
With $u=-q$, the numerator of the loss is

```math
(3+u)(0.13+0.09u-0.105u^2)^2
 \le 0.0507+0.0871u-0.0342u^2
 <0.195(0.312+0.28u).
```

The omitted terms in the first comparison sum to
$u^3(-0.0759+0.014175u+0.011025u^2)$, and the second comparison is a quadratic with negative discriminant.

For $0\le q\le3/4$, subtract $11.68$ in (37) and multiply by $8c=0.312-0.184q$. The lower bound becomes

```math
\begin{aligned}
 &(0.195-0.37q+0.206q^2+0.141q^3+0.023q^4)(0.312-0.184q)
 -(3-q)(0.13-0.086q-0.069q^2)^2\\
 &=0.01014-0.06734q+0.141624q^2-0.04006q^3-0.021183q^4+0.000529q^5 .
 \end{aligned}
```

Through $q=1/2$ this is at least $0.01014-0.06734q+0.116q^2>0$. On $[1/2,3/4]$ its derivative is concave by the sign of the third derivative, and is positive at both endpoints. Thus (36) implies $G>292/25$ in the entire range.

### The heavy pair in a unit template

Let $o,u$ denote the two designated labels. Use $g,\gamma_o,\gamma_u$ of Section 10 and put $\gamma=\min(\gamma_o,\gamma_u)$, $\Delta=|\gamma_o-\gamma_u|$. We may put the larger mass at the smaller incidence, say $\gamma_o=\gamma$. This can only decrease $\Phi$, since the product of the two masses is unchanged. If $j$ selected triples and $l$ uncovered four-sets contain both roots, write $\Gamma=j+2l/3$. Then

```math
\begin{aligned}
 \Phi&=g+D\gamma+R,\\
 R&=z\Delta+dz\Gamma+(d-z)^2/2
    =D^2/2+z[\Delta-d(2-\Gamma)].                       \tag{38}
 \end{aligned}
```

We always have $R\ge0$. If $\Gamma\ge t$ for $0\le t\le2$, then $R\ge tD^2/4$. The same bound holds if $\Delta\ge t$, since $d\le1$.

Of the $m-2$ remaining vertices, $j$ complete the heavy pair to a triple. Each pair among the others must be completed by at least one root or give one of the $l$ uncovered four-sets. Consequently

```math
e_o+e_u\ge2j+\binom{m-2-j}2-l,\qquad
 2\gamma+\Delta\ge 2j+\binom{m-2-j}2+l/3.             \tag{39}
```

In particular $R\ge D^2/2$ if $2\gamma\le T_m$, and in that case also $R\ge D^2/2+z(L_m-2\gamma)_+$, where

```math
\begin{aligned}
 T_m&=\min_{j=0,1}\left[2j+\binom{m-2-j}2-(2-j)\right],\\
 L_m&=\min_{0\le j\le m-2}\left[2j+\binom{m-2-j}2-(2-j)_+\right].
 \end{aligned}
```

Indeed if $j\ge2$ the bracket in (38) is nonnegative, and for either minimum use (39) and $d\le1$.

| $m$ | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- |
| $T_m$ | 4 | 7 | 11 | 16 | 22 |
| $L_m$ | 4 | 7 | 9 | 11 | 13 |
| $A$ | 7.55 | 13.614 | 22.002 | 33.053 | 47.106 |
| $B_*$ | 9.193 | 16.063 | 25.219 | 36.895 | 51.325 |
| $J$ | 2.86 | 4.442 | 6.108 | 7.72 | 9.14 |

For checks involving one root, we may add the opposite triple in each uncovered four-set through $o$. This leaves $h=e_o$ unchanged and makes $f_o=0$. The original $g+D\gamma$ is at least the new $g+Dh$ for $D\ge1/2$, since the cost removed per set is $2(1+D)/3\ge1$. At $D=1$ the saving is at least $f_o/3$. We use (38) and (39) only on the original template.

The following one-root bounds apply after this operation:

```math
\begin{array}{c|ccccc}
 m&6&7&8&9&10\\ \hline
 g+h\ \text{at least}&26/3&47/3&74/3&110/3&51 .
\end{array}                                             \tag{40}
```

For six and seven labels these were proved in Section 11. We justify the refinements for $m=8,9,10$.

* At eight labels, $g=58/3$ requires $(e,f)=(18,2)$ or $(16,5)$, by $e+f\ge20,\ e+8f/15\ge56/3$. In the former case fill the two uncovered sets with triples containing a fixed vertex whenever possible. A cover has size at least 20, and deleting any vertex leaves at least 12 triples. Thus $e_i+f_i\le8$ for every $i$. The sum of these degrees is 62, so every degree is at least 6. In the latter case all seven-label restrictions have $3g'=35$ by averaging. Hence $3e_i+2f_i=23$ for every $i$, impossible at a root with $f_o=0$. Thus $h=5$ requires $g\ge59/3$. Larger $h$ suffices directly. For $h\le4$ use the link counts of Section 11.
* At nine labels the eight-label bound gives $e+5f/9\ge29$ by averaging. Thus $g=88/3$ would require $f\le3$, incompatible with $e+f\ge31$ from Section 10 in this case. Hence $g\ge89/3$, enough for $h\ge7$. For $h\le5$ use $g+h\ge56-4h$, adding at least $4/3$ for overlap at $h=5$. For $h=6$ Section 11 gives $e\ge29$. To have $g<92/3$ we would need either $e=29,f=2$ or $e=30,f=0$, since $e+f=30$ forces $e=30$. The latter has every degree 10. In the former, exactly 23 triples must span zero link edges, so the overlap correction is 3. The sum of the binomial coefficients of link degrees is then 4, since it is at least 4 and at most $3\cdot3/2$. Thus four degrees are 2 and four are 1, with one triangle. The remaining components are a two-edge path and a single edge. Each of the three triangle edges with any of the three other edges gives a distinct uncovered four-set, since all nonroot triples selected span no edge. This contradicts $f=2$.
* At ten labels only $h=8$ needs more than the counts in Section 11. The link degrees sum to 16 on nine points, so the overlap is at least $14/3$, forcing at least $84-56+5=33$ nonroot triples. Thus $e\ge41$ and $e+f\ge44$ gives $g\ge43$. For later use, $h\le7$ gives $g+h\ge53$ by $84-5h$ and overlap at least $10/3$ for $h=7$.

### Proof of (36), up to six labels

For $m=2,3$ the right side is nonpositive on both intervals, as is seen at their endpoints. For $m=4$ it suffices to bound $\Phi$ below by

```math
\min\left\{7/8+D/2,\quad \tfrac23(1+D+D^2/4)\right\}.
```

With a triple we have $1+z+(d-z)^2/2\ge7/8+D/2$. Without a triple use the product of the two masses and the square in (38). The first bound is at least $P$ at all endpoints. The second exceeds $A=1.038$ at $D=1/2$ and grows with derivative at least $5/6$, greater than either slope of $P$.

For $m=5$, $A=3.471,\ B_*=4.375,\ J=1.5$. As in Section 5 drop any redundant triples, leaving a star forest as the graph of complementary pairs.
* With two disjoint edges, $g=8/3,\ \gamma\ge5/3,\ \Gamma\ge2/3$, so $\Phi\ge8/3+5D/3+D^2/6$.
* For a two-edge star and a disjoint edge, $g=3$. At most one incidence is 1, the others being 2. Thus $\Phi\ge 3+D+z+(d-z)^2/2\ge 23/8+3D/2$.
* With a four-edge star the center has incidence zero, all others 3. If the center is a root, (38) gives $\Phi\ge4+D^2/2+z$. With a three-edge star and one isolate, the corresponding bound is $11/3+2D/3+D^2/2$, since the center has incidence $2/3$ and all others at least $8/3$. Excluding the center only increases these lower bounds, by the direct incidence counts.
* With two adjacent edges, one edge, or no edge, the respective bounds $10/3+4D/3,\ 3+2D,\ 10/3+8D/3$ follow by counting the incidences in the uncovered four-sets.

Each bound is at least $P$ by substitution, using $z\ge q_+$ for the four-edge star.

For $m=6$, if $g=6$ the equality cases in Section 10 give either $\gamma=10/3$, or $\gamma=3$ and $\Gamma\ge1$. In the latter case the complementary triples cover the pairs and every incidence is 3, so the number of triples containing both roots equals the number containing neither. Thus we can use $6+10D/3$ or $6+3D+D^2/4$, respectively.

Suppose $g\ge19/3$. The following checks cover the incidences in multiples of $1/3$.
* For $\gamma\ge3$ use $19/3+3D$. For $\gamma=8/3$, $R\ge D^2/4$. Indeed if $\Gamma<1$, (39) with $j=0$ and $l=0,1$ gives $\Delta\ge2/3$ or $\Delta\ge1$, respectively. When $l=0$, the stronger $\Delta\ge1$ also holds: $e_o\le2$ and $e_u\ge6-e_o\ge4$. Thus $19/3+8D/3+D^2/4$ suffices. For $\gamma=7/3$, $e_o=1,f_o=2$, so $e\ge6$ by (30) and we have $22/3+7D/3$.
* For $\gamma\le2$ we have $R\ge D^2/2+z(4-2\gamma)$. If $g+\gamma\ge9$, this gives at least $9+2q+D^2/2$ on both intervals, since $z\ge q_+$. The remaining possibility is $g+\gamma=26/3$ by (40). It requires $f_o=0$, and by the six-label proof of (32) the two link edges are disjoint. The four triples spanning no link edge are selected, and the union of the two edges is uncovered. The other root is either the isolated link vertex, with $\Delta=2,\Gamma=0$, or an endpoint, with $\Delta=5/3,\Gamma=1$. In both cases the bracket in (38) is at least $1/4$ since $d\le7/8$. Hence

```math
\Phi\ge26/3+2q+D^2/2+(D-7/8)_+/4.
```

For clarity, the last expression has slope at most $3.25$ through $D=1$ and at least $3.25$ thereafter. The target slopes are $3.286,2.86$, and the bound at $D=1$ is $26/3+1/2+1/32>9.193$. For the other bounds above compare at the endpoints and at a quadratic minimum if interior. The close comparison is $6+3D+D^2/4-P$ on the first interval, minimized at $D=0.572$ with value greater than $0.011$.

### Proof of (36), seven to ten labels

We give the numerical comparisons in terms of $q$. All the target slopes and endpoint values are specified by the table after (39).

**Seven labels.** For $\gamma\le7/2$, (38)–(40) give

```math
\Phi\ge47/3+(7/2)q+D^2/2.
```

For $q\ge0$ this uses $z(7-2\gamma)\ge q(7-2\gamma)$. The bound exceeds $B_*$ at $q=0$, with slope $4.5$ there between the target slopes $4.898,4.442$.

For $\gamma=11/3$, $f_o\ge1$, so $g+\gamma\ge16$ by (40) and the saving from eliminating $f_o$. Also $R\ge D^2/2$. For $j\ge2$ this is immediate, and for $j=0$ use $\Delta\ge10-2\gamma>2$. For $j=1$, $l\ge1$ gives $\Delta\ge1$ by (39), and $l=0$ gives $e_u\ge8-e_o\ge5$, again sufficient. Thus $\Phi\ge16+(11/3)q+D^2/2$.

For $\gamma=4$ we can use $38/3+4D$ when $g\ge38/3$. Otherwise $g\le37/3$, and $(e_o,f_o)=(4,0)$, since $(2,3)$ or $(0,6)$ would give $g\ge13$ by (30). Again $R\ge D^2/2$ except possibly for $j=1,\ e_u=4$, by (39). In this exception the six pairs outside the roots and their common completing vertex $x$ must be completed exactly once by a root, using all six noncommon root triples. For each of those six pairs $ab$, the triple $xab$ must be selected unless it gives an uncovered four-set through $u$. In particular $e\ge7+6-f_u$, so $g\ge13-f_u/3$ and $f_u\ge2$. This gives $\Delta\ge4/3$, proving $R\ge D^2/2$ also here. Thus we may use $35/3+4D+D^2/2$. Its excess over $P$ on the first interval is $47/3+1/2-16.063+0.102q+q^2/2>0$.

For $\gamma=13/3$, either $\Gamma\ge2/3$ or $\Delta\ge10-2\gamma>1$. Hence $35/3+13D/3+D^2/6$ suffices. Larger incidences give $35/3+14D/3$. The stated bounds all dominate (36).

**Eight labels.** For $\gamma\le4$, (38)–(40) and $z\ge(q+1/8)_+$ give

```math
\Phi\ge74/3+4q+D^2/2+(q+1/8)_+ .
```

Indeed when $q\ge0$ the term $z(9-2\gamma)$ compensates also for $(4-\gamma)q$. For $\gamma=13/3$ we have $h\le3$, so the count of triples spanning no link edges gives $g+\gamma\ge35-3h\ge26$ after eliminating the uncovered sets through $o$. Hence $26+(13/3)q+D^2/2$ suffices. For $14/3\le\gamma\le16/3$ and $f_o>0$, we have $g+\gamma\ge25$. Thus $25+\gamma q+D^2/2$ suffices. On the first interval its slope is at most $19/3<6.434$, and on the second its excess is at least $0.281-(6.108-17/3)q+q^2/2>0$.

This leaves $\gamma=5,\ f_o=0$ in this range. If $g\ge20$ the same bound suffices. Otherwise $g=59/3$ by (40). We claim $R\ge D^2/2+dz$.
* For $j\le1$ the bracket in (38) is at least $11-2\gamma=1$, and for $j\ge3$ it is at least $d$.
* For $j=2$, $l=0$ and $e_u\ge5$. If $e_u=5$ the six pairs on the four vertices not completing the root pair are again covered exactly once, with no root triple left over except the two common ones. Among the six nonroots, all 16 triples meeting a common completing vertex must be selected or give an uncovered set through $u$. Hence $e\ge8+16-f_u$ and $f_u\ge5$ since $e\le19$. Thus whether $e_u=5$ or $e_u\ge6$, we have $\Delta\ge1$, as required.

Since $dz\ge(7/8)(D-7/8)_+$, this gives

```math
\Phi\ge74/3+5q+D^2/2+(7/8)(q+1/8)_+ .
```

At $q=-1/8$ the right side is greater than $24.424$, while $P<24.415$. Its slope before this point is at most $5.875$ and thereafter at least $6.75$, proving the comparison.

For $\gamma=17/3$, $R\ge D^2/4$, since either $j\ge1$ or $\Delta\ge15-2\gamma>1$. Thus $58/3+17D/3+D^2/4$ suffices. For $\gamma\ge6$, $58/3+6D$ suffices.

**Nine labels.** Here $g\ge89/3$. If $\gamma>8$, use $89/3+8D$. Otherwise $R\ge D^2/2$. For $q\le0$, interpolating the bounds on $g$ and $g+\gamma$ gives
$\Phi\ge110/3+7q+D^2/2$. For $q\ge0$ the same bound with $6q$ replacing $7q$ holds when $\gamma\ge6$. Its excess is $110/3+1/2-36.895-0.72q+q^2/2>0$. When $\gamma<6$ we have $h\le5$ and $g+\gamma\ge38$ by the proof of (40). Then $z(11-2\gamma)_+$ allows us to use $38+(11/2)q+D^2/2$ for $q\ge0$, which is more than enough.

**Ten labels.** If $\gamma>11$ use $128/3+11D$. Otherwise $R\ge D^2/2$. For $q\le0$ we have $g+D\gamma\ge43+8D$ by (40) when $g\ge43$. When $g=128/3$, necessarily $\gamma\ge26/3$. Indeed $h\le7$ would imply $g+\gamma\ge53$, and $h=8,\ f_o=0$ forces $g\ge43$. Thus $g+D\gamma\ge43+8D$ also here, since $D\ge1/2$. The resulting bound $43+8D+D^2/2$ starts at $47.125>A$ with slope at least $8.5>8.438$. For $q\ge0,\ \gamma\ge8$ it still holds, and its excess is $0.175-0.14q+q^2/2>0$. For $q\ge0,\ \gamma<8$, use $53+(13/2)q+D^2/2$ as for nine labels.

### Proof of (36), eleven or more labels

We now use only $g+D\gamma$ and can eliminate the four-sets through $o$ for all $D$ considered. In the resulting template the link count of Section 11 and $e+f\ge N_m$ give

```math
e\ge H_m(h):=\binom{m-1}3-(m-4)h+
 \left\lceil\frac23\min_{\sum t_i=2h}\sum_{i=1}^{m-1}\binom{t_i}2\right\rceil,
 \qquad
 g\ge\max\{H_m(h),(H_m(h)+2N_m)/3\}.                 \tag{41}
```

The minimum uses nonnegative integers differing by at most one, by an exchange of one unit. For $m=11,12,13$, use the following comparisons:
* At $m=11$, $A=64.5,\ B_*<69,\ J<10.3$. If $h\ge11$ use $g\ge59$. For $h=10$, $H_m=57$ and $N_m=61$, giving $g\ge59+2/3$. For $h=9$, $H_m=63$, and for $h\le8$ the bound $H_m(h)+Dh$ is minimized at 8 and gives at least $68+8D$.
* At $m=12$, $A<85.6,\ B_*<90,\ J<11$. For $h\ge14$ use $g\ge236/3$. For $h=13,12$ the bounds on $H_m$ are $74,79$, giving $g\ge79+1/3,81$, respectively, with $N_m=82$. For $h\le11$, $H_m(h)+Dh\ge85+11D$.
* At $m=13$, $A<111,\ B_*<114,\ J<11$. For $h\ge14$ use $g\ge104$. For $h\le13$, $H_m(h)+Dh\ge114+13D$.

The monotonicities used here follow directly from (41): each increment of $h$ adds two units in the balanced vector, increasing the rounded correction by at most 4 throughout the indicated ranges. The affine comparisons with $P$ can be checked at $D=1/2,1,7/4$.

At $m\ge14$, put $g_*=(11/30)\binom m3$ as in Section 10. By (30),

```math
g+D\gamma\ge g_*+D\frac{\binom{m-1}3-g_*}{m-4}
```

since $D<m-4$. At $D=1/2$ the excess over $A$ is

```math
\left(\tfrac{13}{3600}+0.001\right)r^3
 +\left(\tfrac1{225}-0.0275\right)r^2
 +\left(\tfrac1{120}-0.065\right)r
 +\tfrac{37}{60}-0.05-\frac7{30(r+2)}>0
```

for $r\ge8$. The slope in $D$ of the lower bound is greater than 15, by expansion about $m=14$. For $w\ge9$, $J<11$ and $B_*-A<2$: both cubics are decreasing there, as seen by differentiation. This proves (36) for all $m$, and thus excludes two heavy labels. $\square$

## 13. Three heavy labels

Write the heavy masses as

```math
H_1=2-a,\quad H_2=2-b,\quad H_3=2-c,\qquad 1/8<a\le b\le c\le1 .
```

Put $a_1=a,a_2=b,a_3=c$, $\beta_i=\min(1,2H_i/3)$, and $L=a+b+c$, the sum of light masses. By Section 10, $L<5/2$ and the heavy triple is absent. We continue to work at the least counterexample with ties broken by maximizing $|B|$. In subscripts $1,2,3$ denote heavy labels. A light label $s$ has mass $y_s$.

### The classes of light labels

Let $s$ be in class $i\in\{1,2,3\}$ when $sjk\in B$ for the other two heavy labels $j,k$. It belongs to at most one class by (26). The remaining light labels form class 0, which has at most one member by Section 10. Write $X,Y,Z$ for the masses of the first three classes, and $v$ for the mass of class 0. If $v>0$, then all $H_i<3/2$, since the class 0 member with the three heavy labels is uncovered.

A pair $s,t$ of light labels has at most one heavy completion $i$, meaning $sti\in B$. Such an $i$ must be one of the two classes of $s,t$. Otherwise $stjk\in U$, so (26) gives

```math
2>H_i+\tfrac23 H_jH_k
 \ge 5/3+\tfrac23(3-L)>2 .
```

If $s,t$ are in the same nonzero class $i$, or in classes $i,0$, the completion $i$ is compulsory. Without it, adjoining $i$ to the pair as a triple covers the two uncovered four-sets with fourth labels $j,k$, contrary to (18). When $s,t$ are in distinct nonzero classes $i,j$ and have no heavy completion, $stij$ is the unique uncovered four-set with them and two heavy labels.

For three light labels and any heavy label $k$ which completes none of their pairs, either the triple is selected or its union with $k$ is uncovered. If at least two heavy labels are missing in this way, the triple is compulsory by (18). In particular a triple using only classes $i,0$ is compulsory.

Say a class is split when it contains at least two labels. For $s,t$ in a split class $i$, writing $X_1=X,X_2=Y,X_3=Z$, we obtain from (26)

```math
a_i>X_i-y_s-y_t+v+\beta_kX_j+\beta_jX_k.              \tag{42}
```

Indeed a third light label from class $j$ gives a selected triple or an uncovered set with $k$, and the terms for classes $i,0$ follow from the compulsory triples. No two classes $i,j$ can be split: summing (42) gives $a_i+a_j>\beta_k L$, since $\beta_i+\beta_j\ge4/3$. This contradicts $(1-\beta_k)L\le a_k$, which follows from $1-\beta_k\le a_k/3$.

### Summing the three heavy derivatives

Set $A_0=ab+ac+bc$, and define

```math
a_0=\frac{4-L+abc}{3}.
```

We claim

```math
3G\ge36-2A_0+2(aX+bY+cZ+a_0v).                        \tag{43}
```

Let $\lambda$ be the common partial derivative in the scaled units and $Q$ the total four-set cost. By homogeneity,

```math
3G=6\lambda+\sum_s v_s^2-Q,\qquad
 6\lambda=2\sum_{i=1}^3\partial_{H_i}G ,
```

where the square sum uses all labels. We count the right side using the number of light factors in each term.

* The heavy squares give $36-8L+a^2+b^2+c^2$.
* Each unit of mass in class $i\ne0$ contributes $2(H_j+H_k)=2(4-L+a_i)$. In class 0 it contributes

```math
\tfrac43\sum_{i<j}H_iH_j-\tfrac23 H_1H_2H_3=2(4-L+a_0).
```

* A light pair contributes twice its mass product if it has a heavy completion. With no such completion, in classes $i,j$, the coefficient is

```math
\tfrac43(H_i+H_j)-\tfrac23 H_iH_j=2+\tfrac23(1-a_i a_j)\ge2.
```

Together with the light squares these terms give at least $L^2$.
* An uncovered set with three light labels and heavy label $i$ contributes $2a_i/3$ times the product of the three light masses. This pays for all the negative terms from uncovered sets with four light labels, as verified next.

With at most one split class, an uncovered all-light four-set must have class pattern $i,i,j,k$ or $i,j,k,0$, where $i,j,k$ are distinct. All other patterns contain a compulsory triple. In the first pattern let $s,t$ be the two labels from class $i$, and in the second take one label from class $i$ and the class 0 member for $s,t$, choosing $i$ to be the split class if there is one, and $i=1$ if there is none. Write $u,w$ for the remaining two labels, in classes $j,k$. Then $stuk,stwj\in U$. Indeed their light triples are absent and the indicated heavy labels complete no pair. These two sets have different heavy labels and are never reused: their light triples identify the repeated or class 0 pair and the other light class, and the missing light class is a singleton. As $j,k$ occur in uncovered sets, $a_j,a_k>1/2$. Thus

```math
a_k y_u+a_j y_w\ge y_u y_w,
```

paying the required coefficient $2/3$. Adding all contributions proves (43).

### Only the first class can split

Since $G<11.68$, (43) forces

```math
A_0-aX-bY-cZ-a_0v>0.48.                               \tag{44}
```

First, $a<0.63$. In fact if $a\ge0.63$, then

```math
A_0-aL=bc-a^2\le(2.5-a)^2/4-a^2<0.48.
```

Also $bc\ge a(b+c-a)$ since $b,c\ge a$, whence

```math
3a_0\ge1.5+a^2(2.5-2a).
```

Here we used $L\le2.5$ and $a^2\le1$. The last expression increases up to $a=5/6$, giving $a_0>0.65$ on the range in question. Hence $A_0-a_0 L\le L^2/3-0.65L<0.48$ as well, contradicting (44).

If $v>0$ then $1/2<a<0.63$, and

```math
a_0-a\ge (1-\beta_1)(b-a).
```

Indeed $3(a_0-a)\ge1.5+a^2(2.5-2a)-3a>0.10$, using the right endpoint of this decreasing function. Meanwhile $(2a-1)(b-a)\le(2a-1)(2.5-3a)/2<0.08$, using the right endpoint of an increasing function here. It follows, also when $v=0$, that

```math
bc-a^2>0.48,\qquad
 (b-a)(L-X-\beta_1 v)<bc-a^2-0.48 .
```

In particular $b>a$, since $a(c-a)\le1/4$. Together with (26) on the heavy pair $2,3$ we have

```math
2>X+\beta_1v>
 \frac{b^2-ac+0.48}{b-a}\ge
 2a+2\sqrt{a^2-a+0.48}.                                \tag{45}
```

The last step uses $c\le1$ and the arithmetic-geometric mean inequality. Squaring gives $a<0.52$.

If $a\le1/2$, then $v=0$ and $X>1$ by (45). If $a>1/2$, then $a_0-a>0.10$ by $3a_0>1.5+a(0.48+a^2)$ and $a<0.52$. Since $b-a\le1/2$, we may replace $\beta_1$ by $0.8$ in the lower bound of (45). Thus $X+0.8v>1.959$, so again $X>1$. The first class is therefore split. If it had at least three labels, its two smallest would have sum at most $2X/3$, and (42) would imply $a>X/3+v$. This contradicts (45), whose last expression exceeds $3a$ since $2\sqrt{a^2-a+0.48}>0.959>a$.

Hence the first class consists of two labels, of masses $s,t$ with $s+t=X$. Both remaining nonzero classes have at most one label each. In particular, with

```math
R=X+v,\qquad T=Y+Z=L-R,
```

(42) and (45) give

```math
a>v+\beta_3 Y+\beta_2 Z,\qquad
 T<3a/2,\qquad 2a+2\sqrt{a^2-a+0.48}<R<2.01 .        \tag{46}
```

For the last upper bound use $R<2+(1-\beta_1)v$, with $v<a<0.52$ and $1-\beta_1<0.04/3$.

### A direct cost bound

Group class 0 with class 1 for this estimate. The possible loss in the terms with one or two light factors is at most

```math
E=(1-\beta_1)\big[H_2H_3 v+ R(H_2Y+H_3 Z)\big].
```

In detail, the class 0 cost with one light factor is $(2H_1/3)H_2H_3v$ when present. A pair between the group of mass $R$ and class 2 costs at least $\beta_1 H_2$ per mass product, by the alternatives for its completion. Similarly use $\beta_1 H_3$ for class 3. Between classes 2 and 3 the coefficient is at least $2/3$.

Within the group of mass $R$, the light squares and the three possible pairs cost $R^2-a(st+Xv)$. The light triple of these three labels is compulsory when $v>0$, contributing $stv$. For any pair from this group with a third label from class 2 the cost is at least $\beta_3$ times their product, by the absence of completion 3 on all three pairs. Use $\beta_2$ for class 3. Set $k=a-\beta_3Y-\beta_2Z>v$. Then

```math
-k(st+Xv)+stv\ge-kR^2/4.
```

Indeed the left side is minimized for $st=X^2/4$, when the difference from the right side is $v[X(X-2k)+kv]/4\ge0$. Here $X>2a$ follows for $v=0$ from (45), and for $v>0$ from $X+0.8v>1.959,\ v<a<0.52$.

Collect these terms and drop all other nonnegative costs:

```math
\begin{aligned}
 G+E\ \ge{}&\sum_i H_i^2+H_2H_3R+H_1H_3Y+H_1H_2Z
 +R^2+Y^2+Z^2+H_2RY+H_3RZ+\tfrac23YZ-kR^2/4\\
 ={}&12+2a^2-bc(2-L)-aR^2/4-\tfrac43YZ\\
 &\quad +Y\left[(b-a)(2-c)-bR+\beta_3R^2/4\right]
        +Z\left[(c-a)(2-b)-cR+\beta_2R^2/4\right].
 \end{aligned}                                        \tag{47}
```

The sum in the first line runs over the three heavy labels. We use

```math
\beta_i R^2/4-aH_i\ \ge\ R^2/6-a\qquad(i=2,3).
```

Indeed $R>2a+0.959$ implies $R^2/6>a$ by a quadratic with negative discriminant, proving the bound for $H_i\le3/2$. Otherwise $b<1/2$, hence $a^2<0.02$ by $bc-a^2>0.48$. Thus $a<0.15$ and $R>1.4$ by (46). The latter follows since $2a+2\sqrt{a^2-a+0.48}$ increases with $a$ and $a>1/8$. Consequently $R^2/12>a(H_i-1)$.

If $T>0$, distribute $-bc(2-L)$ in (47) in proportions $Y/T,Z/T$. For the part with coefficient $Y/T$, use

```math
\begin{aligned}
 &-bc(2-L)+T[(b-a)(2-c)-bR+\beta_3R^2/4]\\
 &\qquad=-(2-R)b(c-T)+T(\beta_3R^2/4-aH_3),\\
 &\hspace{33mm} b(c-T)=b(R-a-b)\le(R-a)^2/4.
 \end{aligned}
```

The other part uses the same identity with $b,c$ exchanged. When $R>2$, both $b(c-T)$ and $c(b-T)$ are positive since $R>a+b,a+c$. Using $YZ\le T^2/4$ yields, also directly for $T=0$,

```math
\begin{aligned}
 G&\ge K(a,R)+T(R^2/6-a-T/3)-E,\\
 K(a,R)&=12+2a^2-aR^2/4-(2-R)_+(R-a)^2/4.              \tag{48}
 \end{aligned}
```

We finish with three elementary comparisons.

1. For $1/8<a\le1/4$, $E=0,\ R<2$ and $R>2a+1.08$ by (46). Thus $R^2>9a$, so the term multiplied by $T$ is nonnegative. Minimizing the quadratic in $a$ over all reals gives

```math
K(a,R)\ge 12-\frac{R^2(64-40R+5R^2)}{16(6+R)}
 \ge 12-\frac8{27}>11.68.
```

For the second comparison the difference after clearing $432(6+R)$ is $(3R-4)^2(-15R^2+80R+48)$.
2. For $1/4\le a\le1/2$, $E=0,\ 1.4<R<2$. The derivative of $K$ in $a$ is nonnegative at $a=1/4$, since there it equals $0.75+1.125R-0.75R^2$. Hence $K(a,R)\ge K(1/4,R)>11.78$. To check the last bound, at $R=1.6$ the value is $11.78275$ and the derivative is $-0.014375$. The second derivative $1.5R-1.375$ exceeds $0.7$ throughout this range. Also, for all $a\in[1/4,0.52]$,

```math
R^2/6-a-T/3>(2a+0.959)^2/6-1.5a>-0.115
```

by evaluating the decreasing quadratic at $0.52$. As $T<0.75$ here, (48) gives $G>11.78-0.115\cdot0.75>11.68$.
3. Finally, for $1/2<a<0.52$, $1.95<R<2.01,\ T<0.55$, so

```math
\begin{aligned}
 K(a,R)&\ge12.5-0.52(2.01)^2/4-0.05(1.51)^2/4>11.94,\\
 E&\le(0.04/3)\big[2.25\cdot0.52+2.01\cdot1.5\cdot0.55\big]<0.04 .
 \end{aligned}
```

Using the same $-0.115$ bound in (48) again gives $G>11.68$.

This contradicts (44) in every case and excludes three heavy labels. Together with Sections 2, 3 and 5–12 this proves $F\ge C$ for every finite system, so by Section 1

```math
\boxed{\displaystyle c_4=7\left(\frac{\sqrt7-2}{3}\right)^2.}
```

In particular the minimum Lubell weight with rank at most four is $c_4+O(1/n)$, with the explicit errors of Theorem 3 in [rank.md](rank.md). $\square$

[Theorems 10 and 11](rank4-finite.md) give stability, classify equality and determine the exact minimum and all extremizers for sufficiently large $n$.
