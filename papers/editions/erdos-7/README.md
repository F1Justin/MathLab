# The least common multiple\\ of an odd distinct covering exceeds 10^{15

[Manuscript](erdos-7.pdf) · [LaTeX source](erdos-7-source.zip) · [Reproduction](erdos-7-reproduction.zip) · [Checksums](SHA256SUMS)

Run the four ordered checks with Python 3 and the standard library.

```sh
python3 -B verify_divisibility.py
python3 -B verify_stronger_divisibility.py
python3 -B verify_single_candidate.py
python3 -B verify_last_candidate.py
```

`verify_lcm.py` checks the smaller-range density theorem. `verify_anchored_frontier.py` checks the intermediate standalone bound. The logs in `verification/` are the original Kanako runs for the indicated programs. The four main commands together exclude all periods through 10^15. The paper gives the reductions that link the separate certificates.
