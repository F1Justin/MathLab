# Transferring the full free spectrum to actual two-column boards

**Theorem.** For every \(1\le H\le K<n\) with \(n\ge2000K\), for all integers \(p,q\ge0\) and all independent finite nonnegative column weights, the board \(1^p,2^q,H,K\) has exactly \(n\) simple negative \(Z\)-zeros. There is no lower bound on either column height. Together with the [large-height theorem](effective-double-height.md) this proves the same conclusion for every \(n\ge2\cdot10^{123}\) and every admissible pair \(H,K\). Every remaining possible exception satisfies
\[
                  26\le K<10^{120},\qquad K<n<2000K,\qquad 3\le H\le K .
\]
The [full free theorem](free-angular-interpolation.md) applies on the whole interval \(0\le r\le1\). The transfer here uses the genuine nodes \(A_n(r)=0\), as required for the root count.

Let \(r=\cos\theta>0,\ u=\sin\theta,\ P=(1-K/n)^{-3}\), and \(V_j=A_{n-j}/A_{n-1}\) at a positive node. When \(n\ge2000K\) the [rotation and stretch estimate](finite-short-proportion.md) gives \(|uV_j-\sin(j\theta)|\le P-1<0.00151\) for every \(j\le K\). Put \(X=Hu,\ Y=ku\) when the added second-row index is \(k>H\). For the empty increment at such an index,
\[
 ru^2 |\Delta^n_{H,k}-\Delta^*_{H,k}|
 \le(P-1)\left(u\sum_{j\le H}|A_j|+X|A_k|
                       +u\sum_{j\le H}|A_j A_{k-j}|\right).
 \tag{1}
\]
The bracket is at most \(3X\) and also less than \(12.2\), using \(u\sum_{j\ge1}|A_j|<5.2,\ ku|A_k|<1.8\). For \(X\le17/20\) every empty pair has its finite sign by \(A_j V_j\ge5j/8\) and the covariance loss at most \(Pj/2\), including \(j=1\) when \(H\ge3\). This uses \(V_j\ge U_{j-1}\) through the first quadrant. For the starting heights \(H=1,2\) in the outer band, \(u<0.18\) and the same comparisons apply directly. [Semicircle covariance and reverse comparison](angular-two-cut.md) · [Small first-height estimates](free-scaled-polynomials.md)

## Actual nodes in the last angular band

For \(r\ge63/64\) each of the three [actual decorated raw masks](free-outer-decorated-pairs.md) already has its strict sign at every pair. For empty assume \(X>17/20\). If \(k\theta\le\pi\), every free empty pair is positive. Retain just \(j\le h=\lfloor0.8/\theta\rfloor\le H\). Each of these pairs contributes at least \(j/(8r)\) by the same free small-first estimate, also for \(j=1\). Consequently
\[
 ru\theta\Delta^*_{H,k}\ge (u/\theta)(h\theta)^2/16>0.023
\]
since \(h\theta\ge0.8-\theta>0.62\) and \(u/\theta>0.994\). The factor \(\theta/u<1.006\) in converting (1) yields loss less than \(13(P-1)<0.0197\). If \(k\theta\ge\pi,\ Y\le25\), the [continuous height certificate](free-angular-interpolation.md) instead gives \(ru\theta\Delta^*>0.25\). Here \(H\theta>17/20\) and \(k\theta<25.15\).

When \(Y\ge25\) and \(17/20<X\le2\), the [outer free estimate](free-scaled-polynomials.md) gives \(ru^2\Delta^*>X^2/20-4X/23^{3/2}>0.006X\), exceeding \(3X(P-1)\). For \(X\ge2\) the following conservative bounds give a uniform free gap greater than \(0.022\). The first entry is a lower bound on \(ru^2 S_H^*\), and the second bounds the absolute correction from \(A_k\) and the convolution.

