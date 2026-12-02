# A genuine marked-pair obstruction inside the fourth half-wave

At the fourth positive Jacobi node from the right in rank \(n=13322\), all three original decorated pairs with row indices \(j=10000,\ k=12500\) have **negative** normalized numerator. Here \(3\pi<k\theta<4\pi\), and both rows are physically admissible on \(H=j,\ K=k<n\). Thus the individual marked-pair positivity in the [first three half-waves](true-third-wave.md) cannot cover the entire fourth half-wave. At these sufficiently large second heights whole groups include many other rows. The sign of their sum is a separate question.

Put \(c=j_{1,4}\), \(x=(n+3/2)\theta\), \(r=\cos\theta\), \(u=\sin\theta\), and \(g(z)=2J_1(z)/z\). The following rational bounds use only the first 41 Taylor terms and their first omitted term, as specified in the [exact scalar checker](check_fourth_wave_pair.py):
\[
\begin{gathered}
  13.323<c<13.324,\qquad -.0510<g'(10)<-.0508,\qquad
  .0272<g'(12.5)<.0285,\\
  .0320<g'(13.3235)<.0332,\qquad
  0<g(3.3235)<.130,\qquad g(2.5)>.3975 .
\end{gathered}
\]
For root indexing, \(g\) has signs \(-,+,-\) at \(4,8,11\), and opposite signs at \(13.323,13.324\), negative first. The gap between any two positive zeros exceeds \(\pi\), from the Dirichlet integral inequality applied to \(\sqrt z J_1(z)\) with potential \(3/(4z^2)\). There is no zero through one by \(g(z)\ge1-z^2/8\). Five zeros before \(13.324\) are therefore impossible. The derivatives obey \(|g'|\le3/8,\ |g''|\le1/4\) by the established Bessel and variance bounds.

The [true angular bracket and Bessel comparison](positive-bessel-dilations.md) give \(x<(17/4)\pi<13.36\) and \(0\le x-c\le\theta^2/x\). Hence \(\theta<0.001004\), \(13.323<x<13.324001\), and
\[
                      |\theta-0.001|<3.8\cdot10^{-8}.
\]
In particular the stated fourth-half-wave inequality holds. Let \(d_n=D_{n,1}/u\), \(f_i=D_{i,S}/(m_Su)\) for any of the three original masks. Then
\[
          0<d_n<.034,\qquad -.052<f_j<-.050,\qquad f_k>.0265 .      \tag{1}
\]
For clarity, the [differentiated finite comparison](free-outer-decorated-pairs.md) gives
\[
 {D_{i,1}\over u}=(\theta/u)^{3/2}
 \left({i+1/2\over i+2}g'((i+1/2)\theta)+e_i\right),
 \qquad |e_i|\le2\theta/(i+2).
\]
At every used degree \(i=n,j,j-1,k,k-1\), replacing this expression by \(g'((i+1/2)\theta)\) costs less than \(0.000057\), since \(i\ge9999\), \(|g'|\le3/8\), and \(1\le(\theta/u)^{3/2}<1.000001\). The \(j,j-1\) arguments differ from 10 by less than \(0.00089\), the \(k,k-1\) arguments differ from 12.5 by less than \(0.00098\), and \(|(n+1/2)\theta-13.3235|<0.00151\). Apply the derivative bounds above. The shift from \(D_{i,1}/u\) to \(D_{i,12}/u\) costs at most \(u/4<0.000251\). For \(D_{i,2}/(2u)\) average this shifted entry with \(rD_{i-1,1}/u\); multiplication by \(r\) changes the latter by less than \(10^{-6}\). These ranges give (1), including the positive denominator.

Also
\[
            0<A_{n-j}<.131,\qquad A_{n-k}>.91,\qquad A_{k-j}>.396 .
\]
For the three forward evaluations, replacing \(A_m\) with \(g((m+3/2)\theta)\) costs less than \(0.000001\), by the [positive dilation mass bound](../verification/true-second-wave-certificate.md). The argument \(x-j\theta\) differs from \(3.3235\) by less than \(0.00089\); positivity also follows from the positive Bessel first-lobe bound there. The argument \(x-k\theta\) is positive and less than \(0.825\), so use \(g(z)\ge1-z^2/8\). The argument \((k-j+3/2)\theta\) differs from \(2.5\) by less than \(0.00161\). Apply \(\|g'\|_\infty\le3/8\).

Since \(D_{n,1}=-rA_{n-1}\) at a true node, \(uV_i=-rA_{n-i}/d_n\). Multiply the normalized marked numerator \(rC_S/m_S+f_j uV_j+(f_k-f_jA_{k-j})uV_k\) by the positive factor \(d_n/r\). It becomes
\[
       (C_S/m_S)d_n-f_j A_{n-j}-(f_k-f_j A_{k-j}) A_{n-k}.
\]
Every raw drift has \(C_S/m_S<1.001\), since \(2<\alpha=2+3/(n-1)<2.001\). A common strict upper bound is
\[
  1.001\,(.034)+.052\,(.131)-(.0265+.050\,(.396))(.91)<-.001.
\]
The obstruction uses a specific true finite-rank node and explicit admissible integer rows. A proof for the fourth half-wave must accommodate signed raw pairs, for instance by aggregating over the first cut.

## A positive proportion of signed rows

The same negative sign holds for every \(n\ge140000\) at its fourth positive node and all integer pairs in the rectangle
\[
          |j\theta-10|\le0.001,\qquad |k\theta-12.5|\le0.001 .
\]
In particular at least \(\lfloor n/6680\rfloor^2\) distinct admissible pairs have all three negative raw signs there.

Indeed \(\theta<13.36/n<0.000096\) and \(c\le x\le c+\theta^2/x\). Thus the \((j\pm1/2)\theta\) and \((k\pm1/2)\theta\) arguments of the marked comparison differ from 10 and 12.5 by at most \(0.00105\). The derivative Lipschitz debit is less than \(0.000263\), the finite comparison debit less than \(0.000057\), and the mask shift less than \(0.000024\). The \(n\)-argument \(x-\theta\) differs from \(13.3235\) by at most \(0.00060\). The same raw bounds (1) follow. For the three forward factors their arguments satisfy \(|x-j\theta-3.3235|<0.00151,\ 0<x-k\theta<0.826,\ |(k-j+3/2)\theta-2.5|<0.00215\). With \(\|g'\|_\infty\le3/8\) and the previous Taylor lower bounds they retain the same three forward bounds, including \(A_{n-j}<0.131\). The same strictly negative rational upper bound applies. Both scaled intervals have length \(0.002\) and lie strictly between zero and \(n\theta\) in the required order. Each therefore contains at least \(\lfloor0.002/\theta\rfloor\ge\lfloor n/6680\rfloor\) lattice sites.
