# Two weighted Schubert columns in the top eleven heights

**Theorem.** For every rank \(n\), every board \(1^p,2^q,H,K\) with \(1\le H\le K<n\) and \(n-H\le11\) has \(n\) simple negative \(Z\)-zeros for independent finite nonnegative column weights. This covers the 66 ordered pairs of positive deficits \(n-H\ge n-K\) at every rank admitting the pair.

For \(n\le81\), the [theorem for second height at most 80](../../quartic-colouring/schubert/double-through-80.md) applies. For deficits \(n-H\le10\), use the [previous terminal-height theorem](../../wide-board-interlacing/schubert/ten-terminal-heights.md). The new cases have \(a=n-H=11\) and \(b=n-K\in\{1,\ldots,11\}\).

At each positive Jacobi node \(r\), the four mixed contributions divide by the oriented Jacobi sign to give rational functions of \(n\) and \(d=n(n+3)(1-r^2)\). Their numerators and denominators are given by the cut formulas of the [two-flag theorem](../../../phase-nine/schubert/two-flag-theorem.md). The same theorem places \(d\) in \([13,15]\) or \([30,\Lambda)\), where \(\Lambda=n(n+3)\).

For each of the 44 new rational functions, take \(n=81+m\). The denominator has nonnegative coefficients in \(m,d\) and is positive at \(m=0,d=1\). For a numerator \(P\) of \(d\)-degree \(D\), expand
\[
 (1+t)^D P\bigl(81+m,(\ell+ht)/(1+t)\bigr).
\]
The coefficients in \(m,t\) are all nonnegative, with positive constant term, on the following charts. The \([13,15]\) chart passes in every case. The table lists the interior breakpoints on \([30,\Lambda)\), with a dash indicating one chart for the entire range.

| Smaller deficit \(b\) | Empty mask | First mask | Second mask | Both masks |
| --- | --- | --- | --- | --- |
| \(1,\ldots,8\) | — | — | — | — |
| \(9\) | \(48,96,224\) | — | — | — |
| \(10\) | \(\Lambda/4,\Lambda/2,3\Lambda/4\) | \(48,96,224\) | \(48,96,224\) | \(60,120\) |
| \(11\) | \(\Lambda/4,\Lambda/2,3\Lambda/4\) | \(\Lambda/4,\Lambda/2,3\Lambda/4\) | \(40,64,100,156,256,512\) | \(48,96,224\) |

The check applies `symbolic` to `[(11,b) for b in range(1,12)]` and `assess` at rank floor 81 to each of the four quotients. Every positive-node quotient has the strict outward sign. Together with the single-column and short-column signs and the inherited parity and endpoint count, this gives \(n\) simple negative roots, including zero-weight cases. [Cut formulas](../../wide-board-interlacing/schubert/check_terminal_pairs.py) · [Exact chart routine](../../wide-board-interlacing/schubert/check_residual_terminal_pairs.py) · [Run receipt](../verification/schubert-terminal-11.log)
