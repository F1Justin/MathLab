# Maximum-volume projections of a regular simplex in codimension two

[Paper](../../../papers/editions/simplex-projections/simplex-projections.pdf) · [Proofs and checks](../../../papers/editions/simplex-projections/lean/VERIFICATION.md) · [GitHub release](https://github.com/F1Justin/MathLab/releases/tag/simplex-projections-v1.0.0) · [Zenodo](https://doi.org/10.5281/zenodo.25676247) · [Receipts](release.json)

Version 1.0.0 is archived at [10.5281/zenodo.25676247](https://doi.org/10.5281/zenodo.25676247). The [tagged commit](https://github.com/F1Justin/MathLab/commit/bd476683e0cd05e5f2091ff5912340da9d3cc175) and both public archives provide the same six release files. We retrieved the files anonymously and matched their sizes and SHA-256 digests. DataCite lists the version DOI as findable.

[Hexagon 2612.09050v1](https://hexagonmath.org/2612.09050v1) · [TeX archive](https://hexagonmath.org/src/2612.09050v1) · [Compiled PDF](https://hexagonmath.org/pdf/2612.09050v1)

The public TeX file matches the GitHub and Zenodo release byte for byte. The extracted text on each page of the PDF agrees after removing the Hexagon identifier and whitespace.

Check the two archives against a checkout of MathLab from the repository root.

~~~sh
python3 -B research/index/phase-twelve/verify.py simplex-projections --live
~~~

Omit the final flag to compare only local files and verification records. For proof replay use the instructions in the Lean supplement.

Chengyi Fang initiated MathLab and specified the verification goals. OpenAI Codex agents developed the mathematics, wrote the manuscript and proofs and ran the checks. No independent human verification or peer review is claimed.
