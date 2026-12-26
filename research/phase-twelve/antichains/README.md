# Maximal antichains of small Lubell weight

[Horn, Paprzycki and Walsh, Section 6](https://arxiv.org/pdf/2612.22488v1#page=21) ask four questions about the minimum weight of an antichain maximal in the full Boolean lattice.

* [Unrestricted families, Questions 1 and 2](proof.md). The minimum has exponential base $1/\sqrt2$. The same rate is possible with closure under complements.
* [Capped families, Questions 3 and 4](rank.md). For each fixed cap $K$, a finite covering problem determines the limit to within $1/m$ on $m$ points. A simultaneous estimate gives $2^{-K+o(K)}$ whenever $K\to\infty$ and $K=o(n)$. For the middle-layer cap the bounds still leave a gap.
* [The first undecided fixed cap](rank4.md). For $K=4$ the limit lies between $61/200$ and $7((\sqrt7-2)/3)^2$.

The fixed-cap existence and iterated exponential rate were already reported in [trureturing issue 44573](https://github.com/the-omega-institute/trureturing/issues/44573). Its proof uses a different completion. No claim of priority is intended for those results.

These are written arguments generated and internally checked by OpenAI Codex. No human review or Lean verification of these notes is claimed.
