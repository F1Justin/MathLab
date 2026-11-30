# When a finite residue obstruction lifts to the reflected heptagon graph

Let $K=\mathbb Q(\xi)$, $\xi=e^{\pi i/21}$, $\zeta=\xi^6$,
$\omega=\xi^{14}$, and $M=(1-\zeta)^{-1}\mathbb Z[\xi]$. Write $S$ for
the 126 elements of $M$ of complex modulus one, $G=\operatorname{Cay}(M,S)$
and $Q_m=\operatorname{Cay}(M/mM,S\bmod m)$. The exhaustive classification
of the directions and the bounds $5\le\chi(G)\le6$ are established in the
[module computation](../../../phase-three/heptagon.md).

**Transfer theorem.** For $m\ge7$, if any subgraph of $Q_m$ on fewer than
$4m/\sqrt3$ vertices has no five-colouring, it contains a six-chromatic
subgraph lifting, edge for edge, to actual points of $M$. More generally,
every connected subgraph of minimum degree at least five and order less than
$4m/\sqrt3$ has a lift. At arbitrary size, one spanning-tree calculation
either gives the coordinates of a lift or returns a closed walk whose unit
steps have nonzero sum.

Thus $\chi(G)=6$ if and only if such a subgraph on fewer than $4m/\sqrt3$
vertices exists for some $m\ge7$. A positive instance gives a finite planar
certificate. For the reverse implication, graph compactness gives a finite
obstruction in $M$; reduction is injective on its vertices for every
sufficiently large $m$, and its fixed order is eventually below the threshold.
This criterion uses ordinary colourings of subgraphs. No periodic or
polynomial assumption on a planar colouring is involved.

## The shortest nonzero displacement

For $z\in K$, let $H(z)=\max_{\sigma:K\hookrightarrow\mathbb C}|\sigma z|$.
Then
$$
 \{z\in M:H(z)\le1\}=\{0\}\cup S.
$$
Every embedding commutes with complex conjugation, so every algebraic
unit-distance vector has modulus one in every embedding. To prove the reverse
inclusion, set $T(z)=\operatorname{Tr}_{K/\mathbb Q}(z\bar z)$. When
$H(z)\le1$ one has $T(z)\le12$. Equality forces each summand to equal one.

Here is the exact small calculation for $T<12$. In the integral basis
$\omega^a\zeta^b/(1-\zeta)$, $0\le a<2$, $0\le b<6$, the Gram entry at
$(a,b),(c,d)$ is $(2\text{ if }a=c,\ -1\text{ otherwise})r_{b-d}$, where
the seven cyclic values of $r$ are $4,1,-1,-2,-2,-1,1$. Indeed
$r_j=\operatorname{Tr}_{\mathbb Q(\zeta)/\mathbb Q}
(\zeta^j/[(1-\zeta)(1-\zeta^{-1})])$.
They are uniquely determined by $\sum_jr_j=0$ and
$2r_j-r_{j+1}-r_{j-1}=6$ for $j=0$ and $-1$ otherwise. Traces multiply
on these basis products because the degrees of the two cyclotomic factors
multiply.

The integral vectors with $T\le12$ have the following counts.

| $T$ | 0 | 8 | 12 |
| --- | ---: | ---: | ---: |
| Vectors | 1 | 126 | 504 |

For a reproducible exhaustive proof, factor the displayed Gram matrix as
$LDL^{\mathsf T}$ with exact rationals. Given the last coordinates, put
$p/q=\sum_{j>i} L_{ji}x_j$ with $q>0$. If $B$ is the remaining trace
budget, the integral choices for $x_i$ are exactly those satisfying
$|qx_i+p|\le\lfloor\sqrt{Bq^2/D_i}\rfloor$. The accompanying 12-level
enumeration implements this recurrence using integer square roots.

The 126 vectors of trace 8 are all accounted for by
$\xi^j/(1-\zeta^a)$, $0\le j<42$, $1\le a\le3$. These lie in $M$ because
$(1-\zeta^a)/(1-\zeta)$ is a cyclotomic unit. Their trace is
$2r_0=8$ by Galois invariance, and their ordinary moduli distinguish the
three values of $a$. Within each class the rotations are distinct.
Each has a conjugate of modulus $1/[2\sin(\pi/7)]>1$, since $\pi/7<\pi/6$.
This proves the assertion about $H$. Direct multiplication in
$\mathbb Z[X]/(\Phi_{42})$ also recovers exactly 126 unit steps among the
504 vectors of trace 12.

