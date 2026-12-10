# Simultaneous descent of all active plateau averages

Retain the cell means in the [Erdős overlap refinement problem](../../../papers/editions/overlap-refinement/overlap-refinement.tex). Let \(I\) be the free cells, \(S\) the maximizing integer lags, and \(E=\{k:k,k+1\in S\}\). An active plateau occupies the unit interval \([k,k+1]\).

**Theorem.** There are feasible mean-preserving step refinements, arbitrarily close in uniform norm, that lower every active integer lag and the average on every active plateau if and only if \(S\subset I-I\). The common equal mesh can be taken to have \(2\lfloor |I|/2\rfloor+3\) subcells per cell. The perturbation can prescribe any strictly positive quadratic decrement for the plateau averages, with equal decrements for \(k\) and \(-k-1\) when both are active. The necessity of the free-pair condition follows from the exact variation at integers.

## The skew form of the integrated autocorrelation

For a within-cell mean-zero direction \(h\), put \(H_i(s)=\int_0^s h_i(u)\,du\) and
\[
             A_{ij}=\int_0^1 h_i(s)H_j(s)\,ds,\qquad
             T_d=\sum_{i-j=d} A_{ij}.
\]
Integration by parts gives \(A_{ij}=-A_{ji}\), so \(T_{-d}=-T_d\). For \(t=k+s\) the two contributions to the autocorrelation are from differences \(i-j=k\) and \(i-j=k+1\). Integrate \(0\le s\le1\). The first term integrates the second waveform over \([0,u]\) for each fixed first argument \(u\), producing \(A_{ij}\). The second integrates it over \([u,1]\), producing \(-A_{ij}\). Thus
\[
                  \int_0^1 R_h(k+s)\,ds=T_k-T_{k+1}.                \tag{1}
\]
The integrated linear variation on each plateau is \(D_k\int_0^1 H(s)\,ds\) in the earlier [pointwise formula](../../phase-eleven/overlap/plateau-dual.md). The construction below makes this zero on every plateau.

## Realizing the forms on an equal grid

Take \(m=2\lfloor |I|/2\rfloor+3\) and use height vectors on \(m\) equal subcells. The mean-zero space \(W=\{p:\sum_i p_i=0\}\) has the skew form
\[
 J(p,q)=\int_0^1 p(s)\int_0^s q(u)\,du\,ds
       =m^{-2}\sum_{i=0}^{m-1}p_i\left(\sum_{j<i}q_j+\tfrac12 q_i\right).
\]
If \(q\) annihilates \(W\) under \(J\), the parentheses in this expression are constant in \(i\). Successive differences give \(q_i+q_{i+1}=0\). Since \(m\) is odd and \(q\) has zero mean, this forces \(q=0\). Thus the skew form on \(W\) is nondegenerate.

Impose also the condition \(\int_0^1 (1-s)p(s)\,ds=0\), which is the integral of its primitive. It cuts out a hyperplane \(W_0\) in \(W\). Its skew orthogonal in \(W\) is a line, and that line lies in \(W_0\) because its own skew pairing vanishes. Hence \(J\) on \(W_0\) has a one-dimensional radical and rank \(m-3\). Any skew matrix on the free cells has even rank at most \(2\lfloor |I|/2\rfloor=m-3\). Choosing a symplectic basis in the quotient of \(W_0\) by its radical realizes any prescribed skew matrix as \(J(h_i,h_j)\) for some \(h_i\in W_0\). Equivalently one can decompose the matrix into skew two-by-two blocks and use that many paired basis vectors.

Let \(q\ne0\) be a radical waveform. Add the same \(Bq\) to every \(h_i\). The prescribed skew matrix and all zero-integral primitives are preserved. For large fixed \(B\), each aligned inner product is strictly positive, since its leading term is \(B^2\|q\|_2^2\). In particular \(R_h(k)>0\) for every \(k\in S\).

With a unit decrement target take \(T_d=-d\) on \(I-I\), implemented by splitting \(T_d\) equally over all ordered pairs at signed difference \(d\). For general targets \(\xi_k\) at active edges, extend them to a nonnegative sequence with \(\xi_{-k-1}=\xi_k\), filling the unused reflected pairs with zero. Start at \(T_0=0\) and set \(T_{k+1}=T_k-\xi_k\) for \(k\ge0\), reflecting to negative indices. Use these values on \(I-I\). Both endpoints of every active edge belong to \(I-I\), so (1) gives the requested decrement. A small positive multiple \(\delta h\) fits the cell bounds. The original aligned maxima then decrease by \(\delta^2 R_h(k)\) and the plateau averages by \(\delta^2 \xi_k\), exactly.

This settles all integrated stress inequalities simultaneously, including dependent rows and consecutive active edges. The theorem controls the average on each plateau. Strict decrease at every translation, which would lower the peak of the overlap, still requires pointwise control on those intervals.

For example, the five-way construction on \(f=(0,2,2,3,2,0)/3\) lowers all five active integer lags and each of its three active plateau averages. With \(\delta=10^{-4}\) the three average decrements are exactly \(10^{-8}\), while the full peak of this particular refinement rises. The source profile has a different known refinement that lowers the full peak. [Rational check](check_plateau_averages.py) · [Output](../verification/overlap-averages.json) · [Existing peak decrease](../../../papers/editions/overlap-refinement/overlap-refinement.tex)
