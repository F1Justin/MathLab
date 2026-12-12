# Rounded signed Graeffe certificates

For the signed step \(p(X)p(-X)=q(-X^2)\), comparison at \(X^{2k}\) gives
\[
q_k=(-1)^k\sum_{i=0}^{2k} p_i(-1)^{2k-i}p_{2k-i}.
\]
The same formula proves that a degree bound survives every step.
The proof first splits each input polynomial into its even and odd
parts. This constructs an exact chain for *every* starting row. No
polynomial identities need to be supplied by a certificate generator.

Each cell stores two integers \(L,U\) and an exponent \(e\geq0\),
with \(L\leq p_i/2^e\leq U\). A product of two cells starts at
exponent \(e_i+e_j\). To add it into a column at exponent \(s\),
multiply the endpoints by \(2^{e_i+e_j-s}\) when that exponent is
nonnegative. Otherwise divide outward by \(2^{s-e_i-e_j}\).
The signed convolution uses the four-corner product and outward
integer division from the phase-nine `RoundedBoxes` module. Applying
the signs after rounding preserves the enclosure, including through
cancellation. The exponent chosen at each column depends on an
estimate of the middle square. Any choice is sound by `diagonal_sound`.

At the last step each lower endpoint must be positive. Express the
two products in the \(i\)-th comparison in units of \(2^{2e_{i+1}}\).
The upper endpoint for \(4q_iq_{i+2}\) must be strictly smaller than
the lower endpoint for \(q_{i+1}^2\). The resulting `Kurtz.Strict` proof
feeds `Kurtz.simple_negative_certificate`. The only sign hypotheses on
the original polynomial are nonnegative coefficients and a positive
constant term. The executable checker obtains them from the natural
coefficient list and a test of its initial entry.

For row 36, the initial shift `v.log2 - 32` gives
\(e=\max(0,\lfloor\log_2 v\rfloor-32)\) at each positive input \(v\).
The checker uses the floor and ceiling of \(v/2^e\). A nonzero
shift retains 33 significant bits in the floor, counting its leading
one. Rounding the upper endpoint can require an extra bit. The single
entry 32 in the schedule calls for one squaring. For a middle cell
\((L,U,e)\) the target exponent is
\(\max(0,2(e+\lfloor\log_2 |U|\rfloor)-32)\), with integer log2 at
zero defined as zero. Thus 32 specifies a shift rule. No hard bound
on mantissa width is assumed. A failed test is inconclusive.

The kernel computation in `row36_check` verifies both positive width
of the initial constant cell and acceptance of the rounded row.
Its axiom report lists `propext` and `Quot.sound`. The theorem `row36`
applies `checkRows_sound` and lists `propext`, `Classical.choice` and
`Quot.sound`. This gives splitting over the reals, distinct roots and
strict negativity for the original polynomial from the recurrence.
The check uses `decide +kernel`. No external arithmetic oracle enters
the proof.

Run `verify_chain.sh`, `verify_prefix.sh` and `verify_rounded.sh` in order
in the same disposable Lean 4.35.0 workspace. The 63 historical Arb
ranges describe an independent numerical proof. Transferring their
conclusions to the Lean kernel still requires successful row tests.
