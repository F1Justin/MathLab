# Induced paths and stable substitutions in independence polynomials

Chengyi Fang · MathLab · 27 December 2026

Which nonnegative linear substitutions preserve real stability for every choice of positive vertex weights? A finite test on induced paths gives the answer. Pairwise nonproportional forms are possible exactly for graphs with a proper interval ordering.

The graph must be claw-free. Normalize each nonzero coefficient row to have sum one. On any induced path, take two edges with starting indices of opposite parity. Unless one edge collapses to a point, their two segments must lie on one line and have disjoint relative interiors. For prescribed signs on a claw-free graph, the corresponding test is that all sign changes on each induced path have the same parity.

[Paper](https://github.com/F1Justin/MathLab/releases/download/induced-paths-v1.0.0/induced-paths.pdf) · [TeX](https://github.com/F1Justin/MathLab/releases/download/induced-paths-v1.0.0/induced-paths.tex) · [Lean verification](lean/VERIFICATION.md) · [Citation](citations.bib) · [Release](https://github.com/F1Justin/MathLab/releases/tag/induced-paths-v1.0.0)

## Reproduction

The source ZIP contains the standalone pdfLaTeX input. The PDF was built in UTC with `SOURCE_DATE_EPOCH=1798329600`, `FORCE_SOURCE_DATE=1` and shell escape disabled. Run pdfLaTeX until all references resolve. The reproduction ZIP contains the Lean sources, pinned manifest, build script, checksums and verification logs. See the [statement map and commands](lean/VERIFICATION.md).

## Provenance

[Leake and Ryder](https://arxiv.org/pdf/1610.00805#page=10) treat the two extremes of proportional rows and separate vertex variables. For each fixed system of weights, [Borcea, Brändén and Liggett](https://arxiv.org/pdf/0707.2340#page=23) give the general homogenization equivalence. Here we classify the entire family of substitutions under all positive rescalings. A phase-weighted expansion based on [Bencs](https://arxiv.org/pdf/1409.2527#page=2) proves sufficiency. A perturbation violating the Laguerre inequality on a path gives the local obstruction.

Chengyi Fang initiated MathLab, set the research and verification goals and authorized publication. OpenAI Codex agents developed the mathematics, wrote the manuscript and Lean proofs and ran the checks. There was no independent human verification or peer review at release.

The paper and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original code is licensed under the [MIT license](lean/LICENSE).
