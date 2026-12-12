# Majority unit circles and six-point extensions of a planar unit-distance graph

We determine the maximum number of unit circles through at least k of n distinct planar sites for 2 ≤ k ≤ n ≤ 2k and classify equality. Eight sites and eight four-contact circles have the four-dimensional cube as their incidence graph. We also give a computer-assisted proof that adjoining at most six arbitrary planar points to a specified 1,693-point unit-distance graph leaves its chromatic number five. The colouring can depend on the extension.

[Paper](unit-circle-extensions.pdf) · [Source](unit-circle-extensions-source.zip) · [Reproduction](unit-circle-extensions-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape unit-circle-extensions.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

Use the coordinate files G440.k21 and G442.k21 from https://github.com/numbersandcode/440-Vertex-Hadwiger-Nelson-5-Chromatic-Graph/tree/7905e11454634fe148e229e5f3a0ec4c0ee456e9 and G449.k21 from https://github.com/bprzybocki/G449/tree/125bfda97ed1d336f84694de04dedcfb349c5164 . Keep the original bytes in one seed directory. The first verifier checks the SHA-256 values listed in verify-seed-amalgams.py. The external data are not relicensed here. The lower bound is taken from the G449 paper.

Use Linux, Python 3.11+, Bash, GNU g++ with C++17, gzip and cmp. Keep the relative directory structure. From phase-eleven/unit-distance run bash replay.sh /absolute/path/to/seeds in a computation slot appropriate for long enumeration. The script makes a fresh temporary directory for generated files. Leave assertions enabled. The optional generation mode --make is unnecessary.

Read finite-seed-amalgams.md and double-contact-field-classification.md first. The English padding argument replaces the dependency on a separate five-point search in the older notes. The six-point geometric and branching proofs are in six-point-low-centres.md, six-two-centres.md, six-one-centre.md, six-local.md, six-large.md and planar-six-point-closure.md. See the pinned full tree for contextual links outside the minimal bundle, https://github.com/F1Justin/MathLab/tree/458a1d7b592f87041e135d529ff733e067d9965a/research/phase-eleven/unit-distance .

The initial large log records an unsuccessful first-bank-only closure assertion. The current wrapper omits that assertion. Both enumeration outputs must be followed by verify-six-extra.py for the matching eight and seventy-three cases. The JSON comparisons are part of replay. The terminal log covers multiple branches and replay uses just new-independent. The circle classifications are analytic and use the five-site lemma from seven-point-circumcentre-count.md.

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
