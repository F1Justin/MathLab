# A real-rooted interval for every finite Gamma window

Fix integers \(j\ge2\) and \(M\ge j\). There is an explicit \(b(M,j)>0\) such that, simultaneously for all \(1\le n\le M\) and \(0<\kappa\le b(M,j)\), the row \(R_{n,j}^{(\kappa)}\) has simple negative zeros and strictly interlaces each later row up to shift \(j\) within this range. We use the orientation in which the later row has the larger rightmost zero. Constants satisfy the usual empty-root convention. Here \(n,j\) can be arbitrarily large; the small-shape bound depends on them.

## The circle limit

Write \(b\) for the total number of blocks of a labelled partition and \(k\) for the number of blocks of size at least \(j\). Set
\[
S_n(\kappa,x)=\kappa^{n-1}R_{n,j}^{(\kappa)}(j!x/\kappa^{j-1})
=\sum_{\pi}(j!)^k x^k\kappa^{n-b-(j-1)k}\prod_{i=1}^{b-1}(\kappa+i).
\]
Every exponent is nonnegative. At \(\kappa=0\) precisely the partitions into singletons and \(j\)-sets survive. Counting them gives
\[
S_n(0,x)=(n-1)!C_n(x),\qquad
C_n(x)=\sum_{k=0}^{\lfloor n/j\rfloor}
\frac{n}{n-(j-1)k}\binom{n-(j-1)k}{k}x^k.
\]
For \(n\ge j\) this counts tiles of length \(j\) and singletons on a circle with \(n\) labelled positions. A tile has a distinguished start, including when its length is the circumference. To count a configuration with \(k\) long tiles, choose a tile boundary as origin, order the \(n-(j-1)k\) tiles, and remove the distinguished boundary. This gives the displayed coefficient.

Set \(C_0=j\), an auxiliary initial value, and \(C_1=\cdots=C_{j-1}=1\). Then \(C_n=C_{n-1}+xC_{n-j}\) for \(n\ge j\). For example, its generating series is \((j-(j-1)z)/(1-z-xz^j)\), as follows by taking the logarithmic derivative of \(1-z-xz^j\), or by the coefficient formula.

We prove the strict \(j\)-window for \(C_n\) by induction on the later index. For \(m<j\) and \(1\le h\le j\) the later degree is at most one. For \(m\ge j\),
\[
C_{m+h}=C_m+x\sum_{a=1}^h C_{m+a-j}.
\]
At each simple negative root \(z\) of \(C_m\), the ratios \(C_{m+a-j}(z)/C'_m(z)\) are positive by the earlier window and leading-coefficient signs, except that the last term vanishes when \(a=j\). The first term is always strict. Consequently \(C_{m+h}(z)/C'_m(z)<0\). The sign at zero, alternation at these roots and, at a degree increase, the leading sign at minus infinity give the entire later row and the asserted strict interlacing. Initial rows of degree one have strictly positive leading and constant coefficients. This proves simplicity, and strictness persists for every sufficiently small positive \(\kappa\) on any fixed finite window.

## A certified nonzero parameter for row 18,420

Put \(D=\lfloor M/j\rfloor\), \(L=\lceil\log_2 M\rceil\), and
\[
E=1+2D\big(\lceil\log_2(2D)\rceil+M(1+2L)+L\big),\qquad b(M,j)=2^{-E}.
\]
Each \(S_n\) has nonnegative integer coefficients in both variables. Its coefficient 1-norm is at most \(T=2^M(M!)^2\). Indeed at \((1,1)\) the sum of \(b!\) is at most \(n!2^{n-1}\) by sorting each block of an ordered partition and recording the cuts in the resulting permutation. Also \((j!)^k\le n!\).

Take the resultant in \(x\) of two nonconstant rows at shifts at most \(j\), or of a row with its derivative. In the latter case a linear row may simply be omitted. Its constant coefficient in \(\kappa\) is a nonzero integer by the circle theorem. Its coefficient 1-norm is at most \((2D)!(MT)^{2D}\), by the permutation formula for a Sylvester matrix. The leading and constant coefficients of every row stay positive. For \(0\le \kappa\le 2^{-E}\), the total contribution of the nonconstant terms to any resultant is at most \(1/2\), using \(M!\le M^M\) and \((2D)!\le (2D)^{2D}\). No repeated or common zero can occur on this interval. Continuity and the fixed degree and endpoint signs prove the quantitative theorem.

For \(j=9,M=18429\), \(E=2339008645\). In particular all 2,046 roots of row 18,420 are simple and negative at every \(0<\kappa\le2^{-2339008645}\). This deliberately coarse bound supplies a certified all-real starting point independent of numerical root isolation. The phase-eight certificate has nonreal roots for all \(\kappa\ge20\,000\,000\). Hence at least one positive parameter is a boundary of the all-real component adjoining zero; there the row has a repeated negative root, by closedness of real-rootedness, positive leading and constant coefficients and openness at simple roots. Identifying that boundary with a particular local collision requires control of the other roots.

For any fixed row, the real-rooted set on the positive shape axis has finitely many interval or point components: the nonzero integer discriminant of the scaled row has only finitely many positive roots and the real root count is locally constant elsewhere. This gives no monotonicity assertion. A common lower bound in \(\kappa\) independent of \(M\), in particular the entire interval through 1, remains open.
