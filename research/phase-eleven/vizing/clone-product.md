# Cartesian product domination after cloning independent vertices

For finite simple graphs \(G,H\), split their vertex sets as \(P\sqcup B\) and \(Q\sqcup C\), respectively. The sets \(B,C\) are nonempty and independent, and each of their vertices has a neighbor in its complement. In \(G[\ell]\) replace each \(b\in B\) by \(\ell_b\ge1\) independent copies with the same neighborhoods in \(P\). Define \(H[m]\) with \(m_c\ge1\) copies for \(c\in C\). This is cloning by false twins. There is no restriction on the induced graphs on \(P,Q\). The conclusion below is exact on the subproblem of dominating the product of the two cloned sets and controls the full product up to a bounded additive error.

## A finite weighted covering problem

Choose \(X_c\subseteq P\) for every \(c\in C\), and \(Y_b\subseteq Q\) for every \(b\in B\). Impose
\[
 X_c\cap N_G(b)\ne\varnothing\quad\hbox{or}\quad
 Y_b\cap N_H(c)\ne\varnothing\qquad(b\in B,\ c\in C),
\]
where \(N_G(b),N_H(c)\) are the open neighborhoods in the original factors. Let \(\Lambda(\ell,m)\) be the minimum of
\[
          \sum_{c\in C}m_c |X_c|+\sum_{b\in B}\ell_b |Y_b|.
\]
This is an integer covering problem on the original factors. One may orient each cell \((b,c)\) by assigning it to either condition, then use a minimum transversal of the assigned neighborhoods in each row or column.

**Theorem.** The least number of vertices that dominate every pair of cloned vertices in \(G[\ell]\square H[m]\) equals \(\Lambda(\ell,m)\). In particular
\[
 \Lambda(\ell,m)\ \le\ \gamma(G[\ell]\square H[m])\
                 \le\ \Lambda(\ell,m)+|P||Q| .
\]
For every set \(D\) that dominates the cloned rectangle one has the stronger inequality
\[
 \Lambda(\ell,m)\le |D\cap(P\times C[m])|+|D\cap(B[\ell]\times Q)|
              +\sum_{b,c}\frac{|D\cap(B_b\times C_c)|}{\max(\ell_b,m_c)},     \tag{1}
\]
where \(B_b,C_c\) are the individual sets of copies.

The upper bound repeats \(X_c\) in every column of type \(c\) and \(Y_b\) in every row of type \(b\). Selecting the entire core \(P\times Q\) then dominates all remaining vertices, since every cloned vertex has a neighbor in the core of its factor.

For the lower bound, an arbitrary \(D\) supplies actual sets \(X_{c,j}\subseteq P\) and \(Y_{b,i}\subseteq Q\) in each cloned column and row. For \((b,c)\), let \(u_{bc}\) count the columns of type \(c\) whose \(X_{c,j}\) miss \(N_G(b)\), and let \(v_{bc}\) count the rows of type \(b\) whose \(Y_{b,i}\) miss \(N_H(c)\). When both misses occur, the pair \((b_i,c_j)\) must belong to \(D\). Indeed no member of \(P\times Q\) dominates such a pair, and a selected vertex with both coordinates cloned can dominate only itself among pairs with both coordinates cloned. Thus \(u_{bc}v_{bc}\le |D\cap(B_b\times C_c)|\).

Choose one uniformly random representative column of each type \(c\), and one uniformly random representative row of each type \(b\), independently. Their expected weighted cost in the finite covering problem is the sum of the two mixed counts in (1). For each base cell they miss, insert one neighbor in the cheaper of its row and column template. This costs at most \(\min(\ell_b,m_c)\), and the miss probability is \(u_{bc}v_{bc}/(\ell_bm_c)\). Summing the expected costs gives (1), because the resulting finite template is feasible for every sample. In particular the right side of (1) is at most \(|D|\). This gives the exact minimum for the cloned rectangle.

## Eventual exact affine growth

Write \(G[L],H[L]\) for common clone size \(L\), \(\lambda=\Lambda(\mathbf1,\mathbf1)\), \(U=|P||Q|\), and \(M=2U+\max(|P|,|Q|)\).

