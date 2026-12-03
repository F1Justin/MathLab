# Elementary partition proof: exact remaining obligation

Baseline: `529dca03680f98aca20f9e06b7ee059aa4e2dc5b`. This branch was examined during phase eight. A new unconditional propagation theorem has not been established here; the new all-rank theorem from this work is the decorated Schubert-board result in `../schubert/fixed-height-theorem.md`.

For threshold four and the first internal two-block cancellation `p=7`, write

\[
A=P_{n,4},\quad B=P_{n-3,4},\quad C=P_{n-6,4},\quad
F=B-(1-t)C.
\]

The precise rootwise obligation remains

\[
10B(z)^2-A(z)C(z)>0\qquad(F(z)=0).
\]

Its use in a full elementary proof additionally requires a propagation statement that reaches this triple from the preceding label column. Ordinary-row interlacing is an assumption in the existing reduction; proving the displayed inequality under that assumption would give a sharpened cancellation lemma, while the transition between label columns is the remaining induction step.

The baseline already contains an exact counterexample to a closure based solely on old-column interlacing, degree, Bell totals at `t=1`, and coefficient likelihood-ratio bounds. Reusing those hypotheses in a new proof therefore requires an additional quantitative invariant extracted from the true two-label-class recurrence. The natural target is a family of root-sampled positive forms whose update decomposes into congruences of earlier forms plus an explicitly positive remainder. The anchor polynomial changes with the update, so that decomposition must explicitly relate the two quotient algebras rather than compare signs in two unrelated root sets.

The Schubert calculation provides a concrete model of the distinction. There, a fixed column height makes the reduced node quotient a polynomial of bounded degree in the rank and `s=r^2`. Positivity after writing `n=H+3+m` reduces all ranks to finitely many coefficient polynomials. For the partition triple, the row degree grows with `n`; finding an analogous bounded-dimensional reachable state would itself be a substantive new theorem. A useful intermediate question is therefore: **does the first `p=7` cancellation admit a rootwise positive decomposition involving only finitely many local recurrence states, with coefficients rational in `n`?** Its answer should include the actual transition identity, which makes the proposed invariant testable.
