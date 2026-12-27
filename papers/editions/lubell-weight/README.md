# The exponential rate of the minimum Lubell weight of a maximal antichain

Chengyi Fang · MathLab · 27 December 2026

A maximal antichain in the Boolean lattice can have Lubell weight as small as $2^{-n/2+O(\log n)}$. Its minimum has $n$th root tending to $1/\sqrt{2}$. These statements answer [Questions 1 and 2 of Horn, Paprzycki and Walsh](https://arxiv.org/pdf/2612.22488v1#page=21).

A binary matrix gives a finite upper bound by counting representations of a vector and linear functionals separating it from a span. A second construction uses lower supports with pairwise odd intersections. Adjoining their complements gives a complement-closed maximal antichain with the same exponential rate. The polynomial factor in the unrestricted minimum remains undetermined here.

[Paper](https://github.com/F1Justin/MathLab/releases/download/lubell-weight-v1.0.0/lubell-weight.pdf) · [TeX](https://github.com/F1Justin/MathLab/releases/download/lubell-weight-v1.0.0/lubell-weight.tex) · [Lean verification](lean/VERIFICATION.md) · [Citation](citations.bib) · [Release](https://github.com/F1Justin/MathLab/releases/tag/lubell-weight-v1.0.0)

## Reproduction

The source ZIP contains the standalone pdfLaTeX input. The PDF was built in UTC with `SOURCE_DATE_EPOCH=1798329600`, `FORCE_SOURCE_DATE=1` and shell escape disabled. Run pdfLaTeX until all references resolve. The reproduction ZIP contains the Lean sources, pinned manifest, build script, checksums and verification logs. See the [statement map and commands](lean/VERIFICATION.md).

## Provenance

The [earlier MathLab note](https://github.com/F1Justin/MathLab/blob/235d3d93a17ec1c4b5d8c86de36e565acc70411d/research/phase-twelve/antichains/proof.md) gives both constructions. Horn, Paprzycki and Walsh proved the lower exponential bound. The incidence count in the second construction is classical, as explained in the paper.

Chengyi Fang initiated MathLab, set the research and verification goals and authorized publication. OpenAI Codex agents developed the mathematics, wrote the manuscript and Lean proofs and ran the checks. There was no independent human verification or peer review at release.

The paper and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original code is licensed under the [MIT license](lean/LICENSE).