**Theorem.** There is an integer \(0\le d\le U\) such that
\[
 \gamma(G[L]\square H[L])=L\lambda+d
   \qquad \bigl(L\ge M(\lambda+1)+U+1\bigr).
\]
In particular \(d\) can be found from one finite product at the stated threshold. This applies to the block duplication in the [project's extremal packing families](../../phase-three/vizing.md#the-entire-line-persists-at-minimum-fractional-domination). Several factor domination and packing invariants stay fixed there, while the new formula identifies the exact slope of product domination.

Let \(D\) be optimal at clone size \(L\ge2\). The upper bound and (1) give
\[
  (1-L^{-1})|D\cap(B[L]\times C[L])|\le U .
\]
In particular at most \(2U\) copies of any fixed type can participate in the selected cloned rectangle. Call a copy ordinary if it participates in none. For each column type, exclude the ordinary copies whose set \(X_{c,j}\) contains some point belonging to no other \(X\)-set of that same type. There are at most \(|P|\) such copies, by assigning a distinct witness point to each. For each row type exclude the analogous copies, at most \(|Q|\). There are thus at most \(M\) excluded copies of any type, including the nonordinary copies.

Choose, for each type, a nonexcluded copy whose set \(X\) or \(Y\) has least cardinality. When \(L>M\) all these choices exist. Let \(z\) be their total cardinality. They form a feasible template since the row and column representatives are ordinary and hence every pair of them is already covered by one of their two templates. Thus \(z\ge\lambda\). The mixed count of \(D\) is at least \((L-M)z\). If \(z\ge\lambda+1\), this count exceeds \(L\lambda+U\) for the stated range of \(L\). It follows that \(z=\lambda\).

Adding one copy of each representative and duplicating just its mixed selections gives a dominating set at size \(L+1\) with cost \(|D|+\lambda\). Each chosen representative was ordinary, so its pairs with every other cloned row or column had been covered by mixed selections. Duplicates retain this property, including pairs of two new copies. The ordinary copy's mixed vertices against the core retain their domination from its own copied selections and the unchanged core.

Deleting one copy of each representative gives a dominating set at size \(L-1\) with cost \(|D|-\lambda\). No selected pair of cloned vertices has a deleted coordinate. Any remaining pair of cloned vertices retains its original dominator, which either is that pair or has one of the pair's retained coordinates. A remaining mixed vertex cannot lose domination to a distinct deleted copy along an independent set. The core retains every former witness from the mixed sets, since removing the chosen representative of one type does not remove the last occurrence of any point from that type's templates. Both constructions preserve all remaining incidences. Applying the addition bound at \(L\) and the deletion bound at \(L+1\) gives equality with increment \(\lambda\) throughout the stated range, as claimed.

## A concrete slope and the implication for Vizing's inequality

For the split graph with \(t\ge2\) core points and \(t\) independent vertices whose neighborhoods are the complements of one point, \(\lambda=t+2\) in the square. Label independent types by the points they miss. Taking one fixed point in every column leaves all missed cells in a single row, where two different points suffice. For a lower bound at cost at most \(t+1\), suppose first that every column has a point. If all rows are empty, each column needs two different points. Otherwise there is only one selected row point and every column uses just one point. The missed cells of all columns would then lie in that same row, which no single row point covers completely. If a column is empty, every row needs a point. With no column points every row needs two. With one column point every row has exactly one point, and all their missed cells must be in the unique nonempty column. One point cannot cover that column. This gives the exact slope.

Each cloned factor has domination number at most the size of its core. Therefore the stated class of cloned graph pairs satisfies the [Vizing inequality](https://arxiv.org/html/2607.01109v3#S1) whenever \(\Lambda(\ell,m)\ge |P||Q|\). This includes all common clone sizes \(L\ge |P||Q|/\lambda\), with arbitrary graphs on the cores. The result gives exact growth for a family whose factor domination numbers stay bounded and separates the orientation covering problem from the universal conjecture.
