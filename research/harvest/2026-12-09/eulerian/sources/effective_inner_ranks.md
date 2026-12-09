# Effective interlacing of the smallest nonzero Eulerian-square roots

Let \(H_n(x)=\sum_{j=1}^n(A^2)(n,j)x^j\) be the ordinary square of the Mao–Wang Eulerian matrix. Order its nonzero roots by increasing complex modulus, with multiplicity, and write \(m_{n,k}\) for their moduli.

* For every \(n\ge5\), the four smallest nonzero roots of \(H_n\) are simple and strictly negative. Their moduli strictly alternate with those of the next row in the order \(m_{n+1,1}<m_{n,1}<m_{n+1,2}<m_{n,2}<m_{n+1,3}<m_{n,3}<m_{n+1,4}<m_{n,4}\).
* For every integer \(K\ge1\), the same conclusions for the first \(K\) ranks hold whenever
\[
                 n\ge100(K+2)^2\log(8(K+2)).                         \tag{1}
\]

The [companion estimate](effective_outer_ranks.md) gives a specified cutoff at the other end. Together the two results control four roots at each end at every degree where four nonzero ranks exist, and a growing number at both ends with explicit cutoffs. The starting degree for the [eventual full-row result](eventual_row_interlacing.md) remains undetermined.

## Coefficient bounds

Put \(g(u)=\int_0^1 u^v\,dv\), \(\rho_k=g(k)/g(k+1)\), \(q_k=\rho_k/\rho_{k+1}\), \(b_j=n!g(j)^{n+1}\), and \(a_j=[x^j]H_n(x)\). Write \(A_n\) for the ordinary Eulerian row. Ordered bins, the uniform-sum interpretation of the descent distribution, and the positive-argument Eulerian pole expansion give
\[
 a_1=b_1,\quad A_n(j)-j(n+1)A_n(j-1)\le a_j\le A_n(j)\le n!\,j g(j)^n,
\quad
 \left|\frac{A_n(j)}{b_j}-1\right|\le
 2\sum_{l\ge1}\left(1+\frac{4\pi^2l^2}{\log^2 j}\right)^{-(n+1)/2}
                                                                    \tag{2}
\]
for \(j\ge2\). The [bin and pole estimates](paired_edge.md) and [uniform-sum bound](reciprocal_obstruction.md) include the proofs.

For \(u\ge1\) let \(V\) be distributed on \([0,1]\) with density proportional to \(u^v\). Then
\[
 (\log g)'(u)=\mathbb EV/u\ge1/(2u),\qquad
 -(\log g)''(u)=(\mathbb EV-\operatorname{Var}V)/u^2\ge1/(4u^2).
\]
Here the increasing density has mean at least \(1/2\), and every random variable in \([0,1]\) has variance at most \(1/4\). Integrating once and taking a second central difference, respectively, yield
\[
 \tfrac12\le\rho_k\le e^{-1/(2(k+1))},\qquad
 q_k\le e^{-1/(4(k+2)^2)}.                                        \tag{3}
\]
The lower bound for \(\rho_k\) also follows directly from \(((k+1)/k)^V\le2\).

## A specified cutoff for any rank

Set \(t=K+2,\ Z=8t,\ e=1/(32t),\ \lambda=e^{-(n+1)/(4t^2)}\), using \(e^v=\exp(v)\) in exponentials. Condition (1) gives \(\lambda\le Z^{-25}\). For \(2\le j\le K+1\), the pole ratios in (2) are at most \((1+4l^2/t^2)^{-1/2}\). Their squared sum over both signs is at most \(2t^2\), and \(\log(1+4/t^2)\ge2/t^2\). Hence their \((n+1)\)-power sum is at most \(2t^2\exp(-(n-1)/t^2)< Z^{-50}\). For the binning error, (3) gives the bound
\[
 t(n+1)(1+Z^{-50})e^{-(n+1)/(2t)}<Z^{-10}.
\]
Indeed \(n+1\le e^{n/(8t)}\) at the real cutoff in (1) since that cutoff plus one is at most \(Z^4\); the quotient \(\log(n+1)/n\) decreases thereafter. Equation (2) now gives \(|a_j/b_j-1|<Z^{-8}\) for all \(1\le j\le K+1\).

