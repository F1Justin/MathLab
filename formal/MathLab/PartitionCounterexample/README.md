# A threshold-nine row that does not split over the reals

For the polynomial counting labelled set partitions of 18,517 elements by their number of blocks of size at least nine, the theorem `PartitionCounterexample.row18517_not_splits` proves failure to split over the reals. Row 18,517 is an upper bound on the first failing row. The complete threshold classification has a separate written proof. [Versioned paper](https://doi.org/10.5281/zenodo.24644189)

From the repository's `formal` directory, with elan installed, run

~~~sh
lake exe cache get Mathlib.Algebra.Polynomial.Splits Mathlib.Algebra.Polynomial.Derivative Mathlib.Basic.Complex.Basic Mathlib.Data.Nat.Choose.Basic Mathlib.Tactic.IntervalCases Mathlib.Tactic.Positivity Mathlib.Tactic.NormNum Mathlib.Tactic.Ring Mathlib.Tactic.Linarith
lake build +MathLab.PartitionCounterexample
~~~

The project pins Lean 4.35.0 and mathlib. The computation starts at the empty partition. If the new element joins a large block in a partition with k marked blocks there are k choices. Otherwise choose its h old companions, for 0 ≤ h ≤ 8. The block is newly marked exactly when h = 8. The h = 0 contribution accounts for the singleton. This gives the coefficient recurrence in [Recurrence.lean](Recurrence.lean). The formal uniqueness lemma identifies any sequence with these initial data and binomial recurrence with the [executable integer rows](Arithmetic.lean). The combinatorial interpretation above is the link to the counting definition in the paper.

At −1/2 the exact integers satisfy 5(P′)² < P P″. [Horner.lean](Horner.lean) proves that the three integer numerators represent the value and both derivatives with one common denominator. [RealZeroTests.lean](RealZeroTests.lean) proves the necessary Laguerre inequality for every real-split polynomial. [The final theorem](../PartitionCounterexample.lean) has no numerical premise.

The large comparison uses Lean's `native_decide`, which trusts the compiled evaluation and introduces a generated native-decision axiom. The algebraic implications use the usual mathlib axioms. The build prints the actual dependencies. The independent [6,128-byte certificate](../../../certificates/partitions/threshold-nine.zip) uses dyadic enclosures and the Python standard library. Extract it and run `python3 -I integer_witness.py`. Its optional `exact_rows.py` uses python-flint to reconstruct the ordinary integer coefficients.

AI systems developed the derivations, programs and formalization. Chengyi Fang initiated and directed the project and has not independently checked the proof.
