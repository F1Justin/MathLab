# Adjacent Schubert ranks with an unrestricted new last row

Let the old rank be \(N\), with an arbitrary board supported on times \(1,\ldots,N-1\), arbitrary nonnegative cell weights and total old activity \(T\le1/12\). At rank \(N+1\) keep these old cells and append any admissible last row at time \(N\). Its number of cells and their finite nonnegative weights are unrestricted. The two consecutive polynomials have simple negative zeros and the old row strictly interlaces the new one. In particular the new row may raise the total activity beyond one. A new cell may exclude old rook placements because of the ordering or because it shares a column.

Write \(F_N\) for the normalized old row and \(F_{N+1}^0\) for the row with an empty appended last time. These two already strictly interlace by the [one-tenth theorem](one-tenth-adjacent-activity.md). At any zero of \(F_N\), the sign of \(F_{N+1}^0\) is opposite to \(d_N=u A_N'/N\). Indeed at the largest old zero the former is negative, between the two highest new zeros, and the latter is positive by the ordinary Jacobi critical-point interlacer. Both signs alternate through the remaining old zeros. Only the additional terms from cells in the new row need checking.

Assume first \(N\ge2\), and use the norms and energy bounds in the one-tenth proof. Every zero of \(F_N\) satisfies \(z_N=(N+3/2)u>7/3\) and \(\|v_N\|>z_N^{-3/2}\). Its outside-root argument applied to this single row also works at \(N=2\), since \(3N+9/4>(7/3)^2\). For \(S(T)=\sum_{h\ge1}(h+1)^{3/2}T^h/h!\) one has \(S(1/12)<.255\). Keep the first three terms, then bound the rest by \((3/12)^4/[24(1-3/60)]\) as in the previous proof. At an old zero the scalar inclusion–exclusion formula and the largest-gap scalar bound \(|A_m|\le2 z_m^{-3/2}\) therefore give
\[
     |A_N|\le 2S(T)z_N^{-3/2}<.51\|v_N\|,
             \qquad |d_N|=\sqrt{\|v_N\|^2-A_N^2}>.86\|v_N\|.        \tag{1}
\]

Fix a new cell \(e\). Conditional on including \(e\), the permitted configurations on the old cells form a nonempty downwards-closed family. Retain their old product weights and normalize them to a probability law. Deleting subsets again gives \(\mathbb E\binom{|J|}{h}\le T^h/h!\) for the old occupied times \(J\), regardless of which columns are excluded by \(e\). For a fixed \(J\) the path polynomial additionally constrained at time \(N\) is exactly \(F_{N+1,J}-x F_{N,J}\), by subtracting the paths at zero at that time. In the inclusion–exclusion expansion for this difference, the final gap \(m=N-i_h\) in the old row is replaced by
\[
 A_{m+1}-xA_m=-u\frac{m}{m+3}d_m,\qquad m\ge1.
\]
This is the forward Jacobi rank step. The term of the empty cut subset is \(-u[N/(N+3)]d_N\), for each old placement.

Divide all terms by the common negative factor \(-uN/(N+3)\). For any nonempty subset \(I\) its final factor is now \(d_m[m/(m+3)]/[N/(N+3)]\). The ratio is at most one. If a largest gap is among the earlier scalar factors, that product has modulus at most \(2(h+1)^{3/2}z_N^{-3/2}\). If it is the final gap, use the bound \(\|v_m\|\le(16/5)z_m^{-3/2}\) when \(m\ge2\). At \(m=1\) the ratio is at most \(5/8\) because \(N\ge2\), and \(|d_1|\le1, z_1\le5/2\) give the same bound on this scaled factor. Thus the sum of all remaining terms after normalization by \(-uN/(N+3)\) has absolute value at most
\[
           (16/5)S(T) z_N^{-3/2}<.816\|v_N\|<|d_N|.
\]
The contribution for \(e\) therefore has sign \(-\operatorname{sgn}d_N\) at every old zero. Each actual coefficient, before the conditional probability normalization, also has the nonnegative factor \(w_e\) times the total compatible old weight. Two cells of the same last row can never be occupied together. Consequently summing all these contributions preserves the sign of the empty-last-row polynomial at every old zero, with its original positive coefficient. At \(x=\pm1\) all new selected-cell contributions vanish and the empty placement gives the ordinary endpoint signs. The two outer intervals and every gap between successive old roots therefore each contain a new root. They exhaust the degree, proving strict interlacing and simplicity. For \(N=1\), the old row is \(x\) and at zero both \(A_2\) and \(A_2-x^2\) equal \(-1/4\); the same conclusion follows directly.
