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

## Cutoff three

An isolated reader checked the cofactor distribution, both endpoint comparisons, the radial cut integrals, the small-angle covariance bound, the finite-width recurrence and the scaling in the integer elimination. The three-shift argument was read separately after the consecutive proof. In particular, near equal moduli the shift of three brings the two model phases close to opposition. The ordinary cosine comparison then loses its margin. Adding the earlier row with multiplier \(\lambda^3\) cancels the leading term from the negative real singularity. In units of \(V|B(1)|\) the lower bound in (11) is \(0.92184\) and the error in (12) is below \(0.91\). The reader also checked the rational script and caught wording around the atom at \(a=1\) and the non-polar singularity when \(a<1\). Both were corrected.

[Schubr](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks) includes all three shifts at the ordered point. The small-shape window in the [earlier Gamma paper](https://hexagonmath.org/2612.00306v1) depends on the cutoff. Here the full unit interval at cutoff three uses [integer elimination](../ordered/check_three.py) on the diagonal through earlier row 39, with [one digest for every coefficient list](three-window.log). The [analytic bounds](../ordered/check_three_bounds.py) apply to the entire independent rectangle starting at earlier row 40. The [bounds receipt](three-bounds.log) rounds the error up to millionths. The elimination needs python-flint 0.9.0.

## All rows above an absolute cutoff

Two isolated readers examined the ordered and variable-exponent arguments. The ordered review checked the effective bounded-length derivative estimate, both directions of the run-length induction, isolation of the poles and the contour bound uniform in the step. It also pointed out that at fixed exponent the initial model consists of *linear* rods. The ordered residue bound treats \(4\cdot10^5 j\) and larger indices, while the complementary finite-length proof requires the much larger cutoff in (1) of [the main theorem](../ordered/large-cutoffs.md).

The variable-exponent review identified an incorrect initial value \(C_1=1\). With \(C_1=\rho\) the first old-history bound is \(S_0/F\le1/(a\rho)\). The factor \(x=\lambda\rho\) in each step supplies the missing cancellation. The reader rechecked the initial history and first delayed term after correction. The two singularity argument was checked at arbitrarily small positive exponent and step, including the [Hankel formula](https://dlmf.nist.gov/5.9.E2), the derivative in the coalescing case and variation of the unbounded contour. In the finite-length argument the limiting first band can jump when the exponent tends to zero. The first-band ratio proof and the corner at length two were checked separately. The limsup of the scaled difference at that corner is at most \(-1/4\) under a hypothetical common root.

The reviewer caught an inverted comparison in the draft rational audit for the small sine chord. The [corrected checker](../ordered/check_windows.py) includes the factor \(A\) in the scaled denominator bound. [Raw receipt](windows.log). The constants \(10^{14}\) in the Gamma proof pertain to individual estimates. Existence of a uniform cutoff for the whole parameter triangle additionally uses two compactness arguments.

The [ordered uniform eventual argument](https://github.com/ProgramComputer/open-math-research/tree/main/topics/ordered-large-blocks/uniform-eventual) treats the adjacent shift. [Schubr's public summary](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks) states fixed-cutoff and proportional eventual full windows at the ordered point. The upper-cutoff proof does not depend on either result. The earlier ordered endpoint covariance at length \(2j\) is now attributed in the [endpoint note](../ordered/endpoint-correlation.md) to [ProgramComputer's argument](https://github.com/ProgramComputer/open-math-research/issues/1#issuecomment-7205558087).

## Nonreal proportions and the real restriction

A separate reader checked the signed choice of lattice index, the conjugation and normal derivative on a strict winning interval, the zero and opposite phases, the two one-sided derivatives at the fold, and the conversion from weak convergence to a count of real roots by two-singularity signs. The latter uses \(n\to\infty\) for each fixed \(j\). No uniform rate in \(j\) is assumed. The sign formula was clarified to distinguish the coefficient and the row with its \(n!\) factor. The critical expansion is pointwise in nonzero phase. The phase transition when the cost tends to zero uses a partial derivative at fixed angle. The reviewer checked the two directed-ball cases against the switching criterion. The [original logarithmic law](../../gamma-phase-diagram/ordered/log-shape-phase-diagram.md) gives the wholly real threshold and the opposite-phase mass, while [Theorem 4.1 of the Gamma article](https://hexagonmath.org/2612.00306v1) takes the cutoff fixed.

A second independent review of [the simultaneous cost limit](../ordered/fast-shape.md) found an overstatement about convergence of the whole measure at even denominator. The real fraction converges to zero there even if the scaled angular error oscillates. Different subsequential scaled errors produce different complex laws. The revised theorem gives the exact convergence criterion. The review checked the area density by differentiating the stationary value twice, including the exceptional directions, the slice \(Q=1\), and the distinction between full rays and the ray starting at the fold. It also checked the extra \(O(j^{-1/2})\) in the lattice difference quotient as the detuning tends to zero. The odd denominator prevents the sum of neighboring lattice positions from vanishing. The proof is analytic. The [interval receipt](phase-mass.log) illustrates the preceding finite-cost law only.

## A finite family of tests

An isolated review checked the angular derivative and opposite endpoint in the circle comparison, the positive fold and its continuation, and the bounded and unbounded negative-mark transfers at fixed cutoff. The positive lower bound on the sine divided by the angle is used on a single convergent subsequence. It need not hold uniformly as the limiting marking tends to infinity. The proof specifies the exterior rescaling and invokes the vanishing-exponent estimate separately. The [rational bounds](../ordered/check_fixed.py) verify the elementary trigonometric and exponential margins, including the coefficient tail \(77/81\). [Receipt](fixed.log).

The reader also checked the independent-parameter results at two and three, the empty-root cases, relative openness and real quantifier elimination. For independent positive exponent and scale the first linear pair obstructs uniformity on any small rectangle. The equality case in the exact asymptotic boundary has the successful orientation. The triangle is essential to the uniform existence claim. The [earlier Gamma interval](https://hexagonmath.org/2612.00306v1) is cutoff-dependent. The reduction uses the [large-cutoff proof](../ordered/large-cutoffs.md) and leaves the bounded collection of tests unevaluated. It gives neither an explicit common row threshold nor a proof that the finite exceptional set is empty.

## Real recurrence with an explicit cutoff

Isolated adversarial readings covered the ordered proof and the
variable-coefficient extension, including a new reading after reducing
the latter bound to \(10^{100}\). We checked that the induction at the
first failed index uses only earlier starts for the block sums, and
that the historical tail comparisons work with \(q=10^{-7}\).
For the initial run at \(a<1/20\) the single large jump requires a
separate bound when \(g-1\le u\le g+r\), including both endpoints.
The proof treats this in (18) and (22). The initial value is
\(C_1=\rho\) and the normalizing radius is the positive solution.
For larger shapes the power bound is
\(B_0/j\le\exp(a^2)j^{-a}\), with its maximum at the lower shape
endpoint. The exact rational calculations in [direct.log](direct.log)
check the stated margins. They do not iterate through rows or replace
the induction. The cutoffs are sufficient bounds. The ordered source
links the earlier bounded-window and uniform eventual results.

## Lean transfer and threshold-nine prefix

Independent readers checked the signed identity, the use of complex
simplicity, the terminal probes, and the types of the minimality and
endpoint theorems. A separate review traced the list test to the actual
threshold-nine coefficients and inspected the split arithmetic module.
The original 63 interval-run summaries in the fourth-phase archive
record aggregate computations. They cannot stand in for hypotheses of
the kernel theorem. The earlier paper already proved the mathematical
first-failure result. The new contribution is the formal transfer and
a finite initial range. The two successful receipts match all six
Lean sources and all three recompiled dependencies. The reported axioms
are confined to propext, Classical.choice and Quot.sound.

## Ordered cutoff sixty

The independent review found that the equation defining the radius
also admits negative solutions at some cutoffs. We now specify the
unique positive solution. The history bound (8) was initially stated
too far into the last delay. It is used only at indices through
\(u-1\), with the induction available for strictly earlier starts.
The review rechecked the corrected range, the missing pre-run mass in
(7), the left endpoint term in (9), the final short forcing estimate,
and the rod induction for each fixed pair. The lower bound on the
first forcing is close to its target. See the exact fractions in
[sixty.log](sixty.log). The references at the end of the proof
distinguish earlier bounded windows, fixed cutoffs and adjacent rows.
The exponent here is exactly one.

## Ordinary critical band

An isolated reader checked the angular localization, complex Gaussian
arcs, the signed mixed term and completed square in (8)–(11),
the logarithmic derivative at the degenerate half-integer phase and
the passage from local log-radius strips to the entire degree.
The initial draft removed switches but had not explicitly removed
tangencies without switches. All equalities of finite scores are now
omitted when using a uniform saddle gap. The joint probability law
controls their neighborhoods. The review also checked the residual
real-root lower bound and exact angular examples. A separate reader
checked the parity midpoint argument and the tuning by integer rounding
for every internal tie. The real proportion may be constant on part of
the tuning range. The conclusions concern limiting frequencies. The
earlier strict-side and shrinking-margin results remain necessary to
decide whether even one nonreal zero exists in a regime of zero density.
The exact [envelope receipt](bulk.log) checks examples, not asymptotic
remainders. Prior count and phase sources are linked in the proof.

## Unit triangle from ten thousand

An isolated reader checked the variable-coefficient estimates,
initial jump, retained mass in the last block, the first failure
indices, and the weighted rod case. In the middle range of (14)
we now explicitly bound the normalized history by \(1/.69+.1<1.55\)
before applying the adjacent weight ratio. The audit script includes
the historical remainder in its reported bound. The [receipt](ten-thousand.log)
gives the rational margins. The new sufficient cutoff applies on the
whole unit triangle; the smaller ordered bound uses constant exponent
one. The underlying estimates and earlier priority are recorded with
the previous real recursion and the ordered window.
## Pascal comparisons, the Fourier extremum and singleton weights

An isolated reader checked the Pascal endpoint induction, including
the lower degree at a jump, the sign at the first adjacent contact,
and the upper endpoint of the resultant ray. The upstream discussion
already contains a Pascal argument through distance \(j-1\), and a
singleton-weight argument at threshold two. The proof cites both.
The exported threshold-three splitness result alone does not imply the
strict signs. We retain only the conditional application there, with
the small exact signs recorded in [singleton.log](singleton.log).

For the Fourier theorem the review followed the equality-constrained
localization, strict positivity after rotating the low frequency,
the reduction of the geometric ratio to the two endpoint lengths,
and the first negative crossing of the exponential tail. The previous
finite angular certificates are unnecessary for this lemma. For
the uniform contact theorem the review checked the unbounded weight,
the common scale at the farthest shift, the two differentiated
coefficient identities, the distant arcs, the translated cubic
contour and the merging saddle estimates. The proof gives an
existence threshold. Only its corollary identifying the two sides of
the 8/9 split uses the earlier classification. The Fourier and
uniform contact theorems use analytic inequalities throughout.
Their evidence is the written argument and this independent reading,
with no finite computation as a hypothesis.

## Ordered cutoffs five through sixteen

An isolated reviewer found a missing factor of the radial scale in
the direct contribution at the second step. The old bound was
incorrect when the scale exceeded one. The proof and verifier now
use \(Y_{j-2}/(2RH)\). We discarded all prior witnesses and generated
new trees. The second read covered (5)–(8), the two-sided tail
bounds, the inclusion of equality cases at sign changes, the prefix
Euclidean descent and the exact box contradiction. The separate
[standard-library replay](cones.log) checked every file from 5
through 16. All certificate hashes agree with the [search run](cone-regenerated.log)
and the files copied into this repository. The search wrapper now
also exits on the first failed search; the independent verifier
checks the file's internal cutoff against its requested cutoff.

The proof links the low-cutoff precedents. The GitHub README blobs
inspected for Zuo's results at two, three and four respectively were
72ba59e2571b8aeb9a960478bd5d27b4d10859c7,
af3b364ac54c71d5e42670032ead7f834f35734b and
595ae59bd8f35ded5c578fd7825358732f7531d3. Those are independent
literature inputs. Their Lean projects were not rebuilt here.

## Ordered partitions at all cutoffs

A separate adversarial reader checked the medium-cutoff proof and
its rational checker. The review traced the initial run, zero at
the start of a run, signed old history, the two mass bounds, the
last index in the delayed sum, the finite multiplier and its
infinite geometric continuation. It located a mismatch of scope
between (9) and the finite check. The text now gives the unrestricted
estimate via \(h\tau^{h-1}\le1\) and limits the positivity statement
for the convolution to the contributing indices. The revised source
was run again on Kanako, with the [exact output](medium.log).

A second isolated reader audited the [combined theorem](../ordered/all-orders.md).
This included both degree cases, both directions of induction,
positivity of the rescaling factors and sharpness at arbitrarily
late row indices. The audit checked the cutoffs at the joins, the
zero-start extra step, the two indices \(M-N=p-1\), \(M-r=i+1\)
in the multiplier argument, the strict cutoff of the homogeneous
recurrence in the cones, the sign of the discarded term in (7),
and the boundary contribution in the large-cutoff sum. It did not
rerun the integer trees. The independent solver-free replay is
recorded [above](cones.log).

The [catalog entry](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#openProblemsSetPartitions)
asks for adjacent rows at thresholds at least three and credits
Abdelli for the earlier adjacent result at two. The combined
statement links Zuo's three theorem statements at fixed revisions.
In particular the threshold-four theorem in paper/main.tex (blob
8b8ed65601346611b3759cbea49a7863145462ae) has the same directed
root lists. The entry [original_all](https://github.com/AlexZander-666/ordered-partition-threshold-four/blob/865e14ff14b41e490ade1950f307d3862aa02f5f/formal/OrderedPartitions/FourPoleAllSizes.lean)
splits the old row at 288. These are literature inputs. No assertion
of a Lean verification of the combined theorem is made.

## Two free short-block weights at threshold three

An isolated review of [the proof](../ordinary/ordinary-three.md)
checked the ranges of the saddle radius and of the two mass
parameters, including the normalization of the multiplier for a
multiple root, the far half-circle bound and the winding argument.
We added the limiting equation for the chosen saddle at the fold
and specified the finite prefix for the ray application. The proof
is analytic and gives no numerical value of the uniform row bound.
The last section records an implication of a reported upstream
strict sign. The public splitness statement alone does not supply
this input. The [small-row calculation](singleton.log) and the
unconditional asymptotic result are independent of it.

## The exact common interval and the delayed comparison

One isolated reader checked [the common positivity interval](../ordered/gamma-fold.md)
including the two normalizations, the integral equation, multiplier
inequalities and infinite-sign argument. The review identified
[ProgramComputer's result at the ordered point](https://github.com/ProgramComputer/open-math-research/blob/main/topics/ordered-large-blocks/sharp-edge.tex)
(inspected source blob ac3d98f8595936de33bd2b5546655941e9d0f795).
The text distinguishes the common interval from any finite prefix
and includes the reviewer's support argument for uniqueness on
the critical circle. See [the rational checks](gamma-fold.log).

A different isolated reader checked [the window implication](../ordered/gamma-window.md)
including \(j=4,\lambda=0\), the potentially unbounded exponent,
the short histories, and the delayed geometric bound of \(43/48\).
The reviewer observed that the induction only invokes strict
rightward movement at each existing rank. We state that precise
hypothesis and spell out the resulting first-contact test.
The [constant checks](gamma-window.log) are independent of the
previous script. Neither implication establishes rightward movement
for an arbitrary exponent.

## A variable-coefficient multiplier from cutoff 200

The isolated review of [the multiplier](../ordered/gamma-medium.md)
found a direction error in a numerical check for the upper bound
on the short mean. The function \(x/(1-1/E)\) decreases in \(E\).
The corrected check uses the lower bound \(e^{.694}>2\) to deduce
the upper bound \(2\cdot.694\). We made the start of the \(Z\)
induction explicit, included the correction to \(c_{r+3}\) and
retained the geometric remainder in the terminal checks. The
[Kanako receipt](gamma-medium.log) is for the corrected script.
The separate audit also checked the initial history with variable
\(B_0\), both growth coefficients in the delayed sum, the missing
delay and the switch to the geometric tail. The cited weight
calculations are algebraic and require no earlier cutoff bound.

## Gamma histories on a continuous parameter interval

Two isolated readers audited [the proof](../ordered/gamma-cones.md).
The first checked normalization by \(d_n\), both delayed
eliminations, outer bounds for omitted terms, weak signs and
the degree of the adjacent resultant. The second compared every
row type in the integer replay to the rational specification.
If the common denominator is \(D\), the integer deficit is exactly
\(2D\) times the direct deficit. The order of the two mark rows
reverses at a negative or unassigned sign. The second reader
caught a subscript in the displayed ratio of the short coefficients.
The divided equation one step back uses \(g_{n-1,j}\). The
factorization, coefficient bound and checker already used the
correct ratio.

The prefix proof now starts with the circular tilings at shape
zero from [Fang, Theorem 2.1](https://hexagonmath.org/pdf/2612.00306v1#page=2).
This avoids using the ordered theorem as input. An early prefix
prototype subtracted the Sylvester weight twice and failed the
extra interpolation check. The [final prefix run](gamma-start.log)
uses total weight \(de\) and verifies that extra point at each degree.
The [independent replay](gamma-cones.log) starts at exactly the last
row in the corresponding prefix. We compared all local certificate
hashes to that replay. Search tolerances and preliminary runs are
not evidence for the theorem.

## The intermediate Gamma multiplier

The [interval proof](../ordered/gamma-bridge.md) was reviewed in
isolation against its integer implementation. The reader traced
the extremal values on the closed cells near zero, the coefficient
loss in (5), the two cases in (9), the absorption in (12), both
boundary terms in (13) and the signed coefficients at \(r,N\).
We specified the transition bounds retained with the induction
and the upper and lower values used when rounding the multiplier.
The last step at \(N+j\) keeps only \(q_0\), so the infinite
geometric continuation uses no lower bounds on omitted terms.
The [full replay](gamma-bridge.log) checks every cutoff from 11
through 199. We checked the returned indices against this integer
range. Cutoffs 11 and 12 also have independent interval history
certificates. At 10 the present multiplier was insufficient. The
history proof covers 10 without using it.

## The full unit interval

An isolated synthesis audit checked [the two theorems](../ordered/unit-theorem.md)
against the component statements and the prior literature. The
direction of the polynomial variable is always from \(t\) to
\(-b\), possibly with the additional positive factor \(\rho^j\).
The two inductions at 11 and 12 share the positivity result and
the recurrence. Neither induction relies on an all-row theorem
at the ordered point. The auditor checked the logarithmic
endpoint, the exceptional possible equality at the first uncounted
rank and the use of Dini's theorem. The statement explicitly
credits ProgramComputer's sharper ordered fixed-rank asymptotic.
These are internal adversarial reviews by separate AI contexts.
External peer review and formal verification of the complete
classification have not been recorded.

## Ordinary root-sign tests

An independent reader checked [the identity and the two constructions](../ordinary/ordinary-signed.md)
against the [earlier counterexamples](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312031295)
and the [shift determinant](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7183253286).
The constructions impose different lists of hypotheses at a single mark.
Both allow a gap in the insertion equations, so neither supplies a
counterexample to the actual rows. The signs, derivative ranges and
the single older sign change for \(j=3\) were checked explicitly.

For the [rightmost-root proposition](../ordinary/ordinary-signed-right.md)
the audit checked the strict Wronskian, equality in the fourth weight,
the estimate with \(D=\max(1,\sqrt b)\), the integer remainder chain
and the overlap at row 49. The [run](ordinary-signed-start.log) covers
\(b=c=1\). The extension to \(b=1,\ c\ge1\) uses singleton monotonicity.
The proof assumes strict interlacing of the preceding rows.

## Uniform expansion at the lower edge

An isolated adversarial audit checked the [fixed cutoff](../ordered/unit-edge.md)
and [variable cutoff](../ordered/unit-edge-uniform.md) arguments.
It identified a derivative estimate for \(T^\alpha\Phi_\alpha\)
that must stay away from zero. The revised proof uses the entire
series of \(\Phi_\alpha\) near zero. The reviewer rechecked that
change, the one-disk rank count, the subtraction under the common
contour, the exponent-zero limit and the variation bound independent
of \(j\). In particular the error retains \(h=1/j\) for adjacent rows.
The literature check added the implications of the earlier ordered
sinc limit, the separated-fold lemma, the Jacobi angle expansion
and the uniform Darboux method for merging singularities.

The [rational check](../ordered/check_edge.py) compares differentiated
rods with the independent multinomial formula and checks the local
shift in the quadratic case. The [transcript](edge.log) records the
finite checks. The uniform error bounds are analytic.

## Crossing the ordered point

Two isolated reviews examined the [large-mark argument](../ordered/above-large.md)
and the [all-parameter synthesis](../ordered/above-unit.md).
The first corrected the zero-index convention to exclude the
negative padding and checked the two short errors, retention of
the first delay weight, choice of the history constant and the
length estimate when \(b\to0\). Both reviews checked the extra
first-run inequalities on \(.99\le a\le1\), including \(\lambda>a\).

The second reader checked the two bounded-mark limits, entering
terms at integer lengths, the fixed-cutoff exterior change of
variables, the enlarged cubic radius and the angular gaps. The
[earlier open interval](../../first-edge-separation/ordered/full-next-strips.md)
covered individual rows of bounded degree. The present all-row
neighborhood and the eventual row floor are existential.
The [exact checker](../ordered/check_above.py) and its
[run](above.log) check rational margins, including the Taylor
bounds for the exponentials. They do not compute either threshold.

## An explicit ordinary window

In the first draft of the [coefficient-ratio argument](../ordinary/ratio-window.md)
the two alternating sums were assigned the same initial sign.
They have opposite signs. The corrected argument isolates each root
between \(10/11\) and \(11/10\) times its ratio. The lower sum
retains at least \(767/800\) of its first magnitude and the whole
upper sum costs less than \(121/150\) in the same units.
The isolated reviewer rechecked the revised comparison, the case of
an increase in degree, the log-concavity induction, both insertion
bounds, the split at \(\log(2N)=8\) and the use of the prefix theorem.
The [earlier coefficient estimate](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7139029318)
concerns individual rows. The [earlier full windows](https://hexagonmath.org/2612.00873v1)
have different asymptotic ranges. The [rational checker](../ordinary/check_ratio_window.py)
and its [transcript](ratio-window.log) verify the numerical margins.

## Ordinary interlacing across the square-root transition

Separate isolated reviews checked the [two-circle comparison](../ordinary/ordinary-transition-outer.md)
and [inner-root velocities](../ordinary/ordinary-transition-inner.md).
The first review covered the arbitrarily small fixed lower constant,
the complex interpolation and its derivative before division by a
small slope, both counts on the annulus, the top rank at zero
residual, and the transfer to unbounded singleton weights. Relative
error is asserted for logarithmic displacements in (3).
The second review checked continuous shifts with fixed contour
endpoints, the losses on both outer arcs, the indexed Airy
cut and the differentiated phase estimates, including the switch
to a finite limiting variance parameter. It distinguished the
earlier growing initial ranks from the full bounded multiple of
the inner scale. Both reviews checked the overlap with the
[previous paper](../../../../papers/editions/growing-blocks/growing-blocks.tex).
The [finite replay](../ordinary/check_transition.py) and
[transcript](transition.log) compare coefficients, insertions
and prefactor identities. All uniform estimates use the proofs.

## Motion at positive local variance

The [row-difference proof](../ordered/variance-drift.md) was reviewed
in isolation. The audit checked the tilted negative-binomial and
Poisson characteristic functions, the dependence on the offset,
uniform integrable bounds after differencing, the pole orders in
the two rank counts, and the coefficient from the extra shape unit
at a full shift. The latter has the same sign as the index-factorial
correction. The extra gap for intermediate shifts follows by adding
positive displacements. Along the sequences covered here the
residual is comparable to the original row number. The argument
does not include vanishing local variance ratios.
The [algebraic replay](../ordered/check_variance.py) and [receipt](variance.log)
check the translated coefficients, convolution and prefactors,
separately from the analytic estimates.

## Critical windows and the first failure

The [critical-window proof](../ordinary/ordinary-critical-window.md)
had a separate adversarial reading. The reviewer checked the
smallest displacement, the angular loss for each retained
frequency, the sign of the centered multiplier, and the long
vertical sides even when the coefficient curvature goes to zero
slowly. The tilt terms of order \(1/r\) cancel in the difference
of the two actions. The sharp third term for individual rows
comes from the earlier upper-envelope paper. The strict gaps in
the present paper are used before taking a prefix.

Two separate readings checked the bounded change in the Lambert
coordinate and the exclusion of earlier failures. The second
recomputed the strictly decreasing transported boundary, the
inverse in [the first failure formula](../ordinary/ordinary-first-window.md)
and its \(5/16\) term. The leading order of the first nonreal
row is credited to Corollary 7 of the earlier growing-threshold
paper. The two first failure indices are different whenever the
earlier one is finite. The proof at the critical equality estimates
their scale and does not classify the last row.
The [exact replay](../ordinary/check_critical_window.py) checks
the insertion identities on finite rows and the algebra of the
two optimizations by rational polynomial interpolation. Its
[receipt](critical-window.log) covers no asymptotic estimate.

## The odd-cube scale

A fresh reading of [the arithmetic corollary](../ordinary/ordinary-resonance.md)
checked the error in rounding both variables, the exact residual
cube, the equivalence for escaping phases, the minimum, its
quadratic expansion and the odd-integer counting constant. The
third upper-envelope term and the one-row phase cutoff are prior
inputs. The two-parameter ratio for the first failures supplies
the passage to a statement indexed only by the integer cutoff.
The [rational replay](../ordinary/check_resonance.py) verifies the
algebra and examples of endpoint rounding. The [receipt](resonance.log)
does not test convergence rates.

## Uniform quantitative windows

There were three independent readings. The first checked the
[vanishing-variance proof](../ordered/variance-tail.md),
including the cancellation of the final factor in (9), the
harmonic lower bound, the use of two different tails, and the
logarithmic cutoff for the full shift. It also derived the explicit
saddle form of the latter gap. The second checked the
[bounded-degree argument](../ordered/variance-compact.md),
including the pole cancellation at shape zero, the sign at length
two, and the escaping root. Both identified the compound-distribution
criterion of Xia and Lv. The integer exponent restriction for
convolution with the marked tail is explicit.

The third reading checked the [joint theorem](../ordered/variance-window.md),
the differentiated local limits, the explicit gap including residual
zero, and the use of reciprocal root sums in changing coordinates.
In particular the simplification of the one-step integral to the
local variance formula needs the standard deviation divided by the
cutoff to be bounded away from zero. Fixed-rank positive variance
uses its own limiting gap. The prior bounded proportion results
at the ordered point are cited in the bounded-degree proof.

The [rational check](../ordered/check_variance_window.py) replays
the residual recurrence, insertions, gap products and exact
normalization. An initial version used Python division of two
integers in a degree-zero binomial coefficient. The corrected
version forces a rational denominator, as in the [receipt](variance-window.log).
The general estimates are analytic.

## Outward-rounded kernel checks

An independent reader audited the two signs in the diagonal formula,
the closure of the degree bound, the rebasings of the two endpoint
products and the roundings made before summation. The review traced
the terminal comparison to the exact polynomial chain. A separate
reader checked the interval union, constant rows, the logical type
of the minimality reduction, the hashes in [rounded.log](rounded.log)
and [range.log](range.log), and the existing connection to labelled
set partitions. Both computations were run with Lean 4.35.0.
Small independent kernel reductions replace a single oversized
reduction. No native evaluation is used for any theorem.

The earlier article established the mathematical minimality by
interval arithmetic. The new formalization covers rows 36 through
100 in addition to the previous 0 through 35. Its conditional
theorem still expects the existing endpoint statement and the
unverified kernel prefix from 101 through 18419. The first edition
of the collected paper freezes the code before these new checks.

## Positive-mark tests and forward margins

One isolated audit traced the residue signs, translated beta moments,
Hölder prefactors, the bounded-radius continuation and both local
limits at threshold three. The general kernel test states the precise
condition for strictness. The estimate at threshold three uses both
old comparisons. For diverging tail intensity the unit atoms locate
the phase and every limiting geometric ratio, including uniqueness.

A separate reader checked the comparison of the two radii, the
normalized real affine combination at a putative contact, all three
fold scales, and the absolute and relative errors under unbounded
singleton weights. The long row distances use the negative saddle
radius in the normalization. A sign at one root does not imply a
whole-row comparison. The weak limit on fixed positive intervals
and the estimate at the rightmost root were checked separately.
The [root-sign question](https://github.com/PerAlexandersson/RealRooted/issues/1773)
and the stronger special target reported for
[A355144](https://github.com/PerAlexandersson/RealRooted/issues/601)
are credited in the notes.

The [exact script](../ordinary/check_ordinary_speed.py) builds
labelled rows with a separate singleton count. It checks insertion,
the Laurent identity and the shifted beta-Poisson expansion as
polynomial identities at the indicated finite orders. It also
checks the factorial comparison, cutoff, theta index shifts and
boundary majorant. The [receipt](speed.log) identifies the public
source and digest. The asymptotic and all-order proofs are analytic.

## First losses for integer thresholds

The first independent reader checked the positive side, the large
offset criterion, the two stationary substitutions, the kernel
estimates when a frequency passes through zero, and the secondary
separation on the Rouché disks. The fixed-phase result does not
allow the optimizer to drift. The second reader checked the added
negative side and the inversion of the residual radius, including
the competing upper odd integer. The fourth-order match retains
both nonnegative costs. A separate check of the lower envelope
shows why the branch with phase near the upper odd integer cannot
be omitted. The endpoint cases, monotonicity of the limiting ratio
and constant in the exception count were also reviewed.

[Corollary 7 of the earlier paper](https://hexagonmath.org/pdf/2612.00873v1#page=8)
gives the logarithmic main term. Here both first indices are
located to relative precision off an exceptional range. The
[polynomial replay](../ordinary/check_moving_half.py) checks the
phase drift, tilt cancellation, tangent, fourth-order constants,
residual expansion and block counts by exact rational algebra.
Its [receipt](moving-half.log) records the public source digest.
The angular estimates and limit arguments do not rely on a scan.

## The first failed corrected comparison

An isolated reviewer checked both versions of the recurrence and
the signs of the integer remainder chain, the omitted constant
pairs, the full last row, the degree-31 scaling, and the dyadic
order of all 16 roots of each of the three polynomials. The rank
identification uses the complete merged word to infer the sign
of the derivative at each root. Evaluation of the derivative at
an interval endpoint would not by itself justify that sign.
The scripts were run with assertions enabled, with the exact
inputs and the public digests in the [scan](corrected.log)
and [independent witness](corrected-witness.log). The [proof](../ordinary/corrected-first.md)
links to the proposed comparison and the earlier partial ranges.
The new failure concerns the strengthened comparison only.

## The optimal correction and the identity of the minimizer

One independent audit checked the folded and separated integrals
with a quadratic multiplier, the two threshold-three regimes, and
the strict order of logarithmic velocities after the finite
multiplicative Hermite approximation. The finite root dynamics
have antecedents in the literature cited at (8). The earlier
account of the order of the ordinary threshold-three correction
is distinct from the exact coefficient computed here.

A second reader examined the upper bound on competing radii, the
exclusion of the smaller real saddle, both signs in the derivative
identity, the fixed contour, the Airy displacement and the summation
over varying row distances. The first reader also obtained a
different local proof by division by the phase derivative after
canceling both stationary values. Both give the same rank term.
The [earlier paper](https://hexagonmath.org/pdf/2611.01129v4#page=15)
already has the unit-weight Airy scale and bounded shifts. The new
claims use the exact center to distinguish ranks and exclude all
competing minima. They also give the full ratio at distances of
the order of a gap divided by the displacement per row.

The [rational checks](../ordinary/check_margin_terms.py) and
[receipt](margin-terms.log) cover the exponential tail bound,
finite Jensen identities, cancellation and the first terms of
the fold expansions. The asymptotic proofs require no extrapolation.
Neither starting row for the eventual assertion is made effective.

## How many corrected inequalities fail?

The isolated review checked the two weighted compactifications,
the Lambert boundary density, exclusion of unbounded scaled marks,
the real Gaussian estimate just before the fold, and the inversion
at shrinking rank fractions. The phase-cell argument in the earlier
paper also yields position counts for unit weights. This calculation
uses general positive weights and recovers the margins on those scales.

In the last section the reviewer found that the coefficient
from the lower power must divide by the factorial of \(p-l-1\).
The corrected expression agrees with both the first and second
terms and was checked again by the reviewer. The [rational replay](../ordinary/check_margin_count.py)
constructs the full cancellation polynomial independently by shifts
and checks its degrees and coefficients, first two reductions,
exponents and transform identities. See its [receipt](margin-count.log).
A leading equality with a specific Airy level needs a further term.

## The switch and integer rounding

An isolated reader recomputed the centering constants, stationary
quadratic and fifth-order terms, and the uniform error on the two
ranges of the excess variance. The audit checked the minimum for
the positive endpoint, the separation of the second competitor
on the crossing disk, the insertion errors and the second-derivative
bound used in the Fejér estimate. Which of the two possible
locations occurs inside the last tangency band remains open.

A second independent review checked the sign of the upper endpoint
shift, possible rational rotations, the analytic exclusion of
integer endpoints in that case, and both sides of the last
truncated block. No monotonicity of either first index is assumed.
The two shrinking ambiguity intervals each contain at most one
integer for large odd cutoffs. The [rational replay](../ordinary/check_tangent.py)
and [receipt](tangent.log) cover the branch, variance, endpoint
and integer identities. The counting error bounds are analytic.

## The tied Airy rank

An isolated adversarial reviewer recomputed the quartic coefficient
\(-8/135\), the sign in the zero equation, the substitution of the
reference weights and the last surviving coefficient, including
the exceptional \(p=5\) term. The [tied-rank criterion](../ordinary/ordinary-margin-resonant.md)
settles the fixed-rank equality left in the leading-order count.
It concerns positive short weights. The derivative correction comes
from [Alexandersson](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312224901)
and the unit-weight Airy analysis has a [published precursor](https://hexagonmath.org/pdf/2611.01129v4#page=15).
The [rational replay](../ordinary/check_margin_resonance.py) checks the
moment and substitution algebra [on Kanako](margin-resonance.log).

## Moving branches, real restrictions and fixed singularities

Two independent isolated reviews tested the application of Ax's
differential theorem, the distinction between planar and real-arc
ties, the rank reduction under reflection, endpoint charts, the
choice of branches and uniform singularity transfer when shapes
approach a fixed pair. The derivative-of-angle assertion concerns
nonreal moving pairs. The source note distinguishes the prior
weak measure theorem from the new convergence of both restrictions.
The argument in the fixed-pair case uses the unequal pole orders
of the two logarithmic derivatives, even along drifting shapes.
The appendix on [spacing](../ordered/gamma-fixed-exceptions.md)
was reviewed separately, including the first index, strict Fourier
inequality at the endpoint, possible transcendental parameters,
and the conditional phase count with an error in one derivative.
The finite candidate bound does not decide whether an equality
occurs. The [rational checks](../ordered/check_gamma_physical.py)
verify the coefficient, derivative, endpoint and Fourier identities
in the [public-source replay](gamma-physical.log). The dependence
and asymptotic arguments are analytic.

## Multiple zeros and the curvature of the limiting fraction

An isolated reviewer checked the logarithmic-derivative
determinant for moving roots and the reflection argument at a
fixed pair under unbounded scaled shape drift. Exclusions at a
finite drift are made after subsequence extraction. The Cauchy
estimate uses the full holomorphic error. For related multiplicity
methods see the references in the [note](../ordered/gamma-multiple.md).

The tail-curvature review verified the differentiated implicit
branches and both moving endpoints. The jump is governed by the
square of the difference between the two endpoint velocities.
The earlier stationary curves on fixed interior intervals are
credited explicitly. A further isolated review independently
checked the order of the phase derivative, the second curvature
term, the transition between the short-interval and analytic
estimates, and the extreme limit points of the normalized
modulus. The [exact identities](../ordered/check_gamma_contacts.py)
are [replayed here](gamma-contacts.log). They do not certify
asymptotic row floors.

## Exceptional contacts and the eventual strict region

Independent adversarial review checked the field dimension
in the varying-shape argument, the test at the zero auxiliary
parameter, the case of opposite roots and the constant term
that excludes them. In the [zero-locus argument](../ordered/gamma-zero-locus.md)
the boundary branch still gives the potential on each open side
at a possible extra tie. The reviewer verified the strict Hopf
sign, the angular endpoint and sector-covering criterion, the
analytic fold inputs, the shift error and the compact-cover
quantifiers. Simple negative-rootedness is explicitly required.
The finite set may contain shapes where a separate argument
succeeds. No numerical upper bound on the row floor follows.
The [contact identities](../ordered/check_gamma_contacts.py)
were [replayed with rational arithmetic](gamma-contacts.log).

## Zeros of the large-block series and its reciprocal

An independent review checked the energy identity for all real
Kummer parameters with positive second parameter, the fractional
Fourier mixture, the initial index and the strict angular inequalities.
The contour orientation, residue sign, projected tail estimate,
rectangle count and displacement were checked separately.
Hassen and Nguyen's results at orders two and three, the earlier
sector bounds and the distinction between the two half-plane
papers are recorded in the notes. The new zeta theorem concerns
the integer orders of the large-block series.
The [algebra replay](../ordered/check_gamma_contacts.py)
includes the Laurent coefficient and the residue phase in
[the receipt](gamma-contacts.log).

## Endpoint contacts and whole-row logarithmic phases

The endpoint review was independent of the single-cut and
tangency reviews. It checked the exclusion of further multiple
roots, the angular bound, the coefficient contour near and away
from coalescence, signed shifts and the mean square at exponent
one. The half-circle argument explicitly separates the one-root
region. The references distinguish earlier separated cases.

A separate review of the logarithmic-window proof tested the
uniformity at arbitrarily small log shapes, real marking tails,
bounded-chart extraction and both sides of the finite fold.
The two scaled log-radius slopes on its oscillating side are
\(-2/3\) and \(-1/2\), including at the opposite phase. The
earlier iterated actual fraction limit is distinguished from the
present fixed-cutoff window statement. The
[exact algebra](../ordered/check_gamma_log_window.py)
is [replayed here](gamma-log-window.log).

## Counting shape intervals and resolving the first cell

The cell expansion was reviewed in isolation, including the
two logarithmic Taylor series, the opposite-phase minimum, the
partial cell and the two orders of limiting operations. The first
review caught an erroneous extra period in the stated displacement
on the sparse subsequence. The corrected value is the left
endpoint \(-\pi^2/2\). A second independent review recomputed the
full upper-cell law after correction. Each sufficiently late
block has seven or eight integers. The
[rational interpolation](../ordered/check_gamma_log_window.py)
and [its receipt](gamma-log-window.log) check the gap coefficients,
and the [constant bounds](../ordered/check_gamma_layers.py) are
[recorded separately](gamma-layers.log). The component count for
individual rows is a lower bound with a cutoff-dependent floor.

A separate review verified the two real-mark switch scales and
the actual-fraction expansion. Its second term uses the absolute
derivative of the competing angle, which can vanish. It refines
the earlier iterated-limit square-root law near the true moving
boundary. The analytic estimates permit arbitrarily rapid approach
of the shapes to the contact after the row limit.
