# Zeros of set partitions counted by large blocks

[Manuscript](partition-zeros.pdf) · [LaTeX source](partition-zeros-source.zip) · [Reproduction archive](partition-zeros-reproduction.zip) · [Independent extraction and replay](edition-replay.log) · [BibTeX](citations.bib) · [SHA-256](SHA256SUMS)

For a set partition with \(b\) blocks, give it weight
\((\kappa)_b/\kappa^b\) and mark blocks of size at least \(j\).
The main theorem gives simple negative zeros at all orders and
strict pairwise interlacing in each window of \(j+1\) consecutive
rows, simultaneously for every \(j\ge2\) and \(0<\kappa\le1\).
The case \(\kappa=1\) counts ordered partitions. The conclusion also
holds on an unspecified open neighborhood of one.

The 35 chapters develop the proof, the motion of roots at the common
edge, the angular transition for ordinary partitions, strict windows
in the growing critical band, first failures near odd cubes, limiting
zero distributions and a quantitative window uniform in shape.
Chapter 35 identifies the remaining questions and computational scope.
The text uses the [research notes and theorem register](../../../research/phase-eleven/partition-zeros/README.md)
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
