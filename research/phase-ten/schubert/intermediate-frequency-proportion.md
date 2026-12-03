# One sixty-fourth of the rank from second height 3072

If \(K\ge3072,\ n\ge64K\), all \(H\le K\), all short-column counts and all finite independent nonnegative weights on \(1^p,2^q,H,K\) give \(n\) simple negative zeros. The former sufficient height at this ratio was \(6\cdot10^6\). The proof uses the positive increments beyond the [rank-\(256K\) starting region](short-proportion-256.md).

For \(1/2\le r\le63/64\), \(u=\sqrt{1-r^2}>1/6\). At each \(k\le K\), the monic comparison gives
\[
 |uV_i-\sin(i\theta)|<0.025 i/k \qquad (1\le i\le k).
\]
The amplitude bound is \((64/63)^{3/2}\), and \(\epsilon_k\le 4.5/(63^2 K)<0.000001\) since \(n-k\ge63K\). Use the same convex scaling in \(i/k\) as in the [proved angular estimate](outer-true-proportion.md).

At a new second row \(k>H,\ Y=ku\ge128,\ X=Hu\), every true physical group has a strictly positive increment. For empty and \(X\le17/20\), the small-first proof gives \(A_iV_i\ge5i/8\) and the adverse late covariance is at most \(1.025i/2\). This statement uses \(H\ge3\); the smaller first heights already belong to the all-height single theory. For \(X>17/20\) use the free increment bounds in units \(ru^2\). At \(X\le4\) the original free margin is \(0.0023X\) while the finite perturbation is at most \(0.025X(4/128+1/330)\), strictly smaller.

For \(4\le X\le22\), the early error coefficient satisfies
\[
 u\sum_{i\le H}(i/k)|A_i|
 \le \frac{4.5\sqrt X+1.72u}{Y}<0.18 .
\]
Indeed the integral of \(t\min(1,(9/4)t^{-3/2})\) through \(X\) is at most \(4.5\sqrt X\), and the right endpoint sum adds at most \(1.72u\). In this range the late coefficient is below \(104/128^{3/2}<0.072\). Their full perturbation is smaller than \(0.025(0.18+0.072)=0.0063\). The retained free margin is at least \(0.011\) up to \(16\) and at least \(0.026\) above it. For \(X\ge22\), the true early prefix in units \(ru^2\) is at least
\[
               1-\frac{3.61}{\sqrt X}
                -0.025(4.5/\sqrt{128}+1.72/128).
\]
The free main term is the Fejér bound \(2r-8\sqrt2/(\pi\sqrt X)\). The full late coefficient, including the reverse multiplier, is at most \(1.025(2X+60)/128^{3/2}\) through \(X=27\) and at most \(1.025(2/\sqrt{128}+60/128^{3/2})\) thereafter. On the first interval the early lower bound at \(22\) exceeds \(0.21\) and the late bound at \(27\) is below \(0.081\). On the second the early bound at \(27\) exceeds \(0.29\) and the late bound is below \(0.224\). This proves the empty increments. [Free main terms and late coefficients](free-all-to-finite.md)

For any of the three decorated increments the free early single prefix, including drifts, exceeds \(H/8\). Its early reverse change is at most
\[
            0.025\frac{H}{k}\frac{18}{ru}<0.9H/Y,
\]
using the [summable actual masks](short-proportion-512.md). Its adverse drift costs less than \(0.001H\). The late term involves \(F_k-F_iA_{k-i}\) summed over its admitted rows. The [free frequency estimate](free-frequency-cutoff.md) bounds its absolute coefficient before multiplication by \(uV_k\) by at most \(108H/Y^{3/2}\), allowing a factor two for the division by \(r\). The true late term thus costs at most \(1.025(108)H/128^{3/2}\). These losses sum to less than \(0.085H\). This proves the claimed increments, including the exceptional first-mask-only row in the combined short group.

Fix the rank. Up to \(k_0=\lfloor n/256\rfloor\), every true-node sign for every first height follows from the rank-\(256K\) theorem. If \(k_0<K\), every new \(k>k_0\) has \(Y> n/(256\cdot6)\ge K/24\ge128\). At each such \(k\) first advance all \(H<k\) by their proved increments and then use the exact equal-height identity at \(H=k\). This closes the three intermediate angular bands. The entire spectrum \(r\ge63/64\) was already covered at \(n\ge64K\) for every \(K\). [All outer angles](outer-true-proportion.md)

On \(0<r\le1/2\) one can directly use the original [central free-to-true error](finite-central-cutoff.md), valid here since \(K\le n/2\). For the empty group its loss is at most \((731\sqrt H+700)/64\), while the free value exceeds \(0.23(K-1)+1.27H-71\). The maximum of \(731\sqrt H/64-1.27H\) is below \(26\), by completing the square. At \(K\ge3072\) the margin follows. For a decorated group reduce the diagonal and subtract the loss \((510H+2500)/64\) from \([H^2+(K-63)H]/8-241.5\). The difference is already positive at \(H=3,K=3072\) and strictly increasing in both variables. This finishes the central spectrum and hence the full weighted row.
