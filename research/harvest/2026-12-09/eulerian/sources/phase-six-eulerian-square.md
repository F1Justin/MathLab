# The transition annulus for the ordinary Eulerian matrix square

Use \(A_j(x)=\sum_{\pi\in S_j}x^{1+\operatorname{des}(\pi)}\) and let \(E(n,k)\) be the Eulerian numbers. The ordinary matrix-square row is
\[
 H_n(x)=\sum_{j=1}^nE(n,j-1)A_j(x).
\]
The Narayana transformation paper asks in Section 4 whether every row is real-rooted and reports a check in the first 30 rows. MathLab aims for simple negative nonzero roots and a simple zero at \(0\). Alexandersson's later paper concerns other Eulerian-type families. Its list of real-rooted families does not supply a theorem for this composition. [Original ordinary-square question, §4](https://arxiv.org/html/2607.01572v1#S4) · [Alexandersson, v2](https://arxiv.org/abs/2609.07325v2)

The earlier MathLab work obtains eventual real-rootedness, a global explicit threshold \(\log n\ge2{,}000{,}000\), and all-degree real-rootedness of zeros in the unit disk. Its Graeffe certificate covers every row and adjacent-row comparison through degree \(1040\). The Phase 6 replay reproduced this range with Python-FLINT 0.9.0. [Global threshold](evidence/explicit_eventual_cutoff.md) · [Unit-disk argument](evidence/all_rows_unit_disk.md) · [Finite Graeffe certificate](evidence/finite_graeffe_interlacing.md)

The phase-five proof treats every zero in the annulus
\[
 \sqrt n/51\le\log|x|\le100\sqrt n
\]
for \(\log n\ge1200\), showing those zeros are simple and negative. It starts from the exact reciprocal identity
\[
 x^n H_n(1/x)=
 \sum_{A,B\ge1,\ A+B\le n+1}E(n,A-1)E(n-A+1,B-1)x^{A+B-2}.
\]
Centering the two power-model factors about their integer modes \((P,Q)\) gives two scalar alternating sums \(U,V\) and a mixed factor \((1+j/Q)^{-i}\) at offsets \((i,j)\). The key relative approximation is \(UV-U'V'/Q\). The independent audit proves, under its stated mode and parameter hypotheses and for \(|\Re y|\le2\cdot10^{-6}\), that
\[
 |F(y)-U(y)V(y)+U'(y)V'(y)/Q|
 \le(e^{70}+1)S_U(\Im y)S_V(\Im y)/Q^2,
\]
where \(S_U,S_V\) are the scalar envelopes in the audit. Expanding the mixed factor to 255th degree separates derivative moments at the relative scale. The remaining long tails can be bounded absolutely. At nearby scalar zeros the signed first-order correction is negative between them, producing two real crossings. Independent Rouché counts exclude extra zeros and give simplicity.

A second increment in the same derivation isolates the largest \(2k+2\) nonzero roots by modulus for \(n\ge(k+2)^2\log(10^4(k+2)^5)\), with real negative roots and the adjacent-row comparisons restricted to those ranks. The four reciprocal terms around a double-mode crossover give a quadratic with distinct roots. Combining \(k\le5\) with the finite certificate covers the largest twelve nonzero roots, or all of them when fewer, at every positive degree.

The archived attempt at a global \(\log n\ge1200\) proof ends during the collision argument for the replacement exterior estimate. Its heading is a proposed cutoff and the full proof remains incomplete in the saved response. In particular the phase-five relative audit concerns the transition comparison. A separate global proof must complete the replacement disk and exterior estimates and check the overlaps, or give an exact effective reduction of the prior endpoints at the lower start. The finite-to-global gap persists even if this new cutoff is eventually confirmed.

The result is best retained as a technical note for people working on Eulerian matrix powers and asymptotic zero counts. An all-row certificate or a complete endpoint match would make a clearer standalone publication. For reproduction, use the [Graeffe checker](evidence/check_graeffe_rows.py) for finite claims and the separate scalar Poisson estimates for the transition bounds. The full annular proof has no Lean formalization in this workspace.
