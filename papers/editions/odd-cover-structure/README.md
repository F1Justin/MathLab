# Small moduli and forced multiplicities in odd distinct covering systems

With no upper bound on the period, every odd distinct covering system must contain a modulus at most 10^42 having at least four distinct prime factors, all at most two million. At least 65 moduli are multiples of three and at least 17 are multiples of five. We also derive a conditional count of repeated labels when no modulus is a multiple of 45. These are computer-assisted necessary conditions.

[Paper](odd-cover-structure.pdf) · [Source](odd-cover-structure-source.zip) · [Reproduction](odd-cover-structure-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape odd-cover-structure.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

The Chinese notes in odd/ supply the technical lemmas used in the paper. Use Python 3.11 or newer with assertions enabled, GNU g++ with C++20, Bash, cmp and grep. In a fresh extracted copy, verify CONTENTS.sha256, then change to odd/ and run bash replay.sh. Use a computation slot suitable for long serial searches. The script rebuilds the tables and executes the decision checks in proof order. Supporting bounds and their individual commands are given in the named notes. For other historical links see the frozen tree at https://github.com/F1Justin/MathLab/tree/458a1d7b592f87041e135d529ff733e067d9965a/research/phase-eleven/erdos-selfridge .

For a short audit read verification/modulus-window-lines7-16.log (the mathematical excerpt of the parent directory's verification/modulus-window-and-fibre-kanako.log), odd-cover-three-layers.log, odd-cover-three-branches.log, projected-five-singleton-kanako.log, projection-extract-kanako.log and projection-endpoints-kanako.log. The 12,763-row table is checked by cmp. The mode-zero layers command exits one with sixteen groups. Their final two shapes must both fail. The old exploratory alternative mode is unused.

For the folded groups see folded-weights-kanako.log, no45-without-modulus-seven-kanako.log, no7-and-verify-kanako.log and no7-kernel-kanako.log. Read the excess for every budget and the branch labels. The two final scripts assert negativity at ten and thirteen respectively. The final step check_matching_tables.py reads both tables, checks all twelve profiles and verifies the last two excesses. This output check has been applied to the archived transcripts. The input at cap 6/5 is recorded in odd-cover-advanced-kanako.log.

Some historical logs list verify_mixed_fifteen.py with digest beginning 09ea2cec. The exact matching source is reconstructed in historical-default/ by replacing the fixed LAST cutoff with an optional argument equal to LAST. The frozen copy starts ef961c7e. All calls here use the same default. The third-party stage certificates in Schroeder (https://doi.org/10.5281/zenodo.22760638) and the comparison lemmas of Dai et al. (https://arxiv.org/abs/2611.15110v1) are external inputs.

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
