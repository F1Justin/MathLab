# MathLab theorem register

[逐定理成果总表](RESULTS.md) · [Reviewed records](results.jsonl) · [Statement catalogue](source-statements.jsonl) · [December 12 editions](../phase-eleven/closeout/2026-12-12.md) · [December 10 papers](../phase-eleven/closeout/publications.md) · [December 9 audit](../harvest/2026-12-09/README.md)

Each reviewed result has a stable ID, exact statement, original source, proof or certificate scope, publication status, priority context and disposition. A date on a Git source identifies its earliest located file or pinned appearance. A date on an archived model answer identifies the recorded output. Both can lag the first derivation.

Where `first_statement` is recorded, it points to the earliest located verbatim theorem in the published path, ignoring line breaks and the LaTeX label. The check re-reads that statement at its pinned line. Alternative formulations and older drafts remain in the separate provenance fields. Entries with `formal_evidence` link the specific Lean declarations to source and replay files, including members inside release archives. The catalogue check verifies those file pointers. The declaration's quantified scope comes from the mathematical review. [Formal evidence audit](../harvest/2026-12-09/formal-scope.md)

The statement catalogue records extracted statements and their locations, including identical text in multiple sources and sources recoverable from history. Candidates include proof lemmas, speculative statements and variant formulations. A theorem's proof status is established in the reviewed register and its linked records.

## At every research freeze

1. Run the current catalogue check, the Git version scan and the saved-response inventory. Review added, changed and historical-only statements. Give each new mathematical result a stable ID when it first enters the reviewed register. Group independent proofs and exact repetitions under the same ID. Record conclusions with different quantified scopes separately.
2. Identify complete results buried in drafts, numerical runs, model replies or abandoned branches. Pin the first locatable source and preserve the proof, including failed routes and the range of finite certificates. Record the paper section, version and platform IDs on actual issuance. Update earlier records when a stronger version appears. Compare the edition table with saved public receipts and refresh its platform status. Before each release, repeat the literature search using the title, equivalent normalizations, formulas and equality cases. Check the texts at fixed versions, including recent preprints and their supplements. Record the date, sources, overlap and remaining distinctions in the existing edition notes. Separate the release date from Git timestamps and DOI registration. Revisit the comparison if a source changes or a new manuscript appears.
3. Refresh the catalogue and save the freeze after these decisions. Review the manifest diff before committing. Cite the Lean theorem and build or axiom receipt for formal assertions, and provide distinct proof evidence for independent model review and external human review.

~~~sh
python3 research/index/check.py
python3 -B research/index/history.py /path/to/private/freeze/git-history
python3 -B research/index/responses.py /path/to/api_runs /path/to/private/freeze/model-responses
python3 -B research/index/publications.py research/harvest/YYYY-MM-DD --live
python3 research/index/check.py --refresh --freeze research/harvest/YYYY-MM-DD/repo-source-freeze.jsonl
~~~

GitHub checks the current source locations against the catalogue on pushes to main and pull requests. The full catalogue check also records the first visible version of a file removed from the checkout. It checks the pinned original of each reviewed result or the SHA-256 of its frozen copy.

The Git version scan visits every locally available commit tree, including reflogs and commits outside refs. It records the first topological occurrence of each path and object in each repository. Add `--repo LABEL PATH` for each locally recovered bundle mirror or separate clone. A shallow clone contributes only its available objects. Keep the full version inventory and statement excerpts in the private freeze, since they can include deleted drafts. Review the mathematical content, alternate proofs, edition relationships and authorship before updating the public register. [Example review](../harvest/2026-12-09/git-history-audit.md)

The saved-response inventory extracts visible assistant text from existing Responses API envelopes and compares it with local `answer.md` copies. It records truncated and failed calls, preserves both source locations when copies differ, and points to candidates outside code and handoff blocks. It reads local files and records SHA-256 digests in the private freeze. Review the mathematical claims against the ledger, including repeated conclusions with different wording. [Example review](../harvest/2026-12-09/model-response-audit.md)

For Phase 12, run `python3 -B research/index/phase-twelve/verify.py simplex-projections` for the checkout or add `--version 1.0.0` for the original files at their pinned commit. Append `--live` to check the public copies as well. See the [version history and literature comparison](simplex-projections/README.md).

The edition check reads the four-column publication table and its anonymous receipts in the selected harvest directory. GitHub Actions runs the offline comparison against the latest saved harvest by date. The comparison checks recorded publication status and PDF identity across GitHub and Zenodo. A GitHub release without uploaded assets uses the PDF at its public tag. The optional `--live` check reads the public APIs for availability, file inventories and newer versions. File digests come from the archived downloads. A Hexagon draft stays listed as pending even when its earlier edition or companion paper is publicly available. [Edition table and receipts](../harvest/2026-12-09/publications.md)

Run python3 -B research/phase-eleven/closeout/check-editions.py to compare the December 12 edition tree with its stored public download hashes.
