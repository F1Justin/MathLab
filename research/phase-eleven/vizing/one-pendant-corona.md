# Domination against a corona with variable private leaves

Let \(G\) and \(Q\) be nonempty finite graphs. Form \(Q_{\mathbf m}\) by attaching \(m_q\ge1\) private leaves to each \(q\in V(Q)\). Put \(n=|V(G)|\) and \(f_G(m)=\min_{S\subseteq V(G)}[m|S|+n-|N_G[S]|]\), where \(N_G[S]\) is the closed neighborhood. Then
\[
 \sum_q f_G(m_q)\le\gamma(G\square Q_{\mathbf m})\le n|V(Q)|.
\]
In particular,
\[
 \gamma(G\square Q_{\mathbf m})
 \ \ge\
 \gamma(G)|V(Q)|+\sum_q \min\bigl\{n-\gamma(G),\,m_q-1\bigr\}.
 \tag{1}
\]
The factor \(Q_{\mathbf m}\) has domination number \(|V(Q)|\). The bound reaches the upper bound if \(m_q\ge\Delta(G)+1\) for every \(q\). If \(Q\) has no isolated vertices, this condition is also necessary for equality with the upper bound.

For the lower bound, write \(B_q\subseteq V(G)\) for the selected rows in the core column of \(q\), and \(S_{q,j}\subseteq V(G)\) for the selected rows in its \(j\)-th leaf column. To dominate that leaf column one needs \(B_q\cup N_G[S_{q,j}]=V(G)\). Choose \(S\) of minimum cardinality among those \(m_q\) sets. The local cost is at least \(m_q|S|+n-|N_G[S]|\). Conversely that local cost suffices to dominate every leaf column by putting \(V(G)\setminus N_G[S]\) in the core column and \(S\) in each leaf column. This proves the exact local minimum. If \(S\ne\varnothing\), the union \(S\cup(V(G)\setminus N_G[S])\) dominates \(G\), so its cost with multiplicity \(m_q\) is at least \(\gamma(G)+m_q-1\). If \(S=\varnothing\), the cost is \(n\). This gives (1).

Selecting every core column gives the full upper bound. If \(m_q\ge\Delta(G)+1\), the inequality \(|N_G[S]|\le(\Delta(G)+1)|S|\) makes \(f_G(m_q)=n\). If \(q\) has a core neighbor and \(m_q<\Delta(G)+1\), take \(S\) to be a single maximum-degree vertex in the local construction at \(q\). Select every core column elsewhere. The core column of \(q\) is dominated via its neighbor, so the full graph is dominated with \(n|V(Q)|-(\Delta(G)+1-m_q)\) selections. This gives necessity when \(Q\) has no isolated vertices. Choosing \(S=\varnothing\) in the upper bound also shows that the savings from several cheap blocks can be added whenever each of their cores has a neighbor outside the cheap blocks.

## The exact formula for a complete factor

For \(G=K_d\), let \(B_q\subseteq[d]\) vary independently over all core columns and put \(U_q=\bigcup_{q'\sim_Q q}B_{q'}\). The domination number is exactly the minimum of
\[
 \sum_q
 \begin{cases}
 d,&B_q=[d],\\
 |B_q|+m_q,&0<|B_q|<d,\\
 \max\{m_q,d-|U_q|\},&B_q=\varnothing .
 \end{cases}                                                       \tag{2}
\]
When the core column is all of \([d]\), it dominates all its own leaves. When the column is nonempty and incomplete, its clique is dominated, but each leaf column has an uncovered row that forces one selection. One selection anywhere in that leaf column suffices because it is also a clique.

For an empty core column, one selection is needed in every leaf column. In addition each row outside \(U_q\) must be selected in at least one leaf column of \(q\), since that row has no selected core neighbor. The two requirements can be met by \(\max\{m_q,d-|U_q|\}\) selections: assign each required row to a distinct leaf column until all columns are used. Put any further required rows in a single column and fill any empty columns from an arbitrary row. The choices in all blocks are compatible for the fixed \(B_q\). Thus every term in (2) is both necessary and attainable.

For a singleton \(Q\), formula (2) gives \(\gamma(K_d\square K_{1,m})=\min\{d,m+1\}\). A nontrivial core \(Q\) without isolated vertices has the sharp saturation threshold \(d\), with independent choices of \(m_q\). The [star-versus-corona formula with the star in the other factor](pendant-corona-product.md) describes a complementary exact family.

[Direct verification on representative products](check_one_pendant_corona.py) · [Guarded receipt](verification/one-pendant-corona-kanako.log)
