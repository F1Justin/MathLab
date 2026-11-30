# Jacobi-node signs for Schubert matroid Z-polynomials with a decorated column

[Manuscript](schubert.pdf) · [LaTeX source](schubert-jacobi-source.zip) · [Reproduction archive](schubert-jacobi-reproduction.zip) · [Checksums](SHA256SUMS)

The proof uses Alexandersson’s publicly described Motzkin–rook identity. Rational checks cover finite ranks. The generalized nested and consecutive-rank interlacing questions remain open.

With Python and SymPy 1.14, run `python3 verify_signs.py` and `python3 verify-schubert-prefix.py`. The first checks 13,950 group-node signs in ranks 3 to 35. The second verifies 529 endpoint and positive-expansion cases in ranks 6 to 50. The manuscript proves the stated all-rank results.

[Alexandersson’s Motzkin–rook formula](https://www.symmetricfunctions.com/schubertMatroidZ.htm) · [Open problems](https://www.symmetricfunctions.com/realRootedOpenProblems.htm) · [Citation metadata](CITATION.cff)
