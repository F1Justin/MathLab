# Linearization of cubic Cayley colourings over finite fields

Chengyi Fang · MathLab · 9 December 2026

For finite-vector-space Cayley graphs, the existence of a proper polynomial colouring of degree at most three implies the existence of a proper linear colouring exactly for field orders 2, 3, 5 and fields of characteristic above three whose order is 1 modulo 3. The proof gives the least obstructing degree and a two-dimensional example in every other field. Over the field of order five, arbitrary one-variable summands along independent forms also linearize.

## Reproduce

Run `python3 -B check_slopes.py` with Python 3.10 or newer. The verifier uses only the standard library. It checks all functions on the field of order five, the prime-field cubic slope examples shown in `slopes.txt`, and the specified irreducible Frobenius examples in orders 4, 8 and 9. The manuscript gives the general proof. `latexmk -pdf -halt-on-error cubic-cayley.tex` builds the article with pdfTeX and the packages listed in its preamble. The frozen PDF uses pdfTeX 1.40.29, TeX Live 2026, and `SOURCE_DATE_EPOCH=1796774400` with `FORCE_SOURCE_DATE=1`.

## Provenance

The original five-colour rigidity note comes from `ae9600d4c4561d48f82a68c08b76dfa32decdc79` at `research/phase-four/graph/cubic.md`. The finite-field classification is first located in `b1bcacae3d3f2c0a4daa7732a0a57124903de541` at `research/phase-four/graph/prime-cubics/linearization.md`. The preserved notes have byte-identical Git contents. The article reorganizes their proofs and supplies a separate small-field replay.

Version 1.0.0 presents the two inherited classification arguments, contribution disclosure and repeatable finite checks. The 2026 paper by Heule and Przybocki and the finite unit-distance evidence in the original five-colour note concern additional graph constructions.

The article and original notes are licensed under CC BY 4.0. The Python verifier is licensed under the accompanying MIT license.
