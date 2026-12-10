# Exact Cartesian domination for coronas with a common leaf count

Let \(P,Q\) be finite nonempty core graphs. For a positive integer \(L\), let \(P_L=P\circ\overline{K_L}\) be obtained by attaching \(L\) private leaves to each vertex of \(P\), and define \(Q_L\) in the same way. If \(a,b\) are the numbers of isolated vertices of \(P,Q\), respectively, then
\[
 \boxed{\gamma(P_L\square Q_L)=
        L|V(P)||V(Q)|+a\,\gamma(Q)+b\,\gamma(P)-ab.}\tag{1}
\]
The domination numbers of \(P_L,Q_L\) are the core sizes. Indeed a private leaf at each core vertex forces a selection in its own star, and all core vertices together dominate the graph. Consequently the exact ratio to \(\gamma(P_L)\gamma(Q_L)\) is \(L\) when neither core has isolated vertices. At \(L=1\) this includes the classical equality for two connected coronas of order at least four. [Fink, Jacobson, Kinch and Roberts](https://doi.org/10.1007/BF01848079) · [Product equality in the literature](https://central.bac-lac.canada.ca/.item?app=Library&id=NR60715&oclc_number=766382321&op=pdf#page=56)

## Cores without isolated vertices

For an individual pair \(p,q\), a vertex with both coordinates leaves of \(p,q\) has just two neighbors: the mixed vertices obtained by replacing one coordinate with its own core vertex. It can also be selected itself. A vertex in this block dominates at most \(L\) pairs of leaves of the block, and every vertex outside the block dominates zero such pairs. Each of the \(|V(P)||V(Q)|\) blocks therefore costs at least \(L\) selections. This is also the private-leaf case of the [weighted rectangle bound](clone-product.md).

Take a maximum cut in each core. Every vertex has an opposite-side neighbor, because a vertex with positive degree and no opposite-side neighbor could be moved to increase the cut. In the block of \(p,q\), when their sides agree select the \(L\) mixed vertices whose first coordinate is \(p\). When the sides differ select the \(L\) mixed vertices whose second coordinate is \(q\). This dominates both the pairs of leaves and the core vertex \((p,q)\) in each block. In a block of the first kind, an unselected mixed vertex with second coordinate \(q\) is dominated using the opposite-side neighbor of \(q\) and the same first coordinate. In a block of the second kind use an opposite-side neighbor of \(p\) and the same second coordinate. The construction meets the block lower bound.

## A star times a corona with individual leaf counts

Let \(S_\ell=K_{1,\ell}\) have center \(u\). Allow the number \(m_q\ge1\) of private leaves of each \(q\in Q\) to vary, and call the resulting graph \(Q_{\mathbf m}\). Then
\[
 \gamma(S_\ell\square Q_{\mathbf m})
 \ \ge\ \sum_{q\in V(Q)}\min(\ell,m_q)+\gamma(Q).
 \tag{2}
\]
To prove the bound, take any dominating set \(D\). Let \(K\) be the set of \(q\) with \((u,q)\in D\). In the block of \(q\) let \(\alpha_q,\beta_q,\chi_q\) count the selected mixed vertices with first coordinate \(u\), the selected mixed vertices with second coordinate \(q\), and the selected pairs of leaves, respectively. The private-leaf neighborhood identity gives \(\chi_q\ge(m_q-\alpha_q)(\ell-\beta_q)\). Thus the excess
\[
 e_q=\alpha_q+\beta_q+\chi_q-\min(\ell,m_q)
\]
is nonnegative. In fact \(\beta_q=\ell\) already pays the block minimum, while \(\beta_q<\ell\) gives \(\alpha_q+\chi_q\ge m_q\).

Write \(B=\{q\notin K:\beta_q>0\}\). For \(q\in B\) each of the \(m_q-\alpha_q\) unselected mixed vertices with first coordinate \(u\) must be dominated by a selected leaf pair with its second coordinate, since its own core pair is absent. These pairs are different for different leaf columns, so \(e_q\ge\beta_q\ge1\).

Now take \(q\notin N_Q[K\cup B]\), where the brackets denote the closed neighborhood. Every mixed vertex with second coordinate \(q\) must see a selected leaf pair in its own row, because neither its own core pair nor any mixed vertex in that row at \(q\) or one of its core neighbors is selected. Hence \(\chi_q\ge\ell\). If \(e_q=0\), this forces \(\alpha_q=\beta_q=0\), and the core pair \((u,q)\) has no dominator: all its possible core and mixed witnesses are absent. Thus \(e_q\ge1\). Adding all the vertices outside \(N_Q[K\cup B]\) to \(K\cup B\) gives a dominating set of \(Q\) of size at most \(|K|+\sum_q e_q\), proving (2).

For \(\ell=m_q=L\) give each \(q\) in a minimum dominating set of \(Q\) its core pair \((u,q)\) and all \(L\) mixed vertices with second coordinate \(q\). For every other \(q\) choose all \(L\) mixed vertices with first coordinate \(u\). The latter blocks have their remaining mixed vertices dominated along a core edge to a chosen block. Each block's core pair and leaf pairs are dominated by the selections within that block. The size is \(L|V(Q)|+\gamma(Q)\), giving equality in (2).

## Combining components

Products of distinct pairs of components are disconnected, so their domination numbers add. A singleton core component contributes a star. The product of nontrivial core components uses the first construction and contributes zero excess over the leaf-pair minimum. For each isolated core vertex on the \(P\) side, the star formula gives a total excess of \(\gamma(Q)\), and an isolated vertex on the \(Q\) side gives \(\gamma(P)\). A pair of isolated core vertices has excess one, counted on both sides. Subtracting the \(ab\) repeats gives (1).

The [finite replay](check_pendant_corona_product.py) minimizes domination by branching over every closed-neighborhood choice for a currently uncovered vertex. It checks representative cores with and without isolated vertices as well as three unequal-leaf examples of (2). [Guarded receipt](verification/pendant-corona-product-kanako.log)
