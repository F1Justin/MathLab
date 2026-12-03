# RealRooted contribution review for the threshold-nine certificate

The [prepared documentation patch](realrooted-unrestricted-partitions.patch) adds one paragraph to the module that proves real-rootedness for **singleton-or-large** blocks. It describes the unrestricted family beside the existing definition, gives the threshold-nine counterexample, and links its published external proof. The patch adds seven lines including one separator.

## What the two repositories prove

| Source | Exact scope |
|---|---|
| RealRooted `936e7e962339ddb9e33c3435cad913a16f3418df` | The live `main` ref matched this commit on 3 December 2026. `RealRooted/CombinatorialExamples/BigBlockSingletons.lean` proves the Pólya-frequency property and oriented consecutive interlacing for recurrence-defined partitions whose blocks have size one or at least the threshold. Below the threshold only the partition into singletons is allowed. [Pinned source](https://github.com/PerAlexandersson/RealRooted/blob/936e7e962339ddb9e33c3435cad913a16f3418df/RealRooted/CombinatorialExamples/BigBlockSingletons.lean) |
| Upstream research issue 1773 | In its unrestricted polynomial \(P_{n,j}\), all partitions of the labelled set contribute and each block of size at least \(j\) contributes one mark. The status at the top of the issue acknowledges the threshold-nine counterexample and asks for an independent proof at thresholds four through eight. The maintainer's integer replay includes both \(-41/85\) and \(-60293/125000\) at row 18,420. [Issue](https://github.com/PerAlexandersson/RealRooted/issues/1773) · [Maintainer's exact replay](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7286964751) |
| MathLab `86f811ff942271f620e01e80e89aeb11104ee037` | The release tag `row18420-kernel-v1.0.0` resolves directly to this commit. For unordered blocks on a labelled ground set, `MathLab.PhaseTen.Counterexample.row18420_laguerre` proves \((P'(x))^2<P(x)P''(x)\) at \(x=-60293/125000\), and `MathLab.PhaseTen.Counterexample.row18420_not_splits` proves \(\neg P.\mathrm{Splits}\) over \(\mathbb R\). The combinatorial bridge identifies the coefficients with the cardinalities of the partition fibres. [Terminal declarations](https://github.com/F1Justin/MathLab/blob/86f811ff942271f620e01e80e89aeb11104ee037/research/phase-ten/lean/Row18420PureKernel.lean) · [Independent scope, combinatorial bridge and printed axioms](row18420-review.md) |

The archive contains 872 Lean modules. Its 288 row checks, 23 input checks and 46 checks for square products are kernel dependencies. Each terminal declaration reports exactly `propext`, `Classical.choice` and `Quot.sound`. The public release records 35,055,190 bytes for `row18420-kernel.zip`, with SHA-256 `f7d59443b8f8d4f7b05eece5ef0d74a8a53e746a108f081cca13677f900b5c55`. The two declarations concern this polynomial and evaluation point. Counting its nonreal roots, proving a first-failure index, and classifying all thresholds require separate results. [Public source archive and checksum](https://github.com/F1Justin/MathLab/releases/tag/row18420-kernel-v1.0.0) · [Block receipts](lean-all-blocks.json) · [Terminal run](lean-original-row.json)

## Where the reference belongs

Upstream directs research progress and unfinished questions to GitHub issues. A curated `RealRooted/Challenges/` page selects unconditional declarations checked inside the library. Its metadata names the theorem and source module, and a post-build catalog audit validates declaration kinds and transitive axioms. `docs/WORKHORSES.md` is generated. The other committed topic in `docs/` at this revision is `CenteredEulerian/`. The existing singleton-or-large module already explains the restriction on small blocks. The proposed addition gives a boundary example for its readers. The catalog's established Laguerre-inequalities module gives the general derivative criterion. [Upstream contribution rules](https://github.com/PerAlexandersson/RealRooted/blob/936e7e962339ddb9e33c3435cad913a16f3418df/README.md#contributing) · [Architecture and ownership](https://github.com/PerAlexandersson/RealRooted/blob/936e7e962339ddb9e33c3435cad913a16f3418df/ARCHITECTURE.md) · [Pinned docs tree](https://github.com/PerAlexandersson/RealRooted/tree/936e7e962339ddb9e33c3435cad913a16f3418df/docs) · [Laguerre criterion](https://github.com/PerAlexandersson/RealRooted/blob/936e7e962339ddb9e33c3435cad913a16f3418df/RealRooted/Challenges/Roots/LaguerreInequalities.lean)

## Patch verification and compatibility

The upstream Git tree entry and the local copy of the original file independently gave blob `aa80d0b5896324a3bae5d9660295f7dcdb828e2e`. A temporary repository indexed that exact blob at its original path. `git apply --check`, `git apply --check --index`, forward application, `git apply --reverse --check` and `git diff --check` each exited zero. The modified blob is `013ae995d4e7fe901166b0c45187e0cf936589db`. A byte comparison after removing the first Lean module comment showed that all remaining source bytes are identical. The patch's SHA-256 is `951fe481951d32aa504a617f50ba413e164a2022bf790db49e3e8d1cebcd102e`.

From a checkout at the specified RealRooted revision, set `patch` to the downloaded file's absolute path, then run

~~~sh
git rev-parse HEAD
git apply --check "$patch"
git apply "$patch"
git diff --check
~~~

RealRooted pins Lean 4.36.0 and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. MathLab pins Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. The external terminal module imports generated modules from its own project and uses its own polynomial definition, partition-coefficient theorem and first Laguerre inequality. A library port would need to express the unrestricted row in an importable upstream module, identify its coefficients, replay the checked integer dependencies under the new pins, and pass upstream's module, proof-status, build and axiom checks. The external terminal module starts with legacy imports; the current RealRooted tree requires the Lean module system for every tracked `.lean` file. The existing singleton-or-large row has different coefficients. Preparing this documentation patch involved no upstream Lean build and no clean recompilation of the external archive. [Upstream toolchain](https://github.com/PerAlexandersson/RealRooted/blob/936e7e962339ddb9e33c3435cad913a16f3418df/lean-toolchain) · [Upstream manifest](https://github.com/PerAlexandersson/RealRooted/blob/936e7e962339ddb9e33c3435cad913a16f3418df/lake-manifest.json) · [MathLab toolchain](https://github.com/F1Justin/MathLab/blob/86f811ff942271f620e01e80e89aeb11104ee037/formal/lean-toolchain) · [MathLab manifest](https://github.com/F1Justin/MathLab/blob/86f811ff942271f620e01e80e89aeb11104ee037/formal/lake-manifest.json)

## Proposed pull-request text

**Title**

Clarify the unrestricted partition case in BigBlockSingletons

**Description**

The module proves real-rootedness when every block is a singleton or has size at least the threshold. Its introduction now gives an example of what happens when all smaller block sizes are allowed. For partitions of a labelled 18,420-element set marked by blocks of size at least nine, the first Laguerre form is strictly negative at \(-60293/125000\). The paragraph links the external Lean 4.35.0 certificate and the discussion of this unrestricted family. [Source and replay instructions](https://github.com/F1Justin/MathLab/releases/tag/row18420-kernel-v1.0.0) · [Issue 1773](https://github.com/PerAlexandersson/RealRooted/issues/1773)

The patch applies to `936e7e962339ddb9e33c3435cad913a16f3418df`. `git apply --check` and `git diff --check` pass. The file is byte-identical outside the module comment. The external proof has yet to be ported to this repository's Lean 4.36.0 toolchain.
