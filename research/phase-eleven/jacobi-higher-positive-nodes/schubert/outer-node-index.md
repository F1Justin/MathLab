# The outer Jacobi spectrum from index 289

Let \(r=\cos\theta\ge63/64\) be a positive zero of \(A_n=P_n^{(1,1)}/(n+1)\). Put \(u=\sin\theta\) and \(\nu=n\sin\theta\). If \(\nu\ge900\), every present mixed group of \(1^p,2^q,H,K\) has its strict outward sign for all legal heights and independent finite nonnegative weights. In this angular range every positive node of index at least **289** therefore has the required signs. Also, at any \(r\ge1/2\), the reflected height range \(K>n/2\) is covered whenever \(\nu\ge900\).

Let \(X=Hu\). The [outer-proportion theorem](../../../phase-ten/schubert/outer-true-proportion.md) supplies all signs when \(Ku\le14\), because \(\nu\ge900>64\cdot14\). For \(K\le n/2\), the [high-frequency theorem](upper-500-and-225.md) already covers \(Ku\ge225\). Below we use positive second-height increments for \(14\le ku\le225\) in the outer angular range. The reflected half is treated separately.

## A cutoff-sensitive convolution bound

Put \(Y=ku\), and define the decreasing function \(h(s)=1\) for \(s<2\) and \(h(s)=2s^{-3/2}\) for \(s\ge2\). The [ordinary Jacobi envelope](upper-forward-450.md#empty-cuts) gives \(|A_j|\le h(ju)\). For \(j\le k/2\) use the secant estimate
\[
 |A_{k-j}|\le2Y^{-3/2}(1+3.657ju/Y),
\]
obtained from the convex function \((1-t)^{-3/2}\) on \([0,1/2]\). The mass of \(h\) up to \(Y/2\) is \(2+2\sqrt2-4\sqrt{2/Y}\). The moment integrand \(s h(s)\) increases and then decreases, with supremum two, so its right-endpoint sum exceeds the integral by at most \(2u\). Consequently
\[
 u\sum_{1\le j\le k/2}|A_j A_{k-j}|
 \le \frac{2}{Y^{3/2}}\left[2+2\sqrt2+\frac{(2\cdot3.657-4)\sqrt2}{\sqrt Y}
              -\frac{3.657(4\sqrt2-2-2u)}{Y}\right]
 <\frac{10.6}{Y^{3/2}} .                                             \tag{1}
\]
For the last inequality use \(u<0.177\) and maximize the resulting concave quadratic in \(Y^{-1/2}\). Including the other half at most doubles the bound to \(21.2/Y^{3/2}\). The improvement uses the long factor at its actual distance from the first cut.

## Forward empty increments

At \(14\le Y\le225\) put \(P(Y)=(1+1.7/\nu)(1-Y/\nu)^{-3/2}\), so \(u|V_k|\le P(Y)\) by the [reverse state estimate](upper-forward-450.md#reverse-states-and-the-legendre-deficit). We have \(P(225)<1.55\), \(P(14)<1.027\); both \(P(Y)/\sqrt Y\) and \(P(Y)/Y^{3/2}\) are nonincreasing since \(Y\le\nu/4\). Also \(P(Y)/(Y-x_0)^{3/2}\) decreases for any fixed \(0\le x_0\le3.5\) in this range.

For \(X\le17/20\), use \(A_jV_j\ge5j/8\) and \(1-A_j\le j^2u^2\) as in the [short-first estimate](large-node-index.md#short-first-height). The identity \(A_l-A_{l-1}=D_{l,1}-(1-r)A_{l-1}\) gives
\[
 |A_l-A_{l-1}|\le2.2u[(l-1)u]^{-3/2}\qquad((l-1)u\ge14-17/20)
\]
by the Jacobi energy bound and \((1-r)/u=u/(1+r)\). Telescoping \(A_k-A_{k-j}\) and bounding \((1-A_j)A_{k-j}\) therefore gives \(|A_k-A_jA_{k-j}|\le3.9ju(Y-X)^{-3/2}\). The late term in each empty pair costs at most \(1.55\cdot3.9\,j/(14-17/20)^{3/2}<5j/8\), so every such pair is positive.

For the other first heights let \(S_{H,n}=\sum_{j\le H}A_jV_j/r\). In units \(ru^2\), the empty increment at \(k>H\) is \(ru^2 S_{H,n}\) plus the late covariance term. For \(17/20<X\le1.5\), \(A_j>0.61\) and \(V_j/j>0.61\) for \(j\le H\). The former follows from \(A_j\ge1-(X^2+3Xu)/(4(1+r))\). For the latter use \(V_j\ge U_{j-1}\) through the first quadrant and \(U_{j-1}/j\ge1-(X/r)^2/6\). Hence the prefix exceeds \(0.18X^2\), and the late loss is bounded by \(2X P(Y)(Y^{-3/2}+(Y-X)^{-3/2})<0.1 X\). For \(1.5\le X\le3.5\) the same late bound gives \(<0.1X\). The [Fejér estimate](upper-500-and-225.md#the-free-first-cut-bounds), keeping \(r\ge63/64\) in place of \(r\ge1/2\), gives free prefix \(>0.1206X\). The [small-prefix transfer](upper-forward-450.md#empty-cuts) costs at most \(6.4X/\nu+87\sqrt X/\nu^2\), giving actual prefix \(>0.11X\).

For \(3.5\le X\le7\), the same Fejér tail mass \(7/5\) is multiplied by a bracket at least \(0.837\). Indeed for \(\pi\le v\le2\pi\) the sine ratio is nonpositive. For \(v\ge2\pi\), \(\theta<0.18\) gives \(\sin(2\theta)/(2\theta)>0.9784\) and the ratio is below \(0.163\). Thus the free prefix exceeds \(0.576\) and the actual prefix exceeds \(0.525\). Here \(X\le Y/2\), so (1) gives late loss \((2X+10.6)P(Y)/Y^{3/2}<0.483\).

For \(7\le X\le225\), the [Legendre deficit](upper-forward-450.md#empty-cuts) and its Abel transfer give the lower bound
\[
 \frac{63}{64}\left[2-\frac{3.35(1-X/\nu)^{-3/2}}{\sqrt X}-\frac5\nu-\frac{1305}{\nu^2}\right].
\]
The main deficit decreases for \(X\le\nu/4\), and the latter two terms bound the possible negative Abel and state errors. The late loss is at most \((2X+21.2)P(Y)/Y^{3/2}\). For the last band below use \(X\le Y\) to replace the numerator contribution \(2X\) by \(2Y\) before maximizing in \(Y\). The directed comparisons close each band.

| \(X\) | Actual prefix exceeds | Late loss below |
| --- | ---: | ---: |
| \(7\) to \(7.2\) | \(.700\) | \(.699\) |
| \(7.2\) to \(7.6\) | \(.717\) | \(.715\) |
| \(7.6\) to \(8.3\) | \(.749\) | \(.742\) |
| \(8.3\) to \(9.5\) | \(.799\) | \(.790\) |
| \(9.5\) to \(11.5\) | \(.873\) | \(.868\) |
| \(11.5\) and above | \(.969\) | \(.965\) |

## Forward marked pairs

For each raw mask normalize by its multiplicity \(m_S=1,2,1\) as in the [outer-proportion theorem](../../../phase-ten/schubert/outer-true-proportion.md#the-marked-pairs). Its drift times \(r/m_S\) is greater than \(0.945\), and \(|F_{j,S}|/(m_Su)<0.424\). With \(u<0.177\), at frequencies \(z=ju\ge28/3\) the [derivative and shift bound](large-node-index.md#actual-increments-from-second-frequency-38) gives the simpler normalized envelope \(2.3 z^{-3/2}\). For a raw second mask the two derivative copies are divided by \(m_S=2\). In all cases the residual shift costs at most \(u/2\) times the same amplitude ratio, and the earlier degree has frequency at least \(z-2u\). If \(ju\ge 2Y/3\), use the new envelope. Otherwise use \(|A_{k-j}|\le2(Y/3)^{-3/2}\). Thus \(|F_{j,S}A_{k-j}|/(m_Su)\le4.41Y^{-3/2}\), and the raw pair loss before division by \(r\) is at most
\[
       0.424\cdot1.55+(2.3+4.41)\cdot1.027/14^{3/2}<0.945.
\]
These strict signs add in each physical group. The diagonal identity and induction on the second height, starting from \(Ku\le14\) or the bounded-height result, now give all forward signs.

## Reflected heights at every upper angle

For \(K>n/2,\ \nu\ge900\) we have \(Y>450\). In the [reflected cutoff-500 proof](upper-500-and-225.md) the state, convolution and prefix bounds hold throughout this range since their hypotheses only require \(\nu\ge500\). The empty comparisons still pass with \(Y=450\). In order they are \(5(Y-0.85)/8>274\), the three comparisons of the first single with \(13.7X\) for \(0.85\le X\le4.5\), and \(0.185(Y-u)>82\), \(0.51(Y-u)>123\). This covers every empty case.

For marked \(H\le n/2\), the [first-cut losses](upper-500-and-225.md#the-forward-range-yge225-kle-n2) at \(\nu\ge900\) are all below \(0.04H\), using the same three split secants and \(n>\nu\). Hence the free \(H/5\) bound gives \(B_{G,H,n}>0.16H\). For \(H>n/2\) the same bound follows from the reflected correction \(uC>-18.8\) and drift at least \(0.6(H-2)\), since \(Hu>450\). The last triangular comparison there becomes
\[
 H\big[0.16(K-1)-3/4-(18.8+48.3)/u\big]>0
\]
already at \(Y=450\) and \(u<0.867\). This proves the reflected assertion and completes the outer theorem. By same-index Bessel comparison, \(\nu>i\pi(1-0.18^2/6)-1.5(0.177)\) at right-hand index \(i\). This exceeds 900 for \(i\ge289\). All numerical margins are given in [the rational verifier](check_outer_node_index.py).
