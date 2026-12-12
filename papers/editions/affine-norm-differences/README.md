# Translation primitives of zero-free affine norms over finite fields

We classify the directions in which a zero-free affine norm is a polynomial-function difference in two regimes, quartic extensions at every rank and arbitrary extensions at rank one less than the degree. The classification includes the small fields and the quadratic exception in characteristic two.

[Paper](affine-norm-differences.pdf) · [Source](affine-norm-differences-source.zip) · [Reproduction](affine-norm-differences-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape affine-norm-differences.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

Run python3 -B check-maximal-norm-differences.py with the standard library. Compare the q,d lines in check.log. This is an illustrative finite test for chosen maximal-rank data. The proof treats every admissible affine offset. The log extracts the relevant lines of a joint run with two independent polynomial checks. Peak memory refers to the whole run.

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
