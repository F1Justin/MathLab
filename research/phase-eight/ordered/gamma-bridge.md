# Gamma interpolation between ordered and unordered large-block partitions

Research date: 2026-12-01. Baseline: MathLab `529dca03680f98aca20f9e06b7ee059aa4e2dc5b`.

## Result and scope

**Theorem (an explicit half-line of non-real-rooted gamma mixtures).** Let

\[
 B_j(z,t)=\sum_{r=1}^{j-1}\frac{z^r}{r!}
       +t\sum_{r=j}^\infty\frac{z^r}{r!},\qquad
 R_{n,j}^{(\alpha)}(t)=n![z^n](1-B_j(z,t)/\alpha)^{-\alpha}.
\]

For every real \(\alpha\ge20\,000\,000\), the polynomial
\(R_{18420,9}^{(\alpha)}\) has a nonreal zero. In fact, at the single rational
point \(t_0=-60293/125000\), it satisfies

\[
 R(t_0)<0,\qquad R''(t_0)<0,\qquad
 \frac{R'(t_0)^2}{R(t_0)R''(t_0)}<\frac{707170}{10^6}<1.
\]

The strict last bound is checked by integer arithmetic over the complete
parameter interval, not by testing finitely many shape parameters. The
standalone standard-library checker is [check_gamma_bridge.py](check_gamma_bridge.py).
Its recorded output is [gamma-certificate.json](gamma-certificate.json).

The theorem concerns the specified interpolation. The original ordered
conjecture is its point \(\alpha=1\), whose all-row, all-threshold assertion
remains a separate research target. No optimality is claimed for the bound
20,000,000. No new external peer review or Lean formalization is claimed here.

## Why this is a structural bridge

For a partition \(\pi\), write \(b(\pi)\) for its total number of blocks and
\(k_j(\pi)\) for its number of blocks of size at least \(j\). The binomial
series gives the exact finite identity

\[
 R_{n,j}^{(\alpha)}(t)
 =\sum_{\pi\in\Pi_n}
  \frac{(\alpha)_{b(\pi)}}{\alpha^{b(\pi)}}t^{k_j(\pi)}
 =\sum_{\pi\in\Pi_n}
  \prod_{r=0}^{b(\pi)-1}\left(1+\frac r\alpha\right)t^{k_j(\pi)}.
 \tag{1}
\]

Thus \(R_{n,j}^{(1)}=O_{n,j}\): every unordered partition with \(b\) blocks
receives weight \(b!\), ordering **all** its blocks. As \(\alpha\to\infty\),
(1) tends coefficientwise to the ordinary unordered polynomial \(P_{n,j}\).
For each fixed positive \(n\), it is a polynomial in \(1/\alpha\) of degree
at most \(n-1\), with coefficients that are polynomials in \(t\).

There is a probability interpretation. If \(X_\alpha\) has gamma distribution
with shape and rate both \(\alpha\), then
\(\mathbb E X_\alpha^b=(\alpha)_b/\alpha^b\). Consequently

\[
 R_{n,j}^{(\alpha)}(t)
 =\mathbb E\left[\sum_{\pi\in\Pi_n}
       X_\alpha^{b(\pi)}t^{k_j(\pi)}\right].
 \tag{2}
\]

The mean block activity is always one, while its variance is \(1/\alpha\).
Full ordering corresponds to exponential mixing of that activity. The theorem
shows that the threshold-nine obstruction persists throughout a quantified
range of weak gamma mixing, including every positive variance at most
\(1/20\,000\,000\). This gives a common parameter space for the ordered and
unordered projects and a precise robustness result for the old isolated witness.

## An exact recurrence for further experiments

Put \(w_r(t)=t^{[r\ge j]}\) and \(R_0=1\). Differentiating the generating
function with respect to \(z\) yields
\((1-B_j/\alpha)F_z=B_{j,z}F\). Extracting the coefficient of
\(z^{n-1}/(n-1)!\) proves

\[
 R_n(t)=\sum_{r=1}^n
 \left\{\binom{n-1}{r-1}+\frac1\alpha\binom{n-1}{r}\right\}
 w_r(t) R_{n-r}(t),
 \tag{3}
\]

with \(\binom{n-1}{n}=0\). At \(\alpha=1\), Pascal's identity recovers the
first-block recurrence of the ordered family. In the limit it recovers the
block-containing-a-fixed-label recurrence of ordinary set partitions.
This provides a direct generator over exact rational coefficients for rational
positive \(\alpha\). It tracks the true total-block weighting in (1).

The independent [small-instance audit](../verification/gamma-small-check.py)
compares this recurrence against direct enumeration of set partitions and a
separate expansion of the binomial generating function. Exact fraction
arithmetic verifies all 108 rows for `0<=n<=8`, `1<=j<=4`, and
`alpha in {1,2,3/2}`, covering 309 coefficient equalities. Its
[recorded output](../verification/gamma-small-check.json) also checks
`O_(4,2)=24+45t+6t^2`, distinguishing all-block ordering from large-block-only
ordering. This audit verifies the definitions and recurrence; the large-row
root obstruction is supplied by the separate contour certificate.

## Proof of the half-line certificate

### 1. A uniform analytic parameter

Fix \(A=20\,000\,000\), set \(s=A/\alpha\), and write
\(B=B_9(z,t_0)\), \(L=\sum_{r\ge9}z^r/r!\). The whole required half-line
corresponds to \(0<s\le1\); including \(s=0\) also includes the unordered
limit. Define the removable value at zero in

\[
 F_s(z,t)=\exp\!\left[-\frac A s\log(1-sB_9(z,t)/A)\right].
\]

The logarithm is defined by its power series. On \(|z|\le10,\ |s|\le4\),
we have \(|B|<16000\) and \(4\cdot16000<A\). Hence this expression is analytic
on that closed polydisk and its neighborhood. Expanding the exponent gives

\[
 F_s=e^B\exp H_s,\qquad
 H_s=\sum_{r\ge1}\frac{s^rB^{r+1}}{(r+1)A^r}.
 \tag{4}
\]

The exact first and second mark derivatives are

\[
 \partial_tF_s=\frac{L}{1-sB/A}F_s,\qquad
 \partial_t^2F_s=\frac{(1+s/A)L^2}{(1-sB/A)^2}F_s.
 \tag{5}
\]

The factor \(1+s/A\) in the second formula is essential.

### 2. Integrate the Taylor coefficients before enclosing the parameter

Let \(\exp H_s=\sum_{m\ge0}c_m(B)s^m\), with \(c_0=1\). Formal
differentiation in \(s\) gives

\[
 m c_m=\sum_{r=1}^m
 \frac{r B^{r+1}}{(r+1)A^r}c_{m-r}.
 \tag{6}
\]

Write \(w=B/A\), define
\(d_0=e_0=1\), and, for \(m\ge1\),
\(d_m=c_m+w d_{m-1}\), \(e_m=d_m+w e_{m-1}\).
Then the three Taylor coefficient amplitudes, after the common factor \(e^B\)
is removed, are

\[
 c_m,\qquad Ld_m,\qquad
 L^2(e_m+e_{m-1}/A),\quad e_{-1}=0.
 \tag{7}
\]

The checker integrates these amplitudes through \(m=16\) separately. Only
after summing the cancelling Fourier terms does it evaluate their polynomial
in \(s\) on parameter intervals. Directly inserting a wide interval for
\(\alpha\) in the integrand would discard precisely those cancellations.

### 3. Circle constants and the Taylor remainder

The factorial sums and the disk exponential certify

\[
 S_8(9)<3692,\quad e^9<8104,\quad
 S_8(10)<7400,\quad e^{10}<23000.
\]

Here \(S_8(z)=\sum_{r=1}^8z^r/r!\). Since \(|t_0|<53/100\) and all
coefficients of \(S_8,L\) are positive, on the circle of radius nine,

\[
 |B|\le\frac{47}{100}S_8(9)+\frac{53}{100}(e^9-1)<6100,
 \qquad |L(z)|\le L(9)<8192.
 \tag{8}
\]

The analogous bound on radius ten is \(|B|<16000\).
On \(|s|=4\), with \(M=6100\), (4) implies

\[
 |H_s|\le\frac{2M^2}{A-4M}.
\]

An integer-disk exponential verifies

\[
 \exp\!\left(\frac{2M^2}{A-4M}\right)
 \left(\frac{A}{A-4M}\right)^2(1+4/A)<43.
 \tag{9}
\]

This bounds the amplitudes of each of the three functions (5), divided by
\(e^B L^k\), for \(k=0,1,2\). Cauchy's coefficient estimate therefore
bounds the omitted Taylor tail, uniformly on \(0\le s\le1\), by

\[
 \frac{43\,8192^k}{3\,4^{16}}\,|e^{B-2285}|.
 \tag{10}
\]

The factor \(1/(3\cdot4^{16})\) is the exact sum
\(\sum_{m\ge17}4^{-m}\).

### 4. Fourier coefficient extraction and alias control

The normalized quantities to be certified are

\[
 J_k(s)=e^{-2285}\frac{9^{18420}}{18420!}
             \partial_t^k R_{18420,9}^{(A/s)}(t_0).
 \tag{11}
\]

The checker uses \(N=131072\) equally spaced points on \(|z|=9\). Their
rotations are enclosed by integer dyadic disks constructed from exact
half-angle identities. All real and imaginary centers, and all radii, are
integers in units of \(2^{-144}\). Complex multiplication, division, and
Taylor scaling-and-squaring exponentiation round their radii outward.

For any analytic series \(f(z)=\sum a_l z^l\), the discrete Fourier sum for
row \(n<N\) equals
\(a_n9^n+\sum_{q\ge1}a_{n+qN}9^{n+qN}\). On the radius-ten circle,
(4), (5), and Cauchy in \(|s|=4\) bound the integrands and all retained
Taylor coefficients by
\(\exp(16000+26+100)\); the allowance 100 covers the mark derivatives and
geometric factors. Therefore their normalized alias errors are at most

\[
 \frac{\exp(16000+26+100-2285)\,(9/10)^{n+N}}
 {1-(9/10)^N}<2^{-96}.
 \tag{12}
\]

For the elementary last estimate use \(\log(10/9)>1/10\), \(n=18420\),
and the integer comparison checked in `constants()`. There is ample strict
slack; the estimate does not use floating logarithms.

An angular block is discarded only when its entire disk enclosure has
\(\Re(B-2285)\le-48\). The exact exponential check establishes
\(e^{-48}<2^{-69}\). On \(|s|=1\), all derivative amplitudes after division
by \(e^B L^k\) are below three. Thus every discarded Fourier summand of
every Taylor coefficient is bounded by \(2^{-64+14k}\), the conservative
quantity charged in the program. There are 4152 individually evaluated nodes;
the rest are included through this bound.

The discrete average of \(|e^{B-2285}|\), also enclosed by the disks, turns
(10) into the three displayed remainder bounds. The code additionally charges
18 alias bounds to each remainder to cover the full function and the
17-term Taylor polynomial separately. Every accepted value of (11) is thereby
enclosed for every real parameter in its box.

### 5. The strict inequality

For each of the 256 intervals \([i/256,(i+1)/256]\), the program evaluates
the Taylor polynomials with interval Horner arithmetic, adds the preceding
remainders, and obtains real enclosures \([p_-,p_+]\), \([d_-,d_+]\), and
\([h_-,h_+]\). It checks

\[
 p_+<0,\quad h_+<0,\quad
 \max(|d_-|,|d_+|)^2 < p_+h_+.
 \tag{13}
\]

Both \(p,h\) are negative, so their product is at least \(p_+h_+>0\).
The common positive normalization in (11) cancels from the ratio. The maximum
certified ratio over all boxes, rounded upward in millionths, is 707170.

Finally, for a real polynomial with real zeros \(r_i\) and away from its
zeros,

\[
 (R')^2-RR''=R^2\sum_i\frac1{(t-r_i)^2}\ge0.
\]

This identity also extends to its zeros by continuity. Inequality (13) gives
the opposite strict sign at \(t_0\), proving the theorem for the full half-line.

## Reproduction

From the repository root:

```bash
python research/phase-eight/ordered/check_gamma_bridge.py \
  --output research/phase-eight/ordered/gamma-certificate.json \
  --coefficient-output research/phase-eight/ordered/gamma-coefficients.json
```

The checker recomputes the Fourier sums every time; exported coefficient data
are an inspection artifact, never an input trusted by the acceptance path.
The first complete run took about five seconds in this environment. The runtime
is incidental; integer assertions and the stated constants carry the evidence.

## Research questions opened by the bridge

1. **The strongly mixed region.** Is \(R_{n,j}^{(\alpha)}\) real-rooted for
   every \(n,j\) whenever \(0<\alpha\le1\)? This includes the ordered
   conjecture at its upper endpoint and puts it inside a parameter family.
2. **Shape dependence of the threshold.** For each \(\alpha>0\), determine
   the set of cutoffs \(j\) for which all rows are real-rooted. Does a finite
   critical shape separate an all-cutoff regime from one with failures?
3. **Geometry of failure.** For fixed \((n,j)\), is the set of shapes producing
   only real zeros an interval? An isolated Laguerre witness may change sign
   several times as the shape varies, so this requires actual root information.
4. **First collision.** Starting from a certified real-rooted value, locate a
   double negative root in the system \(R=\partial_tR=0\), and certify its
   unfolding. This would convert a parameter bound into a local bifurcation
   theorem, and distinguish the first loss of real-rootedness from the first
   failure of the particular rational-point Laguerre test.
5. **Kernel transfer.** Formalize the analytic parameter-tail lemma and the
   dyadic disk arithmetic once, so both the old isolated witness and the new
   full parameter interval share a reusable formal certificate path.

These are research questions, not consequences already supplied by the theorem.

## Current ordered-family literature frontier

The [SymCat catalogue](https://www.symmetricfunctions.com/realRootedOpenProblems.htm)
still states the full ordered conjecture. The public frontier extends beyond
its small finite checks. Scott Schubr's [27 November manuscript](https://research.luminaryoddities.org/interlacing-windows-ordered-set-partitions-large-blocks/v/1/files/Ordered_Set_Partitions_Interlacing_Windows.pdf)
claims fixed-cutoff eventual full interlacing windows, all-row cutoffs two
through four, and a proportional-cutoff regime; its bibliography cites earlier
or concurrent work by ProgramComputer, Bowen Zuo and Cinna Davis. This research
session read those statements for priority control, not as premises of the
gamma theorem.

Relevant primary research records are
[ProgramComputer](https://github.com/ProgramComputer/open-math-research/tree/main/topics/ordered-large-blocks),
[Zuo's large-block package](https://github.com/AlexZander-666/ordered-partition-large-blocks),
and [Davis's progress note](https://itsdavis.com/solved-conjectures/docs/research-results/alexandersson-ordered-set-partitions/progress/).
The old isolated unordered witness used as the starting point is MathLab's
[dyadic certificate](../../../papers/editions/large-blocks/check_laguerre_dyadic.py).
Its arithmetic infrastructure is credited separately from the new interpolation
and uniform-in-shape extension.