On \(x=-\rho_k^{n+1}s\) normalize by \(b_kx^k\), where \(1\le k\le K\). The two terms of offsets \(h=j-k=0,1\) approximate \(1-s\) with error at most \((1+|s|)Z^{-8}\). With the coefficients replaced by \(b_j\), the relative terms of negative offset have moduli at most \((\lambda/|s|)^{|h|}\), and those of offset \(h\ge2\) at most \(\lambda^{h-1}|s|^h\). Indeed on either side of the two equal reference terms at \(|s|=1\), the first outward coefficient ratios are \(q_{k-1}^{n+1}\) where applicable and \(q_k^{n+1}\); the later ratios decrease by concavity of \(\log g\). The true-to-reference ratio is below 2 for the lower indices and at most \(j/g(j)\le k+h\) for the upper ones. On \(0.9\le|s|\le1.1\), the two genuine tails therefore total at most
\[
 2\sum_{a\ge1}(\lambda/0.9)^a+
   \sum_{h\ge2}(K+h)1.1^h\lambda^{h-1}\le 6t\lambda.
\]
Together with the error in the two main terms, this is less than \(e\).

On \(|s|=1\pm e\) we have \(|1-s|\ge e\). Multiplying by \(s^{k-1}\) cancels the pole at zero, so Rouché gives respectively \(k-1,k\) nonzero roots in the corresponding disks. The one root in between is real by conjugation and negative by coefficient positivity in \(x\). It is simple and satisfies
\[
                    m_{n,k}\in\rho_k^{n+1}(1-e,1+e).
\]
Now \((1+e)\rho_k<1-e\), since (3) gives \(\rho_k\le1-1/(4(k+1))\). Across consecutive ranks \((1+e)q_k^{n+1}<(1-e)\rho_{k+1}\) since \(q_k^{n+1}\le\lambda\) and \(\rho_{k+1}\ge1/2\). These inequalities prove strict alternation.

## Four ranks at all degrees

For \(n\ge128\) and \(j\le6\) one has \(|a_j/b_j-1|<0.001\). In (2) the pole error is at most \(4(0.29)^{n+1}\) since \(\log 6/(2\pi)<0.29\). The binning error relative to \(b_j\) is at most \(6(n+1)(0.891)^{n+1}(1+4(0.29)^{n+1})\), since \(\rho_i<0.891\) for \(i\le5\). This bound is decreasing and the sum is below \(0.001\) at 128.

For \(k\le4\) use \(u=0.978^{129},\ l=0.967^{129}\). The [rational checker](check_effective_inner_ranks.py) verifies \(q_i<0.978\) for \(i\le4\), \(q_i<0.967\) for \(i\le3\), and \(\rho_i<0.871\) for \(i\le4\), using the convergent atanh series for the logarithms. The normalized error from the two main terms at \(|s|=a\) is at most \(E=0.001(1+a)\). The whole lower tail is at most \(D=1.001l/(a-l)\). The offset-two term is positive for positive real \(s\), with modulus at most \(U_2=1.001ua^2\). For \(h\ge3\), the global bound from (2) gives \(a_{k+h}/b_{k+h}\le (k+h)/g(k+h)\le1+\log(k+h)\le h+1\). Thus all offsets \(h\ge p\), \(p=3,4\), total in modulus at most
\[
                 U_{\ge p}=(p+1)a^p u^{p-1}/(1-au)^2 .
\]
At \(s=0.96\) the downward error is bounded by \(E+D+U_{\ge3}<0.029<0.04\). At \(s=1.09\) the upward error is bounded by \(E+D+U_2+U_{\ge4}<0.084<0.09\), since the term of offset three is negative. On \(|s|=1.4\) the total error is at most \(E+D+U_2+U_{\ge3}<0.165<0.4\). These strict inequalities involve only rational numbers.

The opposite real signs yield a root in \(\rho_k^{n+1}(0.96,1.09)\), and Rouché on the last circle counts exactly \(k\) nonzero roots. Consecutive counting circles and brackets are separated by \(1.4u<0.96\). Each bracket thus contains a simple negative root of the specified complex rank. Same-rank decrease follows from \(1.09(0.871)<0.96\); the cross-rank comparison follows from \(1.09u<0.96/2\) and \(\rho_{k+1}\ge1/2\).

For the remaining degrees the same checker constructs the genuine integer rows \(5,\ldots,128\), exactly isolates their reciprocal roots over the rationals, and compares the first four rational intervals after bisection. The end row 128 joins the analytic range. Run from the repository root with

```sh
PYTHONDONTWRITEBYTECODE=1 python3 research/priority-frontier/eulerian/check_effective_inner_ranks.py
```
