# One extremum decides the entire two-weight region for a short and a terminal column

Let \(1\le H=H_n=o(n)\). Give the first column arbitrary nonnegative cell weights \(a_i\), \(1\le i\le H\), and give the second column of height \(n-1\) a common weight \(b\ge0\). There are no additional columns. For every sufficiently large \(n\) along this sequence, the smallest of the normalized values \(F(x)/A_n(x)\) over **all** ordinary critical points occurs at the two outermost critical points. If some \(a_i>0\), every other critical point has a strictly larger value. The statement is uniform over the entire nonnegative parameter space at that rank, including arbitrarily large \(a_i,b\).

Consequently strict interlacing by the ordinary critical points is equivalent to one bilinear inequality evaluated at the largest critical point. It gives \(n\) simple negative roots wherever it holds. The implication in the other direction concerns this designated interlacer. The [previous switching theorem](strong-column-interlacer-threshold.md) evaluates the outer inequality in the strong regime.

## Exact terminal convolution

At a critical point \(x\ge0\) put \(u=\sqrt{1-x^2},\ \rho=1-x,\ R_i=A_{n-i}/A_n,\ q_i=A_iR_i,\ S_i=1-q_i\). Thus \(R_0=1,\ R_1=x\) and we set \(R_{-1}=x\) since \(A_{n+1}=xA_n\) at this point. Put \(D_l=\sum_{j=1}^{l-1}A_jA_{l-j}\). The first-return identity \( [v^l]A(v)^2=(A_{l+2}-xA_{l+1})/y\), \(y=-u^2/4\), and the forward and backward Jacobi derivative identities give
\[
 \frac{D_{n-i}}{A_n}
 =4\frac{n-i+1}{n-i+4}\frac{R_i-xR_{i-1}}{u^2}-2R_i,\qquad
 \frac{D_n}{A_n}=2-\frac{12}{n+4}.                                  \tag{1}
\]
Indeed \([v^l]A(v)^2=4A'_{l+1}/(l+4)\) and \(u^2 A'_{l+1}=(l+1)(A_l-xA_{l+1})\). Summing the original admissible pairs with earlier row \(i\) now gives exactly
\[
 \begin{aligned}
 T_i&=(n-1-i)S_i+
         A_iD_{n-i}/A_n-D_n/A_n+\sum_{k=1}^i q_k,\\
 F(x)/A_n(x)&=1+b\,n(n+1)/(n+4)+\sum_{i=1}^H a_i(S_i+bT_i).
 \end{aligned}                                                        \tag{2}
\]
In the mixed row write the last sum as \(\sum_{k=i+1}^{n-1}(A_iA_{k-i}-A_k)A_{n-k}\) before evaluating it by \(D_{n-i},D_n\). The isolated full-column contribution is \((n-1)-D_n/A_n\), independent of the chosen critical point. [Rook pair identity and complete convolution](../../phase-nine/schubert/two-flag-theorem.md)

## Fixed outer indices

