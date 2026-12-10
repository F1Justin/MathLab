# The sharp equal mesh for moment-preserving overlap descent

Use unit cells and the [Erdős overlap refinement notation](../../../papers/editions/overlap-refinement/overlap-refinement.tex). Let \(I\) be the free indices, \(S\) the maximizing integer lags, and \(E=\{k:k,k+1\in S\}\) the active plateaus. Fix an integer \(d\ge1\). In each original cell require preservation of the moments of orders \(0,1,\ldots,d\), with the variable measured from that cell's left endpoint.

**Theorem.** A feasible equal-mesh refinement can strictly lower every active integer value and the average over every active plateau if and only if \(S\subset I-I\). When this condition holds, the smallest possible equal subdivision factor is
\[
 \begin{cases}
 d+2,&E=\varnothing,\\
 d+3,&E\ne\varnothing .
 \end{cases}
\]
The refinements at these factors can be taken arbitrarily close to the input in uniform norm. In particular four equal subcells are sufficient and necessary if one preserves the mean and first moment in every cell and there is at least one active plateau. This strengthens the size-dependent mesh bound for [simultaneous descent of plateau averages](../../phase-thirteen/overlap/all-plateau-averages.md) while imposing the moment conditions cell by cell.

## Exact changes at integers and on whole cells of lags

Write the refinement as \(f+h\) and denote the waveform in cell \(i\) by \(h_i\). It vanishes outside \(I\), since a cell of mean zero or one has no feasible change. At integer \(k\) the change in overlap is \(-\sum_i\langle h_i,h_{i-k}\rangle\), so missing a free pair at an active integer precludes strict descent. Since \(d\ge1\), the integrated primitive \(\int_0^1\int_0^s h_i(u)\,du\,ds=\int_0^1(1-u)h_i(u)\,du\) vanishes. In the [exact variation formula](../../phase-eleven/overlap/plateau-dual.md), the linear term therefore has zero average on every unit interval of lags.

For waveforms \(p,q\) write
\[
 J(p,q)=\int_0^1 p(s)\int_0^s q(u)\,du\,ds,
 \qquad T_k=\sum_{i-j=k}J(h_i,h_j).
\]
On zero-mean waveforms \(J\) is skew by integration by parts, hence \(T_{-k}=-T_k\). The quadratic autocorrelation integrated over \([k,k+1]\) is \(T_k-T_{k+1}\). Indeed, after integrating the lag offset over \([0,1]\), a pair at difference \(k\) integrates its second waveform over \([0,s]\), and a pair at difference \(k+1\) over \([s,1]\). These terms give \(J\) and \(-J\), respectively. Thus the exact decrease of the overlap average on that interval is \(T_k-T_{k+1}\).

## Minimality of the mesh

On \(m\) equal subcells, the \(j\)-th moment is, up to a nonzero factor, the inner product of the height vector with \(((a+1)^{j+1}-a^{j+1})_{a=0}^{m-1}\). These polynomials in \(a\) have degrees \(j\) and nonzero leading coefficients. The subspace of allowable waveforms has dimension \(\max(0,m-d-1)\) by Vandermonde interpolation. For \(m\le d+1\) there is no change. At \(m=d+2\) it has dimension one, so \(J\) vanishes on every allowable pair. If there is a plateau, its average cannot change at that mesh. If there are none and \(S\subset I-I\), assigning a common nonzero allowable waveform to every free cell gives positive autocorrelation at each active integer. Scaling it to fit the free cells proves sufficiency at \(m=d+2\) in this case.

## Two waveforms suffice at every active plateau

At \(m=d+3\) put \(r=d+1\) and take \(p_a=(-1)^a\binom{r}{a}\) for \(0\le a\le r\), with the last height zero. Let \(q_a=p_{a-1}\), padding out of range by zero. Both annihilate every polynomial of degree below \(r\) by the finite difference identity, so all required moments vanish. Direct summation gives
\[
 m^2J(p,q)=\binom{2r-1}{r+1}-\frac12\binom{2r}{r+1}
          =-\frac{1}{2r}\binom{2r}{r+1} .
\]
To obtain the sum, use \(\sum_{b<i}q_b=(-1)^{i-2}\binom{r-1}{i-2}\) for \(2\le i\le r\) and zero for \(i=0,1\), then add the diagonal half-cell term \(p_iq_i/2\). The two sums are Vandermonde convolutions. In particular rescaling \(q\) makes \(J(p,q)=1\).

Fix an integer \(A>|I|\). For \(i\in I\) use the waveform
\[
 h_i=T A^{-i}p+T^{-1} A^i q
\]
with \(T>0\). Its skew pairings satisfy \(J(h_i,h_j)=A^{j-i}-A^{i-j}\). For a positive difference \(k\), write \(N_k=|\{(i,j)\in I^2:i-j=k\}|\). Then \(T_k=-N_k(A^k-A^{-k})\). Whenever \(k,k+1\in I-I\) with \(k\ge1\), the magnitude grows strictly because \(N_{k+1}\ge1\), \(N_k\le |I|\), and \(A^{k+1}-A^{-k-1}>A(A^k-A^{-k})\). The comparison at zero follows from \(T_0=0\); the negative comparisons follow by skew symmetry. Hence \(T_k-T_{k+1}>0\) on every active plateau.

For sufficiently large fixed \(T\), every \(\langle h_i,h_j\rangle\) with \(i,j\in I\) is positive. Its leading term in \(T\) is \(T^2 A^{-i-j}\|p\|^2\). Thus all active integers decrease too. Multiply the entire direction by a sufficiently small positive scalar to make it feasible. Each of the strict decreases just computed scales exactly by the square of that scalar. The conclusion applies to the average on each plateau. The maximum over individual translations may still rise. [Rational replay on three active plateaus](check_moment_mesh.py)
