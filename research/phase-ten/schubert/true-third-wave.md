# Three true half-waves for two weighted long columns

**Theorem.** For every rank \(n\), every \(1\le H\le K<n\), and every true positive zero \(r=\cos\theta\) of \(A_n=P_n^{(1,1)}/(n+1)\) satisfying
\[
                            K\theta\le 3\pi,
\]
every present mixed group of \(1^p,2^q,H,K\) has its strict outward node sign. The short columns and the finite nonnegative column weights are arbitrary. In particular this covers all positive nodes of index \(i\) from the right with \(i+1/4\le3(n+3/2)/K\), by \((n+3/2)\theta<(i+1/4)\pi\). This is a spectral subset theorem; root counts for a whole board also use its remaining nodes.

The [two genuine half-waves](true-second-wave.md) cover \(K\theta\le2\pi\) in all ranks. The first three positive nodes and second heights \(K\le25\) already have all group signs at every allowed height or node, respectively. In the remaining third half-wave, \(K\ge26\) implies \(\theta\le3\pi/26<3/8\), and node index at least four implies \(n\theta>12.7\).

For each added index \(k\) with \(2\pi\le k\theta\le3\pi\), \(k\ge26\), the [integer-row and signed-slope certificate](../verification/true-third-wave-certificate.md) gives the true strictly positive empty increment for every \(1\le H<k\), and strictly positive normalized contributions for each admissible individual raw marked pair. Its only global reverse parameter was \(n\theta\ge12.7\); the optional subdivision into separate low-index spectral bands was never required. At \(\theta>1/8\) the integer identity \(j\theta=j(k\theta)/k\) permits summation over exactly the attainable rows. For smaller angles the enclosure integrates a right-lattice sum only through the attainable first endpoint \(H\theta\le k\theta-\theta\). The [summed reverse perturbation](reverse-summed-perturbation.md) and the corresponding two-point bound for \(u(V_j-V_k)\) control the early marked factor even near the diagonal.

The run covered 4,204 angle-frequency tasks. In units \(2^{-20}\) the positive lower numerators were \(629486\) for the short-row slope and \(127667,217212,185572\) for the first, second and two-short original marked pairs. The least retained empty-prefix lower numerator was \(1509440\) in units \(1/(128\cdot2^{20})\). The terminating integer frequency is \(1207/128>3\pi\). The original all-row continuous enclosures had failed at \(900/128\), as recorded separately; the eligible-row and sharper signed-factor enclosures prove every required sign. [Kanako output](../verification/true-third-nodes.log)

The height induction adds each certified increment for \(H<K\) and uses the exact identity \(Q_{K,K}=Q_{K-1,K}\) for the diagonal. The grouped one-short contribution keeps the extra first-mask-only row; the other two masks start at row three. A group is zero if it has no allowed placement. This proves the theorem for all stated weights and heights.


The marked-pair assertion already encounters genuine opposite signs in the next half-wave: [the rank-13322 witness and a negative rectangle at every rank at least 140000](fourth-wave-marked-pair.md). A fourth-half-wave proof for complete groups therefore requires signed summation or another criterion.