Let \(x_\ell\) be the \(\ell\)-th critical point from the right, \(\ell\) fixed, and \(c_\ell=j_{2,\ell}\). Then \(n^2\rho\to c_\ell^2/2\). Put \(v_n=n^2\rho/4\) at this point. Uniformly through \(1\le i\le H\),
\[
 \begin{aligned}
 S_i&=\rho(5i^2+3i)/4+O(\rho i^3/n+\rho^2i^4),\\
 T_i&=-3i+
       [(5v_n-6)i^2+(3v_n+18)i]/n+O_\ell(i^3/n^2).                  \tag{3}
 \end{aligned}
\]
To verify the expansions put \(d_i=R_{i-1}-R_i\). The exact recursion is
\[
 d_1=\rho,\qquad d_i=d_{i-1}+2\rho R_{i-1}
                    +\frac3{n-i+1}(d_{i-1}+\rho R_{i-1}).
\]
More generally, through any prefix \(i=o(n)\) with \(i u=o(1)\), \(R_j=1+O(\rho j^2)\), \(d_j=(2j-1)\rho+O(\rho j^2/n+\rho^2j^3)\) for \(j\le i\). While \(R_j\) is positive the \(d_j\) are positive and \(O(j\rho)\) by geometric summation, so their sum is \(o(1)\) and positivity persists. Insert these bounds back in the exact recursion. After the constant increment \(2\rho\), the new first-order increment is \(6(j-1)\rho/n\); the remainder per step is \(O(\rho j^2/n^2+\rho^2 j^2)\). Hence
\[
     d_i=(2i-1)\rho+3i(i-1)\rho/n+O(\rho i^3/n^2+\rho^2i^3).
\]
Here and below the constants in these small-prefix estimates are absolute once \(i/n,iu\) are sufficiently small. Summing the first-order estimate for \(d_j\) and multiplying by \(A_i=1-i(i+3)\rho/4+O(\rho^2 i^4)\) proves the first line of (3). The Taylor bound uses the endpoint second derivative of \(A_i\).

For the second line, \((R_i-xR_{i-1})/u^2=(\rho R_{i-1}-d_i)/[\rho(2-\rho)]\). At a fixed edge index this equals \(1-i-3i(i-1)/(2n)+O_\ell(i^3/n^2)\). Formula (1) gives
\[
        D_{n-i}/A_n=2-4i-6(i-1)(i-2)/n+O_\ell(i^3/n^2).
\]
Since \(A_i=1+O_\ell(i^2/n^2)\) and \(\sum_{k=1}^i q_k=i+O_\ell(i^3/n^2)\), the last three terms of \(T_i\) in (2) equal \(-3i+(-6i^2+18i)/n+O_\ell(i^3/n^2)\). The first term contributes \(v_n(5i^2+3i)/n+O_\ell(i^3/n^2)\). This proves (3), including fixed \(i\).

For the index identification, the normalized raised Jacobi row \(B_{n-1}(\cos(t/n))\), which vanishes precisely at the critical points, converges to \(8J_2(t)/t^2\) uniformly with its \(t\)-derivative on compact intervals. One may use its terminating hypergeometric series at \(\sin^2(t/(2n))\): the numerator products after division by \(n^{2p}\) are bounded by a constant to the power \(p\), uniformly through the terminating index, while the denominator contains \(p!(3)_p\). The series and its first derivative therefore converge locally uniformly and the limiting positive zeros are simple. This also ensures that any sequence of critical points with bounded \(nu\), after reflection and extraction, belongs to a fixed outer index. [Raised finite dilation](two-cell-interlacer-obstruction.md)

## Critical points with unbounded \(nu\)

On every such sequence,
\[
 \inf_{1\le i\le H}n^2 S_i/i^2\longrightarrow\infty,\qquad
 \inf_{1\le i\le H}n(T_i+3i)/i^2\longrightarrow\infty.                \tag{4}
\]
Choose arbitrary indices \(i\le H\) and pass to a subsequence with \(iu\to0\) or \(iu\) bounded below. In the second case the [one-cut lower bound](distance-weighted-strong-column.md) gives \(S_i\ge\min(1,iu)^2/50\). The last three terms of \(T_i\) are \(O(1/u+i)\). Indeed the scalar and derivative energy bounds give
\[
  |A_{n-j}/A_n|\le C,\qquad
  |A'_{n-j+1}/((n-j+4)A_n)|\le C/u\qquad(0\le j\le H).
\]
The relevant degrees are all asymptotic to \(n\). Use the two-coordinate upper bound at these degrees and the critical-point lower bound for \(A_n\) at degree \(n\). Now (1) in derivative form controls \(D_{n-i}/A_n\), and \(|q_k|\le C\). Since \(1/u+i=o(n)\), both conclusions of (4) follow. [Two-coordinate bounds](one-tenth-adjacent-activity.md) · [Critical-point lower bound](one-third-cell-activity.md)

