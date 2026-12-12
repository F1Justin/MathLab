# Checking the proof on two Lean releases

[Paper and source archive](https://doi.org/10.5281/zenodo.25121854) · [Release record](../README.md) · [Original bridge](../../../../papers/editions/erdos-66-limit/lean/FormalConjectures/ErdosProblems/66.lean#L38-L55)

**For every real $c>0$**, there is an infinite set $A$ of positive integers for which $r_A(n)/\log n$ tends to $c$ along the full sequence of natural numbers. Each ordered pair with sum $n$ counts once. Taking $c=1$ proves the nonzero-limit statement.

The two builds use the same theorem statements, definition files, and verification targets. Both use the finite-experiment argument of Appendix A. The results below do not cover every auxiliary estimate in the paper. OpenAI Codex generated the argument, formalization and checks under Chengyi Fang's direction. [JenW1N](https://conjectures.io/results/dd63ba31-a22e-425a-a036-5f8318fd39ee) has an earlier verification record for the original existence question. We make no priority claim.

## Rebuild

Run on Linux with Git, Python 3.10 or later, Bash and Lean managed by elan. Allow storage for two versions of Mathlib and for a clean checkout of Formal Conjectures. The commands below start in this directory. Set **release** to the absolute path of the lean directory extracted from [the v1.0.0 reproduction ZIP](https://github.com/F1Justin/MathLab/releases/download/erdos-66-limit-v1.0.0/erdos-66-limit-reproduction.zip), or use the checked-in path shown here.

~~~bash
set -euo pipefail
here=$PWD
release=$(cd ../../../../papers/editions/erdos-66-limit/lean && pwd)
work=$(mktemp -d)
sha256sum -c --quiet SHA256SUMS
export LEAN_NUM_THREADS=1 LAKE_NO_CACHE=1
python3 -B port/prepare.py "$release" "$work/port"
for dir in "$release" "$work/port"; do
  (
    cd "$dir"
    test ! -e .lake/build
    lake exe cache get
    bash verify.sh
    bash "$here/compare-statements.sh"
    lake env lean -j1 -DwarningAsError=true --run "$here/CheckClosure.lean"
  )
done
~~~

[prepare.py](port/prepare.py) verifies the locked release inventory and verification script. It applies [the compatibility patch](port/compat.patch) to a new directory. The patch changes 30 internal files. It adjusts imports and lemma names, proves a finite-sum bound via an injective image, and supplies explicit inequalities where automated positivity proofs time out. It changes none of the six files containing the entry points, verification statements, upstream problem or upstream definitions. The new build manifest has SHA-256 `870bfb13949d59c689b24d37d74ee13b518ec8ff7db380d3a7b85401a9e7a81f`.

## Compare with Formal Conjectures

~~~bash
git clone https://github.com/google-deepmind/formal-conjectures.git "$work/fc"
git -C "$work/fc" checkout --detach 79ee62f15b78fb47d33c4193315bdec9fa708bf0
(cd "$work/fc" && lake exe cache get)
bash check-upstream.sh "$work/port" "$work/fc"
~~~

[check-upstream.sh](check-upstream.sh) checks the Git blobs for the original question, indicator and convolution. It makes only the Erdos66 library visible from the port. The definition modules and FormalConjecturesUtil come from the upstream build. A temporary Lean module keeps the actual upstream declaration, replaces the missing proof with the proof from the release, and proves the prescribed-limit variant. The script checks the exact axiom lists of all four declarations. The original checkout remains clean.

| Declaration | What Lean checks |
|---|---|
| **Erdos66.sumRep_eq_ncard** | Equality of indicator convolution and the ordered cardinality for every set and index. |
| **Erdos66.prescribed_sumRep** | Prescribed positive limit, with positivity of all elements and infinitude explicit. |
| **Erdos66.erdos_66** | Original question with its original nonzero condition. |
| **Erdos66.erdos_66.variants.prescribed_limit** | Direct application of the prescribed theorem at the proposed catalogue type. |

## Independent checks

[compare-statements.sh](compare-statements.sh) compares fully elaborated output for nine types, the three upstream definitions and the original question before and after importing the project. The comparison is byte-for-byte within each Lean version. [CheckClosure.lean](CheckClosure.lean) traverses all declarations in all 203 project modules, including lemmas not needed by the main result. The program uses private views of theorem bodies and rejects any axiom set other than the three standard axioms. Neither diagnostic is imported by the proof.

~~~bash
(cd "$release" && bash "$here/replay.sh")
(cd "$work/port" && bash "$here/replay-port.sh")
~~~

The first command uses the Linux Lean 4.35.0 distribution with its bundled checkers. It exports the dependencies of the 18 roots printed by Verify.lean. The second uses Lean 4.33.1's own checker to replay the compiled Verify module and its imports in a fresh environment.

## Results

| Clean build | Mathlib revision | Project declarations | Theorems in project | Declarations reached |
|---|---|---:|---:|---:|
| [Lean 4.35.0](logs/lean-4.35.0.txt) | `56a005855ea17e0b0958f73ec801ae140b0a1679` | 4,420 | 3,228 | 77,653 |
| [Lean 4.33.1](logs/lean-4.33.1.txt) | `0df444a360eaa60ab8c11dca51a86af692955474` | 4,421 | 3,229 | 76,972 |

Both clean runs built all 203 modules without warnings. The 18 axiom reports and the full dependency traversals found exactly `propext`, `Classical.choice` and `Quot.sound`. The extra project theorem on 4.33.1 is the finite-sum helper. The [upstream run](logs/upstream.txt) uses the catalogue's own definitions and checks the same four conclusions against the same three axioms.

The [Zenodo rebuild](logs/zenodo-export-and-arithmetic.txt) produced a 586,225,975-byte export, byte-identical to the original, with SHA-256 `e7d41da66666a31318964e194c5f821f26d4108e5da1589409e05f213fa77198`. The [six checkers](logs/kernels.txt) accepted that export in a single completed run. They were Lean default, Lean paranoid, lean4lean, Nanoda, con-leche and con-ron. A separate [Nanoda run](logs/nanoda-and-lean.txt) printed the selected statements and the three allowed axioms. Checkers count declarations differently. Their inputs cover the 18 selected roots, while the traversal above starts from every project declaration.

Earlier checks paused when the host reached its memory pressure threshold. The two clean build logs and six-checker log above each cover one uninterrupted run. The [Lean 4.33.1 fresh replay](logs/fresh-4.33.1.txt) completed with exit status 0.

The log extracts preserve proof statements, axiom reports and checker output. They omit launcher diagnostics, resource telemetry and machine identifiers. Absolute temporary paths have been shortened. Timing and pretty-printing can vary across systems. The SHA-256 manifest here covers only this supplement. The v1.0.0 files and their manifests are unchanged.
