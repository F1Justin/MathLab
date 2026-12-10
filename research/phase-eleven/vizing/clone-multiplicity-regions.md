# A finite formula for all clone multiplicities

Let $G[\ell]$ and $H[m]$ be the cloned graphs in the weighted rectangle theorem. The independent types $b\in B$ and $c\in C$ each have a neighbor in the corresponding core $P$ or $Q$. Write $U=|P||Q|$ and set $R_B=U+|Q|$ and $R_C=U+|P|$. Every clone multiplicity is a positive integer. [Weighted rectangle theorem](clone-product.md)

**Theorem.** Put $\ell'_b=\min(\ell_b,R_B+1)$ and $m'_c=\min(m_c,R_C+1)$. For each row type with $\ell_b\ge R_B+1$ and each column type with $m_c\ge R_C+1$, designate a retained copy as its representative. Let $\mathcal D$ be the dominating sets of $G[\ell']\square H[m']$ that contain no selected pair of cloned vertices incident with a representative. Let $x_c(D)$ count the selected vertices of $P$ in the representative column of type $c$. Let $y_b(D)$ count the selected vertices of $Q$ in the representative row of type $b$. Then

$$
\gamma(G[\ell]\square H[m])
=\min_{D\in\mathcal D}\left[
 |D|+\sum_{c:m_c\ge R_C+1}(m_c-R_C-1)x_c(D)
      +\sum_{b:\ell_b\ge R_B+1}(\ell_b-R_B-1)y_b(D)
\right].
$$

On each region defined by fixing the types below their respective cutoffs and their multiplicities, the other multiplicities have a joint concave, piecewise affine extension to real numbers at or above the cutoffs. The extension is nondecreasing in each free multiplicity. The same proof permits a shared reserve bound $R_B=R_C=U+\max(|P|,|Q|)$.

## Compression

For any optimal full dominating set $D$ at the original multiplicities, put $d_{bc}=|D\cap(B_b\times C_c)|$. The exact rectangle bound and the full upper bound give

$$
 |D\cap(P\times Q)|+
 \sum_{b,c}\left(1-\frac1{\max(\ell_b,m_c)}\right)d_{bc}\le U.
$$

For a type to which a representative is assigned, its multiplicity $s$ satisfies $s-1>U$ since both cores are nonempty. Each pair involving the type has coefficient at least $1-1/s$ in the sum. Its number of selected pairs is at most $U+U/(s-1)<U+1$, hence at most $U$. Reserve all copies occurring in such pairs. In a column type, also reserve one column witnessing each core point of $P$ that occurs in that type's mixed selections. In a row type, do the same for points of $Q$. The respective reserve counts are at most $R_C$ and $R_B$.

Choose a representative among the unreserved copies of each large type, minimizing the number of its mixed selections. Pad the reserved copies to the appropriate bound $R_B$ or $R_C$, leaving the representative unreserved. Keep every selection among core points, every selected cloned pair, every reserved copy's mixed selections and every small type's mixed selections. On the remaining copies, use the representative's mixed set of that type. This change has cost at most $|D|$.

The resulting set dominates every vertex.

- A pair of cloned vertices with two unchanged coordinates keeps its selected point or its old mixed witness. For a pair using copied templates, replace each copied coordinate by its original representative. The old pair was dominated by a mixed selection, which is repeated in the new pair.
- A mixed vertex in a copied template uses the domination of the corresponding representative's mixed vertex. That domination came from the representative's mixed set or the core, since the representative participated in no selected cloned pair. Unchanged mixed vertices keep their previous witnesses.
- For core vertices, the core selections and each type's union of mixed selections remain available. The reserved witnesses preserve this union. A pair of cloned vertices has no adjacency to a core vertex.

Restrict to the small types, the reserved copies of each large type and their representatives. The same domination checks apply after restriction. Relabel copies to put each representative at its designated index. The resulting set belongs to $\mathcal D$, and the expression in the theorem is exactly its cost before restriction. Hence the minimum of those costs is at most the full domination number.

Conversely, expand any member of $\mathcal D$ by repeating the representative's mixed set on each added copy. The three checks apply again, since every representative was excluded from selected cloned pairs. This dominates the expanded graph and has cost exactly the indicated expression.

## Sharpness of the additive constant

For stars with $a,b$ leaves the product domination number is $1+\min(a,b)$. The rectangle value is $\min(a,b)$. If $\max(a,b)>1$, a dominating set of exactly that size could contain neither a core vertex nor any pair of leaves, by (1) of the weighted theorem. To cover every leaf pair using mixed points, it would then have to select all mixed points of one orientation. This leaves a mixed vertex of the opposite orientation undominated. When $a=b=1$ the product is a four-cycle with domination number two.

For any positive core sizes $p,q$, take factors that are disjoint unions of $p$ and $q$ stars, one terminal type per star. Each star pair attains the additive gap of one. Domination and the rectangle value add over the $pq$ components, so $\gamma-\Lambda=pq$ for every choice of multiplicities. Thus $|P||Q|$ is sharp for all core sizes.

## Finite reduction for the family

The domination number of a factor stabilizes once each varied multiplicity exceeds its own core size. A minimum dominating set has size at most the core size, so every such type has a selected core neighbor. One selected clone suffices for its effect on core vertices. The product domination number can only increase when adding clones, by the coordinate retraction. A further argument reduces the test for Vizing's inequality to multiplicities in $\{1,2\}$. [Two-copy reduction](affine-onset.md)

Along integer rays with jointly positive slopes, the minimum has eventual slope $\Lambda(a,b)$ for ray directions $a,b$ and a constant integer intercept. The rectangle bound and its additive error of $U$ identify the slope by dividing by the ray parameter. The formula also identifies changes of optimal template at finite multiplicities and permits some clone counts to be fixed.
