# All unit Gamma shapes have full interlacing windows at sufficiently large cutoffs

For \(j\ge2\), set
\[
 X_\lambda(w)=\sum_{m=1}^{j-1}\frac{\lambda^{m-1}w^m}{m!},\qquad
 U_j(v)=\sum_{r\ge0}\frac{j!v^r}{(j+r)!},\qquad
 P_n(t)=[w^n](1-X_\lambda(w)-t w^j U_j(\lambda w))^{-a}.
\]
The parameters are \(0<a\le1,\ 0\le\lambda\le a\). The diagonal
\(\lambda=a=\kappa\) is the Gamma row
\[
 R_{n,j}^{(\kappa)}(x)=n!\kappa^{-n}
             P_n\!\left(\frac{\kappa^{j-1}x}{j!}\right).
\]
Here \(R\) marks each block of size at least \(j\), and gives a partition
with \(m\) blocks weight \((\kappa)_m/\kappa^m\). At \(\kappa=1\) all blocks
are ordered.

**Theorem.** There exists an absolute integer \(J\) such that for **every**
\(j\ge J\), every \(0<a\le1,\ 0\le\lambda\le a\), and every \(n\ge0\),
\(P_n\) has \(\lfloor n/j\rfloor\) simple negative zeros. For every
\(1\le k\le j\), \(P_n,P_{n+k}\) strictly interlace, with the later
rightmost zero farther right when both have zeros. Constants use the
empty-root convention. The same claims follow for all unit Gamma shapes.

For the ordered exponent \(a=1\) alone an explicit sufficient cutoff is
\[
 J_{\rm ord}=\bigl(10^{14}\cdot400003\bigr)^{40000000}.                       \tag{1}
\]
This bound quantifies a proof by estimates. Its size makes direct exhaustion
of the remaining cutoffs impractical. For general exponents the proof gives
existence of \(J\), without the numerical bound (1).

## Proof

Take the unique \(\rho>0\) with \(X_\lambda(\rho)=1\).
At a putative common negative root \(t\) set \(b=-\rho^jt>0\).
Then
\[
 \rho^m P_m(t)
 =[z^m](1-X_\lambda(\rho z)+b z^j U_j(\lambda\rho z))^{-a}.                    \tag{2}
\]
We exclude common zeros for \(m=n,n+k\). All coefficient normalizations in
the arguments below are positive. In the small-mark proofs \(X(z)\) denotes
\(X_\lambda(\rho z)\), and \(U(z)\) denotes \(U_j(\lambda\rho z)\).

* If \(jb\ge10^{14}\) and \(j\ge10^{14}\), the [sign-run induction](gamma-large.md)
  forces the next \(j\) coefficients after any zero to have one strict sign.
  The [ordered recurrence](uniform.md) supplies the underlying tail bounds.
* For \(jb\le B=10^{14}\) take \(S=44,\ A_0=1\) in the
  [two-singularity theorem](gamma-poles.md). The [pole isolation](poles.md)
  uses \(S\ge10+\log(2B),\ j\ge10^6 S^3\), met here for \(j\ge10^{14}\).
  For \(n\ge N_0 j\) it excludes a common zero uniformly, including
  \(a\downarrow0\) and \(k/j\downarrow0\) with no constraint on relative rates.
* Take \(D=\max(2,\lceil N_0\rceil)\) and keep this \(B\). The
  [bounded-length argument](gamma-finite-delay.md) excludes a common zero
  for \(n\le Dj\) once \(j\) exceeds a bound depending only on \(D,B\).

The maximum of the resulting cutoffs is independent of the two continuous
parameters, the row and the separation. For \(a=1\) use instead the ordered
recurrence for \(jb\ge10^9\), the [explicit residue estimate](poles.md)
for \(jb\le10^9,\ n\ge400000j\), and the [finite-difference bound](finite-delay.md)
with \(B=10^9,\ D=400000\) on the remaining rectangle. Their respective
cutoff requirements are \(10^{10}\), \(4\cdot10^{10}\), and (1).

With \(a\) fixed, increase \(\lambda\) from zero to its target. At zero
the [positive-weight rod recurrence](../../../phase-ten/ordered/rod-exponent-strip.md)
gives strict interlacing for all the shifts. Throughout the deformation
every polynomial has positive leading and constant coefficients and degree
\(\lfloor n/j\rfloor\), by expansion of the generating function.
For each fixed pair of rows the roots cannot escape through zero or infinity.
At a first failure of strict alternation, neighboring roots in the ordered
union must meet. They belong to different rows: even two coalescing roots
of a single row trap a root of the other one. Thus a common negative root
would be necessary. The exclusions above prove the theorem. \(\square\)

## Earlier results and quantifiers

[Schubr](https://research.luminaryoddities.org/all-research?edition=1&paper=interlacing-windows-ordered-set-partitions-large-blocks)
gives the ordered full window at fixed cutoff for sufficiently large rows,
at proportional cutoffs for sufficiently large rows, and at cutoffs two
through four in all rows. [ProgramComputer](https://github.com/ProgramComputer/open-math-research/tree/main/topics/ordered-large-blocks/uniform-eventual)
reports a uniform eventual adjacent-row theorem at the ordered point.
An absolute eventual row threshold already implies the corresponding
large-cutoff assertion for that particular shift, since earlier rows of
sufficiently large cutoff are constant or linear. Combining the present
ordered theorem with Schubr at the finitely many smaller cutoffs gives a
uniform eventual row threshold for **all** \(1\le k\le j\). Its size depends
on those fixed-cutoff results.

For Gamma shapes, the [fixed-cutoff small rectangle](../../../phase-ten/ordered/small-shape-all-fixed-cutoffs.md)
and the [proportional regime](../../../phase-nine/ordered/proportional-cutoffs.md)
supply the rod deformations and continuum theory. The present result is
uniform simultaneously in the cutoff above \(J\), every row, every allowed
shift and the entire indicated triangle. In particular unbounded degrees
are included with no growth hypothesis relative to \(j\).

The [rational audit](check_windows.py) checks numerical margins in the
analytic proofs. Its [receipt](../verification/windows.log) records the
bounds independently of any root sampling.
