# Rounding the endpoints of the prediction-error interval

Use [the switch theorem](ordinary-tangent.md) and its notation.
Fix \(0<\epsilon<1\). Write \(E(J)\) for the number in (2)
of that theorem, for either choice of first index. Put
\(Q=(2J)^{1/3}\), \(K=\lfloor(Q+1)/2\rfloor\), and let \(q_*\)
be the nearest positive odd integer to \(Q\), choosing the smaller
at a tie. Define
\[
 \begin{aligned}
 g(T)&=\log L(\sqrt{6T}),\qquad
 w_T=\sqrt{1+4D(T)}-1,\qquad
 c=-\frac{3(w_{T_\epsilon}+2/w_{T_\epsilon}^2)}{g'(T_\epsilon)},\\
 A_q&=q^3/2+3qT_c+2\sqrt{2q+8},\\
 B_q&=q^3/2+3qT_\epsilon+c,\qquad
 m=\lim_{k\to\infty}\frac1k\sum_{i=1}^k\{B_{2i-1}\}.
 \end{aligned}
\]
If \(3T_\epsilon\) is irrational, \(m=1/2\). Otherwise it is
the average over one period of the fractional parts, and
for \(6T_\epsilon\) of reduced denominator \(d\) it equals
\[
                  \frac{d-1}{2d}+\frac{\{d(1/2+3T_\epsilon+c)\}}d .
\]
Indeed one period of length \(d\) runs once through a translated
grid of spacing \(1/d\).
For real \(x\) write \(x_+=\max(x,0)\) and put
\[
 D_J=(\min(J,B_{q_*})-A_{q_*})_+
           -\boldsymbol1_{\{q_*\le Q\}}(B_{q_*}-A_{q_*}).
\]

**Theorem.** The third term, including truncation of the last
interval, is given by
\[
 E(J)=3(T_\epsilon-T_c)K^2-\frac43\sqrt J
           +K(c+1/2-m)+D_J+o_\epsilon(J^{1/3}).                 \tag{1}
\]
The term \(D_J\) is supported where \(J\) is within
\(O_\epsilon(Q)\) of half an odd cube.

**Proof.** The lower endpoint in each block is \(A_q\) up to
\(O(q^{-1})\), by (13) and the adjoining argument of the switch
theorem. At the upper endpoint \(j=q^3/2+3qT_\epsilon+O_\epsilon(1)\),
we have \(T-T_\epsilon=O_\epsilon(1/q)\), \(z-q=O_\epsilon(1/q)\).
Expanding the logarithm of the prediction ratio after (13) there
gives
\[
 \log\frac{X_j}{r_*e^{r_*}}-\log(1-\epsilon)
 =\frac{g'(T_\epsilon)}{3q}(j-B_q)
                 +O_\epsilon(\log q/q^2).
\]
The derivative is positive. Consequently membership agrees with
\(A_q<j\le B_q\), apart from the lower ambiguity already stated
and \(|j-B_q|=O_\epsilon(\log q/q)\). Here we use the strict
decisions outside the two endpoint neighborhoods proved in the
switch theorem. This assertion does not require the set in each
block to be an interval.

Both lists of endpoint ambiguities affect \(o(Q)\) integers.
For \(A_q\) this follows already from the last section of the
switch theorem. Its bound (14) at each fixed nonzero frequency
also gives equidistribution modulo one along odd \(q\), by the
Weyl criterion. The fractional parts of \(B_q\) are those of
\(1/2+3qT_\epsilon+c\). In the irrational case the geometric
sum is bounded at each fixed nonzero frequency, so they too are
equidistributed. A fixed neighborhood of the integers has limiting
frequency equal to its length on the circle. Letting that length
tend to zero handles the shrinking error.

In the rational case no fractional part of \(B_q\) is zero.
Indeed \(x=\sqrt{6T_\epsilon}\) is positive algebraic, whereas
\(w=w_{T_\epsilon}\) is transcendental by the transcendence of
\(\pi\). Logarithmic differentiation gives
\[
 g'(T_\epsilon)=\frac{3}{x}(1+1/x-x/w),\qquad
 c=-\frac{x^2(w^2+2/w)}{(x+1)w-x^2}.
\]
This is a nonconstant rational function of \(w\) with algebraic
coefficients and nonvanishing denominator, so \(c\) is
transcendental. Periodicity now separates all fractional parts
from zero. This proves the asserted formula for \(m\) as well.

For each full interval the integer count is
\(B_q-A_q+\{A_q\}-\{B_q\}\). Only the interval at \(q_*\)
can be cut or included from the other side of the cutoff, for
large \(J\), since the other centers are distant by order at least
\(Q^2\) near the endpoint. The change from including all \(q\le Q\)
to the actual truncation is \(D_J+O(1)\), by replacing that one
integer count by length. Each block is understood only for
sufficiently large odd \(q\), an \(O_\epsilon(1)\) change.
The sum of odd \(q\le Q\) equals \(K^2\). The square-root sum in
the switch theorem has error \(O(\sqrt Q)=o(Q)\). Finally the
fractional-part corrections sum to \(K(1/2-m)+o(Q)\).
This proves (1).

Each sufficiently large odd block in fact has one interval of
exceptional integers for each index. Each of the two ambiguity
bands has length tending to zero, so it can contain at most one
integer. The intervening integers are all included, and the
remaining ones are excluded. For a set of odd \(q\) of relative
density one neither ambiguity occurs. On those blocks the two
intervals both equal \([\lfloor A_q\rfloor+1,\lfloor B_q\rfloor]\)
in the integers. \(\square\)
