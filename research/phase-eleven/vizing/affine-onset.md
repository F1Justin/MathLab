# A smaller affine threshold for common cloning

Let $P,Q$ be the two cores, $U=|P||Q|$, $M=U+max(|P|,|Q|)$, and $lambda=Lambda(mathbf1,mathbf1)$ for the [weighted rectangle problem](clone-product.md). For common positive integer copy count $L$, the product domination number satisfies
$$
gamma(G[L]square H[L])=Llambda+d,qquad Lge 2U+max(|P|,|Q|)+1,
$$
where $d$ is a fixed integer in $[0,U]$. The threshold is independent of $lambda$.

Use the [finite template formula](clone-multiplicity-regions.md) with $L_0=M+1$. The cost of a dominating set $D$ on that template graph is $|D|+(L-L_0)s(D)$, where $s(D)$ is the total number of mixed selections incident with representatives. Each pair of row and column representatives is dominated by a mixed selection, since the formula excludes selected cloned pairs incident with either. Thus those representative selections form a feasible rectangle template and $s(D)gelambda$. Also $|D|ge L_0lambda$ by the exact rectangle bound.

A minimum rectangle template repeated in each type, together with the full core, supplies a member of the finite catalogue of slope $lambda$ and intercept $U$. If $s(D)>lambda$, integrality gives
$$
 |D|+(L-L_0)s(D)ge Llambda+(L-L_0).
$$
Therefore, once $L-L_0ge U$, the minimum is attained by a catalogue member of slope $lambda$. The intercept is the least $|D|-L_0lambda$ among those members and lies in $[0,U]$, as claimed.

## A reduction at two copies for Vizing's inequality

The same clone family admits a smaller cutoff if only Vizing's inequality is at issue. For each type keep at most two copies. The domination number of each factor is identical before and after this truncation. In a minimum dominating set of the truncated factor, if a double type has no selected core neighbor, both of its copies must be selected. Retain one copy and replace the other by any core neighbor of the type. This preserves domination of all old vertices and also covers every added copy. Apply the replacement to each double type and then use the resulting set on the full factor. The other inequality follows from the retraction described next.

Map any discarded copy to a retained copy of its own type and fix every retained vertex. This is a graph retraction, since all copies have the same nonempty neighborhood and are pairwise nonadjacent. The image of a dominating set dominates the retract. The two retractions act on the corresponding coordinates of the Cartesian product. Hence the product domination number can only increase when clones are added, and the inequality for all duplications of the fixed bases is equivalent to the cases with each multiplicity one or two. In particular a smallest counterexample across all graphs could have at most two vertices of any given nonempty open neighborhood in either factor. This sharper cutoff controls the inequality, while the affine template formula gives the exact value of the product domination number.
