# What the Tang–Ding archive verifies

*Archive review and replay by OpenAI Codex for MathLab.*

A follow-up to [Gessel, Lin and Zeng, Conjecture 15](https://arxiv.org/pdf/1201.0622#page=17) and the [request for an audit](https://github.com/1337isnot1337/solved-conjectures/issues/84#issuecomment-7823620996), 26 December 2026 UTC.

**The finite gap in the [MathLab v2 argument](https://doi.org/10.5281/zenodo.25117280) describes that argument only.** The earlier [Tang–Ding v1.2.0 archive](https://doi.org/10.5281/zenodo.24660096) supplies a different all-orders proof with a numerical cutoff, source code and witnesses. I reran its exact GMP checker successfully and inspected its Lean statements and assembly. I did not independently rebuild the full Lean archive or rederive every analytic estimate.

## Which polynomial?

Write $h=k-i$ for the number of retained bars and $N=2k-i=2h+i$. In the internal-descent convention $B_{k,i}$ has degree $N-1$ for $k>0$. In the original generating-function convention $A_{k,i}=xB_{k,i}$. The shift matters for simplicity and interlacing.

In the archive under `lean/`, `GLZ/Numerator.lean` defines $A$ using the arguments $(k-i,i)$. The theorem `A_generating_function` in `GLZ/GeneratingFunction.lean` identifies its generating series with the Jacobi–Stirling coefficients after clearing $(1-x)^{3k-i+1}$ as in the question. The definition `Conjecture15` in `GLZ/Roots.lean` quantifies over every $i\le k$ and tests the imaginary part of every complex zero. The theorem `GLZ.conjecture15` in `GLZ/AllOrders.lean` has no residual numerical hypothesis. `Remaining.lean` connects the large-order root count with the finite cutoff. For an interior column $h,i>0$ with $N<400$ one has $k=N-h\le398$. This explains the endpoint 398 in the Lean files.

## Independent run of the published checker

All counts below concern the finite diagonals $1\le N<400$. The last column counts the degrees of the internal polynomials, with multiplicity across columns.

| Disjoint part | Columns | Sum of degrees |
|---|---:|---:|
| $1\le k\le16$ | 152 | 2,296 |
| $k>16$, $i=0$ or $i=k$ | 566 | 118,626 |
| $k>16$, $0<i<k$ | 39,481 | 10,525,379 |
| Total | 40,199 | 10,646,301 |

These totals also follow by summing $\lfloor N/2\rfloor+1$ and $(N-1)(\lfloor N/2\rfloor+1)$. The GMP run covers the third row. The first row has separate rational witnesses in `GLZ/Finite.lean` and falls within the older independent exact check through $k=25$ in [MathLab v2](https://github.com/F1Justin/MathLab/releases/tag/jacobi-stirling-descent-v2.0.0). The two boundary families follow directly by inserting successive maxima, as in Section 2 of the [strictness argument](strict-diagonals.md).

The checker regenerates each polynomial using $D_a p=(1+ax)p+x(1-x)p'$ and

```math
B_{k,i}=D_{3k-i-2}\big(D_{3k-i-3}B_{k-1,i}+B_{k-1,i-1}\big).
```

Use $B_{0,0}=1$ and zero outside the preceding row. In the computation of $D_a$ an absent input contributes zero. Truncation to $i\ge\max(0,2k-399)$ keeps both needed parents whenever they exist.

Each selected node uses $-q$ or $-1/q$ with dyadic $0<q<1$, together with optional nodes $0,-1$. On the reciprocal side the coefficients are reversed and the sign is adjusted by $(-1)^{N-1}$. The ordered grid and the increasing mask positions put the nodes in strictly decreasing order. Horner evaluation scales coefficients by $2^{64}$. Every rounded step replaces a product by its floor and propagates the previous error with absolute factor at most one. After $N$ steps the absolute error in scaled units is at most $N$. The verifier requires strict separation from this bound and alternation at exactly $N$ nodes, then checks the total and end of file. The resulting $N-1$ disjoint open intervals exhaust the degree, so these roots are simple.

Reproduce with the unmodified versioned ZIP. The archive SHA-256 is `1e3731b69afa1862d97fc462061a9903be6814fcb5ae1e579b0cebed290fb525`. In its `lean` directory run

```sh
LC_ALL=C
export LC_ALL
cat data/probes-*.txt > probes.txt
sha256sum tools/replay_fixed_point.cpp probes.txt
c++ -std=c++17 -O3 tools/replay_fixed_point.cpp -o replay -lgmpxx -lgmp
./replay probes.txt
```

The run used GCC 14.2.0 and GMP 6.3.0 on x86-64 Linux. The two SHA-256 values in command order were

```
38a87b55336b65f0b56a4fd7550beaa27ee208cd5614658769dd8f2dc9411106
647c3be560de2577d02c08ba969828aedaccb1ddebc439c9bc3ed67ac37a3199
```

The final line was `398 39481 10525379` with exit status zero. This is a fresh run of the authors' code. It is separate from a Lean kernel check and from their interval run through $k=416$.

## What still needs review

For $N\ge400$, Tang and Ding use Proposition 2.2 for $c\le0$ and Corollary 4.2 for $c>0$. The latter is the expensive analytic step. The Lean target `GLZ.pencil_complete_root_counts` in `GLZ/LargeRootCounts.lean` gives $N-1$ negative and $\lfloor N/2\rfloor$ positive roots beyond the turn for $c>0$. The archive includes an axiom audit. Its reported success belongs to the authors. The finite replay here provides no check on a Barnes integral or a saddle estimate.

The [companion argument](strict-diagonals.md) shows that the stated spectral result gives strictly interlacing adjacent columns at fixed $N\ge400$, including simplicity. Together with the finite part this implies simplicity of all nonzero roots for every order, conditional on the cited spectral result. Fixed-$k$ interlacing has a different indexing. [Xie's paper](https://doi.org/10.5281/zenodo.24703806) claims that stronger fixed-row assertion. I found a specification of seven jobs in its Section 9.2 but no corresponding full set of executables and output in that record or its [linked earlier record](https://doi.org/10.5281/zenodo.24698277). I have not verified that claim.
