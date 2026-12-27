# Five ranks determine strict interlacing for Motzkin excursions weighted at times one and two

Chengyi Fang · MathLab · 27 December 2026

For Motzkin excursions with independent nonnegative bonuses at times one, two and both, five ranks determine strict rightward interlacing with the unweighted polynomial of the same rank.

At each rank, a weighted zero must lie in each open gap between successive positive free zeros, with 1 added at the right. For all ranks from three onwards, it suffices to check ranks 4, 6, 8, 10 and 12. Each can fail alone. With no joint bonus the sole test is at rank 12. The sharp ratio of the first to the second bonus lies strictly between 0.5296 and 0.53.

[Paper](https://github.com/F1Justin/MathLab/releases/download/motzkin-threshold-v1.0.0/motzkin-threshold.pdf) · [TeX](https://github.com/F1Justin/MathLab/releases/download/motzkin-threshold-v1.0.0/motzkin-threshold.tex) · [Lean verification](lean/VERIFICATION.md) · [Citation](citations.bib) · [Release](https://github.com/F1Justin/MathLab/releases/tag/motzkin-threshold-v1.0.0)

## Reproduction

The source ZIP contains the standalone pdfLaTeX input. The PDF was built in UTC with `SOURCE_DATE_EPOCH=1798329600`, `FORCE_SOURCE_DATE=1` and shell escape disabled. Run pdfLaTeX until all references resolve. The reproduction ZIP contains the Lean sources, pinned manifest, build script, checksums and verification logs. See the [statement map and commands](lean/VERIFICATION.md).

## Provenance

The [previous two-row comparison](https://github.com/F1Justin/MathLab/blob/ca827f257368c80c404b1eeae616ad51a79a193f/research/priority-frontier/schubert/two_row_extension.md) gives simple real zeros for these weights. The [previous column bound](https://hexagonmath.org/pdf/2612.00305v1#page=2) includes nonincreasing weights and its [table (5)](https://hexagonmath.org/pdf/2612.00305v1#page=3) gives the fixed-rank sign identity. The present question asks when the zeros move strictly to the right of the positive free zeros in the same rank for every length.

Chengyi Fang initiated MathLab, set the research and verification goals and authorized publication. OpenAI Codex agents developed the mathematics, wrote the manuscript and Lean proofs and ran the checks. There was no independent human verification or peer review at release.

The paper and documentation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original code is licensed under the [MIT license](lean/LICENSE).
