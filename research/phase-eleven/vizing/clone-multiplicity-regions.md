# A finite formula for all clone multiplicities

Let $G[ell]$ and $H[m]$ be the cloned graphs from the [weighted rectangle theorem](clone-product.md). The independent types $bin B$ and $cin C$ each have a neighbor in the corresponding core $P$ or $Q$. Write $U=|P||Q|$ and $M=2U+max(|P|,|Q|)$. Every clone multiplicity is a positive integer.

**Theorem.** Put $ell'_b=min(ell_b,M+1)$ and $m'_c=min(m_c,M+1)$. In each type with multiplicity at least $M+1$, designate one of the retained copies as its representative. Let $mathcal D$ be the dominating sets of $G[ell']square H[m']$ that contain no selected pair of cloned vertices incident with a representative. In a representative column of type $c$, let $x_c(D)$ count the selected vertices of $P$ in that column. In a representative row of type $b$, let $y_b(D)$ count the selected vertices of $Q$ in that row. Then
$$
gamma(G[ell]square H[m])
=min_{Dinmathcal D}left[
 |D|+sum_{c:m_cge M+1}(m_c-M-1)x_c(D)
      +sum_{b:ell_bge M+1}(ell_b-M-1)y_b(D)

ight].
$$
On each region defined by fixing the types below $M+1$ and their multiplicities, the other multiplicities thus have a joint concave, piecewise affine extension to real numbers at least $M+1$. This extension is nondecreasing in every free multiplicity. The finite set of affine forms depends only on the retained graph pair and its designated representatives.

## Compression

For any optimal full dominating set $D$ at the original multiplicities, put $d_{bc}=|Dcap(B_b	imes C_c)|$. The exact rectangle bound and the full upper bound of [the weighted theorem](clone-product.md) give
$$
 |Dcap(P	imes Q)|+
 sum_{b,c}left(1-rac1{max(ell_b,m_c)}
ight)d_{bc}le U.
$$
For a type with multiplicity $s\ge M+1$, each pair involving that type has coefficient at least $1-1/s$ in the sum. Its number of selected pairs is at most $U+U/(s-1)<U+1$, hence at most $U$. Reserve all of its copies occurring in such pairs. For a large column type $c$, also reserve one column witnessing each core point of $P$ that occurs in that type's mixed selections. For a large row type, do the same for points of $Q$. There are at most $M$ reserved copies of each large type.

Choose a representative among the unreserved copies of each large type, minimizing the number of its mixed selections. Pad the reserved copies to exactly $M$ for each large type, leaving the representative unreserved. Keep every selection among core points, every selected cloned pair, every reserved copy's mixed selections and every small type's mixed selections. On the remaining copies, use the representative's mixed set of that type. This change has cost at most $|D|$.

The resulting set dominates as follows.

- A retained pair of cloned vertices with two unchanged coordinates keeps its selected point or its old mixed witness. For a pair using a copied template, use the old pair with the corresponding representative coordinate in place of each copied one. If either coordinate is a representative, this old pair could only have been covered by a mixed selection, which is repeated in the new pair.
- A mixed vertex in a copied template uses the domination of the corresponding representative's mixed vertex. That domination came from the same template or the core, because the representative participated in no selected pair of cloned vertices. Unchanged mixed vertices keep their previous witnesses.
- For core vertices, all the core selections and each type's union of mixed selections remain available. The reserved witnesses preserve this union. A pair of cloned vertices has no adjacency to a core vertex.

Restrict to the small types, the $M$ reserved copies of each large type, and their representatives. The same domination checks apply after this restriction. Relabel copies to put each representative at its designated index. The resulting set belongs to $mathcal D$, and the expression in the theorem is exactly its weight prior to restriction. Hence the minimum of the displayed costs is at most the full domination number.

Conversely, expand any member of $mathcal D$ by repeating the representative's mixed set on each added copy. The three checks above apply once more, since every representative was excluded from selected clone pairs. This dominates the expanded graph and has cost exactly the indicated expression. The two estimates establish equality.

## Sharpness of the additive constant

For stars with $a,b$ leaves the product domination number is $1+\min(a,b)$. The rectangle value is $\min(a,b)$. If $\max(a,b)>1$, a dominating set of exactly that size could contain neither a core vertex nor any pair of leaves, by (1) of the weighted theorem. To cover every leaf pair using mixed points it would then have to select all mixed points of one orientation. This leaves a mixed vertex of the opposite orientation undominated. When $a=b=1$ the product is a four-cycle with domination number two.

For any positive core sizes $p,q$, use factors that are disjoint unions of $p$ and $q$ stars, one terminal type per star. Each star pair attains its additive gap of one. Domination and the rectangle value add over the $pq$ components, so $\gamma-\Lambda=pq$ for every choice of multiplicities. Thus the additive bound $|P||Q|$ of the rectangle theorem is sharp for all core sizes.

## Finite reduction for the family

The factors themselves stabilize if one varies a multiplicity above $M+1$. In an optimal dominating set of a factor, the core gives an upper bound $|P|$ or $|Q|$ on its size. Every large type must therefore have a selected core neighbor. Otherwise every copy of that type would have to be selected. Once that neighbor is present, a selected clone is needed only for its effect on core vertices, with one copy sufficient for that effect. Repeating or deleting surplus copies preserves the factor domination number.

For fixed $G,H,B,C$, Vizing's inequality for **all** duplications is therefore equivalent to checking the finite list with every multiplicity in ${1,ldots,M+1}$. Indeed each of the two factor domination numbers equals its truncated value and the product domination number is at least its truncated value. The general conjecture across the base graphs remains open.

Along integer rays with jointly positive slopes, the minimum has eventual slope $Lambda(a,b)$ for ray directions $a,b$ and a constant integer intercept. The rectangle bound and its additive error of $U$ identify the slope by dividing by the ray parameter. The formula above adds the changes of optimal template at finite multiplicities and handles directions with some clone counts fixed.
