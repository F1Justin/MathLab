# An upper Jacobi frequency cutoff of 20,000

Let \(r=\cos\theta\) be a positive zero of \(A_n\), and let \(u=\sin\theta\). For every \(1\le H\le K<n\) with \(Ku\ge20\,000\), all physical mixed groups of \(1^p,2^q,H,K\) have the strict outward sign, with independent finite nonnegative weights on every column. This replaces the cutoff \(Ku\ge10^6\) by \(Ku\ge20\,000\) and holds for the entire range of \(Hu\). For \(r\le1/2\) it follows from the [central theorem](central-prefix-legendre.md), since \(n>Ku\ge20\,000\). Assume below that \(r\ge1/2\).

Put \(\nu=nu>20\,000,\ X=Hu,\ Y=Ku\). We use \(V_d=A_{n-d}/A_{n-1}=\gamma_d(U_{d-1}+E_d)\), the [mixed pair formula](../../../phase-nine/schubert/two-flag-theorem.md), and the [upper Jacobi envelopes](../../../phase-ten/schubert/free-frequency-cutoff.md)
\[
 |A_j|\le 1,\quad |A_j|\le(9/4)(ju)^{-3/2},\quad
 \sum_{j\ge1}|A_j|<5.2/u.
\]

## Reverse estimates

The orthonormal-state error per reverse step is bounded by \(b_k+e_kr/u\), \(k=n-d\), as in the [original upper cutoff](../../../phase-ten/schubert/finite-upper-frequency.md). For \(d\le n/2\), the coefficient bounds \(e_k<3.2/n^2,\ b_k<7/n^3\) imply a step bound \(3.3/(n^2u)\) at the present \(n\). Telescoping the product against the exact rotation gives an error below \(3.3d\exp(3.3d/(n^2u))/(n^2u)\) in the normalized state. Its second coordinate gives
\[
 |E_d|<3.4d/(n^2u^2),\qquad u|V_d|<2.9
 \qquad(d\le n/2).
\]
Here \(\gamma_d<2.83\). For \(d\le2n/3+2\), use \(e_k<7.1/n^2,\ b_k<22/n^3\) and \(\gamma_d<5.4\) from the [longest-piece estimates](../../../phase-ten/schubert/finite-central-convolution.md). The resulting state norm is bounded by \(\exp(7.2d/(n^2u))\), giving \(u|V_d|<5.5\). In the same range the norm of the exact unnormalized state \(w_d=(rV_d-V_{d-1},u V_d)\) is at most \((1-d/n)^{-3}<28\) by the [stretch product](../../../phase-ten/schubert/angular-two-cut.md). Since
\[
 V_{d+1}=rV_d+(1+3/(n-d))w_{d,1},
\]
the triangle inequality gives \(|V_{d+1}-V_d|<34\) and \(|V_d-rV_{d+1}|<34\) wherever the indicated states are used. Indeed \((1-r)/u\le1\), \(u\le1\), and \(5.5+28(1+3/(n-d))<34\).

## Empty prefixes

Let \(S_{D,n}=\sum_{j\le D}A_jV_j/r\) and let \(S_D^*\) be its free value with \(V_j=U_{j-1}\). The [free Fejér formula and the beta integral](../../../phase-ten/schubert/free-frequency-cutoff.md), together with the [free upper bound](../../../phase-ten/schubert/finite-upper-frequency.md), give
\[
 0\le u^2S_D^*<3.54,\qquad
 |2-u^2S_D^*|<7.3/\sqrt{(D+1)u}\quad(D\ge1).
\]
For the second bound at \(Du\ge1\), split the integral at \(1/(2(D+2)u)\), keeping \(D+2\) in the denominator of the integration-by-parts estimate. The resulting bound is \(8\sqrt2/(\pi r\sqrt{(D+2)u})\). At \(Du<1\) the upper and lower bounds in the first inequality suffice.

