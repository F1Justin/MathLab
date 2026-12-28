# Maximum-volume projections of a regular simplex in codimension two

[Paper](../../../papers/editions/simplex-projections/simplex-projections.pdf) · [Statements and proofs](../../../papers/editions/simplex-projections/lean/VERIFICATION.md) · [Verification record](release.json) · [Register](../RESULTS.md#ml12-ge30)

Version 1.0.1 adds two missing references to the introduction and compares the normalizations in Section 7. All definitions, statements and proofs between the definition of $W_N$ and the end of Corollary 1's proof agree byte for byte with version 1.0.0.

## Related work

The 28 December 2026 search covered the title and its variants, the balanced three-block formula, Gale contractions, the odd-cycle equation and Filliman's weighted polynomial. We checked preprints and repository versions on Zenodo, AIRR, arXiv and GitHub, with metadata from DataCite. Recheck these formulations at the next revision or when either source changes. We make no priority claim.

- [Zi-Ning Ye, v1](https://doi.org/10.5281/zenodo.25595337), 24 December 2026. In §4 a phase condition selects two sites for a weight transfer. The least positive spectral parameter decreases while the total weight stays fixed.
- [Lluis Eriksson, v1](https://doi.org/10.5281/zenodo.25650988), [AIRR, 16 December 2026](https://airr.science/papers/ARR-2026-69NAJGNZV58SM8MH/versions/v1/). The [source](https://github.com/lluiseriksson/filliman-simplex-codim2/blob/be98cb8124baaed75a65c005e3249cc734a79636/paper/main.tex#L193-L232) contracts a pair of vertices of a weighted odd star and compares operator norms. DataCite registered this version DOI on 26 December.

| Result | Comparison |
|---|---|
| [ML12-GE30](../RESULTS.md#ml12-ge30) · Theorem 1 | Ye §1 and Eriksson Theorem 1.5 give the same maximum and every equality plane. For $N=n+1=3q+r$ and $d=N-3$, all three use side length $\sqrt{2}$ and $d!$ times volume equal to $\sqrt{q^{3-r}(q+1)^r}$ at the maximum. The three coordinate sums vanish on the balanced blocks. |
| [ML12-GE31](../RESULTS.md#ml12-ge31) · Theorem 2 | In Ye §§3–5 take $f_j=z_{j+1}$. The least positive parameter $t_0$ controls every positive parameter. In Eriksson's order $N^2\lVert K_m(p)\rVert=N/t_0$. Theorems 1.3(d) and 1.4(d) yield the same sharp integer bound with strictness above length three. The all-ones triple gives $t_0=\sqrt{3}$ at total weight three. |
| [ML12-GE38](../RESULTS.md#ml12-ge38) · Corollary 1 | Ye §3 uses the identical odd-gap expansion in reciprocal coordinates. Sections 4–5 imply imaginary roots, maximal modulus $1/t_0$ and the balanced-triple equality condition. Eriksson states a matrix estimate. Its application to the polynomial uses the spectral identification in Section 7. |

Our proof uses the cutting formula even for coincident projected vertices. Lemma 2 keeps a zero of the transfer trace and replaces five matrices by three up to sign. Equations (7)–(9) give a quantitative estimate for the decrease in total weight.

## Formal scope

The [Lean signatures](../../../papers/editions/simplex-projections/lean/VERIFICATION.md) cover the orthogonal projection of the coordinate simplex with intrinsic Euclidean volume, existence and both directions of equality, the periodic equation and every complex root of the odd-gap polynomial. Section 7 is a written comparison. Ye supplies finite exact tests in Python. Eriksson §7 describes the scope of his [Lean proofs](https://github.com/lluiseriksson/filliman-simplex-codim2/blob/be98cb8124baaed75a65c005e3249cc734a79636/lean/FillimanCodim2.lean), including algebraic and combinatorial steps of the contraction. His spectral analysis and geometric argument are in the paper.

## Versions

[Version 1.0.1](release.json) · [GitHub](https://github.com/F1Justin/MathLab/releases/tag/simplex-projections-v1.0.1) · [Zenodo](https://doi.org/10.5281/zenodo.25713505) · [Hexagon 2612.09050v2](https://hexagonmath.org/2612.09050v2) · [TeX](https://hexagonmath.org/src/2612.09050v2) · [Compiled PDF](https://hexagonmath.org/pdf/2612.09050v2)

The [revision](https://github.com/F1Justin/MathLab/commit/fb57545c1cf026a8d005f6dd3f56bc1195756b04) appeared on 28 December 2026. The six files downloaded anonymously from GitHub and Zenodo match the release checksums. Both Zenodo versions belong to [the same work](https://doi.org/10.5281/zenodo.25676246). Hexagon serves the same TeX. The text on all six pages agrees after removing the Hexagon identifier and whitespace.

[Version 1.0.0](release-1.0.0.json) · [GitHub](https://github.com/F1Justin/MathLab/releases/tag/simplex-projections-v1.0.0) · [Zenodo](https://doi.org/10.5281/zenodo.25676247) · [Hexagon 2612.09050v1](https://hexagonmath.org/2612.09050v1) · [Original TeX](https://hexagonmath.org/src/2612.09050v1) · [Compiled PDF](https://hexagonmath.org/pdf/2612.09050v1)

The [original commit](https://github.com/F1Justin/MathLab/commit/bd476683e0cd05e5f2091ff5912340da9d3cc175) and both public archives provide the same six release files. The Hexagon TeX is byte-identical. The extracted page text agrees after removing the identifier and whitespace.

## Verification

From the repository root, check the working tree and the earlier edition without switching branches. The second command needs the original commit in the local Git history.

~~~sh
python3 -B research/index/phase-twelve/verify.py simplex-projections
python3 -B research/index/phase-twelve/verify.py simplex-projections --version 1.0.0
~~~

Append `--live` to check the public downloads. The Lean toolchain and all 45 proof and audit modules match the first release. A clean rebuild on 28 December reproduced all 37 axiom reports. Lean's default kernel accepted the same exported proof, SHA-256 `b12adc21fda1e1afe778bf39346576fea612334955c72bf2fae143b998439736`.

[Additional replay](../../../papers/editions/simplex-projections/lean/logs/recheck.log) · All six kernels accepted that export in a single run on one CPU.

Chengyi Fang initiated MathLab and specified the verification goals. OpenAI Codex agents developed the mathematics, wrote the manuscript and proofs and ran the checks. There was no independent human verification or peer review at release.
