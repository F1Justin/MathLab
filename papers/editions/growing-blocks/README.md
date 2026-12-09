# Growing block thresholds in set partitions

[Main paper](growing-blocks.pdf) · [Proof supplement](growing-blocks-proofs.pdf) · [LaTeX source](growing-blocks-source.zip) · [Exact checks](growing-blocks-reproduction.zip) · [BibTeX](citations.bib) · [SHA-256](SHA256SUMS)

For \(P_{n,j}(t)\) counting all unordered set partitions by their number of blocks of size at least \(j\), every fixed positive-power threshold gives simple negative zeros uniformly in that range. The largest failing threshold is asymptotic to \(\tfrac12W(n)^{3/2}\). The manuscript proves the critical lower arc of simple nonreal zeros and the one-sided \(3/8\) correction to the upper bound. It also records logarithmic-slope spacing and directed interlacing in the two specified growing windows. All logarithms are natural.

This first preprint edition dates from 9 December 2026. The earliest result sources and their fixed Git revisions are listed in the proof supplement. The original question and the prior fixed-threshold paper are independently available. [Original conjecture](https://mathoverflow.net/q/462360) · [Fixed-threshold classification](https://hexagonmath.org/2611.01129v4)

## Reproduction

Extract the source archive into an empty directory. With pdfTeX distributed with TeX Live 2026, the packages lmodern, microtype, amsmath, amssymb, amsthm, geometry, xcolor and hyperref are sufficient. The archived build used pdfTeX 1.40.29 and Latexmk 4.87.

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error growing-blocks.tex growing-blocks-proofs.tex
~~~

Extract the reproduction archive separately and run the exact verifier with CPython 3.14.7. It uses the standard library.

~~~sh
python3 -I check_coefficients.py
~~~

The verifier checks the insertion recurrence against the count obtained by choosing the block containing the minimum label, the factorial-moment identity against an independent integer recurrence, and the unshifted and shifted coefficient inequalities for \(0\le n\le60,\ 2\le j\le61\). The asymptotic results use the analytic proofs in the paper and supplement. The computational checks provide finite evidence about their algebraic inputs.

Chengyi Fang initiated and directed MathLab and is the contact for corrections. AI systems developed the arguments, code and manuscript. A separate model context re-derived the adopted estimates and checked the scope. Independent human verification of these proofs has not been recorded. The original text is [licensed CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [original code license](https://github.com/F1Justin/MathLab/blob/main/LICENSE) is MIT.
