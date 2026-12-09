# Zeros of Schubert matroid Z-polynomials for arbitrary Ferrers shapes

[Manuscript](schubert-general.pdf) · [LaTeX](schubert-general.tex) · [BibTeX](citation.bib) · [Checksums](SHA256SUMS)

Run python3 verify.py with CPython 3.14.7. The standard-library check covers the following. Compare direct path enumeration, renewal, the midpoint identity and one-arc counts on all 255 masks in ranks 1 through 8 at four rational arguments.

Build with latexmk -pdf -halt-on-error schubert-general.tex in TeX Live 2026. The mathematical conclusions use the written proofs.

## Version 1.0.0

The proof collects the bulk and arcsine result (b7fc6e2), the annulus and spacing (ae8ff7d), the explicit and uniform conformal bounds (6ada04b, 5a66e13), and extreme roots and Bessel limits (dd754a7). The two-wave expansion is now proved directly from the first-return symbol. The earlier long-column manuscript has an all-zero conclusion on restricted boards.

The manuscript describes authorship and AI assistance. The manuscript is CC BY 4.0. The verifier is MIT.
