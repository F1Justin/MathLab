# The four-point covering constant

This is a further analysis of $c_4$ from [Theorem 3](rank.md). Put

```math
a=(\sqrt7-2)/3,\quad d=1-3a,\quad C=7a^2.
```

We have $3a^2+4a=1$, $d-a=3a^2$, and $C<13/40$ since $a<14/65$ by substitution in the quadratic. The bounds proved here are

```math
61/200\le c_4\le C.
```

Section 2 proves the stronger lower bound $C$ for weighted systems with an ordinary label of mass at least $1/3$. The exact value of $c_4$ remains open.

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
