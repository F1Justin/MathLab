# The exponential rate of the minimum Lubell weight of a maximal antichain

[Paper](../../../papers/editions/lubell-weight/lubell-weight.pdf) · [Proofs and checks](../../../papers/editions/lubell-weight/lean/VERIFICATION.md) · [GitHub release](https://github.com/F1Justin/MathLab/releases/tag/lubell-weight-v1.0.0) · [Zenodo](https://doi.org/10.5281/zenodo.25675303) · [Receipts](release.json)

Version 1.0.0 is archived at [10.5281/zenodo.25675303](https://doi.org/10.5281/zenodo.25675303). The [tagged commit](https://github.com/F1Justin/MathLab/commit/0a8c563dbe9208e544bf28ed41c95a255bee2f7f) and both public archives provide the same six release files. We retrieved the files anonymously and matched their sizes and SHA-256 digests. DataCite lists the version DOI as findable.

[Hexagon 2612.09018v1](https://hexagonmath.org/2612.09018v1) · [TeX archive](https://hexagonmath.org/src/2612.09018v1) · [Compiled PDF](https://hexagonmath.org/pdf/2612.09018v1)

The public TeX file matches the GitHub and Zenodo release byte for byte. The extracted text on each page of the PDF agrees after removing the Hexagon identifier and whitespace.

Check the two archives against a checkout of MathLab from the repository root.

~~~sh
python3 -B research/index/phase-twelve/verify.py lubell-weight --live
~~~

Omit the final flag to compare only local files and verification records. For proof replay use the instructions in the Lean supplement.

Chengyi Fang initiated MathLab and specified the verification goals. OpenAI Codex agents developed the mathematics, wrote the manuscript and proofs and ran the checks. No independent human verification or peer review is claimed.
