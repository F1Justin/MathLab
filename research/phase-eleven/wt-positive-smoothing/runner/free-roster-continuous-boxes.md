# A free choice of roster and continuous phase boxes

**Theorem.** In the attached 65-runner catalogue of 124 continuous phase intervals for 75 speeds, no choice of at most 65 distinct speeds and one phase in one of the intervals for each chosen speed gives a strict covering at \(1/66\). Every listed phase half-width is \(1/175\). The SAT instances at 58 and 94 returned unknown under the stated limit. [Catalogue and exact constraints](../verification/free-65.json) · [Run log](../verification/free.log)

## Reduction to difference logic

An option \((v,p,w)\) represents speed \(v\) and phase \(p+[-w,w]\) modulo one. Use a Boolean for each option and require at most one option at each speed, with at most \(n\) speeds in total. The catalogue is free to omit any of its speeds. A result using fewer than \(n\) speeds can be padded with distinct unused speeds without weakening coverage.

Let \(P\) be a common denominator of all \(p,w\), let \(V\) be the least common multiple of the catalogue speeds, and \(B_{\max}=2\sum_v V/v\), summing over distinct speeds. The [rational separation of optimal covering radii](../../two-column-interlacing/runner/critical-radius-spacing.md) applies separately to each roster of options. Its \(P\) may be replaced by the common \(P\), and every simple difference cycle has slope at most \(B_{\max}/V\). There are finitely many rosters, so a strict cover exists exactly when a closed cover exists at
\[
                     r=\frac1{n+1}-\frac1{(n+1)P B_{\max}} .
\]
The endpoints for a selected option are \((k-p\pm r)/v+d\), where its time shift obeys \(|d|\le w/v\). Multiply by \(V\operatorname{lcm}(P,\operatorname{den}(r))\). Every bound for a fixed overlap chain then has integral right side. Rounding down all feasible shifts on this scaled ruler preserves every such difference inequality and all phase bounds. Hence integer shifts suffice for the closed-cover test.

The solver starts with point constraints. If a model leaves a gap, it adds a covered-midpoint constraint and, when the gap is preceded by an arc, the condition that an enabled arc whose right endpoint is in \([0,1)\) has an enabled successor covering that endpoint and extending strictly beyond it. Both constraints are necessary for closed coverage. For integer shifts the strict extension is exactly a difference of at least one scaled unit. This process does not freeze the chain, reserve slots for a base seed, or prescribe which speed supplies a successor. A feasible model is accepted only after a separate exact union of the resulting rational intervals. A finite subset of necessary rules already suffices for the 65-runner infeasibility.

As inputs, the generator clusters near phases from three aligned candidates and adds the best options at up to eight speeds suggested by their residual gaps. The resulting negative certificate applies to the attached rational boxes. Unrestricted speeds and phases remain open for these sizes.

## Exact replay

The 65-runner receipt records all 3,715 necessary rules. Regenerating these clauses and passing them to cvc5 independently gives \(\mathrm{unsat}\). The positive control uses the [existing 95-runner seed](../../quartic-colouring/runner/seed-095.json), with every phase fixed and the roster still optional. The solver recovers the complete cover, and a separate rational sweep finds zero gaps at its strict radius. [Control and both solver results](../verification/replay.log)

From the main checkout, regenerate the 65-runner SMT input from the archived boxes and constraints with the following commands. The replay requires the same Python Z3 and cvc5 bindings used for the recorded run.

~~~sh
python3 research/phase-eleven/wt-positive-smoothing/runner/free_boxes.py 65 /tmp/free-65-replay.json \
  --replay research/phase-eleven/wt-positive-smoothing/verification/free-65.json --smt2 /tmp/free-65.smt2
python3 research/phase-eleven/wt-positive-smoothing/runner/replay_cvc5.py /tmp/free-65.smt2
~~~
