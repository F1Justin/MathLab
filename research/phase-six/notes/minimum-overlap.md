# Mean-preserving refinement at active overlap plateaus

Let \(f_i\in[0,1]\) on the unit cells \(i+[0,1)\), \(0\le i<n\), with \(\sum_i f_i=n/2\). Put \(g_i=1-f_i\) on these cells and extend both profiles by zero. Define \(C(t)=\int f(x)g(x-t)\,dx\), \(M=\max C\), the free indices \(I=\{i:0<f_i<1\}\), the maximizing integer lags \(S=\{k:C(k)=M\}\), and \(E=\{k:k,k+1\in S\}\). Normalize to the interval of length two by multiplying overlap values by \(2/n\). A strict refinement lowers \(M\) and preserves every coarse cell mean.

For an active edge \(k\), define the rows on \(I\)
\[
 U_{ki}=g_{i-k-1}-g_{i-k},\quad V_{ki}=f_{i+k+1}-f_{i+k},\quad
 D_k=U_k+V_k,\quad W_k=U_k-V_k.
\]
Suppose \(E=\{k\}\); isolated maximizing lags may also occur. A strict refinement is possible exactly when \(S\subset I-I\). If \(D_k\ne0\), every equal subdivision factor \(m\ge2\) permits strict refinement. If \(D_k=0\), no bisection works at any amplitude, and every equal factor \(m\ge3\) works with arbitrarily small height changes. The least dyadic factor in this case is four.

For a within-cell mean-zero change \(h\) with primitive \(H_i(s)=\int_0^s h_i(u)\,du\), the variation at \(k+s\) is
\[
 U_kH(s)+V_kH(1-s)-R_h(k+s),\qquad R_h(t)=\int h(x)h(x-t)\,dx.
\]
At aligned lags only the quadratic term remains, so a free pair at each maximizing lag is necessary. For \(D_k\ne0\) use a common odd-under-reversal subcell waveform, with all cell amplitudes of the same sign. The sign can be chosen to give strict first-order descent inside the plateau. For \(D_k=0\) the midpoint of any bisection has \(R_h(k+1/2)=-[R_h(k)+R_h(k+1)]/2\), excluding descent. For \(m\ge3\) use the odd ramp and an even waveform supported at the subcell ends after subtracting its mean. They create a positive sum of the two reflected correlations. A second-order antisymmetric primitive then directs the decrease to both shifts. The proof treats feasibility by taking the amplitudes small after fixing the first-order direction.

For several active edges, every stress \(\lambda\ge0,\ \lambda D=0,\ \lambda\ne0\) imposes the pointwise necessary condition
\[
 \sum_{k\in E}\lambda_k\{R_h(k+s)+R_h(k+1-s)\}>0
 \quad(0\le s\le1).
\]
With zero first variation at the fine active knots and full row rank of \(W\), the same stress inequalities at fine offsets and \(R_h>0\) on \(S\) suffice for a second-order correction. The symmetric primitive is a strict linear inequality solve via separation, and the antisymmetric primitive is a linear equality solve using \(W\). This extends the earlier sufficient descent criterion \(D_k b<0\) for all active edges. It also excludes any cell-specific waveform that alternates sign block by block using a common even number of blocks, including arbitrary phases of a common integer-frequency sinusoid. [Phase-four plateau argument](evidence/plateau.md)

The worked trisection has normalized coarse maximum \(7/12\). The first-order direction alone raises the maximum to \(945043/1620000\); the correction gives \(18899999/32400000\) with unique maximizing fine lag \(10\). The [local rational replay](verify_examples.py) verifies all signed lags by direct convolution. Samar's archived 75,264-cell profile independently scores at \(0.380855635429999239938\ldots\) with one active coarse lag. The Phase 6 Python-FLINT replay checked the original and refined profiles at every knot. The existing bisection improves the Samar profile by about \(5.32\times10^{-21}\). It is an application of the isolated-maximum case and the single-edge theorem has a distinct structural contribution. The comparison is to the pinned Samar construction. A subsequent staggered-subcell report cited in the phase-five archive claims \(0.38085563542521737674\). Its source did not load during the Phase 6 literature check, so that value remains unverified here. [Samar certificate and pull request](https://github.com/teorth/optimizationproblems/pull/429) · [Tao's \(C_{1b}\) ledger](https://teorth.github.io/optimizationproblems/constants/1b.html) · [Archived exact replay](evidence/samar-refinement.log) · [Later staggered-subcell report](https://gocheckyourself.org/reports/gcy-p87-erdos36-upper-record-v1/) · [Trisection check](evidence/overlap-steering-example.json)

The local theory is a possible short note for researchers using certified step-profile optimization. The next proof is a genuine two-edge case \(E=\{k,k+1\}\), both \(D\) rows zero with independent \(W\) rows. On thirds the relevant paired decrease involves the difference of two adjacent skew correlations, so one large skew term at their common lag helps one edge and hurts the other. Solve the joint skew inequalities using admissible free pairs, or give an exact coarse profile where no arbitrarily small trisection improves. The proof remains symbolic with exact finite examples.
