# Central adjacent interlacing for arbitrary Schubert boards

**Theorem.** There is an absolute \(N\) such that for \(n\ge N\), adjacent Schubert \(Z\)-polynomials of ranks \(n,n+1\) strictly interleave in the fixed interval
\[
             \left|\frac{1+t}{1-t}\right|\le\frac1{1200},\qquad t<0.
\]
The same interleaving with the smaller row holds for \([Z_{n+1}(t)-(1+t)Z_n(t)]/t\). All roots in this interval are simple, and each of the three polynomials has \(2n\arcsin(1/1200)/\pi+O(1)\) roots there. The constants are independent of the number and heights of the columns and of nonnegative placement weights shared by the two ranks, with positive total weight in the old row and any additional nonnegative weights for new placements.

In fact the adjacent comparison works for any two independently chosen probability distributions on required positive times of the two Motzkin walks. In the normalized \(x\) coordinate it also works for \(F_{n+1}(x)-\lambda x F_n(x)\) for every \(0\le\lambda\le1\), where \(F_m\) denotes the average of the normalized Motzkin polynomials at rank \(m\). Thus the proof of central interlacing uses no structural restriction on the locations or numbers of positive marks. The earlier annulus theorem gives simplicity and near-centre spacing for individual rows. [General Schubert paper, Theorem 2](https://hexagonmath.org/2612.00869v1)

## A sector for the first-return amplitude

Use \(x=(z+z^{-1})/2\), \(s=z^2\), and \(p_m(s)=z^m F_m(x)\). These real polynomials have reversal degree \(m\). In \(p_m\) the first-return weights \(a_b(s)\) have the generating series
\[
 f_s(v)=\sum_{b\ge1}a_b(s)v^b=\tfrac12\bigl(1+d(s)v-\sqrt{(1-v)(1-sv)}\bigr),
 \qquad d(s)=(1+s)/2.
\]
At \(s=-1\) all the \(a_b\) are nonnegative and sum to \(1/2\), by \(f_{-1}(v)=(1-\sqrt{1-v^2})/2\).

Write \(c_j=[v^j]\sqrt{1-v}\) and \(b_M=\binom{2M}{M}/4^M\). The identities \(\sum_{j>M}|c_j|=b_M\) and \(\sum_{j=1}^M j|c_j|=M b_M\) follow from \(c_j=b_j-b_{j-1}\) for \(j\ge1\) and the binomial recurrence. In particular \(\sum_{j\ge0}|c_j|=2\). Also \(b_M\le(3M+1)^{-1/2}\) by induction using \(b_{M+1}/b_M=(2M+1)/(2M+2)\). For \(|s|\le1\) and \(\delta=|s+1|\le1/300\), these facts give
\[
 E:=\sum_{b\ge1}|a_b(s)-a_b(-1)|
 \le \tfrac14\delta+\sum_{j\ge1}|c_j|\min(j\delta,2)
 \le \tfrac14\delta+(600\delta+2)b_{600}<\tfrac1{10}.
\]
Thus \(\sum_b|a_b(s)|<3/5\) on this part of the closed disk.

Fix a mask and a finite interval of possible return times, starting at zero. Put \(A_s(i,j)=a_{j-i}(s)\) when \(i<j\) and arrival at \(j\) is allowed, and zero otherwise. If \(R_s=(I-A_s)^{-1}\), the total return generating amplitude from the left endpoint is \(S_s=(R_s\mathbf 1)_0\). In particular \(1\le S_{-1}\le2\). The row-sum norm satisfies \(\|A_s\|_\infty<3/5\) and \(\|A_s-A_{-1}\|_\infty\le E\). The resolvent identity with the nonnegative row of \(R_{-1}\) on the left gives
\[
 |S_s-S_{-1}|\le S_{-1}\,\frac{E}{1-3/5}<S_{-1}/4 .
\]
It follows that \(|\arg S_s|<1/3\), \(\Re S_s\ge3S_{-1}/4\), and \(|\Im S_s|\le S_{-1}/4\). The same holds for the reversed mask and for arbitrary truncation limits.

Take \(i\le\lfloor m/2\rfloor< m-j\) for the endpoints of the first-return segment straddling the midpoint. Put \(G_i(s)\) and \(H_j(s)\) for the individual returns through the mask and its reversal from their respective left endpoints. Let \(\Phi_m(s)\) be the average of the product of the two sums of these returns, over those two ranges and the given mask distribution. Each product has real part at least \(1/2\) and argument of absolute value less than \(2/3\). Thus \(\Re\Phi_m\ge1/2\), \(|\Phi_m|\le25/4\) and \(|\arg\Phi_m|\le2/3\), uniformly in \(m\). Write
\[
       B_m(s)=c(s)\Phi_m(s),\qquad c(s)=\frac{\sqrt{1-s}}{4\sqrt{\pi}}.
\]
On the arc \(|s+1|\le1/300\) one has \(|\arg c(s)|\le 1/300\), and \(|B_m|\) is bounded below by \(|c(s)|/2\).

## Counting and comparing the zeros

Uniformly on any closed subarc of \(|s+1|<1/300\), for \(s_0\) on the unit circle and \(|v|\le1\),
\[
 m^{3/2}p_m(s_0 e^{2iv/m})
 =B_m(s_0)+s_0^m e^{2iv}\overline{B_m(s_0)}+o(1).
 \tag{1}
\]
Here the error is uniform in the mask distribution. For clarity, the midpoint proof works on this arc using only the absolute contraction just proved. The binomial convolution for \(a_b\) gives \(|a_b(s)|\ll(1+b)^{-3/2}\) on \(|s|\le1\), by splitting at \(b/2\). A return entry at distance \(i\) is bounded by the sum of absolute products over compositions of \(i\). In a composition with \(k\) parts some part is at least \(i/k\). After fixing the other parts, its value is determined, so this contribution is \(O(k^{5/2}(3/5)^{k-1}(1+i)^{-3/2})\). Summing over \(k\) gives uniform \(O((1+i)^{-3/2})\) decay for \(G_i,H_i\). For \(s=s_0e^{2iv/m}\) outside the disk, reversal bounds each product by \(e^2\) times the corresponding bound inside it.

In the midpoint sum \(\sum_{i,j}G_iH_j a_{m-i-j}\), truncating to \(i,j\le R\) costs \(O(R^{-1/2}+m^{-1})\) after multiplication by \(m^{3/2}\). For the straddling segment of length at least \(m/4\), sum the two endpoint tails against its bound \(O(m^{-3/2})\). For a shorter length \(b\), both endpoints have index at least \(m/4-O(1)\) and there are at most \(b+1\) choices, giving a total cost \(O(m^{-1})\) after rescaling. For fixed \(i,j\) the binomial convolution for \(a_{m-i-j}\), split near its two endpoints, gives
\[
 m^{3/2}a_{m-i-j}(s_0e^{2iv/m})
 =c(s_0)+s_0^{m-i-j}e^{2iv}\overline{c(s_0)}+o(1).
\]
The middle convolution tail again costs \(O(R^{-1/2})\) when the binomial endpoints are both farther than \(R\). The short returns converge uniformly to their values at \(s_0\), and \(s_0^{-i-j}G_i(s_0)H_j(s_0)=\overline{G_i(s_0)H_j(s_0)}\) by reversal. Letting \(R\) grow establishes (1), including for masked averages. [Midpoint expansion](../../../../papers/editions/schubert-general/schubert-general.tex#L190)

For the normalized row difference use \(m=n+1\) and \(p_m(s)-\lambda d(s)p_{m-1}(s)\). It has reversal degree \(m\), since \(d(s_0)=s_0\overline{d(s_0)}\) on the circle. Formula (1) holds for it with amplitude
\[
 B_m(s_0)-\lambda \left(\frac m{m-1}\right)^{3/2}d(s_0) B_{m-1}(s_0).
\]
For \(m\ge3\) the subtracted term has modulus at most \(1/24\) times \(|B_m(s_0)|\) on the arc, using \(|d(s_0)|\le1/600\), the bound \(25/4\) on \(|\Phi|\), and \(|\Phi|\ge1/2\). Its amplitude is bounded away from zero and has argument of absolute value at most \(2/3+1/300+1/23<18/25\). This argument bound also applies to each individual row.

Write \(s_0=e^{2i\xi_{m,k}}\), where \(\xi_{m,k}=(k+\tfrac12)\pi/m\) has \(|\cos\xi_{m,k}|\le1/1000\). Then \(s_0^m=-1\). On \(|v|=3/4\) the comparison function in (1) is bounded away from zero uniformly, since its unique zero in the disk is \(v=\arg B\), with \(|\arg B|<18/25\), and its other zeros differ by nonzero integer multiples of \(\pi\). Rouché gives one simple zero in this disk. Reciprocal conjugation sends \(v\) to \(\bar v\), so the zero is real. The real-angle version of (1) excludes zeros in the desired interval outside these cells: any \(m\theta\) at least \(3/4\) from the half-integer grid has \(|\cos(m\theta-\arg B_m(e^{2i\theta}))|\) bounded below. This applies equally to the difference amplitude. The cells meet the stated interval if and only if their centres do up to \(O(1)\) boundary cells, which gives the root count.

The central rank-\(n\) centre \(\xi=\xi_{n,k}\) lies between the two rank-\((n+1)\) centres of indices \(k\) and \(k+1\), at distances \(\xi/(n+1)\) and \((\pi-\xi)/(n+1)\). In this fixed neighbourhood these distances exceed \(1.56/(n+1)\), while the two cell radii sum to \((3/4)(1/n+1/(n+1))\). Hence the cells strictly alternate for all sufficiently large \(n\), as do their single roots. Truncating this alternation to the stated interval allows either row to start or end it. The increasing-angle coordinate maps monotonically to the negative real axis by \(t=-\tan^2(\theta/2)\), so preserves alternation.

For Schubert rows, let \(w_m\) be the total placement weight used to normalize \(F_m\). The old placements carry over to the new row and any new ones are nonnegative, so \(0<w_n\le w_{n+1}\). Then \(F_{n+1}-(w_n/w_{n+1})xF_n\) is the \(x\)-transform of the unnormalized row difference divided by \(w_{n+1}\). The factor \(1/t\) is nonzero throughout the central interval. The normalized result therefore gives the claimed strict interleaving and simplicity.