A closed walk in $Q_m$ with specified oriented step labels has total
displacement $mz$ for some $z\in M$. A walk with $z\ne0$ will be called
a winding walk. If its length is $\ell$, the triangle inequality in an
embedding attaining $H(z)$ gives
$$
 \ell\ge mH(z)\ge m.
$$
Equality forces $z\in S$. All summands in that embedding have modulus one,
so equality in the triangle inequality forces all the steps equal to $z$.
Conversely each straight walk of $m$ copies of a unit step winds. Accordingly
the shortest winding length is exactly $m$, and all shortest winding walks
are straight.

For $m\ge3$ each oriented quotient edge has a unique unit-step label, since
two distinct labels on it would give a winding walk of length two. Assign
one representative to the root of a spanning tree of a connected subgraph.
Every tree edge then determines the lift of the next vertex uniquely.
A non-tree edge agrees with these coordinates exactly when its fundamental
cycle has displacement zero. Distinct quotient vertices give distinct lifts.
This proves the stated coordinate test for a lift projecting to the prescribed
quotient vertices. A different, unrelated realization of an abstract graph
is a separate question.

In particular, quotient reduction identifies the induced word balls of
radius $r$ in $G$ and $Q_m$ whenever $2r+1<m$. Two paths to the same
vertex would otherwise produce nonzero displacement in at most $2r$ steps;
a spurious edge would do so in at most $2r+1$. This radius is sharp.
For $m=2r$ the points $\pm rs$ coalesce. For $m=2r+1$ and $r\ge1$ they
retain distinct residues but acquire a spurious edge. These points really
have distance $r$ from zero by the ordinary triangle inequality.

## How many vertices a winding obstruction needs

Suppose $F\subset Q_m$ is connected, has minimum degree five or more, and
does not lift. Choose a shortest winding closed walk. It is a simple cycle
$C$ since any repeated vertex would split it into two shorter closed walks,
one winding. Write $\ell=|C|\ge m\ge7$ and $N=|F|$. Any chord would likewise
split it into two shorter cycles with at least one winding. Every cycle
vertex therefore has at least three neighbours outside the cycle.

If an outside vertex meets two cycle vertices whose two arcs both have length
at least three, the two-edge path through that vertex splits $C$ into shorter
closed walks. With consistent orientations their displacements sum to the
nonzero displacement of $C$, another contradiction. Thus its cycle neighbours
are pairwise at cyclic distance at most two. On a cycle of length at least
seven, any three such vertices are consecutive and there cannot be four.
Indeed, from one vertex the only candidates have offsets $-2,-1,1,2$;
testing the extreme offsets gives precisely the consecutive triples.

Let $t$ be the number of outside vertices meeting three cycle vertices.
Counting edges from $C$ to its complement gives
$$
 3\ell\le 2(N-\ell)+t .
$$
Each such triple of neighbours is two triangles sharing an edge between
the middle cycle vertex and the outside vertex. Both triangles lift, since
three is less than $m$. The endpoints of the triple are the two distinct
intersections of the unit circles centred on that shared edge, at distance
$\sqrt3$ from each other. The middle vertex uniquely determines the outside
vertex if one exists. To see uniqueness, lift the two cycle edges and fix
their three vertices. The two endpoints have only two circle intersections,
the middle and its reflection. Hence $t\le\ell$. The same geometry holds after
every field embedding because all the edge lengths remain one.

Take an embedding in which the winding displacement has modulus at least
$m$, and write $s_j$ for the embedded steps in cyclic order. For each of the
$t$ distinct middle vertices, $|s_{j-1}+s_j|=\sqrt3$. For all other indices
this norm is at most two. Consequently
$$
 2m\le\left|\sum_j(s_{j-1}+s_j)\right|
 \le 2\ell-(2-\sqrt3)t .
$$
Combining the two estimates for $t$ yields
$$
 N\ge \tfrac12\left(5\ell-
          \min\{\ell,\ 2(\ell-m)/(2-\sqrt3)\}\right).
