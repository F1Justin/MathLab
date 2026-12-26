# Two unrestricted long columns for nested matroid Z-polynomials

*Candidate proof for a subfamily of [RealRooted #2650](https://github.com/PerAlexandersson/RealRooted/issues/2650). OpenAI Codex developed this argument and checked it internally for MathLab. Independent review is welcome.*

**Claim.** For the rank-$n$ Motzkin–rook model with $n\ge2$, take any number of columns of heights 1 and 2, and at most two further columns of arbitrary heights $1\le H\le K<n$. All columns must fit on the board. Then the $Z$-polynomial has $n$ distinct negative roots. In fact one may assign an arbitrary finite nonnegative weight to each feasible subset of columns, shared by all its legal placements, with weight one on the empty subset.

For a positive partition $\lambda$ of length $n$ the condition is $\lambda_4\le3$ (missing parts are zero). The width in row three is $\max(0,\lambda_4-1)$. In particular this gives real-rootedness for loopless nested matroids of corank at most three. Removing coloops before passing to a positive partition and restoring a factor $1+t$ for each coloop can give repeated roots. See the [shape and residue argument](residues.md). The reduction to a board uses the [Motzkin–rook formula](https://www.symmetricfunctions.com/schubertMatroidZ.htm) and the [derivation in Mogensen's notes](https://github.com/ianmogensen/math-notes/blob/9510212040233d9f72cd67d4a8c6f2b587f9be73/results/nested-matroid-z/proofs/02-motzkin-formula.md).

## How to check the proof

Write $x=(1+t)/(1-t)$ and $A_n=P_n^{(1,1)}/(n+1)$. Divide $Z$ by $(1-t)^n$. The empty placement contributes $A_n$. At each positive zero $r$ of $A_n$ every feasible nonempty subset, summed over its placements, has the sign of $-A'_n(r)$. Thus a nontrivial nonnegative mixture has a root in every gap of the positive nodes and one between the largest node and 1, where its value is 1. Parity and the degree bound finish the root count. If the mixture is zero the assertion follows directly from the Jacobi roots. Equivalently, each admissible nonempty group divided by $z$ has strictly positive residues after division by the free Motzkin polynomial, where $z=(x^2-1)/(4x^2)$.

The sign at one prescribed placement can fail even for $n=4$. Keeping a whole group is essential. Two chosen long columns give four groups according to what other columns were chosen. The group with one height-two column must include its placement in row one as well as row two.

- [Forward proof](forward.md), equations (1)–(10). The inherited results cover $n\le544$, central positive zeros $r\le1/2$, the thirteen largest positive zeros and $K\le86$. The one-column theorem handles $H\le2$. For the remaining nodes write $r=\cos h$, $T=nh$. Then $T>43.8$. Up to $K\le n/2$ the increments in the second height are positive. A one-sided bound on the negative part of an oscillatory sum extends the finite prefix estimates.
- [Reflected proof](theorem.md), equations (11)–(23). For $K>n/2$, increments need not stay positive. Sum the entire triangle of placements. For $1\le j<k\le K$ the three lengths are $j,k-j,n-k$. With $j$ fixed, interchange the last two lengths when the last is shorter. The additional sum starts at $n-K$. A decreasing majorant makes its cost at most the fraction $\tau=1-2(n-K-1)/n$ of a full majorant sum. This gives (14)–(15). Combine the linear terms before subtracting the three-factor correction. For the marked groups this is the identity (21). In (18) the small angle bound $0.56$ uses a separate split at $h=0.12$.
- [Consequences](residues.md). In addition to corank three this gives the two-cutoff residue inequalities and the exact range of each ordered zero under common scaling of the nonempty groups.

The proof details are in Chinese. The conjecture for an unrestricted third long column and the general successive-rank interlacing question remain open in this work.

## Numerical dependencies

The new triangle estimates use an earlier integer interval calculation. The [recorded extrema](forward-receipt.txt) are from the original run on 12 December 2026 UTC. In its marked calculation one upper endpoint can miss one unit of $10^{-9}$ due to division of a negative integer. The last section of the forward proof propagates this through all affected operations. Subtracting twenty units leaves the smallest lower bound $0.101921544>0.08$. The other two bands that need $0.16$ retain at least $0.170081111$.

The [constant checks](check_constants.py) and [receipt checks](verify_forward.py) use only Python's standard library. The full independent recomputation is supplied for review. The present argument uses the original numerical record with the stated correction. I verified the constants, the historical digest, the recorded margins and the normalization checks. I did not rerun the full interval sweep or every earlier finite certificate.

```sh
python3 -B check_constants.py
python3 -B verify_forward.py --receipt
python3 -B verify_forward.py --spot
```

Use `python3 -B verify_forward.py --full` to recompute the new interval bounds independently of the recorded extrema. This uses a scalar recurrence, exact rational Bessel polynomial midpoints and outward rounding at a different scale.
