# Quadratic horizontal extension suffices for Schubert row interlacing

**Theorem.** There is an absolute constant \(C\) such that the following holds in every rank \(n\ge2\). Take an arbitrary positive partition of rank \(n\) and any extension by one admissible positive part. Add \(q\ge Cn^2\) to every part of both partitions. Their two \(Z\)-polynomials have simple negative roots and strictly interlace. Original columns may have arbitrary finite nonnegative weights, inherited on columns shared by the two boards. The \(q\) added full-height columns have unit weight. The row difference \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\) strictly interlaces the old row.

The previous [uniform horizontal-extension theorem](../../phase-eleven/schubert/wide-row-interlacing.md) gave a computable rank-dependent width with no polynomial bound. The new degree-two bound uses the exact decomposition by actual returns to zero in a Motzkin excursion. This makes the error at limiting interior roots proportional to the angular separation of the two rank spectra, including the outermost interior roots.

## The polynomial of a nearly full placement

At rank \(m\), write \(x=(1+t)/(1-t)\), \(u=\sqrt{1-x^2}\), \(y=-u^2/4\), and use the Jacobi polynomials \(A_j=P_j^{(1,1)}/(j+1)\) of the Motzkin–rook model. Put \(h=m-1\). Let \(W_m\) be the total weight of placements occupying all \(h\) rows, and let \(R_d W_m\) be the weight of placements missing exactly \(d\) rows. In the column order put the new full-height columns last. For each fixed admissible selection of \(t_0\) original columns, the number of full completions is \(\binom q{h-t_0}\). Indeed those original columns can be inserted into the first \(t_0\) rows by moving their indices down, which respects each height. The number of completions missing \(d\) rows is at most \(\binom hd\binom q{h-t_0-d}\), since selecting the rows and the extra columns fixes their increasing matching. After summing with the original-column product weights this gives
\[
                  W_m\ge\binom qh,\qquad
                  R_d\le\binom hd \left(\frac{h}{q-h+1}\right)^d .
 \tag{1}
\]

For a placement missing the set \(U\) of row indices, its excursion must have positive height at every index outside \(U\). Partition its paths by their exact set \(J\subset U\) of interior return times to zero. On each resulting gap of length \(\ell\), the generating polynomial for a primitive part is
\[
                         B_1=x,\qquad B_\ell=y A_{\ell-2}\quad(\ell\ge2).
\]
For \(\ell\ge2\) the first step is up and the last down, and subtracting one from the intervening heights leaves an ordinary excursion. Thus the polynomial of this placement is \(\sum_{J\subset U}\prod B_\ell\), with gap lengths given by \(\{0\}\cup J\cup\{m\}\). The full placement contributes just \(yA_{m-2}\). There is exactly one all-horizontal term in the complete sum, namely \(x^m\) from the empty placement.

