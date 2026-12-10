# A smaller affine threshold for common cloning

Let $P,Q$ be the two cores, $U=|P||Q|$, $M=U+\max(|P|,|Q|)$, and $\lambda=\Lambda(\mathbf 1,\mathbf 1)$ for the weighted rectangle problem. For common positive integer copy count $L$, the product domination number satisfies

$$
\gamma(G[L]\square H[L])=L\lambda+d,\qquad L\ge 2U+\max(|P|,|Q|)+1,
$$

where $d$ is a fixed integer in $[0,U]$. The threshold is independent of $\lambda$. [Weighted rectangle theorem](clone-product.md)

Use the finite template formula with both reserve bounds set to $M$ and $L_0=M+1$. The cost of a dominating set $D$ on that template graph is $|D|+(L-L_0)s(D)$, where $s(D)$ is the total number of mixed selections incident with representatives. Each pair of row and column representatives is dominated by a mixed selection, since the formula excludes selected cloned pairs incident with either. Those representative selections form a feasible rectangle template and $s(D)\ge\lambda$. Also $|D|\ge L_0\lambda$ by the exact rectangle bound. [Finite template formula](clone-multiplicity-regions.md)

A minimum rectangle template repeated in each type, together with the full core, gives cost of slope $\lambda$ and intercept $U$. If $s(D)>\lambda$, integrality gives

$$
 |D|+(L-L_0)s(D)\ge L\lambda+(L-L_0).
$$

Once $L-L_0\ge U$, the minimum is attained by a template of slope $\lambda$. The intercept is the least $|D|-L_0\lambda$ among those templates and lies in $[0,U]$.

## A reduction at two copies for Vizing's inequality

For each type keep at most two copies. The domination number of each factor is identical before and after truncation. In a minimum dominating set of the truncated factor, if a double type has no selected core neighbor, both of its copies must be selected. Retain one copy and replace the other by any core neighbor of the type. This preserves domination of every retained vertex and covers the added copies. Apply the replacement to each double type and use the resulting set on the full factor.

In the other direction, map any discarded copy to a retained copy of its own type and fix every retained vertex. The map preserves adjacency since all copies have the same neighborhood and are pairwise nonadjacent. The image of a dominating set dominates the retract. The two maps act on the coordinates of the Cartesian product, so the product domination number can only increase when clones are added. For all duplications of the fixed bases, the inequality is equivalent to the cases with each multiplicity one or two. A smallest counterexample across all graphs could have at most two vertices of any given nonempty open neighborhood in either factor.

If a smallest counterexample had true twins, identify one with the other. The map preserves adjacency up to equality, so the image of a product dominating set still dominates the product with the smaller factor. The factor's domination number is unchanged, since any set dominating the retained twin also dominates the discarded twin. Thus a smallest counterexample has no true twins. If $u,v$ are false twins in a smallest counterexample factor $G$, the same projection forces $\gamma(G-v)=\gamma(G)-1$. Every minimum dominating set of $G-v$ then contains $u$ and avoids $N_G(u)=N_G(v)$. A shared neighbor would dominate $v$ in $G$, and in its absence $u$ can only be dominated by itself.
