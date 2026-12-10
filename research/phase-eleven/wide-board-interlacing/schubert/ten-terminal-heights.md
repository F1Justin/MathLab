# Two weighted Schubert columns in the top ten heights

**Theorem.** At every rank \(n\ge3\), all boards \(1^p,2^q,H,K\) with both \(H,K\) in \([n-10,n-1]\), \(1\le H\le K\), and independent finite nonnegative column weights have \(n\) simple negative \(Z\)-zeros. The statement covers all fifty-five ordered pairs of positive deficits \(n-H\ge n-K\) at ranks admitting those pairs.

For \(n\le81\), the [previous all-rank theorem for \(K\le80\)](../../quartic-colouring/schubert/double-through-80.md) applies. For \(n\ge81\) and deficits at most three, use the [original terminal pairs theorem](../../../phase-nine/schubert/two-flag-theorem.md). For the other forty-nine pairs, the same cut formulas reduce the four mixed groups to rational polynomial quotients in \(n\) and \(d=n(n+3)(1-r^2)\) at each positive Jacobi node \(r\). Single-column signs are already available for all heights.

Write \(\Lambda=n(n+3)\). By the spectral estimate of the original theorem it suffices to check \(d\in[13,15]\) or \(d\in[30,\Lambda)\). Shift \(n\) to \(81+m\). Every denominator has nonnegative coefficients in \(m,d\), and its value at \(m=0,d=1\) is positive. For a polynomial numerator \(P\) of \(d\)-degree \(D\), the exact chart for an interval with endpoints \(\ell,h\) is
\[
                     (1+t)^D P(81+m,(\ell+ht)/(1+t)).
\]
The denominator is positive throughout the spectral intervals. The first pass verifies positive numerator coefficients on both broad charts for 42 pairs. The other seven pairs have their empty-mask polynomial certified on the refined charts
\[
        [30,\Lambda/4],\quad [\Lambda/4,\Lambda/2],\quad
        [\Lambda/2,3\Lambda/4],\quad[3\Lambda/4,\Lambda).
\]
On each of those charts every coefficient is nonnegative and the constant term in \(m,t\) is positive, which suffices for strict positivity on the chart including its lower endpoint. At \((n-H,n-K)=(10,10)\), the first two decorated groups use upper charts with internal points \(48,96,224\), and the last uses \(60,120\). All positive-node groups also pass the \([13,15]\) chart. [Broad checker](check_terminal_pairs.py) · [Refined checker](check_residual_terminal_pairs.py) · [Broad run](../verification/terminal-pairs-10.log) · [Refined run](../verification/terminal-pairs-refined.log)

Each of the 196 new mixed-group quotients therefore has its strict outward sign at every positive Jacobi node. Combined with the inherited single and short groups, the ordinary parity and endpoint count gives \(n\) simple negative roots, including the zero-weight cases.
