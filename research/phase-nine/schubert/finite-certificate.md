# Integer verification at every node through rank 256

For all \(4\le n\le256,\ 3\le H<n\), the four long-column quotients in the phase-eight decomposition are strictly positive at every positive Jacobi node. Including the inherited height-one and height-two results gives the decorated-board theorem for all heights through rank 256. This includes the actual nodes at the first off-node obstruction \((H,n)=(18,21)\).

Run `python3 check_finite.py`. The verifier uses integer arithmetic for all inequalities and the recurrence. Its floating-point Newton routine only nominates bracket centers. It checks 16,382 positive nodes and 11,021,060 strict prefix signs. File `finite-result.json` contains the execution result. Larger ranges can be supplied with `--first` and `--last`; an interval too wide to decide any sign raises an error.

**A contractive recurrence.** With \(x=\cos\theta,\ u=\sin\theta\) and \(d_j=uA'_j/j\), the update from \((A_0,d_0)=(1,0)\) is
\[
 (A_{j+1},d_{j+1})=(x A_j-u\lambda_j d_j,\ u A_j+x\lambda_j d_j),
 \qquad \lambda_j=j/(j+3).
\]
This is a rotation times a contraction. At scale \(S=2^{100}\) the rational argument \(x\) is exact and the integer square root rounds \(u\) down with error below \(1/S\). The approximate rotation with \((x,\widehat u)\) also has norm at most one. The dropped precision in \(\lambda_jd_j\) is less than \(1/S\); rounding both final coordinates down adds norm at most \(\sqrt2/S\). Comparing the exact and approximate rotations on the exact vector of norm at most one costs at most \(1/S\). Thus the propagated absolute error of either coordinate at time \(j\) is at most \(4j/S\), independently of any cancellation.

For each nominated center the verifier checks opposite strict signs at rationals of distance \(2^{-48}\) on either side. It checks that there are \(\lfloor n/2\rfloor\) such mutually disjoint positive brackets in \((0,1)\), exhausting the positive nodes by Jacobi orthogonality and parity. Write \(D=S/2^{48}\) and let \(U\) be the integer lower bound on \(S\sqrt{1-x^2}\) throughout one bracket, taken at its right endpoint. The inequality \(|A'_j(x)|\le j/\sqrt{1-x^2}\) follows from the contractive recurrence. The single integer
\[
 E=4n+\lceil nDS/U\rceil
\]
therefore bounds every \(|S A_j(r)-\widehat A_j|\) at the unknown node inside the bracket, with \(\widehat A_j\) the stored center integer.

**Rational product errors.** Put \(e=(E+3D+5)/S\), which the verifier checks is below \(1/100\). Quantities in this paragraph are divided by \(S\). The stored \(b=(5r^2-1)/4,\ y=(r^2-1)/4\) differ from the true ones by less than \(e\), by differentiating the defining quadratics and allowing one rounding unit. The computed \(R=rA_{n-1}\) also has error below \(e\), since the center \(x\) has modulus at most one and \(D/S\) bounds its error. Its sign is decided. Each of \(\alpha b,\alpha y\) has error less than \(4e\), and each stored \(R\alpha b,R\alpha y\) has error less than \(8e\), since \(\alpha\le3,\ |R|\le1\) and \(1/S\le e/5\). Every \(D_{j,S}\) has error less than \(7e\) by its defining two or three terms. Each product \(D_{j,S}A_{n-j}\) has error less than \(11e\) using \(|D_{j,S}|\le3\); the unshifted product costs less than \(3e\). The three drift coefficients are added as integer multiples. Thus the error of any one of
\[
 RQ_0,\qquad RQ_1,\qquad RQ_2,\qquad RQ_{12}
\]
is strictly less than \(100He\), even for \(Q_2\), which uses both convolution sums. The program checks the same strict sign as \(R\) with this margin for every height, so division at the node is legitimate.