For \(1\le D\le n/2\), put \(d_j=2-u^2 S_j^*\). Abel summation, using \(\gamma_1=1\), gives
\[
 u^2(S_{D,n}-S_D^*)=-(\gamma_D-1)d_D+
       \sum_{j<D}(\gamma_{j+1}-\gamma_j)d_j+\varepsilon_D ,
 \qquad |\varepsilon_D|<87\sqrt{Du}/\nu^2 .
\]
For the error use \(r^{-1}\le2,\ \gamma_j<2.83,\ |E_j|<3.4j/(n^2u^2)\), and \(\sum_{j\le D}j|A_j|<4.5\sqrt D/u^{3/2}\). The amplitude and its derivative satisfy
\[
 \gamma_D-1\le3.657D/n,\qquad
 \gamma'_t\le\frac{3n^{3/2}}{2(n-t+1)^{5/2}}.
\]
These follow from the [continuous amplitude estimate](central-prefix-legendre.md#reverse-states-at-genuine-nodes). For the Abel sum, bound \(1/\sqrt{j+1}\) by \(1/\sqrt t\) on \([j,j+1]\). As \(\int_0^{1/2}(3/2)(1-t)^{-5/2}t^{-1/2}\,dt=4\), the full difference satisfies
\[
 |u^2(S_{D,n}-S_D^*)|
 <\frac{7.3}{\sqrt{\nu}}\left(\frac{3.657}{\sqrt2}+4\right)
   +\frac{87\sqrt{Du}}{\nu^2}
 <\frac{49}{\sqrt{\nu}}.
 \tag{1}
\]
For \(Du\le100\), the amplitude secant up to \(D/n\le1/200\) gives \(\gamma_D-1<1.6D/n\). Using \(|d_j|\le2\) gives the alternative bound
\[
 |u^2(S_{D,n}-S_D^*)|<6.4Du/\nu+87\sqrt{Du}/\nu^2 .
 \tag{2}
\]

For \(D\ge2\) and \(17/20\le Du\le4\), the free lower bound for \(r u^2 S_D^*\) is \(\min\{(Du)^2/(16\pi^2),3/40\}\). Subtracting (2) leaves more than \(0.004Du\). In \(4\le Du\le100\), the free lower bound is \(3/40\), and the loss in (2) is less than \(0.033\). For \(Du\ge100,\ D\le n/2\), use (1) and \(u^2S_D^*>2-7.3/\sqrt{Du}\), giving more than \(0.04\) after multiplication by \(r\). If \(D>n/2\), [exact reflection](central-prefix-legendre.md#reverse-states-at-genuine-nodes) gives
\[
 r u^2 S_{D,n}>r\left(4-\frac{24}{n}-3.54-\frac{49}{\sqrt{\nu}}\right)>0.04 .
\]
We have \(r u^2 S_{D,n}>0.004Du\) for \(17/20\le Du\le4\), \(D\ge2\), and \(r u^2 S_{D,n}>0.04\) for \(Du\ge4\).

## Empty mixed group

Take \(3\le H<K\). Multiply the mixed quotient by \(ru^3\). The single terms then give
\[
 (K-H-1)u\,r u^2 S_{H,n}+Hu\,r u^2 S_{K,n}.
\]
For \(X\ge4\) this exceeds \(0.04(Y-u)\). The three-piece term has modulus below \(3\cdot5.5(5.2)^2<447\) in the same units, by reversing a length at least \(n/3\) in each of three disjoint regions. The single terms therefore give strict positivity.

When \(17/20\le X\le4\), one has \(H<n/3\). For fixed \(j\le H\), at least one of \(k-j,n-k\) is at least \(n/3\). The bound on \(V\) over both regions, with the other factor summed absolutely, gives modulus at most \(2\cdot5.5\cdot5.2X=57.2X\) after summing \(|A_j|\le1\) in the same units. The first single contribution alone is greater than \(0.004X(Y-X-u)>57.2X\), and the second is positive.

When \(X<17/20\), the small-first-frequency argument in the [original upper cutoff](../../../phase-ten/schubert/finite-upper-frequency.md#empty-pairs-when-the-first-frequency-tends-to-zero) applies with the reverse estimates above. Its conditions \(r>23/24,\ H\theta<1,\ H<n/6\) hold. In each row, \(A_jV_j\ge5j/8\), and
\[
 \sum_{j<k\le K}|(A_k-A_jA_{k-j})V_k|<274j/u .
\]
That estimate only uses the first-difference mass \(20\), the reverse range \(d\le2n/3+2\), and the bounds \(2.9/u,\ 5.5/u,\ 34\) proved here. Since \(5(K-j)u/8\ge 5(Y-17/20)/8>274\), every row is strictly positive.

## Decorated mixed groups

Let \(C_{G,D,n}\) be the normalized single correction and \(B_{G,D,n}\) the correction plus its raw drift. In [the original decorated estimates](../../../phase-ten/schubert/finite-upper-frequency.md#all-three-decorated-groups) the bounds \(\sum|F_j|<41\), \(|F_j|\le1.6u\), and the bound 104 for a reversed mask use the same forward and reverse estimates as above. In particular the first-half summands of \(C_{G,D,n}\) have total modulus below \(2(2.9)(41)/u\). In the other half, writing \(l=n-j\) and \(W_l=V_l-rV_{l+1}\), the raw reversed masks are \(W_l,\ W_l+rW_{l+1}+u^2V_{l+2}/4,\ W_l+u^2V_{l+2}/4\). Their grouped modulus is less than 104, giving additional loss below \(2(104)(5.2)/u\). This proves \(|C_{G,D,n}|<1400/u\) also for the group using only the first mask at \(j=2\).

For \(H\le n/2\), the [free lower bound](../../../phase-ten/schubert/free-frequency-cutoff.md#a-uniform-lower-bound-for-every-decorated-first-cut) \(B_{G,H}^*>H/8\) loses at most
\[
 H(738/\nu+790/\nu^2+4/n).
\]
The three terms bound the insertion of \(\gamma_j-1\), the error \(E_j\), and the change in drift \(\alpha-2=3/(n-1)\), respectively. For the first two use \(\gamma_H-1\le9H/n,\ \sum|F_j|<41,\ r^{-1}\le2,\ \gamma_H<2.83\) and the displayed reverse bound for \(|E_j|\). This proves \(B_{G,H,n}>H/12\). For \(H>n/2\) the constant drift is at least \(0.60(H-2)\), which exceeds \(H/12+1400/u\) because \(Hu>\nu/2\).

The same longest-piece summation bounds the decorated three-piece term by \(200H/u\). In \(H\le n/3\) one of \(k-j,n-k\) is long, giving \(2\cdot2\cdot1.6\cdot5.5\cdot5.2\,H/u<200H/u\). For \(H>n/3\) the three-region estimate is less than \(11,000/u^2\), which is below \(200H/u\) since \(Hu>\nu/3\). Counting the first and second singles and their drifts as in the [mixed formula](../../../phase-ten/schubert/finite-upper-frequency.md#all-three-decorated-groups), the quotient therefore exceeds
\[
 (K-H-1)H/12+(H-2)(H-1)/4-1600H/u
 \ \ge\ H\left((K-1)/12-3/4-1600/u\right)>0 .
\]
The condition \(Y\ge20\,000\) ensures the last sign. The diagonal \(H=K\) is the same mixed sum as \(H=K-1\). For \(H\le2\), the inherited single-column signs supply the conclusion after absorbing the shorter column among the short columns.
