# Additive colourings of localized heptagon unit-distance graphs

[Manuscript](heptagon-localization.pdf) · [LaTeX source](heptagon-localization-source.zip) · [Reproduction](heptagon-localization-reproduction.zip) · [Checksums](SHA256SUMS)

Use Python 3 and the standard library. Run `verify-localized-additive-eight.py`, `verify-second-layer-mod-seven.py`, `verify-direction-intervals.py`, and `verify-vector-colouring.py` to check the finite-field characters and the strict vector colouring. To reproduce the finite ordinary five-colour examples, place the fixed upstream G440, G442 and G449 coordinate files in one directory with names and hashes specified by `verify-seed-amalgams.py`. Then run `python3 -B verify-second-layer-stars.py <input-directory>`. The upstream coordinate links are in `proof-notes/finite-seed-amalgams.md`. Their licenses remain with the upstream works. The quotient lifts and strip restrictions have the scopes in their linked research notes.
