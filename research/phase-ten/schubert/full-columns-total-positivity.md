# The positive-time count in a Motzkin excursion and the full-column gamma matrix

Fix \(n\ge2\). Among length-\(n\) Motzkin excursions with exactly \(p\ge1\) up steps, choose an excursion uniformly and let \(H\) be the number of its positive interior vertices. Then \(H\) has the law of the **second largest element of a uniformly chosen \((p+1)\)-subset of \(\{1,\ldots,n\}\)**. In particular
\[
 \Pr(H=h\mid p)=\frac{(n-h)\binom{h-1}{p-1}}{\binom n{p+1}},
                   \qquad p\le h\le n-1,\quad 1\le p\le\lfloor n/2\rfloor.
                                                                         \tag{1}
\]
For \(p=0\) we have \(H=0\).

Write \(G_{n,p,m}\) for the number of pairs consisting of such an excursion and a placement in \(m\) specified full-height columns, the column order fixed. For each excursion this is \(\binom Hm\). The matrix
\[
 \big(G_{n,p,m}\big)_{1\le p\le\lfloor n/2\rfloor,\ 0\le m\le n-1}
                                                                         \tag{2}
\]
has **every square minor strictly positive**. Adding the \(p=0\) row \((1,0,\ldots,0)\) makes the matrix totally nonnegative. A minor using this row is positive precisely when it also uses column zero.

