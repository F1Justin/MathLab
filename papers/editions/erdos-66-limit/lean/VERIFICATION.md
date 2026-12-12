# Verification of the prescribed-limit theorem

This release compiles the proofs in [Erdos66.lean](Erdos66.lean) and the [Formal Conjectures problem module](FormalConjectures/ErdosProblems/66.lean). All 203 Lean sources and six other inputs to the verification are pinned in [INPUTS.sha256](INPUTS.sha256). The [module map](MODULES.md) follows the manuscript, including the finite-experiment argument of Appendix A.

## What was checked

The [upstream declaration](https://github.com/google-deepmind/formal-conjectures/blob/a370ac7b70407eff0cef2472ba36997aeba5a45f/FormalConjectures/ErdosProblems/66.lean#L40-L41) is reproduced verbatim, including its namespace and the two lines through `:= by`. The original problem module is never imported. The proof replaces the open proof body, drops the catalogue annotations and uses minimal imports. This is a standalone integration. The two definition modules are byte-for-byte upstream files, distributed under [Apache 2.0](licenses/Apache-2.0.txt).

| File at upstream commit `a370ac7b7040` | Git blob |
|---|---|
| Original problem 66 | `43a23e3e77b0427450514b3954c1bc2c7a5329b9` |
| [Convolution](FormalConjecturesForMathlib/Combinatorics/Additive/Convolution.lean) | `cb534ea66bd32dca892aa972e72b1bea83e58554` |
| [Indicator](FormalConjecturesForMathlib/Algebra/Group/Indicator.lean) | `9da52a928d03864f4b012662c0941b40e4888946` |

`Erdos66.sumRep_eq_ncard` proves for **every** set and natural number that upstream `sumRep` counts the ordered pairs in the full product with the specified sum. It uses upstream `sumRep_def` and [ordered_eq_ncard](Erdos66/Counting.lean#L18). The finite antidiagonal includes the diagonal once. The main theorems `prescribed_ncard` and `prescribed_sumRep` quantify over a positive real first, then choose one infinite set of positive integers before taking a limit over the whole natural-number tail. The denominator is `Real.log`. Choosing the constant one gives the upstream question. For either unordered convention the proof uses an ordered limit of twice the desired constant and controls the diagonal correction.

[Verify.lean](Verify.lean) assigns the proven declarations to nine independent explicit types. [StatementCheck.lean](StatementCheck.lean) imports only Mathlib. The 18 reports below include both forms of the main result, the original problem, the counting bridge and eight intermediate results.

## Reproduce

Use Lean 4.35.0 (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`) and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. The upstream catalogue itself pins Lean 4.33.1. The build reported here uses 4.35.0 with the upstream mathematics unchanged.

```sh
lake exe cache get
bash verify.sh
```

Start in this directory, in a fresh extraction with the pinned toolchain. Lake resolves packages from [lake-manifest.json](lake-manifest.json). The [dependency log](logs/dependencies.log) records nine clean checkouts from local Git object stores and a fresh extraction of Mathlib dependencies using the upstream cache. The [build log](logs/build.log) records an initially absent project build tree, 203 project modules built, 4030 Lake jobs including dependencies, zero warnings and zero errors. The recorded run invoked `lake build` after checking the hashes. The convenience script above also runs the statement checks directly and enforces the expected output. No proof depends on the numerical illustration.

## Original axiom reports

```text
info: Verify.lean:57:0: 'Erdos66.erdos_66' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:58:0: 'Erdos66.prescribed_sumRep' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:59:0: 'Erdos66.sumRep_eq_ncard' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:60:0: 'AdditiveCombinatorics.sumRep_def' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:61:0: 'Erdos66.prescribed_ordered' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:62:0: 'Erdos66.prescribed_ncard' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:63:0: 'Erdos66.prescribed_unordered' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:64:0: 'Erdos66.prescribed_strict' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:65:0: 'Erdos66.erdos_66_positive' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:66:0: 'Erdos66.erdos_66_expanded' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:67:0: 'Erdos66.symmetric_coloring' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:68:0: 'Erdos66.Remote.projection_estimate' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:69:0: 'Erdos66.Digit.wordInput' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:70:0: 'Erdos66.finite_digit' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:71:0: 'Erdos66.grids' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:72:0: 'Erdos66.Experiment.near' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:73:0: 'Erdos66.Experiment.far' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Verify.lean:74:0: 'Erdos66.Experiment.limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Scope and licensing

The formalized theorem uses finite experiments and compactness. The stronger intermediate rate and the almost-sure argument in the body of the paper are separate. OpenAI Codex agents developed the argument and formalization, wrote the manuscript and carried out the checks under the direction of Chengyi Fang. External peer review and independent human verification are not claimed. Original code is under [MIT](LICENSE). The three files under the Formal Conjectures prefixes retain their Apache notice.
