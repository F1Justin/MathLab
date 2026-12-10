# Localizing adjacent Schubert collisions at proportional column heights

Use the rank-\(n\) normalized Schubert polynomial \(F_n(x)\) with \(x=(1+t)/(1-t)=\cos\theta\). In an empty-row extension the mask weights of the two ranks agree. Appending a nonempty row keeps the old placements and can add placements with a mark at time \(n\).

**Endpoint theorem.** For every \(n\ge1\), arbitrary shared nonnegative weights on old masks, and arbitrary nonnegative weights on the new masks containing \(n\), one has
\[
 F_{n+1}(x)<xF_n(x)
 \qquad\left(\frac{n}{\sqrt{n^2+4}}\le x<1\right).
\]
Thus there is no common root in either corresponding endpoint region, for any numbers or heights of the columns. The empty-mask weight is one.

**Proportional-height theorem.** Fix \(0<\eta<1\). There is \(M_\eta<\infty\) such that a common root in \((-1,1)\) of the empty-row pair for \(1^p,2^q,H,K\), \(H\le K\le(1-\eta)n\), must have \(x\ne0\) and satisfy
\[
 \frac{2}{n}<\frac{\sqrt{1-x^2}}{|x|},\qquad n\sqrt{1-x^2}<M_\eta .
\]
The bounds are uniform in the short columns and nonnegative selected-column-set weights shared across feasible placements. Any first loss of strict interlacing along a weight ray occurs inside this bounded window in the scaled endpoint angle. For \(n\ge21\) the lower boundary can be replaced by \(n\tan(\min(\theta,\pi-\theta))>2\sqrt{w_n}\) from the [sharp comparison](sharp-endpoint-comparison.md).

**Fixed-board bound.** For a fixed board of height \(h\), let \(H(s)\) be its boundary polynomial, \(M=\min_{|s|=1}|H(s)|>0\), and \(D=\sum_J 2^{|J|}w_J\). If \(H\) has no zeros in the closed disk, strict interlacing of ranks \(m-1,m\) and strict interlacing of the row difference with the smaller row hold as soon as
\[
                  m-h-1\ \ge\ 40(h+1)D/M .
\]
The dependence on \(h+1\) and \(D/M\) is linear in both quantities. If \(H\) has zeros inside the disk and no boundary zeros, the same comparison gives eventual strict alternation of the real roots once the fixed-board complex zero count applies.

## A deletion on paths ending with a descent

