# Prescribed logarithmic limits for additive representations in Erdős problem 66

For **every prescribed real $c>0$**, one infinite set $A$ of positive integers satisfies

$$\lim_{n\to\infty}\frac{\#\{(a,b)\in A^2:a+b=n\}}{\log n}=c.$$

The limit runs through all integers. Ordered pairs are counted with the diagonal once. Both unordered conventions also admit any prescribed positive limit.

[Paper](erdos-66-limit.pdf) · [TeX](erdos-66-limit.tex) · [Lean statements](lean/Verify.lean) · [Formal Conjectures proof](lean/FormalConjectures/ErdosProblems/66.lean) · [Verification](lean/VERIFICATION.md) · [Zenodo](https://doi.org/10.5281/zenodo.25121854) · [Release](https://github.com/F1Justin/MathLab/releases/tag/erdos-66-limit-v1.0.0)

[Conjectures.io](https://conjectures.io/results/dd63ba31-a22e-425a-a036-5f8318fd39ee) records an earlier Lean verification for JenW1N on 11 December 2026 UTC. Its public target asks for existence of a nonzero limit. This paper gives the quantified result above. We make no claim of priority. The [earlier MathLab paper](https://hexagonmath.org/2612.01081v1) addressed long intervals.

## Reproduce

In `lean/`, run `lake exe cache get` and `bash verify.sh`. The complete project uses Lean 4.35.0. It includes the upstream indicator and convolution files and proves the [original statement](https://github.com/google-deepmind/formal-conjectures/blob/a370ac7b70407eff0cef2472ba36997aeba5a45f/FormalConjectures/ErdosProblems/66.lean#L40-L41) as `Erdos66.erdos_66`. A clean build compiled all 203 project modules with no warnings or errors. All 18 axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. See the [log](lean/logs/build.log) and [module map](lean/MODULES.md).

The reproduction ZIP includes this Lean tree, the numerical illustrations (`python3 check-limit.py`, Python 3.10+) and an internal SHA-256 manifest. The source ZIP contains the standalone pdfLaTeX input. Run pdfLaTeX three times. The released PDF used TeX Live 2026 with `SOURCE_DATE_EPOCH=1797073200`, `FORCE_SOURCE_DATE=1` and UTC.

## Provenance

Chengyi Fang (MathLab) directed the project, specified the verification criteria and authorized release. OpenAI Codex agents developed the mathematics, wrote and revised the text, formalized the proof, conducted the audits and ran the verification. No independent human verification or peer review is claimed.

The [earlier hash manifest](https://github.com/F1Justin/MathLab/commit/88fbf9b228d15af1096513a5dbbdf31c46f42e8f) and [GitHub issue 2](https://github.com/F1Justin/MathLab/issues/2) concern private snapshots. The latter records SHA-256 `692a57934e66318ae44913dbe5b4390dec08b74c1b53600c70fc91c561c6286f` of a private sealed ZIP. The public distribution has its own checksums. It omits private records and machine identifiers, adds the upstream bridge and revises the exposition and credits. Neither timestamp establishes precedence over third parties.

Paper and documentation [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code [MIT](lean/LICENSE). The two upstream modules and modified problem file [Apache 2.0](lean/licenses/Apache-2.0.txt).
