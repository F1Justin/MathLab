# Weighted product domination for incidence graphs of finite geometries

We prove a column-weighted Vizing inequality against arbitrary finite graph partners for finite planes, projective point–hyperplane incidence graphs and finite generalized quadrangles. The ordinary inequality has a surplus per nontrivial partner component except for the binary projective three-space, where we give an equality partner.

[Paper](vizing-incidence.pdf) · [Source](vizing-incidence-source.zip) · [Reproduction](vizing-incidence-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape vizing-incidence.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

Run python3 -B check_generalized_quadrangle.py with assertions enabled. The only inputs are the integer bounds in generalized-quadrangle-unequal.md. Compare the counts and script hash with verification/generalized-quadrangle-kanako.log. No incidence database or search for individual quadrangles is needed. The seven Chinese proof notes form the detailed supplement, including all analytic ranges and the projection estimate. The finite check concerns the unequal thick case only.

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
