# A core formula for the Cartesian product of a star and a corona

Let \(S_\ell=K_{1,\ell}\) with \(\ell\ge2\). Attach \(m_q\ge1\) private leaves to each vertex \(q\) of a finite core graph \(Q\), giving \(Q_{\mathbf m}\). For \(R\subseteq V(Q)\), let \(N_Q[R]\) be its closed neighborhood and put

\[
 F=\sum_{q\in V(Q)}m_q+\min_{R\subseteq V(Q)}
    \left(\sum_{q\in R}(\ell+1-m_q)+|V(Q)\setminus N_Q[R]|\right).
\tag{1}
\]

If \(s_C\) is the number of vertices with \(m_q=1\) in a component \(C\) of \(Q\), then
\[
 F-\sum_C\left\lfloor\frac{s_C}{\ell}\right\rfloor
 \ \le\ \gamma(S_\ell\square Q_{\mathbf m})\ \le\ F.
\tag{2}
\]
Thus (1) is exact if each component has fewer than \(\ell\) vertices with a single private leaf. For every \(\ell\ge2\) the additive term in (2) is sharp. For example at \(\ell=3\), \(m_q=2\) for all \(q\), the product has domination number \(2|V(Q)|+\gamma_R(Q)\), where \(\gamma_R\) is the Roman domination number. [Definition of Roman domination](https://doi.org/10.1016/j.disc.2003.06.004)

## A construction on the core

Write the star center as \(u\), its leaves as \(l_1,\dots,l_\ell\), and the private leaves at \(q\) as \(q_j\) for \(1\le j\le m_q\). A block consists of all product vertices whose second coordinate is \(q\) or one of its private leaves. Given \(R\), select every vertex with second coordinate \(q\) when \(q\in R\). For \(q\notin R\) select all \((u,q_j)\), and add \((u,q)\) if \(q\notin N_Q[R]\). In a block outside \(R\), the selected \((u,q_j)\) dominate all leaf pairs. The unselected vertices \((l_i,q)\) are dominated by either the full column of a neighboring core or the extra center \((u,q)\). In a block in \(R\), the full core column dominates all its private columns directly. Counting the selections gives the cost in (1) for this \(R\), proving the upper bound.

## Averaging over the star leaves

Take any dominating set \(D\) of the product. At \(q\), let \(b\) count the selected \((l_i,q)\), let \(\varepsilon\) record selection of \((u,q)\), and let \(r\) count rows \(i\) with no selected \((l_i,q')\) for any \(q'\in N_Q[q]\). Thus \(0\le r\le h:=\ell-b\). Fixing a row \(i\), let \(R_i\) be the set of cores \(q\) where \((l_i,q)\in D\). The construction at \(R_i\) has, on averaging in \(i\), block cost
\[
 m+\frac{(\ell+1-m)b+r}{\ell},\qquad m=m_q.
\tag{3}
\]

If \(b=\ell\), this is \(\ell+1\). The original block costs at least that much: either its center is selected, or all \(m\) vertices \((u,q_j)\) each require selection of themselves or a leaf pair in their own private column. If \(b<\ell\) and \(\varepsilon=1\), the original block costs at least \(m+b+1\), since every private column needs at least one selection to dominate a leaf pair in a missing row. This exceeds or equals (3) by \(r\le\ell-b\) and \(m\ge1\).

Suppose \(b<\ell\) and \(\varepsilon=0\). If all \((u,q_j)\) are selected then each of the \(r\) uncovered rows needs an additional leaf pair. If some \((u,q_j)\) are unselected, each such private column must contain all its \(h\) missing-row leaf pairs, since each of those pairs has only two neighbors and neither was selected. With \(a\) selected \((u,q_j)\), their combined cost is at least \(a+(m-a)h\ge m+h-1\) for \(a<m\). Thus the original block costs at least \(m+b+\min(r,h-1)\). Subtracting (3) gives a lower bound on the excess
\[
 \min(r,h-1)+\frac{(m-1)b-r}{\ell}.
\]
When \(r<h\) this is nonnegative. When \(r=h\ge2\) it is also nonnegative since \(h-1-h/\ell\ge0\). The remaining case is \(r=h=1\), where it is nonnegative for \(m\ge2\) because \(b=\ell-1\ge1\). At \(m=1\) it is bounded below by \(-1/\ell\).

Consequently, for a connected core with \(s\) single-leaf vertices, some \(R_i\) has construction cost at most \(|D|+s/\ell\). Minimizing over \(D\) and using integrality gives the lower bound in (2) on that component. Both the product domination number and (1) add over the components of \(Q\).

## A sharp example for each star size

Take \(\ell\) mutually nonadjacent core vertices \(p_1,\ldots,p_\ell\), with \(m_{p_i}=1\). For each pair \(i<j\) add \(L=\ell(\ell-1)+2\) core vertices adjacent precisely to \(p_i,p_j\), each with two private leaves. Let \(M_0=\sum_q m_q\). If a choice of \(R\) in (1) omits both \(p_i\) and \(p_j\), that pair's \(L\) core neighbors must pay at least \(L\) in total in the objective above \(M_0\), either through selection or through the uncovered-vertex penalty. Thus any optimal \(R\) contains at least \(\ell-1\) of the \(p_i\). Taking exactly \(\ell-1\) and no other vertex gives added cost \(\ell(\ell-1)+1\). Taking all \(\ell\) costs \(\ell^2\). With exactly \(\ell-1\) of them the remaining unselected \(p_i\) still costs at least one, either as a penalty or by selecting a neighbor. Hence \(F=M_0+\ell(\ell-1)+1\).

In the actual product, for each \(p_i\) select \((l_a,p_i)\) for all \(a\ne i\), together with the leaf pair in row \(i\) of its only private column. This dominates that whole block. For each other core \(q\), select only \((u,q_j)\) for its two private leaves. Its rows \((l_a,q)\) are covered by the two adjacent \(p_i,p_j\) blocks because their omitted rows differ. The size is \(M_0+\ell(\ell-1)=F-1\), which matches (2). Disjoint copies attain the sum of the component errors.

[Representative exact product checks](check_star_variable_corona.py) · [Kanako replay](verification/star-variable-corona-kanako.log)
