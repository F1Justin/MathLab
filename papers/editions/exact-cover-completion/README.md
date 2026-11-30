# Singleton completion after adjoining one prime

[Manuscript](exact-cover-completion.pdf) · [LaTeX source](exact-cover-completion-source.zip) · [Reproduction archive](exact-cover-completion-reproduction.zip) · [Checksums](SHA256SUMS)

The one-prime lift and its minimum obstruction are the main results. The base two-box completion lemma is included with explicit credit to the closely related three-prime class studied by Korec. Lean checks the finite five-block obstruction. The normal form, minimum and passage between grids use written arguments.

Run `python3 verify_completion.py` and `python3 verify-exact-cover-obstruction.py`. With Lean 4.35.0, run `lean CompletionCertificate.lean` to check the finite obstruction. The two-layer lifting and compression are justified in the paper.

[Korec’s account of the pqr classification](https://www.dml.cz/manakin/handle/10338.dmlcz/106311) · [Lam–Leung on vanishing sums](https://arxiv.org/abs/math/9511209) · [Citation metadata](CITATION.cff)