Consequently on any rank-\(n\) board consisting of full-height columns, increasing one or more independent column weights strictly increases the likelihood ratio of its gamma coefficients with the number of up steps. In particular the ratio of the two whole gamma polynomials is strictly increasing on the positive axis. These statements hold for every rank and any number of labelled columns. They do not require any asymptotic or spectral sign estimates. The exterior-node signs for general selected sets are a separate question. [Motzkin–rook model, Alexandersson](https://www.symmetricfunctions.com/schubertMatroidZ.htm)

## Distribution of positive interior times

Let \(a\) mark horizontals, \(b\) mark paired up and down steps, and \(z\) mark length. The excursion series satisfies \(A=1+azA+bz^2A^2\). The nonempty irreducible excursion series is \(C=az+bz^2A=1-1/A\). A path with \(k+1\) irreducible components has \(k\) interior zero times and \(H=n-1-k\). Introduce \(u\) to choose subsets of positive times. Its degree-\(n\) generating polynomial is
\[
 (1+u)^{n-1}[z^n]C/(1-C/(1+u)).
\]
Put \(T=zA\), \(\Phi(v)=1+av+bv^2\). Then \(T=z\Phi(T)\) and \(C=1-1/\Phi(T)\). Lagrange inversion gives the same polynomial as
\[
 \frac1n[v^{n-1}](1+u)^{n+1}\,\Phi(v)^n\Phi'(v)/(1+u\Phi(v))^2
 =(1+u)^{n+1}\sum_{k\ge0}(-u)^k\frac{k+1}{n+k+1}[v^n]\Phi(v)^{n+k+1}.
                                                                         \tag{3}
\]
All substitutions are formal around \(u=z=0\). A derivative in \(v\) gives the second equality.

For the coefficient of \(a^{n-2p}b^p\) the \(k\)th ratio factor in (3) becomes
\[
 f(k)=\frac{(k+1)(n+k)!}{(n-2p)!\,p!\,(k+p+1)!},\qquad
 f(0)=\binom n{2p}\operatorname{Cat}_p .
\]
For \(p\ge1\), let \(V\) have density \(p(p+1)v^{p-1}(1-v)\) on \([0,1]\). Summing (3) and dividing by \(f(0)\) yields the finite polynomial identity
\[
                    {\mathbb E}[(1+u)^H\mid p]
          =(1+u)^p\,{\mathbb E}(1+uV)^{n-p-1}.                       \tag{4}
\]
Indeed the power series before multiplying by \((1+u)^{n+1}\) is \({}_2F_1(2,n+1;p+2;-u)\). An elementary verification uses the beta integral \(p(p+1)\int_0^1 v(1-v)^{p-1}(1+uv)^{-n-1}\,dv\): its \(k\)th coefficient is \((-1)^kf(k)/f(0)\). Substitute \(w=(1-v)/(1+uv)\). Multiplication by \((1+u)^{n+1}\) gives \((1+u)^p p(p+1)\int_0^1 w^{p-1}(1-w)(1+uw)^{n-p-1}dw\), as required. Values for positive \(u\) determine the formal identity as well.

Conditional on \(V\), the right side of (4) is the generating polynomial of \(p+\operatorname{Bin}(n-p-1,V)\) in \(1+u\). Integration of its mass at \(h\) gives (1). There are precisely \(\binom{h-1}{p-1}(n-h)\) subsets of size \(p+1\) whose second largest element equals \(h\), proving the order-statistic description.

## Strict minors and comparison of arbitrary column weights

By (1) the matrix (2) is the product of the following nonnegative factors:
\[
 \operatorname{diag}_{p}\left(\frac{\binom n{2p}\operatorname{Cat}_p}{\binom n{p+1}}\right),
 \qquad (\binom{h-1}{p-1})_{p,h},\qquad
 \operatorname{diag}_{h}(n-h),\qquad
 (\binom hm)_{h,m},\qquad 1\le h\le n-1 .                           \tag{5}
\]
The Pascal matrix is totally nonnegative and its minor with increasing row indices \(a_i\) and column indices \(b_i\) is positive when \(b_i\le a_i\) for all \(i\). For a direct proof, count lattice paths with steps \((1,0),(1,1)\) from \((-a_i,0)\) to \((0,b_j)\). The path matrix is Pascal. Intersecting families cancel in the determinant by interchanging tails at their first intersection. Nonintersecting families connect in order by planar separation. When \(b_i\le a_i\), first rise \(b_i\) times on path \(i\) and then stay horizontal. At a common horizontal coordinate its height is \(\min(x+a_i,b_i)\), strictly increasing with \(i\), so this gives a disjoint family. This also covers a zero row index or column index.

For any selected \(k\) rows and \(k\) columns in (2), use Cauchy–Binet in (5). All summands are nonnegative. Taking the largest \(k\) intermediate heights \(h_i=n-k+i-1\), \(1\le i\le k\), gives a strictly positive summand since \(p_i\le h_i,\ m_i\le h_i\). The comparison for \(p_i\) uses \(p_i\le\lfloor n/2\rfloor-k+i\). The zero-row assertion follows by expanding its minor along that row.

For independent weights \(\mathbf w\ge0\), the gamma coefficient \(\gamma_p(\mathbf w)\) is \(\sum_m G_{n,p,m}e_m(\mathbf w)\), with \(e_0=1\), by the ordered full-height rook placement rule. Increase one coordinate from \(a\) to \(b>a\), and let \(c_m\) denote the elementary symmetric polynomial in the other weights, extended by zero outside its range. For \(m<k\) the corresponding two-vector minor is
\[
 (b-a)(c_m c_{k-1}-c_{m-1}c_k)\ge0.
\]
This follows from Newton's inequalities for \(\prod_i(1+w_i z)\), with no internal coefficient gaps. The minor at \(m=0,\ k=1\) equals \(b-a>0\). Composing with (2) and the zero row proves
\[
 \frac{\gamma_{p+1}(\mathbf w_{\rm new})}{\gamma_{p+1}(\mathbf w_{\rm old})}
      >\frac{\gamma_p(\mathbf w_{\rm new})}{\gamma_p(\mathbf w_{\rm old})}
        \qquad(0\le p<\lfloor n/2\rfloor).
\]
Multiplying likelihood ratios proves the claim for any finite number of increases. All coefficients in the denominator are positive from the empty placement. Antisymmetrizing the two derivatives' cross product now gives strict increase of the polynomial ratio on \(y>0\), using only the positive two-by-two minors just obtained. More generally every strictly increasing statistic of the up-step count has strictly larger expectation under the normalized positive weights at each fixed \(y>0\).

## An exact Jacobi diagonalization

For the original mark set \(a=1+t,\ b=t,\ x=(1+t)/(1-t)\), and write \(F_{n,m}(x)\) for the transformed contribution of \(m\) specified full-height columns. The factor \([v^n]\Phi(v)^{n+k+1}\) in (3) becomes \([v^n](1+v)^{n+k+1}(1+tv)^{n+k+1}\). The binomial formula for Jacobi polynomials thus gives
\[
 F_{n,m}(x)=\sum_{k=0}^m(-1)^k\binom{n+1}{m-k}
                       \frac{k+1}{n+k+1}P_n^{(k+1,k+1)}(x).           \tag{6}
\]
Its coefficient of \(x^\ell\), for \(\ell=n-2p\), equals the corresponding coefficient of \(A_n=P_n^{(1,1)}/(n+1)\) times
\[
 \sum_{k=0}^m(-1)^k\binom{n+1}{m-k}(k+1)
 \frac{(n+1)_k((n+3+\ell)/2)_k}{((n+3)/2)_k((n+4)/2)_k}.           \tag{7}
\]
Indeed the Gegenbauer generating function gives
\(2\lambda C_n^{\lambda+1}=(n+2\lambda+x\partial_x)C_n^\lambda\).
Iterate it from \(\lambda=3/2\), with
\(P_n^{(k+1,k+1)}=(k+2)_n C_n^{k+3/2}/(2k+3)_n\), and apply the duplication formula to the rising factorials. In (7) the factor after the binomial and sign is a polynomial of degree \(n-p\) in \(k\): pair the integer numerator with the integer denominator and the half-integer numerator with the half-integer denominator. Both upper indices exceed their paired lower indices by nonnegative integers. Formulae (1), (6) and (7) use three distinct coordinates: the positive-time distribution, the transformed Jacobi mark, and the ordinary monomials of that mark.
