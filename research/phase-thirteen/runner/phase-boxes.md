# Exact simultaneous retiming tests near the shifted-runner threshold

Fix distinct positive integer speeds \(v_i\) and nominal phases \(p_i\). Consider all phases satisfying \(|p'_i-p_i|\le w\) modulo one, with each coordinate allowed to move independently. At a test radius \(r\), every runner contributes closed intervals of times when \(\|v_i t+p'_i\|\le r\). A strict counterexample is obtained if these intervals cover \([0,1]\) at some \(r<1/(n+1)\).

The Kanako integer replay gives the following exclusions. Each box is joint in all phases at the listed speeds, so the test includes correlated retimings of any size inside that box.

| Nominal phases | Radius tested | Excluded phase half-width |
|---|---|---:|
| [58, seed 1947](../../phase-eleven/verification/best-58-1947.txt) | \(1/59-10^{-11}\) | \(0.7r\) |
| [58, seed 4583](../verification/best-58-4583.txt) | \(1/59-10^{-11}\) | \(0.7r\) |
| [81, exact threshold seed](../../phase-eleven/verification/exact-polished-81.json) | \(1/82-10^{-11}\) | \(0.15r\) |
| [84, seed 3709](../../phase-eleven/verification/best-84-3709.txt) | \(1/85\) | \(0.5r\) |

For the 84-runner seed the same integer search also excludes a half-width of \(0.5r\) at \(r=1/85-10^{-11}\). [Integer replay](exact_box.py) · [Receipt](../verification/exact-box.log)

## Why the exclusion is exact

Write the retiming as translating each nominal arc \([a,b]\) of runner \(i\) by a common \(d_i=(p_i-p'_i)/v_i\). The allowed translations are \([-w/v_i,w/v_i]\). The intersection of a single arc over all its allowed translations is its guaranteed core. Outside the cores, take each component \([L,R]\) of the remaining time interval, including its boundary. A covering of \([L,R]\) contains a finite chain of arcs whose first covers \(L\), whose right endpoints strictly increase until the last reaches \(R\), and in which the left endpoint of each next arc is at most the previous right endpoint. A nondecreasing chain satisfying these inequalities also suffices.

For two consecutive candidates \(i,j\) in a chain, the constraints \(a_j+d_j\le b_i+d_i\) and \(b_i+d_i\le b_j+d_j\) are difference bounds. Start, end and box conditions are differences against a fixed zero coordinate. Multiplying times by the least common multiple of the speeds times the least common multiple of the rational denominators makes every bound an integer. A conjunction is feasible exactly when its difference graph has no negative cycle. All-pairs distances check that criterion and close the graph after each added bound.

The search takes a feasible rational potential of the current conjunction. If its intervals leave a gap, some midpoint falls in a component of the core complement. Every solution of the current conjunction must use a covering chain at that component. The solver branches over every feasible chain there, discarding only chains whose bounds cannot be satisfied. A skipped arc that cannot extend the current right endpoint is never needed in a strictly extending covering chain. Any search limit is reported as incomplete. Therefore printing an exclusion certifies infeasibility of the entire continuous box, including its boundary.

For evaluation order only, the checker chooses a potential minimizing the largest normalized phase displacement from the nominal point. Appending temporary symmetric bounds of width \(\eta/v_i\) is feasible exactly when the closed distance bound \(D_{ij}\) satisfies \(D_{ij}+\eta(1/v_i+1/v_j)\ge0\) for every pair, using weight zero for the anchor. The upper potential at the minimal admissible \(\eta\) is the minimum over all upper bounds propagated along paths, and the lower potential is the maximum over propagated lower bounds. Both satisfy the current graph inequalities. Their midpoint is rational and feasible. None of these evaluation choices prunes a branch.

The [long-double scout](box_chain.cpp) also checked wider boxes and other seeds. Its branch and component limits and rounding make those negative results exploratory. [Scout receipt](../verification/run-lazy-boxes.log)

A separate changed-speed scout deleted one runner from the 58- and 84-runner seeds. It allowed the survivors to move, used their expanded coverage to constrain the replacement's continuous phase, and selected 32 representative replacements for simultaneous retiming. No strict cover was found in those tests. This run samples a bounded set of speeds and nominal replacement phases. [Speed scout](change_speed.py) · [Receipt](../verification/runner-replacement.log)
