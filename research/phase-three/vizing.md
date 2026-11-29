# Connected graphs on the extremal parameter line of the Vizing domination bound

29 November 2026

For every rational $0<p\le 1/3$ there is a finite connected split graph $G$ with
$$
  \rho(G)/\gamma(G)=p,\qquad \rho^{\{2\}}(G)/(2\gamma(G))=1/2.
$$
Here $\gamma$ is the domination number, $\rho$ is the largest number of vertices with pairwise disjoint closed neighborhoods, and $\rho^{\{2\}}$ is the maximum nonnegative **integer** weight of the vertices with weight at most two in every closed neighborhood. Aliabadi and Krop proved that their parameter inequalities and aggregate linear program have normalized value $2/3$ at every diagonal pair of this form. Their Remark 6.3 distinguishes real graph parameters from feasible points of the relaxation. The construction below realizes every rational point on the specified line. In particular $p=1/4$ occurs on a diameter-two graph on 26 vertices. [Aliabadi and Krop, Proposition 6.1 and Remark 6.3](https://arxiv.org/html/2607.01109v3#S6)

## Two building blocks

Given a family $\mathcal B$ of nonempty subsets of a point set $X$, make $X$ a clique, put one independent vertex for each block, and join a block to the points it contains. A set of points dominates precisely when it hits every block (assuming a nonempty family). Every dominating set can be moved to points without increasing its size, since a point belonging to a block dominates the whole closed neighborhood of that block. Thus $\gamma$ is the transversal number.

If the blocks pairwise meet, the graph has diameter at most two, so $\rho=1$. In an integer two-packing, let $c$ be the total weight on clique points. If $c=2$ then every block has zero weight. If $c=1$, the positive blocks must have pairwise disjoint point sets, with each weight at most one. If $c=0$ the sole constraints on block weights are a total of at most two through each point and individual weights at most two; assigning weight two to one block excludes every other block in an intersecting family.

* Take all ten triples of five points. Their transversal number is three. A two-packing on blocks has size at most three, since each unit uses three point incidences and there are ten available. The triples $012,034,123$ have empty triple intersection and give size three. Thus $(\gamma,\rho,\rho^{\{2\}})=(3,1,3)$.
* Take all lines of $\mathrm{PG}(2,q)$ for odd prime powers $q$. A line hits every line. At most $q$ points lie on at most $q(q+1)<q^2+q+1$ lines counted with multiplicity, so $\gamma=q+1$. A two-packing of distinct lines is an arc in the dual plane. Through a point of an arc the $q+1$ lines must separate its other points, so an arc has at most $q+2$ points. At size $q+2$ every line meets it in zero or two points. The pencil through an outside point then partitions the arc into pairs, impossible for odd $q$. Conversely the $q$ points $(1,t,t^2)$ and the point $(0,0,1)$ form an arc of size $q+1$ by the Vandermonde determinant, also for triples containing the last point. Duality supplies the required lines. Hence $(\gamma,\rho,\rho^{\{2\}})=(q+1,1,q+1)$.

## All rational ratios on connected graphs

Take disjoint copies of the point sets and block systems, then join all their points into **one** clique. Write $m$ for the number of systems, and $g_i$ for their individual transversal numbers. A transversal still needs $\sum_i g_i$ points. A packing of block vertices takes at most one from each system and taking one from every system works. A clique vertex has distance at most two to all vertices. Thus $\rho=m$. A two-packing supported on blocks has maximum $\sum_i g_i$. With clique weight one it has total at most $1+m$, and with clique weight two the total is two. It follows that $\rho^{\{2\}}=\sum_i g_i$. The graph is connected, including when different systems are glued.

Write $p=a/b$ in positive integers and choose an odd prime power $q$ with $d=q+1>3$ and $d\ge b/a$. Use $da-b$ copies of the triple system and $b-3a$ copies of the plane system. These multiplicities are nonnegative and their sum is $(d-3)a>0$. Their total transversal number is $(d-3)b$. Taking $G=H$ proves the assertion. The plane family already gives $p\to0$ on connected graphs of diameter two.

## What actually happens in the Cartesian products

The example also explains what the aggregate parameters lose. For two graphs made above, index their constituent systems by $i,j$. Write $v_i$ for the number of blocks, $\Delta_i$ for the maximum number through a point, and $g_i$ for the transversal number. Consider all $v_i v_j$ product vertices for which both coordinates are blocks from this pair of systems. A vertex of the product can dominate such vertices for at most one pair $(i,j)$. A point paired with a block covers at most $\Delta_i$ of them, a block paired with a point at most $\Delta_j$, and a pair of blocks only itself. A pair of points covers none. Consequently
$$
 \gamma(G\square H)\ \ge\ \sum_{i,j}\frac{v_i v_j}{\max(\Delta_i,\Delta_j)}
 \ \ge\ \frac{65}{36}\,\gamma(G)\gamma(H).
$$
Indeed the triple system has $(v,\Delta,g)=(10,6,3)$ and the planes have $(q^2+q+1,q+1,q+1)$. Thus $v/g\ge13/4$ and $v/(\Delta g)\ge5/9$ for every system. Apply the latter inequality to the larger $\Delta$ and the former to the other factor. In a single plane square this gives $(q^2+q+1)^2/(q+1)$, a factor growing linearly in $q$ above the conjectured product. No claim of sharpness for these domination numbers is needed.

For the single-plane square, with $v=q^2+q+1$, the preceding count gives $v^2/(q+1)$. An upper bound is $v(q+3)$. Use a point transversal times all block vertices, then all block vertices times a fixed point, then a fixed point times all point vertices. These three sets dominate every pair. Thus the actual square domination number is asymptotic to $q^3$. All split graphs are chordal, so Aharoni and Szabó's theorem already gives Vizing's full inequality against **any** partner for every graph constructed here. [Aharoni and Szabó](https://page.mi.fu-berlin.de/szabo/PDF/vizing.pdf)

## The entire line persists at minimum fractional domination

Write $\gamma_f$ for the fractional domination number. The inequality $\gamma_f\ge\rho^{\{2\}}/2$ follows from weak duality by halving an integer two-packing. For every rational $0<p\le1/3$ one can achieve **simultaneously**
$$
 \rho/\gamma=p,\qquad \rho^{\{2\}}/\gamma=1,\qquad \gamma_f/\gamma=1/2
$$
on a connected split graph. Even fixing *all four unnormalized factor invariants*, the ratio $\gamma(G\square G)/\gamma(G)^2$ has no upper bound along a sequence with those invariant values.

Start with $m$ independent six-point systems. Make two block vertices for every four-element subset in each. Partition the systems into $r$ nonempty groups. For each pair of block vertices from different systems in one group add a fresh point incident precisely with that pair. Form the split incidence graph on all points and blocks. In a packing, any unit at a point $x$ can move to a block $b$ incident with it, since $N[b]\subseteq N[x]$; this works for integer or fractional weights. Thus we may calculate packings entirely on the block side.

Blocks in a group intersect, and blocks in different groups are disjoint, giving $\rho=r$. Three old points hit all blocks of each system. Conversely, suppose the old points of a transversal miss $u$ original four-sets altogether. Their $2u$ block vertices need at least $u$ new points. Replace the selected new points by at most $u$ old ones, one from each such four-set, to obtain a transversal of the original systems. The minimum is therefore $\gamma=3m$.

For each six-point system, summing the six capacity-two constraints on the old points bounds the integer block weight by $12/4=3$. Three blocks complementary to a partition into three pairs attain equality, and every new point meets at most two selected blocks. Hence $\rho^{\{2\}}=3m$. Fractional weight $1/4$ on each of the six old points meets all block constraints; the point clique itself has total weight at least one. This gives $\gamma_f=3m/2$. For $p=a/b$ choose $r=3a,\ m=b$. Finally duplicate every block vertex $L$ times, giving each copy exactly the old neighbours. Hitting constraints are unchanged and the weights of copies can be aggregated for packing. In the square, the number of pairs of blocks grows by $L^2$, whereas the maximum number of such pairs one vertex can dominate grows by at most $L$. This proves unboundedness for the fixed tuple.

The construction assigns familiar transversal and arc parameters to the specific extremal face in the 2026 preprint. Hypergraph incidence split graphs and the odd-order arc bound are classical ingredients. The face is therefore a genuine obstruction for deductions from the *listed* inequalities and feasible factor parameter values alone. The additional count above uses the independent parts of the actual factors. The universal Vizing conjecture remains open. Han's November preprint gives other mechanisms using labelling certificates and a packing in a minimum dominating set. [Aliabadi and Krop](https://arxiv.org/abs/2607.01109) · [Han's preprint](https://aixiv.online/abs/2611.03001)

The construction with projective planes was checked in a separate API context. That referee also found the simultaneous fractional obstruction and the upper bound on the plane square. We rederived the neighborhood transfer, transversal replacement and cloning count independently. Running <code>python3 vizing.py</code> exhaustively checks domination, packing and integer two-packing on the 15- and 26-vertex seeds, and checks the explicit fractional-family certificates on one- and two-group instances.
