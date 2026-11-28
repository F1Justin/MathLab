# Joint finite root certificates for Eulerian-square rows by Graeffe iteration

For every row through degree 1024, all nonzero roots are simple and strictly negative, and the nonzero roots of every consecutive pair in this range strictly interlace. An overlapping run beginning at 1024 extended the certificate through degree 1040. A separate complete replay from degree 1 through 1040 verified the same comparisons in one run. The authors of the [ordinary-square question](https://arxiv.org/html/2607.01572v1#S4) reported the first 30 rows; the preceding [rational checker](check_effective_inner_ranks.py) verified full adjacent interlacing through 160.

The companion [ball-arithmetic checker](check_graeffe_rows.py) forms each original row \(H_n(x)/x\) from the Eulerian recurrence and ordinary matrix product. It encloses the logarithm of every root modulus, certifies simplicity and negativity, and then compares the enclosures across successive genuine rows. This uses no approximate root finder. Run with Python-Flint 0.9 and an integer argument, for example

\[
 \texttt{python3 check\_graeffe\_rows.py --through 1024}.
\]

Here is the certificate argument. For a real polynomial \(P(z)=E(z^2)+zO(z^2)\) put
\[
                \mathcal G P(z)=E(-z)^2+zO(-z)^2 .
\]
This is \(P(\sqrt{-z})P(-\sqrt{-z})\). Its roots are the values \(-a^2\) for roots \(a\) of \(P\), with multiplicities. The row has a positive constant term after removing its simple zero. After \(t\) steps its root moduli are the \(2^t\)-th powers of the original moduli.

Suppose the final positive coefficients \(c_0,\ldots,c_m\) satisfy \(c_k^2>M c_{k-1}c_{k+1}\) throughout, where \(M=2^{24}\). Set \(r_j=c_{j-1}/c_j\). Consecutive \(r_j\) increase by factors greater than \(M\). At \(z=-r_j u\), divide by \(c_{j-1}(-r_j u)^{j-1}\). The two central terms then have sum \(1-u\). For \(1/2\le u\le3/2\), the total modulus of the remaining lower terms is at most \(2/(M-2)\), by their successive ratios, and that of the higher terms is at most \(2.25/(M-1.5)\). Together they contribute less than \(6/M\). The two values \(u=1\pm 7/M\) therefore have opposite normalized signs, and their brackets across \(j\) are disjoint. This gives as many distinct moduli as the true degree. Any nonreal conjugate pair or any repeated root of the original polynomial would yield repeated moduli. Therefore the original roots are all real and simple. Coefficient positivity forces them to be strictly negative.

The \(j\)-th log modulus in the original row thus belongs to the interval
\[
          2^{-t}\,[\log r_j-2^{-20},\ \log r_j+2^{-20}],
\]
since \(\max_\pm|\log(1\pm7/M)|<2^{-20}\). The checker calculates every coefficient, strict inequality, ratio and logarithm in outward-rounded Arb real balls. It requires strict separation of all row-\(n-1\) log intervals between the two adjacent row-\(n\) intervals. The chosen arithmetic precision affects only the ability to certify a strict comparison. Failure of any comparison raises an error.
