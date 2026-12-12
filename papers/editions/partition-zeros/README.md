# Zeros of set partitions counted by large blocks

[Manuscript](partition-zeros.pdf) · [LaTeX source](partition-zeros-source.zip) · [Reproduction archive](partition-zeros-reproduction.zip) · [Independent extraction and replay](edition-replay.log) · [BibTeX](citations.bib) · [SHA-256](SHA256SUMS)

For a set partition with \(b\) blocks, give it weight
\((\kappa)_b/\kappa^b\) and mark blocks of size at least \(j\).
The main theorem gives simple negative zeros at all orders and
strict pairwise interlacing in each window of \(j+1\) consecutive
rows, simultaneously for every \(j\ge2\) and \(0<\kappa\le1\).
The case \(\kappa=1\) counts ordered partitions. The conclusion also
holds on an unspecified open neighborhood of one.

The 37 chapters develop the proof, the motion of roots at the common
edge, the angular transition for ordinary partitions, strict windows
in the growing critical band, first failures near odd cubes, limiting
zero distributions and a quantitative window uniform in shape.
Chapter 35 identifies the remaining questions and computational scope.
Chapters 36 and 37 turn the real-axis mass into a count of actual nonreal zeros at fixed positive finite shape. Their [source](https://github.com/F1Justin/MathLab/blob/458a1d7/research/phase-eleven/partition-zeros/ordered/gamma-physical.md) supplements the original 35 chapters. The first 35 chapters use the [research notes and theorem register](../../../research/phase-eleven/partition-zeros/README.md)
at [853efcb](https://github.com/F1Justin/MathLab/tree/853efcbed71c21fa7e5a94cc2535f875a3b29c24/research/phase-eleven/partition-zeros).

## Reproduction

Compile the standalone LaTeX source twice using pdfLaTeX with a
full TeX Live installation. No network access or external figures
are required. The PDF contains links to the earlier proofs.

~~~sh
pdflatex -halt-on-error partition-zeros.tex
pdflatex -halt-on-error partition-zeros.tex
~~~

Extract the reproduction archive separately. Use unoptimized Python
3.11 or later and python-flint 0.9.0. The archive includes the
integer certificates. It does not need a numerical solver.

~~~sh
python3 -B replay.py manifest
python3 -B replay.py all
~~~

The first command checks hashes. The second runs the checks used
in the manuscript. The algebraic checks for analytic chapters have
the finite scope described in the notes. The [Lean project](../../../research/phase-eleven/partition-zeros/lean/README.md)
has separate dependencies and instructions.

Chengyi Fang directed the project. AI systems developed the
arguments, programs and manuscript, with separate model contexts
for adversarial reviews. There has been no external peer review.
The expository text is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Original code is [MIT licensed](../../../LICENSE).

The [supplement](finite-shapes-and-lean.zip) preserves the fixed-shape algebra checker and its original log. From the extracted directory run
`python3 -B research/phase-eleven/partition-zeros/ordered/check_gamma_physical.py`.
The Lean source and logs record the threshold-nine prefix through 100
and the signed Graeffe implication, with the pinned environment described in the Lean README.
The interval 101–18419 uses the earlier Arb computation. The endpoint
18420 has its own kernel proof. No new Lean build was used for this edition.