Use the [normalized Motzkin formula](../../../priority-frontier/schubert/rook_jacobi.md#common-interlacing-for-three-board-rows). For \(x>0\) put \(z=(1-x^2)/(4x^2)\). A path of length \(n+1\) with \(k\) up-steps and \(k\) down-steps contributes \(x^{n+1}(-z)^k\). For a mask \(J\subseteq[n]\), let \(b_{J,k}\) count its admissible paths that end in a down-step. When \(n\notin J\), all other paths end in a horizontal step at zero and are exactly the extensions of rank-\(n\) paths of the same mask. When \(n\in J\), positivity at time \(n\) forces the final down-step. Consequently \(x^{-n-1}(F_{n+1}-xF_n)\) is the sum with the given nonnegative weights of the polynomials \(\sum_{k\ge1}b_{J,k}(-z)^k\).

Erase the horizontals of a counted path with \(k+1\) up-steps. Its Dyck word consists of \(c\) primitive excursions. One may turn any of its \(k+1-c\) nonouter matched up–down pairs into two horizontal steps at their original times. This lowers the height on that interval by one while leaving it positive there. One may also flatten the last down-step of any primitive excursion and the first up-step of the next, which raises the intervening height by one. These are \(c-1\) further deletions. All \(k\) keep the final down-step and preserve positivity at all marks. Conversely, a \(k\)-pair path has at most \(2\binom{n+1-2k}{2}\) ways to replace two horizontal steps with one up-step and one down-step. Double counting gives
\[
 k b_{J,k+1}\le 2\binom{n+1-2k}{2} b_{J,k}
\]
when \(2k\le n+1\), with zero binomial coefficient if fewer than two horizontal steps are available. For \(0<z\le1/n^2\) the absolute terms in the alternating sum decrease strictly up to the last positive term, since \(2\binom{n-1}{2}<n^2\). Also \(b_{J,1}=\min J>0\) for nonempty \(J\), and \(b_{\varnothing,1}=n\). Group the terms in pairs starting with the negative term. This proves the strict sign. The other endpoint follows from \(F_m(-x)=(-1)^m F_m(x)\).

## Transfer across a proportional number of cuts

Set \(m=n+1\), \(u=\sin\theta\), \(a=e^{i\theta}\). Use the [common Jacobi basis](../../../priority-frontier/schubert/adjacent_tail.md) for the two ranks. Write the row expansion as \(F_j=\sum_{k=0}^h c_k A_{j-k}\) for \(j=n,n+1\), where \(h\) is the largest mark, \(A_j=P_j^{(1,1)}(x)/(j+1)\), and the cut coefficients \(c_k(x)\) agree. If \(C=\sum_k c_k B_{m,k}\) and \(V=\sum_k c_k B_{m,k+1}\), the rows of ranks \(m,m-1\) are the real parts of \(U_m\overline C,U_m\overline V\), respectively. Their common free amplitude is \(L=\sum_k c_k a^k\).

The vector \(P_k=(B_{m,k},Q_k)\), \(Q_k=(xB_{m,k}-B_{m,k-1})/u\), starts at \(P_1=(a,ia)\). It advances by a stretch by \(1+3/(m-k)\) of the second coordinate followed by rotation. Take \(n\ge2/(1-\eta)\) so \(h\le\max(2,K)\le(1-\eta)n\). The product of stretch norms through \(h+1\) is bounded in terms of \(\eta\), since \(m-k\ge\eta n\) for all the stretches. Telescoping against the unstretched vector gives
\[
 \|P_k-(a^k,ia^k)\|\ll_\eta k/n,\qquad
 |B_{m,k+1}-aB_{m,k}|\ll_\eta uk/n\quad(k\ge1).
\]
The second bound follows from \(B_{m,k+1}-aB_{m,k}=u[(1+3/(m-k))Q_k-iB_{m,k}]\). For index zero the difference is zero. It suffices to consider \(0\le\theta\le\pi/2\) by parity.

## Errors relative to the free groups

Group the choices of columns as in the [linear-rank argument](../../linear-rank-interlacing/schubert/linear-rank-interlacing.md#a-transfer-bound-relative-to-each-free-group). For each nonempty group \(G\), let \(I_G=-\operatorname{Im}H_G(a^2)\). For \(x\ge x_0>0\), that argument supplies the following positive margins.
\[
 \begin{array}{ll}
 I_G\gg u\,\#G &\text{short decoration, counting placements with multiplicity},\\
 I_G\gg u\min(H^2,u^{-2}) &\text{one undecorated column of height }H,\\
 I_G\gg uK\min(H^2,u^{-2}) &\text{two undecorated columns of heights }H,K .
 \end{array}
\]
Heights one and two are treated as short. Below the small-angle cutoff in the cited argument, the margins follow from \(H_J(a^2)=-iu\min J+O(hu^2\min J)\) for each mask. This is the [first-mark expansion](../../linear-rank-interlacing/schubert/linear-rank-interlacing.md#endpoint-control-at-linear-rank).

For \(\mathcal E\) equal to either per-group error \(C-L\) or \(V-aC\), put \(s_*=1\) or \(s_*=u\), respectively. The bounds above weight a coefficient at cut \(j\ge1\) by \(O_\eta(s_*j/n)\). Throughout this estimate \(nu\ge1\).

- A decorated mask starts at time at most two. Its cut coefficient is \(O(1/j)\) by the [prefix bound](../../short-height-interlacing/schubert/short-height-interlacing.md#transfer-uniform-in-the-weights). Thus \(|\mathcal E|/I_G\ll_\eta s_* /(nu)\).
- For a single undecorated column the cut coefficients have modulus at most \(O(b_j)\), where \(b_j=(1+ju)^{-3/2}\) by the [Jacobi envelope](../../../phase-nine/schubert/large-rank-theorem.md#3-growing-heights-outside-the-bounded-index-upper-edge). If \(Hu\le1\), summing \(j\le H\) costs \(O(H^2)\). Otherwise \(\sum_{j\le H} j b_j\ll\sqrt H/u^{3/2}\). Dividing by the margin gives \(|\mathcal E|/I_G\ll_\eta s_*(nu)^{-1/2}\) in both cases.
- For an undecorated pair, a mask \(i<j\) has cut coefficients \(-A_i\) and \(-(A_j-A_iA_{j-i})\). If \(Hu\le1\), the first-cut sum weighted by \(i\) is \(O(KH^2)\). The covariance bound \(|A_j-A_iA_{j-i}|\ll iu b_j\) in the linear-rank argument gives a second-cut sum \(O(H^2u\sum_{j\le K}j b_j)\). For \(Ku\le1\) the sum of \(j b_j\) is \(O(K^2)\). For \(Ku\ge1\) it is \(O(\sqrt K/u^{3/2})\). Dividing the two sums by the free margin gives \(O(1/u)\) before the factor \(s_*/n\). If \(Hu\ge1\), sum the envelopes on \(i b_i+j b_j+j b_i b_{j-i}\). The first two sums are \(O(K^{3/2}u^{-3/2})\). The convolution is \(O(\sqrt K u^{-5/2})\), by splitting \(j=i+(j-i)\) and using \(\sum_j b_j=O(1/u)\). Dividing by \(I_G\gg K/u\) gives \(O(\sqrt{n/u}+1/u)\). Hence again \(|\mathcal E|/I_G\ll_\eta s_*(nu)^{-1/2}\).

On \(x\ge x_0\) the \(I_G\) sum with the given nonnegative weights to \(-\operatorname{Im}L\le |L|\). For the central interval choose \(x_0>0\) sufficiently small that every free mask has real part at least \(1/4\) by the [center estimate](../../short-height-interlacing/schubert/short-height-interlacing.md#the-rest-of-the-spectrum). Every cut coefficient of a mask with at most four marks is \(O((1+j)^{-3/2})\) in this interval. Each product in its cut expansion has a segment of length at least \(j/4\), to which the Jacobi envelope applies. The per-mask errors are now \(O_\eta(s_*/n)\), and the total weight is controlled by \(\operatorname{Re}L\). On both intervals,
\[
 |C-L|\ll_\eta \frac{|L|}{\sqrt{nu}},\qquad
 |V-aC|\ll_\eta \frac{u|L|}{\sqrt{nu}}.
\]
For \(nu\ge M_\eta\), choose \(M_\eta\) so the errors relative to \(|L|\) are at most \(1/4\) and \(u/4\), respectively. Here \(L\ne0\) by the free group margins or the center estimate. It follows that
\[
 \operatorname{Im}(V\overline C)\ge u|C|^2-|V-aC||C|>0 .
\]
Therefore \(C,V\) are independent as real vectors and cannot both be orthogonal to the nonzero \(U_m\). At \(x=0\) the even row is nonzero at every rank, since the paths with a nonzero contribution all have the same number of up-steps and the empty mask contributes a positive count. Along a ray from the empty weights, a first failure of strict interlacing forces a common root because the leading coefficients stay positive, the endpoint values are fixed, and at first contact the ordered rows still weakly alternate.

## An effective comparison for a fixed board

For \(m\ge10(h+1)\), the stretch product gives \(\|P_k\|\le2\sqrt2\). Telescoping against the rotations alone gives
\[
 \|P_k-(a^k,ia^k)\|\le\frac{9k}{m-h-1},\qquad
 |B_{m,k+1}-aB_{m,k}|\le\frac{16(k+1)u}{m-h-1}.
\]
For the second inequality use Cauchy–Schwarz on the difference of the coordinates and add the extra stretch, of modulus at most \(6\sqrt2/(m-h-1)\) in units of \(u\). The second bound includes index zero. Each \(\sum_k|c_k(x)|\le D\), since the cut products have modulus at most one. Thus \(|C-L|\le9(h+1)D/(m-h-1)\) and \(|V-aC|\le16(h+1)uD/(m-h-1)\). With the stated bound, \(C\) is homotopic to \(L=H(a^2)\) through nonvanishing curves that agree at the endpoints, and \(\operatorname{Im}(V\overline C)>0\) in the interior.

In the disk-zero-free case the argument of \(U_m\overline C\) increases by \(m\pi\) in total. Its successive half-integer levels give \(m\) distinct real zeros in order, exhausting the degree. At the \(j\)-th of them in increasing angle, the sign of \(\Re(U_m\overline V)\) is \((-1)^{j-1}\), by the positive determinant. Hence \(F_{m-1}\) has its full degree of zeros between those of \(F_m\). The same sign proof applies in the winding case once the [fixed-board count](../../../priority-frontier/schubert/rook_jacobi.md#winding-criterion-for-every-fixed-board) supplies the counts for both rows. For the disk-zero-free case the row difference evaluates to \(Z_m(t)/t\) at the zeros of \(Z_{m-1}\) and its degree is at most \(m-2\). This gives its strict interlacing as well.
