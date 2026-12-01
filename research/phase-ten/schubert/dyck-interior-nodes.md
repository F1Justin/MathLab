# Signed finite-degree tests at later Jacobi nodes

**Theorem.** For every $1\le H\le K<n$ and every present mixed group, the board $1^p,2^q,H,K$ has a strictly positive node quotient at the second largest positive Jacobi node for $n\ge4$, and at the third largest for $n\ge6$. Together with [the largest-node theorem](dyck-degree-reduction.md), this proves the signs at the first $\min(3,\lfloor n/2\rfloor)$ positive Jacobi nodes counted from the right, in every rank. Arbitrary independent nonnegative column weights are allowed, and any effective positive weight gives the strict full-board signs.

Order the positive Jacobi nodes from largest to smallest and put $d_i=n(n+3)(1-r_i^2)$, $\Lambda=n(n+3)$. At the $i$th node the sign of $A_{n-1}(r_i)$ is $\sigma_i=(-1)^{i-1}$ by positive leading coefficient and strict interlacing. Thus the polynomial whose positive sign is required is $\sigma_i[-F/(r^n z)]$, where $z=d_i/[4(\Lambda-d_i)]$. The Motzkin coefficients $T_p$ from [the first-node proof](dyck-degree-reduction.md) are independent of $i$.

At the second positive node a depth of **13 up-down pairs** suffices for relative truncation error below $1/60000$ at every rank $n\ge20$ whenever $d_2\le60$. Indeed $n^2 z\le15$ for $n\ge20$ and $d\le60$. For $a_p=C_p15^{p-1}/(2p-2)!$ the ratios are decreasing and $a_{14}/(1-a_{15}/a_{14})<1/60000$, directly by multiplying the integer factors. The [checker](check_dyck_gap_cone.py) verifies this rational inequality on each run. The first omitted term itself bounds no signed quantity from below without a tail estimate; the stated absolute bound works for every allowed nonnegative aggregation of marked sets.

For general depth $D$ and sign $\sigma$, let $w_p=60000\sigma-\mathbf 1_{p=1}$. With $l=0,\ldots,D-1$ the numerator of the conservative lower bound has coefficient of $d^l$
\[
       (-1)^l\Lambda^{D-1-l}\sum_{p=1}^{l+1}
                            w_p4^{D-p}\binom{D-p}{l-p+1}T_p.
\]
The positive cleared denominator is $60000[4(\Lambda-d)]^{D-1}$. At the second node all $w_p$ are negative. This sign reversal is necessary when moving inwards from the largest node. The gap variables still enter in degree at most $2D+2$.

For $n\ge20$ the first $d$ is below 15. The third, when present, is above 60. To see the latter let $M=n+3/2$ and use the Jacobi equation in the angular variable, with frequency squared $M^2-3/(4\sin^2\theta)$. Sturm comparison gives first angle larger than $\pi/M$ and successive gaps at least $\pi/M$. Thus $\theta_3>3\pi/M$. Here $3\pi/M<1/2$ and $\Lambda/M^2>99/100$, so $d_3\ge(99/100)(23/24)^2\,9\pi^2>60$ by $\sin x\ge x-x^3/6$. Therefore two opposite anchor signs at $30<d_-<d_+\le60$ with the correct orientation isolate exactly the second node. Exact upper/lower anchor signs follow from the even/odd truncations of the unmarked Dyck series. Their tails decrease beyond the truncation order since successive ratios are at most $15/[(p+1)(p+2)]$. Clearing denominators and taking Newton coefficients in the rank supplies a one-variable test valid throughout any asserted rank cone.

The [second-node run](../verification/dyck-second-cones.json) used $D=13$, $47\le d\le197/4$, and the three cones where at least one of $H-3,K-H,n-K-1$ is at least eight. All twelve combinations of cone and original grouped test passed, including the exact anchor endpoint signs. The [independent edge brackets](finite-edge-brackets.md) give the same second-node isolation. If all three gap variables are at most seven, then $n\le4+3\cdot7=25$ and $K\le24$. Every such case is contained in the existing [all-node bounded-height theorem](double-large-height.md). The same theorem handles $n<20$, the rank floor of the spectral check, and the single-column result absorbs a height below three. This proves the theorem.

At the third node $\sigma_3=1$. The [third-node run](../verification/dyck-third-cones.json) uses the same three translations by eight, now at $95\le d\le104$ with $D=17$. At ranks $n\ge20$ the bound $n^2z\le2600/89$ follows by minimizing $1+3/n-104/n^2$ at one of $n=20,\infty$. The recorded rational first-omitted-term bound is below $1/60000$. The rank Newton tests put opposite anchor signs at the two endpoints. Every second-node parameter is below $197/4$ and every fourth-node parameter above 154 in this rank range, by [the independently proved brackets](finite-edge-brackets.md), so this is precisely the third node. All four groups pass on all three cones. Their finite complement and the ranks below twenty are covered by the same all-node bounded-height theorem. This completes the third-node assertion.

## Isolation and truncation at arbitrary index