| \(X\) | Prefix exceeds | Correction below |
| --- | ---: | ---: |
| \(2\) to \(2.5\) | .118 | .090 |
| \(2.5\) to \(\pi\) | .140 | .113 |
| \(\pi\) to \(4.5\) | .205 | .171 |
| \(4.5\) to \(5\) | .260 | .192 |
| \(5\) to \(6.5\) | .357 | .280 |
| \(6.5\) to \(8\) | .540 | .357 |
| \(8\) to \(10\) | .690 | .641 |
| \(10\) to \(12\) | .820 | .673 |
| \(12\) and above | .920 | .881 |

In the first two lines the half-mass Fejér lower estimate is \((63/256)(1-(64/63)^2/X)\). In the third, retain the nonpositive sine ratio up to \(2\pi\) as in the outer free proof. Thereafter use \(2r-8\sqrt2/(\pi\sqrt X)\). The correction bound through \(X=8\) is \(2X(25^{-3/2}+(25-X)^{-3/2})\). In the next two lines it is \((2X+60)/125\), and in the last \(2/5+60/125\). This proves positive actual increments by (1). The two starting heights and the diagonal equality give the full mixed empty sign in this band.

## Three rational angular bands

Use the three successive closed intervals in \(r\) with endpoints \(32/64,48/64,60/64,63/64\). For all pairs tested in a given batch let \(Q^*\) be the full free quotient and \(K_{\max}\) its largest second height. Division of the archived integer minimum by \(65536K_{\max}\) gives lower bounds for \(Q^*/K\). Over all the batches the three exact minima are respectively
\[
           223301/671744>0.332,\quad 29041/75776>0.383,\quad
                            1234651/2424832>0.509 .                 \tag{2}
\]
[Exact comparisons of the archived integer certificates](../verification/free-band-proportion.log)

The change of all reverse factors in the *whole* empty pair sum costs at most
\[
       \frac{|Q_n-Q^*|}{K}
       \le \frac{P-1}{ru}\left(1+\frac{1}{\sqrt2}\right)\frac{5.2}{u}.             \tag{3}
\]
Indeed, each row as first or second selected row in the sum of the two singles occurs at most \(K-1\) times in total. Put \(S=\sum_{j=1}^K|A_j|\le5.2/u\). The triple perturbation has its two forward factors summed over \(j<k\le K\). Their absolute sum is at most both \(S^2\) and \(K^2/2\), hence at most \(KS/\sqrt2\). In the respective bands (3) is below \(0.062,0.15,0.462\).

For a decorated group let \(E_i\) bound the sum of absolute values of its admitted raw factors at row \(i\). For the combined second group we may take \(|D_{i,1}|+|D_{i,2}|\) at rows \(i\ge3\) and only \(|D_{2,1}|\) at \(i=2\). The [summable mask bound](finite-upper-frequency.md), which already uses absolute values for the separate shifts, gives \(\sum_i E_i<41,\ E_i<1.6u\). The sum of the two single perturbations has forward weights totaling at most \(41K\). This counts each physical mask separately and its two row roles together. The triple weights sum to at most both \(41(5.2/u)\) and \(1.6u K^2/2\), hence to at most \(K\sqrt{41(5.2)(1.6)/2}\). The first raw drift is unchanged, the second increases at \(r\ge1/2\), and the two-short drift loses \(3u^2/[4(n-1)]\) per selected pair. Thus
\[
 \frac{Q^*-Q_n}{K}
 \le\frac{P-1}{ru}\left(41+\sqrt{41(5.2)(1.6)/2}\right)
                      +\frac{3K}{8(n-1)}.                          \tag{4}
\]
The bounds for the three bands are \(0.248,0.315,0.497\), respectively. These and (3) lie below (2), proving the true signs of every individually certified pair.

