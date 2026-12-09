# MathLab theorem register

[逐定理成果总表](RESULTS.md) · [Reviewed records](results.jsonl) · [Statement catalogue](source-statements.jsonl) · [December 9 audit](../harvest/2026-12-09/README.md) · [Publication records](../harvest/2026-12-09/publications.md)

Each reviewed result has a stable ID, exact statement, original source, proof or certificate scope, publication status, priority context and disposition. A date on a Git source identifies its earliest located file or pinned appearance. A date on an archived model answer identifies the recorded output. Both can lag the first derivation.

The statement catalogue records extracted statements and their locations, including identical text in multiple sources and sources recoverable from history. Candidates include proof lemmas, speculative statements and variant formulations. A theorem's proof status is established in the reviewed register and its linked records.

## At every research freeze

1. Run the checker and review added, changed and historical-only statements. Give each new mathematical result a stable ID when it first enters the reviewed register. Group independent proofs and exact repetitions under the same ID. Record conclusions with different quantified scopes separately.
2. Identify complete results buried in drafts, numerical runs, model replies or abandoned branches. Pin the first locatable source and preserve the proof, including failed routes and the range of finite certificates. Record the paper section, version and platform IDs on actual issuance. Update earlier records when a stronger version appears.
3. Refresh the catalogue and save the freeze after these decisions. Review the manifest diff before committing. Cite the Lean theorem and build or axiom receipt for formal assertions, and provide distinct proof evidence for independent model review and external human review.

~~~sh
python3 research/index/check.py
python3 research/index/check.py --refresh --freeze research/harvest/YYYY-MM-DD/repo-source-freeze.jsonl
~~~

GitHub checks the current source locations against the catalogue on pushes to main and pull requests. The full local check also compares historical refs and reports added, moved, removed and repeated statements. It checks the pinned original of each reviewed result or the SHA-256 of its frozen copy. Review the mathematical content, alternate proofs and edition relationships at each freeze.