For $1\le i\le\lfloor n/2\rfloor$, $M=n+3/2$, and $\theta_i=\arccos r_i$, one has the disjoint bounds
\[
                  \frac{i\pi}{M}<\theta_i<\frac{(i+1/2)\pi}{M}.     \tag{1}
\]
For a direct proof compare the Jacobi equation with $y''+(M^2-V)y=0$ for $V=0$ and $V=2/\theta^2$. On $0<\theta\le\pi/2$, $0<3/(4\sin^2\theta)<2/\theta^2$ since $\sin\theta\ge2\theta/\pi$ and $3\pi^2<32$. The three regular solutions behave as positive multiples of $\theta,\theta^{3/2},\theta^2$ at zero. For the continuous phase $\phi=\arg(y'/M+\mathrm i y)$ starting at zero, $\phi'=M-(V/M)\sin^2\phi$. At small positive $\theta$ the respective phases are asymptotic to $M\theta,(2/3)M\theta,M\theta/2$, so comparison of the scalar equations preserves their ordering up to $\pi/2$. At a zero the crossing velocity is $M$. The regular solution for the highest potential is $\sin(M\theta)/(M\theta)-\cos(M\theta)$, whose $i$th positive zero solves $\tan t=t$ in $(i\pi,(i+1/2)\pi)$. The zero of the free solution is $i\pi$. They give (1); all the displayed upper-angle endpoints are below $\pi/2$ for the admissible $i$.

For any $m\ge1$ and $n\ge4m^{3/2}$ the first $m$ parameters satisfy the rank-independent brackets
\[
             \pi^2(i-1/4)^2<d_i<\pi^2(i+1/2)^2\qquad(1\le i\le m).
                                                                    \tag{2}
\]
The upper bound is immediate. On the lower side use (1), $\Lambda/M^2=1-9/(4M^2)$ and $\sin t\ge t-t^3/6$ to obtain $d_i>\pi^2i^2[1-(9/4+\pi^2 i^2/3)/M^2]$. The subtracted fraction is at most $67/(192i)<1/(2i)-1/(16i^2)$ by $M^2\ge16i^3$. This gives (2) with positive gaps between adjacent brackets.

**Uniform truncation theorem.** For every positive node index $i$, every rank with that index, and every nonempty mark set or nonnegative aggregation, the relative tail in (1) of the [Dyck reduction](dyck-degree-reduction.md) is below $1/60000$ after $12i$ up-down pairs. The normalization is the first Dyck count $T_1$. For absolute relative tolerance $2^{-b}$ with any integer $b\ge0$, it suffices to retain $12i+2b$ pairs. These are sign-test degrees; positivity at indices greater than three still requires control of the finite polynomial.

Indeed if $n<8i$, the path can contain fewer than $4i$ up steps and the truncation is exact. For $n\ge8i$, (1) and $\pi<22/7$ give $n\theta_i<(33/7)i$, $\theta_i<33/56$ and $\cos\theta_i>4/5$. Therefore $n^2z=n^2\tan^2\theta_i/4<9i^2=:B$. Bound the tail by the sum of
\[
 a_p=\frac{(2p)(2p-1)B^{p-1}}{p!(p+1)!}
        \le\frac{4p}{B}\left(\frac{\mathrm e^2 B}{p^2}\right)^p
        \le\frac{4p}{9i^2}2^{-p}\quad(p\ge12i),
\]
using $p!\ge(p/\mathrm e)^p$ and $\mathrm e^2<8$. Their successive ratios are $(2p+1)B/[p(2p-1)(p+2)]<1/10$ for $p\ge12i$. If $i\ge2$, the first omitted $p=12i+1\ge25$ has $4p/(9i^2)\le25/9$, so the tail is less than $(10/9)(25/9)2^{-25}<1/60000$. For $i=1$, the exact first omitted term is $C_{13}9^{12}/24!$; multiplying by $10/9$ still gives less than $1/60000$. For the stated precision bound use $p=12i+2b+1$ and $p\le2^{p/2}$. This proves both uniform estimates.

## Executable certificate at a prescribed index

Given rational $d_-<d_+$ isolating a candidate index and an actual rank floor $N$, the checker can use the improved value
\[
 B=\frac{d_+}{4\min(1,1+3/N-d_+/N^2)} .
\]
The denominator must be positive. Its validity follows by writing $n^2z=d/[4(1+3/n-d/n^2)]$. The quadratic $1+3s-d_+s^2$ attains its minimum on $0\le s\le1/N$ at an endpoint. The checker chooses a truncation depth from the rational first omitted term divided by $1-a_{D+2}/a_{D+1}$ as soon as this quantity falls below $1/60000$. Its unmarked odd/even truncations separately check the two proposed anchor signs. For indices three through five, the independently verified neighboring-node windows allow $N=20$. For higher indices the default floor $N\ge4(i+1)^{3/2}$ gives index isolation by (2), using rational upper and lower bounds for $\pi$ from the alternating Machin formula. These options include a spectral-only check before the gap calculation.

When a coefficient is negative only at unphysical low gap degrees, there is an additional exact lower-bound certificate. With $B_\alpha=\prod_{j=1}^3\binom{X_j}{\alpha_j}$ and a known integer floor $X_1+X_2+X_3\ge q$, one has
\[
      \sum_j(\alpha_j+1)B_{\alpha+e_j}
                 =(X_1+X_2+X_3-|\alpha|)B_\alpha.
\]
For $c<0$ and $|\alpha|<q$ this gives $c B_\alpha\ge[c/(q-|\alpha|)]\sum_j(\alpha_j+1)B_{\alpha+e_j}$. Apply this only to negative coefficients in increasing total degree, separately in each Bernstein coordinate of $d$. Every replacement is a lower bound for all physical lattice points. A common product of the positive integer denominators makes the computation integral. Nonnegativity at the end suffices for each present group by the strict relative tail bound and $T_1>0$. The recorded second-node cones already had nonnegative initial coefficients at the three translations by eight.
