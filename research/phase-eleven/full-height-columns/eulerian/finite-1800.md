# Eulerian matrix square through row 1800

**Result.** Rows \(1\le n\le1800\) of the ordinary Eulerian matrix square have one simple zero at zero and \(n-1\) simple negative zeros. After removing the factor \(x\), every consecutive pair within this range strictly interlaces.

The new run starts at row 1500 and checks the first new adjacent pair \((1500,1501)\), joining the [certificate through row 1500](../../row-cones-and-runner-thresholds/eulerian/finite-1500.md). It constructs the square itself in blocks of 48 target rows. Let \(B_j(x)=A_j(x)/x\) be the ordinary Eulerian row without its initial factor \(x\). If \(A(n,j)=E(n,j-1)\), the constructed polynomial at target rank \(n\) is
\[
                         H_n(x)/x=\sum_{j=1}^n A(n,j)B_j(x).
\]
The block stores the exact Eulerian weights of its target ranks. It streams one \(B_j\) at a time from the integer insertion recurrence and adds its contribution to all target rows \(n\ge j\). The block ends before coefficients at still larger target ranks are stored. The root check uses the existing [Graeffe and separated log-modulus certificate](../../../priority-frontier/eulerian/finite_graeffe_interlacing.md). The neighboring enclosed root moduli are retained across the block boundary.

The [streaming checker](stream_square_rows.py) also completed rows 1 to 48 with block width 11 before the new large-rank segment. The [Kanako replay](../verification/schubert-eulerian-replay.log) completed the large segment and all adjacent comparisons under one CPU, 2 GiB memory, and zero swap. The combined Schubert and Eulerian job recorded 303,861,760 bytes of peak memory.

The contiguous certificate ends at 1800. The separate [large-rank theorem](../../../harvest/2026-12-09/eulerian/eulerian-audit.md) starts at \(\log n\ge1200\), so the all-order gap between these two arguments remains.
