# Independent review of all selection counts at fixed terminal deficit

Reviewed the [terminal-deficit theorem](../schubert/equal-terminal-all-counts.md) with the estimates from the [single terminal row review](one-terminal-row-review.md). It proves a common rank threshold for every selection count and every weighting once the single common deficit \(d\) is fixed.

The exact generating identity follows by putting \(q=(1+w)^{-1}\) in the terminal-return formula before restoring the capacity. Each shifted rank contributes the required factor \(w(1+w)^{\ell-1-d}\). At square-root and larger counts the finitely many shifts preserve the geometric, sampling and reverse error orders. The real part of the new empty multiplier is bounded from below using \(X S_d^*<4\) with a strict, fixed-\(d\) upper gap: the telescoped beta-binomial mass \(b_0<4\) already has such a gap. The two short multipliers' new transverse terms are \(O_d(\tau b^3)\). The fixed-degree endpoint and its first \(q\)-derivative have the required vanishing orders for the shifted raw second mask.

For paired shifts, put \(R(p)=(N_s-p)(B_s-1)/[N_s(B_s+p-1)]\). The elementary coefficient identity is
\[
 \frac{R(p)}{p+j+2}
  =\frac{\gamma_{s,j}}{p+j+2}
       -\frac{R(p)+(B_s-1)/N_s}{B_s-j-3}.
\]
It holds at arbitrary evaluation and yields (3) before the next shift. Following the first odd shift all newly introduced base terms have the restored parity \(n-i\). The fixed factor \(J_i\) cancels the possible inverse \(r\) in the true moment scalar and the odd products \(J_i V_v\) are divisible by \(r\) on the base terms. The smooth multipliers have \(O_{i,A}(1/n)\) first differences, or \(O_{i,A}(1/n^2)\) on the \(O(1/n)\) base coefficients. These are precisely the variations admitted by the previously checked residue concentration. For the dilute empty sum, the residue identity with \(n-i+2,t-1\) gives the extra factor \(L_{t-1}/L_t=O(t/n)\), including away from the shifted rank's own nodes.

After reflection, every deleted choice has one least selected row \(h\le d\). All remaining selected rows must be later, while earlier path positions may be positive without being selected. Partitioning by the last path zero at \(i<h\) gives the length constraint on the first arch and exactly the deleted coefficients \(y\sum_{i=0}^{j-2}A_i A_{j-2-i}=A_j-rA_{j-1}\). In (5) the exponent \(j-h-1\) includes a factor \(q=(1+w)^{-1}\) because only the positive-degree part of the empty return series remains at \(n>j\). Thus \((A_j-rA_{j-1})/y\) cancels the endpoint divisor in every shifted empty term. The resulting \(O_{A,d}(1+T(m-1))\) loses against the full empty lower bound when \(X\to0\). In the complementary regime the only shifted order-one terms have coefficient \(-4 S_d^*/X\); summing with \(16/X^2\) retains the same strict Fejér gap. These arguments cover both dilute regimes, with the inherited positive-density and bounded-count results covering the remaining sequences.
