# Maximum-volume projections of a regular simplex in codimension two

Chengyi Fang · MathLab · 27 December 2026

For a regular $n$-simplex of side $\sqrt2$, the largest $(n-2)$-dimensional projection has volume $\sqrt{abc}/(n-2)!$, where $a+b+c=n+1$ and the three integers differ by at most one. We determine all maximizing planes.

Take the $N$ coordinate vectors as the vertices, with $N=n+1$. Each maximizing subspace arises from a partition into three blocks of sizes $a,b,c$ by setting the sum on each block to zero. A formula for the projected volume uses a two-dimensional Gale diagram and remains valid when projected vertices coincide. Optimizing for a fixed sequence of signs produces a periodic equation on an odd cycle. Its sharp spectral estimate also bounds all complex roots of the weighted diagram polynomial.

[Paper](https://github.com/F1Justin/MathLab/releases/download/simplex-projections-v1.0.0/simplex-projections.pdf) · [TeX](https://github.com/F1Justin/MathLab/releases/download/simplex-projections-v1.0.0/simplex-projections.tex) · [Lean verification](lean/VERIFICATION.md) · [Citation](citations.bib) · [Release](https://github.com/F1Justin/MathLab/releases/tag/simplex-projections-v1.0.0)

## Reproduction

The source ZIP contains the standalone pdfLaTeX input. The PDF was built in UTC with `SOURCE_DATE_EPOCH=1798329600`, `FORCE_SOURCE_DATE=1` and shell escape disabled. Run pdfLaTeX until all references resolve. The reproduction ZIP contains the Lean sources, pinned manifest, build script, checksums and verification logs. See the [statement map and commands](lean/VERIFICATION.md).

## Provenance

[Filliman](https://www.ams.org/journals/tran/1990-317-02/S0002-9947-1990-0989573-6/S0002-9947-1990-0989573-6.pdf) proved the maximum in this codimension through simplex dimension eight and proposed the balanced configuration in general. See also [Pandis, Conjecture 1.1](https://arxiv.org/pdf/2601.18436v1#page=2). [Zhou](https://arxiv.org/abs/2612.37348v1) studies the minimum. Here the maximum and its equality cases are proved in codimension two for every simplex dimension at least three.

Chengyi Fang initiated MathLab, set the research and verification goals and authorized publication. OpenAI Codex agents developed the mathematics, wrote the manuscript and Lean proofs and ran the checks. There was no independent human verification or peer review at release.

The paper and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original code is licensed under the [MIT license](lean/LICENSE).
