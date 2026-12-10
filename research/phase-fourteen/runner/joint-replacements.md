# Continuous phase and speed surgery for shifted runners

The exact box solver now allows several speed and phase alternatives per slot, with distinct selected speeds. With just one replaced slot, a geometric test often enumerates **every** positive integer speed and every allowed replacement phase, while the other runners can all move within their continuous phase boxes.

## Exact exclusions

Here \(r\) denotes the test radius and \(w\) is the half-width for the ordinary phases. Each row is an exclusion of closed coverage at its listed \(r\).

| Seed | \(r\) | \(w\) | Joint changes ruled out |
|---|---:|---:|---|
| 58, seed 1947 | \(1/59\) | \(3r/2\) | All phases at the original speeds |
| 58, seed 1947 | \(1/59\) | \(4r/5\) | One to four alternatives in the 75-option menu |
| 84, seed 3709 | \(1/85\) | \(4r/5\) | One to four alternatives in the 100-option menu |
| 58, seed 1947 | \(1/59\) | \(r/10\) | Any one slot at any positive integer speed and real phase, all 58 slots |
| 69, polished MV2 seed | \(1/70-10^{-12}\) | \(r/50\) | Any one slot at any positive integer speed and real phase, all 69 slots |

In each finite menu the base option is included. An alternative can use a new speed or a distinct nominal phase at an existing speed. For 58 the menu uses seeds 4583 and 1907 and a bounded shortlist from the earlier changed-speed scout, and for 84 it uses seeds 1003 and 9803 and the corresponding shortlist. The frozen receipt gives the actual choices with exact rationals. A critical-radius exclusion also excludes any smaller covering radius for the same allowed phases. The 58-runner complete one-slot search had largest geometric speed cap 2268. Its 69-runner counterpart had largest cap 752. [Search log](../verification/runner-critical.log) · [All-speed logs](../verification/runner-unrestricted-slot.log) · [Narrow 69-runner log](../verification/runner-69-detailed.log)

All five systems returned unsatisfiable in Z3 and cvc5. The independent replay uses the same geometric reduction, reconstructs the necessary constraints from the frozen rational menu, and solves the resulting QF_IDL formula with a second solver. This is solver-backed evidence for the specified boxes. The first, noncritical transfer also timed out in a separate 81-runner menu. A wider \(r/10\) search at 69 ruled out the 65 slots with a finite cap obtained from the geometric test, leaving four slots outside that search. [Independent solver log](../verification/runner-cvc5.log) · [Frozen menus and constraint lists](../verification/runner)

## Reconstructing the complete one-slot menu

Fix a slot and delete it. If a surviving phase is permitted to move by at most \(w\), its possible union of bands is exactly its nominal band at radius \(r+w\). Find the gaps in the combined enlarged bands of the survivors. A replacement must cover each of these gaps, including the endpoints by closure. If the longest gap has length \(L>0\), then any replacement speed \(v\) satisfies \(v\le\lfloor2r/L\rfloor\), because its distinct bands are separated and no one band is longer than \(2r/v\).

For each integer \(v\) in this finite range, except speeds already in the surviving set, intersect the allowed phase intervals from every gap \([a,b]\). For a single gap the phase interval is
\[
                 [-v a-r,\,-v b+r]\pmod 1 .
\]
This comes from requiring one band to cover the entire gap. The intersections are rational intervals on the phase circle. Use their centers and exact half-widths as the possible replacement options. This includes a new phase at the old speed. If the enlarged bands have no gap, this argument gives no cap for that slot. The broader 69-runner experiment records exactly which slots it leaves out.

## Exact reductions and replay

At radius \(r\), a nominal track \((v,p)\) contributes arcs \([(k-p-r)/v,(k-p+r)/v]\). Changing its phase in its box translates every arc by the same \(d\) satisfying \(|d|\le w/v\), with the appropriate half-width for that option. Scale time by \(\operatorname{lcm}(v)\) times the common multiple of the denominators of \(r\), all centers and all half-widths. Arc endpoints and translation bounds become integers. The solver chooses one option in every slot, forbids repeated selected speeds, and bounds the number of alternatives.

The integer lattice is sufficient for exact continuous feasibility. Fix any cover and one covering chain that starts at \(0\), ends at the final time, overlaps at every consecutive pair and has nondecreasing right endpoints. All its inequalities, including the boxes, are integer difference bounds against each other and against a fixed zero coordinate. Every feasible such system has integer potentials by the shortest-path construction with an artificial source. These potentials still give a cover by the corresponding chain. A user-specified coarser grid need not have this property and is not used in the table.

