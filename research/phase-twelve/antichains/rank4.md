# The four-point covering constant

This is a further analysis of $c_4$ from [Theorem 3](rank.md). Put

```math
a=(\sqrt7-2)/3,\quad d=1-3a,\quad C=7a^2.
```

We have $3a^2+4a=1$, $d-a=3a^2$, and $C<13/40$ since $a<14/65$ by substitution in the quadratic. The bounds proved here are

```math
61/200\le c_4\le C.
```

The candidate inequality $c_4\ge C$ is reduced to a weighted problem with no singleton part and at least six positive labels. Between one and three labels can have mass at least $1/6$, with total excess over this threshold greater than $1/12$. The largest mass is less than $5/16$. If it is at least $1/4$, its link must contain two disjoint pairs. This remaining inequality is not assumed.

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
This contradiction gives $c_4\ge61/200$ on taking the infimum. $\square$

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

For the second row, the useful rules are (30), $e\le 3g-2\min(e+f)$ with the established lower bound for $e+f$, and integrality of $3\gamma_i$. When (30) is tight through $i$, two of the $e_i$ triples sharing another vertex would cover some four-set through $i$ twice. More generally, on the other $m-1$ vertices take the link graph with $e_i$ edges. At least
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
