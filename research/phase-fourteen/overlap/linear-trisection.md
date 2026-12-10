# A linear trisection test for several active overlap plateaus

Use the cells, free index set \(I\), active integer lags \(S\), plateau edges \(E\), and linear variation rows \(D_k,W_k\) of the [minimum-overlap refinement problem](../../../papers/editions/overlap-refinement/overlap-refinement.tex). Choose a set \(A\subseteq I\) with \((A-A)\cap S=\varnothing\), a vector \(a\) supported on \(A\), and a vector \(b\) supported on \(I\). Define
\[
             Z_d=\sum_{i-j=d}(a_i b_j-b_i a_j).
\]

**Theorem.** A strict mean-preserving trisection exists at arbitrarily small amplitude if the following inequalities hold.

1. \(\sum_i b_i b_{i-k}>0\) for all \(k\in S\), and \(D_k a\le0\) for all \(k\in E\).
2. Write \(F=\{k\in E:D_k a=0\}\). Then \(W_k b=0\) on \(F\).
3. For every pair of nonnegative vectors \(\lambda,\mu\) on \(F\), jointly nonzero, satisfying \((\lambda+\mu)D_F=0\) and \((\lambda-\mu)W_F=0\), one has
\[
 \sum_{k\in F}\bigl[\lambda_k(2 Z_k+Z_{k+1})-\mu_k(Z_k+2 Z_{k+1})\bigr]>0.
\]

For fixed \(b,A,F\), the test on \(a\) is linear. In the third condition it suffices to normalize the two stresses to total mass one and test the vertices of that polytope. If \(W_F\) has independent rows, the condition follows from \(Z_k>Z_{k+1}\) for every \(k\in F\). When an active row has \(D_k=0\), any successfully certified trisection has the smallest possible equal subdivision factor, by the [bisection obstruction](../../phase-eleven/overlap/plateau-dual.md).

## Proof

On thirds of each cell use the waveform \(p=(1,0,-1)\) with symmetric primitive and \(q=(1,-2,1)\) with antisymmetric primitive. Take \(h_i=T a_i p+b_i q\), where \(T>0\) is large and fixed. At each active integer the \(a\)-part has zero autocorrelation by the condition on \(A-A\), and the cross-term vanishes because \(\langle p,q\rangle=0\). The \(b\)-part gives strict quadratic decrease there. At each interior plateau knot the first variation is \(T(D_k a)\int_0^{s}p+(W_k b)\int_0^{s}q\), with \(s=1/3\) or \(2/3\). It is strictly negative outside \(F\) for sufficiently large \(T\), and zero on \(F\).

At \(s=1/3,2/3\) the within-cell correlations \(B(s)=\int_s^1 p(u)q(u-s)\,du\) are \(2/3,-1/3\) respectively. Interchanging \(p,q\) negates them by reflection. On a plateau the cross contribution is \(T[Z_k B(s)-Z_{k+1}B(1-s)]\). The \(T^2\) part vanishes because both endpoint differences are in \(S\), and \(q\)-only terms are bounded independently of \(T\). Thus the stress combination of the two reflected knot autocorrelations has leading coefficient \(1/3\) times the quantity in condition 3. If the normalized stress polytope is nonempty, that leading coefficient has strictly positive minimum there. Take \(T\) large enough to make every actual stress combination positive. The [two-knot second-order criterion](../../phase-eleven/overlap/plateau-dual.md) then supplies a correction \(f+\delta h+\delta^2 w\) on the same thirds, with full peak decrease. If the two individual cross coefficients already have positive signs on every hard edge, the direction alone suffices for large \(T\).

## An exact two-plateau refinement

Take \(f=(2,2,4,2,0,4,2,0,2,2)/4\), using cell indices \(0,\ldots,9\). The active lags are \(-2,-1,1,2\). Let \(a=e_1-e_8\), and let \(b_i=1\) on \(I=\{0,1,3,6,8,9\}\), zero elsewhere. The two plateau rows satisfy \(D_k a=W_k b=0\), and their pairs \((Z_k,Z_{k+1})\) are both \((2,-2)\). Thus the cross part reinforces decrease at both interior knots of each plateau. With \(T=10\) and \(\delta=1/1000\), direct integer evaluation at all thirds gives
\[
                  \max C_f=\frac{7500000}{3000000},\qquad
                  \max C_{f+\delta h}=\frac{7499988}{3000000}.
\]
These are in unit-cell coordinates. After rescaling to the interval of length two, the peak decreases from \(1/2\) to \(624999/1250000\). The exact heights and active-knot values are in the [integer witness](../verification/two-plateau-trisection.json).

The linear test is sufficient for pointwise descent on any number of plateaus. It leaves open whether the free-pair criterion alone suffices.