The rational test omits the short-first strip and the infinite large-frequency tail. For \(X\le17/20,\ H\ge3\) the same [short-first estimates](free-scaled-polynomials.md) give free raw decorated margins greater than \(1/200\) by direct substitution of \(u\le17/60,\ r>23/24\). In this region \(|F_i|/u\le6/7+u/4<0.93\) for each separate raw mask. The loss from the three reverse factors is at most \(3(0.93)(P-1)/r<0.0044\) per pair. The possible two-short drift loss is \(3u^2/[4(n-1)]<0.00002\) at \(n\ge6000\). This proves the actual signs, with the empty case already handled above.

For \(Y\ge128\), \(X>17/20\), the [free frequency estimates](free-frequency-cutoff.md) give the following actual positive increments. If \(X\le4\), the free prefix divided by \(X\) is at least
\(\min(X/(16\pi^2),3/(40X))\). The free covariance correction is below \(X/330\); hence the free empty margin exceeds \(0.0023X\). In (1) the last two summands together are below \(X/330\), by \(|A_k|\le2Y^{-3/2}\), \(|A_{k-j}|\le2(Y-X)^{-3/2}\). Its first is at most \(X\), giving a smaller loss. For \(4\le X\le16\) the free empty margin exceeds \(0.075-92/128^{3/2}>0.011\). For \(16\le X\le22\) it exceeds \(1-8\sqrt2/(4\pi)-104/128^{3/2}>0.026\). In both cases the bracket of (1) costs less than \(5.2+104/128^{3/2}<5.28\). For \(X\ge22\) the free margin exceeds \(0.23-0.22=0.01\) and (1) costs less than \((5.2+0.22)(P-1)\). The bound for the last two terms of (1) in these three comparisons is the absolute convolution estimate from the same free proof, including the separate \(H|A_k|\) term. Each proves the true empty increment sign. Finally the free decorated increment exceeds \(H(1/8-54/128^{3/2})>0.087H\). Using \(\sum_S |F_{i,S}|/u<1.6\) at each row in its three reverse replacements costs less than \(0.015H\) after division by \(r\); the sole possible drift reduction is less than \(0.001H\). Summation again proves the signs.

The upper-band tests cover every remaining second height from 26 to the corresponding cutoff. In the tail use the actual diagonal identity \(Q_{H,H}=Q_{H-1,H}\) and then the proved positive increment. The [bounded-height theorem](double-large-height.md) covers all \(K\le25\) at every true node.

## The remaining central nodes

At \(0<r\le1/2\), the [finite central theorem](finite-central-cutoff.md) suffices when \(n\ge220000\). Under \(n\ge2000K\) the additional heights are only \(26\le K\le109\). The first six records of the [central certificate](../verification/free-central-all.json) give integers
\[
 (854897,1148305,1721303,2283523,2840123,3393343)
\]
at upper heights \(32,48,64,80,96,112\), respectively. Each integer times three exceeds \(65536\) times its upper height, proving \(Q^*>K/3\) for every individually tested group. The true errors of the central theorem are at most \((731\sqrt H+700)/2000\) or \((510H+2500)/2000\), both less than \(K/3\) for \(26\le K,\ H\le K\).

All empty cases here were tested. In any omitted decorated case reduce the diagonal and take \(H<K\). The central proof gives \(Q^*>R+16\) with \(R=(H^2+(K-63)H)/8-257.5\ge0\). At \(H\le55\) the decorated transfer costs less than 16. At \(H\ge56\) use \(R\ge H(H-31)/4-257.5\); even after subtracting \((510H+2500)/2000\) the resulting \(R+16\) lower bound is positive at 56 and increasing. This closes the central range.

Each present double group now has its strict outward sign at all positive anchor nodes. The inherited single-column signs, the endpoint values and the parity count give all \(n\) simple negative roots, including the unperturbed board by its Jacobi polynomial. Absorbing heights one or two into their corresponding short families gives the announced quantifiers. For \(n\ge2000\cdot10^{120}\), either \(K\ge10^{120}\) or \(n\ge2000K\); these are precisely the two proven whole-board alternatives used for the absolute rank cutoff.