$$
The right side decreases up to $\ell=2m/\sqrt3$ and increases beyond it,
so $N\ge4m/\sqrt3$. If $\ell=m$ the sharper bound is $N\ge5m/2$.
The constant $4/\sqrt3$ is a sufficient transfer threshold; its optimality
for this module remains open.

Finally, an inclusion-minimal vertex set giving a non-five-colourable
subgraph is connected and has minimum degree at least five, since a vertex
of smaller degree can be coloured after its deletion. It has chromatic
number exactly six by adding the deleted vertex with a new colour. Applying
the proved bound to this core proves the transfer theorem.

## A spindle present only modulo four

The final three-label case of the plane non-five-colourability proof places a
Moser spindle in a region excluding the other two labels. Its square grids in
Lemmas 7.3 and 7.8 cover smoothed colour violations and extract a topological
loop. Their grid edges need not have unit length. In fact $M$ contains no
nondegenerate Euclidean square of any size. Its two adjacent side vectors
would have ratio $i$ or $-i$, whereas $i$ is outside $K$ since 2 ramifies in
$\mathbb Q(i)$ and is unramified in $\mathbb Q(\zeta_{21})$.
Corollary 1.5 obtains the
finite non-five-colourable graph by compactness. These steps specify no
obstruction supported on a prescribed finite set of directions.
[OpenAI, §§7–8 and Corollary 1.5](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf)

The field of the reflected heptagon module excludes the spindle itself.
A diamond is the graph $K_4$ missing one edge; call its two nonadjacent
vertices its tips. In an injective unit-distance realization the tips are
the two possible equilateral completions of its common edge, so their
separation is $\sqrt3$. Two diamonds of a spindle have one common tip;
the other two tips are a unit apart. The ratio of their displacement vectors
from the common tip is $(5\pm\sqrt{-11})/6$ by the cosine law.
Since 11 is unramified in $K=\mathbb Q(\zeta_{21})$ but ramifies in
$\mathbb Q(\sqrt{-11})$, no such ratio belongs to $K$. The coordinate-field
obstruction for the original 449-vertex graph is already observed by
[Heule and Przybocki, §1](https://arxiv.org/html/2611.28518v1).

Among all scalar quotients $Q_m$, $m\ge2$, **only $Q_4$ contains a Moser
spindle on seven distinct vertices**. To see the cutoff, take $m\ge5$.
Each of the two diamonds lifts on its own, as its cycles are generated by
two triangles. Lift both using the same common tip. Adding the final unit
edge would yield either a spindle in $K$ or a winding displacement.
Under every embedding that displacement has modulus at most $2\sqrt3+1<5$,
by following the two lifted $\sqrt3$ diagonals and the closing unit edge.
The house bound excludes winding.

For the small moduli, fix the common tip at zero. Enumerate unordered
adjacent pairs $a,b$ in its neighbourhood, then every additional common
neighbour $x$ of $a,b$. This lists all possible rooted diamonds
$(x,\{a,b\})$. Join two of them when the other tips are adjacent and the
seven vertices are distinct. The counts below allow extra edges on the seven
vertices and identify interchange of the two diamonds.

| $m$ | Distinct other tips of one rooted diamond | Rooted spindle configurations |
| ---: | ---: | ---: |
| 2 | 63 | 0 |
| 3 | 28 | 0 |
| 4 | 126 | 126 |
| 5 | 126 | 0 |

For a concrete false positive in $Q_4$, use triangular-lattice coordinates
$(a,b)=a+b\xi^7$. Relative to zero, take the tip $(3,2)$ with common
neighbours $(0,1),(3,1)$, and the tip $(3,3)$ with common neighbours
$(0,3),(3,0)$, all modulo four. The tips differ by one unit step.
The two triangular coordinate directions remain independent modulo four
in $M$; alternatively the seven vertices can be checked directly in the
12-coordinate basis with the accompanying routines.

Run `python3 transfer.py` to reproduce the trace counts, unit-step list,
sample success and winding certificates, and the small-modulus spindle
enumeration. An optional JSON graph with keys `modulus`, `vertices`,
`edges` returns either its integral lifts or an explicit cycle with nonzero
displacement. Vertices use ascending power-basis coordinates of $(1-\zeta)z$,
and edges are pairs of zero-based vertex indices. The unrestricted chromatic
number of the 126-direction module remains between five and six.