Write \(F_m\) for the actual complete normalized polynomial \(Z_m(t)/(1-t)^m\). For \(0\le x<1\), the return decomposition gives
\[
       \frac{F_m}{W_m y}=(1+b_m(x))A_{m-2}+E_m(x)+\frac{x^m}{W_m y},
       \qquad b_m(x)\ge0,                                                \tag{2}
\]
and for \(q\ge C_0m^2\) the error satisfies
\[
                         |E_m(x)|\le C_1\frac{m^2}{q}\,u(m u)^{-3/2}.
 \tag{3}
\]
To prove it, separate terms with exactly one gap of length at least two. If \(s\) other gaps are all of length one, the quotient by \(y\) is \(x^s A_{m-s-2}\), with \(s\le d\). Add \(x^s A_{m-2}\) to the first term of (2) and bound the difference by telescoping
\[
           A_{i-1}-A_i=(x-1)A_i+u d_i,\qquad d_i=uA_i'/i .
\]
For \(i\ge1\), the bound \(|A_i|+|d_i|\ll ((i+3/2)u)^{-3/2}\) follows from the [Jacobi vector estimate](../../phase-ten/schubert/one-tenth-adjacent-activity.md#the-norm-of-a-jacobi-row-and-its-derivative), with the explicit rank-one polynomial included. Since \(m-d\ge m/(d+1)\) and \(1-x\le u\), the difference is \(O(d(d+1)^{3/2}u(m u)^{-3/2})\).

For terms with at least two gaps of length at least two, the longest gap has length at least \(m/(d+1)\) and is at least two. Use the scalar bound on its \(A_{\ell-2}\), use \(|A_i|,|x|\le1\) on all other factors, and retain one power of \(|y|\) in the quotient. The bound is \(O((d+1)^{3/2}u^2(m u)^{-3/2})\), including \(\ell=2\). There are at most \(2^d\) return sets. Thus the total absolute bound in units of \(u(m u)^{-3/2}\) is \(O(\sum_{d\ge1}2^d(d+1)^{5/2}R_d)\). For \(d\ge1\), \(2^d(d+1)^{5/2}\le12^d\), and (1) bounds this sum by \((1+12h/(q-h+1))^h-1=O(m^2/q)\). This proves (2)–(3). Parity reflects these estimates to the other half of the real interval.

## Uniform interlacing at the interior zeros

For consecutive degrees \(j,j+1\), put \(m=j+2\) and \(g_i(\theta)=A_i(\cos\theta)\) on \((0,\pi)\). At any zero \(\theta_0\) of either \(g_i\), the [Jacobi energy bounds](../../phase-ten/schubert/one-tenth-adjacent-activity.md#excluding-the-outside-interval) for the empty board give \(u_0=\sin\theta_0\gg1/m\) and \(|d_i|\gg(m u_0)^{-3/2}\), since \(A_i=0\) there. Degrees one and two also follow directly from their formulas. The forward and backward rank identities give absolute value at least \(c\,u_0(m u_0)^{-3/2}\) for the other row at this zero. Explicitly, \(A_{j+1}=-u j d_j/(j+3)\) at an \(A_j\)-zero and \(A_j=u d_{j+1}\) at an \(A_{j+1}\)-zero.

On an interval of radius \(\eta/m\) around such a zero, with sufficiently small fixed \(\eta>0\), \(\sin\theta\) is comparable to \(u_0\). The vector bound above gives \(|g_i'|\ll m(m u_0)^{-3/2}\) for both rows, and the Jacobi differential equation \(g_i''+3\cot\theta\,g_i'+i(i+3)g_i=0\) gives \(|g_i''|\ll m^2(m u_0)^{-3/2}\). The lower bound for the other row at \(\theta_0\) and the derivative bound separate zeros of different degrees by at least \(c' u_0/m\) from this node. The same bound holds with the other node as origin, and distances exceeding \(\eta/m\) already satisfy it after reducing \(c'\).

Around each zero of each row choose an angular interval of half-width \(\eta_1 u_0/m\), for one sufficiently small absolute \(\eta_1>0\). The intervals are disjoint and occur in the ordinary Jacobi interlacing order. The derivative at the center has absolute value \(\gg m(m u_0)^{-3/2}\), so the second derivative bound gives opposite signs and the lower bound \(c''u_0(m u_0)^{-3/2}\) for \(|g_i|\) at both test ends. The terms \(b_m A_{m-2}\) in (2) only reinforce those signs. Since \(q\ge C m^2\), (3) is smaller than the lower bound when \(C\) is large enough. For the all-horizontal term, the ratio of \(4/(W_m u^2)\) to \(u(m u)^{-3/2}\) is \(4m^{3/2}/(W_m u^{3/2})\ll m^3/W_m\) at these ends. This is uniformly small by (1), since \(W_m\ge\binom q2\) for \(m\ge3\) and \(q\ge C m^2\). The larger rank \(n+1\) only changes the universal constant in the required bound \(q\ge C n^2\). Thus each old and new interior test interval contains a root of its actual normalized row with the prescribed relative order.

## The two outer roots

On \(1-c_2/m^2\le x\le1\), with a fixed small \(c_2>0\), \(|A_{m-2}'|\ll m^2\) by the Jacobi endpoint derivative bound, or by Markov from \(\|A_{m-2}\|_\infty\le1\). Thus \(A_{m-2}\ge3/4\) there. In every nonhorizontal term of the return decomposition, division by \(y\) has modulus at most one. The difference in the bracket of
\[
                  \frac{F_m(x)}{W_m}=\frac{x^m}{W_m}+y\,D_m(x)
\]
from \(A_{m-2}(x)\) is bounded by \(\sum_{d\ge1}2^d R_d=O(m^2/q)\) on the entire interval. Hence \(1/2\le D_m(x)\le2\), and \(x^m\ge1/2\). For large \(C\), (1) gives opposite signs at \(x=1-c_2/m^2\) and \(1\). Choose \(c_2\) small enough to keep the interval disjoint from the interior tests. Each remaining root \(r_m\) there satisfies
\[
                            \frac{1}{2W_m}\le1-r_m\le\frac{8}{W_m}.
\]
For \(m=2\) the same argument uses \(A_0=1\) and \(W_2\ge q\), with no interior test. Parity gives the opposite outer interval. The \(m\) disjoint sign intervals exhaust the degree in each rank, so all roots are simple.

For adjacent ranks the same original-column selection is still admissible in the larger board, and its relative full-completion count is \(\binom q{n-t_0}/\binom q{n-1-t_0}\ge(q-n+1)/n\). Therefore \(W_{n+1}/W_n\ge(q-n+1)/n>16\) for the same sufficiently large \(C\). The new exterior root is farther out than the old one at each end. The increasing change of variable maps \((-1,1)\) to the negative physical axis and preserves interlacing. The constant and leading coefficients of both \(Z\)'s are one. Evaluating the row difference at consecutive old zeros gives opposite signs because its value there is \(Z_{n+1}(t)/t\), and its degree is at most \(n-1\). This proves its strict interlacing as well.
