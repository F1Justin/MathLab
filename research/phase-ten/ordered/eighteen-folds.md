# Eighteen distinct transverse collision shapes in one Gamma row

The mark discriminant of \(R_{15733,9}^{(\kappa)}\) vanishes at at least eighteen distinct positive shapes between 6290 and 7216. Each listed shape has a certified transverse collision at a negative real mark. As \(\kappa\) increases, ten of the local pairs become nonreal and eight return to the real axis. In total the positive-shape discriminant multiplicity is at least **twenty-four**. This includes at least eighteen units strictly below \(7138-10^{-12}\) and six strictly above \(7138+10^{-12}\).

| Shape, rounded | Local change as shape increases | Shape, rounded | Local change as shape increases |
| ---: | --- | ---: | --- |
| 6290.206 | becomes nonreal | 6968.209 | becomes real |
| 6609.961 | becomes nonreal | 6987.021 | becomes nonreal |
| 6694.051 | becomes nonreal | 7031.472 | becomes nonreal |
| 6711.327 | becomes real | 7078.427 | becomes nonreal |
| 6731.821 | becomes nonreal | 7081.654 | becomes real |
| 6746.456 | becomes real | 7117.491 | becomes real |
| 6770.514 | becomes nonreal | 7129.287 | becomes nonreal |
| 6810.269 | becomes nonreal | 7152.319 | becomes real |
| 6932.490 | becomes real | 7215.526 | becomes real |

The rounded values identify the boxes. All inequalities use their rational endpoints. At each rectangle, enclosures for the five jets of a fixed, nowhere-zero normalization of the row prove that \(P_t=0\) is the graph of a single real critical mark and that its critical value crosses zero with strictly nonzero derivative. The bounds on the two vertical and two horizontal faces are exactly those in the fixed-row box lemma. In particular the mark multiplicity is two, and the sign of \(-2P_\kappa/P_{tt}\) gives the orientation recorded above. The exact intervals are pairwise disjoint in shape. The 18 successful tests use 180-bit interval arithmetic; their single protected job used 19,554,304 bytes at peak. The certificate can be replayed by feeding its exact centers to the checker. [Five-jet proof and face inequalities](small-row-folds.md) · [Rational boxes, centers, derivative intervals and orientations](../verification/gamma-fold-family-15733.json) · [Family checker](check_fold_family.py)

## Charging the orientations to the discriminant

On any interval between regular endpoints, let \(h_-,h_+\) count conjugate pairs with multiplicity at its endpoints. Suppose \(b\) distinct local clusters are certified to change a real pair into a nonreal pair as the parameter increases, and \(d\) local clusters have the reverse orientation. The sum \(M\) of discriminant orders on that interval satisfies
\[
             M\ \ge\ b+d+\big|h_+-h_- - (b-d)\big| .
\]
For each certified transverse cluster the local analytic quadratic has a simple discriminant zero and changes the count by exactly the assigned unit. Distinct local clusters have nonzero mutual resultants. After removing these contributions, every other real cluster of multiplicity \(s\ge2\) contributes at least \(s-1\) to the remaining discriminant order and changes the count by at most \(\lfloor s/2\rfloor\), in either direction. A nonreal cluster contributes no count change. Sum these bounds over all shapes in the interval, including other clusters which may occur at a certified shape. The triangle inequality proves the formula. [Local order bound](sampled-logarithmic-inertia.md)

Both positive tails of this row have only simple negative roots. Immediately to either side of the closed interval \(I=[7138-10^{-12},7138+10^{-12}]\) choose regular shapes with \(h\ge6\). They exist by the strict sampled-inertia bound and continuity at both endpoints. The left side contains ten certified births and six restorations. Its discriminant order therefore totals at least \(16+|h-4|\ge18\). On the right the two certified restorations give at least \(2+|h-2|\ge6\) as the count returns to zero. Thus six units of positive discriminant order beyond those of the eighteen local quadratic factors are necessary. These additional units can in principle occur at already listed shapes. The exact number of components of the all-real locus remains open. [Independent six-pair certificate](../verification/gamma-inertia-review.md) · [Two real tails](smaller-disconnected.md)

## At least twenty distinct positive critical shapes

Each of the eighteen boxes has a second certificate, at a fixed real mark chosen separately for that box. Its shape center and radius contain the entire original shape interval. With the same centered jets as in the Fourier proof, the certified product \(FH\) is positive and \(G^2/(FH)<1\). Hence \(P_t^2-PP_{tt}<0\) at this mark throughout the interval. Direct rational comparison of the eighteen recorded ratio enclosures gives a common upper bound \(257751/1000000\). This criterion detects a conjugate pair which remains nonreal even at the exact fold shape, when the colliding pair itself is real. [All eighteen independent marks](../verification/gamma-fold-family-markers.json) · [Marker checker](check_fold_markers.py) · [Kanako run](../verification/gamma-fold-family-markers.log)

The set of real parameters with a nonreal root is open. The component containing \(7138\) has distinct finite positive endpoints because both tails are all-real. Each endpoint is all-real and has a multiple negative root, since the row has constant degree, positive leading and constant coefficients and simple real-rootedness is open. Thus these two positive discriminant zeros differ from one another and from all eighteen marked folds. This gives **at least twenty distinct positive critical shapes**, as well as the lower bound of twenty-four counted with multiplicity. No order relationship between these two boundary shapes and all eighteen folds is needed.
