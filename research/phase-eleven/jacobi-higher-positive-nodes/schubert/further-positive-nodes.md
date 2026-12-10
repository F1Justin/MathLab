# Normalized Jacobi certificates up to Bessel argument 60

The [first-cut mean debit](../../jacobi-first-cut-mean/schubert/first-cut-mean.md) is valid for every matched Bessel zero \(c\ge13\) and \(0<h\le1/10\). The interpolation certificate extends to \(c<60\) with a Bessel Taylor polynomial of degree at most 320 and 640-bit Arb arithmetic. The terminal, angle and first-cut interpolation degrees remain \(9,12,9\), and the additive allowance remains \(1.1\cdot10^{-6}\).

## Bounds for the enlarged domain

For the argument bounds in the [earlier enlargement](enlarged-domain.md), replace \(c<39\) by \(c<60\). The terminal band extends by at most one and the first-cut tile by at most \(1/4\). The shifts by multiples of \(h\), including the reflected anchor correction of modulus below \(.001\), keep every Bessel argument at the real polynomial samples within \([-B,B]\), where \(B=\lceil c\rceil+2\le62\). The semicircle integral gives \(|g^{(j)}|\le1\), for \(g(t)=2J_1(t)/t\) and real \(t\). The verifier chooses a Taylor degree \(d\) by checking the derivative remainders through order 14 using the integer inequality
\[
                         \eta=B^{d-13}/(d-13)!<10^{-52}.
\]
The ordinary and marked factors and their changes are bounded by \(600\) and \(600\eta\), respectively, as before. Integrating the product errors over intervals of length at most 62 puts every required sample error below \(10^{23}\eta\). The terminal Hermite weight norm below three and the first-cut and angle norms \(2^9,2^{12}\) keep the total sample error below \(10^{-22}\). Arb polynomial composition makes each affine substitution with outward rounding.

The normalized tenth terminal derivative still has bound \(4.5(1.002)^2 2^9\), because it depends on the local upper endpoint and the mass of the Fourier measure. Unit-strip Hermite interpolation costs less than \(6.3\cdot10^{-7}\).

For the angle interpolation, on \(|h|=1\) the first-cut averaging variable \(v\) has \(|\operatorname{Im}v|\le2\) and \(|Y-v|<63\). The [complex row estimate](../../jacobi-first-cut-normalization/schubert/normalized-node-transfer.md) gives the zeroth normalized terminal jet bound
\[
              900\{(7/3)^2(63.5)e^8+(7/3)(5/6)e^4\}<9.5\cdot10^8.
\]
The first four positive-order terminal jets remain below \(2.2\cdot10^6\). Every terminal coefficient is still bounded by \(5\cdot10^9\) on the unit angle circle, so the same Cauchy interpolation bound \(2.5\cdot10^{-9}\) applies.

For the tenth first-cut derivative of the zeroth terminal jet, the row derivative bound is \(2^k|Y-v|+k2^{k-1}\) with \(k=10\) for marked masks and \(k=11\) with simplex mass \(1/2\) for the empty mask. Using \(|Y-v|<62\), the two lattice multipliers have modulus at most \(1.002\) and the diagonal coefficient at most \(1.002(.542)h\). Including the pair measure of mass at most \(4.5\) gives a bound of \(350000\) in either case. The positive-order terminal jets after the first-cut derivative remain below \(37100\). At each Bernstein index the only zeroth-jet weight is one and the sum of the absolute positive-order weights is below two. Thus \(450000\) bounds the corresponding terminal coefficient before angle interpolation. The degree-nine interpolation cost on a quarter-unit first-cut tile is less than
\[
                 \frac{450000\,2^{12}}{10!}\frac{9!}{4\cdot36^{10}}
                 <1.3\cdot10^{-8}.
\]
The combined error stays below the additive allowance. [Verifier](check_further_nodes.py)

## The thirteenth positive node

**Theorem.** At the thirteenth positive Jacobi zero, counted from the largest, every present mixed group of \(1^p,2^q,H,K\) has its strict outward sign. This holds at every rank admitting the node, for all \(3\le H\le K<n\) and arbitrary finite nonnegative column weights. Together with the [earlier nodes](enlarged-domain.md), this proves the mixed signs at the first thirteen positive nodes.

The matched Bessel zero is less than \(8323419/200000\). At this node the Taylor polynomial has degree 224 on the real argument range \([-44,44]\). The empty mask certifies through angle \(13/200\) and the three marked masks certify through \(1/10\). Their rank floors are 641 and 417, respectively. Each run certifies 33 terminal bands and 3,399 spatial boxes. The least adjusted lower ordinate is \(4565109166/2^{50}>0\). The [bounded-height theorem](../../short-height-interlacing/schubert/double-through-86.md) and the inherited short terminal certificate handle the regions omitted by the normalized interval checker. [Guarded interval replay](../verification/node-13-native-guard.log)

For \(545\le n\le640\), the integer checker verifies all physical groups with \(K>86\) at the actual thirteenth Jacobi node. There are 96 nodes and 16,402,928 node and height combinations. The least reported scaled margin is \(8283910429/2^{38}>0\). The [all-angle certificate through rank 544](finite-all-angular.md#extension-through-rank-544) and the bounded-height theorem cover the remaining cases. [Finite-rank replay](../verification/node-13-native-finite.log)