If \(iu\to0\), the same small-prefix recursion used in (3) applies with its actual \(\rho\). It gives \(S_i=(5i^2+3i)\rho(1+o(1))/4\). In (1) the divided difference is \(1-i+O(i^2/n+\rho i^3)\). Consequently
\[
    A_iD_{n-i}/A_n-D_n/A_n+\sum_{k=1}^i q_k
                 =-3i+O(i^2/n+\rho i^3).
\]
Both error terms are \(o(n\rho i^2)\), since \(n^2\rho\to\infty\) and \(i/n\to0\). Thus \(T_i+3i\sim n(5i^2+3i)\rho/4\), proving (4) in the remaining case.

At any fixed \(\ell>1\), subtracting (3) at \(\ell=1\) yields
\[
 \begin{aligned}
 S_i(x_\ell)-S_i(x_1)
   &=(c_\ell^2-c_1^2)(5i^2+3i)/(8n^2)+o(i^2/n^2),\\
 T_i(x_\ell)-T_i(x_1)
   &=(c_\ell^2-c_1^2)(5i^2+3i)/(8n)+o(i^2/n).
 \end{aligned}
\]
Both are positive uniformly through \(H\). Equation (4) gives the same strict order on any sequence of unbounded \(nu\). If a competing nonsymmetric critical point violated either comparison infinitely often, these two alternatives would exhaust its possible subsequences, a contradiction. The two coefficientwise comparisons and (2) prove the theorem. The endpoint values are \(1,(-1)^n\), which also proves the equivalence with strict ordinary critical-point interlacing.

## The onset in the first column's strength

Fix a nonzero profile \(h_i\ge0\), possibly changing with \(n\), and scale \(a_i=w h_i\). Let \(\mu_j=\sum h_i i^j,\ m=\mu_2/\mu_1\). At all sufficiently large ranks here there is a unique \(w_*>0\) such that every \(b\ge0\) preserves strict ordinary interlacing exactly for \(0\le w\le w_*\). At larger \(w\) the exact switch in \(b\) is
\[
 b_*=\frac{1+w\sum h_i S_i(x_1)}
             {-n(n+1)/(n+4)-w\sum h_i T_i(x_1)} .
\]
Indeed \(S_i(x_1)>0\), \(T_i(x_1)=-3i+o(i)<0\) uniformly. The intercept at \(b=0\) is always positive, and the slope at \(x_1\) is affine in \(w\) and crosses zero once. The previous sections treat every other node at the same weights. In particular the endpoint \(w=w_*\) itself is allowed for all finite \(b\).

The strong first moment at onset has the two-term asymptotic
\[
 w_*\mu_1
 =\frac n3+
 \frac{(5c_1^2/8-6)m+3c_1^2/8+9}{9}+o(m).                           \tag{5}
\]
Use \(n(n+1)/(n+4)=n-3+O(1/n)\) and sum (3) against \(h_i\). After division by \(\mu_1\), the error is \(O(\mu_3/(n^2\mu_1))=O(Hm/n^2)\). Expanding the resulting positive reciprocal gives an \(O(Hm/n)=o(m)\) remainder in (5). For an ordinary constant-weight height-\(H\) column, \(\mu_1=H(H+1)/2,\ m=(2H+1)/3\). Thus \(w_*\sim 2n/[3H(H+1)]\) in every such regime. Beyond onset, if \(3w\mu_1-n\) is bounded below by a fixed positive multiple of \(n+w\mu_1\), the switch obeys
\[
 b_*\sim
 \frac{1+(c_1^2/(8n^2))w(5\mu_2+3\mu_1)}
      {3w\mu_1-n}.
\]
The exact formula above continues to apply inside the narrow onset window. Second heights with \(K/n\to1\) admit the same one-point criterion with an additional explicit deficit term. First heights proportional to \(n\) and the addition of arbitrary short columns retain separate coefficient comparisons. [Density-one extension](terminal-density-one-envelope.md)
