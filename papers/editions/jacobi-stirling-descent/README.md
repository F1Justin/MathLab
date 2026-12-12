# Interlacing and weighted obstructions for Jacobi–Stirling descent polynomials

All equally weighted columns interlace strictly in every sufficiently large row, with a common, non-explicit onset. At fixed time the first five retained-letter columns interlace in equal degree. The paper gives the sharp auxiliary threshold 1/2, a counterexample with independent markers at time 14 and a merged stability certificate through time 15. The finite initial range of the full conjecture remains open.

[Earlier version](https://doi.org/10.5281/zenodo.25059040).

[Paper](jacobi-stirling-descent.pdf) · [Source](jacobi-stirling-descent-source.zip) · [Reproduction](jacobi-stirling-descent-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape jacobi-stirling-descent.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

Run the commands at the end of the paper from the archive root. Use Python 3.11+ with gmpy2 for large integer checks. The quartic checker can be split with --only base and --only early. The checks of binary paths and the odd Bezout determinants share a short run log in verification/diagonal-dec12.log. Other receipts are reused from the original runs. The four-deletion check is time limited, so inspect the last row reached.

The Chinese proof notes are part of the paper. Start at eventual-all-column-interlacing.md and follow the two endpoint lemmas and three interior lemmas. For fixed time start at diagonal-fourth-adjacent.md, diagonal-endpoint-sharp-threshold.md, diagonal-binary-paths.md and diagonal-bezout-certificate.md. Read historical open questions subject to these later results. In interior-deletion-square-root-transition.md after (15) only the segment joining the paired roots is needed, as specified in Section 4. No finite check is used as a bound on the global onset.

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
