# Proof review, 12 December 2026

Separate AI reviewer contexts read the arguments and source code. The guarded runs were made independently of those readings. The receipts are program outputs. The mathematical review is an account of objections and their resolution. No external human referee or new platform release is claimed.

## Cutoff two

A reviewer found a normalization error in the first draft of (3). Dividing the Gegenbauer recurrence by \(b_m=(a)_m/m!\) gives \(1+\epsilon_m=m(m+2a-1)/((m+a)(m+a-1))\). The corrected expression gives \(g_2=4c^2-2/(1+a)\) and satisfies the same upper bounds used in the program. The reviewer rechecked the correction, the cofactor density and the backward products including \(\ell=1\), the missing terms \(i>m\), the division by \(c\) in the two-step comparison, the resultant degree and the endpoint of the Bernstein transform. The small-row check uses rational polynomial identities over an interval. It samples integers only for interpolation. The bounds for all \(n\ge22\) do not use numerical root separation.

The [earlier Gamma paper](https://hexagonmath.org/pdf/2612.00306v1#page=2) and the [bounded-shape sequel](../../../phase-ten/ordered/quadratic-bounded-shapes.md) give a small all-order interval and uniform eventual results. [Schubr's ordered theorem](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks) includes this cutoff. The increment is continuous coverage between the small-shape and ordered results in every row.

## Ordinary circle maximum

A first draft paired the cutoff-three cosine terms incorrectly at the negative real endpoint. The repaired six-term grouping retains the positive term of degree \(7+6l\). A separate reader verified the new grouping including \(R=2\), the cutoff-four division into arcs, the equal-height criterion, the uniform angular gap, the integer interval and the two ties. The proof inherits earlier angular estimates, including interval computations for cutoffs 5–8. The exact replay here checks the new constants. The [prior comparison](../../../priority-frontier/partitions/exact_first_saddle.md) already gave one failed circle at nine. The advance is the uniform construction through all larger cutoffs, the tie statement and the completed lower-cutoff comparison. It does not certify nonreal roots at the integer saddle indices.

## Endpoint refinement

A separate reader checked the composition-to-partition normalization, the rank-one determinant formula, the rational inequalities including the endpoint \(i+j=n\), convergence in total variation under the Gamma tilt, and the two signs argument at increasing separation. The support obstruction follows from Brändén's theorem and the kernel construction uses Borodin's loop-free-chain argument. The covariance signs are statements for the specified large-block endpoints. The matrix obstruction concerns that representation. A univariate real-rooted polynomial can still have a different determinantal representation.

## Extensions

A further isolated reading checked the independent exponent and tail-scale rectangle starting at 22, the open enlargement at one, the exact rank of the auxiliary endpoint kernel and the unique sign change of the limiting nearest admissible covariance. The rank calculation applies to the stated kernel. The limiting covariance uses fixed shape and separation before the interior limit.

## Reproduction

From this topic directory run the linked Python scripts with assertions enabled. On Kanako, copy the individual sources to a dedicated working directory alongside the phase-nine guard and launcher. In that directory the command for each script is `python3 -B run_on_kanako.py --work "$PWD" -- python3 -B SCRIPT.py`. The logs record the actual guard and process exit. Paths and hashes of the two common files are in [scope.json](scope.json).
