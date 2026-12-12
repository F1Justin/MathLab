# The first obstruction to the derivative-corrected Bell comparison

For the ordinary big-block polynomials
\[
 P_{n,j}(t)=\sum_{\pi\vdash[n]} t^{\#\{B\in\pi:|B|\ge j\}},\qquad
 Q_{n,j}=(j-1)P_{n+1,j}-tP'_{n,j},
\]
omit \(j\) in subscripts when it is fixed. Write \(A\ll B\)
for proper position oriented so that \(A B'-A'B\ge0\) on
the real line. For positive leading coefficients in strict
position, the rightmost root belongs to \(B\), and
\(\deg B-\deg A\) is zero or one. Two positive constants satisfy
the comparison by convention.

The [corrected left edge (R)](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312224901)
is \(P_n\ll Q_n\). The proposed
[two comparisons (S)](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312720748)
are \(P_n\ll Q_n\ll P_{n+2}\). The
[initial chamber](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6339876506)
and [the first quadratic comparisons](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-7139029318)
are prior work. The question here is about actual rows reached
from the empty partition.

**Theorem.** Among all \(j\ge3,\ n\ge0\), ordered by \(n\),
the first failure of either comparison occurs at
\[
                         j=4,\qquad n=64 .
\]
Only the left comparison fails there, even in weak form.
All other comparisons through \(n=64\) are strict with the
constant convention above. At this pair \(P_{64}\), \(P_{65}\)
and \(Q_{64}\) have simple negative roots. The ordinary rows
strictly interlace. Exactly the rightmost root of \(P_{64}\)
violates the proposed relative-speed inequality.

## A short witness

Let \(A=P_{64,4}\), \(B=P_{65,4}\), \(Q=3B-tA'\). At \(t=-1/14\),
the integer \(14^{31}(A Q'-A' Q)(t)\) equals

~~~text
-25476419114629655226270351662703880743719487304604004426779091239881044140827526174098658487350819509229863772134817331427505585259530881262871104160
~~~

This rules out proper position. For example, \(Q/A\) in proper
position would have only nonpositive residues at the simple roots
of \(A\) and a nonnegative linear coefficient at infinity, hence
nonnegative derivative wherever defined on the real axis.

The [witness script](check_corrected_witness.py) builds the two
ordinary rows independently by choosing the block of the first
label,
\[
                 P_m=\sum_{h=1}^m
  \binom{m-1}{h-1}t^{[h\ge4]}P_{m-h},\qquad P_0=1 .
\]
It uses homogeneous integer evaluation separately for a polynomial
and its derivative. The degrees in each product are 16 and 15.
The [raw output](../verification/corrected-witness.log) also
gives 16 disjoint sign-changing intervals for each polynomial
in the magnitude coordinate, of the form
\((u,u+1)/2^{42}\). These exhaust the respective degrees. The
first numerators are \(309221395649\) for \(B\), \(317348008486\)
for \(A\), and \(317357740929\) for \(Q\). In order of increasing
magnitude the two merged lists read
\[
                   (BA)^{16},\qquad AQ(QA)^{15}.
\]
At the \(i\)-th root of \(A\) in this order the sign of \(A'\)
is \((-1)^{i-1}\). The sign of \(Q\) is positive at the first
and \((-1)^i\) at every later one. Thus \(Q/A'\) is positive
only at the first. For \(\rho=-x\) a root of \(A\),
\[
       Q(\rho)/A'(\rho)=3x\left(\tfrac13-
                  \frac{-B(\rho)}{x A'(\rho)}\right).
\]
This identifies the single wrong sign in
[the relative-speed formulation](https://github.com/PerAlexandersson/RealRooted/issues/1773#issuecomment-6312541615).

## Excluding earlier failures

The [first-failure script](check_corrected.py) uses a different
construction. With \(p=j-1,\ \theta=t\partial_t\), insertion gives
\[
 P_{n+1}=(1+\theta)P_n+
        \sum_{h=1}^{p-1}\binom nh P_{n-h}+
                  t\binom np P_{n-p}.
\]
Ignore negative indices. The new label either forms its own
block, joins a marked block, or joins a short block, whose old
members are chosen explicitly. A short block becomes marked just
when its former size was \(p\).

For an ordered pair \(A,B\) of positive leading coefficients with
degree difference zero or one, start with \(B,A\) and repeatedly
append the **negative** remainder of the two most recent terms,
in their displayed order. After \(A\) require every step to
drop exactly one degree with positive leading coefficient, down
to a positive constant. Only positive rescalings are used.
Indeed each integer elimination multiplies by the divisor's
positive leading coefficient divided by a positive gcd, and
content removal divides by a positive gcd. The test is sufficient
by induction back up the list. At each zero of the current
divisor the dividend has the sign opposite the next polynomial.
At its largest zero this is negative, and the signs alternate.
The leading coefficient then gives the remaining root to the
right and, if the degree increases, one to the left as well.
The degree count gives strictness. All input polynomials here
have positive coefficients, so their real roots are negative.

For every \(1\le n\le64\) the test covers \(3\le j\le n+2\)
on both sides, including the entire last row. The other pairs
and \(n=0\) are positive constants. The only failed test is
the left pair certified independently above. The
[raw integer trace](../verification/corrected.log) includes the
actual coefficients of that pair and a second rational witness.
Run both scripts with ordinary Python 3 and assertions enabled.
Neither the test nor the failure of (R) implies any failure of
the original adjacent-row statement. \(\square\)
