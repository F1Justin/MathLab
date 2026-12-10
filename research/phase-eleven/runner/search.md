# Exact threshold configurations for 62, 81 and 94 runners

For each of the following distinct-speed configurations, the closed radius is attained and equals the conjectured threshold. Each configuration is a local minimum of the radius when its own speeds are fixed and its phases vary sufficiently little. These conclusions concern the displayed configurations. The strict shifted-runner question at these sizes, as at 58, remains open.

| Runners | Exact radius | An attaining time | Forced pair | Data |
|---:|---:|---:|---|---|
| 62 | \(1/63\) | \(60510117709/3875000000000\) | \(86\to40\to86\) | [Configuration](../verification/exact-polished-62.json) |
| 81 | \(1/82\) | \(2213699973440139/6560000000000000\) | \(86\to160\to86\) | [Configuration](../verification/exact-polished-81.json) |
| 94 | \(1/95\) | \(95198911049523/2584000000000000\) | \(136\to54\to136\) | [Configuration](../verification/exact-polished-94.json) |

The rational independent checker merges all closed bands on one time period. Plugging the listed time into every trajectory proves the reverse inequality for the radius. The [exact solver](polish_chain.py) checked cyclic interval chains by rational difference constraints. The [attainment receipts](../verification/kanako-ninth.log) and [forced-pair receipts](../verification/kanako-tenth.log) record the exact checks.

## Why a forced pair gives a genuine local minimum

At an exposed junction \(t\), only two riders meet the threshold radius \(d\). One arc ends at \(t\), and one begins there. Every other radius-\(d\) band misses a neighborhood of \(t\). If the two affected phase changes produce time delays \(\tau_a,\tau_b\) for the end and start respectively, strict coverage in this neighborhood requires \(\tau_a>\tau_b\), since equality leaves the common endpoint outside both open bands. This requirement persists for sufficiently small changes in all phases. A directed cycle among such junctions makes these strict inequalities impossible. The argument works with the actual nearby coverage alternatives, as every other runner is strictly away at each certified junction.

For an explicit common neighborhood, let \(\sigma\) be the minimum of \(d,1-2d\) and all positive gaps between the other runners' distances and \(d\) at the chosen junctions. Put \(v_*\) equal to the maximum speed. In each time interval of half-width \(h=\sigma/(4v_*)\) around a chosen junction, phase changes of magnitude less than \(h/2\) leave all other runners strictly outside the radius. The affected end and start remain in that interval and on their original branches. The required ordering of their endpoints therefore holds. The [exact junction checker](tight_cycles.py) evaluates each of these margins and emits the resulting neighborhood radius \(\sigma/(8v_*)\). The earlier [binding-cycle analyses](https://www.munimtech.com/research/shifted-lonely-runner-82-83) identify constraints in chosen orders of arcs. The exposed-junction check here also verifies the absence of a competing runner in the relevant neighborhoods.

## Search and scope

For a fixed runner removed from a candidate, the uncovered intervals project onto a phase circle at each trial speed. Their coverage by a moving arc is piecewise linear in its center. Sweeping the derivative jumps gives a best response with all other tracks frozen. [Search implementation](retime.cpp)

- At 58, start from tomdif's published 57-runner seed, add one runner, then allow joint position and speed changes. The best fixed-phase interval audit at \(200/11801\) still leaves total length approximately \(2.11937\cdot10^{-4}\) unfilled. Retiming one selected helper at the exact target \(1/59\), allowing every positive integer replacement speed not already used and any real phase, fails for all 58 deletions of that saved near miss. The largest finite speed cap among those checks is 216. [Input](../verification/best-58-1947.txt) · [Exact surgery receipt](../verification/kanako-fourth.log)
- At 84 the best of the recorded near misses leaves about \(1.58783\cdot10^{-6}\) unfilled at \(200/17001\). The analogous exact one-track check at \(1/85\) fails for the saved near miss, with maximum cap 469 over its 84 deletion cases. [Input](../verification/best-84-3709.txt) · [Exact surgery receipt](../verification/kanako-fourth.log)
- At 62 the starting point used the published simpler 63-runner configuration from MV2, adapting the field with nonzero phases. At 81 the best chain came from the MV2 80-runner shape, and at 94 it came from deleting speed 190 in Poliakova's 95-runner construction. The tested MV2 inputs were pinned to `633f7f5db4bca44d3a9b5466815bdde2c41d755a`. [MV2 input repository](https://github.com/munimtechnologies/shifted-lonely-runner/tree/633f7f5db4bca44d3a9b5466815bdde2c41d755a) · [Poliakova's rule](https://arxiv.org/html/2609.23952v1#S3) · [Deletion and retiming receipt](../verification/kanako-sixth.log)

Use `verify_cover.py ... --radius ... --attained-at ...` with the three rows above. To replay the exact obstruction, run `tight_cycles.py` on those same files. The forced pairs show where a successful extension of these searches needs a change of speeds or a larger change of phases. The independent [finite decision](finite-extension.md) handles arbitrary numbers of additions to a rational frozen core within its density assumption.
