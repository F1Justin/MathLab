# Prescribed logarithmic limits in Erdős problem 66

For every real $c>0$ there is **one infinite set of positive integers** $A$ such that

$$
\lim_{n\to\infty}\frac{r_A(n)}{\log n}=c,
\qquad
r_A(n)=\#\{(a,b)\in A\times A:a+b=n\}.
$$

The set may depend on $c$. The limit runs through all integers, with no exceptional subsequence. In additive number theory this asks how regularly a sparse set can represent every sufficiently large integer as a sum of two of its elements. The theorem prescribes the leading constant even at logarithmic growth.

[Paper and archived proof](https://doi.org/10.5281/zenodo.25121854) · [Original release](https://github.com/F1Justin/MathLab/releases/tag/erdos-66-limit-v1.0.0) · [Lean statements](Verify.lean) · [Comparison](comparator.json) · [Project metadata](formalization.yaml)

## Exact statements

For an ordered representation with $a\ne b$, both $(a,b)$ and $(b,a)$ count. A diagonal representation counts once. The upstream [indicator](FormalConjecturesForMathlib/Algebra/Group/Indicator.lean) is one on $A$ and zero elsewhere. Its [convolution](FormalConjecturesForMathlib/Combinatorics/Additive/Convolution.lean) with itself sums these products over `Finset.antidiagonal n`, the $n+1$ ordered pairs of naturals with sum $n$. In particular the set counted by `Set.ncard` is always finite, even when $A$ is infinite.

Every limit below casts the natural count to a real number and divides by `Real.log n`, the natural logarithm. The Lean filter is `Filter.atTop` on all natural numbers and the target is `nhds c`. Lean includes zero in the naturals. Its totalized real operations at $n=0,1$ have no effect on the limit.

| Declaration | Meaning |
|---|---|
| [`Erdos66.erdos_66`](FormalConjectures/ErdosProblems/66.lean#L52) | Some set of naturals and some nonzero real $c$ give this limit for `sumRep`. The statement allows zero in the set and does not require infinitude explicitly. The proof takes $c=1$. |
| [`Erdos66.prescribed_sumRep`](FormalConjectures/ErdosProblems/66.lean#L44) | For each real $c>0$, one infinite set consisting only of positive integers gives the prescribed limit for `sumRep`. |
| [`Erdos66.prescribed_ncard`](Erdos66.lean#L28) | The same prescribed-limit theorem with the cardinality of the set of ordered pairs in the full product, as displayed above. |
| [`Erdos66.sumRep_eq_ncard`](FormalConjectures/ErdosProblems/66.lean#L39) | For every set of naturals and every natural $n$, including zero, the indicator convolution is exactly the ordered count. No limit or positivity assumption is needed. |
| [`Erdos66.prescribed_unordered`](Erdos66.lean#L38) | For each $c>0$ there is a set of positive integers giving limit $c$ when only pairs with $a\le b$ count. |
| [`Erdos66.prescribed_strict`](Erdos66.lean#L45) | For each $c>0$ there is a set of positive integers giving limit $c$ when only pairs with $a<b$ count. |

The last two declarations are separate existence statements. If $d_A(n)$ is one when $n=2a$ for some $a\in A$ and zero otherwise, the two counts are $(r_A(n)+d_A(n))/2$ and $(r_A(n)-d_A(n))/2$. Starting with the ordered theorem at $2c$ therefore gives either limit $c$. Infinitude follows from positivity of the limit, since the sums of a finite set are bounded.

## Sources and scope

[Paul Erdős (1956), pp. 127 and 131](https://users.renyi.hu/~p_erdos/1956-17.pdf) gives the counting convention and asks for a nonzero limit. The [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/a370ac7b70407eff0cef2472ba36997aeba5a45f/FormalConjectures/ErdosProblems/66.lean#L40-L41) is preserved verbatim in the solution. Its two definition modules are unchanged. The problem module replaces the open proof with a derivation from the prescribed theorem and uses minimal imports in place of the catalogue machinery.

**Earlier verification.** The [published account](https://github.com/F1Justin/MathLab/blob/f0f9d9b8d42bcefc034d34df5224a9cdb61180e1/papers/editions/erdos-66-limit/erdos-66-limit.tex#L65-L74) cites a [Conjectures.io record for JenW1N](https://conjectures.io/results/dd63ba31-a22e-425a-a036-5f8318fd39ee) dated 11 December 2026 UTC for the existence of a nonzero limit. This describes the public target and makes no inference about the strength of the underlying proof. Novelty is unknown. We make no priority claim.

[Astronage](https://hexagonmath.org/pdf/2612.00888v1) obtained a zero limit. An [earlier MathLab paper](https://hexagonmath.org/2612.01081v1) obtained prescribed asymptotics on long intervals, with two-sided bounds of logarithmic order throughout the tail. The present theorem concerns a prescribed positive limit throughout the tail.

The [Lean argument in Appendix A](https://github.com/F1Justin/MathLab/blob/f0f9d9b8d42bcefc034d34df5224a9cdb61180e1/papers/editions/erdos-66-limit/erdos-66-limit.tex#L1352-L1652) uses finite probability spaces. Labeled sets of digits control representation counts and carries across changes of scale. Estimates for neighboring and distant stages give simultaneous control over any finite stretch of sufficiently late stages. Each stage depends only on a finite prefix of the set. [Prefix compactness](Erdos66/Compact.lean#L43) then gives a single set for the full tail. The almost-sure argument and sharper intermediate rates in the main text are outside this formalization. No numerical experiment supplies a premise.

The paper draws on the parabola constructions of [Cilleruelo, Ruzsa and Vinuesa](https://arxiv.org/abs/0909.5024) and [Zumalacárregui Pérez, Chapter 5](https://www.icmat.es/Thesis/AZumalacarreguiPerez.pdf), the prefix-dependent translations of Astronage, and the layered norm coloring of [Shi and Dong](https://arxiv.org/abs/2607.20752). The project proves the versions it uses.

## Check the proof

The project contains all 203 Lean source files in the [original proof distribution](https://github.com/F1Justin/MathLab/tree/f0f9d9b8d42bcefc034d34df5224a9cdb61180e1/papers/editions/erdos-66-limit/lean). It uses [Lean 4.35.0](lean-toolchain) and [Mathlib `56a00585`](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). The upstream problem catalogue used Lean 4.33.1. From the project root, run

```sh
lake exe cache get
lake build
lake env lean -j1 -DwarningAsError=true Verify.lean
```

[Verify.lean](Verify.lean) checks explicit statement types and prints axiom dependencies. The [original clean build and axiom reports](https://github.com/F1Justin/MathLab/blob/f0f9d9b8d42bcefc034d34df5224a9cdb61180e1/papers/editions/erdos-66-limit/lean/VERIFICATION.md) cover the released proof files. All six declarations above depend only on `propext`, `Classical.choice` and `Quot.sound`.

[comparator.json](comparator.json) selects the declarations for a separate comparison. [Challenge.lean](Challenge.lean) reproduces the indicator and convolution definitions and states the six theorems above. Its six `by sorry` placeholders belong exclusively to the statement side of the comparison. All definitions there are explicit.

[Solution.lean](Solution.lean) publicly imports `FormalConjectures.ErdosProblems.«66»` and never imports the Challenge. The 203 proof sources and the import-only Solution contain **zero unresolved proofs and zero unresolved definitions**. Following [formalization.yaml v0.4](https://github.com/mathlib-initiative/formalization.yaml/blob/main/formalization.yaml#L54-L62), the counts in [formalization.yaml](formalization.yaml) exclude the six Challenge placeholders. The original build record contains no Comparator verdict.

## Contributions and licenses

Chengyi Fang organized the MathLab project, specified the verification criteria, authorized the original release and is the responsible maintainer. OpenAI Codex agents developed the mathematics, wrote and revised the manuscript, formalized the results, audited the arguments and ran the verification. Codex agents also prepared the comparison materials. At preparation no part of the proof had been checked and understood by a human. There has been no external peer review.

The project uses the [MIT license](LICENSE). The Formal Conjectures Authors' indicator and convolution modules, the adapted problem file and code reproduced from them retain their [Apache 2.0](licenses/Apache-2.0.txt) terms. The original paper and its documentation are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
