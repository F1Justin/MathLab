# Subsquare-root deficits in the second column preserve the sharp onset

Let \(H=o(n)\) and \(K=n-1-d\) with \(0\le d=o(\sqrt n)\). Give the first column arbitrary nonnegative cell weights on \(1\le i\le H\), and the second a constant weight \(b\ge0\); there are no other columns. At all sufficiently large ranks along these sequences, strict ordinary critical-point interlacing for **every** choice of the two columns' weights is decided at the single largest ordinary critical point. More precisely this is a pointwise criterion in the weights, including arbitrarily large finite values at that rank. The strong-column first moment at the onset of a possible failure has the same two-term expansion as when \(d=0\).

Write \(S_i=1-A_i A_{n-i}/A_n,\ T_i\) for the full terminal mixed row of the [terminal-column theorem](terminal-column-critical-envelope.md), \(C=n(n+1)/(n+4)\), and \(R_i=A_{n-i}/A_n\), all evaluated at an ordinary critical point. Deleting the \(d\) last rows of the second column gives exactly
\[
 B=C-\sum_{l=1}^d S_l,\qquad
 U_i=T_i-\sum_{l=1}^d \{S_i+(A_iR_{i+l}-R_l)A_l\}.                  \tag{1}
\]
Here \(B\) is the second-column single coefficient and \(U_i\) the truncated mixed row. Indeed the deleted later row is \(k=n-l\), and all these rows exceed \(H\) at sufficiently large ranks. The single coefficient is positive by the one-cut theorem. At the first critical point \(x_1\) use a subscript \(1\) on a *value*, for instance \(B_1=B(x_1)\). The terminal-column theorem applied to the single rows through \(d=o(n)\) gives \(B_1\ge B\) at every other critical point (with equality when \(d=0\)).

For each \(b\ge0\), the whole board divided by the no-first-column board, both taken at the same critical point, is
\[
        1+\sum_{i\le H}a_i\frac{S_i+bU_i}{1+bB}.                    \tag{2}
\]
Each displayed fraction is strictly minimized at the outermost pair. In particular at any nonzero first profile (2) has that same strict minimum. The physical no-first-column board has the ordinary critical signs everywhere. Thus (2) gives the asserted test also when the strong profile vanishes.

Here are the uniform estimates for (1). At any fixed outer index \(\ell\), set \(u=\sqrt{1-x^2}\), \(\rho=1-x=O_\ell(n^{-2})\). The backward recurrence from the terminal proof gives
\[
 |R_{i+l}-R_l|\le C_\ell\rho i(i+l),\quad
 |1-A_i|+|S_i|\le C_\ell\rho i^2 .
\]
In fact successive differences of \(R_j\) are \(O_\ell(j\rho)\) through \(H+d=o(n)\). Hence
\[
 |U_i-T_i|=O_\ell(\rho(i^2d+id^2))=o(i^2/n),\qquad
 |B-C|=O_\ell(\rho d^3)=o(1).                                      \tag{3}
\]
These estimates hold uniformly in \(i\), including \(i=1\). They preserve the fixed-index strict gaps \(S_i-S_i(x_1)\asymp_\ell i^2/n^2\), \(U_i-U_i(x_1)\asymp_\ell i^2/n\) for \(\ell>1\), from the terminal theorem.

It remains to check the sequences \(nu\to\infty\), after reflection. Uniformly through \(H+d\), \(|R_j|\le C'\) and \(|R_{j+1}-R_j|\le C'u\). For the latter use the exact step of the two-coordinate Jacobi vector at degree \(n-j-1\) and divide its \(O(u[(n-j-1+3/2)u]^{-3/2})\) difference by the critical lower amplitude for \(A_n\). The scalar inequality \(|A_j|\le1\) holds everywhere. The exact backward difference recursion then also bounds \(|R_{j+1}-R_j|\le C'(j+1)\rho\), by summing the \(O(\rho)\) increments with stretch product \(\exp(O((H+d)/n))\). Thus
\[
 |B-C|\le C'\min(d,\rho d^3).
\]
If \(iu\) is bounded below, the terminal proof gives \(S_i\ge c>0,\ T_i\ge cn-o(n)\). Each deleted term in (1) is bounded, so \(U_i\ge cn-o(n)\) still holds. If \(iu\to0\), it gives \(S_i\sim \rho(5i^2+3i)/4\) and \(T_i+3i\sim n\rho(5i^2+3i)/4\). When \(du\le1\) the deleted terms together cost at most \(C'\rho(i^2d+id^2)=o(n\rho i^2)\). When \(du>1\), their cost is at most \(C'diu\) via the \(C'u\) bound on each step, \(S_i=O((iu)^2)\), and \(|1-A_i|=O((iu)^2)\). Its ratio to \(n\rho i^2\) is \(O(d^2/(ni))=o(1)\). These give the same leading term for \(U_i+3i\).

For a competing critical point the numerator of the difference between its fraction in (2) and the outer fraction, after clearing both positive denominators, has coefficients in powers \(1,b,b^2\)
\[
 S_i-S_{i,1},\qquad U_i-U_{i,1}+B_1 S_i-B S_{i,1},\qquad
 B_1(U_i-U_{i,1})+(B_1-B)U_{i,1}.
\]
The constant and linear coefficients are positive by the comparisons just proved, \(B_1\ge B>0\) and \(S_{i,1}>0\). At a fixed competing edge index, the positive term in the quadratic coefficient is bounded below by a positive multiple of \(i^2\), while its remaining term is \(o(i)\) by (3) and \(U_{i,1}=-3i+O(i^2/n)+o(i^2/n)\). If \(nu\to\infty\) and \(iu\) is bounded below, the first term has order at least \(n^2\) and the other costs \(O(di)=o(n^2)\). If \(iu\to0\), the first term is of order \(n^2\rho i^2\) and the other has relative size \(O(d^3/(n^2 i))+o(1)\). Indeed \(B_1-B\le C'\rho d^3+O(d^3/n^2)\), and \(n^2\rho\to\infty\). This proves the last strict sign. A violating sequence of indices must admit one of the bounded-edge or high-frequency subsequences just excluded. This proves (2) simultaneously for all \(i,b\).

For \(a_i=wh_i\), put \(\mu_j=\sum h_i i^j>0,\ m=\mu_2/\mu_1\). The exact strong onset is \(w_*=B_1/(-\sum h_i U_{i,1})\), since each \(U_{i,1}<0\) at these ranks. For \(w\le w_*\) every \(b\ge0\) passes. For larger \(w\), \(b\) must be strictly below \((1+w\sum h_i S_{i,1})/(-B_1-w\sum h_i U_{i,1})\). Equation (3) perturbs the single slope by \(o(1)\) and the weighted mixed slope by \(o(\mu_2/n)\), so with \(c_1=j_{2,1}\),
\[
      w_*\mu_1
      =n/3+\big[(5c_1^2/8-6)m+3c_1^2/8+9\big]/9+o(m).
\]
For \(d\) of order \(\sqrt n\), the additional summands in (1) can already affect this second term for fixed \(i\). The signed terminal sum gives the explicit additional term \(c_1^2d(d+1)/(18n)\) and extends the one-point criterion to every \(d=o(n)\). [Density-one boundary theorem](terminal-density-one-envelope.md)
