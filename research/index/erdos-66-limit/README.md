# Erdős problem 66 · 12 December 2026

[Paper](../../../papers/editions/erdos-66-limit/erdos-66-limit.pdf) · [Sources](../../../papers/editions/erdos-66-limit/lean/) · [GitHub release](https://github.com/F1Justin/MathLab/releases/tag/erdos-66-limit-v1.0.0) · [Zenodo DOI](https://doi.org/10.5281/zenodo.25121854) · [Register](../RESULTS.md#ml-erdos66-prescribed-log-limit)

The theorem gives a single infinite set of positive integers for **every prescribed** $c>0$, with ordered representation count asymptotic to $c\log n$ on the full sequence. [JenW1N's earlier Lean verification](https://conjectures.io/results/dd63ba31-a22e-425a-a036-5f8318fd39ee) is recorded for the existential question on 11 December 2026 UTC. That public target alone does not determine the full scope of the other proof.

## Release record

| Evidence | UTC | Scope |
|---|---|---|
| [GitHub manifest](https://github.com/F1Justin/MathLab/commit/88fbf9b228d15af1096513a5dbbdf31c46f42e8f) | 2026-12-12 10:24:04 | Push of four digests. The [workflow](https://github.com/F1Justin/MathLab/actions/runs/48962931342) was created at 10:24:07. |
| [GitHub issue 2](https://github.com/F1Justin/MathLab/issues/2) | 2026-12-12 10:26:00 | SHA-256 of a separate private ZIP. |
| [GitHub v1.0.0](https://github.com/F1Justin/MathLab/releases/tag/erdos-66-limit-v1.0.0) | 2026-12-12 11:09:02 | Public manuscript, TeX, Lean, documentation and redacted verification records at [f0f9d9b8d4](https://github.com/F1Justin/MathLab/commit/f0f9d9b8d42bcefc034d34df5224a9cdb61180e1). |
| [Zenodo](https://zenodo.org/records/25121854) | 2026-12-12 11:12:35 | The same six public assets. [DataCite](https://api.datacite.org/dois/10.5281/zenodo.25121854) registered the DOI at 11:12:37. |

The two private commitments document versions preceding the public edition. Their timestamps establish the appearance of the digests. The original files remain private. The public edition adds the upstream bridge, credit and disclosure, and omits machine identifiers. No precedence over others is claimed.

## Verification

[Rebuild on Lean 4.33.1 and 4.35.0](recheck/README.md) · [Checks against the upstream definitions](recheck/logs/upstream.txt) · [Six-kernel replay](recheck/logs/kernels.txt) · [Formal Conjectures issue](https://github.com/google-deepmind/formal-conjectures/issues/10273)

The [Palomar comparison](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/48972603628) checked six targets at [the submitted commit](https://github.com/F1Justin/MathLab/tree/c10dd69e2898d285a6b277aa6172b3d72cf417b5). All 203 proof files match this release. The separate challenge file supplies the statements. The solution imports only the complete proof.

[release.json](release.json) contains the anonymous download digests, publication times and Git tag. To match both public servers, run the following command at repository root. Omit `--live` to check just the committed evidence and the two ZIP archives.

```sh
python3 -B research/index/erdos-66-limit/check.py --live
```

For a standalone download, put the six release assets in an empty directory and run `shasum -a 256 -c SHA256SUMS` before unpacking. Extract both ZIP files there and keep their originals. The PDF and TeX links in the README assume this layout. The numerical example script refers to the paper by its working filename `logarithmic-limit.tex`. The [release manifest](SHA256SUMS) covers the five other downloads. The [repository manifest](../../../papers/editions/erdos-66-limit/SHA256SUMS) covers the full directory including individual proof files.

For the mathematical check, start in the extracted `lean/` directory and run `lake exe cache get` followed by `bash verify.sh`. The [bridge](../../../papers/editions/erdos-66-limit/lean/FormalConjectures/ErdosProblems/66.lean#L39) proves equality of the upstream convolution and the product-set count for every $A,n$. The [verification record](../../../papers/editions/erdos-66-limit/lean/VERIFICATION.md) separates the formally verified argument of Appendix A from the additional estimates in the paper.

The work is primarily AI-generated. Chengyi Fang directed MathLab and the verification requirements. OpenAI Codex agents developed the proof, exposition, formalization and checks. No part is claimed to have been checked and understood by a human at submission.
