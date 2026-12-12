# Successive rows and common interlacers for Schubert matroid Z-polynomials

We prove strict interlacing at every rank for a rectangular board with any subset of columns extended, and for two successive nested extensions at unit weight. A common strict interlacer covers the top three heights with arbitrary nonnegative selected-set weights. For columns of height at most nine we prove consecutive-rank interlacing when the added row is empty.

[Paper](schubert-row-interlacing.pdf) · [Source](schubert-row-interlacing-source.zip) · [Reproduction](schubert-row-interlacing-reproduction.zip) · [Checksums](SHA256SUMS) · [BibTeX](citations.bib)

Build the extracted source twice with pdflatex -no-shell-escape schubert-row-interlacing.tex. Run shasum -a 256 -c SHA256SUMS in the complete edition directory.

## Verification

From schubert/ run python3 -B check_adjacent_nine.py and python3 -B check_three_heights.py. The first combines the bounded-rank check and an unbounded symbolic certificate. Compare verification/adjacent-nine-kanako.log and verification/three-heights-kanako.log. For independent small checks run check_all_rank_rows.py, check_two_terminal_comparison.py and check_two_row_symbols.py with Python 3.11+. The last two results are excerpted from the original shared log in verification/two-rows.log. No claim of formal proof is made.

For the penultimate-height input run check_two_short.py and check_penultimate_NAME.py with NAME equal to three_four, five_six, seven_eight, nine_ten, half_selection, third_selection, quarter_selection, fifth_selection and sixth_selection. Run serially with python3 -B and assertions enabled. The two-short check extracts the exact remainder test of the three_four checker with m=2 and ranks 4 through 8. The capped batch in sch-checks.log includes the completed two-short and half through fifth tests. The batch timed out (124) while running the sixth. Its separate receipt is sch-sixth.log. Earlier inputs are collected under earlier/ with the pinned revision as the reference for their own links.

Start with direct-horizontal-descent.md, two-row-all-ranks.md, three-height-empty-interlacing.md and adjacent-nine.md. The proof notes are in English and Chinese. In penultimate-three-four-node-signs.md the derivative in the node sign is explicitly identified as that of the Jacobi polynomial. For historical cross-references outside this folder, consult https://github.com/F1Justin/MathLab/tree/458a1d7b592f87041e135d529ff733e067d9965a/research/phase-eleven/full-height-columns/schubert .

## Provenance

Chengyi Fang directed the MathLab project. AI systems developed the proofs, code and manuscript and carried out internal adversarial checks. The sponsor has not independently verified the proofs. No external peer review is claimed. Original text CC BY 4.0 and original code MIT. Third-party materials retain their respective terms.