The solver initially imposes coverage only at specified rational times. For a model with a gap, add a necessary constraint at its midpoint. Also add a necessary continuation at the end of the arc just before the gap, if there is such an arc. That continuation says that if the arc is selected and ends before the final time, at or after zero, an enabled arc must start no later than that endpoint and end strictly later. On the integer lattice the strict inequality becomes an integer difference bound with a one-unit shift. Skipping all other gap constraints preserves the validity of an exclusion. A satisfying covering model is independently checked by merging its exact rational arcs.

Reconstruct the SMT-LIB formula for a frozen exclusion with the following command, run from this directory.

    python3 phase_sat.py <receipt> --replay --smt2 <output>

The receipt contains the option widths when they differ and all added time and continuation constraints. The SMT-LIB file can be checked by any solver supporting quantifier-free integer difference logic. [Implementation](phase_sat.py) · [Independent exact cover verifier](../../phase-eleven/runner/verify_cover.py)

## An exact threshold row at 69

The [pinned MV2 seed](https://github.com/munimtechnologies/shifted-lonely-runner/blob/633f7f5db4bca44d3a9b5466815bdde2c41d755a/runs/rules/wall_n069.json) admits exact rational retiming with closed radius \(1/70\). The independently merged cover and the exposed junction at \(81642821317292042001/161000000000000000000\) show that this radius is attained. Another exposed junction gives the opposite directed edge. The pair \(2\to138\to2\) therefore obstructs strict improvement in a neighborhood with the same speeds. This verifies an earlier published binding pair in a particular exact phase configuration. [Exact retiming](../verification/runner/polished-69.json) · [Exposed-junction verification](../verification/runner-69-detailed.log)

## Deletions from the 79-runner cover

Rank individual deletions by uncovered length at \(1/79\) in the published 79-runner configuration. For each of the four least exposed speeds \(152,154,156,158\), delete that speed and search the 78-runner remainder at \(r=1/79-10^{-12}\). Use half-width \(3r/5\), an 85-option menu from the candidate scout, and up to two slot alternatives, including zero. Each exact system returns unsatisfiable and replays from its own frozen constraint list. These searches extend the comparison to 78 runners and leave other speed sets and phase regions open. [Original 79-runner configuration](https://www.munimtech.com/research/shifted-lonely-runner-82-83) · [Four replay results](../verification/runner78-replay.log)

## Minimum fixed-phase subsets at the 58-runner threshold

At radius \(1/59\), the listed publicly known covers have the following exact minimum numbers of tracks if their phases and speeds stay fixed. The source commit is pinned in the certificate.

| Source configuration | Minimum tracks | Individually forced |
|---|---:|---:|
| 63, simple rule | 60 | 60 |
| 79 | 63 | 59 |
| 80 | 65 | 65 |
| 82 | 64 | 62 |
| 83, first exact cover | 65 | 65 |
| 83, second exact cover | 65 | 65 |

A witness time belongs only to the listed set of trajectories at the closed radius. An individually forced speed has a singleton witness. The 79-runner case also has four witnesses whose respective covering sets are \(\{78,156\}\), \(\{76,154\}\), \(\{72,146\}\) and \(\{134,138\}\). These four sets are disjoint from one another and from every singleton. Likewise the 82-runner case has two disjoint additional pairs. Thus any covering subset needs at least one track for each witness. The certificate also supplies a subset of the indicated cardinality in every case. Substitution of the rational witness times into all trajectories verifies the lower bounds, and exact closed-interval merging verifies each matching upper bound. [Public inputs](https://github.com/munimtechnologies/shifted-lonely-runner/tree/633f7f5db4bca44d3a9b5466815bdde2c41d755a) · [Exact witnesses and subsets](../verification/runner/fixed-public-deletions-58.json)

For six selected deletions from the 63-, 82- and 83-runner covers, the retiming scout used up to 720 sweeps, then the integer solver tested all phase displacements up to \(4r/5\) and up to two alternatives from each frozen menu at \(r=1/(n+1)-10^{-12}\). All six exact systems were unsatisfiable. At the separate scout radius \(200/11801\), the best new 58-runner candidate leaves total uncovered time \(5.0497448652\cdot10^{-6}\), checked by rational interval merging. [Guarded run](../verification/runner-public-rephase.log) · [Best 58-runner scout](../verification/runner/public63-to58-a-polished.txt)

At the two affine seeds, a separate run with half-width \(4r/5\), up to two replacements and multiples \(p,2p,3p,4p\) in the replacement menu reached the solver time limit. The all-speed two-slot theorem uses the smaller half-widths \(1/3835\) and \(1/15860\). [Wider run](../verification/runner-affine-multiples-replay.log) · [All-speed theorem](truncated-affine-threshold.md#completion-for-all-pairs-of-replacements)
